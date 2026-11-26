# Step 7: ship

A static page needs no build. Deploy only the site files (`index.html` and assets), never `review/` or `workflow/`: `review/.bd-capture.json` holds a Better Design upload token.

## Cloudflare (the path that worked on 2026-11-26)

`cf` is logged in (`cf auth whoami`), but its own deploy commands failed for a plain static folder:

- `cf pages deploy <dir>` → "Legacy Pages is not supported in `cf`. To deploy to the new version of Pages on Workers, use `cf deploy` instead."
- `cf deploy` → writes `cloudflare.config.ts`, then demands a dev server in `package.json`, then fails with "Build Output Specification: no root config found at .cloudflare/output/v0/config.json".

What worked: a static-assets Worker deployed by Wrangler, authenticated with cf's existing login (the token is read from cf's config and never printed).

```bash
D=/tmp/<site-name>            # regenerable copy; the folder name is not used for anything
rm -rf $D && mkdir -p $D/public && cp <site>/index.html <site>/*.svg $D/public/
cat > $D/wrangler.jsonc <<'EOF'
{ "name": "<site-name>", "compatibility_date": "2026-11-01", "assets": { "directory": "./public" } }
EOF
cd $D && npm init -y >/dev/null && npm i -D wrangler@latest
rm -rf .cloudflare   # Wrangler refuses to deploy if cf left build output here
CLOUDFLARE_API_TOKEN="$(jq -r .oauth_token ~/Library/Preferences/cloudflare/config/default.json)" \
CLOUDFLARE_ACCOUNT_ID=<id from `cf auth whoami`> npx wrangler deploy
```

Re-check `cf deploy` first on each run; switch back to it when it handles a static folder.

A brand-new `*.workers.dev` hostname can fail TLS ("sslv3 alert handshake failure") for several minutes while its certificate is issued. Poll in the background instead of declaring it broken.

## Vercel

The CLI is logged in, but on 2026-11-26 `vercel deploy --prod` failed with "Your account has been suspended. To reactivate your subscription, add a valid payment method." Only Sebastian can fix billing.

## Gate

1. `curl` the live URL: 200, and `cmp` the served `index.html` against the local file (or grep a unique string such as the footer line).
2. Render the live URL in ego-browser at 1440 and 390 and look at both.
3. Write the URL, the deploy command, any failed route and its exact error in `07-ship.md`.
