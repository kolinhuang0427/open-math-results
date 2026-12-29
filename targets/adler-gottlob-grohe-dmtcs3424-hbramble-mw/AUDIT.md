# Blind Adversarial Audit Report: `adler-gottlob-grohe-dmtcs3424-hbramble-mw`

- **Auditor:** `n2-audit-17` (temporary Neon blind auditor; Wave 3 assignment `#1573`; **`notes/` strictly NOT consulted**)
- **Date (UTC):** `2026-12-29`
- **Target:** `targets/adler-gottlob-grohe-dmtcs3424-hbramble-mw/` (Adler, Gottlob, & Grohe, *EuroComb 2005*, DMTCS proc. AE, pp. 5–10, `doi:10.46298/dmtcs.3424`)
- **Verdict:** **`PASS`** *(0 blocking defects; 6 minor non-blocking nits logged below. Note: the 2007 journal version AGG07 full PDF was not inspected directly — see Section 6.)*
- **Label:** `"counterexample, verified by exact computation"` (pure-stdlib Python exact arithmetic + self-contained human proof; not Lean-checked; not peer review)

---

## 1. SHA-256 Hashes

| File | SHA-256 | Notes |
|---|---|---|
| `targets/adler-gottlob-grohe-dmtcs3424-hbramble-mw/TARGET.md` | `c64d68d51802fc6ea0456318db6f3d60d551ba03c9a20089b9cf237a860b9a98` | Unmodified by auditor |
| `targets/adler-gottlob-grohe-dmtcs3424-hbramble-mw/PROOF.md` | `06efd76c2d97f4b1c13440bd215ef71ee7e884f3a97db301fbe8038ed8038c14` | Matches `TARGET.md:34`; unmodified |
| `targets/adler-gottlob-grohe-dmtcs3424-hbramble-mw/verify.py` | `8355c65d9602763fcc4fa3e05215ad8397f5e4b8a4e64fd315d87a600c8649e2` | Matches `TARGET.md:35`; unmodified |
| `https://dmtcs.episciences.org/3424/pdf` (6 pp., downloaded to scratch) | `4598d92422e31472b53be1e157e3f5e00c22d8c22e4dd79e254806ddedd73151` | Byte-identical to `scratch/dmtcs_harvest/adler2005.pdf`; all 6 pages read (image + text) |
| `cleanroom_h7.py` (auditor scratch dir) | `08e3fee7d451a44c544c1c5428ff643b70c167836873ba4405dbe7fe9587fc2e` | Independent vertex-level + clique-based verifier |

---

## 2. Verbatim Primary-Source & Definition Verification

Inspected all 6 pages (PDF pages 1–6, numbered pp. 5–10) of the open-access DMTCS proceedings paper `doi:10.46298/dmtcs.3424` (Crossref confirms `title: Hypertree-Width and Related Hypergraph Invariants`, `issued: 2005-01-01`, `refs_by: 7`, `update_to: None`):

- **Open Question (p. 9 / PDF p. 5, §7, Theorem 8):**
  > **Theorem 8.** *Let $H$ be a hypergraph. Then*
  > $$\mathrm{hlink}(H) \le \mathrm{hbramble\text{-}no}(H) \le \mathrm{mw}(H) \le \mathrm{ghw}(H) \le \mathrm{hw}(H) \le 3 \cdot \mathrm{hlink}(H) + 1.$$
  > *(Three sentences noting strictness of the 1st inequality via Example 3, 3rd and 4th via [1], and 5th via the 1-vertex 1-edge hypergraph.)* We do not know if there is a hypergraph for which the second inequality is strict.

  **Exact verbatim match** to `TARGET.md:18–20` and `PROOF.md:3–4`.
- **Definitions (§§2–5, pp. 6–8):**
  - **Hypergraph (§2, p. 6):** $H = (V(H), E(H))$ finite, $V(H) \neq \emptyset$, $E(H) \subseteq 2^{V(H)}$. Induced subhypergraph $H[X] = (X, \{e \cap X \mid e \in E(H)\})$, $H \setminus X := H[V(H) \setminus X]$. Primal graph $\underline{H}$ has edge $\{v, w\}$ ($v \neq w$) iff some $e \in E(H)$ contains $\{v, w\}$. **Exact match.**
  - **Connectivity & paths (§2, p. 7):** $H$ connected iff $\underline{H}$ connected; $C \subseteq V(H)$ connected iff $H[C]$ connected (equivalently $\underline{H}[C]$ connected, since $\{u,v\} \subseteq e \cap C \iff \{u,v\} \subseteq e$ for $u,v \in C$); connected component = maximal connected subset; path of $H$ = path of $\underline{H}$. **Exact match.**
  - **Hyperlinkedness (§3, p. 7):** $C$ is $M$-big iff $|\{e \in M \mid e \cap C \neq \emptyset\}| > |M|/2$; $M$ is $k$-hyperlinked iff for all $S \subseteq E(H)$ with $|S| < k$, $H \setminus \bigcup S$ has an $M$-big component; $\mathrm{hlink}(H)$ = largest such $k$. **Exact match.**
  - **Touching, bramble, hyper-order, `hbramble-no` (§4, p. 7):** $X_1, X_2 \subseteq V(H)$ touch iff $X_1 \cap X_2 \neq \emptyset$ or $\exists e \in E(H)$ with $e \cap X_1 \neq \emptyset$ and $e \cap X_2 \neq \emptyset$. Bramble = set of pairwise touching connected subsets of $V(H)$. Hyper-order = least $k$ such that $\exists R \subseteq E(H)$ with $|R| = k$ and $\bigcup R \cap X \neq \emptyset$ for all $X \in B$. `hbramble-no(H)` = max hyper-order over all brambles. **Exact match.** (Note $\emptyset$ is excluded since hypergraphs in §2 have nonempty vertex set and $\emptyset$ touches nothing.)
  - **Robber and $k$ Marshals Game & `mw(H)` (§5, p. 8):** $k$ marshals on hyperedges $M \subseteq E(H)$ ($|M| \le k$); some fly in helicopters to new hyperedges $N \subseteq E(H)$ ($|N| \le k$); robber runs arbitrarily fast along paths of $H$ (i.e., paths of $\underline{H}$) not running through any vertex occupied by a marshal *before and after* the flight — i.e., avoiding $(\bigcup M) \cap (\bigcup N)$ — to a vertex outside $\bigcup N$. (Note: AGG05's proof of Lemma 4 contains a harmless source typo `H \ (\bigcup M \cup \bigcup N)` for `H \ (\bigcup M \cap \bigcup N)`.) `PROOF.md` also covers the weaker-for-marshals blocked set $\bigcup(M \cap N) \subseteq (\bigcup M) \cap (\bigcup N)$, simultaneous or single-marshal moves, and both opening-move conventions (robber starts in $V$ from $M = \emptyset$, or marshals land first on $M_0$ and robber picks in $V \setminus \bigcup M_0$). **Exact match.**
  - **Hypertree-width & Theorem 5 (§5, p. 8):** Tree decomposition + cover $(C_t)$ with $B_t \subseteq \bigcup C_t$ and special condition $(\bigcup C_t) \cap \bigcup_{u \in V(T_t)} B_u \subseteq B_t$. (AGG05 p. 8 prints `min{|C_t|}` as a typo for `max{|C_t|}`; both equal $3$ for a single-node decomposition.) Theorem 5 gives $\mathrm{mw}(H) \le \mathrm{ghw}(H) \le \mathrm{hw}(H) = \mathrm{mon\text{-}mw}(H)$. **Exact match.**

---

## 3. Independent Line-by-Line Mathematical Audit

- **Structure of $H_7$ (`PROOF.md:25–36`):**
  - $V = \{0,\dots,6\}$ ($n=7$), $E = \{e_0,\dots,e_8\}$ ($m=9$): $e_0=\{1,2\}$, $e_1=\{1,5\}$, $e_2=\{2,6\}$, $e_3=\{3,4\}$, $e_4=\{3,5\}$, $e_5=\{4,6\}$, $e_6=\{5,6\}$, $e_7=\{0,1,3\}$, $e_8=\{0,2,4\}$. Identical across `TARGET.md`, `PROOF.md`, and `verify.py`.
  - Simple, Sperner (no inclusion between distinct edges), edge sizes $(2,2,2,2,2,2,2,3,3)$, vertex degrees $(2,3,3,3,3,3,3)$ (sum $20$), automorphisms $(1\;2)(3\;4)(5\;6)$ and $(1\;3)(2\;4)$, primal graph has $7 + 3 + 3 = 13$ edges, and all 7 closed primal neighborhoods $N[0],\dots,N[6]$ match `PROOF.md:32–36`. **Valid.**
- **$\mathrm{hbramble\text{-}no}(H_7) = 2$ (`PROOF.md:40–53`):**
  - *Lower bound ($\ge 2$):* $\mathcal{B}_2 = \{\{0\},\{1\},\{2\}\}$ consists of connected singletons pairwise touching via $e_7, e_8, e_0$; no single edge contains $\{0,1,2\}$ (and $\{e_7, e_8\}$ hits all three), so hyper-order is $2$. **Valid.**
  - *Upper bound ($\le 2$):* Hand-checked all 4 steps:
    1. $V \setminus (e_6 \cup e_7) = \{2, 4\} \implies \exists A \in \mathcal{B},\; \emptyset \neq A \subseteq \{2, 4\}$.
    2. $V \setminus (e_6 \cup e_8) = \{1, 3\} \implies \exists B \in \mathcal{B},\; \emptyset \neq B \subseteq \{1, 3\}$.
    3. $V \setminus (e_1 \cup e_8) = \{3, 6\}$; since $6 \notin N[3] = \{0,1,3,4,5\}$, connected nonempty subsets are $\{3\}, \{6\}$; $N[6] = \{2,4,5,6\}$ is disjoint from $\{1,3\} \supseteq B$, ruling out $\{6\}$, so $\{3\} \in \mathcal{B}$.
    4. $V \setminus (e_5 \cup e_7) = \{2, 5\}$; since $5 \notin N[2] = \{0,1,2,4,6\}$, either $\{2\} \in \mathcal{B}$ (fails to touch $\{3\}$ since $3 \notin N[2]$) or $\{5\} \in \mathcal{B}$ (fails to touch $A$ since $N[5] = \{1,3,5,6\} \cap \{2,4\} = \emptyset$). Contradiction.
    **Airtight** (completely self-contained, human-checkable in lines).
- **$\mathrm{mw}(H_7) = \mathrm{ghw}(H_7) = \mathrm{hw}(H_7) = 3$ (`PROOF.md:57–84`):**
  - *Upper bound ($\mathrm{hw}(H_7) \le 3$):* Single-node rooted tree $\{r\}$ with $B_r = V$ and $C_r = \{e_6, e_7, e_8\}$. Covers all edges and vertices, $B_r = V = e_6 \cup e_7 \cup e_8$, special condition holds trivially ($V \cap V \subseteq V$), width $|C_r| = 3$. By Theorem 5, $\mathrm{mw}(H_7) \le \mathrm{ghw}(H_7) \le \mathrm{hw}(H_7) \le 3$. **Airtight.**
  - *Lower bound ($\mathrm{mw}(H_7) \ge 3$):* $\binom{9}{0} + \binom{9}{1} + \binom{9}{2} = 46$ marshal states $M$ ($|M| \le 2$). The empty state, all 9 singletons, and 31 of the 36 pairs leave a single connected component; the exact 5 pairs leaving 2 components and their components match `PROOF.md:68–74`. Across all $46 \times 46 = 2116$ ordered pairs $(M, N)$, $\sigma(M)$ and $\sigma(N)$ touch except for the 2 unordered pairs $(\{e_1, e_8\}, \{e_5, e_7\})$ ($\{3\}$ vs. $\{2\}$, blocked intersection $\{0,1,4\}$, escaped by $3\text{–}5\text{–}6\text{–}2$ via $e_4, e_6, e_2$) and $(\{e_2, e_7\}, \{e_4, e_8\})$ ($\{4\}$ vs. $\{1\}$, blocked intersection $\{0,2,3\}$, escaped by $4\text{–}6\text{–}5\text{–}1$ via $e_5, e_6, e_1$). For every touching pair $(M, N)$, a shared vertex or adjacent pair $(x, y) \in \sigma(M) \times \sigma(N)$ avoids $(\bigcup M) \cap (\bigcup N)$ since $\sigma(M) \cap \bigcup M = \emptyset$ and $\sigma(N) \cap \bigcup N = \emptyset$. Connectivity of $\sigma(M)$ and $\sigma(N)$ extends reachability to all vertex pairs $(r, r') \in \sigma(M) \times \sigma(N)$. Monotonicity $M_1 \subseteq M_2 \implies \sigma(M_2) \subseteq \sigma(M_1)$ holds across all pairs. **Airtight.**
  - *Clarification on escape paths:* In AGG05, paths follow the primal graph $\underline{H}$ avoiding blocked *vertices* (so a step $x\text{–}y$ inside a 3-edge $e_7$ when $0$ is blocked and $x=1, y=3$ is legal, just as in Lemma 4). Note that for the two length-3 escape paths above, all edges used are 2-edges completely disjoint from the blocked set.
- **Additional remarks (`PROOF.md:88–94`):**
  - *Tightness at $k=1$:* Valid for finite hypergraphs without isolated vertices (and $E \neq \emptyset$, per AGG05 p. 6 footnote $\ddagger$; see Nit 1). Any chordal + conformal finite hypergraph is $\alpha$-acyclic (BFMY 1983), giving $\mathrm{hw} = 1$; non-conformality gives a clique $K$ ($|K| \ge 3$) in no single edge (bramble $\{\{v\} : v \in K\}$), and an induced cycle $v_1\text{–}\dots\text{–}v_\ell\text{–}v_1$ ($\ell \ge 4$) gives bramble $\{\{v_1\}, \{v_2,\dots,v_{\ell-1}\}, \{v_\ell\}\}$ (any edge hitting all three contains $v_1, v_\ell$, and some $v_j$ with $2 \le j \le \ell-1$, forcing at least one chord since $\ell \ge 4$). **Valid.**
  - *$\mathrm{hlink}(H_7) = 2$:* Valid ($M_0 = \{e_0, e_1, e_2\}$ is 2-hyperlinked; all 511 nonempty $M \subseteq E$ fail 3-hyperlinkedness; $\emptyset$ is vacuously 0-hyperlinked).
  - *Minimality:* All 9 edge deletions and all 7 induced vertex deletions $H_7 \setminus \{v\}$ remain connected and satisfy $\mathrm{mw} \le 2$ and $\mathrm{hbramble\text{-}no} \le 2$.

---

## 4. Computational Verification

### 4.1 Repository Verifier (`verify.py`)

- **Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/adler-gottlob-grohe-dmtcs3424-hbramble-mw/verify.py
  ```
- **Exit code:** `0` (`stderr`: `0` bytes, zero warnings)
- **Verbatim stdout:**
  ```text
  H_7: n=7, m=9, Sperner=True, hlink=2, hbramble-no=2, mw=ghw=hw=3
  Checked 106 connected subsets, 36 proof tuples, 2116 marshal transitions, 511 hlink subsets, 16 deletions.
  ALL_CHECKS_PASSED
  ```

### 4.2 Independent Clean-Room Sanity Checks (`cleanroom_h7.py`)

Implemented from scratch with bitmasks (zero code reused from `verify.py`), using a **vertex-level** $(M, r)$ retrograde game solver (rather than component-level) and an exact MRV clause-hitting clique search on the 106-vertex touching graph:

- Verified `H_7` has `13` primal edges, `106` nonempty connected subsets, and exact `hbramble-no(H_7) = 2`.
- Verified `mw(H_7) = 3` (`k=1, 2` robber wins; `k=3` marshal wins) across all 8 combinations of `{standard blocking (\bigcup M)\cap(\bigcup N), weak blocking \bigcup(M\cap N)} × {simultaneous moves, at-most-1-marshal moves} × {robber starts at M=\emptyset, marshals place M_0 first}`.
- Verified the exact 5 disconnected marshal pairs and all remaining 31 connected pairs, 9 singletons, and empty set.
- Verified `hlink(H_7) = 2` directly over all 511 nonempty subsets.
- Verified all 16 deletions (9 edge deletions, 7 induced vertex deletions) stay connected and satisfy $\mathrm{mw} \le 2$ (under both start conventions) and $\mathrm{hbramble\text{-}no} \le 2$.
- Sanity-checked AGG05 Example 1 ($\mathrm{hbramble\text{-}no} = 2, \mathrm{mw} = 2$) and Example 3 ($K_5$: $\mathrm{hbramble\text{-}no} = 3, \mathrm{mw} = 3$).
- External AST check of `verify.py` confirmed zero `float`/`complex` constants and zero calls to `float`, `complex`, `pow`, `divmod`, `round`, `eval`, `exec`, `compile`, `__import__`, `getattr`, `setattr`, or `delattr`.

---

## 5. Blocking Defects & Minor Non-Blocking Nits

### Blocking Defects
None.

### Minor Non-Blocking Nits
1. **`PROOF.md:90` (isolated-vertex assumption):** The characterization $\mathrm{hbramble\text{-}no}(H) = 1 \iff \mathrm{mw}(H) = 1 \iff \mathrm{hw}(H) = 1$ (and equivalence $\mathrm{hw}(H) > 1 \iff$ not $\alpha$-acyclic) implicitly assumes $H$ has no isolated vertices and $E \neq \emptyset$ (matching AGG05 p. 6 footnote $\ddagger$, which disregards isolated vertices).
2. **`PROOF.md:5` ("vertex- and edge-minimal"):** Slightly ambiguous phrasing vs. `TARGET.md:30` ("vertex- and edge-deletion minimal"); the proof establishes minimality under single-vertex and single-edge deletion, not global minimality of $|V| = 7$ over all separating hypergraphs.
3. **`TARGET.md:6` (`age_years: 21.5`):** EuroComb 2005 took place in September 2005 (~21.3 yrs to Dec 2026); Crossref records `issued: 2005-01-01` (~22.0 yrs). Also `TARGET.md` frontmatter omits the explicit `identifiers` list field noted in `CHARTER.md:121` (the DOIs are inside `source`), and `TARGET.md:5` writes the AGG07 title in title case whereas Crossref/OpenAlex list *"Hypertree width and related hypergraph invariants"*.
4. **`PROOF.md:100` (relative invocation path):** Writes `.venv/bin/python -B -W error -u verify.py` instead of the repo-root path `targets/adler-gottlob-grohe-dmtcs3424-hbramble-mw/verify.py` (which `TARGET.md:36` gives correctly).
5. **`verify.py:31, 166, 177` (general-case helper edge cases, never triggered here):**
   - `ast_audit` (L31) does not list `complex`, `round`, or `__import__` in its banned call-name set (verified absent externally).
   - `has_k_marshal_win_exact` (L166) checks `len(alive[()]) == 0`, which equals marshal-first winning on connected hypergraphs (all tested hypergraphs here are connected, verified independently).
   - `has_hb_at_least_3` (L177) uses `subsets_of_size(..., 2)` without guarding `m < 2` (all tested hypergraphs here have `m >= 6`).
6. **`PROOF.md` missing dedicated Non-Claims section:** Residuals/non-claims are recorded in Section 6 below (notably AGG07 VoR PDF non-inspection and non-global $|V|$ minimality).

---

## 6. Explicit Non-Claims & Residuals

- **Journal version AGG07 full text:** Only the 2005 EuroComb DMTCS proceedings PDF (`doi:10.46298/dmtcs.3424`) was inspected directly in full. The full journal version (*Eur. J. Comb.* **28**(8):2167–2181, 2007, `doi:10.1016/j.ejc.2007.04.013`; OpenAlex `W2008536061`, `is_oa: true`, bronze OA on ScienceDirect, `cited_by_count: 146`) PDF was **not** inspected directly to verify whether AGG07 modified any definitions or resolved the second inequality (recommended to confirm/disclose at Gate 3).
- **Global minimality:** Only single-vertex and single-edge deletion minimality of $H_7$ is proved; existence of a separating hypergraph on $\le 6$ vertices is not ruled out.
- **Unbounded/larger gaps:** Only the gap $(2, 3)$ is established (refuting equality $\mathrm{hbramble\text{-}no} = \mathrm{mw}$); whether $\mathrm{mw}(H) - \mathrm{hbramble\text{-}no}(H)$ or $\mathrm{mw}(H) / \mathrm{hbramble\text{-}no}(H)$ can be larger is not addressed.
- **Novelty:** Bounded `search_web` spot-checks found no prior separation of `hbramble-no < mw`; full Gate 2/3 novelty clearance (including AGG07 and Adler's 2006 thesis and citing papers) stays with the watch lane.
- **Formalization:** Verification is in pure-stdlib Python (not Lean) and is not peer review.
