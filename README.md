# VU Lecture Studio

VU ke subjects ki **lecture-by-lecture short Urdu videos** banane ka engine: har subject ka apna rang/animation,
fluent awaaz (Infinite Uplift wali, 1.25x speed), MCQs, aur YouTube ka text.

## Aap ko kya karna hai (owner)
Naye chat mein Claude ko sirf ye repo ka link dein aur bata dein:
- "**Naya subject: CS501**" aur handout ki PDF bhej dein, ya
- "**CS506 ke lecture 5 aur 6 bana do**", ya
- "**CS506 ki midterm preparation video bana do**"

Claude script likhega, video GitHub par banegi, aur aap ko milega:
1. Video ka download link (MP4)
2. Thumbnail
3. YouTube ke 3 titles, description aur tags (copy karne ke liye alag alag box mein)

Videos yahan milti hain: **videos** branch → har subject ka alag folder (jaise `CS506/`) = ek playlist.

## Awaaz sunni ho
**Actions → Voice test → Run workflow** — Releases mein `voice-test` ke andar samples aa jayenge.

## Technical (Claude ke liye)
`CLAUDE.md` dekhein.
