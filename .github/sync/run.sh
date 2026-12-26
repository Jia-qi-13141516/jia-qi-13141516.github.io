set -euo pipefail
src=.github/sync
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -m venv "$tmp/venv"
py="$tmp/venv/bin/python"
"$py" -m pip install --quiet --disable-pip-version-check playwright==1.56.0
"$py" "$src/read_public.py" "$tmp/first.json"
if [[ "${CHECK_TRANSLATION:-false}" == true ]]; then
  "$py" "$src/translate.py" --test
fi
"$py" "$src/sync_profile.py" "$tmp/first.json"
"$py" build.py
"$py" "$src/check_site.py"
if ! git diff --quiet -- profile.json index.html zh.html; then
  "$py" "$src/read_public.py" "$tmp/second.json"
  cmp -s "$tmp/first.json" "$tmp/second.json" || { echo "The source changed. Try again when editing is complete."; exit 1; }
fi
