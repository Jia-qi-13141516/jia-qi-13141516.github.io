set -euo pipefail
src=.github/sync
python3 "$src/test_sync.py"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -m venv "$tmp/venv"
py="$tmp/venv/bin/python"
"$py" -m pip install --quiet --disable-pip-version-check playwright==1.56.0
"$py" "$src/read_public.py" "$tmp/first"
if [[ "${CHECK_TRANSLATION:-false}" == true ]]; then
  "$py" "$src/translate.py" --test
fi
"$py" "$src/sync_profile.py" "$tmp/first/rows.json"
"$py" build.py
"$py" "$src/check_site.py"
if [[ -f "$tmp/first/portrait" || -f "$tmp/first/cover" ]] || ! git diff --quiet -- profile.json index.html zh.html; then
  "$py" "$src/read_public.py" "$tmp/second"
  cmp -s "$tmp/first/rows.json" "$tmp/second/rows.json" || { echo "The source changed. Try again when editing is complete."; exit 1; }
  "$py" "$src/media.py" "$tmp/first" "$tmp/second"
fi
