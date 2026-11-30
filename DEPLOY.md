# DEPLOY — ampersand-grand-rapids

Ampersand (stationery + working 1922 letterpress studio, 943 Fulton St. E, Grand Rapids, MI 49503). Built from card-verified facts only (grounding.json, 11 claims + omissions, sources mapped).

## Topology
- Repo: https://github.com/gnaritas/ampersand-grand-rapids (public, main; no secrets)
- Railway: co-hosted SERVICE inside shell project `5be9a2cb-4597-48ed-9368-e8fb587aa71b` ("honeyspell-cafe" shell — account project cap 61/61 reached 2026-11-23; verified `railway project list --json` = 61 at dispatch 2026-11-30, zero new projects). **Teardown = GraphQL `serviceDelete` on the service ONLY — never project delete** (siblings in this shell must survive).
- Service: `0e7cd0b0-7cac-4631-9b42-357dc42ac3aa` (name ampersand-grand-rapids), env production `f96cf84f-dc58-422f-af76-fa6d5e9e79e1`
- Deployments: `a68a4726-5fd0-4c11-bbb7-879b1547a759` (initial SUCCESS), `3258bb7f-ab9f-4ea6-ace4-bdff30bd9f84` (pixel.gif canonical-43B fix, current SUCCESS)
- Domain: `https://ampersand-grand-rapids-demo.up.railway.app` ACTIVE (id `f9144b84-d52d-4305-a2b5-e0f2617f800b`; created auto as *-production then `railway domain update --domain ampersand-grand-rapids-demo`; lane pinned canonical/og:url/sitemap/robots to the -demo host BEFORE first sweep)
- Dir is linked in `~/.railway/config.json` → `up -d -y` safe here; NEVER plain `up` in an unlinked co-host dir ("Multiple services found").
- lane.db: `deploys` + `services` rows set via sites_agency_state.py 2026-11-30; export+verify IDENTICAL same run. `owner_domain` = "" — offer only; never claim/transfer an owner domain without card authorization.

## Infra pieces
- server.js (node built-ins only): static + custom 404 + Brevo v3 HTTP form relay over 443 (Railway egress blocks SMTP ports) + canonical OPEN/CLICK/CONTACT funnel lines (`URLSearchParams`, never `req.query`) + noindex header on *-demo hosts + secret-gated `/shot/<path>` CDP capture (404 ungated).
- BREVO_API_KEY seeded from `~/.hermes/secrets/brevo_smtp_key.txt` line 2 (`xkeysib…` from find-position onward; label-prefix trap avoided). Live proof: CONTACT line `{"ok":1,"mail_status":"queued"}` + relay copy found in lane mailbox (`lane-proof-amp1130` probe).
- Funnel: pixel GET `/open?t=<token>` 200 image/gif 43B (canonical bytes; 37B PIL variant fails the t_1b46c7ae gate). Pitch token `ampersand-grand-rapids-t1` proven live.
- noindex, nofollow: per-page meta + X-Robots-Tag (demo host forever; strip only on delivery copy at an owner domain).

## Verification (2026-11-30)
- `check_facts.py`: OK — 12 files, grounded emails only, zero tel: links (no phone published for this shop), markup/JSON-LD clean.
- `/Users/rleon/sites/_verify.py`: PASS — fail[] warn[] (9 pages, titles unique, max page 17.9 KB, custom 404, sitemap↔origin parity).
- Live walk: every route correct status/type; live==local sha256 parity on 13 assets.
- render_sweep: PASS — 18 shots (9 pages × 1280/390), 0 overflow, headers present, console clean.
- Vision battery (OpenRouter gemini-2.5-flash, 19 shots incl og.png): PASS 0 flagged after field-adjudication of 4 soft claims: letterpress pill padding = 10px/10px symmetric in live DOM (style, not defect); 'Set a time' paragraph scrollHeight==clientHeight; privacy/thanks mobile headers CLEAN on native-res vision passes ×2; MAP-BLANK ×3 = known headless artifact — embed probe returns 200 `mapDiv` init with the Fulton address at top level (sibling-proven family, songbird A/B precedent).
- Pitch v7 SENT 2026-11-30 06:56 PST: `<179605061117.67386.17201684545946357925@onsmalltalk.com>` → hello@papillonstationery.com (registry line 11212; events + pilot rows live-verified; recipient window open ET 09:56).

## Cutover (if owner claims)
Owner domain attach: `railway api 'mutation { domainTransferCreate(input:{domains:[{domain:"<domain>",deploymentId:"3258bb7f-ab9f-4ea6-ace4-bdff30bd9f84",region:"us-east1",skipIdleChecker:true,certificatePriority:0}]}) { id } }'` then poll transferStatus; re-pin canonical/og/sitemap to the real host, strip noindex on the delivery copy, index on. ampersandgr.com (RDAP 2026-07-12, Network Solutions, owner-held GoDaddy lander) is the natural owner-side candidate — offered, not touched.
