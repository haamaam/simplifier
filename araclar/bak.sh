#!/bin/bash
# bak.sh <course id> : generate, build, photograph all steps, make one contact sheet per lesson
F=${BAK:-${TMPDIR:-/tmp}/simplifier-bak}; mkdir -p $F; export PYTHONIOENCODING=utf-8
cd "$(dirname "$0")/.." || exit 1
[ -f courses/uret/$1.py ] && (cd courses/uret && python $1.py)
npm run build 2>&1 | grep -v pilav | grep -E "HATA|uyar|Betik|dist/" | head -20
rm -rf $F/o_$1; timeout 580 python tests/observer.py dist $F/o_$1 $1 | tail -2
cd $F; for l in $(ls o_$1/$1 | grep -o "^L[0-9]*" | sort -u); do python sheet.py o_$1/$l.png 1 o_$1/$1/${l}_S*.png; done
