# SUNDAY CHROME

Official site — https://sundaychrome.github.io/

Debut album: **Auto-Reverse** (FL–SC01) · 8 tracks · 24:49 · out December 31, 2026.

80s retro synth-pop. A Frostlune project.
Contact: sundaychrome.official@gmail.com

## Page

One file, `index.html`, in four parts: Hero (with the preview player) → 01 Album → 02 About → 03 Press & Contact.

- `assets/auto-reverse-cover-1254.jpg` — album cover, the 1254 px copy of the 3000 px artwork delivered to stores.
- `assets/og-auto-reverse.jpg` — 1200×630 share image (Open Graph / Twitter), built from the cover with `work/auto-reverse-assets/make-og-auto-reverse.py` outside this repo.
- `assets/auto-reverse-preview.mp3` — 20-second preview of "Auto-Reverse" (final chorus, 2:23.3–2:43.3 of the master, fade in/out, 192 kbps). The hero player reads it from `data-audio` on `#player` in `index.html`; set `data-audio=""` to fall back to the “Preview coming soon” state, in which the play button, progress bar and timing switch off by themselves.
- `assets/sunday-chrome-press-kit.zip` — the press kit handed to press: `README.txt` (bio + fact sheet) and the logo/cover files. Rebuild it if the artwork or bio changes.
- `assets/rearview-amber.jpg`, `assets/og-rearview-amber.jpg` — the 2026-12-06 debut artwork, kept for the record; nothing on the page points at them any more.
