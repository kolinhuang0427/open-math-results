# Resolution of the Five Open Parameterized Complexity Questions in Yang (2025)

- **Target:** [`TARGET.md`](TARGET.md) — Yongjie Yang, *"On the Complexity of Destructive Bribery in Approval-Based Multiwinner Voting"*, arXiv:2002.00836v3 (18 Mar 2025; published in *ACM Transactions on Computation Theory*, Vol. 17, No. 4, pp. 1–39, 2025, DOI `10.1145/3749377`), §Conclusion (`main-destructive-approval-bribery.tex` L1810) and Table `tab-results-summary` (L281–374, rows L292–370).
- **Exact open statement (v3, L1810):**
  > "Furthermore, for $\ell$ and $|J|$, the parameterized complexity of `DesAppAddBrib-SAV`, `DesAppAddBrib-NSAV`, `r-DesVoteAddChgBrib-SAV`, `r-DesVoteAddChgBrib-NSAV` remains open, and the parameterized complexity of `r-DesVoteDelChgBrib-AV` for $\ell$ remains open."
- **Verification script:** [`verify.py`](verify.py) (pure exact `int`/`fractions.Fraction`, AST-verified zero floats, exit code 0).

---

## Summary of Results

All five open parameterized complexity questions in L1810 are settled as follows:

| Problem | Parameter $\ell$ | Parameter $|J|$ | Key technique |
| :--- | :--- | :--- | :--- |
| `DesAppAddBrib-SAV` | **`W[1]`-hard** (also for $k$, and $\ell+k$; even at $|J|=1$) | **`para-NP`-hard** (NP-hard even at $|J|=1$) | Reduction from `Balanced k-Biclique` (Theorem 1) |
| `DesAppAddBrib-NSAV` | **`W[1]`-hard** (also for $k$, and $\ell+k$; even at $|J|=1$) | **`para-NP`-hard** (NP-hard even at $|J|=1$) | Theorem 1 + unapproved dummy set $D_{\mathrm{NSAV}}$ |
| `r-DesVoteAddChgBrib-SAV` | **`W[1]`-hard** (also for $k$, and $\ell+k$; even at $|J|=1$, for every fixed $r \ge 1$ and unbounded $r$) | **`para-NP`-hard** (NP-hard even at $|J|=1$, for every fixed $r \ge 1$ and unbounded $r$) | $r=1$: Theorem 1; $r \ge 2$ & unbounded $r$: Theorem 2 (`k-Clique` on regular graphs) |
| `r-DesVoteAddChgBrib-NSAV` | **`W[1]`-hard** (also for $k$, and $\ell+k$; even at $|J|=1$, for every fixed $r \ge 1$ and unbounded $r$) | **`para-NP`-hard** (NP-hard even at $|J|=1$, for every fixed $r \ge 1$ and unbounded $r$) | $r=1$: Theorem 1; $r \ge 2$ & unbounded $r$: Theorem 2 + half-integer margin + $D_{\mathrm{NSAV}}$ |
| `r-DesVoteDelChgBrib-AV` | **Unbounded $r$ (input): `W[2]`-hard** (even at $k=1$). **Fixed $r$ (param $\ell+r$): `FPT`** (hence `FPT` in $\ell$ for each fixed $r$) | Already `FPT` (Yang 2025, `thm-vdc-av-fpt-J`) | Unbounded $r$: `Set Cover` (Theorem 3.1); fixed $r$: $|J'| \le \ell r$ + ILP (Theorem 3.2) |

*(All hardness classifications are lower bounds; membership in `W[1]` or `W[2]` is not claimed. Note that `r=0` for all vote-level problems is trivially in `P` by Lemma 0.)*

**Transparency note on arXiv:2002.00836v3:**
1. The source file `main-destructive-approval-bribery.tex` (L1409–1424) contains an unfinished, commented-out (`\hide{...}`) sketch for `r-DesVoteAddChgBrib-SAV` at $|J|=1, r=2$. That sketch lacks the $-\kappa + 2$ offset in the multiplicity of the first vote class (leaving vertex candidates tied with $p$ at $m/(n-1)$), gives no proof of correctness, omits the half-integer margin required to prevent ties under `NSAV`, and omits the dummy-candidate ceiling bound and handling of $r > 2$. Theorem 2 below gives a complete, self-contained proof covering both `SAV` and `NSAV` for every fixed $r \ge 2$ (and unbounded $r$).
2. Footnote at L619 of `main-destructive-approval-bribery.tex` states that in `NSAV` reductions it is optimal not to add unapproved dummy candidates to votes. When $r$ is part of the input and $r \ge |D_{\mathrm{NSAV}}|$, this fails (adding all of $D_{\mathrm{NSAV}}$ to a vote in $V_1$ gives $p$ a $-1$ penalty; explicitly demonstrated in [`verify.py`](verify.py) Check 6 on the triangle-free Petersen graph). Fixing $|D_{\mathrm{NSAV}}| = n'(m')^2 + \ell r$ for each fixed $r \ge 2$ — and emitting $r = 2$ when $r$ is part of the input — avoids this completely.
3. `TARGET.md` notes `W[1]`-hardness in $k$ at $|J|=1, \ell=0$; in `tab-results-summary` (L345–365) that applies only to `CCAV` and `PAV`, not to `AV`, `SAV`, or `NSAV`.

---

## Preliminaries

Recall from `main-destructive-approval-bribery.tex` L195–275:
- An election is $E = (C, V)$ where $C$ is a finite candidate set and $V$ is a finite multiset of subsets of $C$ with at least one nonempty vote. A $k$-committee is a subset $w \subseteq C$ of size $k$ ($0 \le k \le |C|$).
- For $f \in \{\mathrm{AV}, \mathrm{SAV}, \mathrm{NSAV}\}$, the committee score is additive: $\mathrm{sc}_f(w) = \sum_{c \in w} \mathrm{sc}_f(c)$, where
  $$\mathrm{sc}_{\mathrm{AV}}(c) = |\{v \in V : c \in v\}|, \qquad \mathrm{sc}_{\mathrm{SAV}}(c) = \sum_{\substack{v \in V,\, v \neq \emptyset \\ c \in v}} \frac{1}{|v|}, \qquad \mathrm{sc}_{\mathrm{NSAV}}(c) = \mathrm{sc}_{\mathrm{SAV}}(c) - \sum_{\substack{v \in V,\, v \neq C \\ c \notin v}} \frac{1}{|C| - |v|}.$$
- Winning $k$-committees are all $k$-committees maximizing $\mathrm{sc}_f(w)$ (ties included).
- `DesAppAddBrib-f` takes $((C, V), J, k, \ell)$ with $\emptyset \neq J \subseteq C$ and asks whether at most $\ell$ atomic additions $v \mapsto v \cup \{c\}$ ($c \notin v$) make every winning $k$-committee disjoint from $J$.
- `r-DesVoteAddChgBrib-f` (resp. `r-DesVoteDelChgBrib-f`) takes $((C, V), J, k, \ell, r)$ with $0 \le \ell \le |V|$ and $r \ge 0$, and asks whether at most $\ell$ distinct votes can each be modified by adding (resp. deleting) between $1$ and $r$ candidates so that every winning $k$-committee is disjoint from $J$ (deleting all candidates from a vote is permitted; cf. `thm-vdc-av-nph-r-3-k-1`, L1458).

**Lemma 0 (Additive-rule destruction criterion).** *Let $f \in \{\mathrm{AV}, \mathrm{SAV}, \mathrm{NSAV}\}$, $E = (C, V)$, $\emptyset \neq J \subseteq C$, and $1 \le k \le |C|$. No candidate in $J$ belongs to any winning $k$-committee of $E$ under $f$ if and only if $|C \setminus J| \ge k$ and the $k$-th highest $f$-score among candidates in $C \setminus J$ is strictly greater than $\max_{c \in J} \mathrm{sc}_f(c)$.*

*Proof.* ($\Leftarrow$) Let $w_0 \subseteq C \setminus J$ be $k$ candidates each with score strictly greater than $\max_{c \in J} \mathrm{sc}_f(c)$. If a $k$-committee $w$ contains some $j \in J$, then $|w \setminus \{j\}| = k - 1 < |w_0|$, so there exists $c' \in w_0 \setminus w$. The $k$-committee $(w \setminus \{j\}) \cup \{c'\}$ has strictly higher score than $w$, so $w$ is not winning.
($\Rightarrow$) Contrapositively, if $|C \setminus J| < k$, every $k$-committee intersects $J$. Otherwise, let $s$ be the $k$-th highest score in $C \setminus J$ and suppose $s \le \mathrm{sc}_f(j^*)$ for some $j^* \in J$. Take any winning $k$-committee $w$. If $w \cap J \neq \emptyset$, we are done; otherwise $w \subseteq C \setminus J$, so its lowest-scoring member $c_{\min} \in w$ has $\mathrm{sc}_f(c_{\min}) \le s \le \mathrm{sc}_f(j^*)$. Replacing $c_{\min}$ by $j^*$ produces a $k$-committee with score at least $\mathrm{sc}_f(w)$, hence another winning $k$-committee intersecting $J$. $\square$

For `NSAV` extensions we also use the following elementary bound.

**Lemma 1 (Uniform `SAV`–`NSAV` perturbation bound).** *Let $E = (C, V)$ be an election with $m' = |C|$ candidates and $n' = |V|$ votes. Let $D_{\mathrm{NSAV}}$ be a set of $n'(m')^2 + B$ new candidates disjoint from $C$ (for some integer $B \ge 0$), and let $E^* = (C \cup D_{\mathrm{NSAV}}, V')$ be any election obtained from $(C \cup D_{\mathrm{NSAV}}, V)$ by performing at most $B$ total candidate additions across all votes. Then for every candidate $x \in C \cup D_{\mathrm{NSAV}}$,*
$$0 \le \mathrm{sc}_{\mathrm{SAV}}(x; E^*) - \mathrm{sc}_{\mathrm{NSAV}}(x; E^*) \le \frac{1}{(m')^2}.$$

*Proof.* Every vote $v \in V$ satisfies $|v| \le m'$, so every vote $v' \in V'$ satisfies $|v'| \le m' + B$. With $M = |C \cup D_{\mathrm{NSAV}}| = m' + n'(m')^2 + B$, we have $M - |v'| \ge n'(m')^2 > 0$ for every $v' \in V'$. Thus each vote contributes between $0$ and $1/(n'(m')^2)$ to the negative term $\sum_{v' \in V',\, x \notin v'} 1/(M - |v'|)$, and summing over all $n'$ votes gives at most $n' / (n'(m')^2) = 1/(m')^2$. $\square$

---

## Theorem 1: `DesAppAddBrib-SAV/NSAV` and `1-DesVoteAddChgBrib-SAV/NSAV`

**Theorem 1.** *`DesAppAddBrib-SAV`, `DesAppAddBrib-NSAV`, `1-DesVoteAddChgBrib-SAV`, and `1-DesVoteAddChgBrib-NSAV` are `W[1]`-hard with respect to $\ell$, with respect to $k$, and with respect to $\ell + k$, and are `NP`-hard (hence `para-NP`-hard with respect to $|J|$). All four results hold even when $|J| = 1$.*

### Proof

We reduce from **Balanced Non-Edge Biclique**: given a bipartite graph $H = (A, B, E_H)$ and an integer $\kappa \ge 0$, decide whether there exist subsets $S \subseteq A$ and $K \subseteq B$ with $|S| = |K| = \kappa$ and $E_H(S, K) = \emptyset$. Taking the bipartite complement $\overline{H} = (A, B, (A \times B) \setminus E_H)$ gives an exact polynomial-time, parameter-preserving equivalence with **Balanced $k$-Biclique** on bipartite graphs (finding $K_{\kappa,\kappa}$), which is both `NP`-complete (Garey & Johnson 1979, GT24; if a source graph is non-bipartite, its bipartite double cover $G \times K_2$ preserves $K_{\kappa,\kappa}$ since $G$ is loopless) and `W[1]`-hard with respect to $\kappa$ (Lin, *J. ACM* 65(5):1–23, 2018, DOI `10.1145/3212622`).

Trivial instances are handled in polynomial time: if $\kappa = 0$, answer YES; if $\kappa > \min(|A|, |B|)$, answer NO; if $\kappa = 1$, answer YES iff $E_H \neq A \times B$; if $E_H = \emptyset$, answer YES iff $\min(|A|, |B|) \ge \kappa$. Henceforth assume $\kappa \ge 2$, $\min(|A|, |B|) \ge \kappa$, and $\Delta_B := \max_{b \in B} \deg_H(b) \ge 1$. Let $n = \max(|A|, |B|)$ (so $\kappa \le n$) and $\Delta = \max_{a \in A} \deg_H(a)$.

Define the positive integers
$$s = \max(\Delta + 1,\, 2\kappa + 1) \ge 5, \qquad L = 4\kappa s^2.$$
Construct an election $E = (C, V)$ as follows. Let $p$ be a single distinguished candidate, set $J = \{p\}$, $k = \kappa$, and $\ell = \kappa$. The candidate set is the disjoint union $C = B \cup \{p\} \cup D_a \cup D_0 \cup D_p \cup D_{\mathrm{pad}}$, and the vote multiset $V = V_A \cup V_{\mathrm{eq}} \cup V_p \cup V_{\mathrm{pad}}$ consists of four classes:

1. **Vertex votes $V_A$:** For each $a \in A$, create a private dummy set $D_{a,\mathrm{priv}}$ of size $s - 1 - \deg_H(a) \ge 0$, and add one vote $v(a) = \{p\} \cup N_H(a) \cup D_{a,\mathrm{priv}}$ of exact cardinality $s$. Set $D_a = \bigcup_{a \in A} D_{a,\mathrm{priv}}$.
2. **Equalization votes $V_{\mathrm{eq}}$:** Let $D_0$ be a dummy set of size $L - 1$. For each $b \in B$, add $L + 4\kappa s(\Delta_B - \deg_H(b))$ copies of the vote $\{b\} \cup D_0$ (each of size $L$). Let $n_{\mathrm{eq}} = |V_{\mathrm{eq}}|$.
3. **Target votes $V_p$:** Set $t_p = \lceil n_{\mathrm{eq}} / L \rceil + 3 \ge 4$. Create $t_p$ pairwise disjoint dummy sets $D_{p,1}, \dots, D_{p,t_p}$ each of size $L - 1$, let $D_p = \bigcup_{i=1}^{t_p} D_{p,i}$, and for each $i \in [t_p]$ add $L$ copies of the vote $\{p\} \cup D_{p,i}$ (each of size $L$).
4. **Padding votes $V_{\mathrm{pad}}$:** Set $T = \frac{|A|}{s} + t_p$, and define
   $$M_{\mathrm{num}} = 2(s+1)(|A| - \Delta_B) + 2s(s+1)(t_p - 1) - 2s - 2\kappa + 1.$$
   Since $\Delta_B \le |A|$, $t_p \ge 4$, and $s \ge 2\kappa + 1 \ge 5$, we have $M_{\mathrm{num}} \ge 6s(s+1) - 2s - (s-1) + 1 = 6s^2 + 3s + 2 > 0$. Set $q = \lceil |B| / (2s(s+1)) \rceil \ge 1$, let $D_{\mathrm{pad}}$ be a dummy set of size $2qs(s+1) - |B| \ge 0$, and add $q M_{\mathrm{num}}$ copies of the vote $B \cup D_{\mathrm{pad}}$ (each of size $2qs(s+1)$).

**Instance validity and size.** Every vote is nonempty, $|J| = 1$, $k = \kappa \le |B| < |C|$, and $\ell = \kappa \le |A| = |V_A| < |V|$. Moreover, $s \le 2n + 1$, $L = 4\kappa s^2 = O(n^3)$, $n_{\mathrm{eq}} \le n(L + 4\kappa s n) = O(n^4)$ (as $4\kappa s n = O(n^3)$), $t_p = \lceil n_{\mathrm{eq}}/L \rceil + 3 \le n + \lceil n^2/s \rceil + 3 = O(n^2/s)$ (as $4\kappa s n / L = n/s$ and $s \le 2n + 1$), $|D_p| = t_p(L-1) < |V_p| = t_p L \le n_{\mathrm{eq}} + 4L = O(n^4)$, $|D_a| \le ns = O(n^2)$, $|D_{\mathrm{pad}}| < 2s(s+1) = O(n^2)$, and $q M_{\mathrm{num}} = 2qs(s+1) \cdot \frac{M_{\mathrm{num}}}{2s(s+1)} \le (n + 2s(s+1)) \cdot T = (n + 2s(s+1)) \cdot O(n^2/s) = O(n^3/s + n^2 s) = O(n^3)$ (since $M_{\mathrm{num}}/(2s(s+1)) < T = |A|/s + t_p = O(n^2/s)$ and $5 \le s \le 2n + 1$). Hence $m' = |C| = O(n^4)$ and $n' = |V| = O(n^4)$, so the construction runs in polynomial time, and $\ell = k = \kappa$ depends only on $\kappa$.

**Initial `SAV` scores.**
- $\mathrm{sc}_{\mathrm{SAV}}(p) = \frac{|A|}{s} + \frac{t_p L}{L} = T$.
- For every $b \in B$: from $V_A$, $\frac{\deg_H(b)}{s}$; from $V_{\mathrm{eq}}$, $\frac{L + 4\kappa s(\Delta_B - \deg_H(b))}{L} = 1 + \frac{\Delta_B - \deg_H(b)}{s}$ (since $L = 4\kappa s^2$); from $V_p$, $0$; from $V_{\mathrm{pad}}$, $\frac{q M_{\mathrm{num}}}{2qs(s+1)} = \frac{M_{\mathrm{num}}}{2s(s+1)} = T - 1 - \frac{\Delta_B}{s} - \frac{1}{s+1} - \frac{\kappa}{s(s+1)} + \frac{1}{2s(s+1)}$. Summing gives
  $$\mathrm{sc}_{\mathrm{SAV}}(b) = T - \frac{1}{s+1} - \frac{\kappa}{s(s+1)} + \frac{1}{2s(s+1)}.$$
- Dummy ceilings:
  - Every $d \in D_{\mathrm{pad}}$ has $\mathrm{sc}_{\mathrm{SAV}}(d) = \frac{M_{\mathrm{num}}}{2s(s+1)} = T - 1 - \frac{\Delta_B}{s} - \frac{2s+2\kappa-1}{2s(s+1)} < T - 1$.
  - Every $d \in D_0$ has $\mathrm{sc}_{\mathrm{SAV}}(d) = \frac{n_{\mathrm{eq}}}{L} \le \lceil n_{\mathrm{eq}}/L \rceil = t_p - 3 < T - 3$.
  - Every $d \in D_p$ has $\mathrm{sc}_{\mathrm{SAV}}(d) = \frac{L}{L} = 1 \le t_p - 3 < T - 3$.
  - Every $d \in D_a$ has $\mathrm{sc}_{\mathrm{SAV}}(d) = \frac{1}{s} < T - 3$.

For `NSAV` (`DesAppAddBrib-NSAV` and `1-DesVoteAddChgBrib-NSAV`), additionally append a set $D_{\mathrm{NSAV}}$ of $n'(m')^2 + \kappa$ unapproved dummy candidates (size $O(n^{12})$, still polynomial), each having initial `SAV` score $0$. Since $m' \ge |D_0| = L - 1 = 4\kappa s^2 - 1$ and $\kappa \ge 2, s \ge 5$, we have $m' \ge 8s^2 - 1 > 4s(s+1)$ (as $4s^2 - 4s - 1 > 0$), hence by Lemma 1 (with $B = \kappa$, since at most $\kappa$ atomic additions occur in both `DesAppAddBrib` and `1-DesVoteAddChgBrib`), in every reachable election $E^*$ and for every candidate $x$,
$$0 \le \mathrm{sc}_{\mathrm{SAV}}(x; E^*) - \mathrm{sc}_{\mathrm{NSAV}}(x; E^*) \le \frac{1}{(m')^2} < \frac{1}{4s(s+1)}. \tag{1}$$

#### Forward direction ($\Rightarrow$)
Suppose $S = \{a_1, \dots, a_\kappa\} \subseteq A$ and $K = \{b_1, \dots, b_\kappa\} \subseteq B$ satisfy $E_H(S, K) = \emptyset$. For each $i \in [\kappa]$, add $b_i$ to $v(a_i)$. This uses $\kappa$ distinct votes and exactly one addition per vote, so it is a valid solution for both `DesAppAddBrib` and `1-DesVoteAddChgBrib` with budget $\ell = \kappa$.

In the resulting election $E'$, candidate $p$ appears in all $\kappa$ modified votes (each growing from size $s$ to $s + 1$), so
$$\mathrm{sc}_{\mathrm{SAV}}(p; E') = T - \kappa\left(\frac{1}{s} - \frac{1}{s+1}\right) = T - \frac{\kappa}{s(s+1)}.$$
Because $E_H(S, K) = \emptyset$, no $b_i \in K$ lies in any $v(a_j)$ ($j \in [\kappa]$); in particular $b_i \notin v(a_i)$ (so the addition is valid) and $b_i$ is not diluted in any modified vote. Adding $b_i$ to $v(a_i)$ increases its `SAV` score by $\frac{1}{s+1}$, giving
$$\mathrm{sc}_{\mathrm{SAV}}(b_i; E') - \mathrm{sc}_{\mathrm{SAV}}(p; E') = \frac{1}{2s(s+1)} > 0 \qquad \forall i \in [\kappa].$$
By Lemma 0, this destroys $\{p\}$ under `SAV`. Under `NSAV`, inequality (1) implies
$$\mathrm{sc}_{\mathrm{NSAV}}(b_i; E') - \mathrm{sc}_{\mathrm{NSAV}}(p; E') \ge \frac{1}{2s(s+1)} - \frac{1}{(m')^2} > \frac{1}{4s(s+1)} > 0 \qquad \forall i \in [\kappa],$$
so by Lemma 0 it also destroys $\{p\}$ under `NSAV`.

#### Reverse direction ($\Leftarrow$)
Suppose at most $\ell = \kappa$ atomic additions yield an election $E'$ destroying $\{p\}$ under either `SAV` or `NSAV` (note that every valid `1-DesVoteAddChgBrib` solution is a valid `DesAppAddBrib` solution with at most $\kappa$ atomic additions, so proving this for `DesAppAddBrib` establishes both problems simultaneously). By Lemma 0, there exists a subset $K \subseteq C \setminus \{p\}$ of size $\kappa$ such that $\mathrm{sc}_f(c; E') > \mathrm{sc}_f(p; E')$ for every $c \in K$, where $f \in \{\mathrm{SAV}, \mathrm{NSAV}\}$. By (1) (and trivially for `SAV`), this implies
$$\mathrm{sc}_{\mathrm{SAV}}(c; E') - \mathrm{sc}_{\mathrm{SAV}}(p; E') > -\frac{1}{4s(s+1)} \qquad \forall c \in K. \tag{2}$$

We establish five forced properties:

1. **$K \subseteq B$.** Every candidate $c \in C \setminus (B \cup \{p\})$ (including $D_{\mathrm{NSAV}}$) has initial `SAV` score strictly less than $T - 1$. Each atomic addition raises any candidate's `SAV` score by at most $\frac{1}{s+1}$ (since every vote in $V$ has size at least $s$), so after at most $\kappa$ additions, $\mathrm{sc}_{\mathrm{SAV}}(c; E') < T - 1 + \frac{\kappa}{s+1} < T - \frac{1}{2}$ (as $s \ge 2\kappa + 1 \implies \frac{\kappa}{s+1} < \frac{1}{2}$). Meanwhile, each atomic addition lowers $p$'s `SAV` score by at most $\frac{1}{s} - \frac{1}{s+1} = \frac{1}{s(s+1)}$ (since $\frac{1}{x} - \frac{1}{x+1}$ is decreasing in $x$ and all votes containing $p$ have size $\ge s$), so $\mathrm{sc}_{\mathrm{SAV}}(p; E') \ge T - \frac{\kappa}{s(s+1)} > T - \frac{1}{2(s+1)} > T - \frac{1}{4}$. Thus $\mathrm{sc}_{\mathrm{SAV}}(c; E') - \mathrm{sc}_{\mathrm{SAV}}(p; E') < -\frac{1}{4} < -\frac{1}{4s(s+1)}$, contradicting (2). Hence $K \subseteq B$.

2. **All $\kappa$ additions occur on votes in $V_A$.** Let $w$ be the number of additions performed on votes in $V_A$, and $x$ the number on $V_p \cup V_{\mathrm{eq}} \cup V_{\mathrm{pad}}$ (so $w + x \le \kappa$). Suppose for contradiction that $w \le \kappa - 1$. By the pigeonhole principle, since $|K| = \kappa$, some candidate $b^* \in K$ receives zero additions in $V_A$. Every vote in $V_{\mathrm{pad}}$ already approves all of $B$, so $b^*$ receives zero additions in $V_{\mathrm{pad}}$; every vote in $V_p \cup V_{\mathrm{eq}}$ has size $L = 4\kappa s^2$, so the remaining at most $\kappa$ additions increase $\mathrm{sc}_{\mathrm{SAV}}(b^*)$ by at most $\frac{\kappa}{L+1} < \frac{\kappa}{L} = \frac{1}{4s^2}$. Meanwhile, $p$ is not in any vote of $V_{\mathrm{eq}}$, adding to $V_{\mathrm{pad}}$ can only increase $\mathrm{sc}_{\mathrm{SAV}}(p)$, and each addition to $V_p$ lowers $\mathrm{sc}_{\mathrm{SAV}}(p)$ by at most $\frac{1}{L(L+1)}$, so
   $$\mathrm{sc}_{\mathrm{SAV}}(p) - \mathrm{sc}_{\mathrm{SAV}}(p; E') \le \frac{\kappa - 1}{s(s+1)} + \frac{\kappa}{L(L+1)} < \frac{\kappa}{s(s+1)}$$
   (since $L^2 = 16\kappa^2 s^4 > \kappa s(s+1)$). Therefore,
   $$\mathrm{sc}_{\mathrm{SAV}}(b^*; E') - \mathrm{sc}_{\mathrm{SAV}}(p; E') < -\frac{1}{s+1} + \frac{1}{2s(s+1)} + \frac{1}{4s^2} = \frac{-(4s^2 - 3s - 1)}{4s^2(s+1)} \le -\frac{1}{2(s+1)},$$
   since $4s^2 - 3s - 1 - 2s^2 = 2s^2 - 3s - 1 > 0$ for all $s \ge 2$. This contradicts (2). Hence $w = \kappa$ and $x = 0$.

3. **Each $b \in K$ receives exactly one addition.** If some $b^* \in K$ received zero additions in $V_A$, the exact same bound as in Step 2 (with zero gain for $b^*$) yields $\mathrm{sc}_{\mathrm{SAV}}(b^*; E') - \mathrm{sc}_{\mathrm{SAV}}(p; E') < -\frac{1}{s+1} + \frac{1}{2s(s+1)} < -\frac{1}{4s(s+1)}$, contradicting (2). Since $|K| = \kappa$ and only $\kappa$ additions occur in total, each $b \in K$ receives exactly one addition, and no candidate outside $K$ receives any addition.

4. **All $\kappa$ additions modify distinct votes in $V_A$.** Let $v(a_1), \dots, v(a_t) \in V_A$ be the distinct modified votes, receiving $c_1, \dots, c_t \ge 1$ additions respectively with $\sum_{q=1}^t c_q = \kappa$. For each $q$, candidate $p$'s score drops by $\frac{1}{s} - \frac{1}{s+c_q} = \frac{c_q}{s(s+c_q)} \le \frac{c_q}{s(s+1)}$. Suppose some vote $v(a_j)$ has $c_j \ge 2$, and let $b \in K$ be a candidate added to $v(a_j)$. By Step 3, $b$ receives no other addition, so its score increases by at most $\frac{1}{s+c_j}$, while $p$'s score decreases by at most $\frac{c_j}{s(s+c_j)} + \frac{\kappa - c_j}{s(s+1)}$. Hence
   $$\mathrm{sc}_{\mathrm{SAV}}(b; E') - \mathrm{sc}_{\mathrm{SAV}}(p; E') \le \frac{1}{2s(s+1)} - \left(\frac{1}{s+1} - \frac{1}{s+c_j} + \frac{c_j}{s(s+1)} - \frac{c_j}{s(s+c_j)}\right).$$
   The parenthesized quantity simplifies identically to
   $$\frac{c_j - 1}{(s+1)(s+c_j)} + \frac{c_j(c_j - 1)}{s(s+1)(s+c_j)} = \frac{(c_j - 1)(s + c_j)}{s(s+1)(s+c_j)} = \frac{c_j - 1}{s(s+1)}.$$
   Since $c_j \ge 2$, we obtain $\mathrm{sc}_{\mathrm{SAV}}(b; E') - \mathrm{sc}_{\mathrm{SAV}}(p; E') \le -\frac{1}{2s(s+1)}$, contradicting (2). Thus $t = \kappa$ and $c_1 = \dots = c_\kappa = 1$.

5. **$E_H(S, K) = \emptyset$ where $S = \{a_1, \dots, a_\kappa\}$.** Suppose some $b \in K$ belongs to some $v(a_j)$ with $j \in [\kappa]$. Then on vote $v(a_j)$ (size $s \to s + 1$), $b$ loses $\frac{1}{s(s+1)}$, matching $p$'s loss on $v(a_j)$; on the unique vote $v(a_i)$ ($i \neq j$) to which $b$ is added, $b$ gains $\frac{1}{s+1}$ while $p$ loses $\frac{1}{s(s+1)}$; on the remaining $\kappa - 2$ modified votes, $p$ loses $\frac{\kappa - 2}{s(s+1)}$ and $b$ gains nothing. Therefore $\mathrm{sc}_{\mathrm{SAV}}(b; E') - \mathrm{sc}_{\mathrm{SAV}}(p; E') \le \frac{1}{2s(s+1)} - \frac{1}{s(s+1)} = -\frac{1}{2s(s+1)}$, contradicting (2).

Thus $|S| = |K| = \kappa$ and $E_H(S, K) = \emptyset$, completing the proof. $\square$

---

## Theorem 2: `r-DesVoteAddChgBrib-SAV/NSAV` for All $r \ge 2$

**Theorem 2.** *For every fixed integer $r \ge 2$ — and hence also when $r$ is part of the input (by emitting $r = 2$) — `r-DesVoteAddChgBrib-SAV` and `r-DesVoteAddChgBrib-NSAV` are `W[1]`-hard with respect to $\ell$, with respect to $k$, and with respect to $\ell + k$, and are `NP`-hard (hence `para-NP`-hard with respect to $|J|$). All results hold even when $|J| = 1$.*

### Proof

We reduce from `k-Clique` restricted to regular graphs, which is both `NP`-complete and `W[1]`-hard with respect to $\kappa$ (Cai, *Comput. J.* 51(1):102–121, 2008, DOI `10.1093/comjnl/bxm086`; Downey & Fellows, *Theor. Comput. Sci.* 141(1–2):109–131, 1995, DOI `10.1016/0304-3975(94)00097-3`). Let $(G_0, \kappa)$ be an instance where $G_0$ is a $d$-regular simple graph. If $\kappa \le 2$, solve directly in polynomial time; if $d < \kappa - 1$, answer NO. Henceforth assume $\kappa \ge 3$ and $d \ge \kappa - 1$ (so $|V(G_0)| \ge d + 1 \ge \kappa \ge 3$).

Replace $G_0$ with $G = (U, A)$ consisting of $2\kappa^2$ vertex-disjoint copies of $G_0$. Since $K_\kappa$ is connected, $G$ has a $\kappa$-clique iff $G_0$ does; moreover $G$ remains $d$-regular with $n := |U| \ge 6\kappa^2$, $m := |A| = nd/2 \ge n \ge 6\kappa^2$, and setting $\ell = \binom{\kappa}{2}$ yields both $m > \ell + 2$ and
$$m - d = \frac{d(n - 2)}{2} \ge n - 2 \ge 6\kappa^2 - 2 > \frac{\kappa(\kappa - 1)}{2} - \kappa + 3 = \ell - \kappa + 3.$$

Fix an integer $r \ge 2$ (take $r = 2$ if $r$ is part of the input). Construct $E = (C, V)$ with $C = U \cup \{p\} \cup D$, where $|D| = 2n^2 - 3n > 0$ (so $|U \cup D| = 2n(n-1)$ and $m' := |C| = 2n^2 - 2n + 1$). Set $J = \{p\}$, $k = \kappa$, and $\ell = \binom{\kappa}{2}$. The vote multiset $V = V_1 \cup V_A$ consists of:
1. $V_1$: $2n(d - \kappa + 2) - n = n(2(d - \kappa + 1) + 1) \ge n$ copies of $U \cup D$ (each of size $2n(n-1)$).
2. $V_A$: for each edge $e = \{u, u'\} \in A$, one vote $v(e) = (U \setminus \{u, u'\}) \cup \{p\}$ (each of size $n - 1$).

Clearly every vote is nonempty, $|J| = 1$, $k = \kappa \le |U| < |C|$, $\ell < m = |V_A| < |V|$, $m' = O(n^2)$, and $n' := |V| = O(n^2)$, so construction is polynomial and $\ell = \binom{\kappa}{2}, k = \kappa$ depend only on $\kappa$.

**Initial `SAV` scores.**
- $\mathrm{sc}_{\mathrm{SAV}}(p) = \frac{m}{n - 1}$.
- For each $u \in U$: $\mathrm{sc}_{\mathrm{SAV}}(u) = \frac{2n(d-\kappa+2)-n}{2n(n-1)} + \frac{m-d}{n-1} = \frac{m - \kappa + 2}{n - 1} - \frac{1}{2(n - 1)}$.
- For each $w \in D$: $\mathrm{sc}_{\mathrm{SAV}}(w) = \frac{d - \kappa + 2}{n - 1} - \frac{1}{2(n - 1)}$.

For `NSAV`, append a set $D_{\mathrm{NSAV}}$ of $n'(m')^2 + \ell r$ unapproved dummy candidates (polynomial for fixed $r$, and for unbounded $r$ since we emit $r = 2$). Because at most $\ell$ votes are modified by at most $r$ additions each, at most $B = \ell r$ total additions occur, so by Lemma 1, in every reachable election $E^*$ and for every candidate $x$,
$$0 \le \mathrm{sc}_{\mathrm{SAV}}(x; E^*) - \mathrm{sc}_{\mathrm{NSAV}}(x; E^*) \le \frac{1}{(m')^2} < \frac{1}{4(n - 1)} \tag{3}$$
(since $m' = 2n^2 - 2n + 1 > 2n$ for $n \ge 2$).

**Exact cancellation identity.** Suppose an edge vote $v(e)$ ($e = \{u, u'\}$, size $n - 1$) is modified by adding any nonempty subset $Q \subseteq \{u, u'\} \cup D \cup D_{\mathrm{NSAV}}$ with $1 \le |Q| \le r$. Writing $s' = n - 1 + |Q|$, candidate $p$ shifts by $\frac{1}{s'} - \frac{1}{n-1}$, every unadded candidate $x \notin Q$ present in $v(e)$ shifts by $\frac{1}{s'} - \frac{1}{n-1}$, every unadded candidate not in $v(e)$ shifts by $0$, and every added candidate $c \in Q$ shifts by $\frac{1}{s'}$. Hence, independently of $|Q|$:
$$\Delta\big(\mathrm{sc}_{\mathrm{SAV}}(c) - \mathrm{sc}_{\mathrm{SAV}}(p)\big) = \begin{cases} \frac{1}{n - 1} & \text{if } c \in Q, \\ 0 & \text{if } c \in U \setminus \{u, u'\}, \\ \frac{1}{n - 1} - \frac{1}{s'} & \text{if } c \in (\{u, u'\} \cup D \cup D_{\mathrm{NSAV}}) \setminus Q. \end{cases} \tag{4}$$
Notice that in the third case ($c \notin v(e) \cup Q$), we have $0 < \frac{1}{n - 1} - \frac{1}{s'} < \frac{1}{n - 1}$; thus on every modified edge vote $v(e)$, every vertex $u \in U$ increases its `SAV` gap over $p$ by at most $\frac{1}{n-1}$ if $u \in e$ and by $0$ if $u \notin e$, and every dummy $w \in D \cup D_{\mathrm{NSAV}}$ increases its `SAV` gap over $p$ by at most $\frac{1}{n-1}$.

#### Forward direction ($\Rightarrow$)
Suppose $K \subseteq U$ is a $\kappa$-clique in $G$, and let $A' = \{e \in A : e \subseteq K\}$, so $|A'| = \binom{\kappa}{2} = \ell$. For each $e = \{u, u'\} \in A'$, add $\{u, u'\}$ to $v(e)$ (Hamming distance $2 \le r$). By (4), each $u \in K$ belongs to $\kappa - 1$ edges in $A'$, so its `SAV` gap over $p$ increases by $\frac{\kappa - 1}{n - 1}$, yielding
$$\mathrm{sc}_{\mathrm{SAV}}(u; E') - \mathrm{sc}_{\mathrm{SAV}}(p; E') = \frac{1}{2(n - 1)} > 0 \qquad \forall u \in K.$$
By Lemma 0, $\{p\}$ is destroyed under `SAV`. By (3), $\mathrm{sc}_{\mathrm{NSAV}}(u; E') - \mathrm{sc}_{\mathrm{NSAV}}(p; E') \ge \frac{1}{2(n-1)} - \frac{1}{(m')^2} > \frac{1}{4(n-1)} > 0$ for all $u \in K$, so $\{p\}$ is destroyed under `NSAV` as well.

#### Reverse direction ($\Leftarrow$)
Suppose modifying at most $\ell$ votes yields $E'$ destroying $\{p\}$ under $f \in \{\mathrm{SAV}, \mathrm{NSAV}\}$. Let $V'_1 \subseteq V_1$ and $\{v(e) : e \in A'\}$ ($A' \subseteq A$) be the modified votes, with $|V'_1| + |A'| \le \ell$. By Lemma 0 and (3), there is a set $K \subseteq C \setminus \{p\}$ of size $\kappa$ with
$$\mathrm{sc}_{\mathrm{SAV}}(c; E') - \mathrm{sc}_{\mathrm{SAV}}(p; E') > -\frac{1}{4(n - 1)} \qquad \forall c \in K. \tag{5}$$

On every vote $v \in V'_1$, $v = U \cup D$ already contains all of $U \cup D$, so any `VoteAddChg` adds a nonempty subset of $\{p\} \cup D_{\mathrm{NSAV}}$. Thus on $v \in V'_1$: $\Delta\mathrm{sc}_{\mathrm{SAV}}(p) \ge 0$; $\Delta\mathrm{sc}_{\mathrm{SAV}}(c) < 0$ for every $c \in U \cup D$; and $\Delta\mathrm{sc}_{\mathrm{SAV}}(w) \le \frac{1}{2n(n-1)+1} < \frac{1}{n-1}$ for every $w \in D_{\mathrm{NSAV}}$.

Combining with (4) across all $|V'_1| + |A'| \le \ell$ modified votes:
- For every $w \in D$: $\mathrm{sc}_{\mathrm{SAV}}(w; E') - \mathrm{sc}_{\mathrm{SAV}}(p; E') \le \frac{d - m - \kappa + 3/2 + \ell}{n - 1} < -\frac{3}{2(n - 1)}$ (since $m - d > \ell - \kappa + 3$), violating (5).
- For every $w \in D_{\mathrm{NSAV}}$: $\mathrm{sc}_{\mathrm{SAV}}(w; E') - \mathrm{sc}_{\mathrm{SAV}}(p; E') \le \frac{\ell - m}{n - 1} < -\frac{2}{n - 1}$ (since $m > \ell + 2$), violating (5).
- Therefore $K \subseteq U$.
- For every $u \in K$, let $d_{A'}(u) = |\{e \in A' : u \in e\}|$. By (4) (noting $\frac{1}{n-1} - \frac{1}{s'} < \frac{1}{n-1}$ even if $u \notin Q$) and the negative effect of $V'_1$,
  $$\mathrm{sc}_{\mathrm{SAV}}(u; E') - \mathrm{sc}_{\mathrm{SAV}}(p; E') \le \frac{d_{A'}(u) - \kappa + 3/2}{n - 1}.$$
  By (5), $d_{A'}(u) - \kappa + \frac{3}{2} > -\frac{1}{4}$, so $d_{A'}(u) > \kappa - \frac{7}{4}$. Since $d_{A'}(u) \in \mathbb{Z}$, we have $d_{A'}(u) \ge \kappa - 1$ for every $u \in K$.

Finally, double counting incidences between $K$ and $A'$ gives
$$\kappa(\kappa - 1) \le \sum_{u \in K} d_{A'}(u) \le 2|A'| \le 2\ell = \kappa(\kappa - 1).$$
Equality holds throughout: $|A'| = \binom{\kappa}{2}$ (forcing $|V'_1| = 0$), every edge in $A'$ has both endpoints in $K$, and $(K, A')$ is a simple graph on $\kappa$ vertices with $\binom{\kappa}{2}$ edges, i.e., $K$ is a $\kappa$-clique in $G$. $\square$

---

## Theorem 3: `r-DesVoteDelChgBrib-AV` Parameterized by $\ell$

The definition of `r-DesVoteDelChgBrib-AV` (`main-destructive-approval-bribery.tex` L265) lists $r$ as part of the input, whereas `thm-vdc-av-nph-r-3-k-1` (L1451) states results for fixed constants $r \ge 3$. We resolve **both** interpretations completely.

### Theorem 3.1 (Unbounded $r$: `W[2]`-hardness)

**Theorem 3.1.** *When $r$ is part of the input, `r-DesVoteDelChgBrib-AV` is `W[2]`-hard with respect to $\ell$, even when $k = 1$.*

*Proof.* Reduce from `Set Cover`: given a finite universe $U$, a collection $\mathcal{S}$ of subsets of $U$, and an integer $\kappa \ge 0$, decide whether some $\mathcal{S}' \subseteq \mathcal{S}$ with $|\mathcal{S}'| \le \kappa$ covers $U$. (`Set Cover` is `W[2]`-hard w.r.t. $\kappa$ via the immediate parameter-preserving reduction from `Dominating Set`, $U = V(G)$ and $\mathcal{S} = \{N_G[v] : v \in V(G)\}$; Downey & Fellows, *SIAM J. Comput.* 24(4):873–921, 1995, DOI `10.1137/s0097539792228228`.)

Handle trivial cases in polynomial time: if $\kappa = 0$, answer YES iff $U = \emptyset$; if some $u \in U$ belongs to no set in $\mathcal{S}$, answer NO; delete empty sets from $\mathcal{S}$; if $\kappa \ge |\mathcal{S}|$, answer YES. Hence assume $|U| \ge 1$, $\emptyset \notin \mathcal{S}$, $\deg_{\mathcal{S}}(u) := |\{S \in \mathcal{S} : u \in S\}| \ge 1$ for all $u \in U$, and $1 \le \kappa < |\mathcal{S}|$. Let $M = \max_{u \in U} \deg_{\mathcal{S}}(u) \ge 1$.

Construct $I = ((C, V), J, k, \ell, r)$ with $C = U \cup \{p\}$ ($p \notin U$), $J = U$, $k = 1$, $\ell = \kappa$, and $r = \max_{S \in \mathcal{S}} |S|$. The vote multiset $V$ contains:
- $M$ copies of $\{p\}$;
- one vote $v(S) = S$ for each $S \in \mathcal{S}$ (treating $\mathcal{S}$ as a multiset if duplicates exist);
- $M - \deg_{\mathcal{S}}(u)$ copies of $\{u\}$ for each $u \in U$.

Every vote is nonempty, $J \neq \emptyset$, $k = 1 \le |C|$, $\ell = \kappa < |\mathcal{S}| < |V|$, and every candidate in $C$ has initial `AV` score $M$. Construction takes polynomial time and $\ell = \kappa$.

($\Rightarrow$) Given a cover $\mathcal{S}' \subseteq \mathcal{S}$ of size at most $\kappa$, delete all candidates from $v(S)$ for each $S \in \mathcal{S}'$ (at most $\ell = \kappa$ votes, each losing $|S| \le r$ candidates). Then $\mathrm{sc}_{\mathrm{AV}}(p; E') = M$, while every $u \in U$ loses at least one approval and has $\mathrm{sc}_{\mathrm{AV}}(u; E') \le M - 1 < M$. By Lemma 0, $\{p\}$ is the unique winner.

($\Leftarrow$) Suppose modifying a submultiset $V' \subseteq V$ of at most $\ell = \kappa$ votes yields $E'$ in which $p$ is the unique winner. Let $t \ge 0$ be the number of $\{p\}$-votes in $V'$, and let $V'_{\mathrm{rest}}$ be the remaining votes in $V'$ (so $|V'_{\mathrm{rest}}| \le \kappa - t$). Then $\mathrm{sc}_{\mathrm{AV}}(p; E') = M - t$, so by Lemma 0 every $u \in U$ must satisfy $\mathrm{sc}_{\mathrm{AV}}(u; E') \le M - t - 1$. Since each $u \in U$ starts with score $M$ and votes in $V'_{\mathrm{rest}}$ are the only votes containing $u$, every $u \in U$ must belong to at least $t + 1 \ge 1$ votes in $V'_{\mathrm{rest}}$. Build $\mathcal{S}' \subseteq \mathcal{S}$ by taking $S$ for each $v(S) \in V'_{\mathrm{rest}}$, and for each dummy vote $\{u\} \in V'_{\mathrm{rest}}$ choosing any set $S_u \in \mathcal{S}$ containing $u$ (exists since $\deg_{\mathcal{S}}(u) \ge 1$). Then $|\mathcal{S}'| \le |V'_{\mathrm{rest}}| \le \kappa - t \le \kappa$ and $\mathcal{S}'$ covers $U$. $\square$

### Theorem 3.2 (Fixed $r$: `FPT` in $\ell + r$)

**Theorem 3.2.** *`r-DesVoteDelChgBrib-AV` is `FPT` with respect to $\ell + r$, and in particular `FPT` with respect to $\ell$ for every fixed constant $r \ge 0$.*

*Proof.* Let $I = ((C, V), J, k, \ell, r)$ be an instance of `r-DesVoteDelChgBrib-AV`. If $k = 0$, return YES; if $|C \setminus J| < k$, return NO. Otherwise, let $s$ be the $k$-th highest `AV` score in $E = (C, V)$ among candidates in $C \setminus J$, and let $J' = \{c \in J : \mathrm{sc}_{\mathrm{AV}}(c; E) \ge s\}$. If $J' = \emptyset$, return YES (Lemma 0). If $s = 0$ or $r = 0$, return NO (since no candidate's score can drop below $0$, and $r = 0$ forbids edits).

**Claim.** *$I$ is a YES-instance iff there exists a submultiset $V' \subseteq V$ of at most $\ell$ votes from each of which we can delete between $1$ and $r$ candidates of $J'$ so that every $c \in J'$ loses at least $d(c) := \mathrm{sc}_{\mathrm{AV}}(c; E) - s + 1$ approvals.*

*Proof of Claim.* ($\Leftarrow$) Applying those deletions leaves all scores in $C \setminus J$ unchanged (so the $k$-th highest score in $C \setminus J$ remains $s$), leaves every $c \in J \setminus J'$ at score $\le s - 1$, and reduces every $c \in J'$ to score $\le s - 1$. By Lemma 0, $I$ is a YES-instance.
($\Rightarrow$) Given a feasible solution modifying $V' \subseteq V$ ($|V'| \le \ell$), deletions only weakly decrease scores in $C \setminus J$, so the $k$-th highest score $s'$ in $C \setminus J$ after modification satisfies $s' \le s$. By Lemma 0, every $c \in J'$ finishes with score $\le s' - 1 \le s - 1$, so it is deleted from at least $d(c)$ votes in $V'$. Restricting the deletion on each $v \in V'$ to $J'$ (and dropping votes whose restricted deletion is empty) keeps $|V'| \le \ell$, deletes between $1$ and $r$ candidates of $J'$ per vote, and still removes $c$ from at least $d(c)$ votes for every $c \in J'$. $\square$

Each modified vote deletes at most $r$ candidates of $J'$, so the condition of the Claim requires
$$\sum_{c \in J'} d(c) \le \ell r.$$
If this fails, return NO immediately. Otherwise, since $d(c) \ge 1$ for every $c \in J'$, we have $|J'| \le \ell r$.

Now apply the ILP formulation of `thm-vdc-av-fpt-J` (Yang 2025, L1573) restricted to $J'$: for each $A \subseteq J'$, let $n(A) = |\{v \in V : v \cap J' = A\}|$. For each $A \subseteq J'$ and each $B \subseteq A$ with $1 \le |B| \le r$, introduce a variable $x_{A, B} \in \mathbb{Z}_{\ge 0}$ representing the number of votes with $v \cap J' = A$ from which precisely $B$ is deleted, subject to:
1. $\sum_{A \subseteq J'} \sum_{B \subseteq A,\, 1 \le |B| \le r} x_{A, B} \le \ell$;
2. $\sum_{B \subseteq A,\, 1 \le |B| \le r} x_{A, B} \le n(A)$ for every $A \subseteq J'$;
3. $\sum_{A \subseteq J'} \sum_{B \subseteq A,\, c \in B,\, 1 \le |B| \le r} x_{A, B} \ge d(c)$ for every $c \in J'$.

By the Claim, $I$ is a YES-instance iff this ILP is feasible. Each element of $J'$ belongs to $A \setminus B$, to $B$, or to neither, so the number of variables is at most $3^{|J'|} - 2^{|J'|} \le 3^{\ell r}$, the number of constraints is at most $1 + 2^{\ell r} + \ell r$, and all coefficients are in $\{0, 1\}$ with right-hand sides bounded by $|V|$. By Lenstra's theorem (Lenstra, *Math. Oper. Res.* 8(4):538–548, 1983, DOI `10.1287/moor.8.4.538`), feasibility is decidable in time $g(\ell r) \cdot |I|^{O(1)}$ for a computable function $g$, proving fixed-parameter tractability with respect to $\ell + r$. $\square$

---

## Verification Summary

Running `.venv/bin/python targets/yang-2002.00836-desappadd-sav-param/verify.py` (AST-checked: 0 float constants, 0 `float()` calls, exit code 0) executes six exact-arithmetic checks:

1. **Check 1 (Lemma 0):** 480 exact committee-enumeration comparisons across `AV`, `SAV`, `NSAV` ($m \in \{3..6\}$, $k \in \{0..m\}$, random votes including empty votes) plus explicit tie cases.
2. **Check 2 (Theorem 1):** 7 `Balanced Non-Edge Biclique` instances ($\kappa \in \{2, 3\}$, asymmetric degrees), verifying exact initial `SAV` and `NSAV` scores, dummy ceilings, `NSAV` bound $(1) < 1/(4s(s+1))$, the closed-form $c_j$ identity for all $c_j \in [\kappa]$, Pigeonhole cheating bounds for $V_p, V_{\mathrm{eq}}, V_{\mathrm{pad}}$, literal witness execution under both `SAV` and `NSAV`, and exhaustive $\kappa = 2$ search over all valid `AppAdd` pairs on $V_A$ (including dummies).
3. **Check 3 (Theorem 2):** 6 $d$-regular instances (`2xK4`, `Petersen`, `2xK33`, plus a full $2\kappa^2$-replicated `K4` instance) for $r \in \{2, 3, 4\}$, verifying exact initial scores, cancellation identity (4) for all $(a, q)$ with $1 \le a + q \le r$, dummy ceilings, literal `SAV` and `NSAV` witness checks on compact YES instances, and exhaustive $|A'| \le 3$ checks on NO instances.
4. **Check 4 (Theorem 3.1):** 6 `Set Cover` instances (including duplicate sets and asymmetric degrees) checked by exhaustive brute force over all $\le \ell$ vote subsets and all nonempty deletion subsets of size $\le r$ (including deleting $p$).
5. **Check 5 (Theorem 3.2):** 18 random instances ($r \in \{0..3\}, k \in \{0..m\}, \ell \in \{0..2\}$) plus 4 explicit edge cases ($|C \setminus J| < k$, $s = 0$, $r = 0$, $\sum d(c) > \ell r$) comparing the reduced $|J'| \le \ell r$ ILP solver against unrestricted brute-force `r-DesVoteDelChgBrib-AV`.
6. **Check 6 (`NSAV` unbounded-$r$ caveat):** Demonstrates on the triangle-free Petersen instance that if $r \ge |D_{\mathrm{NSAV}}| = 1{,}474{,}251$, adding all of $D_{\mathrm{NSAV}}$ to a single vote in $V_1$ gives $\Delta_{\mathrm{NSAV}}(p) = -1474251/1474252$ vs. $\Delta_{\mathrm{NSAV}}(u) = -491417/88465860$, making all $10$ vertices beat $p$ — confirming why our proof sets $|D_{\mathrm{NSAV}}| = n'(m')^2 + \ell r$ for fixed $r$ and emits $r = 2$ when $r$ is part of the input.
