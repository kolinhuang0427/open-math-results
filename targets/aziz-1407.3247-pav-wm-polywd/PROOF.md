# Proof: PAV Single-Manipulator Winner Manipulation Is NP-Hard Even with Polynomial-Time Winner Determination

## Theorem

**Theorem.** *There exists a polynomial-time recognizable family $\mathcal{F}$ of unweighted Proportional Approval Voting ($\mathrm{PAV}$) instances $(C, A, k)$ such that:*
1. *(Tractable underlying $\mathrm{WD}$.)* *For every $(C, A, k) \in \mathcal{F}$, the instance has a **strict, unique** winning $k$-committee $Q \subseteq C$ (strictly exceeding the $\mathrm{PAV}$ score of every other $k$-committee), and $Q$ is computable in polynomial time (in fact, in $O(|C| + |A|)$ time).*
2. *(Hard single-manipulator $\mathrm{WM}$.)* *Given $(C, A, k) \in \mathcal{F}$ and a preferred candidate $p \in C$, deciding whether a single manipulator ($j = 1$) can cast an approval ballot $A_m \subseteq C$ such that $p$ lies in the winning $k$-committee of $(C, A \cup \{A_m\}, k)$ is **$\mathrm{NP}$-hard**.*

*Moreover, in every YES instance of the reduction, a suitable ballot $A_m$ (with $p \in A_m$) makes a committee $W^* \ni p$ the **strict, unique** winning $k$-committee of $(C, A \cup \{A_m\}, k)$; and in every NO instance, for **every** ballot $A_m \subseteq C$, **every** $k$-committee containing $p$ has strictly smaller $\mathrm{PAV}$ score than $Q$. Hence the theorem holds simultaneously for unique-winner semantics, co-winner semantics, and **every** tie-breaking rule (including adversarial tie-breaking against $p$).*

*(This confirms the conjecture of Aziz, Gaspers, Gudmundsson, Mackenzie, Mattei & Walsh, `arXiv:1407.3247v1`, `av1.tex` L970–974 and the intended theorem at L991–995.)*

**Explicit non-claim:** The theorem ensures `WD` is polynomial-time computable for the *underlying* instance $(C, A, k)$ (matching `av1.tex` L973 verbatim: *"even if WD is polynomial-time computable for the underlying $\pav$ instance"*). It does **not** claim that `WD` remains in $\mathrm{P}$ for $(C, A \cup \{A_m\}, k)$ for arbitrary ballots $A_m$, nor does it prove membership in $\mathrm{NP}$ (the general decision problem `WM` for $\mathrm{PAV}$ lies in $\Sigma_2^{\mathrm{P}}$).

---

## Proof

We give a polynomial-time many-one reduction from \textsc{Independent Set} (Garey & Johnson 1979): given a simple undirected graph $G = (V, E)$ with $n = |V|$ vertices and an integer $s$, decide whether $G$ contains an independent set of size $s$.

### Harmonic Score Preliminaries

Recall $r(0) = 0$ and $r(m) = H_m = \sum_{i=1}^m \frac{1}{i}$ for $m \ge 1$. For every integer $m \ge 1$:
- $r(m) \le m$ (since each term $\frac{1}{i} \le 1$),
- $r(m)$ is strictly increasing ($r(m) - r(m-1) = \frac{1}{m} > 0$),
- for any ballot $b$ of size $1$, $r(|b \cap W|) = |b \cap W|$,
- for any ballot $b$ of size $2$, $r(|b \cap W|) = |b \cap W| - \frac{1}{2}\mathbf{1}[b \subseteq W]$.

Consequently, for any profile $A_0$ consisting exclusively of ballots of size $1$ and $2$, writing $\mathrm{wt}_{A_0}(c) = |\{b \in A_0 : c \in b\}|$ (counted with voter multiplicity) and $P_{A_0}(W) = |\{b \in A_0 : |b| = 2 \text{ and } b \subseteq W\}|$, we have the exact identity:
$$\mathrm{PAV}_{A_0}(W) = \sum_{c \in W} \mathrm{wt}_{A_0}(c) - \frac{1}{2} P_{A_0}(W). \tag{1}$$

### Construction

Handle boundary cases directly by mapping them to fixed instances of the construction below (always yielding $t \ge 4$):
- If $s \le 0$: replace $(G, s)$ with the trivial YES instance $(G_0, s_0) = ((\{v_0, v_1, v_2\}, \emptyset), 3)$.
- If $s > n$ (which also covers $n = 0, s \ge 1$): replace $(G, s)$ with the trivial NO instance $(G_0, s_0) = (K_4, 3)$.
- If $s \in \{1, 2\}$: decide directly in $O(n^2)$ time (check for a vertex if $s = 1$, or a non-edge if $s = 2$) and output $((\{v_0, v_1, v_2\}, \emptyset), 3)$ on YES or $(K_4, 3)$ on NO.

Now assume $3 \le s \le n$. Set $t := s + 1$ (so $t \ge 4$ and $n \ge t - 1 \ge 3$), let $\Delta := \max(\max_{v \in V} \deg_G(v), 1)$, and set
$$M := 4t, \qquad B := M(\Delta + n + t).$$

Define the candidate set $C$ (committee size $k := t$, preferred candidate $p$):
- $Q = \{q_1, \ldots, q_t\}$ ($t$ "champion" candidates),
- $V = \{v_1, \ldots, v_n\}$ (one candidate per vertex of $G$),
- $p$ (one preferred candidate),
- $D = \bigsqcup_{v \in V} D_v$, where $|D_v| = \Delta - \deg_G(v)$ (dummy candidates, as in `av1.tex` L425–427).

Define the unweighted approval profile $A = A_0 \cup \{v_q\}$ (a multiset of ballots; $A_0$ is the union of the following ballots, each of size $1$ or $2$):
1. **$M$ copies of the graph profile $\mathcal{A}_G$:**
   - For each edge $\{u, v\} \in E$, $M$ voters approving $\{u, v\}$.
   - For each $v \in V$ and each dummy $d \in D_v$, $M$ voters approving $\{v, d\}$.
2. **$M$ copies of cross-edges between $Q$ and $V \cup \{p\}$:**
   - For each $q \in Q$ and each $v \in V$, $M$ voters approving $\{q, v\}$.
   - For each $q \in Q$, $M$ voters approving $\{p, q\}$.
3. **Equalizing singleton ballots:**
   - For each $q \in Q$, $M(\Delta + t - 1)$ voters approving $\{q\}$.
   - For each $v \in V$, $M n$ voters approving $\{v\}$.
   - For $p$, $M(\Delta + n)$ voters approving $\{p\}$.
4. **One strict tie-breaking ballot $v_q$:**
   - $1$ voter approving $Q' := \{q_1, \ldots, q_{t-1}\}$ (size $t - 1 \ge 1$).

*(Note: all multiplicities are nonnegative integers since $\Delta \ge \deg_G(v)$, $\Delta \ge 1$, $n \ge 1$, and $t \ge 2$.)*

**Polynomial size:** $|C| = t + n + 1 + \sum_{v \in V}(\Delta - \deg_G(v)) \le (n+1) + n + 1 + n^2 = O(n^2)$. Since $M = 4t \le 4(n+1)$ and $\Delta \le \max(n-1, 1)$, the total number of unweighted voters is
$$|A| = M\bigl(|E| + n\Delta - 2|E| + tn + t + t(\Delta+t-1) + n^2 + \Delta + n\bigr) + 1 = O(n^3).$$
Thus $(C, A, k = t, p)$ is constructed in polynomial time (even with unweighted voters in unary).

**Exact candidate weights in $A_0$:**
- Each $q \in Q$: $\mathrm{wt}_{A_0}(q) = M(n + 1 + (\Delta + t - 1)) = M(\Delta + n + t) = B$.
- Each $v \in V$: $\mathrm{wt}_{A_0}(v) = M(\deg_G(v) + (\Delta - \deg_G(v)) + t + n) = M(\Delta + n + t) = B$.
- $p$: $\mathrm{wt}_{A_0}(p) = M(t + (\Delta + n)) = M(\Delta + n + t) = B$.
- Each dummy $d \in D$: $\mathrm{wt}_{A_0}(d) = M$.

Notice that $B - M = M(\Delta + n + t - 1) \ge 4t(1 + 1 + 2 - 1) = 12t$.

---

### Definition & Tractability of the Family $\mathcal{F}$

Let $\mathcal{F}$ be the set of all tuples $(C, A, t)$ constructed as above from any simple graph $G = (V, E)$ with $n \ge 3$ and any integer $t \in \{4, \ldots, n + 1\}$ (with $p$ and $Q$ labeled canonically, or equivalently with $Q$ identified in $O(|C| + |A|)$ time as the unique set of $t$ candidates having total weight $B$ in $A_0$ that share no size-$2$ ballot with one another and contain the unique size-$(t-1)$ ballot $v_q$ — in fact, even without labels, $v_q$ uniquely identifies $Q' = Q \setminus \{q_t\}$, and $q_t$ is the unique candidate outside $Q'$ that shares no size-$2$ ballot with $Q'$ and has $\mathrm{wt}_{A_0}(q_t) > M$!).

**Claim 1 (`WD` is polynomial-time on $\mathcal{F}$).** *For every $(C, A, t) \in \mathcal{F}$, the committee $Q$ is the **strict, unique** $\mathrm{PAV}$-winning $t$-committee, with score $\mathrm{PAV}_A(Q) = Bt + H_{t-1}$, and is computable in $O(|C| + |A|)$ time (hence $\mathcal{F}$ is also recognizable in polynomial time).*

*Proof of Claim 1.* Since $Q$ is an independent set of size-$2$ ballots in $A_0$, each $q \in Q$ has weight $B$, and $|Q \cap Q'| = t - 1$, equation (1) yields $\mathrm{PAV}_A(Q) = Bt + H_{t-1}$.

Let $W \subseteq C$ be any $t$-committee with $W \neq Q$, and write $a := |W \cap Q| \in \{0, 1, \ldots, t - 1\}$.
- If $a = 0$, then $|W \cap Q'| = 0$, so $v_q$ contributes $0$ and $\mathrm{PAV}_A(W) = \mathrm{PAV}_{A_0}(W) \le \sum_{c \in W} \mathrm{wt}_{A_0}(c) \le Bt < Bt + H_{t-1}$.
- If $1 \le a \le t - 1$, pick any candidate $c \in W \setminus Q$ (which exists because $|W| = t > a$).
  - If $c \in V \cup \{p\}$, then $c$ forms a size-$2$ ballot of multiplicity $M$ with every $q \in W \cap Q$, so $P_{A_0}(W) \ge M a \ge M = 4t$. By (1), $\mathrm{PAV}_{A_0}(W) \le Bt - \frac{M}{2} = Bt - 2t$.
  - If $c \in D$, then $\mathrm{wt}_{A_0}(c) = M$, so $\sum_{x \in W} \mathrm{wt}_{A_0}(x) \le Bt - (B - M) \le Bt - 12t < Bt - 2t$.
  In either subcase, $v_q$ contributes $r(|W \cap Q'|) \le H_a \le H_{t-1}$, so $\mathrm{PAV}_A(W) \le Bt - 2t + H_{t-1} < Bt + H_{t-1} = \mathrm{PAV}_A(Q)$.

Recognizing and solving `WD` on $(C, A, t) \in \mathcal{F}$ (even on completely unlabeled instances!) takes $O(|C| + |A|)$ time: since $t \ge 4$, $v_q$ is the **unique** ballot of size $\ge 3$, has size $t - 1$ and multiplicity $1$, and uniquely identifies $Q' = \{q_1, \ldots, q_{t-1}\}$. In $A_0 = A \setminus \{v_q\}$, all ballots have size $1$ or $2$, every size-$2$ ballot has multiplicity $M = 4t$, $Q'$ has no internal size-$2$ ballots and common weight $B$ with $B - M \ge 12t$, and among candidates outside $Q'$, every $v \in V$ and $p$ shares a size-$2$ ballot with every $q \in Q'$ while every dummy $d \in D$ has weight $M < B$; hence $q_t$ is the **unique** candidate outside $Q'$ of weight $B$ sharing no size-$2$ ballot with $Q'$, uniquely recovering $Q = Q' \cup \{q_t\}$. Moreover, every candidate has weight in $\{M, B\}$ and every candidate outside $Q$ of weight $B$ shares a size-$2$ ballot with every $q \in Q$. In `verify.py`, `recognize_and_solve_wd` enforces precisely this $O(|C| + |A|)$ superset $\mathcal{F}' \supseteq \mathcal{F}$ of Claim-1 sufficient conditions (which already suffices to guarantee $Q$ is the strict unique winner on every accepted instance without reconstructing the full graph on $V \cup \{p\}$ and $D$). $\square$

---

### Correctness of the Reduction

Fix $(C, A, t) \in \mathcal{F}$ built from $(G, s)$ with $t = s + 1 \ge 4$ (and $n \ge s \ge 3$).

- **($\Rightarrow$) $G$ has an independent set $S \subseteq V$ of size $s = t - 1$ $\implies$ YES:**
  Let the manipulator submit the ballot $A_m := W^* := \{p\} \cup S$ (size $t$, with $p \in W^*$).
  - For $W^*$: $W^*$ contains no dummy, no pair $\{u, v\} \in E$ (since $S$ is independent), and no candidate of $Q$ (so no cross-edge $\{p, q\}$ or $\{q, v\}$). Hence $P_{A_0}(W^*) = 0$, $|W^* \cap Q'| = 0$, and $|W^* \cap A_m| = t$, yielding
    $$\mathrm{PAV}_{A \cup \{A_m\}}(W^*) = Bt + H_t.$$
  - For any other $t$-committee $W \neq W^*$:
    - If $W = Q$: $|Q \cap Q'| = t - 1$ and $|Q \cap A_m| = 0$, so $\mathrm{PAV}_{A \cup \{A_m\}}(Q) = Bt + H_{t-1} < Bt + H_t$.
    - If $W \cap Q = \emptyset$ and $W \neq W^*$: $\mathrm{PAV}_{A_0}(W) \le Bt$, $v_q$ contributes $0$, and since $|W| = |W^*| = t$ with $W \neq W^*$, we have $|W \cap A_m| \le t - 1$. Thus $\mathrm{PAV}_{A \cup \{A_m\}}(W) \le Bt + H_{t-1} < Bt + H_t$.
    - If $1 \le a = |W \cap Q| \le t - 1$: as in Claim 1, $\mathrm{PAV}_{A_0}(W) \le Bt - 2t$. Moreover, $v_q$ contributes $\le H_{t-1}$ and $A_m$ contributes $\le H_{t - a} \le H_{t-1}$. Since $H_{t-1} < H_t \le t$, we have $2 H_{t-1} - 2t = H_{t-1} + (H_{t-1} - 2t) < H_t - t < H_t$. Hence $\mathrm{PAV}_{A \cup \{A_m\}}(W) \le Bt - 2t + 2 H_{t-1} < Bt + H_t$.
  Therefore $W^*$ is the **strict, unique** winning $t$-committee of $(C, A \cup \{A_m\}, t)$, and $p \in W^*$.

- **($\Leftarrow$) $G$ has no independent set of size $s = t - 1$ $\implies$ NO:**
  Let $A_m \subseteq C$ be **any** approval ballot submitted by the manipulator, and let $W \subseteq C$ be **any** $t$-committee with $p \in W$. Since $A_m$ contributes at least $0$ to $Q$, we have $\mathrm{PAV}_{A \cup \{A_m\}}(Q) \ge Bt + H_{t-1}$. We show $\mathrm{PAV}_{A \cup \{A_m\}}(W) < Bt + H_{t-1}$ in all three exhaustive cases:
  1. **$a := |W \cap Q| \ge 1$:** Since $p \in W \setminus Q$, the candidate $p$ forms a size-$2$ ballot of multiplicity $M$ with every $q \in W \cap Q$, giving $P_{A_0}(W) \ge M a \ge M = 4t$. By (1), $\mathrm{PAV}_{A_0}(W) \le Bt - 2t$. Since $v_q$ contributes $\le H_{t-1}$ and $A_m$ contributes $\le H_t \le t$,
     $$\mathrm{PAV}_{A \cup \{A_m\}}(W) \le Bt - 2t + H_{t-1} + H_t \le Bt - t + H_{t-1} < Bt + H_{t-1} \le \mathrm{PAV}_{A \cup \{A_m\}}(Q).$$
  2. **$W \cap Q = \emptyset$ and $W \cap D \neq \emptyset$:** Pick $d \in W \cap D$. Since $\mathrm{wt}_{A_0}(d) = M$ and $B - M \ge 12t$, we have $\mathrm{PAV}_{A_0}(W) \le Bt - 12t$. Moreover, $v_q$ contributes $0$ and $A_m$ contributes $\le H_t \le t$, so
     $$\mathrm{PAV}_{A \cup \{A_m\}}(W) \le Bt - 11t < Bt + H_{t-1} \le \mathrm{PAV}_{A \cup \{A_m\}}(Q).$$
  3. **$W \cap Q = \emptyset$ and $W \cap D = \emptyset$:** Then $W = \{p\} \cup S$ for some subset $S \subseteq V$ of size $|S| = t - 1 = s$. Since $G$ has no independent set of size $s$, $S$ contains at least one edge $\{u, v\} \in E$, giving $P_{A_0}(W) \ge M = 4t$ and hence $\mathrm{PAV}_{A_0}(W) \le Bt - 2t$. Again $v_q$ contributes $0$ and $A_m$ contributes $\le H_t \le t$, so
     $$\mathrm{PAV}_{A \cup \{A_m\}}(W) \le Bt - t < Bt + H_{t-1} \le \mathrm{PAV}_{A \cup \{A_m\}}(Q).$$

  Thus no $t$-committee containing $p$ can tie or beat $Q$ under any manipulator ballot $A_m \subseteq C$ (and under any tie-breaking rule).

This establishes both Claims 1 and 2 and proves the theorem. $\square$

---

## Verification Summary (`verify.py`)

Exact pure-integer zero-float stdlib Python verifier `verify.py` (all $\mathrm{PAV}$ scores scaled by $L = \mathrm{lcm}(1, 2, \ldots, t)$ using pure integer arithmetic; no `fractions` or `float` imports; run with `.venv/bin/python -B -W error -u targets/aziz-1407.3247-pav-wm-polywd/verify.py`):
- **Suite 1 (Identity (1), Exact Weights & Unlabeled Recognizer):** Verifies exact integer identity $\mathrm{PAV}_{A_0}(W) = \sum_{c \in W} \mathrm{wt}_{A_0}(c) - \frac{1}{2} P_{A_0}(W)$ on all $t$-committees, exact candidate weights ($B$ on $Q \cup V \cup \{p\}$, $M$ on $D$), strict $t \ge 4$ on all reduced instances (incl. boundary cases $s \le 0$, $s = 1$, $s = 2$, $s > n$), and the unlabeled polynomial-time recognizer `recognize_and_solve_wd(C, A, t)` recovering $Q$ and exact score $Bt + H_{t-1}$ on every test graph.
- **Suite 2 (Exhaustive End-to-End `WD` + `WM` Checks):**
  - Verifies strict unique `WD` winner $Q$ and strict unique `WM` winner $W^*$ (YES) or strict loss against $Q$ over **every** subset $A_m \subseteq C$ (NO; for $|C| \le 10$ all $2^{|C|}$ ballots, and for larger NO instances all $2^{|Q \cup V \cup \{p\}|}$ non-dummy ballots plus dummy-in-ballot checks) on:
    - $K_4, s = 3$ (NO, all $2^9 = 512$ ballots $\times$ all $126$ committees),
    - $K_4 - e, s = 3$ (NO, $|C|=11$, all $2^9 = 512$ core ballots + dummy ballot check $\times$ all $330$ committees),
    - $K_{1,3}, s = 3$ (YES, $|C|=15$, all $1365$ committees),
    - $\overline{K_3}, s = 3$ (YES, $\Delta = 1$ edge-free case, all committees),
    - $C_4$ ($s = 2$, boundary YES $\to$ $t=4$),
    - $K_3$ ($s = 2$, boundary NO $\to$ $t=4$),
    - $\overline{K_3}$ ($s = 1$, boundary YES $\to$ $t=4$),
    - $K_2$ ($s = 3$, boundary NO $\to$ $t=4$),
    - $K_3$ ($s = 0$, boundary YES $\to$ $t=4$).
- **Suite 3 (Scale & Polynomial-Size Invariants):** Verifies `build_instance` and `recognize_and_solve_wd` on $C_{12}$ ($n = 12, s = 6, t = 7$): checks $|C|$, exact unweighted voter count formula, exact weights, exact `WD` recovery of $Q$, and exact score $Bt + H_7 > Bt + H_6$ for $W^* = \{p\} \cup \{0, 2, 4, 6, 8, 10\}$ with zero internal size-$2$ ballots.
- **Suite 4 (Zero-Float AST Audit):** Parses `verify.py` via `ast` and rejects any `float`/`complex` constants, `Div`/`Pow`, banned imports (`math`, `fractions`, `decimal`, `numpy`, `scipy`, `sympy`, `random`), or `float`/`complex`/`round` calls (`AST_BAD: []`).
