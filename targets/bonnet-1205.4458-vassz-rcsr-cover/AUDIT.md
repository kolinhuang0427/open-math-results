# Blind Pro Audit (Pass 1) — `bonnet-1205.4458-vassz-rcsr-cover`

- **Auditor:** `audit-4` (`auto` / Gemini Pro Next, strictly blind — read ONLY `PROOF.md` and `verify.py`; did not read `TARGET.md` or `notes/`)
- **Timestamp (UTC):** `2026-12-26T05:50:00Z`
- **Verdict:** **`NEEDS_FIX`**

## Executive Summary

The core mathematical proof of **Theorem 1** (Lemma 1, Lemma 7.1 dichotomy, Proposition 2, Theorem 3 Zero-Plane Finiteness, Fact 4 invocation of zero-test-free plain-$\mathrm{VASS}$ basic asymptotic overapproximation, Lemma 5 interior-facet separation, and Proposition 6 recursive facet-refinement procedure `Solve`) is **mathematically sound** and genuinely resolves the open problem of Bonnet, Finkel, Leroux, and Zeitoun (*LMCS* **8**(2:11), 2012, pp. 3, 20, 23).

However, this blind adversarial audit found **two concrete, objective technical defects** (one factual complexity/citation error against Guttenberg–Czerwiński–Lasota *LICS 2025* in `Fact 4`, and one genuine edge-case quantifier slip at $x = \mathbf{0}$ plus $\mathbb{Q}_{\ge 0}$ vs $\mathbb{R}_{\ge 0}$ cone drift in `Lemma 5`) along with **four minor precision nits** in `PROOF.md`. All are surgical fixes requiring no structural changes to the proof. Once corrected, the proof should pass cleanly.

---

## 1. Primary Source Verification

### 1.1 Bonnet, Finkel, Leroux, and Zeitoun (LMCS 2012)
- **Downloaded VoR PDF:** `https://lmcs.episciences.org/870/pdf` (`HTTP 200`, `381,343` B, `25` pp., SHA-256 `d24bd3ea1428740e1fb18e1c7fba4ca10383c98dc5587cd06e02f53b8ca5cd0e`).
- **Metadata verified (pp. 1, 25):** *Model Checking Vector Addition Systems with one zero-test*, Rémi Bonnet, Alain Finkel, Jérôme Leroux, and Marc Zeitoun, *Logical Methods in Computer Science* **8**(2:11), 2012, pp. 1–25; submitted Oct. 7, 2011; published Jun. 19, 2012; `doi:10.2168/LMCS-8(2:11)2012`; license: **CC BY-ND 2.0** (*Creative Commons Attribution-NoDerivs License*, `http://creativecommons.org/licenses/by-nd/2.0/`, p. 25).
- **Verbatim open-problem quotes (`PROOF.md:7–9`):** Checked against VoR PDF pp. 3, 20, 23 — all three quotes are **exact verbatim matches** (also confirmed §1 p. 5 wording: *"contrary to the situation without any zero-test, this is obtained by reducing this problem to the reachability problem, and not to the computation of the cover. Whether a reduction to this simpler problem exists is left open"*).
- **Definitions verified (pp. 5–6, 14–22):** $\mathbb{N}_\omega$, $\mathrm{Lim}$, minimal basis (eqs. 2.1–2.5), $\Downarrow_f$, Theorem 6.6 (p. 19, computing minimal basis of $\mathrm{Cover}(V_z)$ using only plain $\mathrm{VAS}$ reachability), Definition 7.1 ($\mathrm{VASS}_z$ and `RCSR`, p. 20), Lemma 7.1 and its proof (pp. 20–21, noting Bonnet's proof uses 0-indexed $y_j(0) = y_k(0)$ for the first coordinate), and Theorem 7.3 ($\omega$-regular / `LTL` model-checking via product with a Büchi automaton, p. 22). All match `PROOF.md`.
- **Satisfaction of the open problem (including §8 p. 23):** Section 8 (p. 23) explicitly distinguishes plain $\mathrm{VAS}$ reachability (unavoidably used already in Section 4 to compute the $\mathrm{VAS}_z$ cover) from **$\mathrm{VAS}_z$ reachability** (used in Section 7 to decide `RCSR`), asking whether $\mathrm{VAS}_z$ reachability can be avoided. `PROOF.md` uses $|Q| + 1$ calls to $\mathrm{VASS}_z$ cover computation plus strictly zero-test-free plain-$\mathrm{VASS}$ ($k = 0$) primitives (coverability-based `RCSR`, plain-$\mathrm{VASS}$ reachability / basic linear asymptotic overapproximation, facet enumeration, ILP) with **zero invocations of $\mathrm{VAS}_z$ or $\mathrm{VASS}_z$ reachability**. This genuinely resolves both the §7 and §8 formulations.

### 1.2 Guttenberg, Czerwiński, and Lasota (`arXiv:2502.07660v2`, LICS 2025)
- **Downloaded PDF:** `https://arxiv.org/pdf/2502.07660v2` (`HTTP 200`, `696,078` B, `25` pp., SHA-256 `e86eb337e11c7ace88b7364c9612c8d7fe384036d2bca97c141397f1ea68020d`, dated 19 May 2025).
- **Verified cited results (pp. 3–10, 13–15):**
  - **Definition IV.1 (p. 3):** Asymptotic overapproximation $X \trianglelefteq_g L$ for hybridlinear $L = B + \mathbb{N}(F)$ using $w \in \mathbb{N}_{\ge 1}(F)$ — matches `PROOF.md:141–144`.
  - **Lemma IV.3 (pp. 3, 14) & Lemma IV.5 (p. 4):** Non-degenerate intersection preserves $\trianglelefteq_g$, and $\dim(L \setminus (p + L)) < \dim(L)$ for $p \in \mathbb{N}(F)$ — matches.
  - **Definition V.2 & Lemma V.3 (pp. 4, 15):** $\mathcal{C}$-m-eVASS sections $X = \pi(R \cap S)$ and PTIME reduction to $WZT(I, I', n)$ (which also implies PTIME closure of plain-$\mathrm{VASS}$ sections under intersection with a single linear set $S$ by appending the Lemma V.3 move-and-zero-test gadget on fresh counters) — matches.
  - **Theorem V.6 at $k = 0$ (p. 5):** Plain $\mathrm{VASS}$ are monotone $\mathrm{Semil}$-eVASS, so their sections of dimension $d'$ are approximable (with **hybridlinear**, not necessarily basic, $L_j$) in $\mathbf{F}_{2d' + 4}$, using only Algorithm 1 (plain-$\mathrm{VASS}$ KLM decomposition, backward coverability, and ILP — zero $\mathrm{VASS}_z$ reachability). Note that SCC-exit counter deletions in Algorithm 1 can be eliminated in favor of plain-$\mathrm{VASS}$ sections (`p. 4`: *"monotone $\mathrm{Semil}$-eVASS ... have the same sections as VASS"*).
  - **Setup Step A2 (p. 6):** Converts hybridlinear $X_j \trianglelefteq_g L_j$ (with $\alpha = 2d' + 4$) into **basic linear** $X'_{j, l} \trianglelefteq_{\mathrm{basic}} b'_{j, l} + \mathbb{N}(F'_{j, l})$ by splitting $B_j$ (Lemma IV.3 / Lemma A.1), shifting $b'_j = b_j + p_j \in X_j$, and recursing on $X_j \cap (L_j \setminus (p_j + L_j))$ via Lemma IV.5. **Crucially, GCL25 p. 6 explicitly states: *"A2 is running in $\mathbf{F}_{\alpha + 1}$: We have $g \in \mathbf{F}_\alpha$, and recursion depth is at most the number of counters $n$, i.e. linear."*** Thus at $k = 0$ ($\alpha = 2d' + 4$), Fact 4 runs in **$\mathbf{F}_{2d' + 5}$**, NOT $\mathbf{F}_{2d' + 4}$ (see Defect 1 below).

---

## 2. Blocking Defects Requiring Fix (`NEEDS_FIX`)

### Defect 1 (Factual complexity/citation error & undefined symbol in `Fact 4`, `PROOF.md:148`)
`PROOF.md:148` states:
> *"(This is Theorem V.6 at priority $k = 0$ combined with setup step A2 and Lemma V.3 of Guttenberg–Czerwiński–Lasota, LICS 2025, `arXiv:2502.07660v2`, pp. 4–6; plain-$\mathrm{VASS}$ sections are closed under intersection with linear sets in polynomial time, and at $k = 0$ the algorithm runs in $\mathbf{F}_{2d'+4}$ using only plain-$\mathrm{VASS}$ primitives.)"*

Three concrete issues here:
1. **Wrong fast-growing hierarchy level ($\mathbf{F}_{2d'+4}$ vs $\mathbf{F}_{2d'+5}$):** Theorem V.6 at $k = 0$ produces *non-basic hybridlinear* overapproximations in $\mathbf{F}_{2d'+4}$ ($\alpha = 2d'+4$). Running setup step **A2** on top of it to obtain the *basic linear* overapproximations $X_j \trianglelefteq_{\mathrm{basic}} b_j + \mathbb{N}(F_j)$ claimed in Fact 4 increases the level by $+1$ to **$\mathbf{F}_{2d'+5}$** (GCL25 p. 6: *"A2 is running in $\mathbf{F}_{\alpha+1}$"*).
2. **Undefined symbol $d'$:** The symbol $d'$ is never defined anywhere in `PROOF.md`. It should be explicitly defined as the cycle-space dimension of the underlying plain $\mathrm{VASS}$ (at most its counter count $1 + |F| + 2k$; note also that Lemma V.3's PTIME gadget has cycle-space dimension $1$ on the auxiliary states, so the dimension after Lemma V.3 is $\max(\dim(V), 1)$).
3. **Minor precision on A2's remainder decomposition:** While intersecting $X$ with a single linear set $S$ is in PTIME (via Lemma V.3), inside A2 decomposing $L_j \setminus (p_j + L_j)$ into linear sets uses Presburger arithmetic / semilinear complementation (elementary, well within $\mathbf{F}_2 \subseteq \mathbf{F}_{2d'+5}$). Also note stripping $\mathbf{0}$ from $F_j$ (and handling $F_j = \emptyset$ by testing $b_j \in X_j$ via GCL25 Cor. V.7 at $k=0$) ensures $F_j \subseteq \mathbb{N}^{2k} \setminus \{\mathbf{0}\}$ and $b_j \in X_j$.

### Defect 2 (Edge-case quantifier slip at $x = \mathbf{0}$ & cone-field drift in `Lemma 5`, `PROOF.md:154–167`)
1. **Zero-vector edge case ($x = \mathbf{0}$) in `Lemma 5(1)` (`PROOF.md:163`):**
   - `PROOF.md:154` defines $\mathrm{int}(\mathbb{N}(F)) := \{u \in \mathbb{N}(F) : \forall x \in \mathbb{N}(F),\; \exists m \in \mathbb{N}_{>0},\; m u - x \in \mathbb{N}(F)\}$ requiring **$m \in \mathbb{N}_{>0}$**.
   - In the $(\Leftarrow)$ proof (`PROOF.md:163`), the text writes: *"Summing over the generators of any $x = \sum_{f \in F} \lambda_f f \in \mathbb{N}(F)$ gives $(\sum_{f \in F} \lambda_f D_f) u - x \in \mathbb{N}(F)$, so $u \in \mathrm{int}(\mathbb{N}(F))$."*
   - When $x = \mathbf{0} \in \mathbb{N}(F)$, every $\lambda_f = 0$, so $m = \sum_{f \in F} \lambda_f D_f = 0 \notin \mathbb{N}_{>0}$!
   - **Fix (1 clause):** Explicitly handle $x = \mathbf{0}$ by setting $m = 1 \in \mathbb{N}_{>0}$ (giving $1 \cdot u - \mathbf{0} = u \in \mathbb{N}(F)$), and use $m = \sum_{f \in F} \lambda_f D_f \in \mathbb{N}_{>0}$ for $x \neq \mathbf{0}$.
2. **Real vs. rational cone notation drift (`PROOF.md:155, 163, 167`):**
   - `PROOF.md:155` defines $C(F) := \mathbb{Q}_{\ge 0}(F) \subseteq \mathbb{R}_{\ge 0}^{2k}$ (rational combinations only), yet takes the topological relative interior $\mathrm{relint}(C(F))$ and writes $C(F) = \mathrm{span}_{\mathbb{R}}(F) \cap \bigcap_{\ell=1}^s \{y : a_\ell \cdot y \ge 0\}$ on line 167 (which is the **real** cone $\mathbb{R}_{\ge 0}(F)$).
   - **Fix:** Define $C(F) := \mathbb{R}_{\ge 0}(F) \subseteq \mathbb{R}_{\ge 0}^{2k}$, and note in (1) that for rational $u \in \mathbb{N}(F) \cap \mathrm{relint}(C(F))$ and $f_0 \in F$, choosing rational $0 < p/q \le \epsilon$ gives $u - \frac{p}{q} f_0 \in C(F) \cap \mathbb{Q}^{2k} = \mathbb{Q}_{\ge 0}(F)$ (since $F \subseteq \mathbb{Q}^{2k}$). Also note briefly in $(\Rightarrow)$ why $u - \frac{1}{m_f} f \in C(F)$ for all $f \in F$ implies $u \in \mathrm{relint}(C(F))$ (averaging over $f \in F$ represents $u$ as a strictly positive combination of all generators in $F$).

---

## 3. Non-Blocking Precision Nits (Recommended to Fix Together)

1. **`Lemma 1(1)` proof (`PROOF.md:49`) and $|Q|+1$ state-count clarification (`PROOF.md:13, 45–46`):**
   - Line 49 states *"Any run in the normalized system immediately executes $a_t$ after entering $q_t$"*, which is false for **finite** runs that enter $q_t$ and deadlock when $x + \delta(a_z) \notin \mathbb{N}^d$ (confirmed by clean-room check B below). Replace with *"Any run that leaves $q_t$ (in particular, any infinite run or any run reaching a state in the original $Q$) immediately executes $a_t$..."*.
   - Clarify in Theorem 1 / Lemma 1(2) that $|Q| + 1$ counts states of the **normalized** $\mathrm{VASS}_z$ (having $|Q_{\mathrm{orig}}| + |T_z|$ states, since $R(q_t)$ is needed for fresh states $q_t$ that follow $a_z^0$).
2. **`Theorem 3` proof (`PROOF.md:109`):**
   - Line 109 writes *"Since $c_\ell \in \Downarrow_f \mathrm{Lim}\,\mathrm{Reach}(V, q_\ell)$, there exists a sequence of reachable vectors $p^{(M)} \in \mathrm{Reach}(V, q_\ell)$ with $p^{(M)}(1) = 0$ and $\lim_{M \to \infty} p^{(M)} = c_\ell$."* Exact equality $\lim p^{(M)} = c_\ell$ relies on **maximality** of $c_\ell \in R(q_\ell)$ (since $\Downarrow_f \mathrm{Lim}\,\mathrm{Reach}$ is downward closed; a non-maximal element only guarantees $\lim p^{(M)} \ge c_\ell$). Change to *"Since $c_\ell \in R(q_\ell)$ is maximal in $\Downarrow_f \mathrm{Lim}\,\mathrm{Reach}(V, q_\ell)$..."*.
3. **`Theorem 1` statement (`PROOF.md:13`) vs. $|\Omega| = 0$ branch (`PROOF.md:122, 206`):**
   - Theorem 1's list of post-processing primitives omits plain-$\mathrm{VASS}$ reachability (invoked explicitly for $|\Omega| = 0$ on lines 122 and 206). Either include *"plain-$\mathrm{VASS}$ reachability"* in Theorem 1's list, or note on lines 122/206 that nonemptiness of $\widehat{D}(e)$ for $|\Omega| = 0$ is itself a direct special case of Fact 4 (GCL25 Corollary V.7 at $k = 0$: $\widehat{D}(e) \neq \emptyset$ iff Fact 4 returns a nonempty decomposition).
4. **Index reuse typo (`PROOF.md:59`):** *"along some segment $u_t$"* should be *"along some segment $u_\ell$"* (to avoid collision with transitions $t_1, \dots, t_m$).

---

## 4. Detailed Step-by-Step Verification of All Claims in `PROOF.md`

- **Lemma 1 (`PROOF.md:41–51`):** Verified normalization ($\delta(a_z) = \mathbf{0}$), state encoding as mutually exclusive $1$-bounded counters ($\sum_{q \in Q} s_q = 1 \implies b(s_{q_f}) \in \{0, 1\}$ with no other $b(s_q) = 1$, and $B_f$ extracted cleanly), sink-state $V_q$ construction ($\mathrm{Reach}(V_q, q_{\mathrm{sink}}) = \{x \in \mathrm{Reach}(V, q) : x(1) = 0\}$), and $d = 1$ edge case ($F = \Omega = \emptyset, k = 0$). **Sound** (subject to Nit 1).
- **Lemma 7.1 Dichotomy (`PROOF.md:53–61`):** Verified cyclic rotation from Bonnet's Lemma 7.1 proof (p. 21) and edge case $v_j = \varepsilon$ (where $q^* = q_f$ is the starting endpoint of $u_1$). **Sound** (subject to Nit 4).
- **Proposition 2 (`PROOF.md:63–81`):** Verified $B_f = \emptyset$ (both sides False), $b \in \mathbb{N}^d$ (zero pumping loops, exact match), $(\Rightarrow)$ pumping and $\le$-monotonicity, and $(\Leftarrow)$ limit extraction from $\mathrm{Lim}\,\mathrm{Cover}(V, q_f) = \downarrow \mathrm{Lim}\,\mathrm{Reach}(V, q_f)$ with $w \in A^+$ nonempty. **Sound.**
- **Theorem 3 (`PROOF.md:83–117`):** Verified finiteness and computability of $\mathcal{S}(b)$, $s^* \in \mathcal{S}(b)$, mid-segment unboundedness on $F$ (never constrained during $u_\ell$), $\le_1$-shift $\sigma$, compactness in $\mathbb{N}_\omega^d$, Maximality Consequence 1 ($\hat{z}_m|_F = b|_F$), Maximality Consequence 2 ($(q_\ell, \hat{z}_\ell|_F) \in \mathcal{S}(b)$ including empty suffix $\ell = m$), Eulerian circuit reconstruction on directed multigraphs (including self-loops and parallel $\beta \in \{0, 1\}$ triples), and $M_0$ lift using exact equality $r|_F = b|_F$ from maximality of $b \in R(q^*)$. **Sound** (subject to Nit 2).
- **$W_e$, $\widehat{D}(e)$, $k = 0$ (`PROOF.md:122–135`):** Verified $k = 0$ Kirchhoff flow existence on any strongly connected $E_0$, initial flag $(q, \mathbf{1}[q = q_f])$ catching $u = \varepsilon$ and endpoint visits to $q_f$, non-blocking nonnegative $(p, n)$ tracking with $\pi_{\mathrm{diff}}(\widehat{D}(e)) = D(e)$, and representation of $\widehat{D}(e)$ as a plain-$\mathrm{VASS}$ section under GCL25 Def. V.2. **Sound.**
- **Fact 4 (`PROOF.md:146–148`):** Mathematically valid (GCL25 Thm. V.6 at $k = 0$ + Setup Step A2 + Lem. V.3, zero $\mathrm{VASS}_z$ reachability), **subject to Defect 1** ($\mathbf{F}_{2d'+5}$ vs $\mathbf{F}_{2d'+4}$, define $d'$).
- **Lemma 5 (`PROOF.md:150–169`):** Core statement and proof for $r = 1$ ($a_1 = (1, \dots, 1)$, $F_1 = \emptyset$) and $r \ge 2$ (Weyl–Minkowski integer facet normals, non-interior sum forcing all summands into one facet) are valid, **subject to Defect 2** ($x = \mathbf{0}$ edge case in (1) and real/rational cone notation).
- **Proposition 6 (`PROOF.md:171–199`):** Verified:
  - *Termination:* $w_0$ and $w_0 + f$ difference argument proves $\mathbb{Q}(F'_i) \subseteq \mathbb{Q}(F_{\alpha^*, \ell})$ so $\dim(\mathbb{Q}(F'_i)) < \dim(\mathbb{Q}(F_{\alpha^*}))$, strictly decreasing $\mu(\mathcal{A})$ in the well-founded Dershowitz–Manna multiset ordering; finite branching + König's lemma gives termination.
  - *Soundness:* Verified Step 1 basic scaling $(N n_\alpha - 1) b_\alpha + (b_\alpha + N w_\alpha)$ with $b_\alpha \in X_\alpha$, $N = \max(1, \max_{F_\alpha \neq \emptyset} N_\alpha) \ge 1$ (handles $F_\alpha = \emptyset$ for some or all $\alpha$), Kirchhoff homogeneity, and Step 2 multiplicity merging.
  - *Completeness:* Verified Case A ($M = \prod_{F_\alpha \neq \emptyset} m_\alpha \in \mathbb{N}_{>0}$, empty product $= 1$) and Case B (Lemma 5(3) forces all $n_{\alpha^*}$ summands into $X_{\alpha^*} \cap (b_{\alpha^*} + \mathbb{N}(F_{\alpha^*, \ell}))$; assigning each $r$ to one covering piece $X'_{i(r)}$ yields a nonempty $I$ with feasible $(E_0, \mathcal{A}')$ and $\mu(\mathcal{A}') < \mu(\mathcal{A})$). Verified resistance to non-closed Hopcroft–Pansiot cones. **Sound.**
- **Theorem 1 (`PROOF.md:201–211`):** Verified $r_e = 0$ (empty $\widehat{D}(e)$) handling, equivalence of $\Pi'(E_0)$ with feasibility over nonempty $J_e$, and $\omega$-regular / `LTL` reduction via Bonnet et al. Theorem 7.3. **Sound** (subject to Nit 3).

---

## 5. `verify.py` Audit, Execution, Clean-Room Checks, and `PROOF.md` Hygiene

### 5.1 Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/bonnet-1205.4458-vassz-rcsr-cover/verify.py`
- **Exit code:** `0`
- **Bytecode check (`find ... -name "__pycache__" -o -name "*.pyc"`):** `0` files.
- **Verbatim stdout:**
```text
AST_SELF_AUDIT=PASS nodes=3594
TEST_1_IDENTICAL_COVER=V_no=FALSE,V_yes=TRUE
TEST_2_CASE_I=CASE_I_Wb_MATCH=PASS
TEST_3_ZERO_PLANE_3D=3D_MID_UNBOUNDED_F=PASS
TEST_4_SOLVE_FACETS=HP_TRAP_NO=PASS,HP_PAIR_YES=PASS,INTERIOR_M=(3, 1, 4, 3)
TEST_5_COMPLEXITY_RED=VASS_REACH_TO_VASSZ_COVER=PASS
ALL_CHECKS_PASSED
```

### 5.2 Independent External AST Audit of `verify.py` (`485` lines)
- **Imports:** `['ast', 'collections', 'sys']` only.
- **Disallowed constants / names:** `bad_const = []`, `bad_names = []` (zero `float`, `complex`, `Decimal`, `Fraction`, `divmod`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`).
- **Exact operator inventory across all `BinOp`, `AugAssign`, `UnaryOp`:**
  - `BinOp`: `{'Add': 37, 'Sub': 6, 'Mult': 32}` (zero `Div`, `FloorDiv`, `Mod`, `Pow`, shifts, or bitwise ops).
  - `AugAssign`: `{}` (none).
  - `UnaryOp`: `{'USub': 52, 'Not': 4}` (zero `Invert`).
- **Coverage assessment (non-tautological, with disclosed scope limit):** Tests 1, 2, 3, 4A, and 5 execute an actual exact integer $\mathrm{VASS}_z$ / $\mathrm{VASS}$ simulator and verify concrete invariants and runs. In Test 4B (`verify.py:364–384`), the recursive `Solve()` procedure is validated via hand-constructed Hopcroft–Pansiot facet pieces and an algebraic invariant rather than a generic ILP + facet-enumeration `Solve()` implementation; this matches the scope stated in `PROOF.md:220–235`.

### 5.3 Independent Zero-Shared-Code Clean-Room Checks
All three independent clean-room checks passed:
- **`CLEANROOM_A_3D_PYRAMID_FACETS: PASS`** — Verified 4-facet 3D pointed square-pyramid cone $F = \{(1,0,0), (0,1,0), (1,0,1), (0,1,1)\}$ where a 3-term non-interior sum forces all 3 summands onto the $x + y = z$ facet (Lemma 5(3)).
- **`CLEANROOM_B_LEMMA1_DEADLOCK_QT: PASS`** — Verified Lemma 1(1) normalization with nonzero $\delta(a_z) = (0, -2)$: confirmed deadlocked finite run at $(q_t, (0, 1))$ exists in $V_{\mathrm{norm}}$ while reachability restricted to original $Q$ and `RCSR` are preserved identically (documenting Nit 1).
- **`CLEANROOM_C_EULERIAN_M0_LIFT: PASS`** — Verified Theorem 3 Eulerian walk + $M_0$ lift on a 2-vertex, 3-edge non-simple $E_0$ with a `-3` mid-segment dip on $\Omega$, confirming $M_0 = 3$ lifts the cycle to a valid nonnegative repeating run.

### 5.4 `PROOF.md` Hygiene Check (`235` lines)
- **Math delimiter parity (after stripping code spans & `\$`):** `$$ = 30` (even), `$ = 1628` (even) — **PASS**.
- **Forbidden strings / leaks:** `0` matches for `file://`, `notes/`, `## Literature Check`, `OpenAlex`, custom TeX macros (`\newcommand`, `\def\`, `\DeclareMathOperator`), or agent telemetry (`audit-`, `check-`, `scout-`, `watch-`) — **PASS**.
- **`## Scope and Non-Claims`:** Present (`PROOF.md:214–219`) and accurate — **PASS**.

---

## 6. Checklist for Fix Pass (to Reach `PASS`)

1. **`PROOF.md:148` (`Fact 4`):** Change $\mathbf{F}_{2d'+4}$ to $\mathbf{F}_{2d'+5}$ (matching GCL25 p. 6 A2 running in $\mathbf{F}_{\alpha + 1}$ with $\alpha = 2d' + 4$), explicitly define $d'$ (cycle-space dimension of the plain $\mathrm{VASS}$, at most $1 + |F| + 2k$), and note that A2's remainder $L_j \setminus (p_j + L_j)$ is decomposed via Presburger/semilinear operations (and $\mathbf{0}$ stripped from $F_j$).
2. **`PROOF.md:155, 163, 167` (`Lemma 5`):** Fix the $x = \mathbf{0}$ edge case in `Lemma 5(1)` ($m = 1 \in \mathbb{N}_{>0}$), define $C(F) := \mathbb{R}_{\ge 0}(F)$ consistently across (1) and (3) with $C(F) \cap \mathbb{Q}^{2k} = \mathbb{Q}_{\ge 0}(F)$, and add the 1-line averaging justification for $u \in \mathrm{relint}(C(F))$ in (1) $(\Rightarrow)$.
3. **Nits 1–4 (`PROOF.md:13, 45–49, 59, 109, 122, 206`):** Tighten `Lemma 1(1)` wording for finite deadlocked runs at $q_t$ and normalized $|Q|$, cite maximality of $c_\ell \in R(q_\ell)$ at line 109, align `Theorem 1`'s primitive list with the $|\Omega| = 0$ branch, and fix $u_t \to u_\ell$ at line 59.

---

# Blind Pro Audit (Pass 2) — Verification of Pass 1 Fixes

- **Auditor:** `audit-4` (`auto` / Gemini Pro Next, strictly blind — did not read `notes/` or `TARGET.md`)
- **Timestamp (UTC):** `2026-12-26T06:00:00Z`
- **Pass 2 Verdict:** **`PASS`**

## 1. Verification of All Pass 1 Fixes in `PROOF.md`

1. **Defect 1 (`Fact 4`, `PROOF.md:148`) — RESOLVED:**
   - Correctly distinguishes Theorem V.6 at $k = 0$ ($\mathbf{F}_{2d'+4}$ for hybridlinear overapproximations) from setup step A2 refining to basic linear overapproximations in **$\mathbf{F}_{2d'+5}$** (matching GCL25 `arXiv:2502.07660v2`, p. 6).
   - Explicitly defines $d'$ as the cycle-space dimension of the underlying plain $\mathrm{VASS}$ (at most $1 + |F| + 2k$, with Lemma V.3's PTIME gadget preserving $\max(d', 1)$).
   - Explicitly notes elementary Presburger/semilinear complementation for $L_j \setminus (p_j + L_j)$, stripping $\mathbf{0}$ from $F_j$, and testing $b_j \in X_j$ via plain-$\mathrm{VASS}$ reachability / Corollary V.7 at $k = 0$ when $F_j = \emptyset$.
2. **Defect 2 (`Lemma 5`, `PROOF.md:155, 163, 167`) — RESOLVED:**
   - Defines $C(F) := \mathbb{R}_{\ge 0}(F) \subseteq \mathbb{R}_{\ge 0}^{2k}$ consistently across (1) and (3), with $C(F) \cap \mathbb{Q}^{2k} = \mathbb{Q}_{\ge 0}(F)$.
   - Adds the explicit averaging argument for $u \in \mathrm{relint}(C(F))$ in (1) $(\Rightarrow)$.
   - Fixes the $x = \mathbf{0}$ edge case in (1) $(\Leftarrow)$ with $m = 1 \in \mathbb{N}_{>0}$, and $m = \sum_{f \in F} \lambda_f D_f \in \mathbb{N}_{>0}$ for $x \neq \mathbf{0}$.
3. **All 4 Precision Nits — RESOLVED:**
   - *Nit 1 (`PROOF.md:13, 45–49`):* Clarifies normalized state count $|Q| = |Q_{\mathrm{orig}}| + |T_z|$ (including fresh $q_t$ in $R(q)$) and finite deadlocked runs at $q_t$.
   - *Nit 2 (`PROOF.md:109`):* Explicitly invokes maximality of $c_\ell \in R(q_\ell)$ in $\Downarrow_f \mathrm{Lim}\,\mathrm{Reach}(V, q_\ell)$.
   - *Nit 3 (`PROOF.md:13, 122, 206, 214`):* Aligns Theorem 1, Sections 4–5, and Scope/Non-Claims on plain-$\mathrm{VASS}$ reachability (and equivalence to Fact 4 / Corollary V.7 at $k = 0$) for $|\Omega| = 0$.
   - *Nit 4 (`PROOF.md:59`):* Corrected $u_t \to u_\ell$.

No new mathematical gaps or overclaims were introduced.

## 2. File Integrity, `verify.py` Re-Execution, and Hygiene

- **Untouched files confirmed:** `verify.py` (`20,616` B, SHA-256 `36ef8a8b990efafe9a096530df3ca63d1f9825ec99832dfa040f647111a3ceed`, mtime `Dec 25 21:32:49 2026`) and `TARGET.md` (`6,597` B, mtime `Dec 25 21:47:51 2026`, predating the `21:55:27` `PROOF.md` fix pass) were not modified by `#3918`.
- **Re-run of `verify.py`** (`.venv/bin/python -B -W error -u targets/bonnet-1205.4458-vassz-rcsr-cover/verify.py`): **exit `0`**, `0` `__pycache__`/`*.pyc`, identical verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=3594
TEST_1_IDENTICAL_COVER=V_no=FALSE,V_yes=TRUE
TEST_2_CASE_I=CASE_I_Wb_MATCH=PASS
TEST_3_ZERO_PLANE_3D=3D_MID_UNBOUNDED_F=PASS
TEST_4_SOLVE_FACETS=HP_TRAP_NO=PASS,HP_PAIR_YES=PASS,INTERIOR_M=(3, 1, 4, 3)
TEST_5_COMPLEXITY_RED=VASS_REACH_TO_VASSZ_COVER=PASS
ALL_CHECKS_PASSED
```
- **`PROOF.md` hygiene:** `235` lines, `$$ = 30` (even), `$ = 1708` (even), `0` forbidden strings/leaks (`file://`, `notes/`, `## Literature Check`, `OpenAlex`, custom macros, agent telemetry), `## Scope and Non-Claims` present and accurate.

**Final Verdict: `PASS`.**
