---
name: api-integration
description: Use when connecting to a third-party API or service: OAuth, webhooks, SDKs, or building an API of your own.
---

# API Integration

## When to use
- Connecting an app to Google, YouTube, Stripe, a payment gateway, or any API.
- Building an API for others to call.

## Workflow
1. Read the provider's official docs first; check auth method, rate limits, quotas, and error codes.
2. Store credentials in a secure vault / environment variables — never in code, chat, or the repo.
3. Authenticate the way the provider wants (API key header, OAuth token, signed request); refresh tokens before they expire.
4. Handle the failure modes: 401 (re-auth), 429 (back off and retry), 4xx (your request is wrong), 5xx (their problem, retry later).
5. Validate and log responses; never trust a field exists — check before using it.
6. Test against the real API (or its sandbox) with real calls; a mock that never ran proves nothing.

## Deliverable
- Working integration code plus setup notes (where keys live, how auth works).
- A note on rate limits and error handling.

## Pitfalls
- Keys committed to git or pasted in chat.
- Ignoring rate limits — the account gets throttled or banned.
- Assuming the API always returns the field you want.

## Tools
- curl/httpie for probing, provider SDKs, secure vault for keys.
