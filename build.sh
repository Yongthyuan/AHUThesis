#!/bin/sh
# 在 macOS 图形界面或终端中均可运行。
set -eu
cd "$(dirname "$0")"
for texbin in /Library/TeX/texbin "$HOME/.cache/codex-runtimes/codex-texlive/full/bin/universal-darwin"; do
  if command -v latexmk >/dev/null && command -v xelatex >/dev/null; then break; fi
  if [ -x "$texbin/latexmk" ]; then PATH="$texbin:$PATH"; export PATH; fi
done
if ! command -v latexmk >/dev/null || ! command -v xelatex >/dev/null; then
  echo "需要带有 XeLaTeX 和 latexmk 的 TeX Live 或 MacTeX。" >&2
  exit 1
fi
case "$#" in
  0) target=main ;;
  1) target=$1 ;;
  *) target=invalid ;;
esac
case "$target" in
  main|blind) ;;
  *) echo '用法：./build.sh [main|blind]' >&2; exit 2 ;;
esac
# 首次增加 local.tex 或 private/body.tex 时，旧的依赖清单可能还没有记录它们。
if ! latexmk -g -xelatex -halt-on-error -interaction=nonstopmode -file-line-error -outdir=build "$target.tex"; then
  echo "编译失败。已有的 $target.pdf 可能来自上一次编译，请查看 build/$target.log。" >&2
  exit 1
fi
if [ "$target" = blind ]; then
  echo '请复核正文、插图、链接、附录及文件名中的身份信息，并按当届通知检查成果排序。'
fi
printf '\n%s\n' "$PWD/build/$target.pdf"
