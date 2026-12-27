# Non-Elementary Tower Lower Bound for the Uniform Closure Ordinal of Datalog on Linear Orders

- **Target:** `targets/grohe-schwandtner-lmcs2009-datalog-lo-closure/`
- **Primary Source (VoR verified):** Martin Grohe and Goetz Schwandtner, *The Complexity of Datalog on Linear Orders*, *Logical Methods in Computer Science* **5**(1:4), 2009, pp. 1–21 (`doi:10.2168/LMCS-5(1:4)2009`, `lmcs:811`, `arXiv:0902.1179v2`, `zbl:1164.68008`; submitted Dec. 20, 2006, published Feb. 27, 2009; `21` PDF pp., `286,264` B, SHA-256 `c9c7848b749579e9e7d88e23b03cdcd800429a9147fc4c53b2203d3a4d784535`, `0` errata; license PDF p. 21 `CC Attribution-NoDerivs`, `http://creativecommons.org/licenses/by-nd/2.0/`, OpenAlex `cc-by-nd`, Crossref `https://arxiv.org/licenses/nonexclusive-distrib/1.0`), §2.1–2.2 (pp. 3–4), §7 (pp. 13–18), and §9 (p. 20).
- **Result (`outcome: disproved`):** **Refutes Grohe & Schwandtner's singly-exponential conjecture (§7, p. 18; §9, p. 20)** for general (unbounded-arity) pure Datalog over $\{<\}$. For every $m \ge 1$, there is an explicit safe pure Datalog program $\Pi_m$ over $\{<\}$ with $m + 2$ IDB symbols, $3m + 4$ rules, max IDB arity $4m + 4$, max body IDBs $3$, max rule variables $4m + 10$, and exact total variable occurrences $20m^2 + 80m + 46 = \Theta(m^2)$ ($O(m^2 \log m)$ bits) such that on $(\mathbb{Z}, <)$, on $(\mathbb{N}, <)$, and on every finite linear order $\mathcal{A}_N = (\{0, 1, \dots, N\}, <)$ with $N \ge 3\,\mathrm{tow}(m) + 1$,
  $$\mathrm{ucl}(\Pi_m, \mathcal{LO}) \;\ge\; \mathrm{cl}(\Pi_m, \mathcal{A}) \;\ge\; \mathrm{cl}_{\mathrm{par}}(\Pi_m, \mathcal{A}) \;\ge\; 1 + \sum_{k=0}^{m} \bigl(1 + \mathrm{tow}(k)\bigr) \;>\; \mathrm{tow}(m),$$
  where $\mathrm{tow}(0) = 1$ and $\mathrm{tow}(k + 1) = 2^{\mathrm{tow}(k)}$. Hence $\sup_{|\Pi| \le n} \mathrm{ucl}(\Pi, \mathcal{LO})$ is **strictly non-elementary**: $\mathrm{tow}(\Omega(\sqrt{n}))$ in token length and $\mathrm{tow}(\Omega(\sqrt{n / \log n}))$ in bit length, exceeding every fixed tower of exponentials $\exp_k(\mathrm{poly}(n))$.

> **Status note:** This proof is not externally peer-reviewed and not formalized in Lean 4. It resolves the singly-exponential conjecture for general (unbounded-arity) Datalog as defined in Definition 7.1 and §2.1 of Grohe & Schwandtner (2009); it does **not** close the fine-grained gap between Tower ($F_3$) and Ackermannian ($F_\omega$), and does **not** resolve fixed-arity Datalog.

---

## 1. Exact Definitions and Problem Statement

From Grohe & Schwandtner (2009), §2.1–2.2 (pp. 3–4) and Definition 7.1 (p. 14):

- A **linear order** is a strict (antireflexive) structure $\mathcal{A} = (A, <^{\mathcal{A}})$ of vocabulary $\{<\}$. Let $\mathcal{LO}$ denote the class of all (finite and infinite) linear orders. For $a < b$ in $A$, the *distance* $d(a, b)$ is the maximum $d \ge 0$ such that there exist $c_0, \dots, c_d \in A$ with $a = c_0 < c_1 < \dots < c_d = b$ (or $\infty$ if unbounded). Note $d(a, b) = b - a$ on $(\mathbb{Z}, <)$, $(\mathbb{N}, <)$, and $\mathcal{A}_N = (\{0, \dots, N\}, <)$.
- A **Datalog program** $\Pi$ over $\{<\}$ is a finite set of rules $P\bar{x} \leftarrow Q_1\bar{y}_1, \dots, Q_r\bar{y}_r$ (no equality, no constants, no negation, no function symbols; IDB arities are unbounded in general). Program parameters (§2.1, p. 4) are $n_I$ (number of IDB symbols), $n_R$ (number of rules), $m_L$ (maximal IDB arity), $m_R$ (maximal distinct variables in a rule), and $m_I$ (maximal IDB occurrences in a rule body), all bounded above by program length $n := |\Pi|$.
- At each stage $i \ge 1$ of a **computation sequence** $s = (\rho_1, \rho_2, \dots)$, one rule $\rho_i \in \Pi$ is applied in full (adding all head tuples $\bar{a}$ for which there exists an instantiation of $\rho_i$ over $\mathcal{A}$ matching the stage-$(i-1)$ IDBs, leaving other IDBs unchanged; all IDBs start empty at stage $0$). A finite sequence $s$ is a computation sequence iff after applying $s$, no further rule application adds any tuple to any IDB.
- The **closure ordinal** $\mathrm{cl}(\Pi, \mathcal{A})$ is the length of the **shortest** computation sequence for $\Pi$ on $\mathcal{A}$ (or $\infty$ if none is finite), and the **uniform closure ordinal** over $\mathcal{LO}$ is $\mathrm{ucl}(\Pi, \mathcal{LO}) := \max_{\mathcal{A} \in \mathcal{LO}} \mathrm{cl}(\Pi, \mathcal{A})$ (Definition 7.1(4)).

The authors proved $2^{\Omega(n)} \le \sup_{|\Pi| \le n} \mathrm{ucl}(\Pi, \mathcal{LO}) \le b(n)$ (Theorem 7.2, via Dickson's Lemma and König's Tree Lemma) and conjectured:
- §7, p. 18: *"By the EXPTIME-hardness of nonemptiness, it follows that the uniform closure ordinal of a datalog program over linear orders has to be at least singly exponential. We suspect that this lower bound is closer to the actual closure ordinal than our computable upper bound."*
- §9, p. 20: *"We also obtained a computable uniform upper bound on the closure ordinal of datalog programs on linear orders. Then best lower bound we know for the uniform closure ordinals is singly exponential."*

*(Note: Schwandtner's PhD thesis, *Datalog on Infinite Structures*, Humboldt-Universität zu Berlin, 2008, `doi:10.18452/15836`, establishes a tower hierarchy only on custom infinite structures $H_r$ with extra predicates, while explicitly leaving pure linear orders open in Ch. 9.2, pp. 155–156.)*

### Key Idea: Guarded Antiparallel-Front Doubling Stepper

For any integer $B \ge 1$, define the **antiparallel Pareto front** of scale $B$:
$$\mathrm{Front}(B) \;:=\; \bigl\{(C, D) \in \mathbb{Z}_{\ge 1}^2 : C \ge B,\; D \ge B,\; C + D \ge 3B\bigr\} \;=\; \bigcup_{t=0}^{B} \bigl([B + t, \infty) \times [2B - t, \infty)\bigr).$$
Given an IDB realizing $\mathrm{Front}(B)$ on its two pairs, initialize $P(a_1, a_2, b_1, b_2)$ with gap $(1, 2B)$ and apply the single rule
$$P(a_1, a_2, b_1, b_2) \;\leftarrow\; P(a_1, a_2, a_1, z),\;\; \mathrm{Front}(z, a_2, b_1, b_2).$$
The resulting gap transition $(A, \beta) \in P,\; (C, D) \in \mathrm{Front}(B) \mapsto (\max(A, \beta + C),\; D)$ obeys the exact closed-form recurrence $f_r(t) = 3B + \lceil t / r \rceil$ for the minimum $a$ achievable with $b \le 2B - t$ ($1 \le t \le B$) after $r \ge 1$ parallel rounds. Thus $(3B + 1, B)$ is unreachable for $0 \le r < B$ and **first appears at exact round $r = B$**.

Attaching a pair-of-pairs $(u_1, u_2, v_1, v_2)$ initialized to $\mathrm{Front}(1) = \{(u, v) \in \mathbb{Z}_{\ge 1}^2 : u + v \ge 3\}$ via **two** body calls to $P_k$ sharing the exact same guard variables $(a_1, a_2, a_1, z)$ forces every step along the tight guard slice $a \le 3B + 1$ to double $(u, v)$ from $\mathrm{Front}(2^{s-1})$ to $\mathrm{Front}(2^s)$, yielding **precisely** $\mathrm{Front}(2^B)$ on the target slice $(a \le 3B + 1,\; b \le B)$ at exact round $r = B$. Nesting $m$ levels while passing outer guard tuples verbatim from head to body prevents lower levels from contaminating higher slices and yields closure ordinal $> \mathrm{tow}(m)$.

---

## 2. Explicit Construction of the Tower Program Family $\Pi_m$

Define $\mathrm{tow}(0) := 1$ and $\mathrm{tow}(k + 1) := 2^{\mathrm{tow}(k)}$, and write $B_k := \mathrm{tow}(k)$ (so $B_0 = 1, B_1 = 2, B_2 = 4, B_3 = 16, B_4 = 65536, \dots$).

For each integer $m \ge 1$, define the safe pure Datalog program $\Pi_m$ over $\{<\}$ with $m + 2$ IDB symbols:
- $P_0$ of arity $4$;
- $P_k$ of arity $4k + 4$ for $k = 1, \dots, m$;
- $\mathrm{Final}$ of arity $4m + 4$.

For $0 \le j \le m$, let $\bar{g}_j := (a^{(1)}_1, a^{(1)}_2, b^{(1)}_1, b^{(1)}_2, \dots, a^{(j)}_1, a^{(j)}_2, b^{(j)}_1, b^{(j)}_2)$ be the $4j$-tuple of guard variables from levels $1, \dots, j$ ($\bar{g}_0$ is empty). The $3m + 4$ rules of $\Pi_m$ are:

1. **Level $0$ ($2$ rules for $P_0$):**
   $$P_0(u_1, u_2, v_1, v_2) \;\leftarrow\; u_1 < u_2,\; v_1 < w,\; w < v_2,$$
   $$P_0(u_1, u_2, v_1, v_2) \;\leftarrow\; u_1 < w,\; w < u_2,\; v_1 < v_2.$$

2. **Levels $k = 1, \dots, m$ ($3$ rules per level for $P_k$):**
   - *Base rule $1$:*
     $$P_k(\bar{g}_{k-1}, a_1, a_2, b_1, b_2, u_1, u_2, v_1, v_2) \;\leftarrow\; a_1 < a_2,\; P_{k-1}(\bar{g}_{k-1}, w_1, w_2, b_1, w),\; P_{k-1}(\bar{g}_{k-1}, w_3, w_4, w, b_2),\; u_1 < u_2,\; v_1 < w_5,\; w_5 < v_2.$$
   - *Base rule $2$:*
     $$P_k(\bar{g}_{k-1}, a_1, a_2, b_1, b_2, u_1, u_2, v_1, v_2) \;\leftarrow\; a_1 < a_2,\; P_{k-1}(\bar{g}_{k-1}, w_1, w_2, b_1, w),\; P_{k-1}(\bar{g}_{k-1}, w_3, w_4, w, b_2),\; u_1 < w_5,\; w_5 < u_2,\; v_1 < v_2.$$
   - *Recursive doubling-stepper rule:*
     $$P_k(\bar{g}_{k-1}, a_1, a_2, b_1, b_2, u_1, u_3, v_1, v_3) \;\leftarrow\; P_k(\bar{g}_{k-1}, a_1, a_2, a_1, z, u_1, u_2, v_1, v_2),\; P_k(\bar{g}_{k-1}, a_1, a_2, a_1, z, u_2, u_3, v_2, v_3),\; P_{k-1}(\bar{g}_{k-1}, z, a_2, b_1, b_2).$$

3. **Final level ($2$ rules for $\mathrm{Final}$):**
   - *Base rule:*
     $$\mathrm{Final}(\bar{g}_m, a_1, a_2, b_1, b_2) \;\leftarrow\; a_1 < a_2,\; P_m(\bar{g}_m, w_1, w_2, b_1, w),\; P_m(\bar{g}_m, w_3, w_4, w, b_2).$$
   - *Recursive stepper rule:*
     $$\mathrm{Final}(\bar{g}_m, a_1, a_2, b_1, b_2) \;\leftarrow\; \mathrm{Final}(\bar{g}_m, a_1, a_2, a_1, z),\; P_m(\bar{g}_m, z, a_2, b_1, b_2).$$

**Exact syntactic parameters of $\Pi_m$:**
- $n_I = m + 2$ IDB symbols; $n_R = 3m + 4$ rules; $m_L = 4m + 4$ maximal IDB arity; $m_I = 3$ maximal body IDB atoms per rule.
- $m_R = 4m + 10$ maximal distinct variables in a rule (attained in the base rules of $P_m$: $4(m-1)$ variables in $\bar{g}_{m-1}$, $8$ in $(a_1,a_2,b_1,b_2,u_1,u_2,v_1,v_2)$, and $6$ in $(w_1,w_2,w_3,w_4,w,w_5)$).
- Exact total variable occurrences across all rules:
  $$2 \cdot 10 + \sum_{k=1}^{m} \bigl(2(12k + 12) + (16k + 12)\bigr) + (12m + 14) + (12m + 12) \;=\; 20m^2 + 80m + 46 \;=\; \Theta(m^2)$$
  tokens, and $O(m^2 \log m)$ bits in any standard binary encoding. Every rule is safe (every head variable occurs in the body) and contains no equality, constants, or negation.

---

## 3. Complete Proof of the Non-Elementary Lower Bound

For any Datalog program $\Pi$ and linear order $\mathcal{A}$, let $R^{\mathrm{par}, \mathcal{A}}_S$ be the interpretation of IDB $R$ after $S \ge 0$ simultaneous parallel immediate-consequence rounds ($R^{\mathrm{par}, \mathcal{A}}_0 := \emptyset$, and $R^{\mathrm{par}, \mathcal{A}}_S$ is obtained by adding all tuples derived by applying every rule of $\Pi$ simultaneously to $R^{\mathrm{par}, \mathcal{A}}_{S-1}$). Let $\mathrm{cl}_{\mathrm{par}}(\Pi, \mathcal{A})$ be the least $S$ such that $R^{\mathrm{par}, \mathcal{A}}_S = R^{\mathrm{par}, \mathcal{A}}_\infty$ for all IDBs $R$ (or $\infty$ if no finite $S$ exists).

### Lemma 1 (Parallel-to-Sequential Monotonicity)
*For every Datalog program $\Pi$, every structure $\mathcal{A}$, every computation sequence $s = (\rho_1, \dots, \rho_L)$ in the sense of Definition 7.1, and every $0 \le t \le L$, we have $R^{\mathrm{seq}}_t \subseteq R^{\mathrm{par}, \mathcal{A}}_t$ for every IDB $R$. Hence $\mathrm{cl}(\Pi, \mathcal{A}) \ge \mathrm{cl}_{\mathrm{par}}(\Pi, \mathcal{A})$.*

*Proof.* By induction on $t$. For $t = 0$, both sides equal $\emptyset$. For $t \ge 1$, stage $t$ of $s$ applies a single rule $\rho_t \in \Pi$ to the stage-$(t-1)$ relations $R^{\mathrm{seq}}_{t-1} \subseteq R^{\mathrm{par}, \mathcal{A}}_{t-1}$; since positive existential rule bodies are monotone and parallel round $t$ applies all rules of $\Pi$ (including $\rho_t$) to $R^{\mathrm{par}, \mathcal{A}}_{t-1}$, we get $R^{\mathrm{seq}}_t \subseteq R^{\mathrm{par}, \mathcal{A}}_t$. Notice that $R^{\mathrm{seq}}_\infty = R^{\mathrm{par}, \mathcal{A}}_\infty$ (both equal the least fixed point). If $L < \mathrm{cl}_{\mathrm{par}}(\Pi, \mathcal{A})$, then $R^{\mathrm{seq}}_L \subseteq R^{\mathrm{par}, \mathcal{A}}_L \subsetneq R^{\mathrm{par}, \mathcal{A}}_\infty$ for some IDB $R$, contradicting that $s$ reaches the fixed point. $\square$

### Lemma 2 (Exact Pair-Disjoint Gap Semantics of $\Pi_m$ on $(\mathbb{Z}, <)$)
*View the arguments of each IDB $R \in \{P_0, \dots, P_m, \mathrm{Final}\}$ as $q$ ordered pairs $(x_1, x'_1, \dots, x_q, x'_q)$ ($q = 2k + 2$ for $P_k$ and $q = 2m + 2$ for $\mathrm{Final}$). For every parallel round $S \ge 0$, there exists an upward-closed subset $\mathcal{G}_S(R) \subseteq \mathbb{Z}_{\ge 1}^q$ (i.e., if $\bar{d} \in \mathcal{G}_S(R)$ and $\bar{d}' \in \mathbb{Z}_{\ge 1}^q$ satisfies $\bar{d}' \ge \bar{d}$ coordinatewise, then $\bar{d}' \in \mathcal{G}_S(R)$) such that for every tuple $(x_1, x'_1, \dots, x_q, x'_q) \in \mathbb{Z}^{2q}$,*
$$(x_1, x'_1, \dots, x_q, x'_q) \in R^{\mathrm{par}, \mathbb{Z}}_S \;\iff\; (x'_1 - x_1,\; \dots,\; x'_q - x_q) \in \mathcal{G}_S(R).$$
*Moreover, $\mathcal{G}_S$ satisfies the exact recurrence:*
1. *$\mathcal{G}_0(R) = \emptyset$ for all $R$;*
2. *for $S \ge 1$, $\mathcal{G}_S(P_0) = \mathrm{Front}(1)$;*
3. *for $1 \le k \le m$ and $S \ge 1$, $(\vec{g}, a, b, u, v) \in \mathcal{G}_S(P_k)$ iff either $(\vec{g}, a, b, u, v) \in \mathcal{G}_{S-1}(P_k)$, or:*
   - *(Base)* $a \ge 1$, $(u, v) \in \mathrm{Front}(1)$, and there exist $(\vec{g}^{(1)}, \alpha_1, \beta_1), (\vec{g}^{(2)}, \alpha_2, \beta_2) \in \mathcal{G}_{S-1}(P_{k-1})$ with $\vec{g} \ge \max(\vec{g}^{(1)}, \vec{g}^{(2)})$ and $b \ge \beta_1 + \beta_2$; *or*
   - *(Step)* there exist $(\vec{g}^{(1)}, A_1, \beta_1, U_1, V_1), (\vec{g}^{(2)}, A_2, \beta_2, U_2, V_2) \in \mathcal{G}_{S-1}(P_k)$ and $(\vec{g}^{(3)}, C, D) \in \mathcal{G}_{S-1}(P_{k-1})$ with
     $$\vec{g} \ge \max(\vec{g}^{(1)}, \vec{g}^{(2)}, \vec{g}^{(3)}),\quad a \ge \max\bigl(A_1, A_2, \max(\beta_1, \beta_2) + C\bigr),\quad b \ge D,\quad u \ge U_1 + U_2,\quad v \ge V_1 + V_2;$$
4. *for $\mathrm{Final}$ and $S \ge 1$, $(\vec{g}, a, b) \in \mathcal{G}_S(\mathrm{Final})$ iff either $(\vec{g}, a, b) \in \mathcal{G}_{S-1}(\mathrm{Final})$, or:*
   - *(Base)* $a \ge 1$ and there exist $(\vec{g}^{(1)}, \alpha_1, \beta_1), (\vec{g}^{(2)}, \alpha_2, \beta_2) \in \mathcal{G}_{S-1}(P_m)$ with $\vec{g} \ge \max(\vec{g}^{(1)}, \vec{g}^{(2)})$ and $b \ge \beta_1 + \beta_2$; *or*
   - *(Step)* there exist $(\vec{g}^{(1)}, A, \beta) \in \mathcal{G}_{S-1}(\mathrm{Final})$ and $(\vec{g}^{(2)}, C, D) \in \mathcal{G}_{S-1}(P_m)$ with $\vec{g} \ge \max(\vec{g}^{(1)}, \vec{g}^{(2)})$, $a \ge \max(A, \beta + C)$, and $b \ge D$.

*(Here $\max$ on tuples $\vec{g}^{(i)}$ is taken coordinatewise, and $\mathcal{G}_S(R) \subseteq \mathbb{Z}_{\ge 1}^q$ implicitly requires all listed head coordinates to be $\ge 1$.)*

*Proof.* By induction on $S \ge 0$. For $S = 0$, $\mathcal{G}_0(R) = \emptyset$ satisfies all claims vacuously. Assume the claim holds for $S - 1$ (with $S \ge 1$). First note that the recurrence right-hand sides clearly define subsets of $\mathbb{Z}_{\ge 1}^q$ (since all entries in $\mathcal{G}_{S-1}$ are $\ge 1$, $a \ge 1$ in Base, and sums/maxima of positive integers are $\ge 1$) and are upward-closed on $\mathbb{Z}_{\ge 1}^q$ (since every inequality puts the head coordinate on the $\ge$ side). We verify the equivalence with $R^{\mathrm{par}, \mathbb{Z}}_S$ for each IDB:

- **For $P_0$:** On $(\mathbb{Z}, <)$, there exists $w \in \mathbb{Z}$ with $v_1 < w < v_2$ iff $v_2 - v_1 \ge 2$ (witness $w = v_1 + 1$), while $u_1 < u_2 \iff u_2 - u_1 \ge 1$. Symmetrically, rule 2 holds iff $u_2 - u_1 \ge 2$ and $v_2 - v_1 \ge 1$. Their union is precisely $\{(u, v) \in \mathbb{Z}_{\ge 1}^2 : u + v \ge 3\} = \mathrm{Front}(1)$.
- **For $P_k$ ($1 \le k \le m$), Base rules:** Fix any assignment of head variables in $\mathbb{Z}$ with gap vector $(\vec{g}, a, b, u, v)$.
  - $(\Rightarrow)$ If Base rule 1 (resp. 2) fires, then $a = a_2 - a_1 \ge 1$, $(u, v) \in \mathrm{Front}(1)$, and by IH the two $P_{k-1}$ body atoms yield $(\vec{g}, w_2 - w_1, w - b_1), (\vec{g}, w_4 - w_3, b_2 - w) \in \mathcal{G}_{S-1}(P_{k-1})$. Thus $\vec{g} \ge \max(\vec{g}, \vec{g}) \ge \vec{1}$ and $b = (w - b_1) + (b_2 - w) \ge \beta_1 + \beta_2$.
  - $(\Leftarrow)$ Conversely, if $(\vec{g}, a, b, u, v)$ satisfies (Base) with witnesses $(\vec{g}^{(i)}, \alpha_i, \beta_i) \in \mathcal{G}_{S-1}(P_{k-1})$ ($i = 1, 2$), then $a_1 < a_2$ holds and $(u, v) \in \mathrm{Front}(1)$ yields $w_5 \in \mathbb{Z}$ witnessing Base rule 1 (if $v \ge 2$) or Base rule 2 (if $u \ge 2$). Set $w_1 := 0, w_2 := \alpha_1$, $w_3 := 0, w_4 := \alpha_2$, and $w := b_1 + \beta_1$. Then $w - b_1 = \beta_1$ and $b_2 - w = b - \beta_1 \ge \beta_2$. Since $\vec{g} \ge \vec{g}^{(i)}$ and $\mathcal{G}_{S-1}(P_{k-1})$ is upward-closed, both $(\vec{g}, \alpha_1, \beta_1)$ and $(\vec{g}, \alpha_2, b - \beta_1)$ belong to $\mathcal{G}_{S-1}(P_{k-1})$. Because $\bar{g}_{k-1}$ is disjoint from $(a_1, a_2, b_1, b_2, u_1, u_2, v_1, v_2, w_1, w_2, w_3, w_4, w, w_5)$, by IH all body atoms hold.
- **For $P_k$ ($1 \le k \le m$), Recursive rule:** Fix any head assignment in $\mathbb{Z}$ with gap vector $(\vec{g}, a, b, u, v)$ (with head pairs $(\bar{g}_{k-1}, a_1, a_2, b_1, b_2, u_1, u_3, v_1, v_3)$).
  - $(\Rightarrow)$ If the rule fires with witnesses $z, u_2, v_2 \in \mathbb{Z}$, set $\beta := z - a_1$, $C := a_2 - z$, $U_1 := u_2 - u_1$, $U_2 := u_3 - u_2$, $V_1 := v_2 - v_1$, $V_2 := v_3 - v_2$. By IH, $(\vec{g}, a, \beta, U_1, V_1), (\vec{g}, a, \beta, U_2, V_2) \in \mathcal{G}_{S-1}(P_k)$ and $(\vec{g}, C, b) \in \mathcal{G}_{S-1}(P_{k-1})$. Then $\vec{g} \ge \max(\vec{g}, \vec{g}, \vec{g})$, $a = \beta + C = \max(a, a, \max(\beta, \beta) + C)$, $b \ge b$, $u = U_1 + U_2$, and $v = V_1 + V_2$.
  - $(\Leftarrow)$ Conversely, given $(\vec{g}^{(i)}, A_i, \beta_i, U_i, V_i) \in \mathcal{G}_{S-1}(P_k)$ ($i = 1, 2$) and $(\vec{g}^{(3)}, C, D) \in \mathcal{G}_{S-1}(P_{k-1})$ satisfying the inequalities of (Step), set $\beta^* := \max(\beta_1, \beta_2)$, $z := a_1 + \beta^*$, $u_2 := u_1 + U_1$, and $v_2 := v_1 + V_1$. Then $z - a_1 = \beta^* \ge \beta_i$, $a_2 - z = a - \beta^* \ge C$, $a_2 - a_1 = a \ge A_i$, $b_2 - b_1 = b \ge D$, $u_2 - u_1 = U_1$, $u_3 - u_2 = u - U_1 \ge U_2$, $v_2 - v_1 = V_1$, and $v_3 - v_2 = v - V_1 \ge V_2$. By upward closure of $\mathcal{G}_{S-1}(P_k)$ and $\mathcal{G}_{S-1}(P_{k-1})$, all three gap vectors $(\vec{g}, a, \beta^*, U_1, V_1)$, $(\vec{g}, a, \beta^*, u - U_1, v - V_1) \in \mathcal{G}_{S-1}(P_k)$ and $(\vec{g}, a - \beta^*, b) \in \mathcal{G}_{S-1}(P_{k-1})$ hold, so by IH the rule fires.
- **For $\mathrm{Final}$:** Identical to $P_k$ with $(u, v)$ omitted. $\square$

### Lemma 3 (Exact Analysis of the One-Level Doubling Stepper)
*Fix an integer $B \ge 1$, and define subsets $Q_r \subseteq \mathbb{Z}_{\ge 1}^4$ ($r \ge 0$) by:*
- *$Q_0 := \bigl\{(a, b, u, v) \in \mathbb{Z}_{\ge 1}^4 : a \ge 1,\; b \ge 2B,\; (u, v) \in \mathrm{Front}(1)\bigr\}$;*
- *$Q_r := Q_{r-1} \cup \bigl\{(a, b, u, v) \in \mathbb{Z}_{\ge 1}^4 : \exists (A_1, \beta_1, U_1, V_1), (A_2, \beta_2, U_2, V_2) \in Q_{r-1},\; \exists (C, D) \in \mathrm{Front}(B) \text{ with } a \ge \max(A_1, A_2, \max(\beta_1, \beta_2) + C),\; b \ge D,\; u \ge U_1 + U_2,\; v \ge V_1 + V_2\bigr\}$ for $r \ge 1$.*

*Then for every $r \ge 0$:*
1. *(Exact $(a, b)$ barrier): Every $(a, b, u, v) \in Q_r$ satisfies $b \ge B$; if $r = 0$, then $b \ge 2B$; if $r \ge 1$ and $b \le 2B - t$ for some $t \in \{1, \dots, B\}$, then*
   $$a \;\ge\; 3B + \left\lceil \frac{t}{r} \right\rceil.$$
   *In particular, for every $0 \le r < B$, **no** tuple in $Q_r$ satisfies $a \le 3B + 1$ and $b \le B$.*
2. *(Doubling lower bound): For every $s \in \{0, 1, \dots, B\}$ and every $(a, b, u, v) \in Q_r$ with $a \le 3B + 1$ and $b \le 2B - s$, we have $(u, v) \in \mathrm{Front}(2^s)$.*
3. *(Exact attainability): For every $r \in \{1, \dots, B\}$ and every $j \in \{0, 1, \dots, 2^r\}$, we have $(3B + 1,\; 2B - r,\; 2^r + j,\; 2^{r+1} - j) \in Q_r$.*
4. *(Exact terminal slice): For every $r \ge B$,*
   $$\bigl\{(u, v) \in \mathbb{Z}_{\ge 1}^2 : \exists a \le 3B + 1,\; \exists b \le B,\; (a, b, u, v) \in Q_r\bigr\} \;=\; \mathrm{Front}(2^B).$$

*Similarly, for the $(u, v)$-free sequence $\widehat{Q}_0 := \{(a, b) \in \mathbb{Z}_{\ge 1}^2 : a \ge 1, b \ge 2B\}$ and $\widehat{Q}_r := \widehat{Q}_{r-1} \cup \{(a, b) \in \mathbb{Z}_{\ge 1}^2 : \exists (A, \beta) \in \widehat{Q}_{r-1},\; \exists (C, D) \in \mathrm{Front}(B) \text{ with } a \ge \max(A, \beta + C),\; b \ge D\}$, no tuple in $\widehat{Q}_r$ ($0 \le r < B$) satisfies $a \le 3B + 1$ and $b \le B$, whereas $(3B + 1, B) \in \widehat{Q}_B$.*

*Proof.*
1. By induction on $r$. For $r = 0$, $b \ge 2B \ge B$ holds by definition. For $r \ge 1$, let $(a, b, u, v) \in Q_r$. If $(a, b, u, v) \in Q_{r-1}$, then $b \ge B$ by IH; and if $b \le 2B - t$ ($1 \le t \le B$), then $r = 1$ is impossible (since $Q_0$ forces $b \ge 2B$), while for $r \ge 2$ the IH gives $a \ge 3B + \lceil t / (r - 1) \rceil \ge 3B + \lceil t / r \rceil$. Now suppose $(a, b, u, v) \in Q_r \setminus Q_{r-1}$ arises from $(A_i, \beta_i, U_i, V_i) \in Q_{r-1}$ ($i = 1, 2$) and $(C, D) \in \mathrm{Front}(B)$. Since $D \ge B$, we have $b \ge D \ge B$. Suppose $b \le 2B - t$ with $1 \le t \le B$. Then $D \le b \le 2B - t$, so $C + D \ge 3B$ yields $C \ge B + t$. Set $q := a - 3B \in \mathbb{Z}$.
   - If $r = 1$: since $(A_1, \beta_1, U_1, V_1) \in Q_0$, we have $\beta_1 \ge 2B$, hence $a \ge \beta_1 + C \ge 3B + t$, so $q \ge t = \lceil t / 1 \rceil$.
   - If $r \ge 2$: set $s := 2B - \beta_1 \in \mathbb{Z}$; since $\beta_1 \ge B$ by IH, $s \le B$. If $s \le 0$ (i.e., $\beta_1 \ge 2B$), then $a \ge \beta_1 + C \ge 3B + t$, so $q \ge t \ge \lceil t / r \rceil$. If $1 \le s \le B$, the IH applied to $(A_1, \beta_1, U_1, V_1) \in Q_{r-1}$ yields $A_1 \ge 3B + \lceil s / (r - 1) \rceil$; since $a \ge A_1$, we get $q \ge \lceil s / (r - 1) \rceil$, hence $(r - 1) q \ge s$. Also $a \ge \beta_1 + C \ge (2B - s) + (B + t) = 3B + t - s$, so $q \ge t - s$, i.e., $s \ge t - q$. Combining $t - q \le s \le (r - 1) q$ yields $t \le r q$, whence $q \ge \lceil t / r \rceil$.
   At $t = B$: for $r = 0$, $b \ge 2B > B$; for $1 \le r \le B - 1$, $B / r > 1$, so $\lceil B / r \rceil \ge 2$ and $a \ge 3B + 2 > 3B + 1$.
2. By induction on $r$ (simultaneously for all $s \in \{0, \dots, B\}$). For $r = 0$, $b \ge 2B$ forces $s = 0$, and $(u, v) \in \mathrm{Front}(1) = \mathrm{Front}(2^0)$. For $r \ge 1$, if $(a, b, u, v) \in Q_{r-1}$, apply IH at $r - 1$. Otherwise $(a, b, u, v) \in Q_r \setminus Q_{r-1}$ comes from $(A_i, \beta_i, U_i, V_i) \in Q_{r-1}$ ($i = 1, 2$) and $(C, D) \in \mathrm{Front}(B)$ with $a \le 3B + 1$ and $b \le 2B - s$.
   - If $s = 0$: since $U_i, V_i \ge 1$, we have $u \ge 2 \ge 1$, $v \ge 2 \ge 1$, and $u + v \ge 4 \ge 3$, so $(u, v) \in \mathrm{Front}(1)$.
   - If $s \ge 1$: $D \le b \le 2B - s$ implies $C \ge 3B - D \ge B + s$. Since $a \le 3B + 1$, both $i \in \{1, 2\}$ satisfy $A_i \le a \le 3B + 1$ and $\beta_i \le a - C \le (3B + 1) - (B + s) = 2B - (s - 1)$ with $s - 1 \in \{0, \dots, B - 1\}$. By IH at $r - 1$ for $s - 1$, both $(U_1, V_1)$ and $(U_2, V_2)$ lie in $\mathrm{Front}(2^{s-1})$, i.e., $U_i \ge 2^{s-1}$, $V_i \ge 2^{s-1}$, and $U_i + V_i \ge 3 \cdot 2^{s-1}$. Summing gives $u \ge U_1 + U_2 \ge 2^s$, $v \ge V_1 + V_2 \ge 2^s$, and $u + v \ge 3 \cdot 2^s$, so $(u, v) \in \mathrm{Front}(2^s)$.
3. By induction on $r \in \{1, \dots, B\}$. Write $j = j_1 + j_2$ with $0 \le j_1, j_2 \le 2^{r-1}$. By definition of $Q_0$ ($r = 1$) or IH ($r \ge 2$), both $(3B + 1,\; 2B - (r - 1),\; 2^{r-1} + j_i,\; 2^r - j_i)$ ($i = 1, 2$) belong to $Q_{r-1}$. Pairing them with $(C, D) = (B + r,\; 2B - r) \in \mathrm{Front}(B)$ gives $\max(3B + 1, 3B + 1, (2B - r + 1) + (B + r)) = 3B + 1$, $D = 2B - r$, $u = 2^r + j$, and $v = 2^{r+1} - j$, witnessing membership in $Q_r$.
4. Inclusion $\subseteq$ follows from (2) at $s = B$ (for all $r \ge 0$). For $\supseteq$, note that $Q_r$ is clearly upward-closed in $(u, v)$ (since $Q_0$ is and the transition keeps $u \ge U_1 + U_2, v \ge V_1 + V_2$); by (3) at $r = B$ and monotonicity $Q_B \subseteq Q_r$, every $(2^B + j,\; 2^{B+1} - j)$ ($0 \le j \le 2^B$) belongs to the slice, and their upward closure is precisely $\mathrm{Front}(2^B)$. The $(u, v)$-free statement for $\widehat{Q}_r$ follows by the identical projection of (1) and (3). $\square$

### Theorem 1 (Non-Elementary Tower Lower Bound on $\mathrm{ucl}(\Pi, \mathcal{LO})$)
*For every $m \ge 1$, set $B_k := \mathrm{tow}(k)$ and define $T_0 := 1$, $T_k := T_{k-1} + 1 + B_{k-1}$ for $1 \le k \le m + 1$, so*
$$T_{m+1} \;=\; 1 + \sum_{k=0}^{m} \bigl(1 + \mathrm{tow}(k)\bigr) \;>\; \mathrm{tow}(m).$$
*Then for $\mathcal{A} = (\mathbb{Z}, <)$, for $\mathcal{A} = (\mathbb{N}, <)$, and for every finite linear order $\mathcal{A}_N = (\{0, 1, \dots, N\}, <)$ with $N \ge 3\,\mathrm{tow}(m) + 1$,*
$$\mathrm{ucl}(\Pi_m, \mathcal{LO}) \;\ge\; \mathrm{cl}(\Pi_m, \mathcal{A}) \;\ge\; \mathrm{cl}_{\mathrm{par}}(\Pi_m, \mathcal{A}) \;\ge\; T_{m+1} \;>\; \mathrm{tow}(m).$$
*Since $|\Pi_m| = \Theta(m^2)$ tokens ($O(m^2 \log m)$ bits), we obtain $\sup_{|\Pi| \le n} \mathrm{ucl}(\Pi, \mathcal{LO}) \ge \mathrm{tow}(\Omega(\sqrt{n}))$ in token length and $\mathrm{tow}(\Omega(\sqrt{n / \log n}))$ in bit length, refuting the singly-exponential conjecture.*

*Proof.* For $0 \le k \le m + 1$, define the target guard vector
$$G^*_k \;:=\; \bigl(3B_0 + 1,\; B_0,\; 3B_1 + 1,\; B_1,\; \dots,\; 3B_{k-1} + 1,\; B_{k-1}\bigr) \in \mathbb{Z}_{\ge 1}^{2k}$$
(empty for $k = 0$). We prove by induction on $k = 0, 1, \dots, m$ that on $(\mathbb{Z}, <)$:
- **(A$_k$)** For every $0 \le S < T_k$, no vector $(\vec{g}, u, v) \in \mathcal{G}_S(P_k)$ satisfies $\vec{g} \le G^*_k$.
- **(B$_k$)** For every $S \ge T_k$, the slice $\bigl\{(u, v) \in \mathbb{Z}_{\ge 1}^2 : \exists \vec{g} \le G^*_k,\; (\vec{g}, u, v) \in \mathcal{G}_S(P_k)\bigr\}$ equals $\mathrm{Front}(B_k)$ **exactly**.

*Base ($k = 0$):* $T_0 = 1$, $\mathcal{G}_0(P_0) = \emptyset$, and $\mathcal{G}_S(P_0) = \mathrm{Front}(1) = \mathrm{Front}(B_0)$ for all $S \ge 1$ by Lemma 2(2).

*Inductive step ($k - 1 \to k$, for $1 \le k \le m$):* Define the restricted slice
$$H_S \;:=\; \bigl\{(a, b, u, v) \in \mathbb{Z}_{\ge 1}^4 : \exists \vec{g} \le G^*_{k-1},\; (\vec{g}, a, b, u, v) \in \mathcal{G}_S(P_k)\bigr\}.$$
In Lemma 2(3), every rule for $P_k$ imposes $\vec{g} \ge \max_i \vec{g}^{(i)}$ on the outer guard; hence a tuple with $\vec{g} \le G^*_{k-1}$ is derived at round $S$ iff its body witnesses at round $S - 1$ all satisfy $\vec{g}^{(i)} \le G^*_{k-1}$ (conversely, the coordinatewise max of any finite family of vectors $\le G^*_{k-1}$ is again $\le G^*_{k-1}$, and $\mathcal{G}_{S-1}$ is upward-closed).
- For $0 \le S \le T_{k-1}$: by **(A$_{k-1}$)**, for $S \ge 1$ the slice of $\mathcal{G}_{S-1}(P_{k-1})$ at $\vec{g} \le G^*_{k-1}$ is empty, so neither (Base) nor (Step) can yield any tuple with $\vec{g} \le G^*_{k-1}$. Hence $H_S = \emptyset$ for all $0 \le S \le T_{k-1}$.
- At $S = T_{k-1} + 1$: since $H_{T_{k-1}} = \emptyset$, only (Base) contributes. By **(B$_{k-1}$)**, the slice of $\mathcal{G}_{T_{k-1}}(P_{k-1})$ at $\vec{g} \le G^*_{k-1}$ equals $\mathrm{Front}(B_{k-1})$ exactly, whose minimum second coordinate is $B_{k-1}$. Hence the achievable sums $b \ge \beta_1 + \beta_2$ are precisely $\{b \in \mathbb{Z}_{\ge 1} : b \ge 2B_{k-1}\}$, giving $H_{T_{k-1} + 1} = Q_0$ (for $B = B_{k-1}$).
- For every $r \ge 1$ and $S = T_{k-1} + 1 + r$: by **(B$_{k-1}$)**, the slice of $\mathcal{G}_{S-1}(P_{k-1})$ at $\vec{g} \le G^*_{k-1}$ remains identically equal to $\mathrm{Front}(B_{k-1})$ (so (Base) adds only elements of $Q_0 \subseteq Q_{r-1}$), while (Step) applies the exact transition from $H_{T_{k-1} + r} = Q_{r-1}$ and $\mathrm{Front}(B_{k-1})$. By induction on $r$, $H_{T_{k-1} + 1 + r} = Q_r$ (for $B = B_{k-1}$).

Applying Lemma 3(1) and 3(4) at $B = B_{k-1}$ yields **(A$_k$)** (for $S < T_{k-1} + 1 + B_{k-1} = T_k$) and **(B$_k$)** (for $S \ge T_k$, since $2^{B_{k-1}} = B_k$).

Applying the identical argument to $\mathrm{Final}$ on $\vec{g} \le G^*_m$, its restricted slice $\widehat{H}_S := \{(a, b) : \exists \vec{g} \le G^*_m,\; (\vec{g}, a, b) \in \mathcal{G}_S(\mathrm{Final})\}$ satisfies $\widehat{H}_S = \emptyset$ for $0 \le S \le T_m$ and $\widehat{H}_{T_m + 1 + r} = \widehat{Q}_r$ (for $B = B_m$) for all $r \ge 0$. By Lemma 3, $G^*_{m+1} \notin \mathcal{G}_{T_{m+1} - 1}(\mathrm{Final})$.

Now fix any $N \ge 3B_m + 1$ and let $\bar{g}^*_j := (0, 3B_0+1, 0, B_0, \dots, 0, 3B_{j-1}+1, 0, B_{j-1})$ for $0 \le j \le m + 1$, with witness tuple $\bar{x}^* := \bar{g}^*_{m+1} \in \mathcal{A}_N^{4m+4}$.
1. **Unreachability before $T_{m+1}$:** The inclusions $\mathcal{A}_N \hookrightarrow (\mathbb{Z}, <)$ and $(\mathbb{N}, <) \hookrightarrow (\mathbb{Z}, <)$ are $\{<\}$-homomorphisms. By positivity of Datalog, $\mathrm{Final}^{\mathrm{par}, \mathcal{A}}_S \subseteq \mathrm{Final}^{\mathrm{par}, \mathbb{Z}}_S \cap A^{4m+4}$ for all $S \ge 0$. Since $G^*_{m+1} \notin \mathcal{G}_{T_{m+1} - 1}(\mathrm{Final})$, Lemma 2 gives $\bar{x}^* \notin \mathrm{Final}^{\mathrm{par}, \mathcal{A}}_{T_{m+1} - 1}$ for $\mathcal{A} \in \{\mathcal{A}_N, (\mathbb{N}, <), (\mathbb{Z}, <)\}$.
2. **Exact attainability at $T_{m+1}$ inside $\mathcal{A}_N$:** We prove by induction on $k = 0, 1, \dots, m$ that at round $T_k$, for every $j \in \{0, \dots, B_k\}$ and **every** quadruple $(u_1, u_2, v_1, v_2) \in \mathcal{A}_N^4$ with $u_2 - u_1 = B_k + j$ and $v_2 - v_1 = 2B_k - j$, we have $(\bar{g}^*_k, u_1, u_2, v_1, v_2) \in P_k^{\mathrm{par}, \mathcal{A}_N}_{T_k}$.
   - *Base ($k = 0$):* $T_0 = 1$, $B_0 = 1$, $(B_0 + j, 2B_0 - j) \in \{(1, 2), (2, 1)\}$. For any $(u_1, u_2, v_1, v_2) \in \mathcal{A}_N^4$ with gap $(1, 2)$, $w = v_1 + 1 \in \mathcal{A}_N$ witnesses rule 1 of $P_0$; for gap $(2, 1)$, $w = u_1 + 1 \in \mathcal{A}_N$ witnesses rule 2 of $P_0$.
   - *Step ($k - 1 \to k$, $1 \le k \le m$):* Notice $2B_{k-1} \le 2B_m < 3B_m + 1 \le N$ and $3B_{k-1} + 1 < 3B_m + 1 \le N$. At round $T_{k-1} + 1$, for every $(u_1, u_2, v_1, v_2) \in \mathcal{A}_N^4$ with gap in $\{(1, 2), (2, 1)\}$, apply Base rule 1 or 2 of $P_k$ with $\bar{g}_{k-1} = \bar{g}^*_{k-1}$, $a_1 = 0, a_2 = 3B_{k-1} + 1$, $b_1 = 0, w = B_{k-1}, b_2 = 2B_{k-1}$, $w_1 = w_3 = 0, w_2 = w_4 = 2B_{k-1}$, and $w_5 = v_1 + 1$ (resp. $u_1 + 1$). Both $P_{k-1}$ body calls have gaps $(2B_{k-1}, B_{k-1}) = (B_{k-1} + B_{k-1}, 2B_{k-1} - B_{k-1})$ and lie in $\mathcal{A}_N^{4k}$, so they hold at round $T_{k-1}$ by IH.
     Next, by induction on $r \in \{1, \dots, B_{k-1}\}$, we show that at round $T_{k-1} + 1 + r$, for every $j \in \{0, \dots, 2^r\}$ and every $(u_1, u_3, v_1, v_3) \in \mathcal{A}_N^4$ with $u_3 - u_1 = 2^r + j$ and $v_3 - v_1 = 2^{r+1} - j$, we have $(\bar{g}^*_k, u_1, u_3, v_1, v_3) \in P_k^{\mathrm{par}, \mathcal{A}_N}_{T_{k-1}+1+r}$ with $(a_1, a_2, b_1, b_2)$ set to $(0, 3B_{k-1} + 1, 0, 2B_{k-1} - r)$: write $j = j_1 + j_2$ with $0 \le j_1, j_2 \le 2^{r-1}$ and set $z := 2B_{k-1} - (r - 1)$, $u_2 := u_1 + 2^{r-1} + j_1$, and $v_2 := v_1 + 2^r - j_1$. All coordinates lie in $\mathcal{A}_N$ (since $0 \le u_1 < u_2 < u_3 \le N$, $0 \le v_1 < v_2 < v_3 \le N$, and $0 < z < 3B_{k-1} + 1 \le N$). Both $P_k$ body calls hold at round $T_{k-1} + r$ by inner IH (or the base step at $r = 1$), and $P_{k-1}(\bar{g}^*_{k-1}, z, 3B_{k-1}+1, 0, 2B_{k-1}-r)$ has gaps $(B_{k-1} + r, 2B_{k-1} - r)$ and holds at round $T_{k-1}$ by outer IH (since $r \le B_{k-1}$). Setting $r = B_{k-1}$ gives $T_{k-1} + 1 + B_{k-1} = T_k$ and $2^{B_{k-1}} = B_k$, completing the induction on $k$.
   - *Final level:* At round $T_m + 1$, the base rule of $\mathrm{Final}$ derives $(\bar{g}^*_m, 0, 3B_m + 1, 0, 2B_m)$ using $w_1 = w_3 = 0, w_2 = w_4 = 2B_m, b_1 = 0, w = B_m, b_2 = 2B_m$ (all $\le 2B_m < N$). By induction on $r = 1, \dots, B_m$, the recursive rule of $\mathrm{Final}$ with $a_1 = 0, a_2 = 3B_m + 1, z = 2B_m - (r - 1), b_1 = 0, b_2 = 2B_m - r$ derives $(\bar{g}^*_m, 0, 3B_m + 1, 0, 2B_m - r)$ at round $T_m + 1 + r$ using $P_m(\bar{g}^*_m, z, 3B_m + 1, 0, 2B_m - r)$ (gaps $(B_m + r, 2B_m - r)$, present at round $T_m$ by the $k = m$ claim). At $r = B_m$, this yields $\bar{x}^* \in \mathrm{Final}^{\mathrm{par}, \mathcal{A}_N}_{T_{m+1}}$ (and hence in $\mathrm{Final}^{\mathrm{par}, \mathbb{N}}_{T_{m+1}}$ and $\mathrm{Final}^{\mathrm{par}, \mathbb{Z}}_{T_{m+1}}$ by homomorphism preservation along $\mathcal{A}_N \hookrightarrow \mathbb{N} \hookrightarrow \mathbb{Z}$).

Thus $\mathrm{cl}_{\mathrm{par}}(\Pi_m, \mathcal{A}) \ge T_{m+1} > \mathrm{tow}(m)$ for $\mathcal{A} \in \{(\mathbb{Z}, <), (\mathbb{N}, <)\} \cup \{\mathcal{A}_N : N \ge 3\,\mathrm{tow}(m) + 1\}$. By Lemma 1, $\mathrm{ucl}(\Pi_m, \mathcal{LO}) \ge \mathrm{cl}(\Pi_m, \mathcal{A}) \ge T_{m+1} > \mathrm{tow}(m)$. Finally, $|\Pi_m|$ is $20m^2 + 80m + 46 + O(m) = \Theta(m^2)$ tokens ($O(m^2 \log m)$ bits), so choosing the largest $m$ with $|\Pi_m| \le n$ gives $m = \Omega(\sqrt{n})$ in token length and $m = \Omega(\sqrt{n / \log n})$ in bit length. $\square$

---

## 4. Remark: Resettable Bounded Counter Machines

The guarded antiparallel-front gadget extends to an exact top-test/reset $2$-counter transition operator on $\{0, \dots, B\}^2$ encoded by $(a_1, b_1, a_2, b_2)$ with $b_i = 2B - r_i$ and guard $a_i \le 3B + 1$: incrementing $r_2$ via $\mathrm{Front}(B)$ and resetting $(r_1, B) \to (r_1 + 1, 0)$ via the test $b_2 + (2B + 1) \le 3B + 1 \iff b_2 \le B \iff r_2 = B$ closes in exact $(B + 1)^2 - 1$ rounds (checked numerically for $B \in \{1, 2, 3, 4, 5\}$ in [verify.py](verify.py)). This remark is independent of Theorem 1 and does not claim a full Ackermannian lower bound.

---

## 5. Pure-Integer Verification ([verify.py](verify.py))

Command:
```sh
.venv/bin/python -B -W error -u targets/grohe-schwandtner-lmcs2009-datalog-lo-closure/verify.py
```

[verify.py](verify.py) imports only `ast` and `sys` and performs only exact integer `+`, `-`, `*` arithmetic (zero floats, complex numbers, division, modulo, exponentiation, bitwise, or shift operations). It independently verifies:
1. AST self-audit of itself (`imports=['ast', 'sys']`, `bad=[]`);
2. Exact syntactic parameters of $\Pi_m$ ($m = 1..5$: rules $3m+4$, IDBs $m+2$, max arity $4m+4$, max rule variables $4m+10$, total variable occurrences $20m^2+80m+46$), acyclicity via Kahn's algorithm, and pairwise disjoint connected components with directed paths for every head pair;
3. Exact closed-form stepper recurrence $f_r(t) = 3B + \lceil t / r \rceil$ (checked via integer multiplication) and closure at round $B$ for $B \in \{1, 2, 4, 8, 16, 32, 64\}$;
4. Literal ground $8$-tuple evaluation of all $7$ rules of simultaneous $\Pi_1$ on $\mathcal{A}_7 = \{0, \dots, 7\}$, confirming witness `(0, 4, 0, 1, 0, 7, 0, 2)` first appears at round `6 = T_2` and closure occurs at round `6`;
5. Full simultaneous multi-dimensional Pareto closure of all rules of $\Pi_1, \Pi_2, \Pi_3$ over $(\mathbb{Z}, <)$ (no guard-slice restriction), confirming exact witness first appearance and total closure at rounds `6` ($m=1, B_1=2$), `11` ($m=2, B_2=4$), and `28` ($m=3, B_3=16$);
6. Exact $(B+1)^2 - 1$ closure for the resettable $2$-counter transition operator ($B = 1..5$).

---

## 6. Scope and Non-Claims

- Not externally peer-reviewed and not formalized in Lean 4.
- Theorem 1 completely refutes the singly-exponential conjecture (§7, p. 18; §9, p. 20) for general (unbounded-arity) pure Datalog over $\mathcal{LO}$, establishing the strictly non-elementary lower bound $\sup_{|\Pi| \le n} \mathrm{ucl}(\Pi, \mathcal{LO}) \ge \mathrm{tow}(\Omega(\sqrt{n / \log n}))$ in bit length ($\mathrm{tow}(\Omega(\sqrt{n}))$ in token length).
- **Fixed-arity Datalog** is **not** resolved (our family $\Pi_m$ uses maximal IDB arity $4m + 4$, permitted by Definition 7.1 and §2.1 p. 4).
- The fine-grained gap between our Tower lower bound ($F_3$) and the Ackermannian Dickson–König upper bound ($F_\omega$) from Lemma 7.9 of Grohe & Schwandtner (2009) remains open.
- On dense linear orders without endpoints ($\mathcal{DLO}$), Theorem 7.11 of Grohe & Schwandtner (2009) still holds: $\mathrm{ucl}(\Pi, \mathcal{DLO}) \le 3^{n^2}$.
- [verify.py](verify.py) checks only finite instantiations ($m \le 5$ syntax, $B \le 64$ stepper, $\Pi_1$ ground on $\mathcal{A}_7$, $\Pi_1$–$\Pi_3$ Pareto closure, $B \le 5$ bonus counter); the general theorem for all $m \ge 1$ rests on the mathematical proof in Section 3.
