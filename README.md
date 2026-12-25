# Crisp & Crave Blog

Free static recipe blog, ready to push to GitHub and auto-deploy on Cloudflare Pages.
Nothing has been pushed or published yet — approval first.

## Structure
```
/  index.html                                  homepage, recent recipes
   about/index.html
   affiliate-disclosure/index.html
   recipes/maillard-crust-pan-seared-steak/    sample recipe (Recipe schema + OG + Tools box)
   assets/style.css, assets/images/
   robots.txt  sitemap.xml  404.html  _redirects (commented, for future .com)
   scripts/generate_sitemap.py                 rebuilds sitemap from every recipe folder
```

## Deploy (once GitHub + Cloudflare are connected)
1. Create repo `crispandcrave-blog` in the OLD GitHub account (keep profile/student verification there).
2. Push these files only after approval.
3. Cloudflare Pages → Connect to Git → that repo.
   - Build command: `python3 scripts/generate_sitemap.py`
   - Build output directory: `/` (root)
   - Env var `SITE_URL=https://<project>.pages.dev` once the project name is fixed,
     then update the placeholder `crispandcrave.pages.dev` in robots.txt / og:image / JSON-LD.
4. Every new recipe = one folder `recipes/<slug>/index.html`; sitemap rebuilds on deploy.
5. Add the recipe URL as the Pinterest Pin destination link + Facebook comment link.

## Notes
- GitHub Student benefits live on the same old account and do not affect this repo or Pages.
- `_redirects` stays commented until a custom domain is bought and verified, so old
  Pinterest/Facebook links keep working.
