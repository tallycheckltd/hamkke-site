# hamk.ke

The Hamkke website. Static HTML, CSS and JavaScript: no framework, no build server.

## How it's served

```
visitor ──https──▶ Cloudflare (proxy, certificate, cache, "Always Use HTTPS")
                        │
                        ▼  (Full SSL)
                  GitHub Pages (this repo, main branch, custom domain hamk.ke)
```

- **GitHub** stores the files and publishes them with GitHub Pages from `main`. `CNAME` tells Pages the domain is
  `hamk.ke`; keep it.
- **Cloudflare** (zone `hamk.ke`) is in front: the four `A` records for `hamk.ke` (GitHub Pages' addresses) and
  `www` (→ `tallycheckltd.github.io`) are **proxied** (orange cloud). Cloudflare holds the certificate, so GitHub's
  "Enforce HTTPS" stays off (GitHub can't issue its own certificate behind a proxy). SSL mode is **Full**;
  **Always Use HTTPS** is on.
- Other names in the same zone are **not** proxied: `staging.hamk.ke` and `app.hamk.ke` (the app, on Azure, with
  Azure's own certificates; Cloudflare's free plan would cap uploads at 100 MB).
- After a change goes live, purge Cloudflare's cache (Caching → Configuration → Purge Everything) so nobody gets new
  pages with an old `site.css`.

## Changing the site

The pages are made from the design source in `~/Hamkke-Workspace/reports/website-brainstorm/mockups/sunset/`:

```
python3 tools/genpages.py   # inner pages, from the shared shell
python3 tools/build.py      # copy into this repo: clean URLs, SEO tags, sitemap, robots, llms.txt
```

Then a pull request to `main`. Merging publishes it.

## Links into the app

"Sign in" points at the app's sign-in page. While the agencies on Hamkke are still on staging it's
`https://staging.hamk.ke/login`; at go-live it becomes `https://app.hamk.ke/login`.
