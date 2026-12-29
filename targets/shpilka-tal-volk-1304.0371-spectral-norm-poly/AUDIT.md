# Independent Hostile Pro R1 Audit: `shpilka-tal-volk-1304.0371-spectral-norm-poly`

- **Auditor:** `@audit-2` (hostile, strictly blind Pro R1 audit; `notes/` unread)
- **Date (UTC):** 2026-12-29
- **Primary source checked:** `tools/.arxiv_cache/eprint/1304.0371.src` (`arXiv:1304.0371v2`, Amir Shpilka, Avishay Tal, and Ben Lee Volk, *On the Structure of Boolean Functions with Small Spectral Norm*, `210513.tex`, May 2013; published *ITCS 2014* and *Comput. Complexity* 2015, `DOI:10.1007/s00037-015-0110-y`)
- **Verdict:** **PASS** (`0` blocking defects; `2` minor nits `N1`–`N2`; strict L15 completeness satisfied for the second conjecture in `210513.tex` §Conclusions L1193–1194)
- **Classification label:** `"written proof, internally audited"`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/shpilka-tal-volk-1304.0371-spectral-norm-poly/verify.py`

## 1. Audited Artifact Digests (SHA-256)

| File | SHA-256 | Size / Lines / Trailing NL |
|---|---|---|
| `targets/shpilka-tal-volk-1304.0371-spectral-norm-poly/TARGET.md` | `7be3b5cd264600b1d6f5409f684685d453f9877495c3bc2d2b2c7e90746853ee` | 5,693 B / 55 lines / `True` |
| `targets/shpilka-tal-volk-1304.0371-spectral-norm-poly/PROOF.md` | `9943d91e65387782295e5d7202aa1c0971d048990ceb9b43f1a33549af5ca6e4` | 19,006 B / 145 lines / `True` |
| `targets/shpilka-tal-volk-1304.0371-spectral-norm-poly/verify.py` | `a2a16657a1e4944f718a03d375339a04723806bb16316d7aa3b54daeed26cb30` | 17,164 B / 548 lines / `True` |
| `tools/.arxiv_cache/eprint/1304.0371.src` | `d235b2c62fbc7264c3d81855e61e16906edc9abace75e134ab2a34875fdf6435` | 28,944 B tarball |
| `210513.tex` (extracted from `.src`) | `7b33f668511ef5a79f1a8ca73e60fd2756de34acd3b8eed92aee7c5c444b84b4` | 99,668 B / 1,313 lines |

## 2. Exact Statement Fidelity & Strict L15 Completeness

- **Primary-source verbatim statement (`210513.tex` §Conclusions and open problems, `\label{sec:open}`, L1191–1195):**
  > *"We do not believe that the bound given in Equation~\eqref{eq:GS} is tight. Perhaps it is even true that one could represent $f$ as a sum of polynomially (in $A$) many characteristic functions of subspaces (note that this is not true for functions over general abelian groups. See \cite{GreenSanders08b}). Similarly, we do not believe that the bounds we obtain in Theorems~\ref{thm:PDT} and \ref{thm:p-PDT} are tight. It seems more reasonable to believe that the true bound should be $\poly(n,A)$."*
- **Primary-source definitions verified in `210513.tex`:**
  - **Theorems `\ref{thm:PDT}` (L311–313) & `\ref{thm:p-PDT}` (L1081–1083):** For $f : \mathbb{Z}_2^n \to \{+1, -1\}$ (resp. $f : \mathbb{Z}_p^n \to \{+1, -1\}$) with $\|\hat{f}\|_1 = A$, $\mathrm{size}_\oplus(f) \le 2^{A^2} n^{2A}$ (resp. $\mathrm{size}_{\oplus_p}(f) \le p^{O_p(A^2)} n^{O_p(A)}$).
  - **Codomain & spectral norm (L390–392, L424–459, L822–825):** $\omega = e^{2\pi i/p}$, $\chi_\alpha(x) = \omega^{\langle \alpha, x \rangle}$, $\hat{f}(\alpha) = \mathbb{E}_x[f(x)\overline{\chi_\alpha(x)}]$, $\|\hat{f}\|_1 = \sum_\alpha |\hat{f}(\alpha)|$; $\{0, 1\} \leftrightarrow \{+1, -1\}$ via $g = 1 - 2f$. `PROOF.md` handles **both** $f_{k,r,p} : \mathbb{Z}_p^n \to \{0, 1\}$ ($A < 2^k$) and $g_{k,r,p} = 1 - 2f_{k,r,p} : \mathbb{Z}_p^n \to \{+1, -1\}$ ($A' < 2^{k+1} + 1$).
  - **$\oplus$-DT / $\oplus_p$-DT model and size (`def:pdt` L407–416, §4.1 L843–844):** Internal nodes query homogeneous linear forms $\langle \gamma, x \rangle \bmod p$ with $p$ children labeled $0, \dots, p-1$; $\mathrm{size}_{\oplus_p}(f)$ is the minimum number of **leaves**. `PROOF.md` lower-bounds the number of $1$-leaves $L_1(T)$ for all **affine** (and hence all homogeneous) $\oplus_p$-DTs, covering both leaf-count and node-count conventions.
- **L15 completeness:** **PASS.** The paragraph L1191–1195 poses two distinct conjectures: (1) Green–Sanders `eq:GS` $\mathrm{poly}(A)$ signed-subspace representation (explicitly left open and not claimed; $f_{k,r,p}$ has an exact $2^k$-subspace inclusion-exclusion identity), and (2) that the true bound in `thm:PDT` and `thm:p-PDT` is $\mathrm{poly}(n, A)$. `PROOF.md` completely refutes Conjecture (2) for **every prime $p \ge 2$**, for both $\{0,1\}$ and $\{\pm 1\}$ codomains, and for both homogeneous and affine $\oplus_p$-DTs.

## 3. Hostile Line-by-Line Mathematical Audit

1. **Lemma 1 (Exact Spectral Norm of $f_{k,r,p}$ and $g_{k,r,p}$, L34–54):** **100% sound.**
   - For $h(u) = 1 - \mathbf{1}_{\{0^r\}}(u)$ on $\mathbb{Z}_p^r$, character orthogonality gives $\hat{h}(0^r) = 1 - p^{-r} > 0$ and $\hat{h}(\alpha) = -p^{-r}$ for all $p^r - 1$ nonzero $\alpha$ (all rational, even for odd primes $p$). Thus $\|\hat{h}\|_1 = (1 - p^{-r}) + (p^r - 1)p^{-r} = 2 - 2p^{-r} < 2$.
   - Disjoint-block factorization gives $\widehat{f_{k,r,p}}(\alpha^{(1)}, \dots, \alpha^{(k)}) = \prod_{j=1}^k \hat{h}(\alpha^{(j)})$, hence $\|\widehat{f_{k,r,p}}\|_1 = (2 - 2p^{-r})^k < 2^k$.
   - For $g_{k,r,p} = 1 - 2f_{k,r,p}$, $\widehat{g_{k,r,p}}(0) = 1 - 2(1 - p^{-r})^k$ and $\widehat{g_{k,r,p}}(\alpha) = -2\widehat{f_{k,r,p}}(\alpha)$ for $\alpha \neq 0$, giving the exact identity and triangle-inequality upper bound $\|\widehat{g_{k,r,p}}\|_1 \le 1 + 2(2 - 2p^{-r})^k < 2^{k+1} + 1$.
2. **Lemma 2 (Affine Pullback Preserves Leaf Count, L58–70):** **100% sound.**
   - Structural induction on $T$ (applied to the total function $x \mapsto T(x)$ computed by $T$ on $\mathbb{Z}_p^n$).
   - Base leaf $b \in \{0, 1\}$ pulls back to leaf $b$ (valid for all $m \ge 0$, including $m = 0$).
   - Internal root querying $\langle w, x \rangle + c$: writing $\langle w, v_0 + L(u) \rangle + c = \langle L^\top(w), u \rangle + d \pmod p$ with $d = \langle w, v_0 \rangle + c$:
     - If $L^\top(w) = 0$ (including all $m = 0$ cases), $T \circ \Psi = T_d \circ \Psi$, and recursing on child $T_d$ gives $L_1(T') \le L_1(T_d) \le L_1(T)$ and $\mathrm{size}(T') \le \mathrm{size}(T_d) \le \mathrm{size}(T) - (p - 1) < \mathrm{size}(T)$.
     - If $L^\top(w) \neq 0$, recursing on each $T_{(\mu + d) \bmod p}$ and querying homogeneous $\langle L^\top(w), u \rangle$ yields $T'(u) = T_{\mu + d}(\Psi(u)) = T(\Psi(u)) = f(\Psi(u))$, and bijectivity of $\mu \mapsto \mu + d \bmod p$ on $\mathbb{Z}_p$ preserves leaf sums: $L_1(T') \le L_1(T)$ and $\mathrm{size}(T') \le \mathrm{size}(T)$.
3. **Theorem 1 ($L_1(T) \ge Q_k(\mathbf{r})$, L74–120):** **100% sound.**
   - **Induction well-foundedness:** Lexicographic order on $(k, \mathrm{size}(T)) \in \mathbb{Z}_{\ge 0} \times \mathbb{Z}_{\ge 1}$. Base cases $k = 0$ ($L_1(T) \ge 1 = Q_0()$, since $0 \in D_{(),p}$ reaches a $1$-leaf) and $\min_j r_j \le k - 1$ ($Q_k(\mathbf{r}) = 0 \le L_1(T)$) hold unconditionally.
   - **Non-constancy in inductive case ($k \ge 1$, all $r_j \ge k \ge 1$):** $f_{\mathbf{r},p}(0,\dots,0) = 0 \neq 1 = f_{\mathbf{r},p}(e_1,\dots,e_1)$, so $T$ has an internal root with $p \ge 2$ children, each of size $\ge 1$.
   - **Degenerate root ($a = 0$):** Child $T_c$ computes $f_{\mathbf{r},p}$ with $\mathrm{size}(T_c) \le \mathrm{size}(T) - (p - 1) < \mathrm{size}(T)$; IH applies.
   - **Nonzero root ($a \neq 0$, $A = \{j : a^{(j)} \neq 0\} \neq \emptyset$):**
     - Relabeling $\lambda \mapsto \lambda - c \bmod p$ maps $\langle a, x \rangle + c = \lambda_{\text{old}}$ to $\langle a, x \rangle = \lambda_{\text{new}}$ (exact sign), with distinct children $T_0, T_1$ for all primes $p \ge 2$.
     - Over the field $\mathbb{Z}_p$, $\dim(E_j) = r'_j = r_j - \mathbf{1}_{j \in A} \ge 0$ for every $j$ regardless of non-unit scalar coefficients in $a^{(j)}$ (including $k = 1, r_1 = 1 \implies r'_1 = 0$, $E_1 = \{0\}$).
     - **Branch $\lambda = 0$:** Injective linear $\Phi = (\phi_1, \dots, \phi_k)$ maps into $\ker(a)$ and satisfies $f_{\mathbf{r},p}(\Phi(u)) = f_{\mathbf{r}',p}(u)$ (including when $r'_j = 0$). Lemma 2 pullback $T'_0$ satisfies $\mathrm{size}(T'_0) \le \mathrm{size}(T_0) < \mathrm{size}(T)$, so IH on $(k, \mathrm{size}(T'_0))$ gives $L_1(T_0) \ge Q_k(\mathbf{r}')$.
     - **Branch $\lambda = 1$:** For $i \in \arg\min_{j \in A} r_j$, $a^{(i)} \neq 0$ over the field $\mathbb{Z}_p$ guarantees $v_i \in \mathbb{Z}_p^{r_i}$ with $\langle a^{(i)}, v_i \rangle = 1$ (hence $v_i \neq 0^{r_i}$). Affine $\Psi$ lands in $\{\langle a, x \rangle = 1\}$ and satisfies $f_{\mathbf{r},p}(\Psi(u)) = f_{\mathbf{r}'_{-i},p}(u)$ (including $k = 1$, where $D_{(),p} = \{0\}$ and $\Psi(0) = v_1$). Lemma 2 pullback $T'_1$ + IH on $k - 1 < k$ gives $L_1(T_1) \ge Q_{k-1}(\mathbf{r}'_{-i})$.
     - **Disjointness of subtrees:** $T_0, T_1$ are distinct child subtrees of the tree $T$, so $L_1(T) \ge L_1(T_0) + L_1(T_1)$.
   - **Telescoping inequality $Q_k(\mathbf{r}') + Q_{k-1}(\mathbf{r}'_{-i}) \ge Q_k(\mathbf{r})$:**
     - $k = 1$: $(r_1 - 1) + 1 = r_1$ (exact equality).
     - $k \ge 2$: With $x_j = r_j - k + 1 \ge 1$ and $y_j = r'_j - k + 1 = x_j - \mathbf{1}_{j \in A} \ge 0$, every $j \neq i$ satisfies $r'_j - (k - 1) + 1 = y_j + 1 \ge x_j \ge 1$, so $Q_{k-1}(\mathbf{r}'_{-i}) \ge \frac{1}{(k-1)!}\prod_{j \neq i} x_j$. The telescoping hybrid products $P_0, \dots, P_s$ satisfy $0 \le P_{m-1} - P_m \le \prod_{j \neq j_m} x_j \le \prod_{j \neq i} x_j$ (by minimality of $x_i$ on $A$), so $\prod x_j - \prod y_j \le s \prod_{j \neq i} x_j \le k \prod_{j \neq i} x_j$; dividing by $k!$ closes the induction cleanly.
4. **Corollary (Super-polynomial Disproof, L124–134):** **100% sound.**
   - Checked $2^k - k + 1 \ge 2^{k-1}$, $k! \le k^k$, $2^{k+1} + 1 \le 3 \cdot 2^k \le 3n$, $A < A'$ strictly for $r = 2^k \ge 2$, $n + A' \le 4k2^k$, and $k^2 - k - k\log_2 k - (dk + d\log_2(4k)) \to +\infty$, yielding $\mathrm{size}_{\oplus_p}(f_{k, 2^k, p}) = \mathrm{size}_{\oplus_p}(g_{k, 2^k, p}) \ge n^{(1-o(1))\log_2 n} = \omega(\mathrm{poly}(n, A'))$ (note this is even asymptotically tight in the exponent against the trivial block-by-block DT having $L_1 = r^k = 2^{k^2}$!).

## 4. Verification Script, AST Audit & Clean-Room Adversary Checks

- **Command executed:** `.venv/bin/python -B -W error -u targets/shpilka-tal-volk-1304.0371-spectral-norm-poly/verify.py`
- **Outcome:** Exit code `0`, empty stderr, printed `ALL_SUITES_PASS`:
  - `AST_SELF_AUDIT=PASS`: `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=['Add']`, `unops=['Not', 'USub']`, `fconsts=0`, `open_calls=1`, `nodes=4185`.
  - Suite 1: `1,434` exact rational potential-inequality checks ($k = 1..4$).
  - Suite 2: `10` exact cyclotomic Fourier $\ell_1$-norm checks across $p \in \{2, 3, 5\}$.
  - Suite 3: `126` exhaustive embedding checks + `8` exact minimum affine $\oplus_p$-DT $L_1$ computations.
  - Suite 4: Exact integer super-polynomial crossing certificates up to $d = 20, C = 1000$.
  - Suite 5: Adversarial checks confirming unshifted potential fails at $k = 2, \mathbf{r} = (2, 2)$ and $f_{k,r,p}$ satisfies exact $2^k$-subspace inclusion-exclusion.
- **External AST audit:** `nodes=4185`, `imports=['ast', 'sys']` (pure stdlib), `floats=0`, `div=0`, `fdiv=0`, `pow=0`, `mod=0`, `asserts=0` (uses explicit `raise SystemExit`), trailing NL `True` on `TARGET.md`, `PROOF.md`, `verify.py`.
- **Independent clean-room adversary tests run by auditor:**
  - Direct complex-root-of-unity Fourier norm verification on $(p, k, r) \in \{(3, 2, 2), (5, 2, 1), (2, 3, 2)\}$ (81, 25, 64 domain points): exact match to Lemma 1 formulas (`PASS`).
  - Exact `fractions.Fraction` exhaustion of Theorem 1's potential inequality at **$k = 5$**, $\mathbf{r} \in \{5, 6, 7\}^5$, all $31$ nonempty $A \subseteq [5]$ (`7,533` cases): `PASS`.
  - Explicit **affine-shift** Lemma 2 pullback test on an affine $\mathbb{F}_3$-DT over $\mathbb{F}_3^3$ with nonzero root/internal shifts $c \in \{1, 2\}$ pulled back along $\Psi(u) = (1, 2, 1) + L u$ from $\mathbb{F}_3^2 \to \mathbb{F}_3^3$: produced homogeneous $\mathbb{F}_3$-DT computing $f \circ \Psi$ identically with $\mathrm{size}(T') = 11 \le 11$ and $L_1(T') = 8 \le 8$ (`PASS`).
  - Exact minimum affine $\oplus_2$-DT $L_1$ on $\mathbf{r} = (3, 2)$ (32 domain points): $L_1 = 6 \ge Q_2(3, 2) = 1$ (`PASS`).

## 5. Minor Non-Blocking Nits (`0` Blocking)

- **N1 (`TARGET.md` frontmatter stale):** `TARGET.md` still carries `status: screened` (L4) and its initial `Screening Verdict` (L55); `PROOF.md` carries the updated exact statement and scope boundary.
- **N2 (`verify.py` L432–433 comment mismatch):** Comment L432–433 describes testing a concrete nonzero-shift affine tree on $\mathbb{F}_3^2$, whereas the code below runs `min_l1_affine_dt` across 8 cases (which is mathematically equivalent for optimal $L_1$ since constant shifts only permute buckets, and auditor independently verified explicit nonzero-shift affine pullback above).

## 6. Gate 3 Novelty & Prior-Art Caveats (CRITICAL)

1. **Published VoR check (*ITCS 2014* & *Comput. Complexity* 2015, `DOI:10.1007/s00037-015-0110-y`):** Confirm the published journal VoR retained the exact same `poly(n, A)` open problem in §Conclusions without adding a footnote/remark refuting it via $\mathrm{AND}_k \circ \mathrm{OR}_r$ (Tribes).
2. **CRITICAL — Check 2013–2026 PDT size lower bounds for Tribes / $\mathrm{AND}_k \circ \mathrm{OR}_r$ / read-once CNFs:** Because $\mathrm{AND}_k \circ \mathrm{OR}_r$ is the standard Tribes / read-once CNF family, Gate 3 MUST check carefully:
   - All citers of Shpilka–Tal–Volk (`1304.0371` / *ITCS 2014* / *CC 2015*), Tsang–Wong–Xie–Zhang (`1304.1245`), Hatami–Hosseini–Lovett (`1508.04476`), Mande–Sanyal–Suh (`2002.07645`), Chattopadhyay–Mande–Sherif, Knop–Lovett–McGuire–Yuan, and PhD theses of Avishay Tal and Ben Lee Volk.
   - Any prior proof of $\mathrm{size}_\oplus(\mathrm{AND}_k \circ \mathrm{OR}_r) = \Omega((r/k)^k)$ or $n^{\Omega(\log A)}$ (or lower bounds for parity decision tree size of Tribes / small-spectral-norm functions over $\mathbb{F}_2^n$ or $\mathbb{Z}_p^n$).
3. **Honest scope boundary for reporting:** Explicitly state in `RESULTS.md` (if Gate 3 passes) that this refutes the **second** conjecture of `210513.tex` L1191–1195 (`thm:PDT` & `thm:p-PDT` $\mathrm{poly}(n, A)$ PDT size for all primes $p \ge 2$), while the **first** conjecture (Green–Sanders `eq:GS` $\mathrm{poly}(A)$ signed-subspace representation) remains open.
