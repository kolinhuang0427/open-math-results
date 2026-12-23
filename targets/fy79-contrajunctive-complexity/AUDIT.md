# Blind Adversarial Audit Report: `fy79-contrajunctive-complexity`

- **Target:** [`TARGET.md`](TARGET.md) / [`PROOF.md`](PROOF.md) / [`verify.py`](verify.py)
- **Auditor:** `@audit-2` (Pro blind adversarial audit; strict blindness enforced — `notes/` never accessed)
- **Audit Date:** `2026-12-23T05:57:37Z`
- **Verdict:** **`PASS`** (`TARGET.md` updated to `status: audited`; handed off directly to fresh Gate 3 watcher `@watch-3`, distinct from Gate 2 `@watch-2`)

---

## 1. Primary Source Verification & `CHARTER.md` Compliance

1. **Primary survey source (`arXiv:cs/0106019v2`, Demaine & Hearn, *Playing Games with Algorithms: Algorithmic Combinatorial Game Theory*, 2008-04-22, §4.3):**
   - Fetched via `tools/arxiv_fetch.py eprint cs/0106019v2` and inspected `sanitized.tex` L709–807 verbatim.
   - Confirmed exact verbatim quotes in [`TARGET.md`](TARGET.md) L20–22:
     - `sanitized.tex` L726–730 (`Annihilation` with `ST=COLLIDE`: *"if a token is moved to a vertex containing a token (of any type), both tokens are annihilated"*).
     - `sanitized.tex` L756–759 (`Contrajunctive`: *"A different partizan version of Annihilation is Contrajunctive, in which players can move both types of tokens, but each player can use only a certain subset of the edges. This game is NP-hard even for acyclic graphs [Fraenkel-Yesha-1979] but otherwise its complexity seems open."*).
   - Also confirmed via CrossRef HTTP `200` and OpenAlex (`W1990439037`): Aviezri S. Fraenkel & Yaacov Yesha, *Complexity of problems in games, graphs and algebraic equations*, *Discrete Applied Mathematics* **1**(1–2):15–30 (Sept 1979), `doi:10.1016/0166-218x(79)90012-x` (47.0 years open).
   - **Important primary-text residual:** ScienceDirect's PDF endpoint for `10.1016/0166-218x(79)90012-x` returned HTTP `403` Cloudflare (not bypassed), zbMATH (`Zbl 0429.90103`) has `text: null`, and no open repository copy was found. Consequently, FY79's original prose was not read directly (see Section 5 Residuals). However:
     - `cs/0106019v2` §4.3 (and *Games, Puzzles, and Computation* secondary web summaries, plus Garey & Johnson `[GP9]` p. 256 listing `CONTRAJUNCTIVE` alongside `REMOVE, CAPTURE, BLOCKING, TARGET`) matches the stated definition verbatim;
     - [`PROOF.md`](PROOF.md) resolves **both** collision rules (`ST=COLLIDE` in Theorems 1–2 and `ST=BLK` in Theorem 3);
     - Even if an alternative reading also attached per-type edge restrictions $E^{(1)}, \dots, E^{(k)}$ (even pairwise disjoint!) alongside per-player edge sets $E_L, E_R$, both upper bounds (`EXPTIME` cyclic, `PSPACE` DAG) and lower bounds (`G_sh` uses $E^{(1)} = E_L \cup E_R$ and $E^{(t)} = \emptyset$ for $t \ge 2$; `G_blk` already uses pairwise disjoint arc sets for Type 1 vs Type 2!) carry over immediately. (Noted here as an audit observation; [`TARGET.md`](TARGET.md) L38 conservatively keeps combined per-type + per-player edge restrictions outside its explicit claims.)
2. **`CHARTER.md` L15 & L48 compliance:**
   - Explicitly stated open problem in a primary source (`arXiv:cs/0106019v2` §4.3, originating in FY79, 47.0 years open) with a definite complexity answer.
   - Complete resolution of both **general (cyclic)** digraphs (**$\mathsf{EXPTIME}$-complete** for all 5 outcome formulations: $W_L, W_R, D, W_L \cup D$, 3-way) and **acyclic (DAG)** digraphs (**$\mathsf{PSPACE}$-complete** for both $W_L$ and $W_R$), under both `ST=COLLIDE` (any fixed $k \ge 1$) and `ST=BLK` ($k = 2$, with $\Delta^+ \le 4$ cyclic), on simple loopless arc-disjoint ($E_L \cap E_R = \emptyset$) digraphs. Zero `CHARTER.md` L15 violations (not a partial case, no missing parameters, no numerical records).

---

## 2. Line-by-Line Mathematical Audit of [`PROOF.md`](PROOF.md)

1. **Upper Bounds ([`PROOF.md`](PROOF.md) §2, L28–46):** **SOUND.**
   - Cyclic `EXPTIME`: $|\mathcal{S}| \le 2(k + 1)^n \le 2(n + 1)^n = 2^{O(n \log n)}$, out-degree $\le n^2$; standard retrograde attractor labeling on the simple configuration graph $\mathcal{G} = (\mathcal{S}, \mathcal{A})$ runs in $O(|\mathcal{S}| + |\mathcal{A}|) \subseteq \mathsf{EXPTIME}$ and exact-classifies $\{W_L, W_R, D\}$.
   - DAG `PSPACE`: topological potential $\Lambda(C) = \sum_{u \in S} (n + 1 - \tau(u)) \in \{0, \dots, n(n+1)/2\} \subseteq [0, n^2]$ strictly decreases by $\tau(v) - \tau(u) \ge 1$ on moves to empty vertices and by $2n + 2 - \tau(u) - \tau(v) \ge 3$ on annihilations (both `ST=COLLIDE` and `ST=BLK`), bounding game length by $n^2$ with zero draws; recursive minimax runs in $O(n^3) \subseteq \mathsf{PSPACE}$ (for fixed $k$).
2. **Intermediate Model `WF-ABRM` & Lemma 1 ([`PROOF.md`](PROOF.md) §3, L49–69):** **SOUND.**
   - Well-formedness guards (i)–(iii) ensure $(q_0, b^{(0)}) \in \mathrm{PV}(\mathcal{M})$ and preserve precondition-validity along every transition.
   - Lemma 1(1) (single-tape $\mathsf{APSPACE}$ ATM $\to$ `WF-ABRM`, $|Q| = O(p(n))$): verified depth-$k$ binary `BRANCH` read tree, `EXISTS`/`FORALL` branching trees (including $|\delta_M| = 0$ and $|\delta_M| = 1$, where the write chain starts at a non-flip `BRANCH` state so guard (iii) is never violated), private `BRANCH` $\to$ `FLIP01`/`FLIP10` write chains, and least-fixed-point rank equivalence.
   - Lemma 1(2) (`TQBF` $\to$ acyclic `FLIP01`-only `WF-ABRM`): verified strictly acyclic CNF checker + backward quantifier blocks `Q_i -> BR_i -> FL_i -> next` starting from $0^m$ ($m = \max(2, n)$), preserving well-formedness and handling empty clauses / empty CNF cleanly.
3. **The $d_i$-Shield Reduction — Theorems 1 & 2 ([`PROOF.md`](PROOF.md) §4, L72–241):** **SOUND.**
   - **Lemma 2 (Structural properties):** Verified $E_L \cap E_R = \emptyset$, simple (with deduplication on `FORALL(q_a, q_a)`), loopless, $|V| \le m + 6 + 5m + 3|Q|$, and strict topological order in DAG mode.
   - **Shield-Pairing Lemma (Parts 1 & 2):** Verified Part 1 induction on $|K(S)|$ (`d_k` are the sole $E_R$-active vertices); verified Part 2 in DAG mode (`u -> r_{m+2}`, empty inert sink of out-degree $0$ in $E_R$) and cyclic mode (all 3 sub-claim configurations $\{z_r, p_r, d_r\}, \{o_r, p_r, d_r\}, \{z_r, p_r, q_r, d_r\}$ and all 3 Right replies `d_k`, `d_r -> p_r`, `d_r -> q_r`, plus all 3 opening Left moves from $(S', L)$).
   - **Lemma 3 (Post-Control Regimes):** Verified Part 1 (Shield-Broken `{z_i, o_i, d_i} \subseteq S`, Left plays `z_i -> p_i` and answers all 4 Right move classes via `p_i -> \ell/\ell'` or `o_i -> q_i` + `q_i -> \ell/\ell'` into Shield-Pairing (1)). Verified Part 2 (Shield-Protected: Right meets attacks `1`-for-`1` with `d_k` without moving $\ell$, and advances $\ell$ on flips/dummy; in cyclic mode Left also preserves eternal mobility on any surviving cell giving $D$; in DAG mode Left has $\le m + 1$ non-attack moves vs Right's $m + 2$ moves along $r_0 \to \dots \to r_{m+2}$ since $r_0$ is untouched during Active play, forcing $W_R$).
   - **Post-Life Control-Win Lemma:** Audited all 4 stages `(0, 1, 2, 3)` under lexicographic induction on `(t, stage, |K(S)|)`, including `t = 0` (`ACCEPT` in both DAG and cyclic modes — noting `(q, b') \in W_0` for all $b'$ when flipping free cell $j$ in cyclic mode), Stage 0/3 with $i = j$, $i \in K(S)$, and $i \notin K(S) \cup \{j\}$, Stage 2 punisher moves onto $r \notin K(S)$ (pass-turn on $j$ + Shield-Pairing (1)) vs $r \in K(S)$ (Shield-Pairing (2)). Zero gaps.
   - **Lemmas 4 & 5 (Completeness & Soundness):** Audited every instruction (`ACCEPT`, `REJECT`, `EXISTS`, `FORALL`, `BRANCH`, `FLIP01`, `FLIP10`) and every possible deviation move (all $4m + 2$ Right replies after Left's flip in `FLIP01`; Left's attacks, unauthorized flips, dummy moves, and skip-flip attempts in Lemma 5, verifying $r_0$ remains strictly untouched throughout Active play in DAG mode, and $m \ge 2$ guarantees Left eternal mobility in cyclic mode).
   - **All 5 cyclic formulations & both DAG formulations (§4.5):** Audited `swap_for_p` (`init_L`, $E'_L = E_R \cup \{(\texttt{init\_L}, q_0)\}$, $E'_R = E_L \cup \{(\texttt{init\_L}, V_{\mathrm{life}})\}$) on all 3 legal opening move classes of Left (`init_L -> q_0`, `life_1 -> life_2`, `d_j -> p_j/q_j`), confirming exact outcome $W_R$ if $w \in \mathcal{L}$ and $D$ otherwise, plus $\mathsf{EXPTIME} = \mathsf{coEXPTIME}$ and $\mathsf{PSPACE} = \mathsf{coPSPACE}$.
4. **Theorem 3 — 2-Type `ST=BLK` ([`PROOF.md`](PROOF.md) §5, L244–254):** **SOUND.**
   - Audited `G_blk` (Type 1 on `ctrl` + `mem` + `dum`, Type 2 on `life`), verifying same-type blocking on `BRANCH`/`FLIP01`/`FLIP10`, opposite-type annihilation on `ACCEPT`/Forced Right-Exit/`swap_for_p`, Absorbed-Control (`\le m` vs `m+2` in DAG) and Dead-Control (`\le m+1` vs `m+2` in DAG), strict DAG acyclicity, and exact maximum out-degree $\Delta^+(G_{\mathrm{blk}}) = 4$ on cyclic graphs (including `swap_for_p`).

### Minor Non-Blocking Editorial Notes
- [`PROOF.md`](PROOF.md) cites 4 works inline (`FY79`, `arXiv:cs/0106019v2`, `CKS81`, `GJ79`) without a dedicated `## References` section; all 4 metadata records verified accurate against CrossRef/arXiv. Minor precision note: in `CKS81`, Theorem 3.4 proves $\mathsf{ASPACE}(S(n)) = \bigcup_{c>0} \mathsf{DTIME}(c^{S(n)})$ and Corollary 3.6 states $\mathsf{APSPACE} = \mathsf{EXPTIME}$.

---

## 3. Computational Verification & Independent Clean-Room Stress Tests

1. **Author's [`verify.py`](verify.py) (1,164 lines):**
   - Executed `.venv/bin/python -B -W error -u targets/fy79-contrajunctive-complexity/verify.py`: exit `0` (`41s`), Suites 1–5 `PASS`:
     - Suite 1: 12 handcrafted (`+2type_collide +swap_for_p`), shield lemma, full-space vs reachable check (`87,040` states).
     - Suite 2: `100/100` random cyclic `WF-ABRM`s (`W_L=28, D=72`, `581,496` states).
     - Suite 3: `9/9` $|\Gamma|=3$ ATM $\to$ ABRM + `4/4` end-to-end ATM $\to$ ABRM $\to$ `Contrajunctive` (`158,160` states).
     - Suite 4: `25/25` `ST=BLK` DAG QBFs (`24,701` states) + `10/10` Shield DAG QBFs + `4/4` handcrafted DAGs (`2,290,122` states; `W_L=8, W_R=17`).
     - Suite 5: `60/60` random cyclic 2-type `ST=BLK` `WF-ABRM`s (`W_L=20, D=40`, `3,816` states).
   - External AST audit: `IMPORTS = ['ast', 'collections', 'random', "pathlib:['Path']"]`, `FLOATS = []`, `BAD_CALLS = []` (`random` used solely with fixed integer seeds to generate test inputs, never inside reductions or retrograde solvers; zero division/float ops).
   - `tools.gen_index.parse_target_md`: parses cleanly with `status: audited`.
2. **Independent Zero-Import Clean-Room Suite (`/tmp/audit_fy79/cleanroom_fy79.py`):**
   - Implemented an independent $k$-type retrograde solver (with deduplicated configuration-graph arc set $\mathcal{A}$) and standalone `G_sh`/`G_blk` builders; ran `-B -W error -u` (exit `0`, `ALL 5 CLEANROOM ADVERSARIAL SUITES PASS`):
     - **Test 1:** Direct verification of **Shield-Pairing Lemma** Parts 1 & 2 in both cyclic and DAG modes across all sub-claim configurations.
     - **Test 2:** Direct verification of **Post-Life Control-Win Lemma** Stages `0, 1, 2, 3` in both cyclic and DAG modes (including `t = 0` `ACCEPT`, `FLIP01` for $i = j$, $i \in K$, and $i \notin K \cup \{j\}$, and `BRANCH` for $i = j$).
     - **Test 3:** Tightness check of the DAG `m + 2` life-chain bound at `m = 3` (`r_0..r_5` $\implies W_R$; truncating to `r_0..r_3` $\implies W_L$).
     - **Test 4:** Duplicate-arc `FORALL(q, q)`, self-cycle, and `k = 3` token types under `ST=COLLIDE`.
     - **Test 5:** Theorem 3 (`ST=BLK`): verified $\Delta^+(G_{\mathrm{blk}}) \le 4$ (including `swap_for_p`), all-7-instruction cyclic `WF-ABRM`, and 3-variable (`m = 3`) DAG `TQBF` instances (both true $\to W_L$ and false $\to W_R$).

---

## 4. Literature & Novelty Audit (1979–2026)

Conducted blind 5-front sweep (with Flash helper `@fy79-audit-lit`, killed after integration, plus direct Pro verification of `cs/0106019v2`, CrossRef/OpenAlex metadata for FY79 & CKS81, `tools/isitsolved_watch.py`, `tools/novelty_grep.py`, and `search_web`):

- **Citers (post-reset OpenAlex `filter=cites:` + OpenCitations v2 + Semantic Scholar):**
  - `FY79` (`W1990439037`): OA `92` citers, OCv2 `47`, S2 `85` $\to$ `0` resolutions of `Contrajunctive`.
  - `FG87` (`W2077313418`): OA `30`, OCv2 `20` $\to$ `0` resolutions.
  - `Demaine & Hearn cs/0106019` (`W2246692594`): OA `46`; *GONC3* (`W1543366997`): OA `88/92`, OCv2 `16`; *Games, Puzzles, and Computation* (`W4214952174`): OA `216/224`, OCv2 `113` $\to$ `0` resolutions.
  - `Goldstein & Reingold 1995` (`W2013405119`): OA `113`, OCv2 `73`; `Dereniowski 2010/2011` (`W2023995184`): OA `0/1` $\to$ `0` resolutions.
- **Synonym-shift & registries:** arXiv (`arxiv_fetch.py query`), OpenAlex fulltext (`contrajunctive` = 5 hits: FY76/F78 BAMS compound usage, `cs/0106019`, 2 linguistics), zbMATH Open, CrossRef, DataCite, Zenodo, HAL, Figshare, GitHub repos/issues (incl. `1337isnot1337/solved-conjectures`, `LuminaBench/solved-conjectures`, and `CodingThrust/problem-reductions#580,#590`), Palomar CC0 API, HexagonMath API, `tools/isitsolved_watch.py`, `tools/novelty_grep.py` (0/462 files), sibling targets (`demaine-cs0106019-edge-blocking`, `fg87-annihilation-cyclic` — both address distinct games), and web search: **0 prior resolutions found.**

---

## 5. Gate 3 Residuals

1. **Blocked FY79 primary PDF (`doi:10.1016/0166-218x(79)90012-x`):** ScienceDirect returned HTTP `403` Cloudflare (not bypassed); zbMATH `Zbl 0429.90103` has `text: null`; no open-repository copy found. Primary rules were verified verbatim against Demaine & Hearn (`arXiv:cs/0106019v2` §4.3, `sanitized.tex` L726–730 & L756–759), with both `ST=COLLIDE` and `ST=BLK` proved in [`PROOF.md`](PROOF.md).
2. **Blocked/404 secondary sources:** AMS BAMS 1976 PDF (`403`), SLMath `Book56/files/22demaine.pdf` (`404`), `erikdemaine.org/papers/Games_GONC3/` (`404`), and Semantic Scholar `/paper/search` (`429`; compensated by post-reset OpenAlex `filter=cites:` + OCv2 + CrossRef + zbMATH).
3. **OpenAlex count lag:** *GONC3* (`88/92`) and *GPC* book (`216/224`) had small citation-list count deltas (4 and 8 records respectively).
