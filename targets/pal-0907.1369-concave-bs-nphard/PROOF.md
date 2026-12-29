# Exact NP-Hardness of Pal's Concave Program $\tilde{F}_{BS}^p$ for Every $p \in (0, 2)$

**Primary source:** Manjish Pal, *"Towards an $O(\sqrt[3]{\log n})$-Approximation Algorithm for Balanced Separator"*, `arXiv:0907.1369v1` (`cs.DS`, July 2009; `sodaV3.tex`, Abstract L46–52, §1.2 L149–152, §3 L222–230, §5 L450–456, §6 L520–530). Also applies directly to the $p = 1$ concave program in the follow-up `arXiv:1011.4401`.

## Problem Statement

For fixed $p \in (0, 2)$ and spread parameter $\alpha \in (0, 1/2]$, Pal's concave program $\tilde{F}_{BS}^p(G)$ on a simple unweighted graph $G = (V, E)$ with $V = \{1, \ldots, n\}$ is:
$$\mathrm{OPT}_{p,\alpha}(G) \;=\; \min_{Z \in \mathbb{R}^{n \times n}} \Phi_p(Z) \qquad \text{where} \quad \Phi_p(Z) := \frac{1}{2^{p/2}} \sum_{\{i,j\} \in E} z_{ij}^{p/2}$$
subject to:
1. $Z$ symmetric, $z_{ii} = 0$ for all $i \in V$, and $X := \mathbf{1} - Z \succeq 0$ (equivalently, $x_{ij} = \langle v_i, v_j \rangle$ for unit vectors $v_1, \ldots, v_n \in \mathbb{R}^n$ with $z_{ij} = 1 - \langle v_i, v_j \rangle = \frac{1}{2}\|v_i - v_j\|^2 \in [0, 2]$);
2. $z_{ij}^{p/2} + z_{jk}^{p/2} \ge z_{ik}^{p/2}$ for all $i, j, k \in V$;
3. $\sum_{1 \le i < j \le n} z_{ij} \ge \alpha n^2$.

*(Note on $\alpha$: For a $c$-balanced cut $(S, \bar S)$ with $|S| = cn$, $|\bar S| = (1-c)n$ and $v_i \in \{\pm \mathbf{e}_1\}$, we have $\sum_{1 \le i < j \le n} z_{ij} = 2|S||\bar S| = 2c(1-c)n^2$, matching `sodaV3.tex` L204 $\sum_{i<j}\|v_i - v_j\|^2 \ge 4c(1-c)n^2$. In `sodaV3.tex` L436 and L454, Pal writes $\alpha = c(1-c)$, omitting the factor of $2$; our theorem covers **both** conventions.)*

Pal asks (`sodaV3.tex` L46–48, L520–530) whether there is a polynomial-time algorithm solving $\tilde{F}_{BS}^p$ with arbitrary accuracy (equivalently, an FPTAS / $(1+\varepsilon)$-approximation running in $\mathrm{poly}(n, \log(1/\varepsilon))$ or $\mathrm{poly}(n, 1/\varepsilon)$ time).

---

## Main Theorem

**Theorem (Unconditional Exact NP-Hardness and No-FPTAS for $\tilde{F}_{BS}^p$).**
Fix any $p \in (0, 2)$ and any rational $\beta = a/q \in (0, 1/2]$ (with $a, q \in \mathbb{Z}_{>0}$, $2a \le q$), and set $\alpha := 2\beta(1-\beta) \in (0, 1/2]$.
Define $g_p(z) := (z/2)^{p/2} - z/2$ for $z \in [0, 2]$, so $g_p(1) = 2^{-p/2} - \frac{1}{2} > 0$.
Choose any positive rational $\gamma \le g_p(1)$ and let $t := \lceil 4 / (q \gamma) \rceil \ge 1$.

For any simple graph $F = (V_F, E_F)$ on $k \ge 1$ vertices, let $n := q t k$ and let $G = K_n \setminus E_F$ be the simple graph obtained from the complete graph on $V = V_F \sqcup D$ (with $|D| = n - k$ dummy vertices) by deleting the edges of $E_F$. Then:
1. **Exact optimum identity:**
   $$\mathrm{OPT}_{p, \alpha}(G) \;=\; \beta(1 - \beta) n^2 - \mathrm{MaxCut}(F).$$
   Moreover, the minimum is attained by a rank-$1$ binary cut vector $v_i \in \{+\mathbf{e}_1, -\mathbf{e}_1\}$.
2. **Consequences ($\mathsf{P} \neq \mathsf{NP}$):** Because $n = O_{p, \beta}(k)$ and $G$ is constructed in $O_{p,\beta}(k^2)$ time from the $\mathsf{NP}$-hard problem `MAX-CUT` (Karp 1972), for every fixed $p \in (0, 2)$ and every fixed rational $\beta \in (0, 1/2]$:
   - Computing $\mathrm{OPT}_{p, \alpha}(G)$ to within additive error $\le \frac{1}{2}$ (and hence to within relative factor $1 + \frac{1}{2 \beta(1-\beta) n^2}$) is $\mathsf{NP}$-hard.
   - There is **no** polynomial-time arbitrary-accuracy solver and **no** FPTAS for $\tilde{F}_{BS}^p$ unless $\mathsf{P} = \mathsf{NP}$.
   - This applies in particular to:
     - **Standard spread** $\alpha = 2c(1-c)$ (`sodaV3.tex` L204) for **every** rational $c \in (0, 1/2]$ (taking $\beta = c$, including $c = 1/2, 1/3, 1/4$);
     - **Pal's literal printed spread** $\alpha = c(1-c)$ (`sodaV3.tex` L436, L454) for $c = 3/7$ (taking $\beta = 1/7$, since $2 \cdot \frac{1}{7} \cdot \frac{6}{7} = \frac{12}{49} = \frac{3}{7} \cdot \frac{4}{7}$), and in fact for every rational pair $(c, \beta)$ satisfying $2(1-2\beta)^2 - (1-2c)^2 = 1$.

*(Honest scope note: Pal's `0907.1369` Theorem 2 only requires a fixed constant-factor $O(1)$-approximation to $\tilde{F}_{BS}^p$ to yield an $O(\log^{(1+p/2)/3} n)$ pseudo-approximation for `c-Balanced Separator`; whether a polynomial-time $O(1)$-approximation to $\tilde{F}_{BS}^p$ exists remains open. Our theorem strictly settles the exact / arbitrary-accuracy / FPTAS polynomial-time solvability question stated at `sodaV3.tex` L46–48 and L520–530.)*

*(Note on ordered pairs: If $\sum_{i,j \in E}$ in `sodaV3.tex` L452 sums over ordered pairs $(i,j)$, both $\Phi_p(Z)$ and the exact identity simply multiply by $2$, leaving every conclusion unchanged.)*

---

## Proof

Note first that $0 < g_p(1) = 2^{-p/2} - \frac{1}{2} < 1 - \frac{1}{2} = \frac{1}{2}$ because $0 < p < 2$. Since $t = \lceil 4/(q\gamma) \rceil \ge 1$ and $a \ge 1$, $2a \le q$, we have:
- $n = qtk \ge \frac{4k}{\gamma} \ge \frac{4k}{g_p(1)}$,
- $\beta n = atk \ge k$ and $(1 - \beta) n = (q - a) t k \ge \beta n \ge k$, so $|D| = n - k \ge k$.

### Part 1: Upper bound ($\mathrm{OPT}_{p,\alpha}(G) \le \beta(1-\beta)n^2 - \mathrm{MaxCut}(F)$)

Let $(A, B)$ be a partition of $V_F$ achieving $|E_F(A, B)| = \mathrm{MaxCut}(F)$. Since $|A| \le k \le \beta n$ and $|B| \le k \le (1-\beta) n$, we may partition the dummy set $D$ into $D_A \sqcup D_B$ with $|D_A| = \beta n - |A| \ge 0$ and $|D_B| = (1-\beta) n - |B| \ge 0$. Set $S := A \cup D_A$ and $\bar S := B \cup D_B$, so $|S| = \beta n$ and $|\bar S| = (1-\beta) n$.

Define $v_i := +\mathbf{e}_1$ for $i \in S$ and $v_i := -\mathbf{e}_1$ for $i \in \bar S$, and set $z_{ij} := 1 - \langle v_i, v_j \rangle \in \{0, 2\}$. We verify all three constraints:
1. $z_{ii} = 0$ and $\mathbf{1} - Z = s s^\top \succeq 0$, where $s_i = +1$ on $S$ and $-1$ on $\bar S$.
2. For any $i, j, k \in V$, by pigeonhole two of $v_i, v_j, v_k$ are equal, so the multiset $\{z_{ij}, z_{jk}, z_{ik}\}$ is either $\{0, 0, 0\}$ or $\{0, 2, 2\}$, both satisfying $z_{ij}^{p/2} + z_{jk}^{p/2} \ge z_{ik}^{p/2}$.
3. $\sum_{1 \le i < j \le n} z_{ij} = 2 |S| |\bar S| = 2\beta(1-\beta) n^2 = \alpha n^2$.

The objective value is:
$$\Phi_p(Z) = \sum_{\{i,j\} \in E(G)} \left(\frac{z_{ij}}{2}\right)^{p/2} = |E(G) \cap (S \times \bar S)| = |S||\bar S| - |E_F(A, B)| = \beta(1-\beta) n^2 - \mathrm{MaxCut}(F).$$
*(Here $E(G) \cap (S \times \bar S)$ counts unordered edges with one endpoint in $S$ and one in $\bar S$, and $E_F \subseteq \binom{V_F}{2} \subseteq \binom{V}{2}$ is disjoint from $E(G)$.)*

### Part 2: Lower bound ($\mathrm{OPT}_{p,\alpha}(G) \ge \beta(1-\beta)n^2 - \mathrm{MaxCut}(F)$)

Let $Z$ be any feasible solution of $\tilde{F}_{BS}^p(G)$. Since $X = \mathbf{1} - Z \succeq 0$ has unit diagonal, $X$ is the Gram matrix of unit vectors $v_1, \ldots, v_n \in \mathbb{R}^n$ with $x_{ij} = \langle v_i, v_j \rangle \in [-1, 1]$ and $z_{ij} = 1 - x_{ij} = \frac{1}{2}\|v_i - v_j\|^2 \in [0, 2]$. (We do not even need the $l_2^p$ triangle inequality constraint for the lower bound.)

**Lemma A (Linear lower bound on the concavity excess $g_p$).**
For all $z \in [0, 2]$, we have $g_p(z) \ge g_p(1) \cdot \min(z, 2 - z)$.

*Proof.* Since $0 < p/2 < 1$, the function $g_p(z) = (z/2)^{p/2} - z/2$ is concave on $[0, 2]$ (as $z \mapsto z^{p/2}$ is concave and $-z/2$ is linear), with $g_p(0) = g_p(2) = 0$.
- If $z \in [0, 1]$, writing $z = (1-z)\cdot 0 + z\cdot 1$ gives $g_p(z) \ge (1-z)g_p(0) + z g_p(1) = g_p(1) z$.
- If $z \in [1, 2]$, writing $z = (2-z)\cdot 1 + (z-1)\cdot 2$ gives $g_p(z) \ge (2-z)g_p(1) + (z-1)g_p(2) = g_p(1)(2-z)$. $\square$

**Lemma B (Rounding bound).**
Choose $i^* \in V$ minimizing $\sum_{j=1}^n \min(z_{i^* j}, 2 - z_{i^* j})$, and set $\mathbf{u} := v_{i^*}$. For each $j \in V$, let $s_j := +1$ if $\langle v_j, \mathbf{u} \rangle \ge 0$ and $s_j := -1$ otherwise, and define
$$\delta_j := 1 - |\langle v_j, \mathbf{u} \rangle| = \min(1 - \langle v_j, \mathbf{u}\rangle, 1 + \langle v_j, \mathbf{u}\rangle) = \min(z_{i^* j}, 2 - z_{i^* j}) \in [0, 1].$$
Then for all $i, j \in V$:
$$\min(z_{ij}, 2 - z_{ij}) \le 2(\delta_i + \delta_j) \qquad \text{and} \qquad \frac{z_{ij}}{2} \le \mathbf{1}[s_i \neq s_j] + (\delta_i + \delta_j).$$

*Proof.* For each $r \in V$, $\|v_r - s_r \mathbf{u}\|^2 = \|v_r\|^2 + \|\mathbf{u}\|^2 - 2 s_r \langle v_r, \mathbf{u}\rangle = 2(1 - |\langle v_r, \mathbf{u}\rangle|) = 2\delta_r$. Setting $\sigma := s_i s_j \in \{+1, -1\}$, we have $\sigma s_j = s_i$, so
$$\|v_i - \sigma v_j\|^2 = \|(v_i - s_i \mathbf{u}) - \sigma(v_j - s_j \mathbf{u})\|^2 \le 2\|v_i - s_i \mathbf{u}\|^2 + 2\|v_j - s_j \mathbf{u}\|^2 = 4(\delta_i + \delta_j),$$
using $\|\mathbf{a} - \mathbf{b}\|^2 \le 2\|\mathbf{a}\|^2 + 2\|\mathbf{b}\|^2$ (equivalently $\|\mathbf{a} + \mathbf{b}\|^2 \ge 0$).
- If $s_i = s_j$ ($\sigma = +1$): $\|v_i - v_j\|^2 = 2 z_{ij}$, so $z_{ij} \le 2(\delta_i + \delta_j)$. Hence $\min(z_{ij}, 2 - z_{ij}) \le z_{ij} \le 2(\delta_i + \delta_j)$ and $z_{ij}/2 \le \delta_i + \delta_j$.
- If $s_i \neq s_j$ ($\sigma = -1$): $\|v_i + v_j\|^2 = 2(2 - z_{ij})$, so $2 - z_{ij} \le 2(\delta_i + \delta_j)$. Hence $\min(z_{ij}, 2 - z_{ij}) \le 2 - z_{ij} \le 2(\delta_i + \delta_j)$, while $z_{ij}/2 \le 1 = \mathbf{1}[s_i \neq s_j] \le \mathbf{1}[s_i \neq s_j] + (\delta_i + \delta_j)$. $\square$

**Lemma C (Total deviation bound).**
Let $\Delta_F := \max_{v \in V_F} \deg_F(v) \le k$ (with $\Delta_F = 0$ if $E_F = \emptyset$). Then
$$\sum_{j=1}^n \delta_j \le \frac{4}{n \cdot g_p(1)} \sum_{\{i,j\} \in E(G)} g_p(z_{ij}).$$

*Proof.* By minimality of $i^*$, symmetry of $Z$, and $z_{ii} = 0$:
$$n \sum_{j=1}^n \delta_j \le \sum_{i=1}^n \sum_{j=1}^n \min(z_{ij}, 2 - z_{ij}) = 2 \sum_{\{i,j\} \in E(G)} \min(z_{ij}, 2 - z_{ij}) + 2 \sum_{\{i,j\} \in E_F} \min(z_{ij}, 2 - z_{ij}).$$
By Lemma B, the second sum is bounded by
$$2 \sum_{\{i,j\} \in E_F} 2(\delta_i + \delta_j) = 4 \sum_{i \in V_F} \deg_F(i) \delta_i \le 4 \Delta_F \sum_{j=1}^n \delta_j.$$
Since $4 \Delta_F \le 4k \le g_p(1) n < \frac{n}{2}$ (recall $g_p(1) < \frac{1}{2}$), subtracting $4\Delta_F \sum_j \delta_j$ from both sides yields
$$\frac{n}{2} \sum_{j=1}^n \delta_j \le 2 \sum_{\{i,j\} \in E(G)} \min(z_{ij}, 2 - z_{ij}) \le \frac{2}{g_p(1)} \sum_{\{i,j\} \in E(G)} g_p(z_{ij}),$$
where the last inequality applies Lemma A term-by-term. Dividing by $n/2$ gives Lemma C. $\square$

**Completing the lower bound.**
Let $S := \{j \in V : s_j = +1\}$ and $\bar S := V \setminus S$. Rewriting $\Phi_p(Z)$ using $(z/2)^{p/2} = z/2 + g_p(z)$ and $E(G) = \binom{V}{2} \setminus E_F$:
$$\Phi_p(Z) = \frac{1}{2} \sum_{1 \le i < j \le n} z_{ij} - \sum_{\{i,j\} \in E_F} \frac{z_{ij}}{2} + \sum_{\{i,j\} \in E(G)} g_p(z_{ij}).$$
By Lemma B,
$$\sum_{\{i,j\} \in E_F} \frac{z_{ij}}{2} \le |E_F(S \cap V_F, \bar S \cap V_F)| + \sum_{i \in V_F} \deg_F(i) \delta_i \le \mathrm{MaxCut}(F) + \Delta_F \sum_{j=1}^n \delta_j.$$
Substituting this and Lemma C into the expression for $\Phi_p(Z)$:
$$\Phi_p(Z) \ge \frac{1}{2} \sum_{1 \le i < j \le n} z_{ij} - \mathrm{MaxCut}(F) + \left(1 - \frac{4\Delta_F}{n \cdot g_p(1)}\right) \sum_{\{i,j\} \in E(G)} g_p(z_{ij}).$$
Because $g_p(z_{ij}) \ge 0$, $n \ge \frac{4k}{g_p(1)} \ge \frac{4\Delta_F}{g_p(1)}$ (so the parenthesized coefficient is $\ge 0$), and $\sum_{1 \le i < j \le n} z_{ij} \ge \alpha n^2 = 2\beta(1-\beta)n^2$, we obtain
$$\Phi_p(Z) \ge \beta(1-\beta) n^2 - \mathrm{MaxCut}(F).$$

Combining Parts 1 and 2 gives $\mathrm{OPT}_{p,\alpha}(G) = \beta(1-\beta)n^2 - \mathrm{MaxCut}(F)$.

### Part 3: No-FPTAS and Hardness of Arbitrary-Accuracy Solvers

Since $\beta(1-\beta) n^2 = a(q-a)t^2 k^2$ and $\mathrm{MaxCut}(F)$ are nonnegative integers with $\mathrm{OPT}_{p,\alpha}(G) \le \beta(1-\beta)n^2$:
- Any algorithm returning $\widehat{\mathrm{OPT}}$ with $\mathrm{OPT}_{p,\alpha}(G) \le \widehat{\mathrm{OPT}} \le (1 + \varepsilon)\mathrm{OPT}_{p,\alpha}(G)$ for $\varepsilon := \frac{1}{2\beta(1-\beta)n^2}$ satisfies $\widehat{\mathrm{OPT}} - \mathrm{OPT}_{p,\alpha}(G) \le \frac{1}{2} < 1$, and therefore $\beta(1-\beta)n^2 - \lfloor \widehat{\mathrm{OPT}} \rfloor = \mathrm{MaxCut}(F)$ exactly.
- Because $1/\varepsilon = 2 a(q-a) t^2 k^2 = O_{p,\beta}(k^2)$ is polynomial in $k$, and $G$ has $n = qtk = O_{p,\beta}(k)$ vertices (constructed in $O_{p,\beta}(k^2)$ time), any polynomial-time algorithm computing $\tilde{F}_{BS}^p$ to arbitrary accuracy $\varepsilon$ (in time $\mathrm{poly}(n, 1/\varepsilon)$ or $\mathrm{poly}(n, \log(1/\varepsilon))$) solves `MAX-CUT` in polynomial time, implying $\mathsf{P} = \mathsf{NP}$.
- Finally, for the literal printed constant $\alpha = c(1-c)$ at $c = 3/7$ with $\beta = 1/7$: $2\beta(1-\beta) = \frac{12}{49} = \frac{3}{7}\cdot\frac{4}{7} = c(1-c)$ exactly. (For $p = 1$, $\gamma = 1/5 \le 2^{-1/2} - 1/2$ since $1/2 > 49/100$, giving $t = \lceil 20/7 \rceil = 3$ and $n = 21k$, with $\mathrm{OPT}_{1, 12/49}(K_{21k} \setminus E_F) = 54k^2 - \mathrm{MaxCut}(F)$.) $\square$

---

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/pal-0907.1369-concave-bs-nphard/verify.py
```
Zero floats, zero divisions (pure integer and `Fraction` arithmetic). Verifies parameter bounds, Pell identities for $\alpha = c(1-c)$, Lemma A across dense rational grids for multiple rational $p \in (0, 2)$, Lemma B & C algebraically on exact rational Gram embeddings (including explicit rank-2 and rank-3 perturbations), and exact feasibility and objective identity $\beta(1-\beta)n^2 - \mathrm{MaxCut}(F)$ on concrete test graphs $F$.
