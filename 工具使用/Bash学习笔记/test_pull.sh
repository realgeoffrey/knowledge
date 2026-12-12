#!/bin/sh
set -eu

script=$(cd "$(dirname "$0")/../.." && pwd)/pull.sh
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
mkdir -p 'repo A/.git' 'my repos/fail/.git' 'my repos/repo B/.git' empty

# 只记录 git 的参数，不访问远端。
cat > git <<'GIT'
#!/bin/sh
[ "$#" = 3 ] && [ "$1" = -C ] && [ "$3" = pull ] || exit 2
printf '%s\n' "$2" >> calls
[ "$2" != 'my repos/fail' ] || exit 17
GIT
chmod +x git
export PATH="$PWD:$PATH"

"$script"
[ "$(cat calls)" = './repo A' ]
if "$script" 'my repos/' .; then exit 1; fi
[ "$(cat calls)" = './repo A
my repos/fail
my repos/repo B
./repo A' ]
if "$script" empty; then exit 1; fi
