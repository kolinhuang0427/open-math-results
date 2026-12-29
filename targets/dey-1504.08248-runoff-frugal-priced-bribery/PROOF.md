# Unweighted Plurality with Runoff `Frugal-$bribery` Is in $\mathsf{P}$

**Source:** Palash Dey, Neeldhara Misra, and Y. Narahari, *"Frugal Bribery in Voting"*, `arXiv:1504.08248v3` (v1 Apr. 2015, v3 28 Feb. 2017; *AAAI 2016*, `doi:10.1609/aaai.v30i1.10128`; *Theoretical Computer Science* **676**:32–49, May 2017, `doi:10.1016/j.tcs.2017.02.031`), Table 1 (`tbl:frugal_summary`, row `Runoff`, column `Unweighted / Frugal-$bribery = ?`) and `conclusions.tex:L9`.

---

## 1. Exact Problem Statement

Let $\mathcal{C}$ be a finite set of candidates ($m := |\mathcal{C}| \ge 1$) and $\succ = (\succ_1, \dots, \succ_n) \in \mathcal{L}(\mathcal{C})^n$ ($n \ge 1$) be an unweighted preference profile of linear orders over $\mathcal{C}$. Let $\succ_t \in \mathcal{L}(\mathcal{C})$ be a fixed lexicographic tie-breaking order.

For any profile $\succ'$:
- Let $\mathrm{plu}'(x)$ be the number of voters in $\succ'$ ranking candidate $x \in \mathcal{C}$ first (its **plurality score**).
- Let $N'(x, y)$ be the number of voters in $\succ'$ preferring $x$ to $y$ (so $N'(x, y) + N'(y, x) = n$ for $x \neq y$).
- Under **Plurality with Runoff** $r = r_{\mathrm{runoff}}$ with tie-breaking $\succ_t$: if $m = 1$, the sole candidate wins; if $m \ge 2$, the top two candidates under the strict total order $\triangleleft'$ defined by
  $$x \triangleleft' y \iff \big(\mathrm{plu}'(x) > \mathrm{plu}'(y)\big) \;\text{ or }\; \big(\mathrm{plu}'(x) = \mathrm{plu}'(y) \text{ and } x \succ_t y\big)$$
  advance to the second round, and between these two finalists $\{x, y\}$, candidate $x$ wins iff $N'(x, y) > N'(y, x)$, or ($N'(x, y) = N'(y, x)$ and $x \succ_t y$).

*(Section 5 notes the one-line adjustments for arbitrary fixed Round-2 tie-breaking $t(\{p, f\})$, unique Round-1 finalists with strict Round-2 win, and co-winner / optimistic tie-breaking.)*

Given a distinguished candidate $p \in \mathcal{C}$, a vote $\succ_i$ is **$p$-vulnerable** iff $p \succ_i r(\succ)$. Let $V_{\mathrm{vuln}} := \{i \in [n] : p \succ_i r(\succ)\}$.

**`Runoff-Frugal-$bribery`** (unweighted, nonuniform): Given $(\mathcal{C}, \succ, p, b, c)$ with budget $b \in \mathbb{N}$ and price function $c : [n] \to \mathbb{N} \cup \{\infty\}$ (encoded in binary) satisfying $c(i) = \infty$ for all $i \notin V_{\mathrm{vuln}}$, decide whether there exist a subset $S \subseteq V_{\mathrm{vuln}}$ and replacement votes $\succ'_i \in \mathcal{L}(\mathcal{C})$ for each $i \in S$ (leaving $\succ'_i := \succ_i$ for $i \notin S$) such that
$$\sum_{i \in S} c(i) \le b \qquad\text{and}\qquad r(\succ') = p.$$

*(Notice $c(i) = 0$ is permitted, and $S = \emptyset$ is permitted when $r(\succ) = p$, giving cost $0 \le b$. Moreover, the algorithm below works for **any** subset $V_{\mathrm{elig}} \subseteq [n]$ of bribeable voters with nonnegative integer costs, so it simultaneously solves `Uniform-frugal-$bribery` and general unweighted `Runoff-$Bribery`.)*

> **Theorem 1.** *Unweighted `Runoff-Frugal-$bribery` (and in fact general unweighted `Runoff-$Bribery`) is decidable in strongly polynomial time $O(m^2 n^4 (m + n) \log(m + n))$ — polynomial in $m$, $n$, and the input bit-length, with the number of arithmetic operations independent of the bit-length of $b$ and $c$.*

---

## 2. Exact Combinatorial Characterization

If $m = 1$, $p$ wins with $S = \emptyset$ and cost $0 \le b$, so return **YES**. Assume $m \ge 2$.
(Note: if $r(\succ) = p$, then $V_{\mathrm{vuln}} = \emptyset$ and $S = \emptyset$ gives cost $0 \le b$, so the algorithm returns **YES** directly or via the loop below.)

Since `1504.08248v3` (p. 10) permits $c(i) = \infty$ even on $p$-vulnerable voters and all prices are nonnegative, set
$$V_{\mathrm{elig}} := \{i \in V_{\mathrm{vuln}} : c(i) \le b\}.$$
No voter outside $V_{\mathrm{elig}}$ can belong to a feasible bribery set $S$, and every $i \in V_{\mathrm{elig}}$ has finite nonnegative integer cost $c(i) \in \{0, \dots, b\}$.

For each $i \in [n]$, let $\mathrm{top}(i) \in \mathcal{C}$ denote the first-ranked candidate of $\succ_i$, and let $\mathrm{plu}(x) := |\{i \in [n] : \mathrm{top}(i) = x\}|$ for each $x \in \mathcal{C}$.

For a fixed **other finalist** $f \in \mathcal{C} \setminus \{p\}$:
- Let $N(p, f) := |\{i \in [n] : p \succ_i f\}|$.
- For each $i \in V_{\mathrm{elig}}$, define the indicator
  $$g(i) := \begin{cases} 1 & \text{if } f \succ_i p, \\ 0 & \text{if } p \succ_i f. \end{cases}$$
  Notice that if $\mathrm{top}(i) = f$, then $f \succ_i p$, so $g(i) = 1$; if $\mathrm{top}(i) = p$, then $p \succ_i f$, so $g(i) = 0$.
- Define the Round-2 threshold
  $$R(p, f) := \begin{cases} \lfloor n/2 \rfloor + 1 & \text{if } f \succ_t p, \\ \lceil n/2 \rceil & \text{if } p \succ_t f. \end{cases}$$
  Since $N'(p, f) + N'(f, p) = n$, candidate $p$ beats $f$ in Round 2 (under $\succ_t$) iff $N'(p, f) \ge R(p, f)$.

For fixed target plurality scores $s_p, s_f \in \{0, \dots, n\}$ with $s_p + s_f \le n$:
- Let $(q_2, c_2) := (s_f, f)$ if ($s_p > s_f$ or ($s_p = s_f$ and $p \succ_t f$)); otherwise $(q_2, c_2) := (s_p, p)$.
- For every $x \in \mathcal{C} \setminus \{p, f\}$, define the upper bound
  $$L(x) := \begin{cases} q_2 - 1 & \text{if } x \succ_t c_2, \\ q_2 & \text{if } c_2 \succ_t x. \end{cases}$$
  *(If $L(x) < 0$ for any $x \in \mathcal{C} \setminus \{p, f\}$, the tuple $(f, s_p, s_f)$ is infeasible.)*

> **Lemma 1 (Round-1 condition).** *A profile $\succ'$ has $\{p, f\}$ as its top-two finalists under $\triangleleft'$ with $\mathrm{plu}'(p) = s_p$ and $\mathrm{plu}'(f) = s_f$ iff $\mathrm{plu}'(p) = s_p$, $\mathrm{plu}'(f) = s_f$, and $0 \le \mathrm{plu}'(x) \le L(x)$ for every $x \in \mathcal{C} \setminus \{p, f\}$.*
>
> *Proof.* By definition of $(q_2, c_2)$, the other finalist $c_1 \in \{p, f\} \setminus \{c_2\}$ satisfies $c_1 \triangleleft' c_2$. Since $\triangleleft'$ is a strict total order, $\{c_1, c_2\} = \{p, f\}$ are the first two elements under $\triangleleft'$ iff every $x \in \mathcal{C} \setminus \{p, f\}$ satisfies $c_2 \triangleleft' x$. For $x \succ_t c_2$, $c_2 \triangleleft' x \iff \mathrm{plu}'(x) < q_2 \iff \mathrm{plu}'(x) \le q_2 - 1 = L(x)$; for $c_2 \succ_t x$, $c_2 \triangleleft' x \iff \mathrm{plu}'(x) \le q_2 = L(x)$. $\square$

Now fix an integer $y_f \in \{0, \dots, \min(s_f, |V_{\mathrm{elig}}|)\}$ and set
$$D := \max\big(0,\ R(p, f) - N(p, f) + y_f\big).$$

> **Lemma 2 (Exact reduction to integer linear feasibility).** *For a fixed quadruple $(f, s_p, s_f, y_f)$ with $L(x) \ge 0$ for all $x \notin \{p, f\}$, there exists a valid bribery $(S, (\succ'_i)_{i \in S})$ with $S \subseteq V_{\mathrm{elig}}$ such that:*
> 1. *$\sum_{i \in S} c(i) \le b$,*
> 2. *$\mathrm{plu}'(p) = s_p$, $\mathrm{plu}'(f) = s_f$, and $\mathrm{plu}'(x) \le L(x)$ for all $x \notin \{p, f\}$,*
> 3. *$|\{i \in S : \mathrm{top}'(i) = f\}| = y_f$, and*
> 4. *$N'(p, f) \ge R(p, f)$*
>
> *if and only if there exist integers $f_i \in \{0, 1\}$ ($i \in V_{\mathrm{elig}}$) and $y_t \in \mathbb{N}$ ($t \in \mathcal{C}$) satisfying:*
> - **(F1)** $\sum_{i \in V_{\mathrm{elig}}} c(i) f_i \le b$;
> - **(F2)** $\sum_{i \in V_{\mathrm{elig}} : g(i) = 1} f_i \ge D$;
> - **(F3)** $\sum_{t \in \mathcal{C}} y_t = \sum_{i \in V_{\mathrm{elig}}} f_i$;
> - **(F4)** $\mathrm{lo}_t \le \mathrm{plu}(t) - \sum_{i \in V_{\mathrm{elig}} : \mathrm{top}(i) = t} f_i + y_t \le \mathrm{hi}_t$ for all $t \in \mathcal{C}$, where $[\mathrm{lo}_p, \mathrm{hi}_p] = [s_p, s_p]$, $[\mathrm{lo}_f, \mathrm{hi}_f] = [s_f, s_f]$, and $[\mathrm{lo}_x, \mathrm{hi}_x] = [0, L(x)]$ for $x \notin \{p, f\}$; and
> - **(F5)** the fixed value of $y_f$ matches the given parameter $y_f$.

*Proof.*
First observe that for **any** choice of $S \subseteq V_{\mathrm{elig}}$ and **any** assignment of new top candidates $\mathrm{top}'(i) \in \mathcal{C}$ for $i \in S$, every voter $i \in S$ can independently achieve:
- $p \succ'_i f$ whenever $\mathrm{top}'(i) \neq f$ (place $p$ then $f$ directly after $\mathrm{top}'(i)$, or $p \succ'_i f$ if $\mathrm{top}'(i) = p$); and
- necessarily $f \succ'_i p$ whenever $\mathrm{top}'(i) = f$.

Let $f_i := \mathbf{1}[i \in S]$ and $y_t := |\{i \in S : \mathrm{top}'(i) = t\}|$. Under any completion $\succ'_i$ that puts $p \succ'_i f$ whenever $\mathrm{top}'(i) \neq f$, the contribution $\Delta N_i := \mathbf{1}[p \succ'_i f] - \mathbf{1}[p \succ_i f]$ of each bribed voter $i \in S$ satisfies:
- if $g(i) = 0$ and $\mathrm{top}'(i) \neq f$: $\Delta N_i = 1 - 1 = 0 = g(i) - \mathbf{1}[\mathrm{top}'(i) = f]$;
- if $g(i) = 0$ and $\mathrm{top}'(i) = f$: $\Delta N_i = 0 - 1 = -1 = g(i) - \mathbf{1}[\mathrm{top}'(i) = f]$;
- if $g(i) = 1$ and $\mathrm{top}'(i) \neq f$: $\Delta N_i = 1 - 0 = +1 = g(i) - \mathbf{1}[\mathrm{top}'(i) = f]$;
- if $g(i) = 1$ and $\mathrm{top}'(i) = f$: $\Delta N_i = 0 - 0 = 0 = g(i) - \mathbf{1}[\mathrm{top}'(i) = f]$.

In all four cases, $\Delta N_i = g(i) - \mathbf{1}[\mathrm{top}'(i) = f]$. Summing over $i \in S$ yields
$$N'(p, f) = N(p, f) + \sum_{i \in V_{\mathrm{elig}} : g(i) = 1} f_i - y_f.$$
Moreover, no other completion of $\succ'_i$ with the same $\mathrm{top}'(i)$ can yield a strictly larger $N'(p, f)$ (it can only lose points by placing $f \succ'_i p$ when $\mathrm{top}'(i) \neq f$).

- **($\Rightarrow$):** Given a valid bribery $(S, (\succ'_i)_{i \in S})$, define $f_i := \mathbf{1}[i \in S]$ and $y_t := |\{i \in S : \mathrm{top}'(i) = t\}|$. Then (F1), (F3), (F5) hold immediately; for every $t \in \mathcal{C}$, $\mathrm{plu}'(t) = \mathrm{plu}(t) - \sum_{i \in V_{\mathrm{elig}} : \mathrm{top}(i) = t} f_i + y_t$, so (F4) holds; and $R(p, f) \le N'(p, f) \le N(p, f) + \sum_{g(i)=1} f_i - y_f$, which together with $\sum_{g(i)=1} f_i \ge 0$ gives (F2).
- **($\Leftarrow$):** Given integers $(f_i, y_t)$ satisfying (F1)–(F5), let $S := \{i \in V_{\mathrm{elig}} : f_i = 1\}$. By (F3) and $y_t \ge 0$, partition $S$ arbitrarily into disjoint subsets $(S_t)_{t \in \mathcal{C}}$ with $|S_t| = y_t$. For each $i \in S_t$, define $\succ'_i \in \mathcal{L}(\mathcal{C})$ as follows:
  - if $t = p$: rank $p \succ'_i f \succ'_i \text{(remaining candidates)}$;
  - if $t = f$: rank $f \succ'_i p \succ'_i \text{(remaining candidates)}$;
  - if $t \notin \{p, f\}$: rank $t \succ'_i p \succ'_i f \succ'_i \text{(remaining candidates)}$.
  Leave $\succ'_i := \succ_i$ for $i \notin S$. Then (1) holds by (F1), (2) holds by (F4), (3) holds by (F5), and (4) holds by the exact identity $N'(p, f) = N(p, f) + \sum_{g(i)=1} f_i - y_f \ge N(p, f) + D - y_f \ge R(p, f)$. $\square$

Clearly, $(\mathcal{C}, \succ, p, b, c)$ is a YES-instance iff there exists a quadruple $(f, s_p, s_f, y_f)$ with $f \in \mathcal{C} \setminus \{p\}$, $0 \le s_p, s_f \le n$, $s_p + s_f \le n$, $0 \le y_f \le \min(s_f, |V_{\mathrm{elig}}|)$, and $L(x) \ge 0$ for all $x \notin \{p, f\}$, such that (F1)–(F5) has a solution. There are at most $m n^3$ such quadruples (more precisely, at most $(m - 1)(n + 1)^3$).

---

## 3. Solving (F1)–(F5) via Integral Minimum-Cost Circulation

Fix a valid quadruple $(f, s_p, s_f, y_f)$. If $D > |\{i \in V_{\mathrm{elig}} : g(i) = 1\}|$, then (F2) is impossible, so reject immediately. Otherwise $0 \le D \le n$.

Construct the directed network $G = (U, E)$ with vertex set
$$U := \{S, T, G_0, G_1, B\} \cup \{C_t : t \in \mathcal{C}\} \qquad (|U| = m + 5)$$
and directed arcs $e \in E$ carrying integer lower bounds $\ell(e)$, integer upper bounds $u(e)$ ($\ell(e) \le u(e)$), and nonnegative integer costs $\mathrm{cost}(e) \ge 0$ (parallel voter arcs may be subdivided with one dummy vertex per voter to obtain a simple graph with $O(m + n)$ vertices and arcs):

1. $S \to G_1$: $[\ell, u] = [D, n]$, $\mathrm{cost} = 0$.
2. $S \to G_0$: $[\ell, u] = [0, n]$, $\mathrm{cost} = 0$.
3. For each $i \in V_{\mathrm{elig}}$, arc $e_i = (G_{g(i)} \to C_{\mathrm{top}(i)})$: $[\ell, u] = [0, 1]$, $\mathrm{cost}(e_i) = c(i) \in \{0, \dots, b\}$.
4. For each $t \in \mathcal{C}$, arc $a_t = (C_t \to T)$:
   - if $t = f$: $[\ell, u] = [y_f, y_f]$, $\mathrm{cost} = 0$;
   - if $t \neq f$: $[\ell, u] = [0, n]$, $\mathrm{cost} = 0$.
5. For each $t \in \mathcal{C}$, arc $b_t = (C_t \to B)$: $[\ell, u] = [\mathrm{plu}(t) - \mathrm{hi}_t,\ \mathrm{plu}(t) - \mathrm{lo}_t]$, $\mathrm{cost} = 0$.
6. $T \to S$: $[\ell, u] = [0, n]$, $\mathrm{cost} = 0$.

Notice $\ell(e) \le u(e)$ on every arc ($D \le |\{g(i)=1\}| \le n$; $0 \le 1$; $0 \le y_f \le n$; $\mathrm{lo}_t \le \mathrm{hi}_t \implies \mathrm{plu}(t) - \mathrm{hi}_t \le \mathrm{plu}(t) - \mathrm{lo}_t$; $0 \le n$). Also $|E| = |V_{\mathrm{elig}}| + 2m + 3$.

> **Lemma 3.** *Feasible integer solutions $(f_i, y_t)$ of (F2)–(F5) are in cost-preserving bijection with feasible integer circulations $\phi$ in $G$ (satisfying $\ell(e) \le \phi(e) \le u(e)$ for all $e$ and flow conservation $\sum_{e \in \delta^-(v)} \phi(e) = \sum_{e \in \delta^+(v)} \phi(e)$ for all $v \in U$), where $\sum_{e \in E} \mathrm{cost}(e) \phi(e) = \sum_{i \in V_{\mathrm{elig}}} c(i) f_i$.*
>
> *Proof.*
> - **Given $(f_i, y_t)$ satisfying (F2)–(F5):** Set $\phi(e_i) := f_i$, $\phi(a_t) := y_t$, $\phi(S \to G_1) := \sum_{g(i)=1} f_i$, $\phi(S \to G_0) := \sum_{g(i)=0} f_i$, $\phi(b_t) := \sum_{\mathrm{top}(i)=t} f_i - y_t$, and $\phi(T \to S) := \sum_{t \in \mathcal{C}} y_t$.
>   - *Bounds:* $0 \le f_i \le 1$; $D \le \sum_{g(i)=1} f_i \le n$ by (F2); $0 \le \sum_{g(i)=0} f_i \le n$; $y_f$ matches (F5) and $0 \le y_t \le \sum_i f_i \le n$ by (F3); $\mathrm{plu}(t) - \mathrm{hi}_t \le \sum_{\mathrm{top}(i)=t} f_i - y_t \le \mathrm{plu}(t) - \mathrm{lo}_t$ by (F4); and $0 \le \sum_t y_t = \sum_i f_i \le n$ by (F3).
>   - *Conservation:* At $G_1$ and $G_0$, inflow equals outflow by definition. At $C_t$, inflow is $\sum_{\mathrm{top}(i)=t} f_i$ and outflow is $y_t + (\sum_{\mathrm{top}(i)=t} f_i - y_t) = \sum_{\mathrm{top}(i)=t} f_i$. At $T$, inflow is $\sum_t y_t = \phi(T \to S)$. At $S$, outflow is $\sum_{g(i)=1} f_i + \sum_{g(i)=0} f_i = \sum_i f_i = \sum_t y_t = \phi(T \to S)$ by (F3). At $B$, inflow is $\sum_t (\sum_{\mathrm{top}(i)=t} f_i - y_t) = \sum_i f_i - \sum_t y_t = 0$ by (F3), and outflow is $0$.
>   - *Cost:* Only the arcs $e_i$ have nonzero cost, giving $\sum_i c(i) f_i$.
> - **Given a feasible integer circulation $\phi$ in $G$:** Set $f_i := \phi(e_i) \in \{0, 1\}$ and $y_t := \phi(a_t) \in \mathbb{N}$.
>   - Conservation at $G_1$ gives $\sum_{g(i)=1} f_i = \phi(S \to G_1) \ge D$, proving (F2).
>   - Conservation at $T$, $S$, $G_0$, and $G_1$ gives $\sum_{t \in \mathcal{C}} y_t = \phi(T \to S) = \phi(S \to G_0) + \phi(S \to G_1) = \sum_{i \in V_{\mathrm{elig}}} f_i$, proving (F3).
>   - Conservation at $C_t$ gives $\phi(b_t) = \sum_{\mathrm{top}(i)=t} f_i - y_t$, so the bounds on $b_t$ yield $\mathrm{lo}_t \le \mathrm{plu}(t) - \sum_{\mathrm{top}(i)=t} f_i + y_t \le \mathrm{hi}_t$, proving (F4).
>   - The bounds on $a_f$ fix $y_f$ exactly, proving (F5).
>   - The circulation cost is $\sum_e \mathrm{cost}(e) \phi(e) = \sum_i c(i) f_i$. $\square$

### 3.1. Reduction to Standard Nonnegative-Cost Minimum-Cost Flow

For every arc $e \in E$, substitute $h(e) := \phi(e) - \ell(e)$. Then $\phi$ is a feasible integer circulation in $G$ iff $h : E \to \mathbb{N}$ satisfies:
- $0 \le h(e) \le u(e) - \ell(e)$ for all $e \in E$, and
- $\sum_{e \in \delta^+(v)} h(e) - \sum_{e \in \delta^-(v)} h(e) = \beta(v)$ for all $v \in U$,

where the net supply $\beta(v) := \sum_{e \in \delta^-(v)} \ell(e) - \sum_{e \in \delta^+(v)} \ell(e)$ satisfies $\sum_{v \in U} \beta(v) = 0$.
(On the voter arcs $e_i$, $\ell(e_i) = 0$, so $h(e_i) = f_i$ and the objective $\sum_{e \in E} \mathrm{cost}(e) h(e) = \sum_{i \in V_{\mathrm{elig}}} c(i) f_i$ is unchanged.)

Explicitly, the node supplies are:
- $\beta(S) = -D$,
- $\beta(G_1) = +D$,
- $\beta(G_0) = 0$,
- $\beta(T) = +y_f$,
- $\beta(B) = \sum_{t \in \mathcal{C}} (\mathrm{plu}(t) - \mathrm{hi}_t)$,
- $\beta(C_t) = -(\mathrm{plu}(t) - \mathrm{hi}_t) - y_f \cdot \mathbf{1}[t = f]$ for each $t \in \mathcal{C}$.

Check: $\sum_{v \in U} \beta(v) = -D + D + 0 + y_f + \sum_t (\mathrm{plu}(t) - \mathrm{hi}_t) - \sum_t (\mathrm{plu}(t) - \mathrm{hi}_t) - y_f = 0$.

Now attach a super-source $s^*$ with arcs $s^* \to v$ of capacity $\beta(v)$ and cost $0$ for every $v$ with $\beta(v) > 0$, and a super-sink $t^*$ with arcs $v \to t^*$ of capacity $-\beta(v)$ and cost $0$ for every $v$ with $\beta(v) < 0$. Let $F := \sum_{v : \beta(v) > 0} \beta(v)$.
Observe that:
- $D \le n$, $y_f \le n$, $\beta(B) \le \sum_t \mathrm{plu}(t) = n$, and for each $t \in \mathcal{C}$, $\beta(C_t) \le \mathrm{hi}_t - \mathrm{plu}(t) \le n$;
- hence $F \le (m + 3)n$!

Every arc in the resulting network $G'$ has a **nonnegative integer capacity** and a **nonnegative integer cost** (with all voter arc costs in $\{0, \dots, b\}$). Therefore, $G'$ has no negative-cost cycles initially, and sending $F$ units of flow from $s^*$ to $t^*$ via **successive shortest augmenting paths** (using nonnegative node potentials initialized to $0$, maintained by shortest-path distances in each residual network; e.g., Ahuja–Magnanti–Orlin, *Network Flows*, Ch. 9) terminates after at most $F \le (m + 3)n$ augmentations (each augmenting by at least $1$ unit of integer flow). Each augmentation computes shortest paths on $|U'| = m + 7$ vertices and $|E'| \le |V_{\mathrm{elig}}| + 3m + 8$ arcs (using $O(|E'| \log |U'|)$ with a binary heap, or $O(|U'| \cdot |E'|)$ with Bellman–Ford / $O(|U'|^2)$ with array Dijkstra), preserving integrality and achieving exact minimum cost!

*(Note: parallel voter arcs between the same pair $(G_g, C_t)$ simply share endpoints with their own individual costs $c(i)$ and capacities $1$; if desired, each can be subdivided into two arcs of capacity $1$ with costs $c(i)$ and $0$, keeping $|U'| = O(m + n)$ and $|E'| = O(m + n)$.)*

If a feasible flow of value $F$ exists with minimum cost $\le b$, return **YES**; otherwise continue to the next quadruple $(f, s_p, s_f, y_f)$. If all quadruples fail, return **NO**.

---

## 4. Running Time

- Number of quadruples $(f, s_p, s_f, y_f)$: at most $(m - 1)(n + 1)^3 = O(m n^3)$.
- Per quadruple: building $G'$ takes $O(m + n)$ time; successive shortest augmenting paths runs at most $F \le (m + 3)n$ Dijkstra iterations (each $O((m + n) \log(m + n))$ with binary heap on subdivided simple graph, or $O((m + n)^2)$ trivially), total $O(m n (m + n) \log(m + n))$.
- Overall strongly polynomial time:
  $$O\big(m^2 n^4 (m + n) \log(m + n)\big)$$
  arithmetic operations on integers bounded by $\max((m + 3)n, n \cdot b)$ (since $V_{\mathrm{elig}}$ already discards all voters with $c(i) > b$, all retained edge costs lie in $\{0, \dots, b\}$, and every simple augmenting path in the residual network uses at most $|V_{\mathrm{elig}}| \le n$ voter arcs). *(On the unsubdivided network $G'$ with $|U'| = m + 7$ and $|E'| = O(m + n)$, Fibonacci-heap Dijkstra gives $O(m^2 n^4 (n + m \log m))$ and array Dijkstra gives $O(m^2 n^4 (m^2 + n))$.)*

Hence unweighted `Runoff-Frugal-$bribery` is in $\mathsf{P}$. $\square$

---

## 5. Variants (Tie-Breaking and Price Restrictions)

The exact same algorithm handles the following standard variants simply by adjusting $R(p, f)$ and $L(x)$:
1. **Arbitrary fixed Round-2 tie-breaking $t(\{p, f\})$** (with lexicographic Round-1 tie-breaking $\succ_t$): set $R(p, f) := \lceil n/2 \rceil$ if $t(\{p, f\}) = p$, else $\lfloor n/2 \rfloor + 1$.
2. **Unique Round-1 finalists with strict Round-2 win:** set $R(p, f) := \lfloor n/2 \rfloor + 1$, and set $L(x) := \min(s_p, s_f) - 1$ for all $x \notin \{p, f\}$. This decides whether $p$ can win with $\{p, f\}$ as the **unique** top-2 Round-1 finalist pair (no third candidate tied with $\min(s_p, s_f)$) and $N'(p, f) > n/2$ in Round 2. *(Explicit non-claim: this is **sufficient but not necessary** for full parallel-universes strict unique-winner under adversarial tie-breaking in both rounds when $|F_2| \ge 2$ runners-up tie for second place in Round 1. Counterexample: take $\mathcal{C} = \{p, f, x, z_1, \dots, z_5\}$ ($m = 8, n = 9, b = 0$) with two frozen votes $f \succ x \succ p \succ \cdots$, two frozen votes $x \succ f \succ p \succ \cdots$, and five $p$-vulnerable votes ($c = 0$) $z_k \succ p \succ f \succ x \succ \cdots$ ($k = 1, \dots, 5$). Initially $f$ is the strict unique winner ($\mathrm{plu}(f) = \mathrm{plu}(x) = 2$, $N(f, x) = 7 > 2$); replacing all five vulnerable votes with $p \succ f \succ x \succ \cdots$ gives $\mathrm{plu}'(p) = 5, \mathrm{plu}'(f) = \mathrm{plu}'(x) = 2$ and $N'(p, f) = N'(p, x) = 5 > 4$, so $p$ wins under every tie-breaking rule in both rounds, yet forcing a unique top-2 pair forces giving a vulnerable vote to $f$ or $x$, dropping $N'(p, f) \le 4$ or $N'(p, x) \le 4$, so Item 2 returns **NO**.)*
3. **Co-winner (optimistic tie-breaking in both rounds):** set $R(p, f) := \lceil n/2 \rceil$, and set $L(x) := \min(s_p, s_f)$ for all $x \notin \{p, f\}$.
4. **`Uniform-frugal-$bribery`:** special case where all $i \in V_{\mathrm{vuln}}$ share one price $c_0 \in \mathbb{N}$.
5. **General unweighted `Runoff-$Bribery`:** replace $V_{\mathrm{vuln}}$ by $[n]$ (all voters eligible).
