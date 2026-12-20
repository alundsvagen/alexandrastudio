# Alexandra Studio site tools

The site does two things: the **Nordic GTM Sprint** and **Industry Thought Leadership**.
Every page ends with the free 20-minute consultation.

## Build

    python3 _tools/build_site.py   # index, nordic-gtm-sprint, thought-leadership, about, contact, 404
    python3 _tools/redirects.py    # retired pages -> closest core page

Edit copy in `build_site.py`, then rebuild. Do not hand-edit the generated HTML.

- Diagrams are in `img/diagrams/`, exactly as Alexandra made them. Don't redraw or restyle them.
- Shared pieces (hero people, logo marquee, city map, channel cards) are in `partials/`.
- Styles: `home.css` + `nav.css` + `studio.css`.
- The booking link is `CALENDAR` at the top of `build_site.py`.

## Rules

- No podcast co-host offer on this site. The podcasts live on The Operator Network.
- Only facts from Alexandra's own material, with the source named. No invented figures.
- Apple-style copy: short, plain, confident.

`archive/` holds the build scripts for the pages that were retired in December 2026. They are kept for reference only; running them would bring the old pages back.
`build_database.py` and `score_trending.py` supply data to The Operator Network's directory.
