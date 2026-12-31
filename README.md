# SUNDAY CHROME

Official site — https://sundaychrome.github.io/

Debut album: **Auto-Reverse** (FL–SC01) · 8 tracks · 24:49 · out now (released December 31, 2026).

80s retro synth-pop. A Frostlune project.
Contact: sundaychrome.official@gmail.com

## Page

One file, `index.html`, in four parts: Hero (with the preview player) → 01 Album → 02 About → 03 Press & Contact.

The 01 Album card carries the full tracklist in the `album-facts` list (the `Tracklist` row), and the same eight tracks are in the JSON-LD `MusicAlbum` as `track` → `MusicRecording` entries (position, name, ISO 8601 duration):

| # | Track | Length |
| --- | --- | --- |
| 1 | Auto-Reverse | 3:12 |
| 2 | Rare Frequency | 3:29 |
| 3 | Rearview Amber | 2:57 |
| 4 | Sealed in Stereo | 2:47 |
| 5 | Silver Rainlight | 3:09 |
| 6 | Slipstream Whisper | 3:01 |
| 7 | Slow-Motion Frame | 3:04 |
| 8 | Rearview Blue | 3:06 |

8 tracks · 24:49. Durations are the mastered file lengths in `work/auto-reverse-master-json/`, rounded down to the second; the order is the artist's confirmed running order.

- `assets/auto-reverse-cover-1254.jpg` — album cover, the 1254 px copy of the 3000 px artwork delivered to stores.
- `assets/og-auto-reverse.jpg` — 1200×630 share image (Open Graph / Twitter), built from the cover with `work/auto-reverse-assets/make-og-auto-reverse.py` outside this repo.
- `assets/auto-reverse-preview.mp3` — 20-second preview of "Auto-Reverse" (final chorus, 2:23.3–2:43.3 of the master, fade in/out, 192 kbps). The hero player reads it from `data-audio` on `#player` in `index.html`; set `data-audio=""` to fall back to the “Preview coming soon” state, in which the play button, progress bar and timing switch off by themselves.
- `assets/sunday-chrome-press-kit.zip` — the press kit handed to press: `README.txt` (bio + fact sheet) and the logo/cover files. Rebuild it if the artwork or bio changes.
- `assets/rearview-amber.jpg`, `assets/og-rearview-amber.jpg` — the 2026-12-06 debut artwork, kept for the record; nothing on the page points at them any more.

## Listen

The 01 Album card carries the release note `Out now — listen on Spotify: https://open.spotify.com/album/3Qs7NiQYiU5A5ytbxLiLcI` (the URL is a link). Only the confirmed link is listed; add other stores here and in that note once their links are confirmed.

- Spotify — https://open.spotify.com/album/3Qs7NiQYiU5A5ytbxLiLcI

## Official channels

Linked from the hero (YouTube button), the footer link row (`nav.foot-links`), and the JSON-LD `MusicGroup` `sameAs` array in `index.html`:

- YouTube — https://youtube.com/@sundaychrome
- X — https://x.com/SUNDAYCHROME
- Instagram — https://www.instagram.com/sundaychrome.official/
- Facebook — https://www.facebook.com/SUNDAYCHROME.official
