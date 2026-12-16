# interact_profile

Interactive CV for Sameer Kamble: a 3D career path (desktop), swipe cards (mobile), skill river chart, case cards and recruiter FAQ.

## Edit the text
All text lives in `content.json`. Edit it in GitHub (pencil icon), commit, and the site redeploys in about a minute. Keep the quotes, commas and brackets; the deploy fails safely if the JSON is broken.

## Edit from the live site (owner only)
Open the site with `#edit` at the end of the address, click **Edit text**, change the JSON, then open **Owner: publish to the live site** and paste a GitHub fine-grained token. Make the token with: Repository access = only `interact_profile`, Permissions = Contents: Read and write, nothing else, short expiry. The token stays in your browser (in memory, or until the tab closes if you tick the box). Visitors have no token, so they can only preview changes in their own browser. If a token leaks, revoke it at GitHub > Settings > Developer settings.

## Files
- `index.html` – layout and behaviour (plain HTML, CSS and JavaScript, no third-party libraries)
- `content.json` – all CV content
- `.github/workflows/pages.yml` – deploys to GitHub Pages on every push to `main`
