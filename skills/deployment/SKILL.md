---
name: deployment
description: Use when putting a site or app live: hosting, domains, DNS, CI/CD, environment variables, or fixing a broken deploy.
---

# Deployment & Hosting

## When to use
- A site or app needs to go live or be updated.
- A deploy fails, a domain does not resolve, or the live site is down.

## Workflow
1. Confirm what is being deployed (repo, branch, build command) and where it lives now.
2. Check the build locally first; a build that fails locally will fail on the host.
3. Set environment variables on the host, never in the repo; check they are present before deploying.
4. Deploy, then verify live: open the real URL, check the main pages, and check the logs for errors.
5. For domains/DNS: confirm the records (A/CNAME) and wait for propagation; do not change the domain config to fix a code problem.
6. If a deploy breaks the live site, roll back to the last good deployment first, then diagnose.

## Deliverable
- A live, verified URL plus a note of host, branch, and env vars set.
- Or a diagnosis: what failed, why, and the fix.

## Pitfalls
- Changing DNS/domain settings to fix a broken build — check the repo and build logs first.
- Secrets in the repo or in build logs.
- Deploying without verifying the live URL afterwards.

## Tools
- Vercel/Netlify/Render, DNS on Cloudflare/registrar, host logs.
