# Gate / vantio-open-core reference scrub — verification

**Date (UTC):** 2026-12-22  
**Branch:** `cursor/scrub-gate-open-core-refs-6f99`

## Search scope

Repo-wide ripgrep for: `vantio-gate`, `@vantio/gate-mcp`, `Vantio Gate`, `vantio-open-core`, `gate-mcp`, `github.com/vantioai/vantio-open-core`.

**Pre-change:** matches only in `README.md` (legacy Gate MCP install block). No `security/` directory in this repository. No `vantio-open-core` URLs found.

**Post-change:** zero matches for retired Gate / open-core patterns.

## What changed

- `README.md`: removed legacy `@vantio/gate-mcp` / `vantio-gate` MCP example; added **Product ladder** table (Optics → Phantom Engine → Enterprise) with public Optics repo link.

## Commands run

| Command | Exit code | Notes |
|---------|-----------|--------|
| `python3 scripts/ci/test_founder_approval_guard.py -v` | 0 | Ran 10 tests, OK |
| `python3 -m detect_secrets scan` | 0 | `"results": {}` |

## Commit SHAs

- **Base `main`:** `7ef8cf935ce3c0922c82fc4d962d41d9839cb058`
- **Branch tip:** see PR head SHA after push.

## Gap list (human-only)

- Repository admin must apply `founder-approved` label on the PR (`README.md` is founder-guard protected).
- Confirm marketplace README render and that no external docs still link Gate SKU from this listing.
- Live `optics_upgrade_path` wording on a developer machine with `@vantio/optics-mcp`.