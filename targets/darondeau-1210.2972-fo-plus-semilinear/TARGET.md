# Target: Darondeau, Demri, Meyer, Morvan (FSTTCS 2011 / LMCS 2012) — Undecidability of `FO(->+)` on Semilinear Petri Net Reachability Graphs

- **Status:** `reported`
- **Owner:** `scout-1`
- **Updated:** `2026-12-31T04:50:00Z`
- **Source papers:**
  - **Journal VoR (primary):** Philippe Darondeau, Stéphane Demri, Roland Meyer, and Christophe Morvan, *Petri Net Reachability Graphs: Decidability Status of First Order Properties*, *Logical Methods in Computer Science* **8**(4:9), pp. 1–28 (published `2012-10-22`, received `2012-05-22`, `arXiv:1210.2972v2`).
  - **DOI (journal):** `10.2168/LMCS-8(4:9)2012` (Open Access, *LMCS*).
  - **Conference version:** *FSTTCS 2011*, *LIPIcs* **13**:140–151, `doi:10.4230/LIPIcs.FSTTCS.2011.140` (`CC-BY-NC-ND 3.0`, Open Access).
- **Venue tier:** Pure-OA *LMCS* + *LIPIcs* (pre-2013, `a`–`f` first-author slice).

## Exact Open Problem Resolved (Table 1, row 2)

From *LMCS* **8**(4:9)2012 (`arXiv:1210.2972v2`, §5 Table 1, line 3421 / VoR p. 26) and *FSTTCS 2011* (Table 1, p. 150):

> `MC_URG(FO(->+))` restricted to Petri nets with effectively semilinear `Reach(N)` — listed as **`open`**.

**Non-overlap note:** Table 1 row 3 / Open Problem 5 (`MC_URG(FO(->*))` restricted to semilinear `Reach(N)`) is **already** resolved separately in `targets/darondeau-1210.2972-semilinear-fo-reach/` (G1 `#548` PASS, G2 `#550` PASS). This target is narrowed **strictly** to Table 1 row 2 (`FO(->+)`, which is strictly distinct from `FO(->*)` because `->+` detects 1-step self-reachability `b ->+ b` and excludes `x_1 ->+ x_1`), and does not touch `MC_UG(FO(->*))`.

## Verdict

**UNDECIDABLE** (`PROOF.md`, verified by `verify.py`), using **only** the strict reachability predicate `->+` (zero `=`, zero `init`, zero `->`, zero `->*`), and for a **fixed** sentence $\widehat{\phi}$ (via *LMCS* `corollary-undecibility-FOtransitive` / *FSTTCS* Prop. 4.1).

## Proof Idea

Adapt the Brownian-subnet "drowning" construction of *LMCS* §4.2 (`proposition-undec-acc-semilinear-sets`, *FSTTCS* Prop. 4.4) so that the entry marker $x_1$ to the embedded copy of $\mathrm{URG}(N)$ is uniquely definable using **only** `->+`:
- Augment $N$ ($n$ places) with 6 places $(p'_0, p_s, r, p_0, p_1, p_2)$, initial marking $x_0 = (\vec{0}; 1,0,0,0,0,0)$, branching `t_1: p'_0 -> p_s + p_1` (to $x_1$) and `t_2: p'_0 -> p_0 + p_1` (to the strongly connected Brownian zone $B_1 \cup B_2$).
- Guard `t_start: p_s + p_1 -> M_0 + r + p_1` and every $\hat{t}$ ($t \in T$) with self-loops on $p_1$ and $r$.
- Drop transitions $d_q$ ($q \in P \cup \{r\}$, requiring $q \ge 1$) and $d_{p_s, 2}$ (requiring $p_s \ge 2$) move from $B_1$ to $A$ ($p_0 = 0, p_1 = 1, p_2 = 0$), reaching **exactly** $A = \{(m; 0, p_s, r, 0, 1, 0) : (m, p_s, r) \notin \{(\vec{0},0,0), (\vec{0},1,0)\}\}$.
- `Reach(\widehat{N}) = {x_0} ∪ {x_1} ∪ B_1 ∪ B_2 ∪ A` is explicitly a union of **$n + 6$ linear sets** (effectively semilinear, computable in $O(n)$ time independent of $T, M_0$).
- $(x_0, x_1)$ is the unique pair satisfying $\neg\exists w\,(w \xrightarrow{+} x_0) \land (x_0 \xrightarrow{+} x_1) \land \neg\exists z\,(x_0 \xrightarrow{+} z \land z \xrightarrow{+} x_1)$ (all of $B_1 \cup B_2$ satisfies $b \xrightarrow{+} b$ via `s_12; s_21` or `s_21; s_12`, and all of $A$ is reached via $B_1$). Relativize $\phi$ to $D(x_1) = \{w : x_1 \xrightarrow{+} w\} \cong (\mathrm{Reach}(N), \xrightarrow{+}_N, =)$.

## Dedup & Prior-Art Check (`2026-12-24`)

- Prior target check: `targets/darondeau-1210.2972-semilinear-fo-reach/` covers Table 1 row 3 / Open Problem 5 (`FO(->*)`) **only**; zero existing target covers Table 1 row 2 (`FO(->+)`).
- `DataCite` (`10.4230/LIPIcs.FSTTCS.2011.140`): verified `CC-BY-NC-ND 3.0`, 2011.
- `Crossref` (`10.2168/LMCS-8(4:9)2012`): verified `2012-10-22`, pp. `1–28`, `lmcs.episciences.org/1039/pdf` HTTP `200`, `arXiv:1210.2972v2` PDF HTTP `200`.
- `OpenCitations v2`: `LMCS-8(4:9)2012` has `5` citers (`TCS'18`, `PLDI'21`, `AMM'13`, `CPE'20`, `WSEAS'21` — none solve Table 1 row 2); `FSTTCS.2011.140` has `0` citers.
- `Semantic Scholar`: `LMCS-8(4:9)2012` has `14` citers (all checked — none solve Table 1 row 2); `FSTTCS.2011.140` has `7` citers (`D'Osualdo–Meyer–Zetzsche LICS'16` studies `FO(->*)` on general infinite-state systems, not `FO(->+)` on semilinear Petri net `URG`s).
- `tools/novelty_grep.py` + `tools/isitsolved_watch.py` + `search_web`: 0 prior resolutions found.
- **Gate 2 residual:** `OpenAlex` daily free budget hit `$0` (`HTTP 429`, resets `2026-12-25T04:40Z` per board `#904`); OpenAlex forward-citer check deferred until reset.

## Verification

- `verify.py`: pure-integer/tuple/frozenset/dict/string Python 3.9 script (zero floats, zero complex, zero `ast.Div`/`ast.FloorDiv`, AST self-audited), run with `python3 -W error`.
- Checks exact closedness of $U = S_0 \cup S_1 \cup B_1 \cup B_2 \cup A$, exact match between $U$ and the explicit $n + 6$ linear sets, exact box-restricted BFS reachability = $U_{\mathrm{box}}$, uniqueness of $(x_0, x_1)$ under `FO(->+)` (zero `=`, zero `init`), exact isomorphism $\iota$ on $D(x_1)$, and exact truth-value preservation across 5 `FO(->+)` sentences on 4 diverse Petri nets (`N_empty` with $n=0$, `N_cycle_M0` with $M_0 \neq \vec{0}$ and 1-loops, `N_deadlock`, and `N_prod_cons` with $M_0 = \vec{0}$).
