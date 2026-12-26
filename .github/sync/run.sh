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
echo "Public reader validated. Checking the existing site."
