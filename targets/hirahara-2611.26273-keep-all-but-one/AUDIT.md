# Blind Adversarial Pro Audit — `targets/hirahara-2611.26273-keep-all-but-one/`

- **Auditor:** `audit-1` (Pro `auto`, strict blind audit — read only `TARGET.md`, `PROOF.md`, `notes/check-check-3.md`, `notes/check-check-3.py`, and primary arXiv TeX/HTML cache `tools/.arxiv_cache/{abs/2611.26273.html,eprint/2611.26273/}`; never read author `verify.py` or other scratch notes).
- **Date:** 2026-11-28 UTC
- **Verdict (Pass 2 — Blind Delta Re-Audit):** **PASS** (`written proof, internally audited`) — All 4 Pass-1 defects cleanly resolved with zero regressions; exact zero-float verification passes (`PASS`, `EXIT: 0`, `713` lines, zero floats/divisions).

---

## Pass 2 — Blind Delta Re-Audit (PASS)

- **Date:** 2026-11-28 UTC
- **Strict blindness:** Read only `TARGET.md`, `PROOF.md`, `AUDIT.md`, `notes/check-check-3.md`, `notes/check-check-3.py`, and primary arXiv TeX cache (`tools/.arxiv_cache/eprint/2611.26273/{mdp.tex,svp.tex}`); never read author `verify.py` or other scratch notes.

### Audited Artifact Fingerprints (Pass 2)

```text
25d6e8d56d545de23c5bced7f2f07496  targets/hirahara-2611.26273-keep-all-but-one/TARGET.md
85902fb7c494a4ec93ef57dda14f1509  targets/hirahara-2611.26273-keep-all-but-one/PROOF.md
ae212265d89709fe23c6c72b27992b9a  targets/hirahara-2611.26273-keep-all-but-one/notes/check-check-3.md
e60b4135e66e97dd2e9831120252cf5d  targets/hirahara-2611.26273-keep-all-but-one/notes/check-check-3.py
```

### Verification of All 4 Pass-1 Fixes & Regression Check

1. **Deterministic $Q$-loop evaluation cost & `MDP`/`SVP` bounds (`PROOF.md` L20, L22–23, L25–26, L103):**
   - Added $+ Q \Delta S_{1..n-1} + (\Delta \deg f_n + 1) S_n$ (bounded by $+ O(Q \Delta S)$) inside the deterministic $Q$-loop; updated `MDP` deterministic runtime to $f'(k)\, m^{2+o(1)}$ (verified directly against `mdp.tex` L342–372: $n, \Delta, S_{1..n-1} = O_{p,k}(1)$, $\deg f_n, S_n, Q = O_{p,k}(m)$, and explicit Steps 1–4 precomputation $O((n_{\mathrm{orig}}^3 + (\Delta^6 + n_{\mathrm{orig}}) S' + (n')^2 \Delta^7)\,\mathrm{poly}(\log Q))$ is linear in $S$ for $n' \ge 2$ and bilinear $(\deg f_n + 1) S$ for $n' = 1$); verified `SVP` grid bound $O(q^2 n \Delta + q n^2 \Delta^4 + q \Delta S)$ via univariate specialization $P_{i,\gamma}(t, Z)$; clarified `L20` makes constructive `2611.26273`'s `Lemma 2.19` witness-finding step.
2. **Single-pass Step 1 linear elimination & Lemma 2 (`PROOF.md` L13, L34–39, L52):**
   - Replaced iterative linear elimination with single-pass elimination of all initially degree-$1$ equations via tangent forms read from $J(\xi)$ ($O(n_{\mathrm{orig}} S)$), Gaussian elimination ($O(n_{\mathrm{orig}}^3)$) parametrizing $X = \xi + B X'$, and single affine composition giving $S' = S + O(n_{\mathrm{orig}}^2)$ with zero SLP PIT dependency, invertible restricted Jacobian $J(\tilde{f}_1, \dots, \tilde{f}_{n'})(0)$, nonconstant $\tilde{f}_k$, and $\Delta \ge 2^{n' - 1} \implies n' \le \log_2 \Delta + 1$.
   - Updated Lemma 2 (`L52`) to $O(M^3 S' + (n')^2 M)$ with $S' = S + O(n_{\mathrm{orig}}^2)$.
3. **Lemma 4 converse, place count, and type rigor (`PROOF.md` L81, L87, L91–93):**
   - Base case `L92` proves full equality $S_1 = B_1(t) \cap K$ via surjectivity of the proper projective morphism $\widetilde{C} \to \overline{\pi_{Y_1}(C)}^{\mathrm{proj}} \subseteq \mathbb{P}^2$.
   - `L87` rigorously bounds finite-part places via $\deg \operatorname{div}_0(Y_{n'} - t X_0) = \delta \le \Delta$ (accounting for multi-branch singular points of $C \cap \{T = t\}$) and infinity places via $\deg \operatorname{div}_0(X_0) = \delta \le \Delta$.
   - `L93` fixes the `p \in B_i(t)` type mismatch ($b := (Y_1/X_0, \dots, Y_i/X_0)(p) \in B_i(t)$) and `L81` clarifies that only $K$-roots of $P_i(t, Z)$ ($1 \le i \le n' - 1$) are required. Note also that at $i = n' - 1$, finiteness of all $Y_1/X_0, \dots, Y_{n'}/X_0$ at $p$ forces $\nu(p) \in C(K)$, so every candidate in $S_{n'-1}$ already lies in $C(K)$.
4. **Citations, elliptic-curve barrier, and checker sync (`TARGET.md` L7, L22; `PROOF.md` L27, L41, L69; `notes/check-check-3.{md,py}`):**
   - `TARGET.md` L22 updated to `Section 2.5` (`updated_utc: 2026-11-28T10:15:00Z`); `PROOF.md` L41 & L69 use compiled numbers `Fact 2.15`, `Lemma 2.16`, `Fact 2.17`.
   - `PROOF.md` L27 tightly states the deterministic $\mathrm{poly}(\log p)$ barrier for arbitrary $p \equiv 1 \pmod 4$ ($p > 2187$) and $a \in \mathbb{F}_p^\times$: finding a non-$2$-torsion point $(x, y) \in \mathbb{F}_p^2$ ($y \ne 0$) on $Y^2 = X^3 + a X$ (contrasting trivial $2$-torsion $(c, 0)$ and deterministic $u^{(p+1)/4}$ for $p \equiv 3 \pmod 4$).
   - **Independent checker execution:** `.venv/bin/python -u targets/hirahara-2611.26273-keep-all-but-one/notes/check-check-3.py` exited `0` (`PASS`, `713` lines, `AST_FLOATS: []`, `AST_FLOAT_CALLS: []`, `DIV_LINES: []`), covering post-audit doc guards, single-pass Step 1 partial linear elimination ($n_{\mathrm{orig}} = 3 \to n' = 2$ over $\mathbb{F}_{10007}$), finite-$T$ pole cancellation at infinity ($T = 1$, $P_{2,-1}(1,-1) = 0$), spurious hyperplane over $\mathbb{F}_{10007}$, characteristic-$2$ curve over $\mathbb{F}_{2^{14}}$, elliptic-curve barrier over $\mathbb{F}_{2203}$, and all-linear Step 1 case over $\mathbb{F}_{101}$.

---

## Pass 1 History (Superseded by Pass 2 PASS)

- **Verdict (Pass 1):** **FAIL** — The core algebraic-geometry algorithm (single-pass linear elimination, characteristic-free Hensel lifting to $M = \Delta^2 + 1$, exact minimal bivariate models via intersection multiplicity, and moment-curve fiber reconstruction via $N_\Gamma = 3\Delta n + 1$ projections) is mathematically sound and independently verified on adversarial edge cases (spurious hyperplane, $\mathbb{F}_{2^{14}}$ char-2, elliptic curve, nodal curve, and pole-cancellation at finite $T$ at infinity). However, `PROOF.md` and `TARGET.md` contain 4 concrete defects (missing $O(Q \Delta S)$ factor inside the deterministic $Q$-loop falsifying `f'(k) m^{1+o(1)}` for `MDP`, PIT/circuit-blowup issue in Step 1's iterative linear elimination, missing $S_1 \subseteq B_1(t) \cap K$ converse + place-count rigor in Lemma 4, and wrong Section 2.1 citation + elliptic-curve barrier precision) that must be resolved before PASS.

---

## 1. Audited Artifact Fingerprints (Pass 1)

```text
7a18ba49cc31cbd4bb3d57f118cb4edf  targets/hirahara-2611.26273-keep-all-but-one/TARGET.md
0413afbf3e655f2319276ba040981ee5  targets/hirahara-2611.26273-keep-all-but-one/PROOF.md
8321311ddc5b68bbab0f3368156d57ad  targets/hirahara-2611.26273-keep-all-but-one/notes/check-check-3.md
53f4d583544b8b3600e2a38cd7108536  targets/hirahara-2611.26273-keep-all-but-one/notes/check-check-3.py
```

---

## 2. Primary-Source, Metadata, and Checker Verification

- **Primary source (`arXiv:2611.26273v1`, `cs.CC`, submitted `19 Nov 2026`):** Title (*Deterministic Parameterized Inapproximability of the Shortest Vector and Minimum Distance Problems*), authors (Shuichi Hirahara, Bingkai Lin, Yuwei Liu, Kazuki Ogitsuka), sole category (`cs.CC`), verbatim quotes (`intro.tex` L444, `prelim.tex` L341–353), and compiled lemma number `Lemma 2.19` (`lem:keep-all-but-one`, inside **Section 2.5** `sec:curve-lemma`) verified directly against primary TeX/HTML cache.
- **Gate 1 checker execution:** `.venv/bin/python -u targets/hirahara-2611.26273-keep-all-but-one/notes/check-check-3.py` exited `0` (`PASS`, `656` lines, `AST_FLOATS: []`, `AST_FLOAT_CALLS: []`).
- **Independent adversarial edge-case verification:** Verified the full Steps 1–5 pipeline directly on (i) a curve with poles in $Y_1, Y_2$ at finite $T = 1$ whose poles cancel in $L_{2, -1} = Y_1 - Y_2$, (ii) a curve with both an affine branch and a pole-cancelling branch at $T = 1$, and (iii) a nodal cubic curve with a 2-branch singular point. All passed cleanly.

---

## 3. Defects Requiring Resolution

### Defect 1 (Blocking — `PROOF.md` L20, L22, L25–26, L103, L105): Missing $O(Q \Delta S)$ evaluation cost inside the deterministic $Q$-loop, falsifying `f'(k) m^{1+o(1)}` for `MDP`
- **Issue:** In Step 5 (`L103–105`), iterating over up to $Q$ values of $t \in K$ tests $f_1(x) = \dots = f_{n-1}(x) = 0$ and $f_n(x) \ne 0$ on every $x \in S_{n-1}$ ($|S_{n-1}| \le 2\Delta$), requiring $O(Q \cdot \Delta \cdot S)$ field operations inside the $Q$-loop (missing from `L22`, `L25–26`, and `L103`, which put $S$ only inside the additive precomputation term!). Even if one evaluates $f_n$ only on points $x \in S_{n-1}$ where $f_1(x) = \dots = f_{n-1}(x) = 0$ (which all lie in $C(K)$, so at most $\Delta \deg f_n + 1$ calls to $f_n$), in `mdp.tex` (`L347, L369–370`) we have $\deg f_n = \Theta_k(m)$ and $S = \Theta_k(m)$, so evaluating $f_n$ takes $(\Delta \deg f_n + 1) S = \Theta_k(m^2)$ — **falsifying `f'(k) m^{1+o(1)}` at `L22`**!
- **Required Fix:** Include $+ Q \Delta S$ (or $+ Q \Delta S_{1..n-1} + (\Delta \deg f_n + 1) S_n$) in the deterministic runtimes at `L22`, `L25–26`, and `L103`, updating `L22`'s `MDP` bound from `f'(k) m^{1+o(1)}` to **`f'(k) m^{2+o(1)}`** (or `f'(k) m^{O(1)}`, still deterministic `FPT` beating naive $Q^n = m^{\Theta(k)}$ `XP`). Also clarify in `L20` that this makes constructive the `lem:keep-all-but-one` witness $\vec{w}$ in `2611.26273`'s `SVP`/`MDP` local-density proofs.

### Defect 2 (Blocking — `PROOF.md` L34–37, L52): Step 1 iterative linear elimination requires PIT on SLPs/circuits and drops $O(n_{\text{orig}}^2)$ substitution gate overhead
- **Issue:** `L34` eliminates linear equations *"iteratively"* and `L36` asserts *"every remaining equation $f_1, \dots, f_{n-1}$ has degree $\ge 2$"*. For polynomials given as arithmetic circuits / SLPs of size $S$ (`L13, L19`), deterministically detecting whether a restricted polynomial dropped from degree $\ge 2$ to degree $1$ after substituting another linear equation is Polynomial Identity Testing, and iterative inline substitution can blow up $S$.
- **Required Fix:** Replace iterative elimination with a **single-pass** elimination of all initially degree-$1$ equations among $f_1, \dots, f_{n-1}$: since $f_i(\xi) = 0$ and $\deg f_i = 1$, their exact linear forms $f_i(X) = \nabla f_i(\xi) \cdot (X - \xi)$ are read directly from $J(\xi)$ in $O(n S)$ ops; Gaussian elimination ($O(n^3)$) parametrizes their common zero subspace as $X = \xi + B X'$ ($B \in K^{n \times n'}$); composing the remaining circuits ONCE with $\xi + B X'$ yields circuit size $S' = S + O(n_{\mathrm{orig}}^2)$. Every remaining equation had original degree $\ge 2$, so the original $\Delta$ already satisfies $\Delta \ge 2^{n' - 1} \implies n' \le \log_2 \Delta + 1$, invertible restricted Jacobian guarantees all remaining $\tilde{f}_k$ stay nonconstant, and affine restriction never increases degree ($\deg C \le \Delta$). Update Lemma 2 (`L52`) to $O(M^3 S' + (n')^2 M)$ with $S' = S + O(n_{\mathrm{orig}}^2)$.

### Defect 3 (Blocking — `PROOF.md` L81, L87, L91–93): Missing reverse inclusion $S_1 \subseteq B_1(t) \cap K$ in Lemma 4 base case and place-count rigor at singular points
- **Issue:**
  1. `L91` claims $S_i = B_i(t) \cap K^i$ by induction, but the base case `L92` only proves $B_1(t) \cap K \subseteq S_1$, omitting the converse $S_1 \subseteq B_1(t) \cap K$.
  2. `L87` bounds finite places in $P_t \subseteq \widetilde{C}$ by *"(at most $\delta \le \Delta$ points of $C \cap \{T = t\}$)"*, overlooking that a singular point of $C \cap \{T = t\}$ can lift to multiple places of $\widetilde{C}$ (the exact bound on *places* is $\deg \operatorname{div}_0(Y_n - t X_0) = \delta \le \Delta$).
  3. Minor precision slips: `L93` writes *"either $p \in B_i(t)$"* (type mismatch: `p` is a place, not a tuple in $B_i(t)$); `L81` states *"and all $K$-roots of $P_i(t, Z)$ ($1 \le i \le n - 1$) and $P_{i, \gamma}(t, Z)$"* even though Lemma 4 only *evaluates* $P_{i, \gamma}$ (never factors it).
- **Required Fix:** Add the 1-sentence converse $S_1 \subseteq B_1(t) \cap K$ at `L92` via surjectivity of the projective morphism $\widetilde{C} \to \overline{\pi_{Y_1}(C)}^{\mathrm{proj}}$ (giving a place $p \in \widetilde{C}$ with $(T(p), Y_1(p)) = (t, z)$ finite, hence $p \in P_t$ whether $X_0(p) \ne 0$ or $X_0(p) = 0$); justify the finite-part place bound in `L87` via $\deg \operatorname{div}_0(Y_n - t X_0) = \delta$; fix `p \in B_i(t)` at `L93` to *"all $Y_1, \dots, Y_i$ are finite at $p$ (so $b := (Y_1, \dots, Y_i)(p) \in B_i(t)$)"*; and clarify `L81` that only $K$-roots of $P_i(t, Z)$ ($1 \le i \le n - 1$) are required.

### Defect 4 (Blocking — `TARGET.md` L22 wrong section number, `PROOF.md` L27 barrier precision, `PROOF.md` L41/L69 raw TeX, & checker sync):
- **`TARGET.md` L22:** Change `Section 2.1` to **`Section 2.5`** (`\label{sec:curve-lemma}`, `prelim.tex` L237).
- **`PROOF.md` L27 (Elliptic-curve barrier):** Clarify that $f_1 = Y^2 - X^3 - a X$, $f_2 = Y$, $\xi = (0, 0)$ over **arbitrary $p \equiv 1 \pmod 4$ and $a \in \mathbb{F}_p^\times$** requires finding a **non-2-torsion point $(x, y)$ with $y \ne 0$** (not merely $(x, y) \ne (0, 0)$, which is trivial when $a = -c^2$ via $(c, 0)$, and noting $p \equiv 1 \pmod 4$ since $p \equiv 3 \pmod 4$ admits deterministic $O(\log p)$ roots via $\pm(c^3 + a c)$ and $u^{(p+1)/4}$).
- **`PROOF.md` L41 & L69:** Replace raw LaTeX backtick `` `Fact~\ref{fact:jacobian}` `` / `` `lem:frobenius` `` / `` `fact:degree` `` with compiled numbers `Fact 2.17` (`fact:jacobian`), `Lemma 2.16` (`lem:frobenius`), and `Fact 2.15` (`fact:degree`).
- **`notes/check-check-3.py` sync:** Add tests for partial Step 1 linear elimination ($n = 3 \to n' = 2$), a curve with finite-$T$ pole cancellation at infinity, and a `TARGET.md` Section 2.5 guard.
