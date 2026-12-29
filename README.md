# FocusDensya website

Static product, support and privacy pages for the FocusDensya iPhone app,
served by GitHub Pages at https://focusdensya.zhangshifeng.dev/.

- No analytics
- No cookies
- No application source code

## Layout

- `ja/`, `en/`, `zh-hans/`: product home page per language, each with `support/`
  and `privacy/`. The App Store listing and the app link to those two, so their
  URLs must not change.
- `index.html`: the Japanese home page again, with `/ja/` as canonical. Never
  edit it directly: change `ja/index.html`, then run `python3 tools/sync-root.py`.
- `styles.css` is shared; `home.css` is for the home pages.
- `ja/guide/`: Japanese guide articles. For a new one, start from `templates/`,
  link it from `ja/guide/index.html`, and add its URL to `sitemap.xml`. Give each
  article its own App Store campaign value (`ct=guide_<topic>`).

When the text of a home page changes, update the JSON-LD in the same file and
`lastmod` in `sitemap.xml`.

Copyright © 2026 Shifeng Zhang.
