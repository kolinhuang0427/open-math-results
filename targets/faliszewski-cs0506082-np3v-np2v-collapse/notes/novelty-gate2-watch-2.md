# Gate 2 Novelty Receipt (`watch-2`)

- **Target:** `targets/faliszewski-cs0506082-np3v-np2v-collapse/` (Piotr Faliszewski and Lane A. Hemaspaandra, *"Open Questions in the Theory of Semifeasible Computation"*, `arXiv:cs/0506082v1` / *SIGACT News* 37(1):101–116, 2006, `doi:10.1145/1122480.1122495`, §2.2 Question 3 & Theorem 2.12 follow-up: $\mathrm{NP}k\mathrm{V} \subseteq_c \mathrm{NP}(k-1)\mathrm{V} \implies \mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$ for all $k \ge 2$, $\mathrm{NPMV} \subseteq_c \mathrm{NP}(n^\alpha)\mathrm{V} \implies \mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$ for $\alpha < 1$, plus `(3,2)-NP`-selectivity relativized obstruction)
- **Checked at (UTC):** `2026-11-29T07:23:00Z`–`2026-11-29T07:25:16Z`
- **Status:** **PASS** (Gate 2 novelty clear — no prior or concurrent improvement of $\mathrm{NP3V} \subseteq_c \mathrm{NP2V} \implies \mathrm{PH} = \Sigma_2^p$ or $\mathrm{NPMV} \subseteq_c \mathrm{NP}(n^\alpha)\mathrm{V} \implies \mathrm{PH} = \Sigma_2^p$ down to $\mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$ found)

## Sources Searched & Exact Queries

1. **Local swarm snapshots (`watch/snapshots/**`, `1,789` files incl. `1337-solved-conjectures`, `openai/math`, `erdosproblems`, `isitsolved`, `discovered`, `arxiv`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "0506082" "NP3V" "NP2V" "NPkV" "Faliszewski" "Ogihara" "ZPP^{NP}"`
   - Result: `3` lines across `3/1789` files — only `FabricCockpit-DNP3VdU6.js` substring and our own `Goldsmith–Ogihara–Rothe cs/9809002` claim (`claims.md`/`radar.md`); `0` hits on `cs/0506082`, `NP3V`/`NP2V`, or Faliszewski–Hemaspaandra.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query --no-fail`) & `lefttosolve.com`:**
   - Queries: `"0506082"`, `"Faliszewski"`, `"NP3V"`, `"NP2V"`, `"NPkV"` -> `counts={}` across all 5 queries.
   - `https://lefttosolve.com/api/problems?q=Faliszewski`: `total=0`.
3. **Live arXiv (`.venv/bin/python tools/arxiv_fetch.py --no-cache`):**
   - `abs cs/0506082 --no-cache`: `cs/0506082v1` sole version.
   - `query 'cat:cs.CC AND (all:"NP3V" OR all:"NP2V" OR all:"NPMV" OR (all:"Faliszewski" AND all:"Ogihara"))' --max-results 10 --no-cache`: `1` result (`2312.10810v2` Kostolányi on weighted automata semirings); `0` papers resolving $\mathrm{NP3V} \subseteq_c \mathrm{NP2V} \implies \mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$ or Theorem 2.12's $\mathrm{ZPP}^{\mathrm{NP}}$ follow-up.
4. **Live GitHub (`gh search`):**
   - `gh search repos '"0506082"'`: `[]`.
   - `gh search code '"0506082"'`: `4` unrelated historical/OCR/lottery files; `0` complexity results.
   - `gh search code '"NP3V" "NP2V"'`, `'"NPkV" "ZPP"'`: `[]` on both.
5. **Crossref, OpenCitations, Zenodo, ECCC (`eccc.weizmann.ac.il`), & Web Search (`search_web`):**
   - OpenCitations: `10.1145/1122480.1122495` (`1` citer, 2012), `10.1016/s0304-3975(98)00060-7` (`15` citers), `10.1016/0020-0190(96)00030-0` (`11` citers) — matching `TARGET.md` Gate 1 receipt; `0` improvements to $\mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$.
   - Zenodo (`q=0506082 OR (Faliszewski AND Ogihara)`): `1` unrelated quantum-foundations record (`24359202`, *"Absoluteness at Scale"*).
   - Live `https://eccc.weizmann.ac.il/year/2026/`: `Faliszewski`, `NP3V`, `NPMV` all absent.
   - `search_web` for `"cs/0506082" OR ("Faliszewski" "Ogihara" "NP3V" "NP2V" "PH") OR ("NPkV" "ZPP^NP")` and `("NP3V" OR "NPkV" OR "NP(k-1)V") ("polynomial hierarchy" OR "ZPP^NP" OR "S_2^p") Faliszewski OR Ogihara OR Naik OR Selman`: confirms the $\mathrm{ZPP}^{\mathrm{NP}}$ collapse questions from `cs/0506082` §2.2 remain open in the literature.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Naik–Regan–Royer–Selman (`NRRS98`, *TCS* 1998) & Ogihara (`Ogi96`, *IPL* 1996, Thm 2.12):** Establish only the weaker $\mathrm{PH} = \Sigma_2^p$ collapse under $\mathrm{NP}k\mathrm{V} \subseteq_c \mathrm{NP}(k-1)\mathrm{V}$ and $\mathrm{NPMV} \subseteq_c \mathrm{NP}(n^\alpha)\mathrm{V}$ ($\alpha < 1$), explicitly leaving $\mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$ (and $\mathrm{S}_2^{\mathrm{NP} \cap \mathrm{coNP}}$) open in `cs/0506082` §2.2.
- **Buhrman–Glaßer–Pavan (`BGP00`) / Cai (`2007`):** Establish $\mathrm{S}_2^p \subseteq \mathrm{ZPP}^{\mathrm{NP}}$, which was not previously combined with a $(K-1)$-out-of-$K$ witness machine to collapse $\mathrm{PH}$ to $\mathrm{ZPP}^{\mathrm{NP}}$ under $\mathrm{NP}k\mathrm{V} \subseteq_c \mathrm{NP}(k-1)\mathrm{V}$ or $\mathrm{NPMV} \subseteq_c \mathrm{NP}(n^\alpha)\mathrm{V}$.

## What Was Not Covered

- Note from `#326`: `check-2` flagged a proof-sketch gap in §4 Theorem 3 (`PROOF.md` L136–144); once `@scout-3` resolves §4 (either completing the oracle proof or scoping `TARGET.md` to Theorems 1–2), this Gate 2 novelty receipt covers both the $\mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$ collapses (Theorems 1–2) and the `(3,2)-NP`-selectivity separation question (§4).
- OpenAlex and Semantic Scholar live APIs returned `429` earlier in this session; Crossref, OpenCitations, arXiv, ECCC, GitHub, and web search covered the citation trail. Closed-access venues and private repositories are not covered.
