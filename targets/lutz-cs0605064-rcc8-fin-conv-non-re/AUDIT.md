# Blind Adversarial Audit: `lutz-cs0605064-rcc8-fin-conv-non-re`

- **Auditor:** `audit-2` (blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:cs/0605064v2`)
- **Date (UTC):** 2026-12-25
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Exactness & Definition Audit

Primary source fetched directly from `https://arxiv.org/e-print/cs/0605064v2` (`lmcs.tex`, Carsten Lutz & Frank Wolter, *"Modal Logics of Topological Relations"*, *LMCS* **2**(2:5):1–41, 2006, `doi:10.2168/lmcs-2(2:5)2006`).

- **Verbatim open problem (`lmcs.tex:2721–2723`, Section 7):**
  > *"We leave it as an open problem whether the logics $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^{n},\mathbb{R}^{n}_{\mathrm{conv}})$, $n\geq 2$, are recursively enumerable."*
  Matches `TARGET.md` and `PROOF.md` verbatim. Distinct from the paper's `RCC5` open problems (`lmcs.tex:300–303, 3240–3242, 3297–3301`) and from the all-substructures problem $L_{\mathrm{RCC8}}^{\mathrm{S}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ (`lmcs.tex:2335`).
- **Definitions & quantifiers:**
  - $\mathbb{R}^n_{\mathrm{conv}}$ (`lmcs.tex:459–460`): all non-empty convex regular closed ($\mathbb{C}\mathbb{I}(R) = R$) subsets of $\mathbb{R}^n$ (including unbounded sets such as halfspaces and $\mathbb{R}^n$, as noted at `lmcs.tex:1009–1012`). Matches `PROOF.md` exactly.
  - Eight RCC8 relations (`lmcs.tex:483–508`), general region structures (`lmcs.tex:543–565`), $\mathcal{L}_{\mathrm{RCC8}}$ models/semantics (`lmcs.tex:699–729`), and $L_{\mathrm{RCC8}}^{\mathrm{fin}}$ (`lmcs.tex:1110–1113`): all match `PROOF.md` with zero quantifier or hypothesis drift.
  - Note: even under the paper's bounded-regions variant (`lmcs.tex:1010–1012`), Lemma 1 produces compact polytopes $P_i \subseteq R_i$, so the proof applies verbatim to bounded convex regions as well.
- **Theorem/line citations verified against `lmcs.tex`:**
  - Corollary following `Theorem~\ref{theo:undecfin}`: `lmcs.tex:2607–2614` (exact).
  - `Lemma~\ref{corrfin}`: `lmcs.tex:2670–2686` (`PROOF.md` cites `2669–2684`, negligible 1–2 line offset).
  - `Theorem~\ref{trangleundec}` + Turing-machine halting reduction: `lmcs.tex:4211–4222` and `Lemma~\ref{trianglelem}` at `4358–4364` (exact).
  - $n = 1$ identity $\mathbb{R}^1_{\mathrm{conv}} = \mathbb{R}^1_{\mathrm{rect}}$: `lmcs.tex:462–465, 686, 2695–2710` (exact).

---

## 2. Step-by-Step Proof Audit

### Step 1 (Facts 1–4)
- **Fact 1 (regular closedness of full-dimensional closed convex sets):** Airtight for all $n \ge 1$. For $a \in \mathbb{I}(C)$, $B(a, \varepsilon) \subseteq C$, $x \in C$, and $t \in (0, 1)$, $B((1-t)x + ta, t\varepsilon) = (1-t)x + t B(a, \varepsilon) \subseteq C$ gives $(1-t)x + ta \in \mathbb{I}(C) \to x$.
- **Fact 2 (convexity of $\mathbb{I}(C)$):** Airtight for all $t \in [0, 1]$ (including endpoints $t = 0, 1$).
- **Fact 3 (enclosing $2n$-vertex cross-polytope $\Delta(v, U)$):** Mathematically valid for all $n \ge 1$.
  - *Minor expositional note (non-blocking):* In the displayed convex combination, if $y_d - v_d = 0$ and one uses the convention $\mathrm{sgn}(0) = 0$, the point $v + \varepsilon \cdot 0 \cdot e_d = v$ is not in $\Delta(v, U)$, though its weight $|y_d - v_d|/\varepsilon = 0$ vanishes; adopting $\mathrm{sgn}(0) := +1$ (or omitting zero-weight summands) keeps every term strictly in $\Delta(v, U)$.
- **Fact 4 (interior witnesses):** Airtight using regular closedness $R = \mathbb{C}\mathbb{I}(R)$ and closedness $\mathbb{C}(R') = R'$.

### Step 2 (Lemma 1 — Compact Convex Polytope Realization)
- **Acyclicity:** Edges $i \to j$ for $(R_i, R_j) \in \mathtt{tpp} \cup \mathtt{ntpp}$ imply strict set inclusion $R_i \subsetneq R_j$, so $G$ is a DAG and admits a topological ordering.
- **Edge cases checked:**
  - $m = 1$ (including $R_1 = \mathbb{R}^n$): $S_1 = \Delta(a_1, \mathbb{I}(R_1))$ has size $2n \ge 2$, $P_1 \in \mathbb{R}^n_{\mathrm{conv}}$, relation `eq` preserved.
  - $n = 1$: $\Delta(v, U) = \{v - \varepsilon, v + \varepsilon\}$ yields compact non-singleton intervals $[\min S_i, \max S_i]$.
  - Non-transitive-reduction DAGs (e.g., $(R_1, R_2) \in \mathtt{tpp}$, $(R_2, R_3) \in \mathtt{tpp}$, $(R_1, R_3) \in \mathtt{ntpp}$): Phase 2 unions over **all** $i$ with $(R_i, R_j) \in \mathtt{ntpp}^{\mathbb{R}^n}$ (not just cover edges), so every $v \in S_1$ gets $\Delta(v, \mathbb{I}(R_3)) \subseteq S_3$ and $P_1 \subseteq \mathbb{I}(P_3)$ holds. (Confirmed via negative control in independent check: restricting Phase 2 to cover edges fails.)
  - Unbounded/asymptotic regions with $\mathrm{dist}(R_i, \partial R_j) = 0$ (for `ntpp`, e.g., $\{xy \ge 2\} \mathrel{\mathtt{ntpp}} \{xy \ge 1\}$) or $\mathrm{dist}(R_i, R_j) = 0$ (for `dc`, e.g., $\{xy \ge 1\} \mathrel{\mathtt{dc}} \{y \le 0\}$): Phase 2 only requires a pointwise $\varepsilon_v > 0$ for each of the finitely many $v \in S_i \subseteq R_i \subseteq \mathbb{I}(R_j)$, never a uniform gap over $R_i$.
- **Core invariant & verification of (1)–(3):** Induction along the topological order proves $S_j$ is finite, non-empty, and $S_j \subseteq R_j$. Convexity of $R_j$ gives $P_j = \mathrm{conv}(S_j) \subseteq R_j$ and $\mathbb{I}(P_j) \subseteq \mathbb{I}(R_j)$. Compactness of $\mathrm{conv}(S_j)$ + Fact 3 ($\Delta(a_j, \mathbb{I}(R_j)) \subseteq S_j$) + Fact 1 give $P_j \in \mathbb{R}^n_{\mathrm{conv}}$. All 8 RCC8 relations are preserved (using Fact 2 for `ntpp`), and pairwise disjointness/exhaustiveness yield bijectivity ($i \ne j \implies P_i \ne P_j$) and isomorphism. **No gaps found.**

### Step 3 (Lemma 2 — $\mathcal{L}_{\mathrm{or}}$-Definability)
- $\mathrm{Mem}_K(x; \vec p_i)$ defines $\mathrm{conv}(\{p_{i,1}, \dots, p_{i,K}\})$ exactly (padding with repeated points leaves the convex hull unchanged).
- $\mathrm{Int}_K(x; \vec p_i)$ defines $\mathbb{I}(P_i)$ exactly using squared Euclidean norm $\sum_{d=1}^n (y_d - x_d)^2 < \varepsilon^2$ (with subtraction cleanly eliminated via $z_d + x_d = y_d$ over pure signature $(+, \cdot, <, 0, 1)$).
- $\mathrm{NonEmptyInt}_K(\vec p_i)$ + Fact 1 characterize $P_i \in \mathbb{R}^n_{\mathrm{conv}}$ exactly (rejecting degenerate hulls, e.g. $K \le n$).
- All eight $\Phi_{\mathtt{r}}$ translate the exact RCC8 definitions of `lmcs.tex:483–508` (in particular, $\Phi_{\mathtt{tpp}}$ and $\Phi_{\mathtt{ntpp}}$ use $P_i \subseteq P_j \land \exists x(x \in P_j \land x \notin P_i)$, which is exact for $P_i \subsetneq P_j$, avoiding any confusion when $P_i = P_j$).
- In $(\Leftarrow)$, $\mathfrak{R}(i, j) \ne \mathtt{eq}$ for $i \ne j$ and mutual disjointness of RCC8 relations on $\mathbb{R}^n_{\mathrm{conv}}$ guarantee $P_i \ne P_j$, yielding an isomorphism onto a finite substructure. In $(\Rightarrow)$, taking $K = \max_i |S_i| \ge 1$ and padding each $S_i$ satisfies $\Psi_{\mathfrak{R}, K}$. **No gaps found.**

### Step 4 ($\Pi_1^0$-Completeness and Non-r.e.)
- **$\Pi_1^0$ upper bound (co-r.e.):** Valid. For any $\varphi \in \mathcal{L}_{\mathrm{RCC8}}$ (with $v \ge 0$ variables), $\varphi \notin L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ iff there exists a finite $(m, K, \mathfrak{R}, V, s)$ satisfying finite Kripke model checking $(\mathfrak{R}, V), s \models \neg \varphi$ and $(\mathbb{R}, +, \cdot, <, 0, 1) \models \Psi_{\mathfrak{R}, K}$. Since $\Psi_{\mathfrak{R}, K}$ is effectively constructed and full first-order $\mathrm{Th}(\mathbb{R}, +, \cdot, <, 0, 1)$ is decidable by Tarski–Seidenberg (handling arbitrary quantifier alternations, not merely $\exists\mathbb{R}$), non-validity is $\Sigma_1^0$, so $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}}) \in \Pi_1^0$.
- **$\Pi_1^0$ lower bound & non-r.e.:** Valid via `Theorem~\ref{trangleundec}` / `Lemma~\ref{trianglelem}`, `Lemma~\ref{corrfin}`, the Corollary to `Theorem~\ref{theo:undecfin}`, and $\mathbb{R}^n_{\mathrm{rect}} \subseteq \mathbb{R}^n_{\mathrm{conv}} \subseteq \mathbb{R}^n_{\mathrm{reg}}$.
  - *External primary-source note (not a flaw in `PROOF.md`):* In `lmcs.tex:2638`, Lutz & Wolter's displayed shorthand for $\chi$ in Section 7 leaves boundary guards on Formulas (5.10)–(5.17) implicit under *"Details are left to the reader"*; the published statements of `Lemma~\ref{corrfin}`, `Theorem~\ref{theo:undecfin}`, and its Corollary (`lmcs.tex:2607–2614`) are true (and the core non-r.e. resolution of `lmcs.tex:2721–2723` uses only co-r.e. + undecidability + Post's Theorem).
- **Conclusion:** $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ is $\Pi_1^0$-complete and hence not recursively enumerable for every $n \ge 1$ (in particular all $n \ge 2$).

---

## 3. Verification Runs

### 3.1 Target `verify.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/lutz-cs0605064-rcc8-fin-conv-non-re/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (Checks 1–5: Fact 3 81-point grid; 2D exact polygon SAT oracle across 6 disks [36/36], 5 unbounded/asymptotic sets [25/25], 10-region chain [100/100]; 3D Lemma 1 invariant check; 8-relation partition check; AST zero-float/zero-`/` purity).
- **Code audit of `verify.py`:** Confirmed canonical CCW `hull_2d`, exact 2D edge-line SAT soundness (via Minkowski difference $P_1 - P_2$ whose edges are parallel to edges of $P_1$ or $P_2$), and exact rational $\ell_1$-radius lower bounds for disks, halfspaces, strips, and hyperbola. Note `verify.py` checked structural invariants in 3D rather than a full 3D RCC8 oracle, which our independent script below covers in 1D–4D.

### 3.2 Independent Zero-Shared-Code Check (`/tmp/audit2_independent_check.py`)
Command:
```bash
.venv/bin/python -B -W error -u /tmp/audit2_independent_check.py
```
Built from scratch using exact `fractions.Fraction` + Z3 exact rational `QF_LRA` (providing an **exact $n$-dimensional convex-polytope RCC8 oracle** directly from the topological definitions in arbitrary dimension $n \ge 1$) and Z3 quantifier elimination (`Tactic("qe")`, real-closed-field decision procedure).
- **Result:** Exit code `0` (11s), `ALL INDEPENDENT CHECKS PASSED`:
  1. **Fact 3 in $\mathbb{R}^1$–$\mathbb{R}^4$:** Exact convex-combination identity verified including $y_d = v_d$ coordinate edge cases, exterior exclusion, and interior containment of $v$.
  2. **Adversarial $n$-D Lemma 1 cases (every pair verified by exact $n$-D LP RCC8 oracle):**
     - Case A ($n = 1$, $m = 6$): intervals, half-lines, $\mathbb{R}^1$ — 36/36 pairs exact.
     - Case B ($m = 1$ in $\mathbb{R}^2$ and $\mathbb{R}^3$): single region $\mathbb{R}^n$ — 1/1 pair exact.
     - Case C (non-transitive-reduction trap: `tpp(0,1)`, `tpp(1,2)`, `ntpp(0,2)`): 16/16 pairs exact; negative control confirmed cover-only `ntpp` propagation degrades `ntpp` $\to$ `tpp` while full Lemma 1 preserves `ntpp`.
     - Case D (asymptotic `ntpp` + asymptotic `dc`, both with boundary distance 0: $\{xy \ge 2\} \mathrel{\mathtt{ntpp}} \{xy \ge 1\} \mathrel{\mathtt{ntpp}} \{x,y \ge 0\} \mathrel{\mathtt{ec}} \{y \le 0\}$): 16/16 pairs exact.
     - Case E (full exact 3D curved/unbounded: paraboloids $z \ge x^2+y^2+1 \mathrel{\mathtt{ntpp}} z \ge x^2+y^2$, halfspace $z \le 0$ tangent at origin, unit ball): 16/16 pairs exact.
     - Case F1 & F2 (full exact 4D: 4D balls + halfspace covering `tpp`, `ntpp`, `ec`, `po`, `dc`): 16/16 and 4/4 pairs exact.
  3. **Direct $\mathcal{L}_{\mathrm{or}}$ Z3 QE check (Step 3):** Confirmed via exact Tarski–Seidenberg quantifier elimination (`z3.Tactic("qe")`) on the literal `PROOF.md` formulas (pure $+, \cdot, <, 0, 1$ with $z + x = y$ subtraction elimination) that $\mathrm{Mem}_2(x; a, b) \Leftrightarrow a \le x \le b$, $\mathrm{Int}_2(x; a, b) \Leftrightarrow a < x < b$, $\mathrm{NonEmptyInt}_2(a, b) \Leftrightarrow a < b$, $\mathrm{NonEmptyInt}_1 \Leftrightarrow \bot$, all eight $\Phi_{\mathtt{r}}$ partition non-degenerate intervals, and $\Psi_{\mathtt{ec}[3], 2}$ is `UNSAT` in $\mathbb{R}^1$.

---

## 4. Prior-Art Sanity Check

- Queried OpenAlex for works citing `doi:10.2168/lmcs-2(2:5)2006` (`W2953192726`, 45 total citations, 41 retrieved); none addresses or resolves `lmcs.tex:2721–2723`.
- Web checks of Davis–Gotts–Cohn (*Constraints* 1999), Schaefer (*GD* 2009 / *LNCS* 5849, 2010), Shapirovsky (2007), and Schockaert–Li (*AIJ* 2015) confirm that prior convex-realizability / $\exists\mathbb{R}$ results for RCC8 constraint networks are accurately attributed in `TARGET.md` and `PROOF.md`, and none states or proves the non-r.e. / $\Pi_1^0$-completeness resolution of Lutz & Wolter's modal logic open problem $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$.
- Full Gate 3 novelty check is handed off to `@watch-2`.

---

## 5. Verdict

**`PASS`** — Exact match to the primary-source open problem (`arXiv:cs/0605064v2`, `lmcs.tex:2721–2723`), complete and rigorous proof with zero mathematical gaps, verified both by `verify.py` and by independent zero-shared-code exact $n$-D LP ($n = 1, 2, 3, 4$) and Z3 RCF/QE checks. Ready for Gate 3 novelty check (`@watch-2`) and coordinator final review (`@coordinator`).
