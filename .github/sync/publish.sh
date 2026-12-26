set -euo pipefail
test "$GITHUB_REPOSITORY" = 'Jia-qi-13141516/jia-qi-13141516.github.io'
test "$GITHUB_REF" = refs/heads/main
test "$(gh api "repos/$GITHUB_REPOSITORY/commits/main" --jq .sha)" = "$GITHUB_SHA"
files=(profile.json index.html zh.html portrait.jpg assets/yanan.webp)
git add -- "${files[@]}"
git diff --cached --check
if ! git diff --cached --quiet; then
  git -c user.name='github-actions[bot]' -c user.email='41898282+github-actions[bot]@users.noreply.github.com' commit -m 'Sync bilingual academic profile from Feishu' -- "${files[@]}"
  git -c credential.helper= -c 'credential.helper=!gh auth git-credential' push origin HEAD:refs/heads/main
else
  echo 'No public content change. No commit needed.'
fi
sha=$(git rev-parse HEAD)
pages="repos/$GITHUB_REPOSITORY/pages/builds"
public=https://jia-qi-13141516.github.io/
check_live() {
  curl -fsS --max-time 30 "${public}?v=$sha" | cmp -s index.html - &&
  curl -fsS --max-time 30 "${public}zh.html?v=$sha" | cmp -s zh.html - &&
  curl -fsS --max-time 30 "${public}portrait.jpg?v=$sha" | cmp -s portrait.jpg - &&
  curl -fsS --max-time 30 "${public}assets/yanan.webp?v=$sha" | cmp -s assets/yanan.webp -
}
if [[ "$sha" != "$GITHUB_SHA" ]] || ! check_live; then
  gh api --method POST "$pages" --silent
  for attempt in {1..24}; do
    sleep 8
    if [[ "$(gh api "$pages/latest" --jq '.commit + ":" + .status')" == "$sha:built" ]] && check_live; then
      echo 'Both published pages, portrait and cover match the generated files.'
      exit 0
    fi
  done
  echo 'Pages did not finish publishing this commit.' >&2
  exit 1
fi
echo 'Both published pages, portrait and cover are current.'
