# Belovs's Element-Distinctness Adversary Matrix Yields $O(1)$ Ratio on Schedule B at Linear Alphabet Size $|\Sigma| = n$

> **Status:** Complete self-contained proof (not yet externally peer-reviewed; not formalized in Lean 4).
> **Target:** [TARGET.md](TARGET.md) — Ansis Rosmanis, *"Quantum Adversary Lower Bound for Element Distinctness with Small Range"*, *Chicago Journal of Theoretical Computer Science* **2014**, Article 4, pp. 1–27 (`doi:10.4086/cjtcs.2014.004`, `arXiv:1401.3826v3`), §7 (*Open problems*), p. 20; analyzing Aleksandrs Belovs, *"Adversary lower bound for element distinctness"*, `arXiv:1204.5074v1` (2012).
> **Verification script:** [verify.py](verify.py) (run from this directory with `PYTHONHASHSEED=1 .venv/bin/python -u verify.py`).

---

## 1. Problem Statement and Main Theorem

### 1.1 Verbatim Open Problem (`arXiv:1401.3826v3`, §7, p. 20)

> "In fact, Belovs' construction [8] gives an adversary matrix $\Gamma$ for ELEMENT DISTINCTNESS for any alphabet size. Unfortunately, his analysis for lower bounding $\|\Gamma\|/\|\Delta_i \circ \Gamma\|$ does not work any more for alphabet sizes $o(N^2)$. Nonetheless, it still might be the case that $\|\Gamma\|/\|\Delta_i \circ \Gamma\| \in \Omega(N^{2/3})$ even when $|\Sigma| = N$, and, if one could show that, it might help to provide tight adversary bounds for COLLISION and SET EQUALITY with minimal non-trivial alphabet size, because the current adversary bounds for them are constructed similarly to Belovs's adversary bound for ELEMENT DISTINCTNESS and require $|\Sigma| \in \Omega(N^2)$."

(Here `[8]` is Belovs, `arXiv:1204.5074v1`, which sets $G_{1,2} = \sum_{k=0}^{n-2} \alpha_k F \otimes E_k^{(n-2)}$ *"for some non-negative real $\alpha_k$s"*, imposes $\alpha_k^2 \le \frac{1}{k+1}$ and $\alpha_k - \alpha_{k+1} \le \frac{1}{n}$, and optimizes via: *"Thus, the maximal possible value of $\alpha_0$ equals, up to a constant factor, to the minimal value of $1/\sqrt{r} + r/n$ over $r$. The minimum is $n^{-1/3}$ that is attained at $r = n^{2/3}$."*, which is realized, e.g., by the canonical linear ramp $\alpha_k = \max(0, n^{-1/3} - k/n)$ — denoted Schedule B below — as well as by non-truncated Belovs-feasible schedules such as $\alpha_k = \min(n^{-1/3}, (k + 1)^{-1/2})$.)

### 1.2 Exact Definitions at $|\Sigma| = n$

Write $n \ge 3$ for the input length (denoted $N$ in Rosmanis's paper), $m := n - 1$, $r := n - 2 = m - 1$, and $\Sigma = [n] := \{1, \dots, n\}$.
- $D_0 = S_n$ is the set of collision-free strings $y = (y_1, \dots, y_n)$ ($|D_0| = n!$).
- $D_1$ is the set of strings $x \in [n]^n$ with a unique colliding pair $\{a, b\} \subset [n]$ ($x_a = x_b$, and the other $r$ entries are distinct elements of $[n] \setminus \{x_a\}$; $|D_1| = \binom{n}{2} n!$).
- On $\mathbb{C}^q$ (here $q = n$), let $E_0 := \frac{1}{q} J_q$ and $E_1 := I_q - E_0$, and for $0 \le k \le r$ let
  $$E_k^{(r)} := \sum_{\substack{U \subseteq [r] \\ |U| = k}} E_1^{\otimes U} \otimes E_0^{\otimes([r] \setminus U)},$$
  which is an orthogonal projection on $(\mathbb{C}^q)^{\otimes r}$.
- In Belovs (`arXiv:1204.5074v1`), $F = F_0 + F_1$ acts between legal rows $(x, x)$ and legal columns $(y_1, y_2)$ ($y_1 \neq y_2$) with entry
  $$F[(x, x), (y_1, y_2)] = q^{-3/2} + \frac{1}{\sqrt{q}}\!\left(\mathbf{1}[x \in \{y_1, y_2\}] - \frac{2}{q}\right) = \frac{1}{\sqrt{q}}\!\left(\mathbf{1}[x \in \{y_1, y_2\}] - \frac{1}{q}\right).$$
- For any real schedule $\alpha = (\alpha_0, \dots, \alpha_r) \in \mathbb{R}^{r+1}$, Belovs's adversary matrix $\Gamma(\alpha)$ restricted to $D_1 \times D_0$ consists of $\binom{n}{2}$ pairwise row-disjoint blocks $G_{a,b}(\alpha)$ ($1 \le a < b \le n$), where $G_{1,2}(\alpha) = \bigl(\sum_{k=0}^r \alpha_k F \otimes E_k^{(r)}\bigr)\big|_{\{x \in D_1 : x_1 = x_2\} \times D_0}$ and $G_{a,b}(\alpha)$ is obtained by permuting coordinates so $\{1, 2\} \mapsto \{a, b\}$.
- For each $i \in [n]$, $\Delta_i$ is the $|D_1| \times |D_0|$ indicator matrix $\Delta_i[x, y] := \mathbf{1}[x_i \neq y_i]$, and $\circ$ denotes the entrywise (Hadamard) product. By coordinate-permutation symmetry of $\Gamma(\alpha)$, $\max_{i \in [n]} \|\Delta_i \circ \Gamma(\alpha)\| = \|\Delta_1 \circ \Gamma(\alpha)\|$, where $\|\cdot\|$ is the spectral norm.

### 1.3 Main Theorem

**Theorem 1.** *Let $n \ge 12$ and let $\alpha = (\alpha_0, \dots, \alpha_{n-2}) \ge 0$ be any non-zero, non-negative schedule supported on $\{0, 1, \dots, \lfloor (n - 1)/2 \rfloor\}$. Then Belovs's adversary matrix $\Gamma(\alpha)$ at alphabet size $|\Sigma| = n$ satisfies*
$$\frac{\|\Gamma(\alpha)\|}{\max_{i \in [n]} \|\Delta_i \circ \Gamma(\alpha)\|} \le 149 \qquad (\text{and } \le 122 \text{ for all } n \ge 26).$$
*In particular, for Belovs's Schedule B $\alpha_k = \max(0, n^{-1/3} - k/n)$ (which is supported on $\{0, \dots, \lfloor n^{2/3} \rfloor\} \subseteq \{0, \dots, \lfloor (n - 1)/2 \rfloor\}$ for all $n \ge 9$), and indeed for any truncated ramp $\alpha_k = \max(0, c_1 n^{-1/3} - c_2 k/n)$ with fixed $c_1, c_2 > 0$ and all sufficiently large $n$,*
$$\frac{\|\Gamma(\alpha)\|}{\max_{i \in [n]} \|\Delta_i \circ \Gamma(\alpha)\|} = O(1) = o(n^{2/3}).$$

**Corollary 2 (Full-support / non-truncated Belovs-feasible schedules).** *Let $n \ge 26$, $m_0 := \lfloor (n - 1)/2 \rfloor$, and let $\alpha = (\alpha_0, \dots, \alpha_r) \ge 0$ satisfy $\alpha_r > 0$ and $\max_{k > m_0} \alpha_k \le K_0\,\alpha_r$ for some constant $K_0 > 0$. Then at $|\Sigma| = n$,*
$$\frac{\|\Gamma(\alpha)\|}{\max_{i \in [n]} \|\Delta_i \circ \Gamma(\alpha)\|} \le (83 + 136 K_0)\sqrt{n} = o(n^{2/3}).$$
*In particular, for every non-increasing schedule $\alpha_0 \ge \cdots \ge \alpha_r > 0$ with $\alpha_{m_0 + 1} \le K_0 \alpha_r$ — including the non-truncated Belovs-feasible schedule $\alpha_k = \min(n^{-1/3}, (k + 1)^{-1/2})$ as well as the power-law schedule $\alpha_k = (k + 1)^{-1/2}$ ($K_0 = \sqrt{2}$) — the ratio is $O(\sqrt{n}) = o(n^{2/3})$.*

### 1.4 Scope Boundaries, Non-Claims, and Related Work

- **Scope:** Together, Theorem 1 and Corollary 2 answer Rosmanis's §7 question in the negative at minimal alphabet size $|\Sigma| = n$ for Schedule B ($\Theta(1)$), every truncated ramp and every non-negative schedule supported on $\{0, \dots, \lfloor (n - 1)/2 \rfloor\}$ ($\Theta(1)$), and every non-truncated Belovs-feasible schedule with $\max_{k > m_0} \alpha_k \le K_0 \alpha_r$, such as $\alpha_k = \min(n^{-1/3}, (k + 1)^{-1/2})$ ($O(\sqrt{n}) = o(n^{2/3})$).
- **Explicit non-claims:** These results do **not** cover (i) non-negative schedules with $\alpha_r = 0$ (or $\max_{k > m_0} \alpha_k / \alpha_r = \Omega(n^{1/6})$) that place positive mass on $k \in (\lfloor (n - 1)/2 \rfloor, n - 2)$ at $|\Sigma| = n$ — including Belovs-feasible schedules that remain positive past $m_0$ and ramp linearly down to $\alpha_r = 0$ inside $(m_0, r)$ — (as noted in §6, proving $\|Q_j\| \le C q_j$ for $\frac{m}{2} < j \le r - 2$ would extend the $O(\sqrt{n})$ bound to *all* $\alpha \ge 0$), or (ii) intermediate alphabet sizes $n < |\Sigma| = o(n^2)$.
- **Distinct recent work:** Ambainis's *Modified Element Distinctness* problem (`arXiv:quant-ph/0305179v3`, 1-to-1 vs. $r$-collision) and Ambainis–Kokainis–Vihrovs (`arXiv:2610.32693`, Oct 2026, elementary hybrid/higher-order-difference lower bounds) study different problems/constructions and do not analyze Belovs's `arXiv:1204.5074v1` matrix at $|\Sigma| = n$.

---

## 2. Elementary Identities for Belovs's Integers $g(k, \ell, m)$

For integers $m \ge 2$, $0 \le d \le m$, and $0 \le k \le m - d$, let $h_m(k, d) := g(k, m - d, m)$, where $g(k, \ell, m)$ is defined by Belovs's Lemma 2 recurrence (`arXiv:1204.5074v1`):
$$h_m(0, d) = 1, \qquad h_m(1, d) = d,$$
$$h_m(k, d) = (d + k - 1)\,h_m(k - 1, d + 1) + (k - 1)(m - d - k + 1)\,h_m(k - 2, d + 1) \qquad (k \ge 2).$$
Since $m - d - k + 1 \ge 1$ for $k \le m - d$ (and $\ge 0$ for $k \le m - d + 1$), induction on $k$ gives $h_m(k, d) \ge 0$ everywhere on the stated domain (and $h_m(k, d) > 0$ whenever $(k, d) \neq (1, 0)$: indeed, $h_m(0, d) = 1$, $h_m(1, d) = d \ge 1$ for $d \ge 1$, $h_m(2, 0) = m \ge 2$, and for $k \ge 3$ the term $(d + k - 1) h_m(k - 1, d + 1)$ is strictly positive since $d + 1 \ge 1$).

**Lemma 1 (EGF, exact alternating sum, finite differences, and fixed-$d$ recurrence).**
*For all integers $m \ge 2$, $0 \le d \le m$, and $0 \le k \le m - d$, write $f_{k,d} := \frac{h_m(k, d)}{k!}$ and $G_d(w) := (1 - w)^{m - d} e^{mw/(1 - w)}$. Then:*
1. *$[w^k] G_d(w) = f_{k,d}$;*
2. *$\sum_{u=0}^k (-1)^{k-u}\binom{k}{u} m^u (m - d - u)! = (m - d - k)!\,h_m(k, d)$;*
3. *$h_m(k, d) - h_m(k, d - 1) = k\,h_m(k - 1, d)$ for all $k \ge 1$ and $d \ge 1$ with $k + d \le m$;*
4. *$h_m(k, d) = (2k - 2 + d)\,h_m(k - 1, d) + (k - 1)(m - d - k + 2)\,h_m(k - 2, d)$ for all $k \ge 2$ with $k + d \le m$; in particular, $h_m(k, d) \ge (2k - 2 + d)\,h_m(k - 1, d)$;*
5. *defining $R(m, k, d) := \frac{mk}{m - d}\frac{h_m(k - 1, d + 1)}{h_m(k, d)}$ (whenever $k \ge 1$, $k + d \le m$, $d \le m - 1$, and $(k, d) \neq (1, 0)$),*
   $$R(m, k, d) = \frac{k}{m - d}\left(1 + (m - d - k + 1)\,\frac{h_m(k - 1, d)}{h_m(k, d)}\right).$$

*Proof.*
1. Set $P_k(d) := k!\,[w^k] G_d(w)$ for all $k \ge 0$ and integers $d$. Note $P_0(d) = G_d(0) = 1$ and $G_d'(w) = \bigl(\frac{d - m}{1 - w} + \frac{m}{(1 - w)^2}\bigr) G_d(w)$. Thus $P_1(d) = G_d'(0) = d$. Rewriting $\frac{d - m}{1 - w} + \frac{m}{(1 - w)^2} = \frac{d}{1 - w} + \frac{mw}{(1 - w)^2}$ yields
   $$G_d'(w) = d\,G_{d+1}(w) + m w\,G_{d+2}(w),$$
   while multiplying the derivative formula for $G_{d+1}$ by $(1 - w)$ yields
   $$(1 - w)\,G_{d+1}'(w) = (d + 1 - m)\,G_{d+1}(w) + m\,G_{d+2}(w).$$
   For $k \ge 2$, taking $[w^{k-1}]$ of the first identity and $[w^{k-2}]$ of the second gives
   $$k[w^k] G_d = d[w^{k-1}] G_{d+1} + m[w^{k-2}] G_{d+2}$$
   and
   $$m[w^{k-2}] G_{d+2} = (k - 1)[w^{k-1}] G_{d+1} - (k - 2)[w^{k-2}] G_{d+1} + (m - d - 1)[w^{k-2}] G_{d+1}.$$
   Substituting the second into the first and multiplying by $(k - 1)!$ gives
   $$P_k(d) = (d + k - 1)\,P_{k-1}(d + 1) + (k - 1)(m - d - k + 1)\,P_{k-2}(d + 1).$$
   (For $k = 2$, the term $(k - 2)[w^0] G_{d+1}$ vanishes, yielding $P_2(d) = (d + 1) P_1(d + 1) + (m - d - 1) P_0(d + 1) = d^2 + d + m$.) Since initial values and recurrence agree identically with $h_m(k, d)$, $P_k(d) = h_m(k, d)$.
2. By Cauchy's integral formula, substitute $w = \frac{z}{1 + z}$ (so $1 - w = (1 + z)^{-1}$, $\frac{w}{1 - w} = z$, and $\frac{dw}{w^{k+1}} = (1 + z)^{k-1}\frac{dz}{z^{k+1}}$):
   $$f_{k,d} = \frac{1}{2\pi i}\oint \frac{(1 - w)^{m - d} e^{mw/(1-w)}}{w^{k+1}}\,dw = \frac{1}{2\pi i}\oint \frac{e^{mz}}{(1 + z)^{m - d - k + 1}}\frac{dz}{z^{k+1}} = [z^k]\,(1 + z)^{-(m - d - k + 1)} e^{mz}.$$
   Using $[z^{k-u}](1 + z)^{-(m - d - k + 1)} = (-1)^{k-u}\binom{m - d - u}{k - u}$ gives $f_{k,d} = \sum_{u=0}^k \frac{m^u}{u!}(-1)^{k-u}\binom{m - d - u}{k - u}$. Multiplying by $k!(m - d - k)!$ proves (2).
3. Since $G_{d-1}(w) = (1 - w)\,G_d(w)$, taking $[w^k]$ gives $f_{k, d-1} = f_{k, d} - f_{k-1, d}$; multiplying by $k!$ gives $h_m(k, d) - h_m(k, d - 1) = k\,h_m(k - 1, d)$.
4. Multiplying $G_d'(w) = \bigl(\frac{d - m}{1 - w} + \frac{m}{(1 - w)^2}\bigr) G_d(w)$ by $(1 - w)^2$ gives $(1 - w)^2 G_d'(w) = (d(1 - w) + mw)\,G_d(w) = (d + (m - d)w)\,G_d(w)$. Taking $[w^{k-1}]$ yields
   $$k f_{k,d} - 2(k - 1) f_{k-1,d} + (k - 2) f_{k-2,d} = d f_{k-1,d} + (m - d) f_{k-2,d}.$$
   Rearranging and multiplying by $(k - 1)!$ gives $h_m(k, d) = (2k - 2 + d) h_m(k - 1, d) + (k - 1)(m - d - k + 2) h_m(k - 2, d)$. Non-negativity of $h_m(k - 2, d)$ and $m - d - k + 2 \ge 2$ yields $h_m(k, d) \ge (2k - 2 + d) h_m(k - 1, d)$.
5. Taking $[w^{k-1}]$ of $(1 - w) G_d'(w) = (d - m) G_d(w) + m G_{d+1}(w)$ gives $k f_{k,d} - (k - 1) f_{k-1,d} = (d - m) f_{k-1,d} + m f_{k-1,d+1}$, so $m f_{k-1,d+1} = k f_{k,d} + (m - d - k + 1) f_{k-1,d}$. Dividing by $(m - d) f_{k,d}$ (and noting $\frac{f_{k-1,d+1}}{f_{k,d}} = k\frac{h_m(k-1,d+1)}{h_m(k,d)}$ and $\frac{f_{k-1,d}}{f_{k,d}} = k\frac{h_m(k-1,d)}{h_m(k,d)}$) proves (5). $\square$

---

## 3. Upper Bound: $\|\Gamma(\alpha)\| \le 3\bigl(C_Q + \frac{15}{8}\bigr)\sqrt{\frac{n-1}{2}}\,C_1(\alpha)$

### 3.1 Block-PSD Reduction and Multiplicity-Free $(S_m, S_{m-1})$ Decomposition

Identify $\{x \in D_1 : x_1 = x_2\}$ bijectively with $S_n$ by mapping $u = (u_1, u_2, u_3, \dots, u_n) \in S_n$ to $x(u) := (u_1, u_1, u_3, \dots, u_n)$ (so $u_2$ is the unique element of $[n] \setminus \{u_1, u_3, \dots, u_n\}$). Define the $n! \times n!$ matrix $M(e_k)[u, y] := E_k^{(r)}[(u_3, \dots, u_n), (y_3, \dots, y_n)]$, let $\overline{\Delta}_1[u, y] := \mathbf{1}[u_1 = y_1]$, let $V_{(12)}$ be the permutation matrix swapping coordinates $1$ and $2$ of $y$, and let $\Pi_{id} := \frac{1}{2}(I + V_{(12)})$ (an orthogonal projection, $\|\Pi_{id}\| = 1$).

1. **PSD property and Identity A:** Let $J : \mathbb{R}^{S_n} \to \mathbb{R}^{[n]^r}$ be $(Jv)[s] := \sum_{u \in S_n:\,(u_3,\dots,u_n)=s} v[u]$. Then $M(e_k) = J^* E_k^{(r)} J \succeq 0$. For any $u, y \in S_n$, since $y_1 \neq y_2$, $\mathbf{1}[u_1 \in \{y_1, y_2\}] = \mathbf{1}[u_1 = y_1] + \mathbf{1}[u_1 = y_2] = \overline{\Delta}_1[u, y] + \overline{\Delta}_1[u, V_{(12)} y]$, while $M(e_k)[u, V_{(12)} y] = M(e_k)[u, y]$. Hence
   $$G_{1,2}(e_k) = \frac{1}{\sqrt{n}}\!\left((\overline{\Delta}_1 \circ M(e_k))(I + V_{(12)}) - \frac{1}{n} M(e_k)\right) = \frac{1}{\sqrt{n}}\!\left(2(\overline{\Delta}_1 \circ M(e_k))\Pi_{id} - \frac{1}{n} M(e_k)\right).$$
2. **Block Cauchy–Schwarz:** Partitioning $M(e_k) = [M_{ab}]_{a,b \in [n]} \succeq 0$ by $u_1 = a$ and $y_1 = b$, positive semidefiniteness on the vector with $x_a$ in block $a$ and $-x_b$ in block $b$ gives $2\mathrm{Re}\langle x_a, M_{ab} x_b\rangle \le \langle x_a, M_{aa} x_a\rangle + \langle x_b, M_{bb} x_b\rangle$. Summing over all $a, b \in [n]$ gives $0 \preceq M(e_k) \preceq n\,\mathrm{diag}(M_{11}, \dots, M_{nn}) = n(\overline{\Delta}_1 \circ M(e_k))$, hence $\|M(e_k)\| \le n\|\overline{\Delta}_1 \circ M(e_k)\|$.
3. **Global stacking:** Therefore $\|G_{1,2}(e_k)\| \le \frac{1}{\sqrt{n}}(2 + 1)\|\overline{\Delta}_1 \circ M(e_k)\| = \frac{3}{\sqrt{n}}\|\overline{\Delta}_1 \circ M(e_k)\|$. Within each diagonal block $u_1 = y_1 = a$, $(u_3, \dots, u_n)$ ranges bijectively over the set $([n] \setminus \{a\})_r$ of $r$-tuples of distinct elements from $[n] \setminus \{a\}$ (size $m!$, since $r = m - 1$), so $\|\overline{\Delta}_1 \circ M(e_k)\| = \|E_k^{(r)}|_{[m]_r}\|$. Since $\Gamma(e_k)$ stacks $\binom{n}{2}$ blocks each unitarily equivalent to $G_{1,2}(e_k)$,
   $$\|\Gamma(e_k)\| \le \sqrt{\binom{n}{2}}\,\|G_{1,2}(e_k)\| \le 3\sqrt{\frac{n - 1}{2}}\,\bigl\|E_k^{(r)}\big|_{[m]_r}\bigr\|.$$
4. **Reduction to $Q_j$:** On the $m$-dimensional coordinate subspace $\mathbb{C}^m \subset \mathbb{C}^n$, let $\Pi_0 := \frac{1}{m} J_m$ and $\Pi_1 := I_m - \Pi_0$. Then $E_0|_{\mathbb{C}^m} = \frac{1}{n} J_m = \frac{m}{n}\Pi_0$ and $E_1|_{\mathbb{C}^m} = I_m - \frac{1}{n} J_m = \Pi_1 + \frac{1}{n}\Pi_0$. Expanding $E_k^{(r)} = \sum_{|U|=k} E_1^{\otimes U} \otimes E_0^{\otimes([r]\setminus U)}$ on $(\mathbb{C}^m)^{\otimes r}$ and grouping by the subset $V \subseteq U$ of size $j$ selecting $\Pi_1$ gives
   $$E_k^{(r)}\big|_{[m]_r} = \sum_{j=0}^k a_{k,j}\,Q_j, \qquad a_{k,j} := \left(\frac{1}{n}\right)^{k-j}\!\left(\frac{m}{n}\right)^{r-k}\!\binom{r - j}{k - j} > 0,$$
   where $Q_j := \bigl(\sum_{|V|=j} \Pi_1^{\otimes V} \otimes \Pi_0^{\otimes([r]\setminus V)}\bigr)\big|_{[m]_r} \succeq 0$. Identify $[m]_r$ with $S_m$ by appending the unique missing symbol in $[m]$. Then $\mathbb{C}[S_m] \cong \bigoplus_{\mu \vdash m} V_\mu \otimes V_\mu^*$ as an $(S_m \times S_m)$-module (left action on alphabet $[m]$, right action on positions $[m]$). Since $Q_j$ commutes with all left $S_m$-permutations and all right $S_r$-permutations (fixing position $m$), and $V_\mu^*|_{S_r} \cong \bigoplus_{\rho \subset \mu} W_\rho^*$ is multiplicity-free, Schur's lemma implies that $Q_j$ acts as a single scalar $\lambda_{\mu,\rho}(Q_j) \ge 0$ on every pairwise non-isomorphic $(\mu, \rho)$-isotypic block ($\mu \vdash m$, $\rho \vdash r$, $\rho \subset \mu$).

   Expanding $\Pi_1 = I_m - \frac{1}{m} J_m$ gives
   $$Q_j = \frac{1}{m^r}\sum_{t=0}^j (-1)^{j-t}\binom{r - t}{j - t} m^t A_t^{(m)}, \qquad A_t^{(m)}[x, y] := \binom{|\{i \in [r] : x_i = y_i\}|}{t}.$$
   On the trivial block $(\mu, \rho) = ((m), (r))$ (spanned by $\mathbf{1}_{[m]_r}$), each row sum of $A_t^{(m)}$ is $\binom{r}{t}(m - t)!$. Using $\binom{r-t}{j-t}\binom{r}{t} = \binom{r}{j}\binom{j}{t}$ and Lemma 1(2) ($d = 0$),
   $$q_j := \lambda_{(m),(r)}(Q_j) = \frac{\binom{r}{j}}{m^r}\sum_{t=0}^j (-1)^{j-t}\binom{j}{t} m^t (m - t)! = \frac{\binom{r}{j}(m - j)!}{m^r}\,h_m(j, 0).$$
   In particular, $q_j > 0$ for all $j \neq 1$, and the trivial eigenvalue of $E_k^{(r)}|_{[m]_r}$ is $c_1(k) = \sum_{j=0}^k a_{k,j}\,q_j$ (matching $c_1(k) = \frac{1}{n^r}\binom{r}{k}(n - 1 - k)!\,h_n(k, 1)$ directly by Lemma 1(2) with $m_{\text{lem}} = n, d = 1$).
5. **Exact $j = 0, 1$ closure ($n \ge 6$, i.e., $m \ge 5$):**
   - $Q_0 = \frac{1}{m^r} A_0^{(m)} = \frac{m!}{m^r} \frac{1}{m!} J_{m!}$ has rank $1$, so $\|Q_0\| = q_0 = \frac{m!}{m^r}$.
   - For $Q_1 = \frac{1}{m^r}(m A_1^{(m)} - r A_0^{(m)})$: $A_0^{(m)}$ vanishes on every $\mu \neq (m)$, and on $((m), (r))$ we have $q_1 = 0$. For $\mu \neq (m)$, $A_1^{(m)} = \sum_{i=1}^r (m - 1)!\,P_{H_{\{i\}}}$ vanishes unless $\mu = (m - 1, 1)$ (since $m - \mu_1 \le 1$). On $\mu = (m - 1, 1)$, the unique horizontal strip subshape of size $t = 1$ is $\tau = (1)$, giving row intervals $B_1 = [1, m - 2]$ ($s_1 = m - 2 = r - 1$) and $B_2 = [-1, -1]$ ($s_2 = 1$). By Lemma 2 below, $w_1 = \frac{r - 1}{r}\cdot\frac{m}{r} = \frac{m(r - 1)}{r^2}$ and $w_2 = \frac{1}{r}\cdot\frac{-1}{-(r)} = \frac{1}{r^2}$. Since $\dim(m - 2, 1) = r - 1$ and $\dim(m - 1) = 1$, we obtain
     $$\lambda_{(m-1,1),(m-2,1)}(Q_1) = \frac{m}{m^r}\cdot\frac{r(m - 1)!}{r - 1}\cdot\frac{m(r - 1)}{r^2} = \frac{m}{r}\,q_0, \qquad \lambda_{(m-1,1),(m-1)}(Q_1) = \frac{m}{m^r}\cdot\frac{r(m - 1)!}{1}\cdot\frac{1}{r^2} = \frac{1}{r}\,q_0.$$
     Hence $\|Q_1\| = \frac{m}{r}\,q_0$.
   - Since $q_2 = \frac{\binom{r}{2}(m - 2)!}{m^r}\,h_m(2, 0) = \frac{r(r - 1)}{2}\frac{(m - 2)!}{m^r}\,m = \frac{r - 1}{2}\frac{m!}{m^r} = \frac{r - 1}{2}\,q_0$ (using $m(m - 1) = m r$):
     - At $k = 1$: $\frac{a_{1,1}\|Q_1\|}{a_{1,0} q_0} = \frac{1}{r / n}\cdot\frac{m}{r} = \frac{nm}{r^2} \le \frac{6 \cdot 5}{4^2} = \frac{15}{8}$ (for all $m \ge 5$, as $\frac{(m+1)m}{(m-1)^2} = (1 + \frac{2}{m-1})(1 + \frac{1}{m-1})$ is decreasing).
     - At $k \ge 2$: $\frac{a_{k,1}\|Q_1\|}{a_{k,2} q_2} = \frac{r - 1}{n(k - 1)}\cdot\frac{2m}{r(r - 1)} = \frac{2m}{nr(k - 1)} \le \frac{2}{r} \le \frac{1}{2} < \frac{15}{8}$ (for all $m \ge 5$).
   - Consequently, if $\|Q_j\| \le C_Q\,q_j$ for all $2 \le j \le \lfloor m/2 \rfloor$ (with $C_Q \ge 1$), then for all $0 \le k \le \lfloor m/2 \rfloor$,
     $$\bigl\|E_k^{(r)}\big|_{[m]_r}\bigr\| \le \sum_{j=0}^k a_{k,j}\|Q_j\| \le \left(C_Q + \frac{15}{8}\right)\sum_{j=0}^k a_{k,j}\,q_j = \left(C_Q + \frac{15}{8}\right) c_1(k).$$
   - By the triangle inequality, for every $\alpha \ge 0$ supported on $\{0, \dots, \lfloor m/2 \rfloor\}$,
     $$\|\Gamma(\alpha)\| \le \sum_{k=0}^{\lfloor m/2 \rfloor} \alpha_k \|\Gamma(e_k)\| \le 3\left(C_Q + \frac{15}{8}\right)\sqrt{\frac{n - 1}{2}}\,C_1(\alpha), \qquad C_1(\alpha) := \sum_{k=0}^{\lfloor m/2 \rfloor} \alpha_k c_1(k).$$

---

### 3.2 Exact Skew-Strip Weight Formula and Constant-in-$t$ Identity

Throughout this subsection we use **1-indexed** partition notation $\mu = (\mu_1, \mu_2, \dots, \mu_L) \vdash m$ (so $\mu_1 = m - b$ is the top row length, $b := m - \mu_1$, and $\bar\mu := (\mu_2, \dots, \mu_L) \vdash b$, with convention $\mu_{L+1} := 0$). A removable row $a \in \{1, \dots, L\}$ satisfies $\mu_a > \mu_{a+1}$, and $\rho_a \subset \mu$ denotes the partition obtained by decreasing $\mu_a$ by $1$.

**Lemma 2 (Exact eigenvalue of $A_t^{(m)}$ on $V_\mu \otimes W_{\rho_a}^*$).**
*For every $m \ge 2$, $0 \le t \le r = m - 1$, $\mu \vdash m$, and removable row $a \in \{1, \dots, L\}$,*
$$\lambda_{\mu, \rho_a}(A_t^{(m)}) = \frac{\binom{r}{t}(m - t)!}{\dim(\rho_a)}\,S_a(t), \qquad S_a(t) := \sum_{\substack{\tau \vdash t \\ \mu/\tau \text{ horiz. strip}}} \dim(\tau)\,w_a(\mu/\tau),$$
*where the non-empty row intervals of the horizontal strip $\mu/\tau$ have contents $B_c = [l_c, r_c] := [\tau_c + 1 - c, \mu_c - c]$ and lengths $s_c := \mu_c - \tau_c$, and*
$$w_a(\mu/\tau) := \begin{cases} \dfrac{s_a}{m - t}\displaystyle\prod_{\substack{c \neq a \\ s_c > 0}} \dfrac{r_a - l_c + 1}{r_a - r_c}, & s_a > 0, \\[10pt] 0, & s_a = 0, \end{cases}$$
*satisfies $w_a(\mu/\tau) \ge 0$ and $\sum_{c:\,s_c > 0} w_c(\mu/\tau) = 1$.*

*Proof.* Write $A_t^{(m)} = \sum_{T \subseteq [r],\,|T|=t} (m - t)!\,P_{H_T}$, where $H_T := S_{[m]\setminus T}$ and $P_{H_T} := \frac{1}{(m - t)!}\sum_{\pi \in H_T} \pi$ is the symmetrizer onto $H_T$-invariants. By Schur's lemma and $S_r$-conjugacy of all $\binom{r}{t}$ subsets $T \subseteq [r]$ of size $t$,
$$\lambda_{\mu, \rho_a}(A_t^{(m)}) = \frac{1}{\dim(\rho_a)}\mathrm{Tr}_{W_{\rho_a}}(A_t^{(m)}) = \frac{\binom{r}{t}(m - t)!}{\dim(\rho_a)}\,\mathrm{Tr}_{W_{\rho_a}}(P_{H_{T_0}}), \qquad T_0 := \{1, \dots, t\}.$$
In Young's orthogonal form on $V_\mu$, basis vectors $|e_U\rangle$ are indexed by standard Young tableaux (SYTs) $U$ of shape $\mu$ filled with $\{1, \dots, m\}$, and an adjacent transposition $s_k = (k, k+1)$ acts on the pair $(U, s_k U)$ by diagonal entry $\frac{1}{d}$ and off-diagonal entry $\sqrt{1 - \frac{1}{d^2}}$, where $d := c_U(k + 1) - c_U(k)$ is the content difference ($\text{col} - \text{row}$); if $k, k+1$ lie in the same row, $s_k|e_U\rangle = +|e_U\rangle$.

Restricting $V_\mu$ to $S_t \times H_{T_0}$, the $H_{T_0}$-invariant subspace splits orthogonally over subshapes $\tau \vdash t$ such that $\mu/\tau$ carries the trivial representation of $H_{T_0}$ — by Pieri's rule, precisely those $\tau \vdash t$ such that $\mu/\tau$ is a horizontal strip (at most one box per column), each with multiplicity $1$ in the skew module $V_{\mu/\tau}$. Hence $V_\mu^{H_{T_0}}$ has an orthonormal basis $\{|e_S\rangle \otimes |u_{\mu/\tau}\rangle\}$, where $S$ runs over all $\dim(\tau)$ SYTs of $\tau$ (filled with $\{1, \dots, t\}$) and $|u_{\mu/\tau}\rangle = \sum_T u_T |e_T\rangle$ is the unique (up to sign) unit vector invariant under $H_{T_0}$ supported on the SYTs $T$ of the horizontal strip $\mu/\tau$ (filled with $\{t + 1, \dots, m\}$).

Note that the row intervals $B_c = [l_c, r_c]$ ($s_c > 0$) are strictly separated: if $c_1 < c_2$ both have $s_{c_i} > 0$, then $\tau_{c_1} \ge \mu_{c_1 + 1} \ge \mu_{c_2}$ implies $l_{c_1} = \tau_{c_1} + 1 - c_1 \ge \mu_{c_2} + 1 - (c_2 - 1) = r_{c_2} + 2$. Thus any two boxes in distinct rows of $\mu/\tau$ have contents differing by at least $2$. For each SYT $T$ of $\mu/\tau$, define
$$W(T) := \prod_{\substack{t + 1 \le i < j \le m \\ \mathrm{row}_T(i) \neq \mathrm{row}_T(j)}} \frac{c_T(j) - c_T(i) + 1}{c_T(j) - c_T(i)} > 0.$$
Every factor is strictly positive since $|c_T(j) - c_T(i)| \ge 2$. Let $s := m - t = \sum_{c:\,s_c>0} s_c$. We verify two claims:
- *Claim (a): $s_k \sqrt{W} = \sqrt{W}$ for every $t + 1 \le k \le m - 1$.* If $k, k+1$ share a row in $T$, they are adjacent in that row and $s_k$ fixes $|e_T\rangle$. Otherwise they lie in different rows and (since $\mu/\tau$ has at most one box per column) different columns, so swapping them produces another valid SYT $s_k T$ of $\mu/\tau$. Let $d := c_T(k + 1) - c_T(k)$ ($|d| \ge 2$). Swapping $k, k+1$ permutes all pairs $\{i, j\} \neq \{k, k+1\}$ preserving order and content differences, and flips $(k, k+1)$ from $\frac{d+1}{d}$ to $\frac{-d+1}{-d} = \frac{d-1}{d}$, so $W(s_k T)/W(T) = \frac{d - 1}{d + 1}$. Therefore
  $$(s_k \sqrt{W})_T = \left(\frac{1}{d} + \sqrt{1 - \frac{1}{d^2}}\sqrt{\frac{d - 1}{d + 1}}\right)\sqrt{W(T)} = \left(\frac{1}{d} + \frac{|d - 1|}{|d|}\right)\sqrt{W(T)} = \sqrt{W(T)}$$
  for both $d \ge 2$ and $d \le -2$.
- *Claim (b): $f(B) := \sum_T W(T) = \frac{s!}{\prod_{c:\,s_c > 0} s_c!}$.* Proceed by induction on $s$. For $s = 1$, there is one SYT with $W = 1$. For $s \ge 2$, partition the SYTs $T$ of $\mu/\tau$ by the row $a$ (with $s_a > 0$) containing the maximum entry $m$, which necessarily occupies the rightmost box $r_a$ of $B_a$. Removing $m$ yields a bijection with SYTs $T'$ of the shrunk strip $B^{(a)}$ obtained by decreasing $s_a$ by $1$ (and deleting $B_a$ if $s_a = 1$). The product of all pairs $(i, m)$ in $W(T)$ telescopes independently of $T'$:
  $$\prod_{\substack{c \neq a \\ s_c > 0}} \prod_{x = l_c}^{r_c} \frac{r_a - x + 1}{r_a - x} = \prod_{\substack{c \neq a \\ s_c > 0}} \frac{r_a - l_c + 1}{r_a - r_c}.$$
  By the inductive hypothesis, $\sum_{T'} W(T') = \frac{(s - 1)!}{(s_a - 1)!\prod_{c \neq a} s_c!} = \frac{s_a}{s}\cdot\frac{s!}{\prod_c s_c!}$. Hence
  $$f(B) = \frac{s!}{\prod_c s_c!}\cdot\frac{1}{s}\sum_{a:\,s_a > 0} s_a \prod_{\substack{c \neq a \\ s_c > 0}} \frac{r_a - l_c + 1}{r_a - r_c}.$$
  Consider the rational function $\Phi(z) := \prod_{c:\,s_c > 0} \frac{z - l_c + 1}{z - r_c} = \prod_{c:\,s_c > 0} \bigl(1 + \frac{s_c}{z - r_c}\bigr)$. Its finite poles are simple at the distinct points $r_a$ with residues $\mathrm{Res}_{z=r_a}\Phi(z) = s_a \prod_{c \neq a} \frac{r_a - l_c + 1}{r_a - r_c}$, and as $z \to \infty$, $\Phi(z) = 1 + \frac{\sum_c s_c}{z} + O(z^{-2}) = 1 + \frac{s}{z} + O(z^{-2})$. By partial fractions, $\sum_{a:\,s_a>0} \mathrm{Res}_{z=r_a}\Phi(z) = s$. This proves Claim (b) and simultaneously proves $\sum_{c:\,s_c>0} w_c(\mu/\tau) = 1$.

By Claims (a)–(b), $u_T = \sqrt{W(T) / f(B)}$, so the squared weight of all SYTs $T$ placing $m$ in row $a$ equals $w_a(\mu/\tau) \ge 0$ (and is $0$ if $s_a = 0$). Since the projection onto $W_{\rho_a}$ retains precisely those basis tableaux $|e_S \otimes e_T\rangle$ with $m$ in row $a$, summing over all $\dim(\tau)$ prefix SYTs $S$ gives $\mathrm{Tr}_{W_{\rho_a}}(P_{H_{T_0}}) = S_a(t)$. $\square$

*(Remark: for every pair $c \neq a$ with $s_c, s_a > 0$, both $r_a - l_c + 1$ and $r_a - r_c$ share the sign of $c - a$, confirming directly that $w_a(\mu/\tau) > 0$.)*

**Lemma 3 (Exact Pieri rule and constant-in-$t$ identity for $S_a(t)$).**
*Let $\mu = (m - b, \bar\mu) \vdash m$ with $1 \le b \le m/2$ and $\bar\mu = (\mu_2, \dots, \mu_L) \vdash b$. Then:*
1. *For all $b \le t \le m - \mu_2$, $\sum_{\tau \vdash t,\,\mu/\tau \text{ horiz. strip}} \dim(\tau) = \binom{t}{b}\dim(\bar\mu)$, and hence $S_1(t) \le \binom{t}{b}\dim(\bar\mu)$.*
2. *For every removable row $a \ge 2$ and every $b \le t \le m - \mu_2 - 1$ (and trivially at $t = b$),*
   $$(m - t)\,S_a(t) = (m - b)\binom{t}{b}\dim(\bar\mu)\,w_a(\mu/\bar\mu).$$

*Proof.*
1. By definition, $\mu/\tau$ is a horizontal strip iff $\mu_1 \ge \tau_1 \ge \mu_2 \ge \tau_2 \ge \cdots$. The chain $\tau_1 \ge \mu_2 \ge \tau_2 \ge \cdots$ says precisely that $\tau/\bar\mu$ is a horizontal strip of size $t - b$. For any such $\tau \vdash t$, $\tau_1 \le (t - b) + \mu_2 \le m - b = \mu_1$ whenever $t \le m - \mu_2$, so the upper constraint $\tau_1 \le \mu_1$ is vacuous. By Pieri's rule, $\mathrm{Ind}_{S_{t-b} \times S_b}^{S_t}(\mathrm{triv}_{t-b} \boxtimes V_{\bar\mu}) \cong \bigoplus_{\tau \vdash t,\,\tau/\bar\mu\text{ hs}} V_\tau$; taking dimensions gives $\sum_\tau \dim(\tau) = \binom{t}{b}\dim(\bar\mu)$. Since $0 \le w_1(\mu/\tau) \le 1$, $S_1(t) \le \binom{t}{b}\dim(\bar\mu)$.
2. At $t = b$, $\tau = \bar\mu$ is the unique subshape with $\mu/\tau$ a horizontal strip, so the identity is tautological. Now let $b - 1 \le t \le m - \mu_2 - 1$ (note $b - 1 \le m - \mu_2 - 1$ since $\mu_2 \le b \le m/2$), and set $T_0 = \{1, \dots, t\}$, $H_{T_0} = S_{\{t+1, \dots, m\}}$, and $K_{T_0} = S_{\{t+1, \dots, m-1\}} \subset S_{m-1}$. Decomposing $H_{T_0}$ into left cosets of $K_{T_0}$ gives $H_{T_0} = K_{T_0} \sqcup \bigsqcup_{p=t+1}^{m-1} (p, m) K_{T_0}$, hence
   $$(m - t)\,P_{H_{T_0}} = \Bigl(1 + \sum_{p=t+1}^{m-1}(p, m)\Bigr) P_{K_{T_0}} = \Bigl(1 + J_m - \sum_{i=1}^t (i, m)\Bigr) P_{K_{T_0}},$$
   where $J_m := \sum_{i=1}^{m-1}(i, m)$ is the $m$-th Jucys–Murphy element, which acts on $W_{\rho_a} \subset V_\mu$ as the scalar $c_a := \mu_a - a$ (the content of the box $\mu/\rho_a$). Taking $\mathrm{Tr}_{W_{\rho_a}}$ (noting $K_{T_0} \subset S_{m-1}$ preserves $W_{\rho_a}$) and conjugating each $i \in \{1, \dots, t\}$ to $1$ within $S_{m-1}$ (conjugating by the transposition $(1, i) \in S_t \subset S_{m-1}$, which preserves $W_{\rho_a}$ and commutes with $P_{K_{T_0}}$) yields
   $$(m - t)\,S_a(t) = (1 + c_a)\,\mathrm{Tr}_{W_{\rho_a}}(P_{K_{T_0}}) - t\,\mathrm{Tr}_{W_{\rho_a}}\bigl((1, m)\,P_{K_{T_0}}\bigr)$$
   (when $t = 0$, the second term is $0$). For $t \ge 1$, the transposition $(1, m)$ commutes with $S_{\{2, \dots, m-1\}} \cong S_{m-2}$. Since $W_{\rho_a}|_{S_{\{2, \dots, m-1\}}} \cong \bigoplus_{\sigma \subset \rho_a} U_\sigma$ is multiplicity-free, Schur's lemma implies that $P_{W_{\rho_a}}(1, m) P_{W_{\rho_a}}$ acts as a scalar $\alpha_{a,\sigma}$ (independent of $t$) on each $U_\sigma$. Because $K_{T_0} \subset S_{\{2, \dots, m-1\}}$ preserves each $U_\sigma$,
   $$\mathrm{Tr}_{W_{\rho_a}}\bigl((1, m)\,P_{K_{T_0}}\bigr) = \sum_{\sigma \subset \rho_a} \alpha_{a,\sigma}\,\mathrm{Tr}_{U_\sigma}(P_{K_{T_0}}).$$
   Since $a \ge 2$, $\rho_a = (m - b, \bar\rho_a)$ satisfies $(\rho_a)_1 = m - b$, $|\bar\rho_a| = b - 1$, and $(\bar\rho_a)_1 \le \mu_2$. Removing one box from row $d$ of $\rho_a$ gives $\sigma \subset \rho_a$ with either:
   - $d = 1$: $\sigma_1 = m - b - 1$, $|\bar\sigma| = b - 1$, $\sigma_2 \le \mu_2$; or
   - $d \ge 2$ (possible only if $b \ge 2$): $\sigma_1 = m - b$, $|\bar\sigma| = b - 2$, $\sigma_2 \le \mu_2$.

   Because $t \le m - \mu_2 - 1$, we have:
   - for $\rho_a$ ($S_{m-1} \supset S_t \times K_{T_0}$): any $\eta \vdash t$ with $\eta/\bar\rho_a$ a horizontal strip has $\eta_1 \le (t - (b - 1)) + (\bar\rho_a)_1 \le t - b + 1 + \mu_2 \le m - b = (\rho_a)_1$, so $\mathrm{Tr}_{W_{\rho_a}}(P_{K_{T_0}}) = \binom{t}{b-1}\dim(\bar\rho_a)$;
   - for $\sigma$ with $d = 1$ ($S_{m-2} \supset S_{t-1} \times K_{T_0}$): any $\eta \vdash t - 1$ with $\eta/\bar\sigma$ a horizontal strip has $\eta_1 \le (t - 1) - (b - 1) + \sigma_2 \le t - b + \mu_2 \le m - b - 1 = \sigma_1$, so $t\,\mathrm{Tr}_{U_\sigma}(P_{K_{T_0}}) = t\binom{t-1}{b-1}\dim(\bar\sigma) = b\binom{t}{b}\dim(\bar\sigma)$;
   - for $\sigma$ with $d \ge 2$ ($S_{m-2} \supset S_{t-1} \times K_{T_0}$): any $\eta \vdash t - 1$ with $\eta/\bar\sigma$ a horizontal strip has $\eta_1 \le (t - 1) - (b - 2) + \sigma_2 \le t - b + 1 + \mu_2 \le m - b = \sigma_1$, so $t\,\mathrm{Tr}_{U_\sigma}(P_{K_{T_0}}) = t\binom{t-1}{b-2}\dim(\bar\sigma) = (b - 1)\binom{t}{b-1}\dim(\bar\sigma)$.

   (In the boundary case $t = 0, b = 1$, both sides give $A\binom{0}{1} + B\binom{0}{0}$ with empty $d \ge 2$ sum, i.e., $B = 0$.) Thus there exist constants $A, B$ independent of $t$ such that $(m - t)\,S_a(t) = A\binom{t}{b} + B\binom{t}{b-1}$ for all $b - 1 \le t \le m - \mu_2 - 1$. Evaluating at $t = b - 1$ (where $S_a(b - 1) = 0$ since any $\tau$ with $\mu/\tau$ a horizontal strip satisfies $|\tau| \ge \mu_2 + \cdots + \mu_L = b$) yields $B = 0$. Evaluating at $t = b$ yields $A = (m - b)\dim(\bar\mu)\,w_a(\mu/\bar\mu)$. $\square$

---

### 3.3 Elementary Contraction of $R(m, k, d)$ and Proof of $\|Q_j\| \le 8\,q_j$

**Lemma 4 (Contraction of $R(m, k, d)$).**
*For all integers $m \ge 12$, $d \ge 0$, and $k \ge 1$ with $k + d \le m/2$ and $(k, d) \neq (1, 0)$,*
$$R(m, k, d) \le \frac{7}{8} \quad (k \ge 2), \qquad R(m, 1, d) \le \frac{12}{11} \quad (d \ge 1).$$
*Consequently, for all $1 \le b \le j \le m/2$ with $j \ge 2$, $\prod_{i=0}^{b-1} R(m, j - i, i) \le \frac{12}{11}\bigl(\frac{7}{8}\bigr)^{b-1}$; and for all $b \ge 1$ and $0 \le k \le m/2 - b$, $\frac{h_m(k, b + 1)}{h_m(k, b)} \le 2$.*

*Proof.*
- **$k = 1, d \ge 1$:** $R(m, 1, d) = \frac{m}{(m - d) d}$. On $[1, m/2 - 1]$, the concave quadratic $(m - d) d$ achieves its minimum at $d = 1$, giving $R(m, 1, d) \le \frac{m}{m - 1} \le \frac{12}{11}$.
- **$k = 2, d \ge 0$:** Here $h_m(2, d) = d^2 + d + m$ and $h_m(1, d + 1) = d + 1$. Set $L := m - d \ge m/2 \ge 6$. Then
  $$7 L(d^2 + 2d + L) - 16(d + L)(d + 1) = (7L - 16) d^2 - (2L + 16) d + L(7L - 16).$$
  Since $7L - 16 \ge 26 > 0$ and $\sqrt{L} \ge 2$, AM–GM gives $(7L - 16) d^2 + L(7L - 16) \ge 2\sqrt{L}(7L - 16) d \ge (28L - 64) d \ge (2L + 16) d$ (as $26L \ge 80$ for $L \ge 4$). Hence $R(m, 2, d) = \frac{2m(d + 1)}{(m - d)(d^2 + d + m)} \le \frac{7}{8}$.
- **$k \ge 3, d \ge 0$:** Combining Lemma 1(4)–(5) yields
  $$R(m, k, d) \le \psi_d(k) := \frac{k}{m - d}\!\left(1 + \frac{m - d - k + 1}{2k - 2 + d}\right).$$
  Put $L := m - d$ and $u := k - 1 + d/2 > 0$. Expanding in $u$ gives
  $$\psi_d(k) = \frac{1}{2L}\!\left(u + 1 - \frac{d}{2}\right)\!\left(1 + \frac{L + d/2}{u}\right) = \frac{1}{2L}\!\left(u + L + 1 + \frac{(1 - d/2)(L + d/2)}{u}\right).$$
  - If $d \ge 2$: then $1 - d/2 \le 0$, so $\psi_d(k) \le \frac{u + L + 1}{2L} = \frac{1}{2} + \frac{k + d/2}{2(m - d)} \le \frac{1}{2} + \frac{m/2 - d/2}{2(m - d)} = \frac{3}{4} < \frac{7}{8}$.
  - If $d \in \{0, 1\}$: then $(1 - d/2)(L + d/2) > 0$, so $\psi_d$ is strictly convex in $k$ on $[3, m/2 - d]$ and attains its maximum at one of the two endpoints:
    - For $d = 0$: $\psi_0(3) = \frac{3(m + 2)}{4m} \le \frac{7}{8}$ (for $m \ge 12$), and $\psi_0(m/2) = \frac{1}{2}\bigl(1 + \frac{m/2 + 1}{m - 2}\bigr) = \frac{3}{4} + \frac{1}{m - 2} \le \frac{17}{20} < \frac{7}{8}$.
    - For $d = 1$: $\psi_1(3) = \frac{3(m + 2)}{5(m - 1)} \le \frac{42}{55} < \frac{7}{8}$ (for $m \ge 12$), and $\psi_1(m/2 - 1) = \frac{m/2 - 1}{m - 1}\bigl(1 + \frac{m/2 + 1}{m - 3}\bigr) = \frac{(m - 2)(3m - 4)}{4(m - 1)(m - 3)} = \frac{3}{4} + \frac{2m - 1}{4(m - 1)(m - 3)} \le \frac{3}{4} + \frac{23}{396} < \frac{7}{8}$ (since $\frac{2m - 1}{(m - 1)(m - 3)}$ decreases for $m \ge 4$).
- **Product bound:** As $i$ runs through $0, \dots, b - 1$, $k = j - i$ takes distinct positive values with $k + i = j \le m/2$. At most one index has $k = 1$ (namely $i = j - 1 \ge 1$, contributing $\le \frac{12}{11}$), and the remaining $b - 1$ (or all $b$) indices have $k \ge 2$ (each contributing $\le \frac{7}{8}$). Hence $\prod_{i=0}^{b-1} R(m, j - i, i) \le \frac{12}{11}\bigl(\frac{7}{8}\bigr)^{b-1}$.
- **Difference ratio:** For $k = 0$, $\frac{h_m(0, b+1)}{h_m(0, b)} = 1 \le 2$. For $k = 1$, $\frac{b + 1}{b} \le 2$. For $k \ge 2$, Lemma 1(3) gives $\frac{h_m(k, b+1)}{h_m(k, b)} = 1 + \frac{k\,h_m(k - 1, b + 1)}{h_m(k, b)} = 1 + \frac{m - b}{m} R(m, k, b) \le 1 + \frac{7}{8} < 2$. $\square$

**Lemma 5 (Uniform bound on $\|Q_j\| / q_j$).**
*For every $m \ge 12$ and every $2 \le j \le \lfloor m/2 \rfloor$,*
$$\|Q_j\| \le C_Q\,q_j, \qquad C_Q := \frac{352947}{45056} = \frac{24}{11}\cdot\frac{7^6}{8^5} \approx 7.83352 < 8.$$
*For $4 \le m \le 11$ and $2 \le j \le \lfloor m/2 \rfloor$, $\|Q_j\| \le \frac{8}{3}\,q_j$.*

*Proof.* Assume $m \ge 12$, fix $2 \le j \le \lfloor m/2 \rfloor$, $\mu \vdash m$, and removable row $a \in \{1, \dots, L\}$, and let $b := m - \mu_1$. If $b = 0$, $\lambda_{(m),(r)}(Q_j) = q_j$. If $b > j$, then for every $t \le j$ there is no horizontal strip subshape $\tau \vdash t$ of $\mu$ (since $|\tau| \ge b$), so $\lambda_{\mu,\rho_a}(Q_j) = 0$. Assume now $1 \le b \le j \le m/2$, and write $\mu = (m - b, \bar\mu)$ with $\bar\mu = (\mu_2, \dots, \mu_L) \vdash b$.

Notice that if $b \le m/2 - 1$, then every $t \in [b, j]$ satisfies $t \le m/2 \le m - b - 1 \le m - \mu_2 - 1$; if $b = m/2$, then $j = b$ and $t = b$ is the sole surviving term. Hence Lemma 3 applies to every $t \in [b, j]$. Using Lemma 2, $\binom{r-t}{j-t}\binom{r}{t}\binom{t}{b} = \binom{r}{j}\binom{j}{b}\binom{j-b}{t-b}$, and setting $u := t - b$:

- **Case $a = 1$ (top row removed, requiring $\mu_1 > \mu_2$, i.e., $\mu_2 \le m - b - 1$):**
  By Lemma 2 ($\sum_{c:\,s_c>0} w_c(\mu/\tau) = 1$) and Lemma 3(1), $\sum_{a\text{ removable}} S_a(t) = \binom{t}{b}\dim(\bar\mu)$ for every $b \le t \le j$ (since $t \le m - \mu_2$). Substituting this exact sum into the alternating expansion of $Q_j$ and applying Lemma 1(2) ($d = b$) yields the exact trace identity
  $$\sum_{a\text{ removable}} \dim(\rho_a)\,\lambda_{\mu,\rho_a}(Q_j) = \frac{\binom{r}{j}\binom{j}{b}}{m^r}\dim(\bar\mu)\sum_{t=b}^j (-1)^{j-t}\binom{j-b}{t-b} m^t (m - t)! = \binom{j}{b} m^b \dim(\bar\mu)\,q_j\,\frac{h_m(j - b, b)}{h_m(j, 0)}.$$
  Since $Q_j \succeq 0$ implies $\dim(\rho_a)\,\lambda_{\mu,\rho_a}(Q_j) \ge 0$ for every removable row $a \ge 2$, dropping the $a \ge 2$ terms and dividing by $\dim(\rho_1)\,q_j$ gives
  $$\frac{\lambda_{\mu,\rho_1}(Q_j)}{q_j} \le \binom{j}{b} m^b \frac{\dim(\bar\mu)}{\dim(\rho_1)}\,\frac{h_m(j - b, b)}{h_m(j, 0)} = \left[\binom{m}{b}\frac{\dim(\bar\mu)}{\dim(\rho_1)}\right]\prod_{i=0}^{b-1} R(m, j - i, i).$$
  By the hook-length formula on $\rho_1 = (m - b - 1, \bar\mu)$, all hook lengths strictly inside $\bar\mu$ cancel with $\dim(\bar\mu)$, leaving
  $$\binom{m}{b}\frac{\dim(\bar\mu)}{\dim(\rho_1)} = \frac{m}{m - b}\prod_{c=1}^{\mu_2}\left(1 + \frac{\bar\mu'_c}{m - b - c}\right),$$
  where $\bar\mu'_c$ is the length of column $c$ of $\bar\mu$. Moving a corner box of $\bar\mu$ from a column $c_1$ of height $h \ge 2$ to the end of row $2$ (column $c_2 = \mu_2 + 1 > c_1$) whenever $m - b - c_2 \ge 1$ strictly increases the product, since writing $A := m - b - c_1 > B := m - b - c_2 \ge 1$,
  $$\left(1 + \frac{h - 1}{A}\right)\!\left(1 + \frac{1}{B}\right) = 1 + \frac{h - 1}{A} + \frac{1}{B} + \frac{h - 1}{AB} > 1 + \frac{h}{A}.$$
  - If $b < m/2$, this terminates at $\bar\mu = (b)$, giving $\frac{m}{m - b}\prod_{c=1}^b \frac{m - b - c + 1}{m - b - c} = \frac{m}{m - 2b} = 1 + \frac{2b}{m - 2b} \le 2b + 1 < 2(b + 1)$.
  - If $b = m/2$ (with $\mu_2 \le b - 1$), this terminates at $\bar\mu = (b - 1, 1)$, giving $2\bigl(1 + \frac{2}{b - 1}\bigr)\prod_{c=2}^{b-1}\frac{b - c + 1}{b - c} = 2\cdot\frac{b + 1}{b - 1}\cdot(b - 1) = 2(b + 1)$.

  In both cases, Lemma 4 yields
  $$\frac{\lambda_{\mu,\rho_1}(Q_j)}{q_j} \le 2(b + 1)\cdot\frac{12}{11}\left(\frac{7}{8}\right)^{b - 1} = \frac{24}{11}(b + 1)\left(\frac{7}{8}\right)^{b - 1}.$$

- **Case $a \ge 2$ (row $a$ removed, $\mu_a > \mu_{a+1}$):**
  Substituting Lemma 3(2) and applying Lemma 1(2) with $d = b + 1$ yields the exact identity
  $$\frac{\lambda_{\mu,\rho_a}(Q_j)}{q_j} = \left[\binom{m}{b}\frac{\dim(\bar\mu)}{\dim(\mu)}\right]\!\left[\frac{\dim(\mu)}{\dim(\rho_a)}\,w_a(\mu/\bar\mu)\right]\!\frac{m - b}{m - j}\,\frac{h_m(j - b, b + 1)}{h_m(j - b, b)}\prod_{i=0}^{b-1} R(m, j - i, i).$$
  1. By the hook-length formula on $\mu = (m - b, \bar\mu)$, $\binom{m}{b}\frac{\dim(\bar\mu)}{\dim(\mu)} = \prod_{c=1}^{\mu_2}\bigl(1 + \frac{\bar\mu'_c}{m - b - c + 1}\bigr)$. Since $m - b - c + 1 \ge m - 2b + 1 \ge 1$ for all $c \le b$, the same box-moving inequality flattens $\bar\mu$ to $(b)$, giving $\prod_{c=1}^b \frac{m - b - c + 2}{m - b - c + 1} = \frac{m - b + 1}{m - 2b + 1} = 1 + \frac{b}{m - 2b + 1} \le b + 1$.
  2. By the Frobenius–Young dimension formula $\dim(\mu) = \frac{m!}{\prod_{c=1}^L (r_c + L)!}\prod_{1 \le c < d \le L}(r_c - r_d)$ (where $r_c := \mu_c - c$ and we set $r_{L+1} := -L - 1$), decreasing $\mu_a$ by $1$ yields $\frac{\dim(\mu)}{\dim(\rho_a)} = \frac{m}{r_a + L}\prod_{c \neq a}\frac{r_a - r_c}{r_a - r_c - 1}$. Note that for $\tau = \bar\mu$, every row $c \in \{1, \dots, L\}$ has $l_c = \mu_{c+1} + 1 - c = r_{c+1} + 2$ and $s_c = \mu_c - \mu_{c+1}$; in particular $s_a \ge 1$, and any row $c$ with $s_c = 0$ satisfies $r_a - l_c + 1 = r_a - r_c$ (contributing factor $1$ in $w_a$). Multiplying $\frac{\dim(\mu)}{\dim(\rho_a)}$ by $w_a(\mu/\bar\mu)$ cancels every $(r_a - r_c)$:
     $$\frac{\dim(\mu)}{\dim(\rho_a)}\,w_a(\mu/\bar\mu) = \frac{m\,s_a}{(m - b)(r_a + L)}\prod_{c=a+1}^L \frac{r_a - r_{c+1} - 1}{r_a - r_c - 1}\prod_{c=1}^{a-1}\frac{(\mu_{c+1} - \mu_a) + (a - c)}{(\mu_c - \mu_a) + (a - c) + 1}$$
     (where the second product negated numerator and denominator: $l_c - 1 - r_a = (\mu_{c+1} - \mu_a) + (a - c)$ and $r_c + 1 - r_a = (\mu_c - \mu_a) + (a - c) + 1$). The first product telescopes identically to $\frac{r_a - r_{L+1} - 1}{r_a - r_{a+1} - 1} = \frac{r_a + L}{s_a}$ (and if $a = L$, the empty product is $1$ while $s_L = \mu_L = r_L + L$). In the second product, every factor lies in $(0, 1]$ (since $\mu_c \ge \mu_{c+1} \ge \mu_a$ and $a - c \ge 1$), and the factor $c = a - 1$ equals $\frac{1}{\mu_{a-1} - \mu_a + 2} \le \frac{1}{2}$. Therefore $\frac{\dim(\mu)}{\dim(\rho_a)}\,w_a(\mu/\bar\mu) \le \frac{m}{2(m - b)}$.
  3. Combining $\frac{m}{2(m - b)}\cdot\frac{m - b}{m - j} = \frac{m}{2(m - j)} \le 1$ (since $j \le m/2$) with Lemma 4 ($\frac{h_m(j-b, b+1)}{h_m(j-b, b)} \le 2$ and $\prod R \le \frac{12}{11}(\frac{7}{8})^{b-1}$) again gives
     $$\frac{\lambda_{\mu,\rho_a}(Q_j)}{q_j} \le \frac{24}{11}(b + 1)\left(\frac{7}{8}\right)^{b - 1}.$$

Finally, set $u_b := (b + 1)(\frac{7}{8})^{b - 1}$. Since $\frac{u_{b+1}}{u_b} = \frac{7(b + 2)}{8(b + 1)} \ge 1 \iff b \le 6$, the maximum over all $b \ge 1$ is attained at $b = 6, 7$, giving $u_6 = u_7 = 7^6 / 8^5$, and therefore $\lambda_{\mu,\rho_a}(Q_j) / q_j \le \frac{24}{11}\cdot\frac{7^6}{8^5} = \frac{352947}{45056} < 8$. The base cases $4 \le m \le 11$ are checked exhaustively by exact rational arithmetic in [verify.py](verify.py) (maxima `8/3, 5/3, 9/4, 49/32, 6/5, 513/448, 185/168, 341/320`, all $\le \frac{8}{3}$). $\square$

---

## 4. Lower Bound: $\|\Delta_1 \circ \Gamma(\alpha)\| \ge c_n\sqrt{\frac{(n-1)(n-2)}{2n}}\,C_1(\alpha)$

Let $v_1 := \frac{1}{\sqrt{n!}}\mathbf{1}_{D_0}$ ($\|v_1\|_2 = 1$). Restrict $\Delta_1 \circ \Gamma(\alpha)$ to the $\binom{n - 1}{2}$ pairwise row-disjoint blocks $G_{a,b}(\alpha)$ with $2 \le a < b \le n$ (each having $n!$ rows). Fix such a block $\{a, b\}$ and a row $x \in D_1$ with $x_a = x_b$; then $1 \in R := [n] \setminus \{a, b\}$ ($|R| = r = n - 2$), and by $S_n$-symmetry the row sum of $\Delta_1 \circ G_{a,b}(e_k)$ is independent of $x$:
$$d_1''(k) := \sum_{y \in D_0:\,y_1 \neq x_1} G_{a,b}(e_k)[x, y] = \frac{1}{\sqrt{n}}\!\left[2\bigl(c_1(k) - c_{2,\mathrm{mix}}(k)\bigr) - \frac{1}{n}\bigl(m_0(k) - c_{1,\mathrm{in}}(k)\bigr)\right],$$
where for a fixed $y \in S_n$ and $R = \{3, \dots, n\}$:
- $m_0(k) := \sum_{u \in S_n} E_k^{(r)}[u|_R, y|_R] = \frac{1}{n^r}\binom{r}{k}(n - k)!\,h_n(k, 0)$;
- $c_1(k) := \sum_{u \in S_n:\,u_1 = y_1} E_k^{(r)}[u|_R, y|_R] = \frac{1}{n^r}\binom{r}{k}(n - 1 - k)!\,h_n(k, 1)$ (here $u_1 = y_1$ fixes a coordinate outside $R$);
- $c_{1,\mathrm{in}}(k) := \sum_{u \in S_n:\,u_3 = y_3} E_k^{(r)}[u|_R, y|_R]$ (fixing coordinate $3 \in R$); splitting $U \subseteq R$ by whether $3 \in U$ (where $E_0[y_3, y_3] = \frac{1}{n}$ and $E_1[y_3, y_3] = \frac{n - 1}{n}$) and applying Lemma 1(2) with $(m, d) = (n, 1)$ on the remaining $n - 1$ symbols gives
  $$c_{1,\mathrm{in}}(k) = \frac{1}{n^r}\!\left[\binom{r - 1}{k}(n - 1 - k)!\,h_n(k, 1) + (n - 1)\binom{r - 1}{k - 1}(n - k)!\,h_n(k - 1, 1)\right];$$
- $c_{2,\mathrm{mix}}(k) := \sum_{u \in S_n:\,u_1 = y_1,\,u_3 = y_3} E_k^{(r)}[u|_R, y|_R]$ (fixing one coordinate outside $R$ and one inside $R$); by the identical split with $(m, d) = (n, 2)$ on the remaining $n - 2$ symbols,
  $$c_{2,\mathrm{mix}}(k) = \frac{1}{n^r}\!\left[\binom{r - 1}{k}(n - 2 - k)!\,h_n(k, 2) + (n - 1)\binom{r - 1}{k - 1}(n - 1 - k)!\,h_n(k - 1, 2)\right].$$
(In both formulas, $\binom{r-1}{-1} := 0$ at $k = 0$.) Note that $\mathbf{1}[x_a \in \{y_a, y_b\}] = \mathbf{1}[u_a = y_a] + \mathbf{1}[u_a = y_b]$ contributes $2(c_1(k) - c_{2,\mathrm{mix}}(k))$ after removing $y_1 = x_1$, and $-\frac{1}{n}$ contributes $-\frac{1}{n}(m_0(k) - c_{1,\mathrm{in}}(k))$.

**Lemma 6 (Uniform $O(1)$ lower bound on $\sqrt{n}\,d_1''(k) / c_1(k)$).**
*For all integers $n \ge 12$ and $0 \le k \le \lfloor (n - 1)/2 \rfloor$,*
$$\frac{\sqrt{n}\,d_1''(k)}{c_1(k)} \ge c_n := \begin{cases} \dfrac{1}{4}, & n \ge 26, \\[6pt] \dfrac{213}{1000}, & 13 \le n \le 25, \\[6pt] \dfrac{137}{1000}, & n = 12. \end{cases}$$

*Proof.* Note $c_1(k) > 0$ for all $0 \le k \le r$ since $h_n(k, 1) > 0$.
- **$k = 0$:** $\frac{m_0(0)}{n c_1(0)} = 1$, $\frac{c_{1,\mathrm{in}}(0)}{n c_1(0)} = \frac{1}{n}$, $\frac{c_{2,\mathrm{mix}}(0)}{c_1(0)} = \frac{1}{n - 1}$, so $\frac{\sqrt{n}\,d_1''(0)}{c_1(0)} = 1 - \frac{2}{n - 1} + \frac{1}{n} \ge \frac{1}{2}$ for all $n \ge 4$.
- **$k = 1$:** Using $h_n(1, 0) = 0, h_n(1, 1) = 1, h_n(1, 2) = 2$, we get $\frac{m_0(1)}{n c_1(1)} = 0$, $\frac{c_{1,\mathrm{in}}(1)}{n c_1(1)} = \frac{r - 1 + (n - 1)^2}{nr} = \frac{n + 1}{n}$, and $\frac{c_{2,\mathrm{mix}}(1)}{c_1(1)} = \frac{2(r - 1)}{r^2} + \frac{n - 1}{r} = 1 + \frac{3n - 8}{(n - 2)^2}$. Thus $\frac{\sqrt{n}\,d_1''(1)}{c_1(1)} = 1 + \frac{1}{n} - \frac{6n - 16}{(n - 2)^2} \ge \frac{1}{2}$ for all $n \ge 12$: at $n = 12$ this equals $\frac{157}{300} > \frac{1}{2}$, and for all $n \ge 13$ we have $\frac{6n - 16}{(n - 2)^2} = \frac{6}{n - 2} - \frac{4}{(n - 2)^2} < \frac{6}{n - 2} \le \frac{6}{11}$ while $\frac{1}{n} > 0$, and in fact $\frac{6}{n - 2} \le \frac{1}{2}$ for all $n \ge 14$ (with $n = 13$ giving $1 + \frac{1}{13} - \frac{62}{121} = \frac{888}{1573} > \frac{1}{2}$).
- **$2 \le k \le \lfloor (n - 1)/2 \rfloor$, $n \ge 26$:** Set $x := \frac{h_n(k - 1, 1)}{h_n(k, 1)} \ge 0$. From Lemma 1(3) and Lemma 1(5) (applied with $m_{\text{lem}} = n, d = 1$), we have:
  $$\frac{h_n(k, 0)}{h_n(k, 1)} = 1 - kx, \qquad \frac{k\,h_n(k - 1, 2)}{h_n(k, 1)} = \frac{k}{n}\bigl(1 + (n - k)x\bigr), \qquad \frac{h_n(k, 2)}{h_n(k, 1)} = 1 + \frac{k\,h_n(k - 1, 2)}{h_n(k, 1)}.$$
  Dividing each term of $\sqrt{n}\,d_1''(k)$ by $c_1(k)$:
  - $\frac{m_0(k)}{n c_1(k)} = \frac{n - k}{n}(1 - kx) = \frac{n - k}{n} - \frac{1}{n}\cdot k(n - k)x$,
  - $\frac{c_{1,\mathrm{in}}(k)}{n c_1(k)} = \frac{r - k}{nr} + \frac{n - 1}{nr}\cdot k(n - k)x$,
  - $\frac{c_{2,\mathrm{mix}}(k)}{c_1(k)} = \frac{r - k}{r(n - 1 - k)}\!\left(1 + \frac{k}{n} + \frac{k(n - k)x}{n}\right) + \frac{n - 1}{nr}\bigl(k + k(n - k)x\bigr)$.

  Collecting terms in $\frac{\sqrt{n}\,d_1''(k)}{c_1(k)} = 2\bigl(1 - \frac{c_{2,\mathrm{mix}}(k)}{c_1(k)}\bigr) - \frac{m_0(k)}{n c_1(k)} + \frac{c_{1,\mathrm{in}}(k)}{n c_1(k)}$ gives $F + X\cdot k(n - k)x$, where:
  $$X = \frac{1}{n} + \frac{n - 1}{nr} - \frac{2(n - 1)}{nr} - \frac{2(r - k)}{nr(n - 1 - k)} = -\frac{1}{nr} - \frac{2(r - k)}{nr(n - 1 - k)} \ge -\frac{3}{nr}$$
  (using $r = n - 2$ and $0 < r - k < n - 1 - k$). By Lemma 1(4), $h_n(k, 1) \ge (2k - 1) h_n(k - 1, 1)$, so $kx \le \frac{k}{2k - 1} \le \frac{2}{3}$ (for $k \ge 2$), hence $0 \le k(n - k)x \le \frac{2}{3} n$ and $X\cdot k(n - k)x \ge -\frac{2}{r}$. Meanwhile,
  $$F = 2 - \frac{n - k}{n} + \frac{r - k}{nr} - \frac{2(r - k)}{r(n - 1 - k)} - \frac{2(n - 1)k}{nr} - \frac{2(r - k)k}{nr(n - 1 - k)}.$$
  Dropping $\frac{r - k}{nr} > 0$, using $\frac{r - k}{n - 1 - k} < 1$, writing $\frac{2(n - 1)k}{nr} = \frac{2k}{n} + \frac{2k}{nr}$, and using $k \le n/2$ yields
  $$F \ge 1 - \frac{k}{n} - \frac{2}{r} - \frac{2k}{nr} - \frac{2k}{nr} = 1 - \frac{k}{n} - \frac{2 + 4k/n}{r} \ge 1 - \frac{k}{n} - \frac{4}{r}.$$
  Adding the two bounds gives $\frac{\sqrt{n}\,d_1''(k)}{c_1(k)} \ge 1 - \frac{k}{n} - \frac{6}{n - 2} \ge \frac{1}{2} - \frac{6}{n - 2} \ge \frac{1}{4}$ for all $n \ge 26$.
- **$12 \le n \le 25$, $2 \le k \le \lfloor (n - 1)/2 \rfloor$:** Exact rational computation in [verify.py](verify.py) verifies $\min_{k} \frac{\sqrt{n}\,d_1''(k)}{c_1(k)} = \frac{239}{996} \approx 0.23996 > \frac{137}{1000}$ at $n = 12$ (attained at $k = 5$; $\frac{137}{1000}$ is kept as a conservative rational bound) and $\ge \frac{213}{1000}$ for $13 \le n \le 25$ (attained at $n = 13, k = 6$, $\approx 0.21332$). $\square$

---

## 5. Proof of Theorem 1

Let $n \ge 12$ and let $\alpha \ge 0$ be supported on $\{0, \dots, \lfloor m/2 \rfloor\}$ (if $\alpha = 0$ there is nothing to prove, so assume $C_1(\alpha) > 0$). By Lemma 6, $\sum_{k=0}^{\lfloor m/2 \rfloor} \alpha_k d_1''(k) \ge \frac{c_n}{\sqrt{n}}\,C_1(\alpha) > 0$. Since the $\binom{n - 1}{2}$ blocks $G_{a,b}$ ($2 \le a < b \le n$) are pairwise row-disjoint and each has $n!$ rows with constant row sum $\sum_k \alpha_k d_1''(k)$ in $\Delta_1 \circ G_{a,b}(\alpha)$,
$$\max_{i \in [n]} \|\Delta_i \circ \Gamma(\alpha)\| = \|\Delta_1 \circ \Gamma(\alpha)\| \ge \|(\Delta_1 \circ \Gamma(\alpha)) v_1\| \ge \sqrt{\binom{n - 1}{2} n!\cdot\frac{1}{n!}}\sum_{k=0}^{\lfloor m/2 \rfloor} \alpha_k d_1''(k) \ge c_n\sqrt{\frac{(n - 1)(n - 2)}{2n}}\,C_1(\alpha).$$
Combining this lower bound with §3.1 and Lemma 5 ($C_Q = \frac{352947}{45056}$ for $n \ge 13$, $C_Q = \frac{8}{3}$ for $n = 12$) yields
$$\frac{\|\Gamma(\alpha)\|}{\max_{i \in [n]} \|\Delta_i \circ \Gamma(\alpha)\|} \le \frac{3(C_Q + \frac{15}{8})}{c_n}\sqrt{\frac{n}{n - 2}} \le \begin{cases} \dfrac{3(\frac{352947}{45056} + \frac{15}{8})}{1/4}\sqrt{\dfrac{26}{24}} < 122, & n \ge 26, \\[10pt] \dfrac{3(\frac{352947}{45056} + \frac{15}{8})}{213/1000}\sqrt{\dfrac{13}{11}} < 149, & 13 \le n \le 25, \\[10pt] \dfrac{3(\frac{8}{3} + \frac{15}{8})}{137/1000}\sqrt{\dfrac{12}{10}} < 109, & n = 12. \end{cases}$$
(The exact rational squares satisfy $\bigl(\frac{3(C_Q + 15/8)}{1/4}\bigr)^2\frac{26}{24} \le 122^2$, $\bigl(\frac{3(C_Q + 15/8)}{213/1000}\bigr)^2\frac{13}{11} \le 149^2$, and $\bigl(\frac{3(8/3 + 15/8)}{137/1000}\bigr)^2\frac{12}{10} \le 109^2$.)

Finally, for Belovs's Schedule B $\alpha_k = \max(0, n^{-1/3} - k/n)$, any $k$ with $\alpha_k > 0$ satisfies $k < n^{2/3}$, so $k \le \lfloor n^{2/3} \rfloor$. For $n \ge 16$, $n^{1/3} > \frac{5}{2}$ gives $n^{2/3} < \frac{2}{5} n < \frac{n - 1}{2}$ (as $\frac{n - 1}{2} - \frac{2}{5} n = \frac{n - 5}{10} > 0$), and for $9 \le n \le 15$ direct check gives $\lfloor n^{2/3} \rfloor \le \lfloor (n - 1)/2 \rfloor$ ($4 \le 4, 4 \le 4, 4 \le 5, 5 \le 5, 5 \le 6, 5 \le 6, 6 \le 7$). More generally, for any ramp $\alpha_k = \max(0, c_1 n^{-1/3} - c_2 k/n)$ with fixed $c_1, c_2 > 0$, $\mathrm{supp}(\alpha) \subseteq \{0, \dots, \lfloor (c_1 / c_2) n^{2/3} \rfloor\} \subseteq \{0, \dots, \lfloor (n - 1)/2 \rfloor\}$ for all $n \ge (2 c_1 / c_2 + 1)^3$. Hence $\|\Gamma(\alpha)\| / \max_{i \in [n]} \|\Delta_i \circ \Gamma(\alpha)\| = O(1) = o(n^{2/3})$. $\square$

### 5.1 Proof of Corollary 2

Let $n \ge 26$, $m_0 := \lfloor m/2 \rfloor = \lfloor (n - 1)/2 \rfloor$, and split $\alpha = \alpha_{\le m_0} + \alpha_{> m_0}$ with $\alpha_r > 0$ and $\max_{k > m_0} \alpha_k \le K_0\,\alpha_r$.

1. **Upper bound:** Because $\{E_k^{(r)}\}_{k=0}^r$ are pairwise orthogonal projections, $0 \preceq \sum_{k > m_0} \alpha_k E_k^{(r)} \preceq (\max_{k > m_0} \alpha_k) I \preceq K_0 \alpha_r I$, so $\|E^{(r)}(\alpha_{> m_0})|_{[m]_r}\| \le K_0 \alpha_r$. Applying §3.1 (Identity A, block Cauchy–Schwarz, and Lemma 5 on $\alpha_{\le m_0}$, with $C_B := C_Q + \frac{15}{8} = \frac{352947}{45056} + \frac{15}{8} < 9.71$) yields
   $$\|\Gamma(\alpha)\| \le 3\sqrt{\frac{n - 1}{2}}\bigl(C_B\,C_1(\alpha_{\le m_0}) + K_0 \alpha_r\bigr).$$
2. **Lower bound on $c_1(r)$:** Since $\sum_{j=0}^r Q_j = I|_{[m]_r}$, we have $\sum_{j=0}^r q_j = 1$. For every $0 \le d \le r - 2$,
   $$\frac{q_{r - d}}{q_r} = \frac{r!}{(r - d)!}\cdot\frac{(d + 1)!}{d!}\cdot\frac{h_m(r - d, 0)}{h_m(r, 0)} = (d + 1)\prod_{i=0}^{d-1}\!\left[(r - i)\,\frac{h_m(r - i - 1, 0)}{h_m(r - i, 0)}\right]$$
   (using $q_j = \frac{r!(m-j)!}{m^r j!(r-j)!} h_m(j, 0)$, $m - r = 1$, and $d! = (r - (r - d))!$). For every $0 \le i \le d - 1 \le r - 3$, $t := r - i \ge 3$, so Lemma 1(4) gives $\frac{t\,h_m(t - 1, 0)}{h_m(t, 0)} \le \frac{t}{2t - 2} \le \frac{3}{4}$. Since $q_1 = 0$ and $q_0 = \frac{m!}{m^{m-1}} = \frac{2}{m}\prod_{t=3}^{m-1}\frac{t}{m} \le \frac{2}{m} \le \frac{1}{2}$ (as $m \ge 4$),
   $$1 = q_0 + \sum_{d=0}^{r-2} q_{r - d} \le \frac{1}{2} + q_r \sum_{d=0}^\infty (d + 1)\left(\frac{3}{4}\right)^d = \frac{1}{2} + 16\,q_r \implies c_1(r) = \sum_{j=0}^r a_{r,j} q_j \ge a_{r,r} q_r = q_r \ge \frac{1}{32}.$$
3. **Lower bound on $C_1(\alpha_{> m_0})$ and $\alpha_r$:** Let $\Gamma^{(1)}(\alpha)$ denote the submatrix of $\Gamma(\alpha)$ formed by the $n - 1$ pairwise row-disjoint blocks $G_{1,b}(\alpha)$ ($2 \le b \le n$, each of size $n!$ rows). Every row of $\Delta_1 \circ G_{1,b}(e_k)$ has constant row sum $d_1'(k) := \frac{1}{\sqrt{n}}\bigl[(1 + \frac{1}{n}) c_1(k) - \frac{1}{n} m_0(k)\bigr]$. By Lemma 1(3), $\frac{m_0(k)}{n c_1(k)} = \frac{n - k}{n}\frac{h_n(k, 0)}{h_n(k, 1)} \le \frac{n - k}{n}$, so $\sqrt{n}\,d_1'(k) \ge \frac{k + 1}{n}\,c_1(k) > 0$ for all $0 \le k \le r$. For $k > m_0$, $k + 1 \ge \frac{n + 1}{2} > \frac{n}{2}$, hence
   $$\|\Delta_1 \circ \Gamma(\alpha)\| \ge \|(\Delta_1 \circ \Gamma^{(1)}(\alpha)) v_1\| = \sqrt{n - 1}\sum_{k=0}^r \alpha_k d_1'(k) \ge \frac{\sqrt{n - 1}}{2\sqrt{n}}\,C_1(\alpha_{> m_0}) \ge \frac{\sqrt{n - 1}}{2\sqrt{n}}\,\alpha_r c_1(r).$$
   Thus $C_1(\alpha_{> m_0}) \le 2\sqrt{\frac{n}{n - 1}}\,\|\Delta_1 \circ \Gamma(\alpha)\|$ and $\alpha_r \le 64\sqrt{\frac{n}{n - 1}}\,\|\Delta_1 \circ \Gamma(\alpha)\|$.
4. **Lower bound on $C_1(\alpha_{\le m_0})$:** For every $2 \le k \le r$, notice the identity $2 - \frac{n - k}{n} - \frac{2(n - 1)k}{nr} = \frac{(n - 2)(n + k) - 2k(n - 1)}{nr} = \frac{r - k}{r}$. Substituting into the exact expansion $F + X\cdot k(n - k)x$ from Lemma 6 gives
   $$\frac{\sqrt{n}\,d_1''(k)}{c_1(k)} = \frac{r - k}{r} + \frac{r - k}{nr} - \frac{2(r - k)}{r(n - 1 - k)}\!\left(1 + \frac{k}{n} + \frac{k(n - k)x}{n}\right) - \frac{k(n - k)x}{nr}.$$
   Since $0 \le k(n - k)x \le \frac{2}{3} n$ (by Lemma 1(4)), $\frac{k}{n} \le 1$, and $0 \le \frac{r - k}{n - 1 - k} \le 1$, we obtain $1 + \frac{k}{n} + \frac{k(n - k)x}{n} \le \frac{8}{3}$ and therefore (dropping $\frac{r - k}{nr} \ge 0$)
   $$\frac{\sqrt{n}\,d_1''(k)}{c_1(k)} \ge \frac{r - k}{r} - \frac{16}{3r} - \frac{2}{3r} = \frac{r - k}{r} - \frac{6}{r} \ge -\frac{6}{n - 2} \qquad (2 \le k \le r).$$
   Combining this on $k > m_0$ with Lemma 6 ($\frac{\sqrt{n}\,d_1''(k)}{c_1(k)} \ge \frac{1}{4}$ for $0 \le k \le m_0$, $n \ge 26$) gives
   $$\sqrt{n}\,d_1''(\alpha) \ge \frac{1}{4}\,C_1(\alpha_{\le m_0}) - \frac{6}{n - 2}\,C_1(\alpha_{> m_0}).$$
   Since $d_1''(\alpha) \le \sqrt{\frac{2}{(n - 1)(n - 2)}}\,\|\Delta_1 \circ \Gamma(\alpha)\|$ and $C_1(\alpha_{> m_0}) \le 2\sqrt{\frac{n}{n - 1}}\,\|\Delta_1 \circ \Gamma(\alpha)\|$, we get
   $$C_1(\alpha_{\le m_0}) \le \left(4\sqrt{\frac{2n}{(n - 1)(n - 2)}} + \frac{48}{n - 2}\sqrt{\frac{n}{n - 1}}\right)\|\Delta_1 \circ \Gamma(\alpha)\| \le 4\,\|\Delta_1 \circ \Gamma(\alpha)\|$$
   (as the coefficient decreases with $n$ and equals $\approx 3.218 < 4$ at $n = 26$).
5. **Conclusion:** Substituting Steps 3 and 4 into Step 1 yields
   $$\frac{\|\Gamma(\alpha)\|}{\max_{i \in [n]} \|\Delta_i \circ \Gamma(\alpha)\|} \le 12 C_B \sqrt{\frac{n - 1}{2}} + 96\sqrt{2}\,K_0\sqrt{n} \le (83 + 136 K_0)\sqrt{n} = o(n^{2/3}).$$
   For $\alpha_k = \min(n^{-1/3}, (k + 1)^{-1/2})$ or $\alpha_k = (k + 1)^{-1/2}$, $\frac{\alpha_{m_0 + 1}}{\alpha_r} \le \sqrt{\frac{n - 1}{\lfloor(n-1)/2\rfloor + 2}} \le \sqrt{2}$ (since $2(\lfloor(n-1)/2\rfloor + 2) \ge n + 2 > n - 1$), so $K_0 = \sqrt{2}$ applies. $\square$

---

## 6. Remarks and Open Extensions

- The explicit constants $149$ and $122$ in Theorem 1 are conservative: for Belovs's Schedule B, the exact literal operator-norm ratio $\|\Gamma(\alpha_{\mathrm{B}})\| / \|\Delta_1 \circ \Gamma(\alpha_{\mathrm{B}})\|$ is `2.65170` at $n = 4$ and `3.23441` at $n = 5$, and on the all-ones vector $v_1$ the ratio $\|\Gamma(\alpha_{\mathrm{B}}) v_1\| / \|(\Delta_1 \circ \Gamma(\alpha_{\mathrm{B}})) v_1\|$ is $\le 3.56$ for all $4 \le n \le 80$ (peaking at `3.55676` at $n = 7$ and decreasing to `1.95537` at $n = 80$).
- Extending Theorem 1 and Corollary 2 to *arbitrary* $\alpha \ge 0$ (including schedules with $\alpha_r = 0$ placing mass on $k \in (\lfloor (n - 1)/2 \rfloor, n - 2)$) at $|\Sigma| = n$ reduces directly via §3.1 and Step 3–4 of §5.1 to proving $\|Q_j\| \le C q_j$ on $\frac{m}{2} < j \le r - 2$ (with $j \in \{r - 1, r\}$ already covered by $\|Q_j\| \le 1 \le C q_j$ from Step 2 of §5.1). Extending the analysis to intermediate alphabet sizes $n < |\Sigma| = o(n^2)$ remains open.

---

## 7. Independent Computational Verification Summary

`PYTHONHASHSEED=1 .venv/bin/python -u verify.py` (run from this directory) verifies every lemma, base case, and rational inequality above (`exit 0`, printing `ALL_CHECKS_PASSED`):

1. Literal full matrices $\Gamma(\alpha)$ and $\Delta_1 \circ \Gamma(\alpha)$ at $n = 4, 5$ (Schedule B and all $e_k$): exact match to $\beta$, $\|(\Delta_1 \circ \Gamma) v_1\|$, and $\|\Delta_1 \circ \Gamma\| \ge \sqrt{\binom{n-1}{2}}|d_1''|$.
2. Lemma 1 exact integer/rational verification for $m = 3..14$ (alternating sum, finite difference, fixed-$d$ recurrence, exact $R$-identity).
3. Lemma 2 exact skew-strip weight formula $w_a(\mu/\tau)$ against Young's orthogonal form across all `412/412` tuples $(\mu, \rho, t)$ for $m = 4..7$.
4. Lemma 3 exact Pieri equality and constant-in-$t$ identity across `212/212` cases for $m = 4..10$, plus Schur-lemma scalar check $\alpha_{a,\sigma}$ across `70/70` cases for $m = 5..7$.
5. Lemma 4 exact integer cross-multiplied contraction $R(m, k, d) \le \frac{7}{8}$ ($k \ge 2$), $\le \frac{12}{11}$ ($k = 1, d \ge 1$), $\psi_d(k) \le \frac{7}{8}$ ($k \ge 3$), and $h_m(k, b+1) \le 2 h_m(k, b)$ across all $m = 12..200$.
6. Lemma 5 exact rational constant $C_Q = \frac{352947}{45056} < 8$, $j = 0, 1$ ratios for $m = 5..60$, and exhaustive exact rational base cases $m = 4..11$ ($\max = \frac{8}{3}$).
7. Exact `Fraction` verification of $m_0, c_1, c_{1,\mathrm{in}}, c_{2,\mathrm{mix}}$ on all $720$ permutations of $S_6$ ($k = 0..4$), exact `Fraction` Lemma 6 bounds for $n = 12..60$ (including exact squared inequalities for $109, 149, 122$), exact integer-cube check of $\lfloor n^{2/3} \rfloor \le \lfloor (n - 1)/2 \rfloor$ for $n = 9..500$, plus Schedule B all-ones ratios for $n = 4..80$ and all Corollary 2 inequalities (`q_{r-d}/q_r`, `c_1(r) >= 1/32`, `d_1''(k) >= -6 c_1(k) / (r sqrt(n))`, exact `83, 136`, and literal `n = 4, 5` checks for `min(n^{-1/3}, (k+1)^{-1/2})`).
