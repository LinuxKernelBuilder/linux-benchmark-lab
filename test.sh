#!/usr/bin/env bash
set -euo pipefail
mkdir -p evidence
./run.sh --samples 5 -- sha256sum /bin/bash > evidence/benchmark.json
python3 - <<'EOF'
import json, statistics
report=json.load(open('evidence/benchmark.json'))
assert len(report['samples_ns']) == 5 and min(report['samples_ns']) > 0
assert report['median_ns'] == statistics.median(report['samples_ns'])
EOF
if ./run.sh --samples 2 -- false; then exit 1; fi

printf '#include <stdlib.h>\nint main(int argc, char **argv){return argc>1 ? atoi(argv[1]) : 0;}\n' > evidence/workload.c
for compiler in gcc clang; do
  "$compiler" --version > "evidence/$compiler-version.txt"
  ./run.sh --samples 7 -- "$compiler" -O2 -c evidence/workload.c -o /dev/null > "evidence/$compiler.json"
done
