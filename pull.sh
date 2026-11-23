#!/bin/sh
# pull.sh [父目录 ...]，无参数时遍历当前目录下的仓库。
[ "$#" -gt 0 ] || set -- .

status=0
for dir do
    if [ ! -d "$dir" ]; then
        printf 'Not a directory: %s\n' "$dir" >&2
        status=1
        continue
    fi
    found=0
    for repo in "${dir%/}"/*; do
        [ -d "$repo/.git" ] || continue
        found=1
        printf '\033[32mpull %s\033[0m\n' "$repo"
        if ! git -C "$repo" pull; then
            printf '\033[31mpull %s error\033[0m\n' "$repo" >&2
            status=1
        fi
    done
    if [ "$found" -eq 0 ]; then
        printf 'No repositories under %s\n' "$dir" >&2
        status=1
    fi
done
exit "$status"
