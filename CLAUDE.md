# Mika portfolio site

Portfolio of **Mika, Stylist & Creative Director**, for graduate-school applications.
The owner is not a coder: explain things simply, in Korean, and make the changes yourself.

## What it is
- One page, `index.html`: black page, big serif wordmark "by. mika" (`SITE.wordmark`; `SITE.name` "Mika" stays the tab title), and a diagonal row of 24 3D hardcover books (`N`, size `BS` = 1.3, spacing `GAP` = .72) (Three.js r160 from jsDelivr via an import map).
- Books rise in a springy wave under the cursor. Clicking a book opens a popup: gallery (or a YouTube play button first, for videos) on the left; date · category, title, Role, Details, Credits, "Watch the film" on the right.
- Nav: "Self-initiated" (orange #e8641c, between All works and Who is Mika…; owner's own creative projects; opens the list filtered to projects with `personal: true`; none yet, so it shows a short "Coming soon" line. Shana Portfolio Work is NOT personal: it is a model-portfolio shoot) and "All works ⌄" (list of all projects; renamed from Work, and the All works button in the category row was removed at the owner's request), "Who is Mika…" (the About popup; owner renamed it from About). Contact / Email / View CV were removed at the owner's request.
- Category row under the wordmark: Film & Music Video, Visual Archive, Image & Styling (no All works button). Hovering one lifts its books; clicking pins that category's books raised (cursor wave off) so they are easy to click; click it again, empty space or Esc to unpin.
- **Books = featured works only; Work list = full archive.** A project with `featured: false` stays in the Work list (and Previous/Next, newest first) but gets no book. Books repeat the featured works in PROJECTS order around the 24 books. The owner changes the featured set from time to time.

## Where content lives
Everything editable is in the `<script>` near the top of `index.html`:
- `window.SITE`: name, logo text, email, CV link, about text, education, `certifications` (array, one per line, `Name, Issuer, Year`; shown under Education in the About popup), `location` (shown as "Location" under Role in every popup; a project's own `location` overrides it), `showSummary` (false = description paragraph hidden in popups; summaries are kept in the data).
- `window.PROJECTS`: one object per work: `title, year (date), category, role, tools (shown as "Details"), credits (array, one line each), summary, cover, images, video, link` (+ optional `linkLabel`: the link button's text, default "View full project"; Timid Freak uses "Visit Timid Freak" → brand site, KANDI uses "Visit KANDI" → brand Instagram) (+ optional `reel`: an Instagram reel link, shown as a "Watch the reel" button; Timid Freak has the brand's official reel).
- The Coming Soon book's hover label (white box) says "New work maybe.." instead of its title (owner's request).
- Entries with `cover: ""` are **sample placeholders** (drawn in code). Replace them with real work, one by one, in the same category. Remove leftovers when the owner runs out of real work.

## House rules (agreed with the owner)
- **Dates**: release date, written `Mon YYYY` (e.g. `Oct 2025`). Unreleased or personal work: shoot date.
- **Roles**: styling roles are written **Stylist** (scope can follow in brackets in the popup, e.g. `Stylist (TAMF)`). Exceptions kept on purpose: Hey Girl MV = `Co-Creative Director & Costume Designer` (official credit), My Favorite View MV = `Co-Creative Director & Styling Director` (styling direction credit), dita ‘R.I.P’ Visualiser = `Styling Director` (official credit from TheBASE; directed the styling in pre-production meetings).
- **Titles**: `Artist ‘Song’ MV`; Korean name in brackets only in the popup title (e.g. `Pagaehun (박태훈) ‘Hey Girl’ MV`). Curly quotes ‘ ’.
- **Details**: one line of concept in industry terms, e.g. `Concept: Indie sleaze · After-hours club · Retro glam`.
- **Credits**: keep production company, director(s), co-creatives, producer(s), DoP / photographer, art director, hair & make-up, talent/model, agency, management. Drop crew assistants, technicians, label staff. Merge one person's roles into one line. Talent label follows the person: `Model:` for models (Ewoll), `Talent:` for people who also act (Yee Yeon). Never put the owner's Korean name (Hangul) on the site; the romanised full name appears only as the About title (`SITE.fullName` = `Mika (Minhyoung Seo)`, the owner's request), nowhere else.
- **Fonts**: Abhaya Libre Bold (wordmark "by. mika" and the About name title), Abhaya Libre Bold also for book cover titles, Inter regular for popup work titles (owner preferred plain over serif), Libre Caslon Display (other headings), Inter (UI), Pretendard for any Korean text.
- Popup link buttons (Watch the film, Visit …, Watch the reel) are translucent white boxes (14%, 24% on hover) with white text (owner's request).
- Popup close button is a plain white × (no circle); the video play button is a plain white triangle (no circle), both with a soft shadow (owner's request).
- Video popups: the first slide shows the YouTube thumbnail (`maxresdefault`, falls back to `hqdefault`) with a play button; the project's first image is NOT shown for video projects (it is only the old poster), later images follow as extra slides.
- Popup gallery is an endless loop (owner's request): a copy of the last image sits before the first and a copy of the first after the last (`.clone`), so Next on the last image keeps sliding forward into image 1 (and Previous on 1 slides back into the last); when it stops on a copy it silently jumps to the real one (`settle()`). Works for buttons, arrow keys and swipes. Counter ignores the copies (`track.dataset.n`).
- Popup titles are auto-shrunk to fit at most 2 lines (`fitTitle()`).
- Video embeds only play on a real hosted site; in a preview or a file opened by double-click the play button opens YouTube in a new tab instead (by design).

## Book covers (`works/c-*.jpg`, 800×1200, made by script)
Style: photo fills the whole cover; title top-left in **Abhaya Libre Bold** (`_tools/fonts/AbhayaLibre-Bold.ttf`, size 74, thickened with a 2px same-colour outline `TITLE_BOLD` for readability, owner's request), the same font as the wordmark "by. mika" (owner's choice, Dec 2026, after trying Libre Caslon Text Bold and Inter SemiBold; the code-drawn Coming Soon cover matches), dark brown on light backgrounds and cream on dark ones (chosen automatically), with a soft shadow; role bottom-left and date bottom-right in white Inter semibold over a soft dark fade. Titles may wrap; break lines by meaning (artist / ‘song’ MV), avoid a lone word on the last line.
Finished artwork that already has its own title (album covers) uses `band()`: whole image on top, black band below with role and date.

To add or change a cover:
1. Put the original image in `_tools/source/`.
2. Add or edit its line in `_tools/make_covers.py` (`focus_x` moves the crop sideways, `zoom` crops tighter).
3. Run `python3 _tools/make_covers.py` (needs `pip3 install pillow numpy`), look at the result, then point `cover:` in `index.html` at it. Covers are linked with `?v=N`; after remaking covers, bump N in `index.html` so browsers fetch the new images.
Popup images go in `works/` as JPEGs about 1600–1920px wide.

## Layout
- The job title `SITE.logo` ("Stylist & Creative Director", Abhaya Libre regular, .14em) sits inside the wordmark, in the empty band above "y. m" (`.word .gap` / `.tag`); the nav logo is hidden. The period in "by." is drawn as a square (`.word .sq`, same size and place as the round dot).
- Desktop: each book gets a `cap` (computed in `fitRow()`) so the wave, hover or pinned lift never rises into the category row; books outside the row's width rise fully. The whole row is also lowered by `DESK_DROP` = .1 of the window height (book size unchanged) so books under the categories can still rise high (owner chose this over hiding or overlapping the categories).
- Wordmark is smaller on desktop and sits under the nav; the category row follows right below it.
- Camera fov is 25 on desktop (>760px, flatter row so books can be bigger) and 40 on phones; on wide windows it turns sideways (`az`) so the row crosses the whole screen.
- `clearRow()` runs on load and resize. Desktop (>760px): pins the front book to the bottom-right corner (`EDGE` px margin, via `setViewOffset` pan) and backs the camera off (`dolly`) only as far as needed to keep the books clear of the category row. Phone: lowers the row until it clears the categories. Desktop starts from `DESK_DOLLY` = -.42 (bigger books, owner's request) and the row keeps trailing off past the left edge (owner tried ending it at the edge and preferred the long row).
- Phone: swipe sideways to flow through the books (`off`, `placeBooks()`); the row loops endlessly, a flick keeps it moving a little. Taps still open books (moves over 8px are not taps).
- Cursor is orange: PNG images in `cursor/` (arrow, dot over clickable things; books add `body.hand`), 1x + @2x via image-set. SVG data-URL cursors did not show in the owner's desktop browser, so keep PNG, same orange as the Coming Soon book (#e8641c).
- Image protection (owner's request): right-click menu, dragging and iPhone long-press save are blocked on images and the book canvas (`contextmenu`/`dragstart` handlers, `img{pointer-events:none}` so Safari never sees an image under the mouse, `-webkit-touch-callout:none`). Deterrent only: screenshots and the public repo still expose the files.
- Copyright line (`footer.legal`, owner's request): "© 2026 Mika. All rights reserved. Images © their respective photographers, used with permission." Tiny (9px, 35% opacity), one line bottom-left on desktop, two centred lines on phones. Class is `legal` because `.copy` is already used by the email box.
- The "Sample projects shown…" notice was removed at the owner's request.

## Fallbacks (browser compatibility, for the IFM application)
- **No WebGL**: `new THREE.WebGLRenderer` is wrapped in try/catch. On failure `GL = false`, a do-nothing renderer stands in, `html/body.nogl` is set and the featured covers show as an HTML grid (`#shelf`, `buildShelf()`) below the category row; the page scrolls. Cards are buttons (`data-p`) that open the same popups; category hover/pin dims the other cards (`shelfFilter()`); All works, Who is Mika…, Prev/Next, gallery all work as usual. A lost WebGL context mid-visit also switches to the grid (`goFlatShelf()`).
- **Script can't run at all** (3D library blocked, very old browser): the module sets `window.__siteReady`; a plain ES5 safety script at the end of `<body>` waits 1.5 s after load and, if not ready, builds a one-page listing (`#static`, `html/body.flat`): wordmark, About, then every work with Role, Location, Details, Credits, links and its images. `<noscript>` shows a short note with the Instagram link.
- To test: copy `index.html` to a temp file that disables `getContext('webgl')` (grid) or points the `three` import map at a bad URL (listing), serve it, check, then delete the temp file.

## Checking it
Serve the folder, don't open the file directly (covers won't load from `file://`):
`python3 -m http.server 8000` in this folder, then open `http://localhost:8000` in Safari and Chrome. Check: wave motion, popup blur, all covers show photos, phone layout (≤760px).

## Hosting
- Live at **https://whoismika.fun** (domain bought on Cloudflare; DNS there: 4 A records 185.199.108–111.153 + CNAME www → seo-minhyoung.github.io, all "DNS only" grey cloud). GitHub Pages from public repo github.com/Seo-minhyoung/portfolio, branch `main`, root folder, `CNAME` file = whoismika.fun, HTTPS enforced. The old github.io address redirects. Set up Dec 2026.
- Keep the `CNAME` file; deleting it disconnects the domain.
- After every change: commit, then `git push` (GitHub CLI is at `~/.local/bin/gh`, signed in as Seo-minhyoung). The live site updates about a minute after the push.

## Not done yet
- Visual Archive: all 4 real (KANDI 25 F/W, Hey Girl album cover, Timid Freak 25 S/S, dita ‘R.I.P’ Visualiser). Image & Styling: 3 real (Yee Yeon Profile, Ewoll Profile, Shana Portfolio Work). The last sample was turned into a "Coming Soon" placeholder (`soon: true`, orange cover with a black title (`ink`), first in PROJECTS so it is the front book and top of the Work list).
- Timid Freak 25 S/S: 11 photos in so far (`works/timid-freak-1…11.jpg`, `-3` is the main/cover shot); the owner has more to add later.
- About: intro text is the owner's own (Dec 2026), two paragraphs split by a blank line (`\n\n` in `SITE.about`); Instagram @dat.sfunn shown instead of email; education has no university name yet; CV link not set.
