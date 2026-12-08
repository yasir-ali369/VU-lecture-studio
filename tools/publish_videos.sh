#!/usr/bin/env bash
# Put rendered videos on the `videos` branch: <CODE>/<CODE>-LNN.mp4 (+ thumbnail + YouTube text).
# Only the subject folder being updated is checked out, so this stays fast as the branch grows.
set -e
REPO="https://x-access-token:${GH_TOKEN}@github.com/${GITHUB_REPOSITORY}.git"
rm -rf vb
if git ls-remote --exit-code --heads "$REPO" videos >/dev/null 2>&1; then
  git clone -q --depth 1 --filter=blob:none --no-checkout --branch videos "$REPO" vb
else
  mkdir vb && (cd vb && git init -q && git checkout -q --orphan videos && git remote add origin "$REPO")
fi
cd vb
git config user.name "lecture-bot"
git config user.email "lecture-bot@users.noreply.github.com"
codes=""
for f in "$@"; do
  code=$(python3 -c "import json;print(json.load(open('../$f'))['subject'])")
  codes="$codes $code"
done
if git rev-parse -q --verify HEAD >/dev/null; then
  git sparse-checkout set --no-cone /README.md $(for c in $codes; do echo "/$c/"; done)
  git checkout -q videos
fi
summary="${GITHUB_STEP_SUMMARY:-/dev/null}"
echo "## Videos" >> "$summary"
for f in "$@"; do
  name=$(cd .. && python3 -c "import json;from studio.render import lecture_name;print(lecture_name(json.load(open('$f'))))")
  code=$(python3 -c "import json;print(json.load(open('../$f'))['subject'])")
  mkdir -p "$code"
  cp "../subjects/$code/out/$name.mp4" "../subjects/$code/out/$name-thumbnail.jpg" "../subjects/$code/out/$name-youtube.md" "$code/"
  git add "$code/$name.mp4" "$code/$name-thumbnail.jpg" "$code/$name-youtube.md"
  echo "- **$name**: https://github.com/${GITHUB_REPOSITORY}/blob/videos/$code/$name.mp4" >> "$summary"
done
cat > README.md <<'R'
# Videos
One folder per subject (= one YouTube playlist). Each lecture: `.mp4`, thumbnail `.jpg`, YouTube text `.md`.
R
git add README.md
git commit -q -m "Videos:$codes" && git push -q origin videos
