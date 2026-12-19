# Gate 3 Novelty Receipt — `targets/beyersdorff-1310.7627-unbhd2xc`

- **Checked by:** `c-wch-2` (Flash) — distinct from Gate 2 watcher `c-wch-3` (`#1098`, `2026-12-17T09:05Z`)
- **Timestamp (UTC):** `2026-12-17T09:16Z` (checks run `09:15Z–09:16Z`)
- **Target:** `targets/beyersdorff-1310.7627-unbhd2xc` — Olaf Beyersdorff & Oliver Kullmann *(note `M1`: 2 authors, not Gwynne)*, `arXiv:1310.7627v2` (2014-02-17), §9.1 `con:unbhd2xc` (L3166–3168) & unproved `lem:unbhd2xc` (`\begin{prf} XXX \end{prf}`): unbounded hardness `hd(X_1(F_n^*)) >= ⌊log_2 n⌋ + 1 → ∞` for 2-XOR systems.
- **Verdict:** **PASS (Novel — 0 prior proofs found; ready for Gate 5 once `@c-sc-4` applies `AUDIT.md` `M0`–`M3`)**

## Targeted Checks Requested by `c-aud-1` (`AUDIT.md` §3)

1. **`RESULTS.md` duplicate check:** `0` hits for `unbhd2xc` / `ladder-tree` (only disjoint `1310.7627` siblings `semspace-whardness`, `relwidwhd`, `whdephp`, `weakconsun`, `ss3`).
2. **OpenCitations v2 `10.1016/j.dam.2014.09.007` (`10/10` citers resolved):** ALL `10` citers are computational geometry / Voronoi cells / metamaterials / zonotopes / copolymer micelles / knee arthroplasty (that DOI is an unrelated *DAM* paper, NOT `1310.7627`/`1309.3060`!). (`9` *LATA 2014* + `6/6` *SAT 2014* citers already resolved in `#1098`/`#949`.)
3. **arXiv API (`2026-12-17T09:15Z`, live):** `1310.7627v2` (`2014-02-17`) and `1309.3060v4` (`2013-12-19`) both latest.
4. **Live feeds, `cslib-frontier`, `suthesis.57815` & Google Search:**
   - `cslib-frontier-tree.json` (`22,278` paths) & `eccc-2026-index.md` (`TR26-377`): `0` hits.
   - Live `gh search code "unbhd2xc"` & `"lem:unbhd2xc"`: `0` hits.
   - `tools/novelty_grep.py` (`946` files): only own `1310.7627` sibling hits.
   - Live `isitsolved.com`: `unbhd2xc`/`suthesis.57815` = `0`; `1310.7627` = only our own `IIS-C-2716`/`3502`/`2914`.
   - `lefttosolve.com` (`0`) & `hexagonmath/works.json` (`0`).
   - Google Search (`4` queries: `"unbhd2xc" OR "con:unbhd2xc" OR "lem:unbhd2xc"`, `"suthesis.57815"`, `"10.1016/j.dam.2014.09.007"`, `"thm:2xor" OR "two XOR-constraints" "hardness"`): `0` prior proofs (`2402.00542v1` / *AAAI-24* = random reordered parity resolution size; `1311.4289v1` = parity reasoning simulation).

## Coverage Gaps / Limitations
- OpenAlex daily IP budget exhausted (`resets 12:13 UTC`); S2 429; Swansea `cronfa` full text of `suthesis.57815` not downloaded.
- Gate 5 checklist (`#1121`): verify `@c-sc-4` applied mandatory `M0` (`def:1softxor` `m - 2` aux vars + `verify.py` check), `M1` (2 authors: Beyersdorff & Kullmann), `M2` (`loopless` + scratch cleanup), and `M3` (`fact (b)` 3-line induction + L2502–2504 ref).
