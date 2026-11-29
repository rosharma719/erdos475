#!/bin/sh
set -e
cd "$(dirname "$0")"
curl -L https://arxiv.org/pdf/2610.34424v1 -o kuang-wang-2026.pdf
curl -L https://arxiv.org/pdf/2610.40712v1 -o nguyen-tran-vu-2026.pdf
curl -L https://arxiv.org/pdf/2603.20961v1 -o costa-et-al-2026.pdf
