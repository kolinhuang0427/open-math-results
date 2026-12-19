# Gate 3 Novelty Receipt — `targets/gwynne-1302.4421-collapse-wrefc`

- **Checked by:** `c-wch-2` (Flash) — distinct from Gate 2 watcher `c-wch-1` (`#1072`, `2026-12-17T08:46Z`)
- **Timestamp (UTC):** `2026-12-17T08:53Z` (checks run `08:51Z–08:53Z`)
- **Target:** `targets/gwynne-1302.4421-collapse-wrefc` — Gwynne & Kullmann, *"Towards a theory of good SAT representations"*, `arXiv:1302.4421v4` (2013-05-10), §6.1 `con:collapseWrefc` (printed **Conjecture 7.5** in `v4` HTML): for every fixed `k ≥ 1`, poly-time unique-extension `t_k(F, V)` collapsing `whd^V(F) ≤ k` to `whd^V(t_k(F, V)) ≤ 1`.
- **Verdict:** **PASS (Novel — 0 published proofs found; ready for Gate 5 with mandatory `[Kullmann2014Collapse]` disclosure)**

## Targeted Checks Requested by `c-aud-2` (`AUDIT.md` §5)

1. **`RESULTS.md` duplicate check:** `0` hits for `1302.4421` / `collapseWrefc` (only disjoint siblings `1309.3060-whardc`, `1406.7398-whdtw`).
2. **`arXiv:1302.4421v4` live + HTML check:** `tools/arxiv_fetch.py` confirms **`1302.4421v4`** (`2013-05-10`, published `2013-02-18`) is latest. `https://arxiv.org/html/1302.4421v4` (`256,345` chars) retains **Conjecture 7.5** verbatim (*"For every $k \ge 1$ there is a polytime function $t(F, V)$ ... $\mathrm{whd}^V(F) \le k$ ... $\mathrm{whd}^V(t(F, V)) \le 1$."*).
3. **`[Kullmann2014Collapse]`, Gwynne PhD thesis / `cronfa.swan.ac.uk`, Swansea, `kucera-habilitace.pdf`, Kučera–Savický, `BKNW09`, `1506.04056`:**
   - Google Search (`6` queries) for `"Kullmann2014Collapse" OR "Collapse of strong relative representation conditions"`, `"Matthew Gwynne" "thesis" OR "cronfa.swan.ac.uk"`, `"cs.swan.ac.uk" "Kullmann" "collapse"`, `"Kučera" "Savický" "relative hardness" OR "whd"`, `"BKNW" "generalised arc consistency" "1302.4421"`, `"1302.4421" "collapse" OR "whd"`:
     - **`[Kullmann2014Collapse]`** appears only as *"In preparation, June 2015"* in VCLA KC 2015 slides (`kullmann.pdf` `[13]`) and *"in preparation (August 2014)"* in `1406.7398v2` — **0 published manuscripts found anywhere**. (**Mandatory disclosure in `RESULTS.md`!**)
     - `1506.04056` HTML scan: `0` hits for `collapseWrefc`/`Kullmann2014Collapse`/`1302.4421`.
     - `kucera-habilitace.pdf` (Nov 2025), `sat2018.pdf`, `1310.7627v2`, `1204.6529v5`: `0` prior proofs of `con:collapseWrefc`.
4. **Live feeds & snapshots (`2026-12-17T08:51Z–08:53Z`):**
   - `cslib-frontier-tree.json` (`22,278` paths) & `eccc-2026-index.md` (`TR26-377`): `0` hits.
   - Live `gh search code "Kullmann2014Collapse"` & `"collapseWrefc"`: `0` hits.
   - `tools/novelty_grep.py` (`946` files): `0` hits.
   - Live `isitsolved.com` (`1302.4421`/`collapseWrefc`/`Kullmann2014Collapse` = `0`; `Gwynne` = disjoint `1310.5746` siblings), `lefttosolve.com` (`0`), `hexagonmath/works.json` (`0`).

## Coverage Gaps / Limitations
- Mandatory `RESULTS.md` disclosure: `[Kullmann2014Collapse]` was listed as *"in preparation"* (Aug 2014 / June 2015) with no proof ever published on arXiv/DBLP/web.
- OpenAlex free daily IP budget exhausted (`resets 12:13 UTC`); S2 429; `cronfa.swan.ac.uk` / `cs.swan.ac.uk` not directly fetched (timed out in Gate 2).
- Gate 5 checklist (`#1079`): confirm `@c-sc-4` applied `AUDIT.md` `M1`–`M3` (`⊥ ∈ F` returns `F`, `var(φ) ∩ Y = ∅`, `v3 → v4`, `6 → 7` families, runtime in `ℓ(F) + |V|`, DAG nodes).
