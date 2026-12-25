"""在隔离目录中编译虚构论文，核对署名稿与盲审稿。依赖 Python 3 和 pypdf。"""
from pathlib import Path
import shutil
import subprocess
import tempfile

from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parents[1]
CONFIG = r"""
\blindmode{off}
\Listfigtab{off}
\Author{样例甲}{TestAuthor}
\Tutor{样例乙}{TestTutor}{甲职称}
\Cotutor{样例丙}{TestCotutor}{乙职称}
\StudentID{10357TEST12345}
\Department{样例学院}
\DateSubmit{2}{1}{2099}
"""
BODY = r"""
\chapter{样稿}
\section{匿名检查}
\subsection{测试正文}
这里的正文应当保留。
\AHUchapter{参考文献}
示例条目。
\ifAHUidentified
  \achievement
  成果实名信息
  \acknowledgments
  致谢实名信息
\fi
"""


def build(work, name):
    subprocess.run(["./build.sh", name], cwd=work, check=True, stdout=subprocess.DEVNULL)
    base = work / "build" / name
    pdf = PdfReader(base.with_suffix(".pdf"))
    pages = "".join(p.extract_text() for p in pdf.pages)
    toc = base.with_suffix(".toc").read_text(encoding="utf-8")
    text = "".join((pages + str(pdf.metadata) + str(pdf.outline) + toc).split())
    inputs = base.with_suffix(".fls").read_text(encoding="utf-8")
    if name == "blind":
        for item in ("样例甲", "样例乙", "样例丙", "TestAuthor", "TestTutor", "TestCotutor",
                     "甲职称", "乙职称", "10357TEST12345", "2099年", "样例学院",
                     "安徽大学", "致谢", "实名信息", "独创性声明"):
            assert item not in text, item
        assert not pdf.metadata.author and not pdf.metadata.get("/Keywords")
        assert pdf.metadata.title == "学位论文"
        assert "logo-ahu.jpg" not in inputs and "mock.pdf" not in inputs
        for item in ("匿名", "Anonymous", "摘要", "Abstract", "关键词", "Keywords",
                     "目录", "这里的正文应当保留", "参考文献"):
            assert item in text, item
    return text, inputs


def check(work):
    for src in ("buaa.cls", "build.sh", "main.tex", "blind.tex", "ahu-layout.sty",
                "ahu-fonts.sty", "ahu-cover.def", "ahu-review.def", "pic/logo-ahu.jpg"):
        (work / src).parent.mkdir(exist_ok=True)
        shutil.copy2(ROOT / src, work / src)
    private = work / "private"
    private.mkdir()
    (private / "body.tex").write_text(BODY, encoding="utf-8")
    local = work / "local.tex"
    local.write_text(CONFIG, encoding="utf-8")
    named, _ = build(work, "main")
    for item in ("样例甲", "样例乙", "样例丙", "TestAuthor", "TestTutor", "TestCotutor",
                 "10357TEST12345", "成果实名信息", "致谢实名信息"):
        assert item in named, item

    scan = PdfWriter()
    scan.add_page(PdfReader(work / "build/main.pdf").pages[0])
    with (private / "mock.pdf").open("wb") as f:
        scan.write(f)
    local.write_text(CONFIG + r"""
\AHUsetup{cover-scan=private/mock.pdf,english-cover-scan=private/mock.pdf,
          declaration-scan=private/mock.pdf}
\AHUReviewRank{2}{1,3}
\AHUReviewRank{1}{}
""", encoding="utf-8")
    named, files = build(work, "main")
    assert "mock.pdf" in files and "本人第" not in named
    blind, _ = build(work, "blind")
    assert "本人第2位，导师第1、3位" in blind and "本人第1位，导师未署名" in blind

    # 切回署名后重新生成无成果的盲审稿，检查旧目录和示例排序是否消失。
    local.write_text(CONFIG, encoding="utf-8")
    assert "TestAuthor" in build(work, "main")[0]
    blind, _ = build(work, "blind")
    assert "学术成果" not in blind and "本人第" not in blind
    local.write_text(CONFIG + r"\AHUReviewRank{1}{TestTutor}", encoding="utf-8")
    bad = subprocess.run(["./build.sh", "blind"], cwd=work, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL)
    assert bad.returncode and "positive integers" in (work / "build/blind.log").read_text(encoding="utf-8")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="ahu-test-") as tmp:
        check(Path(tmp))
    print("盲审切换、扫描页隔离、PDF 信息和成果排序检查通过。")
