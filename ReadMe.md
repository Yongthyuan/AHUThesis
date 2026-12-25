# 安徽大学硕士学位论文排版（XeLaTeX）

[署名样张](Preview.pdf) · [盲审样张](BlindPreview.pdf) · [主文件](main.tex) · [双语图表和公式](tex/ahu-example.tex) · [同页多图与续表](tex/ahu-longtable.tex)

这个分支在 [Monoceros393/AHUThesis](https://github.com/Monoceros393/AHUThesis) 的 `buaa.cls` 上增加 `ahu` 选项，沿用原有元数据命令、分章文件和 BibTeX 流程。示例按安徽大学人工智能学院计算机科学与技术专业学术硕士设置。模板由个人维护，送审前请核对当届学院通知。上游改自 [BUAAThesis](https://github.com/CheckBoxStudio/BUAAThesis)，保留原作者署名。旧的 `Template.tex` 和 `Template.pdf` 用于比对原版。

## 在 Mac 上编译

在仓库根目录按需运行命令，脚本会生成目录、参考文献和交叉引用。

```sh
./build.sh         # 署名版，输出 build/main.pdf
./build.sh blind   # 盲审版，输出 build/blind.pdf
```

两个入口分别使用独立的目录文件、书签和交叉引用。脚本寻找 PATH、MacTeX 和本机已有的 Codex TeX Live，需要 XeLaTeX、latexmk、BibTeX 与中文宏包。也可以在完整 TeX Live 环境运行 `latexmk -xelatex -outdir=build main.tex`。推荐从 [main.tex](main.tex) 开始，旧示例依赖 EPS 转换。

[字体配置](ahu-fonts.sty) 优先在本机读取 Word for Mac 自带的中文字体，再尝试系统字体。找不到相应字体时会使用 Fandol 或 TeX Gyre Termes，日志中会出现 `ahu-fonts` 提示。仓库不分发字体文件。校徽 JPEG 取自上游样张的原始内嵌图片，编译新示例无需 Ghostscript。

## 标题和行距

按研究生院《安徽大学研究生撰写学位论文的规定》第 3.1、3.2 节设置 A4 纸和四边 25 mm 页边距。以下数字用于在本机复现 Word 的行距，字体变化可能影响换行和分页。

| 位置 | 字体和间距 |
| --- | --- |
| 章、节、条 | 依次为三号、四号、小四号加粗宋体。章居中，节和条左对齐。标题内部单倍行距，段前后各半行。连续的节、条标题共用中间的半行空白。 |
| 正文 | 小四号宋体，数字和西文用 Times New Roman。首行缩进两个汉字，段前段后为零。按 16.3 磅网格的 1.5 倍排版，普通行基线距为 24.45 磅。 |
| 摘要、目录 | 普通行按 15.6 磅网格的 1.5 倍排版，基线距为 23.4 磅。按校方附件 12 的建议，目录中的章条目段前留半行，条标题用五号。 |

学校规定的是倍数。24.45 磅、23.4 磅来自参考文档的两种网格，公式、上下标和浮动图表可能使局部行距变大。一般不需要手动添加空行或换页。用 XeLaTeX 编译时，一个 Word 磅对应一个 `bp`。

## 把论文和模板分开

公开仓库只维护通用模板。将 `main.tex` 中的个人信息、题目、摘要和开关复制到根目录 `local.tex` 后修改。正文放在 `private/body.tex`，文献可放在 `private/ref.bib`。这些本地路径和 `build/` 均由 Git 忽略，提交前仍请检查暂存清单。仓库中的 `Preview.pdf` 和 `BlindPreview.pdf` 只用于公开示例。应在不含个人配置和正文的干净副本中更新它们。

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
| 学位类别 | 在主文件首行文档类选项中用 `master` 或 `professional`。学硕封面用一级、二级学科，题名页用学科专业。专硕相应改为专业学位类别、领域和专业名称。`\Majorsec` 请按个人培养信息填写。 |
| 论文编号 | `\StudentID{10357XXXXXXXXX}` 填学校代码 10357 与本人学号拼成的完整编号。 |
| 第二导师 | 按获批信息启用 `\Cotutor{中文名}{英文名}{职称}`。中英文封面和题名页会一起更新。 |
| 长题目 | 在 `\Title` 之后写 `\AHUsetup{cover-title={第一行\\第二行},inner-title={第一行\\第二行}}`。封面、题名页可以独立断行。 |
| 正文行距 | 若本地参考文档采用不同网格，可用 `\AHUsetup{body-leading=24.45bp}` 调整。Word 的 1.5 倍行距还受文档网格影响，分页可能不同。 |
| 图表 | `\bicaption{中文标题}{English caption}` 后接 `\label`，两种语言共用编号。示例用 `\Listfigtab{on}` 列出四份清单，不需要时改为 `off`。普通单语题注仍可用 `\caption`。 |
| 引用 | 用 `\upcite{key}` 上标引用，行内用 `\cite{key}`。示例按学校《规定》4.8.2 选择 2005 样式。若院系另有要求，可选原有的 `bst/GBT7714-2015`。 |

## 公式、图表与文献

### 公式和连续标题

`unicode-math` 优先使用 Word for Mac 中的 Cambria Math，其次尝试系统同名字体，最后使用 TeX Live 的 Latin Modern Math。若公式与上文连为一句，请直接接上 `equation` 环境，两者之间保留一次换行即可。空行会另起一段，增加公式上方的留白。

```tex
设样本值为 $x_1,\ldots,x_n$，均值为
\begin{equation}\label{eq:mean}
  \bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i .
\end{equation}
```

独立公式上下各增加 2.1 磅留白，允许伸缩 1 磅。在 `local.tex` 中可用 `\AHUsetup{display-gap=3bp plus 1bp minus 1bp}` 调整。对含较多长英文词和行内公式的段落，可用 `{\AHUmixedspacing 这里写正文。\par}` 允许汉字间距小幅伸缩。连续的节、条标题前可用 `\Needspace{145bp}` 为两个标题和开头几行正文预留空间。

### 图表的位置与编号

一般先用 `[!htbp]` 让 LaTeX 在本页或相邻页安排图表。若一组图不应越过下一个标题，在标题前加 `\FloatBarrier`。两幅图在同一个 `figure` 环境时，每幅图各用一组 `\bicaption` 和 `\label`，在第二幅图前写 `\par\nextfloat`，这样两条目录链接才会跳到各自的图。完整写法见[同页多图示例](tex/ahu-longtable.tex)。

可跨页的长表直接放在正文中。`\AHUlongcaption` 接收中文题名、英文题名和引用标签。`\AHUlonghead` 接收总列数和表头内容，自动添加横线、续表号和重复表头。两种语言的目录都只登记长表首页。

```tex
\begin{ahulongtable}[160bp]{r l p{20em}}
  \AHUlongcaption{检查记录}{Review log}{tab:log}
  \AHUlonghead{3}{序号 & 位置 & 检查内容}
  1 & 目录 & 核对标题与页码。\\
  2 & 插图 & 核对双语题注。\\
\end{ahulongtable}
```

可选参数是起排时需要的最少剩余空间，默认为 141 磅。长标题或多行表头可以适当增大。`ahulongtable` 自己负责分页，请勿嵌套在 `table`、`minipage` 或整体缩放命令中。需要保持相邻两行同页时，把上一行结尾的 `\\` 改成 `\\*`。

### 参考文献

继续用 `\Bib` 和文献键组织引用。数字编号到三位时，条目首行自动增加 19 磅留白，续行仍按同一位置悬挂缩进。西文条目保留源文件中的直引号和斜体。文献格式由所选 BibTeX 样式决定。

## 人工智能学院盲审稿

[学院转发的 2025 年学位授予工作实施细则](https://ai.ahu.edu.cn/2025/0613/c19226a368192/page.htm)第十条明确硕士学位论文采用双盲评阅。成果处理参照[学院 2024 年夏季答辩通知](https://ai.ahu.edu.cn/2024/0208/c19134a329693/page.htm)第四节。该通知适用于当时的批次，具体材料、匿名方式和文件名以当届通知为准。

1. 保持 `\blindmode{off}`，运行 `./build.sh blind`。编辑器里也可以直接编译 `blind.tex`。这个入口会强制开启匿名模式。旧的 `\blindmode{on}` 开关仍可用，但会改变 `main.pdf` 的内容。
2. 盲审版保留中英文封面、题名页、双语摘要和关键词、目录、正文、参考文献。作者、导师及其职称、学校标志、论文编号、日期和页眉校名会隐去。PDF 标题设为“学位论文”，作者、关键词留空。扫描页及签字声明不会载入。
3. 把实名成果、项目、致谢、作者简介等放在上例的 `\ifAHUidentified ... \fi` 块内。正文、题名、图表、页内链接、附录、引用和文件名中的个人或单位信息仍需人工检查。
4. 若当届要求成果只列本人和导师的署名顺序，请按实际成果逐条在 `local.tex` 中登记。以下是三种独立的示例写法。

```tex
\AHUReviewRank{1}{2}     % 本人第一，导师第二
\AHUReviewRank{2}{1,3}   % 本人第二，两位导师分别第一和第三
\AHUReviewRank{1}{}      % 本人第一，导师未署名
```

实名稿照常使用个人成果页。盲审稿在正文文件结束后自动列出排序，参数只接受正整数及分隔导师位次的英文逗号。未登记时省略匿名成果页。只有完全未配置的演示稿才会插入两条虚构记录。若当届要求整页删除，去掉排序命令即可。

## 本地测试

测试使用临时目录和虚构数据，不读取个人稿件。在已安装 Python 3 和 `pypdf` 的环境中运行以下命令。

```sh
python3 tests/check_layout.py   # 检查双语目录、链接、续表、公式和三位数文献编号
python3 tests/check_review.py   # 检查匿名切换、扫描件隔离和成果排序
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

- [研究生院撰写规定](https://graschool.ahu.edu.cn/2022/0512/c9562a285780/page.htm)列明页面、字号、标题、页眉和参考文献要求。
- [图书馆论文提交说明](https://lib.ahu.edu.cn/engine2/general/more?t=52B1CA2BA6C753E7855DB35040178E4F2BAF06D4C2A13A94FF25274CC39EAF12B0D668635231E4EB50A88391EF6FCAF4)区分了格式规定与[2021 年 Word 样表](https://lib.ahu.edu.cn/editor/pc/files/download?resid=cb1f11373163840160d76dae56fce63e915df6f072c17ba0e73efe6faf9fde559852dc39b9394f620379a4601fcd8510)的用途。版心按规定设置，样表用于核对封面、内容和装订顺序。
- [研究生院答辩材料](https://graschool.ahu.edu.cn/2024/0226/c9581a329841/page.htm)内含硕士独创性声明及使用授权书。表单会更新，旧示例中保留的声明仅供历史对照。
