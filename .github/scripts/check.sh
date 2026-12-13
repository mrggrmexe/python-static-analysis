#!/usr/bin/env bash
set -euo pipefail

output=$(mktemp "$RUNNER_TEMP/check.XXXXXX")
trap 'rm -- "$output"' EXIT

# Keep the failing command's status while recording both output streams.
status=0
"$@" 2>&1 | tee "$output" || status=$?

{
    printf "\n## \`%s\`\n\n" "$*"
    printf 'Код возврата **%d**\n\n' "$status"
    if [[ -s "$output" ]]; then
        sed 's/^/    /' "$output"
    else
        echo 'Команда не вывела сообщений.'
    fi
} >> "$RUNNER_TEMP/static-analysis.md"

exit "$status"
