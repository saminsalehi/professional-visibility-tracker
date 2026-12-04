#!/usr/bin/env bash
# Report broken relative links in a markdown repo. Usage: check_links.sh /path/to/repo
cd "${1:-.}" && grep -roE '\]\([^)#h][^)]*\)' --include=*.md . | while IFS= read -r l; do f=${l%%:*}; p=$(echo "$l" | sed -E 's/.*\]\(([^)]*)\)/\1/'); [ -e "$(dirname "$f")/$p" ] || echo "BROKEN $f -> $p"; done; echo "link check done"
