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
latexmk -xelatex -halt-on-error -interaction=nonstopmode -file-line-error -outdir=build main.tex
printf '\n%s\n' "$PWD/build/main.pdf"
