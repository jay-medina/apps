# App pages

Support pages and privacy policies for my apps, one folder per app, served by GitHub Pages.

- `main` (this branch) has the source. Edit the text in `build_cate.py` and the look in `style.css`.
- `gh-pages` has the finished pages, which is what the site shows. Don't edit it by hand.

After a change, commit it here, then run `./publish.sh "What changed"`.

Cate's Settings link to `cate/support/` and `cate/privacy/`, and to `cate/<language>/...` for the other languages. Don't move them.
When the privacy policy changes, change `UPDATED` too, and the date in each language's `updated`.
