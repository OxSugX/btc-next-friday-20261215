# Build plan — Bitcoin Next Friday: One Number, One Reason

Gate: `/output/entry.txt` UTF-8, 1–160 characters, not only whitespace.
Judge: one exact dated BTC USD number + single concrete market reason,
clarity, signal over hype (head-to-head, no tie).

Evidence checked 15 Dec 2026 (Tue); next Friday = 18 Dec 2026:
- BTC ~$45,268–$45,329, down ~3.4% in 24h; intraday low ~$43,666.
- Fed hiked 25bp on 9 Dec to 4.00–4.25%, signalling more 2027 hikes.
- US spot BTC ETFs: three straight outflow sessions, -$289M on 14 Dec
  (Farside via press), after a brief inflow week.
- Friday 18 Dec also has triple witching — de-risking pressure, but the
  line keeps ONE reason (ETF outflows) per the brief.

Call: $43,850 close on Friday Dec 18 — a retest of today's low zone,
driven by persistent ETF selling into bounces.

Program: stdlib-only main.py, reads MAKEFUN_OUTPUT_DIR (fallback /output),
chmods any directory it creates to 0755 immediately, writes entry.txt
(148 chars, no trailing newline), deterministic.
