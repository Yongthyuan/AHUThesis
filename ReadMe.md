# 安徽大学硕士学位论文排版（XeLaTeX）

[查看 17 页样张](Preview.pdf) · [主文件](main.tex) · [双语图表和公式示例](tex/ahu-example.tex)

这个分支在 [Monoceros393/AHUThesis](https://github.com/Monoceros393/AHUThesis) 的 `buaa.cls` 上增加 `ahu` 选项，沿用原有元数据命令、分章文件和 BibTeX 流程。默认示例选用学术型硕士。本文档和排版示例供参考，正式提交时请核对本届培养单位通知。上游改自 [BUAAThesis](https://github.com/CheckBoxStudio/BUAAThesis)，保留原作者署名。旧的 `Template.tex` 和 `Template.pdf` 用于比对原版。

## 在 Mac 上编译

在仓库根目录运行下面一条命令。第一次编译会自动生成目录、参考文献和交叉引用。

```sh
./build.sh
```

结果在 `build/main.pdf`。脚本寻找 PATH、MacTeX 和本机已有的 Codex TeX Live，需要 XeLaTeX、latexmk、BibTeX 与中文宏包。也可以在完整 TeX Live 环境运行 `latexmk -xelatex -outdir=build main.tex`。推荐从 [main.tex](main.tex) 开始，旧示例依赖 EPS 转换。

[字体配置](ahu-fonts.sty) 优先在本机读取 Word for Mac 自带的中文字体，再尝试系统字体。找不到相应字体时会使用 Fandol 或 TeX Gyre Termes，日志中会出现 `ahu-fonts` 提示。仓库不分发字体文件。校徽 JPEG 取自上游样张的原始内嵌图片，编译新示例无需 Ghostscript。

## 把论文和模板分开

公开仓库只维护通用模板。将 `main.tex` 中的个人信息、题目、摘要和开关复制到根目录 `local.tex` 后修改。正文放在 `private/body.tex`，文献可放在 `private/ref.bib`。两处本地路径和 `build/` 均由 Git 忽略，提交前仍请检查暂存清单。不要把个人稿编译成仓库内的 `Preview.pdf`。

`private/body.tex` 会替换示例正文和全部文后页面。它可以采用下面的结构。

```tex
\input{private/intro}
\input{private/method}
\AHUchapter{总结与展望}
\input{private/conclusion}
\Bib{bst/GBT7714-2005}{private/ref}
\ifAHUidentified
  \achievement
  \input{private/achievements}
  \acknowledgments
  \input{private/thanks}
\fi
```

| 要调整的内容 | 设置 |
| --- | --- |
| 学位类别 | 在主文件首行文档类选项中用 `master` 或 `professional`。学硕封面用一级、二级学科，题名页用学科专业。专硕相应改为专业学位类别、领域和专业名称。 |
| 论文编号 | `\StudentID{10357XXXXXXXXX}` 填学校代码 10357 与本人学号拼成的完整编号。 |
| 第二导师 | 按获批信息启用 `\Cotutor{中文名}{英文名}{职称}`。中英文封面和题名页会一起更新。 |
| 长题目 | 在 `\Title` 之后写 `\AHUsetup{cover-title={第一行\\第二行},inner-title={第一行\\第二行}}`。封面、题名页可以独立断行。 |
| 页边距和行距 | A4 四边各 25 mm。小四宋体普通行的基线间距按 Word 样稿实测值设为 24.45 磅，可用 `\AHUsetup{body-leading=24.45bp}` 调整。Word 的 1.5 倍行距还受文档网格影响，分页可能不同。 |
| 图表 | `\bicaption{中文标题}{English caption}` 后接 `\label`，两种语言共用编号。示例用 `\Listfigtab{on}` 列出四份清单，不需要时改为 `off`。普通单语题注仍可用 `\caption`。 |
| 引用 | 用 `\upcite{key}` 上标引用，行内用 `\cite{key}`。示例按学校《规定》4.8.2 选择 2005 样式。若院系另有要求，可选原有的 `bst/GBT7714-2015`。 |
| 盲评 | `\blindmode{on}` 隐藏封面身份信息、页眉校名和 PDF 作者，跳过扫描件与声明。把成果、致谢等放在 `\ifAHUidentified ... \fi` 中。仍需自行检查正文、插图、题名和文件名。 |

封面栏名也可以单独覆盖。若培养单位另发了不同封面，可在 `local.tex` 写入类似下面的设置。下例仅说明可定制项，学术硕士默认使用校方附件 4 和 7。

```tex
\AHUsetup{degree-title=学术硕士学位论文,
          major-label=专业学位类别,field-label=专业学位领域,
          inner-major-label=专业名称}
```

## 归档前替换扫描页

示例第 4 页只标记声明的位置。请从[研究生院答辩材料](https://graschool.ahu.edu.cn/2024/0226/c9581a329841/page.htm)中的硕士目录取得独创性声明和使用授权书，核实包括人工智能使用和生成内容标识在内的条款，并按要求签字。图书馆电子稿要求封面和声明用扫描件。将每页分别保存为单页 A4 PDF，在 `local.tex` 中配置实际文件，未设置的封面保留排版页。

```tex
\AHUsetup{cover-scan=private/cover.pdf,
          english-cover-scan=private/cover-en.pdf,
          declaration-scan=private/declaration.pdf}
```

电子稿建议保留 `\beginright{off}`，核对扫描页顺序、签字、页码和空白页。印刷时封面、题名页、声明和授权书单面处理，从中文摘要起按学校规定选择单双面。

## 校方依据

- [计算机科学与技术学院撰写规定](https://cs.ahu.edu.cn/2024/0125/c10989a329357/page.htm)和[研究生院撰写规定](https://graschool.ahu.edu.cn/2022/0512/c9562a285780/page.htm)列明页面、字号、标题、页眉和参考文献要求。
- [图书馆论文提交说明](https://lib.ahu.edu.cn/engine2/general/more?t=52B1CA2BA6C753E7855DB35040178E4F2BAF06D4C2A13A94FF25274CC39EAF12B0D668635231E4EB50A88391EF6FCAF4)区分了格式规定与[2021 年 Word 样表](https://lib.ahu.edu.cn/editor/pc/files/download?resid=cb1f11373163840160d76dae56fce63e915df6f072c17ba0e73efe6faf9fde559852dc39b9394f620379a4601fcd8510)的用途。版心按规定设置，样表用于核对封面、内容和装订顺序。
- [研究生院答辩材料](https://graschool.ahu.edu.cn/2024/0226/c9581a329841/page.htm)内含硕士独创性声明及使用授权书。表单会更新，旧示例中保留的声明仅供历史对照。
