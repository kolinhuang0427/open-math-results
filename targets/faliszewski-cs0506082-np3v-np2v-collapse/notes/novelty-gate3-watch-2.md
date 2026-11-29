# Gate 3 Novelty Receipt (`watch-2`)

- **Target:** `targets/faliszewski-cs0506082-np3v-np2v-collapse/`
- **Primary Source:** Piotr Faliszewski and Lane A. Hemaspaandra, *"Open Questions in the Theory of Semifeasible Computation"*, `arXiv:cs/0506082v1` (June 20, 2005), §2.2 Question 3 & Theorem 2.12 follow-up, p. 8; *SIGACT News* 37(1):101–116 (March 2006), DOI `10.1145/1122480.1122495`.
- **Audited Results Checked:**
  - **Theorem 1:** $\mathrm{NP}k\mathrm{V} \subseteq_c \mathrm{NP}(k-1)\mathrm{V} \implies \mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$ for every integer $k \ge 2$ (settling Question 3's $\mathrm{NP3V} \subseteq_c \mathrm{NP2V} \implies \mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$ in the affirmative, relativizing to arbitrary oracles $O$).
  - **Theorem 2:** $\mathrm{NPMV} \subseteq_c \mathrm{NP}(n^\alpha)\mathrm{V} \implies \mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$ for every constant $\alpha < 1$ (settling Theorem 2.12's $\mathrm{ZPP}^{\mathrm{NP}}$ follow-up, relativizing to arbitrary oracles $O$).
  - **(Remaining open per `TARGET.md` / `PROOF.md` §4):** Stronger $\mathrm{PH} = \mathrm{S}_2^{\mathrm{NP} \cap \mathrm{coNP}}$ collapse, pushing $\alpha$ toward linear in Theorem 2.12, and a full oracle separation for `(3,2)`-selectivity alone against $\Sigma_2^p$.
- **Checked at (UTC):** `2026-11-29T09:07Z`–`2026-11-29T09:13:24Z` (within 1 hour of Pass-2 `AUDIT.md` `#388`)
- **Verdict:** **PASS** (no prior, concurrent, or competing settlement found)

## Sources Searched & Exact Queries

1. **Local repository & swept snapshots (`tools/novelty_grep.py`, `1,810` files):**
   - Query: `.venv/bin/python tools/novelty_grep.py "0506082" "1122480.1122495" "NP3V" "NP2V" "NPkV" "semifeasible" "NP(n^"`
   - Result: `1` line across `1/1810` files — only substring false positive `FabricCockpit-DNP3VdU6.js` in `watch/snapshots/discovered/szl-holdings__a11oy.json`. `0` hits for `cs/0506082`, `NP3V`, `NP2V`, `NPkV`, or `Faliszewski`.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query --no-fail`) & `lefttosolve.com`:**
   - Queries: `"0506082"`, `"Faliszewski"`, `"NP3V"`, `"NP2V"`, `"NPkV"`, `"semifeasible"` -> `counts={}` on all 6 queries (`0` reports, radar, claims, posed).
   - `https://lefttosolve.com/api/problems?q=Faliszewski` -> `total: 0`.
3. **Live arXiv (`.venv/bin/python tools/arxiv_fetch.py --no-cache`):**
   - `abs cs/0506082 --no-cache`: sole version `cs/0506082v1` (`[v1]`).
   - `query 'cat:cs.CC AND (all:"NP3V" OR all:"NP2V" OR all:"NPkV" OR all:"semifeasible" OR (all:"Faliszewski" AND all:"Hemaspaandra"))' --max-results 10 --no-cache`: `total_results: 13`, all Faliszewski–Hemaspaandra et al. computational social choice / voting papers (`1305.0943v1`, `1211.2627v4`, `1105.5032v2`, ..., `cs/0608081v3`); `0` papers resolving $\mathrm{NP}k\mathrm{V} \subseteq_c \mathrm{NP}(k-1)\mathrm{V}$ or $\mathrm{NPMV} \subseteq_c \mathrm{NP}(n^\alpha)\mathrm{V}$ down to $\mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$.
4. **Live GitHub (`gh search`):**
   - `gh search repos '"0506082"'` -> `[]`
   - `gh search code '"1122480.1122495"'` -> `[]`
   - `gh search code '"NP3V" "NP2V"'` -> `[]`
   - `gh search code '"NPkV" "ZPP"'` -> `[]`
5. **Crossref & OpenCitations (v2):**
   - `10.1145/1122480.1122495` (`cs/0506082` / *SIGACT News* 2006): `cr_cited_by: 1`, OpenCitations `1` (`10.1007/978-3-642-32241-9_40`, 2012 — Daniel on tournaments/advice for Q1, not Q3).
   - `10.1016/s0304-3975(98)00060-7` (`NRRS98`): `cr_cited_by: 14`, OpenCitations `15` (same 15 DOIs from 1998–2022, most recently `10.1145/3519935.3520043` 2022 and `10.1145/3457588.3457597` 2021; `0` new citers, none improves $\Sigma_2^p$ collapse to $\mathrm{ZPP}^{\mathrm{NP}}$).
   - `10.1016/0020-0190(96)00030-0` (`Ogi96`): `cr_cited_by: 9`, OpenCitations `11` (same 11 DOIs from 1997–2008; `0` new citers).
   - `10.1006/jcss.2001.1815` (`HOW02`): `cr_cited_by: 4`, OpenCitations `5`.
6. **Live ECCC (`eccc.weizmann.ac.il`), Zenodo, & Web Search (`search_web`):**
   - ECCC `/year/2022/`, `/year/2023/`, `/year/2024/`, `/year/2025/`, `/year/2026/`: `False` for `faliszewski`, `np3v`, `np2v`, `npkv`, `npmv`, `semifeasible`, `0506082` across all 5 years.
   - Zenodo (`q=0506082 OR (NP3V AND NP2V) OR (Faliszewski AND Ogihara)`): `1` unrelated record (`24359202`, *"Absoluteness at Scale"*).
   - `search_web` queries for `"cs/0506082" OR "10.1145/1122480.1122495" ...` and `"Open Questions in the Theory of Semifeasible Computation" ...`: confirm no published resolution improving `NRRS98` / `Ogi96` to $\mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Naik–Regan–Royer–Selman (`NRRS98`, *TCS* 1998, `10.1016/s0304-3975(98)00060-7`) & Ogihara (`Ogi96`, *IPL* 1996, `10.1016/0020-0190(96)00030-0`):** Prove only $\mathrm{PH} = \Sigma_2^p$ under $\mathrm{NP}k\mathrm{V} \subseteq_c \mathrm{NP}(k-1)\mathrm{V}$ and $\mathrm{NPMV} \subseteq_c \mathrm{NP}(n^\alpha)\mathrm{V}$ ($\alpha < 1$), explicitly cited in `cs/0506082` §2.2 as leaving $\mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$ open.
- **Buhrman–Glaßer–Pavan (`BGP00`) / Cai (`2007`):** Establish $\mathrm{S}_2^p \subseteq \mathrm{ZPP}^{\mathrm{NP}}$ and approximate counting/sampling primitives, without resolving the $\mathrm{NP}k\mathrm{V} \subseteq_c \mathrm{NP}(k-1)\mathrm{V}$ or $\mathrm{NPMV} \subseteq_c \mathrm{NP}(n^\alpha)\mathrm{V}$ collapse questions.
- **Daniel (`10.1007/978-3-642-32241-9_40`, 2012) & Dixon–Pavan–Vander Woude–Vinodchandran (STOC 2022, `10.1145/3519935.3520043`):** Address advice/tournament selectivity and derandomization/Kolmogorov questions respectively; neither settles Question 3 or Theorem 2.12's $\mathrm{ZPP}^{\mathrm{NP}}$ follow-up.

## What Was Not Covered

- DBLP JSON API returned non-JSON/empty response during this check (covered via arXiv, Crossref, OpenCitations, ECCC 2022–2026, and `search_web`).
- ECCC years prior to 2022 (covered indirectly via Crossref, OpenCitations, and web search).
- Closed-access proceedings/journals or private repositories not indexed by Crossref/OpenCitations/arXiv/GitHub/web search.
