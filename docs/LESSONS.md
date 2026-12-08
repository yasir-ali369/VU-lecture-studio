# Lessons (read before every video; add new ones at the bottom)

1. The Claude sandbox cannot reach Microsoft's voice service (edge-tts). Real voice is made only in the
   GitHub Action. Use `PREVIEW=1` or `--frames-only` locally.
2. Code slides: font shrinks to fit the longest line and the number of lines. Keep code ≤ 22 lines and
   lines ≤ ~70 characters, otherwise it becomes hard to read on a phone — split into two `code` slides.
3. Always open a few rendered PNGs before pushing; text that overflows is only visible in the image.
4. Name/number from `lecture` builds the file name: `CS506-L05`, `CS506-MID`, `CS506-FINAL`.
5. YouTube chapters are made automatically from slide headings/`chapter`; each chapter must be ≥ 10 s and
   there must be ≥ 3, otherwise they are left out.
6. The very first push of a repo has no `HEAD~1`; the render workflow now falls back to all lecture JSONs.
   To re-render one lecture without changing it: Actions → Render lecture video → Run workflow (path), or
   `gh api -X POST repos/yasir-ali369/vu-lecture-studio/actions/workflows/render.yml/dispatches -f ref=main -f 'inputs[lecture]=<path>'`
   (`gh workflow run` / `gh release download` use GraphQL, which is blocked in Claude sessions — use `gh api` REST).
7. Download a release asset for checking: `gh api repos/<repo>/releases/assets/<id> -H "Accept: application/octet-stream" > file`.
8. First real render (CS506-L00 sample): 1080p, 5:02, voice present (mean -17 dB). Voice samples in Release `voice-test`.
