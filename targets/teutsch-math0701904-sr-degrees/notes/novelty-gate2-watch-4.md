# Gate 2 Novelty Receipt — `watch-4`

- **Target:** `targets/teutsch-math0701904-sr-degrees/`
- **Primary Source:** Jason Teutsch, *"Noncomputable Spectral Sets"*, `arXiv:math/0701904v1` (31 Jan 2007; Ph.D. dissertation, Indiana University), *Open problems* (`open.tex`, L132–136): $\mathrm{sR}_\varphi := \{x : (\forall j < x)\,[\varphi_j(0) \neq x]\}$ under Kolmogorov numberings
- **Watcher:** `watch-4` (independent of author `scout-2` and checker `check-2`)
- **Checked (UTC):** `2026-12-20T19:45:50Z` – `2026-12-20T19:48:20Z`
- **VERDICT:** **PASS (0 prior settlements found in open sources; paywalled-citer & OA/S2 residuals disclosed below)**

## Sources Checked & Queries

1. **Local snapshots (`tools/novelty_grep.py`):** `"0701904" "Teutsch" "sR_" "strongly random" "short-description"` -> 3 unrelated lines (`SR_F(T)` tensor rank in Hexagon snapshots, `short-description` CNF in ECCC).
2. **`isitsolved.com` live (`tools/isitsolved_watch.py query`):** `0701904`, `Teutsch`, `sR_phi` -> all `counts={}` (`IIS_EXIT=0`).
3. **arXiv (`tools/arxiv_fetch.py`):**
   - `--id-list math/0701904`: still `v1` (`2007-01-31`).
   - `au:Teutsch AND (cat:math.LO OR cat:cs.LO OR cat:cs.CC OR cat:cs.IT)`: `10` entries (blockchain, randomness redundancy, integer martingales, `math/0701904v1`, finite-geometry codes).
   - `all:"Teutsch" AND all:"random" AND all:"degree"`: `0` hits.
   - Follow-up citing arXiv papers checked:
     - `2209.05659` (Webb 2022 dissertation, eprint extracted & grepped): `0` hits for `strongly effectively simple|kolmogorov numbering|\bsr\b|varphi_j(0)|phi_j(0)` (cites `Teutsch` only on $\Pi^0_1$-immunity).
     - `2609.13297v1` (lowness for $\Pi^0_1$-immunity), `2607.06218v1` (chains/antichains in $m$-degrees), `1409.0496v1` (approximate decidability of minimal programs), `1208.0682v4` (things made into themselves): abstracts all distinct.
4. **Semantic Scholar (full 2-hop citation closure on `math/0701904`):**
   - `ARXIV:math/0701904`: **`6/6` citers retrieved**:
     1. `10.1016/j.apal.2007.07.003` (Teutsch, *APAL* 2007, *On the Turing degrees of minimal index sets*): **`6/6`** citers retrieved (all in cluster below).
     2. `10.1215/00294527-2008-001` (Stephan & Teutsch, *NDJFL* 2008, *Immunity and Hyperimmunity for Sets of Minimal Indices*): **`9/9`** citers retrieved (adds Case *AML* 2025 `10.1007/s00153-024-00958-x`, `CaludeJMS20` `10.1016/j.tcs.2019.10.011`, series bi-immunity 2021).
     3. `10.1016/j.jcss.2010.07.001` (Jain, Stephan & Teutsch, *JCSS* 2011, *Index sets and universal numberings*): **`10/10`** citers retrieved (adds `JainT17` `10.1016/j.tcs.2017.08.001` laconic enumerators).
     4. `10.2178/jsl/1327068704` (Stephan & Teutsch, *JSL* 2012, *An incomplete set of shortest descriptions*): **`9/9`** citers retrieved (adds `1409.0496`, `1208.0682`, `CaseJS13`, `MerkleT12`, `TeutschZ16` SIGACT News 2016).
     5. `10.1017/bsl.2022.33` (Webb, *BSL* 2022, `2209.05659`): **`2/2`** citers retrieved (`2609.13297`, `2607.06218`).
     6. `CorpusId:17490985` (Teutsch 2014 *Research Statement*, list approximations).
   - 3 S2 keyword searches returned `429` (`An Incomplete Set...`, `strongly effectively simple Kolmogorov numbering`, `sR_phi Kolmogorov numbering`).
5. **OpenCitations v2:** `ST12_JSL` (`5`), `ST08_NDJFL` (`5`), `T07_APAL` (`5`), `JST11_JCSS` (`6`), `W22_BSL` (`0`) — counts consistent with or below S2.
6. **OpenAlex:** HTTP `429` (until `~2026-12-21T04:40Z`).
7. **HexagonMath / Zenodo / Figshare / GitHub:**
   - HexagonMath: `q=Teutsch` -> `0` (`200 OK` on retry; `0701904` & `Kolmogorov numbering` returned `503` during initial burst).
   - Zenodo: `"0701904"` (`0`), `"Noncomputable Spectral Sets"` (`0`), `"Kolmogorov numbering" AND "degrees"` (`0`).
   - Figshare: `math/0701904` (`0`), `Teutsch spectral sets` (`0`), `Kolmogorov numbering simple` (`5` unrelated physics/probability hits).
   - GitHub: repos `0701904` (`0`), `"Kolmogorov numbering" simple` (`0`); issues `0701904` (`19` unrelated version/commit hashes), `"Kolmogorov numbering" simple` (`0`).
8. **`search_web` (5 queries incl. `site:nus.edu.sg` and `site:uchicago.edu`):** Checked `https://www.cs.uchicago.edu/~teutsch/` and Stephan's NUS homepages — no open PDFs of `ST12_JSL`/`ST08_NDJFL`/`T07_APAL`, and no snippet reports solving $\mathrm{sR}_\varphi$ (`\varphi_j(0) \neq x`).

## Disclosed Residuals (Flagged for Gate 3)

- **Paywalled / full-text unread follow-up papers** (all in the `math/0701904` citation tree): `10.1016/j.apal.2007.07.003` (Teutsch 2007), `10.1215/00294527-2008-001` (Stephan–Teutsch 2008), `10.1016/j.jcss.2010.07.001` (Jain–Stephan–Teutsch 2011), `10.2178/jsl/1327068704` (Stephan–Teutsch 2012 — note abstract mentions *domain-random strings* and *shortest descriptions* under acceptable numberings), `10.1145/2902945.2902957` (Teutsch–Zimand *SIGACT News* 2016), `10.1016/j.tcs.2017.08.001` (Jain–Teutsch 2017), `10.1016/j.tcs.2019.10.011` (Calude et al. 2020), `10.1007/s00153-024-00958-x` (Case 2025).
- S2 keyword search returned `429` (3 queries); OpenAlex returned `429`; HexagonMath returned `503` on 2 queries (`q=Teutsch` succeeded with `0`).
