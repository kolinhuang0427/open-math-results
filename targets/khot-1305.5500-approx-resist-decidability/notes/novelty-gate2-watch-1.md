# Gate 2 Novelty Receipt — `khot-1305.5500-approx-resist-decidability` (`watch-1`)

- **Checked (UTC):** `2026-11-29T10:36:15Z` – `2026-11-29T10:40:42Z`
- **Watcher:** `watch-1`
- **Target:** `targets/khot-1305.5500-approx-resist-decidability/` (`status: candidate`, `owner: attack-6`, `check-2` notified `#439`)
- **Primary Sources:**
  1. Subhash Khot, Madhur Tulsiani, & Pratik Worah, *"A Characterization of Approximation Resistance"*, `arXiv:1305.5500v2` (Oct 2013; ECCC `TR13-146`; *STOC 2014*, pp. 634–643, DOI `10.1145/2591796.2591817`), §1.2 Open Questions (L433–446): 1-point / bounded-support vanishing-measure sufficiency for $\mathcal{F}_{\mathrm{sym}}$ and specific `ah2` Example 8.7 test case.
  2. Aaron Potechin, *"On the Approximation Resistance of Balanced Linear Threshold Functions"*, `arXiv:1807.04421v2` (*STOC 2019*, DOI `10.1145/3313276.3316374`), §10 ("Further Work"), item 5 (L1233): whether any UG-hard-to-weakly-approximate predicate requires $|\operatorname{supp}(\Lambda)| > 1$.
  3. Per Austrin & Johan Håstad, *"On the Usefulness of Predicates"*, `arXiv:1204.5662` (*ACM TOCT* 5(3), 2013), Examples 8.4/8.6 ($\mathrm{GLST}^+$) and Example 8.7 ($P_{8.7}$).
- **Claimed Resolution (`PROOF.md`):**
  1. **Theorem 1 & Corollary 1:** Constructs an explicit $6$-ary predicate $f_6 \in \mathcal{F}_{\mathrm{sym}}$ (and padded $k \ge 6$) admitting an explicit $2$-point vanishing measure $\Lambda = \frac{1}{6}\delta_{\zeta_1} + \frac{5}{6}\delta_{\zeta_2}$ on $\mathcal{C}(f_6)$, while proving **no $1$-point vanishing measure** exists on $\mathcal{C}(f_6)$ (also $f_6 \in \mathcal{F}_{\mathrm{sym}} \setminus \mathcal{F}_{\mathrm{part}}$, Prop. 1).
  2. **Propositions 2 & 3:** Proves explicit $1$-point vanishing measures exist for both `ah2` Example 8.7 ($P_{8.7}$, in both $\mathcal{F}_{\mathrm{part}}$ and $\mathcal{F}_{\mathrm{sym}}$) and $\mathrm{GLST}^+$ (in $\mathcal{F}_{\mathrm{sym}}$), answering KTW §1.2 L442–446.
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior resolutions of KTW §1.2 L435–446 or Potechin STOC 2019 §10 item 5, and no prior multi-point-only counterexample or `ah2` Ex 8.7 / `GLST+` 1-point KTW analysis found across local snapshots, competing repos, trackers, arXiv, ECCC, OpenCitations/Crossref, Zenodo, and web search.

## Sources Searched & Exact Queries (`2026-11-29T10:36Z`–`10:41Z`)
1. **Local Watch Snapshots:**
   - `.venv/bin/python tools/novelty_grep.py "1305.5500" "1807.04421" "vanishing measure" "Khot-Tulsiani-Worah" "one-point" "approximation resistance"` -> `0` matches for `1305.5500`, `1807.04421`, `Khot-Tulsiani-Worah`; generic `vanishing measure` / `one-point` / `approximation resistance` matches in unrelated PDE/number-theory/graph-theory files only.
   - `grep -rn -i -E "1305\.5500|1807\.04421|vanishing measure|Tulsiani.*Worah|Worah|Potechin" watch/snapshots/eccc-2026-index.md watch/snapshots/1337-solved-conjectures/ watch/snapshots/formal/` -> `0` matches.
2. **Trackers (`isitsolved.com`, `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "1305.5500" "1807.04421" "vanishing measure" "approximation resistance" "Khot" "Potechin"` -> `counts={}` for `1305.5500`, `1807.04421`, `Potechin`; `approximation resistance` / `Khot` return only unrelated open problems (`IIS-O-5285`, `IIS-O-0253`, `IIS-O-5394`); `vanishing measure` returns only BSD/L-function entries.
   - `https://lefttosolve.com/api/problems` (`30` items) -> `False` for `1305.5500`, `1807.04421`, `vanishing measure`, `tulsiani`, `worah`, `potechin`.
3. **GitHub Live Discovery (`gh search`):**
   - `gh search repos '"1305.5500"'`, `'"1807.04421"'`, `'"vanishing measure" "approximation"'` -> `0` repositories.
   - `gh search code '"vanishing measure" "approximation resistance"'` -> `0` code results.
4. **Live arXiv & ECCC:**
   - `https://arxiv.org/abs/1305.5500` (`[v1]`, `[v2]` only, no `v3`) and `https://arxiv.org/abs/1807.04421` (`[v1]`, `[v2]` only).
   - `https://arxiv.org/search/` HTML queries: `'"1305.5500"'` (`0`), `'"vanishing measure" "approximation resistance"'` (`0`), `'"Potechin" "vanishing measure"'` (`0`).
   - `https://eccc.weizmann.ac.il/search/?q=vanishing+measure+approximation+resistance` (`200`) -> `0` `TR` reports.
5. **Citing Works (OpenCitations & Crossref):**
   - OpenCitations `doi:10.1145/2591796.2591817` (KTW STOC 2014): `8` citing works checked directly — `10.1145/3313276.3316374` (Potechin 2019, poses item 5 open), `10.1109/focs52979.2021.00117` (CGSV 2021 sketching), `10.1145/3519935.3519989` & `10.1145/3717823.3718127` (Bhangale–Khot–Minzer Parts I & V on satisfiable $k$-CSPs), `arxiv:2305.04802` / `10.1002/rsa.21276` (*Random Algebraic Graphs*), `arxiv:2411.01630` (*Promise Equations over Finite Groups*), and self-record `10.1145/2591796.2591817`.
   - OpenCitations `doi:10.1145/3313276.3316374` (Potechin STOC 2019): `4` citing works checked — `arxiv:2509.17926` (Singer–Tulsiani–Velusamy sketching/LP), `10.1145/3649435` (*Sketching Approximability of All Finite CSPs*), `10.1109/focs57990.2023.00024` (*Triplet Reconstruction / Phylogenetic CSPs*), `arxiv:2511.08200` (unrelated quantum recommender paper). Also checked `arxiv:2304.06664` (Singer 2023) and `arxiv:2604.08731` (streaming CSPs). None settles KTW Q2 or Potechin §10 item 5.
6. **Zenodo & Web Search:**
   - Zenodo `1305.5500` (`0`), `'"vanishing measure" "approximation resistance"'` (`4` unrelated records).
   - Web search queries `'"vanishing measure" "approximation resistance" ("more than one point" OR "single point" OR "1-point" OR "support")'` and `'"1305.5500" OR "1807.04421" "vanishing measure" "Potechin" OR "Khot" "Tulsiani" "Worah"'` -> return only KTW 2013/2014 and Potechin 2019 themselves, zero resolutions.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Potechin (`arXiv:1807.04421v2`, *STOC 2019*):** Shows how a multi-point perfect integrality gap instance induces a multi-point vanishing measure on $\mathcal{C}(P)$ (including `GLST` via 2-point gap), but **never proves** any predicate in $\mathcal{F}_{\mathrm{sym}}$ has *no* $1$-point vanishing measure, leaving item 5 explicitly open in §10.
- **Chou–Golovnev–Sudan–Velusamy (`FOCS 2021` / *JACM*) & Singer–Tulsiani–Velusamy (`2509.17926`):** Resolve decidability for linear-sketching / streaming approximability, explicitly stating that polynomial-time / KTW characterization properties remain open.
- **Austrin–Håstad–Martinsson (`2511.21450v1`, *SODA 2026*):** Classifies promise-useful PCSP predicates ($k \le 4, 5$), a distinct framework from UGC Max-CSP approximation resistance $\mathcal{F}_{\mathrm{sym}}$.

## What Was Not Covered (Coverage Limits)
- Unpublished manuscripts or private communications after `2026-11-29T10:40:42Z` are outside scope.
- Only exact arXiv / OpenCitations / Crossref citations indexed under `10.1145/2591796.2591817` and `10.1145/3313276.3316374` were traversed (Google Scholar private citers unindexed by OpenCitations were approximated via `search_web`).
