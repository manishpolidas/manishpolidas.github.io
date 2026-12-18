# Tiny HYD: notes for coding agents

`CLAUDE.md` is the project's guide: how to run and check it, where Hyderabad's settings live, and the rules. Read it
first; it applies to every agent.

## Deploying (Cloudflare)

- The Worker is `tiny-hyd` (`worker/wrangler.toml`). Deploy only with the owner's explicit yes, through
  `node tools/deploy/deploy.mjs --yes` from committed `main`, then `node tools/deploy/verify.mjs` with `SITE_URL` set.
- Never upload other builds to it (`wrangler versions upload`, `wrangler deploy --assets`): a new version takes its
  secrets from the Worker's latest version, so a stray upload can make the next deploy lose the feed keys.
- Rollback: `npx wrangler rollback <version>`. Never delete the Worker or its Durable Object namespace.
- Keys and tokens are never printed, committed or put on the page.
