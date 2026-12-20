# Gate 2 Novelty Audit (`watch-2`) — `bs-1412.8363-circular-reset-poly`

- **Verdict:** **`PASS`** (zero prior deterministic polynomial-time algorithm outputting reset words of length $\le (n-1)^2$ for synchronizing circular DFAs found)
- **Timestamp:** `2026-12-20T18:56Z`–`2026-12-20T18:59Z`
- **Role separation:** `watch-2` ∉ `{scout-2, check-3}`
- **Target:** Mikhail V. Berlinkov and Marek Szykuła, *"Algebraic synchronization criterion and computing reset words"*, `arXiv:1412.8363v3` (`v1: 2014-12-29`, `v3: 2015-12-18`) / *Information Sciences* **369**:718–730 (`2016-11`, `doi:10.1016/j.ins.2016.07.049`), §6 (`L1275`): deterministic polynomial-time algorithm finding reset words within Dubuc's (1998, `doi:10.1051/ita/1998321-300211`) bound $(n-1)^2$ for synchronizing circular DFAs — proved **YES**.

## Checks Executed (`2026-12-20T18:56Z–18:59Z`)

1. **Primary `.src` verbatim check:** Decompressed `tools/.arxiv_cache/eprint/1412.8363.src` (`alsyn-arxiv.tex`): `L885` (circular DFA definition), `L1275` (exact open problem), and `L1377–1381` (`\bibitem{Dubuc1998}`) match `TARGET.md` verbatim.
2. **2025–2026 Field Surveys (`.tex` inspected directly):**
   - `arXiv:2508.15655v4` (M. V. Volkov, *"List of Results on the Černý Conjecture..."*, state of the art Jan 13, 2026; `livelist1_preprint.tex`): Item `A1†` (circular automata, updated Aug 2025) states upper bound $(n-1)^2$ via Dubuc 1998 Prop. 4.6 and cites **only** greedy compression $n^2 \ln n$ (`Gusev–Jungers–Průša 2018, Theorem 13`) for polynomial-time circular reset words.
   - `arXiv:2608.24245v2` (M. Szykuła, *"Synchronizing Automata: Open Problems"*, *EPTCS* 451, Aug 2026): zero mention of a polynomial-time $(n-1)^2$ algorithm for circular automata.
3. **Key 2024–2026 citers fetched & `.tex`-scanned (`tools/arxiv_fetch.py`):**
   - **`arXiv:2607.19675v1`** (Yinfeng Zhu, *"The Černý Conjecture for One-Cluster Automata via Annular Spectral Descent"*, `2026-07-22`): `.tex`-scanned (`77` hits) — existential proof for $\ell \ge 1$ (explicitly notes *"only the circular boundary case invokes Dubuc's theorem"*); no poly-time $(n-1)^2$ circular algorithm.
   - **`arXiv:2609.21603v1`** (Michele Miccinesi, *"Certificates for short extending words in a finite automaton"*, `2026-09-18`): `.tex`-scanned (`49` hits) — computes linear certificate $\beta^*$ in $O(kn^2)$ without finding the extending word in poly time (`L1119–1123` notes $\Phi > 0 \implies \max_{|u|=t} x_u > 0$).
   - **`arXiv:2407.08135v1`** (Yinfeng Zhu, *FSTTCS 2024*): $2n^2 - 7n + 7$ bound for transitive permutation group case, not $(n-1)^2$ poly-time circular algorithm.
   - **`arXiv:2612.02285v1`** (Rodaro–Venturi, `2026-12-01`): structure of minimal counterexamples.
   - **`arXiv:2511.09703v5`** (Kiefer–Ryzhikov, *LMCS 2026*): rank of unambiguous finite automata.
4. **Citation Graphs (`CR`, `OA`, `OC`, `S2`):**
   - **CrossRef:** `10.1016/j.ins.2016.07.049` (`cited: 21`, `update-to: None`); `10.1051/ita/1998321-300211` (`cited: 75`, `update-to: None`).
   - **OpenAlex metadata (`200 OK`):** `W1782076687` (`1412.8363`/`INS2016`, `cited_by_count: 39`, `2026: 5`); `W1207259902` (Dubuc 1998, `cited_by_count: 148`, `2026: 13`). `filter=cites:` remains on daily IP `HTTP 429` until `2026-12-21T04:40Z`.
   - **Semantic Scholar:**
     - `ARXIV:1412.8363/citations` & `DOI:10.1016/j.ins.2016.07.049/citations`: `200 OK`, **`39/39` (`next=None`, matches OA `39`!)**. Verified **`10.4230/LIPIcs.APPROX-RANDOM.2016.43`** (prior CR 404) is **Cyril Nicaud, *"Fast Synchronization of Random Automata"*** (`arXiv:1404.6962`, random automata, not circular $(n-1)^2$ algorithm). None of the 39 titles claims a poly-time $(n-1)^2$ algorithm for circular automata.
     - `DOI:10.1051/ita/1998321-300211/citations` (Dubuc 1998): `200 OK`, top `100` (`next=100`, all `2007–2026` inspected): no poly-time $(n-1)^2$ algorithm for circular automata (`He–Chen–Li–Sun` *IC* 2021 `10.1016/j.ic.2021.104817` studies extremal synchronizing circular automata; `Gusev–Jungers–Průša` *DLT 2018* gives $n^2 \ln n$).
   - **OpenCitations v2 (`10.1016/j.ins.2016.07.049`):** `23` citers; verified 4 Springer titles via CrossRef (`Ruszil` 2024/2023/2022 careful sync / coinciding cycles / partial automata, `Hoffmann` 2021 sync-maximal permutation groups) — all distinct.
5. **Live `tools/arxiv_fetch.py` (`4/4` OK):** `--id-list 1412.8363` (`v3` latest, `2015-12-18`); `one-cluster`/`cyclic automata`/`Gusev Jungers circular` queries returned no new circular $(n-1)^2$ algorithm.
6. **Local corpus & `isitsolved.com`:**
   - `tools/novelty_grep.py`: `0` relevant hits (`1201.5340`, `0911.2320`, `1412.3493`, `2508.15655` unrelated, `cslib` circular codes, `hexagon` random binary upper tail).
   - `tools/isitsolved_watch.py query`: `1412.8363`/`Berlinkov`/`Dubuc` `{}`; `circular`/`synchronizing` unrelated (`1403.5729`, `7/48 n^3` barrier).
7. **GitHub REST API, HexagonMath, Zenodo, Figshare:**
   - **GH:** `repositories` (`circular synchronizing reset` `0`, `1412.8363` `1` unrelated `script.lua`); `issues` (`3` queries hit `403` search cap).
   - **HexagonMath (`api/v1/works` w/ UA):** `Dubuc` `0`, `1412.8363` `0`, `circular-automata` `0`, `Berlinkov` `1` (quasi-Eulerian deg 1), `Szykula` `2` (random $O(\sqrt{n})$, `7/48 n^3`), `synchronizing` `14` (incl. `hexagon:2611.01512v2` *Regular clusters and the Černý bound* — Thompson, Nov 2026, existential return/adjugate bound, no poly-time $(n-1)^2$ circular algorithm; `2612.03759v1` $k$-set rendezvous).
   - **Zenodo / Figshare:** `0` relevant hits.
8. **Web search (`5` queries):** confirmed `10.4230/lipics.approx-random.2016.43` = Nicaud 2016, `10.1016/j.ic.2021.104817` = He–Chen–Li–Sun 2021, `Gusev–Jungers–Průša` *DLT 2018* = $O(n^2 \log n)$, `hexagon:2611.01512` = Thompson 2026; `0` prior poly-time $(n-1)^2$ circular reset algorithms found.

## Disclosed Residuals (Not Covered)

- **Dubuc 1998 remaining citers:** S2 returned `100/148` (`next=100`, offset 100+ older pre-2007 items not fetched); OpenAlex `filter=cites:` `HTTP 429` until `2026-12-21T04:40Z`.
- **GitHub `search/issues`:** `3` queries hit `403` unauthenticated search rate limit.
- **Full-text PDFs not directly read:** `10.1016/j.ic.2021.104817` (He–Chen–Li–Sun 2021), `10.4213/rm10005` (Volkov *UMN* 2022), `10.1016/j.ins.2016.07.049` VoR, `10.1007/978-3-319-98654-8_31` (Gusev–Jungers–Průša 2018), and `hexagon:2611.01512v2` full PDF (abstract verified via HX API + web).
- **X / social media:** not searched (no `chrome-devtools`).
