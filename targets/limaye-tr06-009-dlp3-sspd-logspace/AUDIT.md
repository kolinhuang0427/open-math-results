# Blind Adversarial Pro Audit — `limaye-tr06-009-dlp3-sspd-logspace`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, blind to author scratch notes)
- **Timestamp:** `2026-12-19T19:57Z`
- **Round:** 1
- **Verdict:** **`FAIL — REPAIRABLE`**

---

## Executive Assessment

All core mathematical results of Theorems 1–4 and Corollaries 1.5–1.6 are **sound and substantial**, directly answering the structural classification question of `ECCC TR06-009` / *Comput. Complexity* **18**(3):377–412 (2009), §7 Bullet 4 (verified directly against downloaded primary source `mpcvp-cc.pdf` pp. 24–25) while clearly delineating the still-open questions ($\mathsf{DLP}_3 \stackrel{?}{=} \mathsf{L}$, $\mathsf{DLP}_3 \stackrel{?}{=} \mathsf{DLP}_1$, $\mathsf{DLP}_3 \stackrel{?}{=} \mathsf{coDLP}_3$). In particular, Meridian Slit Unrolling (Lemma 2.2), parallel outer-face gluing (Lemma 2.3), embedding-independent $H^+$ biconnectivity + dual `SSPD` $H^*$ + contiguous arcs + 4-way lens trichotomy + logspace 2-realizer (Lemmas 3.2–3.3), deterministic in-tree divergence duality for `st-OrderIdeal` (Lemma 4.2), and both `LGGR` $\le_{\mathrm{proj}}^{\mathsf{FO}}$ reductions (Theorem 4) survive aggressive adversarial testing (including independent tests on a 5-ring winding spiral `SSPD`, asymmetric flipped $H^+$ embeddings, and non-grid corner `st-OrderIdeal` instances).

However, **four concrete repairable defects** (two technical complexity/quantifier bugs + two missing proof justifications & bibliographic/citation details) must be patched in `PROOF.md` (and `TARGET.md` L2) before Gate 3:

---

## Blocking Issues (Must Repair)

### 1. Overclaimed $\le_m^{\mathsf{AC}^0}$ Reductions in Lemma 3.4(3), Proof of Theorem 2, and §1.2 (`PROOF.md` L94, L241, L247, L256)
- **Lines:** `PROOF.md` L241 (`EditDist_poly <=_m^{AC^0} st-DLP_3` and `LCS <=_m^{AC^0} st-DLP_3`), L256 (chain displaying `EditDist_poly <=_m^{AC^0} st-DLP_3`), and L94 (`Hunt–Szymanski (1977) gives LCS <=_m^{AC^0} LIS`).
- **Gap:**
  1. In Lemma 3.4(3) (L241–247), subdividing each grid edge $e$ into a variable, input-dependent number $L(e) \in [1, 2(W+1)]$ of edges (or including a length-3 match diagonal iff $A[i+1] = B[j+1]$) is **not** in $\mathsf{AC}^0$ as written:
     - If the output graph is encoded on a fixed vertex set (standard for $\mathsf{AC}^0$), unused subdivision slots become **isolated vertices**, violating the `SSPD` definition (an isolated vertex is simultaneously a source and a sink).
     - If the output compacts only active vertices into contiguous indices $1, \dots, N'$, computing vertex IDs requires prefix sums $\sum_{e' < e} (L(e') - 1)$ (or counting earlier matches $A[i'] = B[j']$), which is $\mathsf{TC}^0$-complete and outside $\mathsf{AC}^0$.
  2. In L94, Hunt–Szymanski's reduction `LCS -> LIS` outputs only matching pairs $(i, j)$ and (for permutation `LIS` as defined at L79) ranks them by $j$; both compaction and ranking require counting ($\mathsf{TC}^0 \subseteq \mathsf{L}$, not $\mathsf{AC}^0$).
- **Fix (either option is clean):**
  - **Option A (make Lemma 3.4(3) genuinely $\le_m^{\mathsf{AC}^0}$):** Replace $W + 1$ by $W + 2$ in L242–246 so every grid edge gets length $L(e) \in [2, 2W + 4]$, allocate a fixed pool of $2W + 3$ internal vertices $v_{e,1}, \dots, v_{e, 2W+3}$ inside each grid edge's planar lens $e = (u, v)$, wire the chain $u \to v_{e,1} \to \cdots \to v_{e, L(e)-1} \to v$ of length $L(e) \ge 2$, and wire every unused vertex $v_{e, r}$ ($r \ge L(e)$) as a parallel 2-edge bypass $u \to v_{e, r} \to v$ inside the lens (length $2 \le L(e)$ never improves max length, keeping simplicity, `st`-planarity, `SSPD`, and zero isolated vertices with a fixed vertex set); for direct `LCS`, use the 2-node lens gadget (length 3 on match, two parallel length-2 paths on mismatch). (And update L94 to $\le_m^{\mathsf{TC}^0} \subseteq \le_m^{\mathsf{L}}$.)
  - **Option B (simplest):** Downgrade `EditDist_poly <=_m^{AC^0} st-DLP_3` and `LCS <=_m^{AC^0} st-DLP_3` in L241/L256 and Hunt–Szymanski in L94 to $\le_m^{\mathsf{TC}^0}$ (since Theorem 2 is stated under $\le_m^{\mathsf{L}}$ and $\mathsf{TC}^0 \subseteq \mathsf{L}$).

### 2. Arbitrary-Pair `(G, s, t, k)` vs. Unique-Source/Sink `(G, s_0, t_0, k)` Conflation (`PROOF.md` L76–77, L164, L267–276)
- **Lines:** `PROOF.md` L72 vs. L164, and L76–77 vs. L271–276.
- **Gap:**
  1. At L72, fixed-pair $\mathrm{LongPath}(\mathcal{C})$ takes **arbitrary** vertices $s, t \in V(G)$ (matching `CC 2009` Fig. 3.1 Step 1, which queries $v \to t$ for arbitrary $v$). Yet L164 asserts *"for an `SSPD`, fixed-pair `(G, s, t, k)` and any-pair `(G, k)` coincide identically because every maximal path starts at the unique source $s$ and ends at the unique sink $t$."* That holds **only** when $s, t$ are the unique source and unique sink; for an arbitrary pair $(u, v)$ in an `SSPD`, they do not coincide identically, though they are **$\le_m^{\mathsf{L}}$-equivalent** because Lemma 2.1 trims $(G, u, v, k)$ in $\mathsf{L}$ to an `SSPD` $G'$ with unique source $u$ and unique sink $v$.
  2. Similarly, in Lemma 4.1 (L271–276), the proof states $\tau(t) - \tau(s) = n - 1$ and substitutes $(W + 1)(n - 1)$ into all three thresholds (L272, L274–276). If $s, t$ in `SSPD-Dist` / `Weighted-SSPD` (L76–77) are arbitrary vertices of the `SSPD`, $\tau(t) - \tau(s) \neq n - 1$ (and $s \not\rightsquigarrow_G t$ is possible).
- **Fix:**
  - At L164, clarify that arbitrary fixed-pair $(G, u, v, k)$ on an `SSPD` trims in $\mathsf{L}$ via Lemma 2.1 to a source-to-sink `SSPD` instance, on which source-to-sink fixed-pair and any-pair coincide identically.
  - At L76–77 and L267, either explicitly state that $(s, t)$ are the unique source and unique sink of $G$ (noting arbitrary query pairs reduce to this in $\mathsf{L}$ via Lemma 2.1 preserving edge weights), or begin Lemma 4.1 by trimming $(G, s, t)$ via Lemma 2.1 (or checking $s \rightsquigarrow_G t$ and using $\tau(t) - \tau(s)$ consistently).

### 3. Missing Short Justifications & Edge Cases in Lemma 2.2 / Theorem 1 / Lemma 3.2 / Lemma 4.2
- **`PROOF.md` L122 vs. L142 (`Lemma 2.2` isolated-vertex wording):** L122 qualifies *"every non-isolated source and every non-isolated sink"* while L142 writes *"By (2), every source of $\widetilde{G}$ ... lies on $F_{\mathrm{outer}}$."* In fact, because $Q \subseteq T^*$ is acyclic in $G^*_{\mathrm{undir}}$, $Q$ contains no dual cycle and hence no primal edge cut — so $G \setminus Q$ is connected and $\widetilde{G}$ is **always connected with zero isolated vertices** (for connected $G$, $n \ge 2$)! Adding this 1-sentence justification removes the L122/L142 mismatch and strengthens Lemma 2.2(1)–(2).
- **`PROOF.md` L167–173 (`Theorem 1`):** Explicitly handle the $n = 1$ connected-component base case before Steps 2–3 (since Lemma 2.2 assumes $n \ge 2$ and $|E| = 0$ has no faces), and add the 1-line deterministic $\mathsf{L}$ scan over $O(n)$ single faces / $O(n^2)$ face pairs to find $(f_1, f_2)$ covering $\mathrm{Src}(G)$.
- **`PROOF.md` L200 & L285 (`Lemma 3.2` $\to$ `Lemma 4.2`):** Lemma 4.2 L285 cites Lemma 3.2 for *"its dual **`st`-planar** `SSPD` $H^*$"*, whereas Lemma 3.2 L200 only states "simple planar `SSPD`". Add the 1-line justification in Lemma 3.2(2) that $H^*$ is `st`-planar because $e_a^* = (s^*, t^*)$ is an edge of the planar dual $(H^+)^*$, so $H^* \cup \{(s^*, t^*)\}$ is planar. Also handle $n = 1, k \ge 1$ (fixed NO) in Lemma 4.2 Direction 1 (L285/L292).
- **`PROOF.md` L300 (`Lemma 4.2` Direction 2 bond-cycle duality):** Add the 2-sentence justification for the bijection between proper nonempty order ideals $I$ of $D$ and simple directed $s^*$-$t^*$ paths $P^*$ in $D^*_{\mathrm{multi}}$: for any proper nonempty order ideal $I$ ($s \in I, t \notin I$), both $D^+[I] = D[I]$ and $D^+[(V \setminus I) \cup \{x_{\mathrm{virt}}\}]$ are connected, so their cut is a minimal edge cut (bond) of $D^+$ containing $e_a$ and avoiding $e_b$, which corresponds by planar duality on $S^2$ bijectively to a simple directed cycle $P^* \cup \{e_a^*\}$ in $(D^+)^*$ (and because $P^*$ is simple, it uses at most one edge per parallel dual class $(f_1, f_2)$, justifying keeping $\max w(e)$).

### 4. Primary-Source Journal Title & Gate 2 Citation Polish (`TARGET.md` L2, `PROOF.md` L5, L55, L94)
- **Primary-source title (`TARGET.md` L2, `PROOF.md` L5):** The *Comput. Complexity* **18**(3):377–412 (2009) journal paper (`mpcvp-cc.pdf` p. 1) is titled **"Upper Bounds for Monotone Planar Circuit Value and Variants"** (while `ECCC TR06-009` / *STACS 2006* was titled *"Evaluating Monotone Circuits on Cylinders, Planes and Tori"*). Distinguish the two titles accurately.
- **Gate 2 literature citations (`notes/novelty-gate2-watch-4.md`):** Cite Cheng–Jin–Li–Zheng (`arXiv:2002.08498v4`, 2020) alongside Hunt–Szymanski (1977) for the logspace `LCS` $\to$ `LIS` reduction (`ReduceLCStoLIS`), and optionally reference Matsumoto–Kiyomi (`arXiv:2611.31831v2`, Nov/Dec 2026, $O(\sqrt{n}/2^{\delta\sqrt{\log n}})$-bit deterministic `LIS`) when framing the open $\mathsf{DLP}_3 \stackrel{?}{=} \mathsf{L}$ barrier at L55.
- **Minor uniformity note (L341, Proof 4(a)):** Briefly note why the sorted order $p_0, \dots, p_{L-1}$ is DLOGTIME-uniform ($\mathsf{FO}[\mathrm{BIT}]$): either via the closed-form piecewise-quadratic rank formula in $(n, I, u)$ (computable in $\mathsf{FO}[\mathrm{BIT}]$ since $O(\log n)$-bit $+, \times$ and integer roots are $\mathsf{FO}[\mathrm{BIT}]$-definable), or equivalently by indexing a fixed box $(I, u, \mathrm{type}) \in [6..6n+2] \times [1..n] \times \{0, 1, 2\}$ and emitting out-of-range slots as decreasing filler $L_{\max} - idx$.

---

## Mechanical Verification Receipt

- **Author `verify.py` re-run:** `.venv/bin/python -B -W error -u targets/limaye-tr06-009-dlp3-sspd-logspace/verify.py` → exit `0`, all 8 suites + AST self-audit `PASS`.
- **External zero-float AST audit:** Checked `ast.Constant` (`float`/`complex`), `ast.Div`, and `float()`/`complex()` calls on `verify.py` → `[] [] []` (strict zero floats).
- **Independent adversarial stress tests (auditor):**
  1. 5-ring winding spiral non-`st`-planar `SSPD` ($\max = 16$, winding $5\times$): Meridian unrolling + dual 2-realizer + `LIS` exact match (`18 = 16 + 1 + 1`).
  2. Asymmetric flipped planar embeddings of $H^+$ on a 2-diamond series-parallel `SSPD`: distinct permutations `[1, 4, 2, 3, 5, 7, 8, 6, 9]` vs `[1, 4, 2, 3, 5, 8, 6, 7, 9]` both yield exact $\mathrm{LIS} = 7 = \max(H) + 1$.
  3. Lemma 4.2 (both directions) on non-grid corner `st`-planar `SSPD`s (`n=2`, `direct_st_chord`, `series_cut_vertex`) across mixed, all-negative, all-positive, and all-zero weights: 100% exact match against exhaustive order-ideal enumeration.
  4. Proved algebraically that $Q \subseteq T^*$ acyclic $\implies G \setminus Q$ connected $\implies \widetilde{G}$ is always connected with zero isolated vertices (confirming Lemma 2.2 holds even more cleanly than currently stated).

---

## Round 2 Re-Audit (`2026-12-19T20:06Z`)

- **Verdict:** **`FAIL — REPAIRABLE` (1 tiny 3-line notation slip introduced in Repair 1)**
- **Round 1 items verified resolved:**
  1. Fixed-vertex $(2W+3)$-node planar bypass-lens gadget in Lemma 3.4(3) (`PROOF.md` L241–246, verified in `verify.py` Suite 6) makes `EditDist_poly <=_m^{AC^0} st-DLP_3` genuinely $\mathsf{AC}^0$ with zero isolated vertices; Hunt–Szymanski cleanly updated to $\le_m^{\mathsf{TC}^0} \subseteq \le_m^{\mathsf{L}}$ citing Cheng–Jin–Li–Zheng (`arXiv:2002.08498v4`) at L94 & L253.
  2. Arbitrary-pair $(G, s, t, k)$ vs. unique-source/sink conflation completely fixed at L164 and Lemma 4.1 L267–276 (trimming to $G_0$ via Lemma 2.1 so $\tau(t) - \tau(s) = n_0 - 1$ holds unconditionally).
  3. All 4 short justifications cleanly added (`Q \subseteq T^*` acyclic $\implies \widetilde{G}$ connected with zero isolated vertices + verified in `verify.py`, $n = 1$ + $\mathsf{L}$-scan of $(f_1, f_2)$ in Theorem 1 L167, `st`-planarity of $H^*$ via $e_a^*$ in Lemma 3.2 L200/L206 + $n=1$ in Lemma 4.2 L285, and $D^+$ bond-cycle bijection in Lemma 4.2 L300).
  4. *Comput. Complexity* 2009 journal title fixed in `TARGET.md` L2 & `PROOF.md` L5, Gate 2 citations (`2002.08498v4`, `2611.31831v2`) added, and Proof 4(a) upgraded to the genuinely DLOGTIME-uniform fixed coordinate-box $(I, \tilde{J})$ $\mathsf{FO}[\mathrm{BIT}]$-projection (verified across all 4096 `3×3` + 200 random `LGGR` instances in `verify.py` Suite 8; external zero-float AST `[] [] []`, exit `0`).
- **Sole remaining item (10-second fix):**
  - **`PROOF.md` L241, L247, L364 (and `verify.py` comment L1678):** The new direct fixed-vertex 2-node diagonal-lens reduction for `LCS -> st-DLP_3` is labeled $\le_{\mathrm{proj}}^{\mathsf{FO}}$, but testing $A[i+1] = B[j+1]$ depends on **both** characters $A[i+1]$ and $B[j+1]$ ($\ge 2$ input bits, not $\le 1$ input bit as required for a first-order *projection*). Replace $\le_{\mathrm{proj}}^{\mathsf{FO}}$ by $\le_m^{\mathsf{FO}}$ (equivalently $\le_m^{\mathsf{AC}^0}$) at L241, L247, and L364 (and update the `verify.py` L1678 comment). Once patched, Round 3 is an immediate `PASS`.

---

## Round 3 Final Re-Audit (`2026-12-19T20:07Z`)

- **Verdict:** **`PASS`**
- **Verified patched:** `PROOF.md` L241, L247, L364 and `verify.py` docstring/Suite 6 comment now cleanly label the direct 2-node diagonal-lens `LCS -> st-DLP_3` reduction as $\le_m^{\mathsf{FO}}$ ($= \le_m^{\mathsf{AC}^0}$), reserving $\le_{\mathrm{proj}}^{\mathsf{FO}}$ strictly for the genuine single-bit `LGGR` projections in Theorem 4.
- **Final mechanical check:** `.venv/bin/python -B -W error -u targets/limaye-tr06-009-dlp3-sspd-logspace/verify.py` → exit `0` (all 8 suites `PASS`, external zero-float AST `[] [] []`). Cleared for Gate 3 independent pre-publication novelty check.
