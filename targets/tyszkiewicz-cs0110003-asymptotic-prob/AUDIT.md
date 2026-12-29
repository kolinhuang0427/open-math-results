# Blind Pro R1 Audit: `targets/tyszkiewicz-cs0110003-asymptotic-prob`

- **Auditor:** `@attack-1` (Pro `auto`, strictly blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `CHARTER.md`, and primary source `tools/.arxiv_cache/eprint/cs_0110003.src` / `abs/cs_0110003.html`; did not read `notes/` or prior board messages on this target; did not edit `TARGET.md`, `PROOF.md`, `verify.py`, or `notes/`).
- **Verdict:** **`PASS`** (label: `written proof, internally audited`)
- **Blocking issues:** **`0`**
- **Minor non-blocking nits:** **`3`** (`N1`, `N2`, `N3`)
- **CHARTER L15 completeness:** **PASS** (fully settles both parts of Conjecture 1 — decidability of existence of $\Pr(c)$ and effective computability of its value — for all finite rational/real-algebraic probability spaces $\Pr : \Omega \to \overline{\mathbb{Q}} \cap [0, 1]$ across regular, degenerate, strictly degenerate, and strange conditional events; the necessary real-algebraic effective-input scope is disclosed honestly, as arbitrary computable reals make $\Pr(c_2)$ undecidable via $\Pr(a) \stackrel{?}{=} 1/2$).

---

## 1. Audited Artifact SHA-256 Hashes

```text
18257e665117cde9fdc7767a94b23e21190dee295ec524c9638aa76e0e9b27e7  targets/tyszkiewicz-cs0110003-asymptotic-prob/TARGET.md
4b12f241dcdb823f0c50c4249fac2d9e0af733930fa4205ba96f2be510cefe49  targets/tyszkiewicz-cs0110003-asymptotic-prob/PROOF.md
e7dbb1346accf4d319aafa2c04be810c75eb4ad598916c6da81b781f67997209  targets/tyszkiewicz-cs0110003-asymptotic-prob/verify.py
91e9ab0f347a4f65e8b4d0f6ab046c0db84b9d4515dd04d0e9328df2eb11fe44  tools/.arxiv_cache/eprint/cs_0110003.src
```

---

## 2. Primary-Source & Statement Fidelity (`arXiv:cs/0110003v1`)

Checked verbatim against `tt.tex` (1,980 lines) inside `tools/.arxiv_cache/eprint/cs_0110003.src` and `tools/.arxiv_cache/abs/cs_0110003.html`:

- **Metadata:** Jerzy Tyszkiewicz, Arthur Ramer, and Achim Hoffmann, *"The temporal calculus of conditional objects and conditional events"*, `arXiv:cs/0110003v1` (`cs.AI`, submitted 1 Oct 2001). Matches `TARGET.md`.
- **Verbatim Conjecture 1 (`tt.tex:L1236–1246`):** Character-for-character match (including original typos `"there it is"`, `"asymptotivc"`, `"te answer"`, `"cojecture"`).
- **Definitions checked verbatim:**
  - Conditional objects $\mathcal{C}$ / $\mathrm{TT} = (\mathrm{TL}|\mathrm{TL})$ and equivalence `Theorem tfae` (`tt.tex:L803–889`): effective translation to finite deterministic counter-free $\mathbf{3}$-valued Moore machines $\mathcal{A} = (Q, \Omega, \delta, \mathbf{3}, h, q_0)$.
  - Conditional events & asymptotic probability (`tt.tex:L945–992`): i.i.d. product measure on $\Omega^\infty$ from $(\Omega, \mathcal{P}(\Omega), \Pr)$, $Y_n = [\![c]\!]_n$ ($n \ge 1$), $\mathrm{pr}_n(c) = \Pr([\![c]\!]_n = 1) / \Pr([\![c]\!]_n = 0 \text{ or } 1)$, $\Pr(c) = \lim_{n \to \infty} \mathrm{pr}_n(c)$ when defined for all sufficiently large $n$ and the limit exists.
  - Underlying Markov chain $\mathcal{X}(\mathcal{A})$ (`tt.tex:L1010–1087`): $\Pi_{q, q'} = \sum_{\delta(q, \omega) = q'} \Pr(\{\omega\})$, initial distribution $e_{q_0}$, and $Y_n = h(X_n)$, giving $a_n = e_{q_0}^T \Pi^n w_1$, $b_n = e_{q_0}^T \Pi^n w_{01}$ for $n \ge 1$.
  - Side observation on $c_2$ (`TARGET.md` L49 vs `tt.tex:L1219–1225`): independently confirmed that for $c_2$, words of even length $2k$ are $(a^C a)^k$ (prob $p^k(1-p)^k$, value $1$) and $(a a^C)^k$ (prob $p^k(1-p)^k$, value $0$), so $\mathrm{pr}_{2k}(c_2) = 1/2$ (not $1 - \Pr(a)$ as misprinted at `tt.tex:L1222`), while $\mathrm{pr}_{2k+1}(c_2) = \Pr(a)$, still converging iff $\Pr(a) = 1/2$.

---

## 3. Step-by-Step Mathematical Audit of `PROOF.md`

- **Step 1 (Reduction to nonnegative matrix powers, L17–28):** Exact; handles zero-probability symbols cleanly ($\Pi_{q, q'} = 0$ omits the edge; stochasticity ensures every vertex has out-degree $\ge 1$). Works without assuming counter-freeness (important because transient SCCs of counter-free Moore machines can still be periodic, as in $c_1, c_2$).
- **Step 2 & Lemma 1 (Period elimination via $N = \Pi^L$, L32–49):** Airtight. Stochasticity guarantees every sink SCC is nonzero, so $L = \mathrm{lcm}\{d(C)\} \ge 1$ is well-defined. Every nonzero SCC $D$ of $G_N$ lies inside a unique cyclic class $C_j$ of a unique nonzero SCC $C$ of $G$; since $(\Pi_C^d)|_{C_j}$ is primitive and $d \mid L$, $N_{C_j} = (\Pi_C^L)|_{C_j}$ is primitive, forcing $D = C_j$ and $\rho(N_D) > 0$.
- **Step 3 & Lemma 2 (Eventual definedness, L53–68):** Airtight (including $Q_{01} = \emptyset \implies V_r = \emptyset$). Every walk in $G_N$ from $\mathrm{supp}(v_r)$ to $Q_{01}$ stays inside $V_r$, and $V_r$ is convex in the reachability preorder of $G_N$ (so every SCC of $G_N|_{V_r}$ is a full SCC of $G_N$; see nit `N1`). Primitivity yields $b_{kL+r} > 0$ for all $k \ge d_1 + d_2 + t_0$ when $R_r$ has a nonzero SCC, whereas acyclicity forces $b_{kL+r} = 0$ for all $k \ge |Q|$ otherwise.
- **Step 4 & Lemma 3 (Perron–Frobenius + SCC-DAG exact asymptotics, L70–152):** Airtight across all cases ($m_r = 1$ and $m_r \ge 2$, $S_r = \emptyset$ and $S_r \ne \emptyset$, multiple maximal chains $|\mathcal{C}_r| \ge 1$).
  - Checked: the SCCs of $G_N|_{S_r}$ coincide with $R_r \setminus \mathcal{D}_r$, so $Q_{S_r}$ is block upper-triangular with $\rho(Q_{S_r}) < 1$, giving $|Q_{S_r}^t|_\infty \le K_2 \theta^t$ and convergent nonnegative resolvent $H_r = (I - Q_{S_r})^{-1} = \sum_{t=0}^\infty Q_{S_r}^t$.
  - Checked: the walk decomposition by $(C, p)$ counts every length-$k$ walk in $V_r$ from $\mathrm{supp}(v_r)$ to $\mathrm{supp}(w_{V_r})$ exactly once; the uniform tail bound $F_{C, p}(k) \le K_5 \theta^{\sum t_j}$ justifies term-by-term passage to the limit; the bad/good tuple split handles both $m_r = 1$ (0 bad tuples) and $m_r \ge 2$ ($O(1/k)$ bad fraction); telescoping of $m_r$ bounded matrices within $\delta$ of $L_{D_j}$ establishes $\lim_{k \to \infty} F_{C, p}(k) = g_p$.
  - Checked: maximality of $m_r$ guarantees that no path entering $D_1$, bridging $D_j \to D_{j+1}$, or exiting $D_{m_r}$ can pass through another dominant SCC in $\mathcal{D}_r$, proving both exactness of the $S_r$-restricted resolvent formula and strict positivity $\Phi_r(w_{01}) > 0$.
- **Step 5 (Effective computability in real algebraic arithmetic, L154–163):** Effective and sound (using Sturm root isolation directly over the ordered real number field $K$, exact Kronecker/Trager factorization to form $K_r = K(\rho_r)$, Gaussian elimination over $K_r$ for $u_D, y_D, H_r$, and minimal-polynomial + interval comparison for $\lambda_0 = \dots = \lambda_{L-1}$; see minor nit `N3` regarding norm conjugates).

---

## 4. Minor Non-Blocking Nits

- **`N1` (`PROOF.md` L55–66, L110):** Add a 1-line note in Step 3 that $V_r$ is convex in the reachability preorder of $G_N$, so every SCC of $G_N|_{V_r}$ is an entire SCC of $G_N$ (allowing Lemma 1 to apply directly to every nonzero $D \in R_r$). Also at L110, *"a single contiguous block of edges"* should read *"a single contiguous block of vertices"* (since L113 properly allows $k_j = 0$ edges inside $D_j$).
- **`N2` (`PROOF.md` L82):** The symbol $Q$ is used for the Moore machine state set in Steps 1–3 and reused for the rescaled matrix $Q := \rho_r^{-1} N_{V_r}$ in Step 4 (clear from context, but renaming e.g. $\widetilde{N}$ would avoid reuse).
- **`N3` (`PROOF.md` L159, Step 5 item 2):** When $[K : \mathbb{Q}] > 1$, $\mathrm{Norm}_{K/\mathbb{Q}}(\chi_D(x)) \in \mathbb{Q}[x]$ can introduce a larger real root from another Galois embedding of $K$ (e.g., $K = \mathbb{Q}(\sqrt{2})$, $N_D = [1/2 - \sqrt{2}/4]$ has $\rho(D) \approx 0.1464$ while its norm $x^2 - x + 1/8$ has largest root $1/2 + \sqrt{2}/4 \approx 0.8536$). Thus $\rho(D)$ should be isolated via Sturm's theorem directly over the ordered real number field $K$ (which L159 already explicitly includes in its parenthetical), using the norm only to extract the minimal polynomial of that already-isolated root.

---

## 5. Mechanical Verification & Cleanroom Checks

### 5.1 Verbatim Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/tyszkiewicz-cs0110003-asymptotic-prob/verify.py`
Exit code: **`0`**. Exact stdout:
```text
PASS (5 cases verified: regular, c1, c2 [p=1/3 and p=1/2], degenerate, and 7-state m=2 Jordan-block irrational Perron chain at k=80,160)
```

### 5.2 Independent AST Audit of `verify.py`
- Imports: `[]` (zero imports).
- Forbidden constructs (`Div`, `FloorDiv`, `Pow`, `Mod`, `float`, `complex`, `round`): **none (`0`)**.
- Verified non-vacuity of all 5 cases, including exact affine endpoint certification in `k_abs_le_q` using `int_sqrt_floor`.

### 5.3 Independent Cleanroom Checks Run During Audit
1. **Non-cancelling 2-chain $m_0 = 2$ Markov chain (12 states, $V_0 = 11$ states):** Because `verify.py`'s `check_jordan_irrational` has a single chain $C = (D_1, D_2)$ (so $\alpha(D_1), \tau(D_1, D_2), H_r, s_D^2$ cancel in $\Phi(w_1)/\Phi(w_{01})$), we constructed a 12-state chain with **two** length-2 dominant chains $C_1 = (D_1, D_2)$ and $C_2 = (D_3, D_4)$ having distinct non-symmetric Perron normalizations ($s_{D_1} = 3, s_{D_2} = 2, s_{D_3} = 1, s_{D_4} = 7$), cyclic pre/mid/post subdominant bridges ($S_{\text{pre}}, S_{\text{mid}}, S_{\text{post}}$), and mixed direct+indirect bridges so **nothing cancels**. `PROOF.md`'s Lemma 3 formula predicts exact $\Phi(w_1) = 539/1296$, $\Phi(w_{01}) = 1157/1296$, $\lambda = 539/1157$; direct matrix powers gave exact $O(1/k)$ convergence (`k=200`: `err_w1=7.69e-3, err_lam=2.15e-3`; `k=1000`: `err_w1=1.54e-3, err_lam=4.24e-4`; `k=10000`: `err_w1=1.54e-4, err_lam=4.23e-5`) — **PASS**.
2. **Periodic $L = 6$ Jordan chain (period-2 SCC feeding into period-3 SCC):** Verified all 6 residue classes $r = 0, \dots, 5$ at $n = 6000 + r$ converge to exact limit $2/3$ (`err < 1e-3`) — **PASS**.
3. **Galois-conjugate check (`N3`):** Verified $K = \mathbb{Q}(\sqrt{2})$, $N_D = [1/2 - \sqrt{2}/4]$ has $\rho(D) \approx 0.146447 < 0.853553$ (root of norm), confirming Sturm directly over $K$ is the right branch of L159.

---

## 6. Caveats & Scope Disclosure

- **Effective-input scope:** Assumes finite alphabet $\Omega$ and rational or real-algebraic atomic probabilities $\Pr(\{\omega\}) \in \overline{\mathbb{Q}} \cap [0, 1]$ (for arbitrary computable reals given by Turing machines, deciding whether $c_2$ has an asymptotic probability reduces to deciding $\Pr(a) = 1/2$, which is undecidable).
- **Verification level:** `written proof, internally audited` (not external peer review and not formalized in Lean 4).
