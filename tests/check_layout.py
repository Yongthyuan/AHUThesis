"""在临时目录用虚构数据验证跨页表格、图目录、公式和三位数文献编号。"""
from pathlib import Path
import shutil
import subprocess
import tempfile

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]


def links(page):
    for ref in page.get("/Annots", []):
        action = ref.get_object().get("/A")
        if action is not None:
            yield action.get_object().get("/D")


def check(work):
    for name in ("main.tex", "build.sh", "buaa.cls", "ahu-layout.sty", "ahu-fonts.sty",
                 "ahu-review.def", "ahu-cover.def", "pic/logo-ahu.jpg", "tex/ahu-longtable.tex"):
        (work / name).parent.mkdir(exist_ok=True)
        shutil.copy2(ROOT / name, work / name)
    (work / "private").mkdir()
    data = r"""
\input{tex/ahu-longtable}
\section{公式与引用}
{\AHUmixedspacing 排版测试，设 $x_i>0$，由式~\eqref{eq:test} 可得
\begin{equation}\label{eq:test}
  f(x)=\frac{\sum_{i=1}^{n}x_i}{\sqrt{n}} .
\end{equation}
\par}
\begin{align*}
 a &= 1 + 2 \\
 b &= 3 + 4
\end{align*}
查看首条与末条文献\upcite{demo1,demo101}。
\begin{thebibliography}{101}
"""
    data += "".join(
        rf'\bibitem{{demo{i}}} Record {i}. "Example" in \textit{{Test Notes}}.' + "\n"
        for i in range(1, 102)
    )
    (work / "private/body.tex").write_text(data + r"\end{thebibliography}", encoding="utf-8")
    subprocess.run(["./build.sh"], cwd=work, check=True, stdout=subprocess.DEVNULL)
    base = work / "build" / "main"
    log = base.with_suffix(".log").read_text(encoding="utf-8")
    for bad in ("Missing character:", "Overfull", "undefined references", "multiply defined"):
        assert bad not in log, bad

    pdf = PdfReader(base.with_suffix(".pdf"))
    dest = pdf.named_destinations
    pages = ["".join(p.extract_text().split()) for p in pdf.pages]
    toc = {d.title: pdf.get_destination_page_number(d) for d in pdf.outline if not isinstance(d, list)}

    def targets(title):
        return list(dict.fromkeys(links(pdf.pages[toc[title]])))

    figures = targets("图目录")
    assert figures == targets("List of Figures") and len(figures) == 2
    first, second = (dest[key] for key in figures)
    assert pdf.get_destination_page_number(first) == pdf.get_destination_page_number(second)
    assert first.top > second.top

    tables = targets("表目录")
    assert tables == targets("List of Tables") and len(tables) == 1
    start = pdf.get_destination_page_number(dest[tables[0]])
    assert "表1.1" in pages[start] and "序号核对位置核对方法" in pages[start]
    assert "续表1.1序号核对位置核对方法" in pages[start + 1]
    assert "24文件属性" in pages[start + 1]

    cited = {key for page in pdf.pages for key in links(page)}
    assert {"equation.1.1", "cite.demo1", "cite.demo101"} <= cited
    for key in cited:
        assert key in dest, key
    text = "".join(pages)
    for n in (1, 99, 100, 101):
        assert f"[{n}]Record{n}." in text
    assert '"Example"' in text


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="ahu-layout-") as tmp:
        check(Path(tmp))
    print("双语目录、独立链接、续表、公式与文献检查通过。")
