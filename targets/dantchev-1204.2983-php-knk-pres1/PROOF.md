# Disproof of the Dantchev–Martin Conjecture on $\mathrm{PHP}_{k+1, n, k}$ in $\mathrm{p\text{-}Res}(1)$: Exact FPT-Bounded Plain Resolution Refutations, Matching Lower Bounds, and Tree-Like Separation

**Target:** `targets/dantchev-1204.2983-php-knk-pres1`  
**Primary Sources:**
- Stefan Dantchev and Barnaby Martin, *"Parameterized Resolution with bounded conjunction"*, `arXiv:1204.2983` [cs.LO] (Apr 2012), `main.tex` §*"Concluding remarks"*, L273–285; conference proceedings version in *CSR 2013*, LNCS **7913**, pp. 139–149 (`DOI:10.1007/978-3-642-38536-0_12`). *(Transparency note: the Springer LNCS proceedings PDF is behind paywall and was not directly accessed; both `arXiv:1204.2983` and the later journal article DM14 below print the identical unguarded clauses and conjecture.)*
- Stefan Dantchev and Barnaby Martin, *"Relativization makes contradictions harder for Resolution"*, `arXiv:1304.4287v2` [cs.LO] (`APALfinal.tex` §*"Final remarks"*, L1061–1072), *Annals of Pure and Applied Logic* **165**(3):837–857, 2014 (`DOI:10.1016/j.apal.2013.10.009`), hereafter **DM14**, which restates the exact same mathematical $\mathrm{PHP}_{k+1, n, k}$ clauses, quantifier typos, and conjecture (using uppercase variables $P_{i,j}, Q_{i,j}$).

**Resolution Status:** **COMPLETE UNCONDITIONAL DISPROOF** of the Dantchev–Martin conjecture. Contrary to the conjecture that the two-step pigeonhole principle $\mathrm{PHP}_{k+1, n, k}$ lacks fixed-parameter tractable (FPT-bounded) refutations in $\mathrm{p\text{-}Res}(1)$, we construct an explicit, weakening-free, non-tautological **plain DAG-like Resolution** ($\mathrm{Res}(1)$, hence $\mathrm{p\text{-}Res}(1)$) refutation of size $O(4^k k^{1/2} n^2 + 4^k k^{5/2} n)$ (Theorem 1), using zero $\mathbf{W}[2]$ cardinality-exclusion clauses and zero weakening steps. We also prove matching lower bounds $\Omega(k n^2)$ in plain $\mathrm{Res}(1)$ and $2^{\Omega(k)}$ in full $\mathrm{p\text{-}Res}(1)$ (Theorem 2), establish that the **tree-like** parameterized system $\mathrm{p\text{-}Res}^*(1)$ genuinely requires non-FPT size $\ge \binom{n+1}{\lceil (k+1)/2 \rceil}$ (i.e., $(n/k)^{\Omega(k)}$ for $n \ge k$; Theorem 3), verify the claimed FPT-bounded $\mathrm{Res}(2)$ upper bound $O(2^k k^2 n^2)$ (Proposition 4), and diagnose the exact structural reason the conjecture fails in DAG-like Resolution in contrast to the *guarded* relativized pigeonhole principle of Atserias–Lauria–Nordström (**ALN16**, *CCC* 2014 / *ACM ToCL* **17**(3):19, 2016, `arXiv:1409.2731`, `DOI:10.1145/2898435`).

---

## 1. Exact Problem Statement, Primary-Source Typos, and Summary of Results

### 1.1 Verbatim Conjecture from `arXiv:1204.2983` and `DM14`

In `arXiv:1204.2983` (`main.tex`, §*"Concluding remarks"*, L273–285), Dantchev and Martin write:

> *"It is hard to prove p-Res$(1)$ lower bounds for parameterized $k$-clique on a random graph [BGL-SAT], but we now introduce a contradiction that looks similar but for which lower bounds should be easier. It is a variant of the Pigeonhole principle which could give us another very natural separation of $\mathrm{p\text{-}Res}(1)$ from $\mathrm{p\text{-}Res}(2)$. Define the contradiction $\mathrm{PHP}_{k+1,n,k}$, on variables $p_{i,j}$ ($i \in [k+1]$ and $j \in [n]$) and $q_{i,j}$ ($i \in [n]$ and $j \in [k]$), and with clauses:*
> $$\begin{array}{ll} \neg p_{i,j} \vee \neg p_{l,j} & i \neq l \in [k+1];\; j \in [n] \\ \neg q_{i,j} \vee \neg q_{l,j} & i \neq l \in [n];\; j \in [k] \\ \bigvee_{\lambda \in [n]} p_{i,\lambda} & i \in [k] \\ \neg p_{i,j} \vee \bigvee_{\lambda \in [k]} q_{j,\lambda} & j \in [n] \end{array}$$
> *We conjecture that this principle, which admits fpt-bounded refutation in $\mathrm{p\text{-}Res}(2)$, does not in $\mathrm{p\text{-}Res}(1)$."*

The identical mathematical clauses, quantifier typos, and conjecture appear in **DM14** (`APALfinal.tex`, §*"Final remarks"*, L1061–1072, differing only in minor notation: uppercase $P_{i,j}, Q_{i,j}$, *"It seems hard"* for *"It is hard"*, and dummy summation indices $j, l$ for $\lambda$).

### 1.2 Typo Documentation and Literal-Typo Satisfiability

Both `main.tex` (L280–281) and `APALfinal.tex` (L1068–1069) contain two typographical omissions in the quantifiers of the third and fourth clause families:
1. The third line writes $i \in [k]$ instead of $i \in [k+1]$.
2. The fourth line writes $j \in [n]$, omitting the range $i \in [k+1]$ of the free index $i$ in $\neg p_{i, j}$.

**Proposition 0 (Satisfiability under the literal quantifier typo).** *For all integers $n \ge k \ge 1$, the CNF obtained by reading the third line literally with $i \in [k]$ (and $i \in [k+1], j \in [n]$ on the fourth line) is satisfiable.*

*Proof.* Define the truth assignment $\alpha$ by $\alpha(p_{i, i}) := \top$ and $\alpha(q_{i, i}) := \top$ for every $i \in [k]$, and $\alpha(v) := \bot$ for all other variables (in particular, $\alpha(p_{k+1, j}) = \bot$ for all $j \in [n]$). Every clause $\neg p_{i, j} \vee \neg p_{l, j}$ ($i \neq l$) is satisfied because at most one $i \in [k+1]$ satisfies $\alpha(p_{i, j}) = \top$; every clause $\neg q_{j, \lambda} \vee \neg q_{j', \lambda}$ ($j \neq j'$) is satisfied because at most one $j \in [n]$ satisfies $\alpha(q_{j, \lambda}) = \top$; every clause $\bigvee_{j \in [n]} p_{i, j}$ for $i \in [k]$ is satisfied by $p_{i, i}$; and every clause $\neg p_{i, j} \vee \bigvee_{\lambda \in [k]} q_{j, \lambda}$ is satisfied because whenever $\alpha(p_{i, j}) = \top$, we have $i = j \in [k]$ and $\alpha(q_{j, j}) = \top$. $\square$

Accordingly, as specified in the target statement and intended by Dantchev–Martin's own text ("$\mathrm{PHP}_{k+1, n, k}$", a strong parameterized contradiction), we work throughout with the typo-corrected unsatisfiable CNF formula $\mathrm{PHP}_{k+1, n, k}$ over the $N = (k+1)n + nk = (2k+1)n$ Boolean variables $\{p_{i, j} : i \in [k+1], j \in [n]\} \cup \{q_{j, \lambda} : j \in [n], \lambda \in [k]\}$, consisting of the four axiom families:
$$\begin{aligned}
\text{(A1)}\quad & \neg p_{i, j} \vee \neg p_{l, j} && (1 \le i < l \le k+1,\; j \in [n]), \\
\text{(A2)}\quad & \neg q_{j, \lambda} \vee \neg q_{j', \lambda} && (1 \le j < j' \le n,\; \lambda \in [k]), \\
\text{(A3)}\quad & \bigvee_{j \in [n]} p_{i, j} && (i \in [k+1]), \\
\text{(A4)}\quad & \neg p_{i, j} \vee \bigvee_{\lambda \in [k]} q_{j, \lambda} && (i \in [k+1],\; j \in [n]).
\end{aligned}$$
*(Since clauses are sets of literals, writing $1 \le i < l \le k+1$ in (A1) and $1 \le j < j' \le n$ in (A2) yields the exact same clause set as $i \neq l$ and $j \neq j'$.)* The total number of distinct axiom clauses in $\mathrm{PHP}_{k+1, n, k}$ is
$$M(k, n) \;=\; k\binom{n}{2} + \binom{k+1}{2}n + (k+1)n + (k+1) \;=\; k\binom{n}{2} + \frac{(k+1)(k+2)}{2}n + (k+1).$$
Note that $\mathrm{PHP}_{k+1, n, k}$ is unsatisfiable for all integers $k \ge 1$ and $n \ge 1$: any assignment satisfying (A3) and (A1) selects $k+1$ distinct indices $j_1, \dots, j_{k+1} \in [n]$ with $p_{i, j_i} = \top$ (impossible if $n \le k$), and then (A4) assigns each $j_i$ some $\lambda_i \in [k]$ with $q_{j_i, \lambda_i} = \top$, forcing a collision $q_{j_a, \lambda} = q_{j_b, \lambda} = \top$ ($a \neq b$) contradicting (A2).

### 1.3 Proof Systems and Size Measures

Following `arXiv:1204.2983` (`main.tex` L70–120) and Dantchev–Martin–Szeider (*FOCS* 2007 / *Comput. Complexity* **20**, 2011):
- **$\mathrm{Res}(1)$ (DAG-like Resolution):** Operates on clauses (disjunctions of literals, viewed as sets) via the binary resolution rule $\frac{A \vee x \quad B \vee \neg x}{A \vee B}$ and optionally the weakening rule $\frac{A}{A \vee \ell}$. A refutation of a CNF $\Sigma$ is a directed acyclic graph (DAG) whose sources are axioms of $\Sigma$, internal nodes follow valid inference rules, and unique sink is the empty clause $\bot$. The *size* of a refutation is the number of nodes (clauses) in the DAG (`main.tex` L75); we also bound the *total literal length* (sum of clause widths across all nodes). A *weakening-free* (strict) $\mathrm{Res}(1)$ refutation uses only the binary resolution rule.
- **$\mathrm{p\text{-}Res}(1)$ (Parameterized Resolution):** Given a parameterized contradiction $(\mathcal{F}, k)$ on $N$ variables $x_1, \dots, x_N$, $\mathrm{p\text{-}Res}(1)$ is $\mathrm{Res}(1)$ applied to
  $$\mathcal{F} \;\cup\; \mathcal{W}_k, \qquad \mathcal{W}_k := \bigl\{\neg x_{a_1} \vee \dots \vee \neg x_{a_{k+1}} : 1 \le a_1 < \dots < a_{k+1} \le N\bigr\}$$
  (`main.tex` eq. `(equ:W[2])`), counting only those clauses from $\mathcal{W}_k$ that actually appear as sources in the refutation DAG.
- **$\mathrm{Res}^*(1)$ and $\mathrm{p\text{-}Res}^*(1)$ (Tree-like Resolution / Parameterized Tree-like Resolution):** The restrictions of $\mathrm{Res}(1)$ and $\mathrm{p\text{-}Res}(1)$ in which the underlying refutation DAG is a tree.
- **$\mathrm{Res}(2)$ and $\mathrm{p\text{-}Res}(2)$:** Bounded-conjunction Resolution on $2$-clauses (disjunctions of conjunctions of at most $2$ literals), with the four rules of `main.tex` L86 ($\wedge$-introduction for $|I_1 \cup I_2| \le 2$, cut $\frac{P \vee \bigvee_{i \in I} \ell_i \quad Q \vee \bigwedge_{i \in I} \neg \ell_i}{P \vee Q}$, and both weakenings).
- **FPT-boundedness (`main.tex` L72):** A parameterized family $\{(\mathcal{F}_{k,n}, k)\}$ admits *fpt-bounded* refutations in a system $P$ if there exist a computable function $f : \mathbb{N} \to \mathbb{N}$ and a constant $c > 0$ independent of $k$ such that every $(\mathcal{F}_{k,n}, k)$ has a $P$-refutation of size at most $f(k) \cdot |\mathcal{F}_{k,n}|^c$ (equivalently $f(k) \cdot n^{O(1)}$, since $|\mathcal{F}_{k,n}| = \Theta(k n^2 + k^2 n)$ and $N = (2k+1)n$).

### 1.4 Summary of Main Results

| Theorem | System | Bound on $\mathrm{PHP}_{k+1, n, k}$ | Significance |
|---|---|---|---|
| **Theorem 1** | Plain weakening-free $\mathrm{Res}(1)$ (hence $\mathrm{p\text{-}Res}(1)$) | Upper bound $\le k\bigl(\binom{2k}{k}+1\bigr)\binom{n}{2} + O(4^k k^{5/2} n) = O(4^k k^{1/2} n^2 + 4^k k^{5/2} n)$ (literal length $O(4^k k^{3/2} n^3 + 4^k k^{7/2} n^2)$) | **Disproves** the Dantchev–Martin conjecture (`1204.2983` L284; `DM14` L1072): $\mathrm{PHP}_{k+1, n, k}$ is FPT-bounded even in plain $\mathrm{Res}(1)$ with zero $\mathcal{W}_k$ clauses and zero weakenings |
| **Theorem 2(a)** | Plain $\mathrm{Res}(1)$ | Lower bound $> M(k, n) > k\binom{n}{2} = \Omega(k n^2)$ ($n \ge k+1$) | $\mathrm{PHP}_{k+1, n, k}$ is minimally unsatisfiable; quadratic dependence on $n$ in Theorem 1 is optimal |
| **Theorem 2(b)** | Full $\mathrm{p\text{-}Res}(1)$ | Lower bound $2^{\Omega(k)}$ ($n \ge 2k$) | Single-exponential dependence on $k$ is unavoidable even with $\mathcal{W}_k$ clauses (no $\mathrm{poly}(k, n)$ refutation) |
| **Theorem 3** | Tree-like $\mathrm{p\text{-}Res}^*(1)$ (hence $\mathrm{Res}^*(1)$) | Lower bound $\ge \binom{n+1}{\lceil (k+1)/2 \rceil}$ (all $k, n \ge 1$; $= (n/k)^{\Omega(k)}$ for $n \ge k$) | **Not FPT-bounded** in tree-like $\mathrm{p\text{-}Res}^*(1)$: $\mathrm{PHP}_{k+1, n, k}$ sharply separates DAG-like $\mathrm{p\text{-}Res}(1)$ from tree-like $\mathrm{p\text{-}Res}^*(1)$ |
| **Proposition 4** | Plain $\mathrm{Res}(2)$ (hence $\mathrm{p\text{-}Res}(2)$) | Upper bound $O(2^k k^2 n^2)$ | Confirms Dantchev–Martin's upper-bound remark for $\mathrm{p\text{-}Res}(2)$ explicitly |

---

## 2. Theorem 1: FPT-Bounded Plain $\mathrm{Res}(1)$ Refutation of $\mathrm{PHP}_{k+1, n, k}$

### 2.1 Statement

**Theorem 1 (Disproof of the Dantchev–Martin Conjecture).** *For every pair of integers $k \ge 1$ and $n \ge 1$, the CNF formula $\mathrm{PHP}_{k+1, n, k}$ admits an explicit, weakening-free, non-tautological plain $\mathrm{Res}(1)$ refutation (using zero $\mathbf{W}[2]$ cardinality-exclusion clauses and zero weakening steps) whose DAG size (total number of axioms plus derived clauses) satisfies*
$$S(k, n) \;\le\; k\left(\binom{2k}{k} + 1\right)\binom{n}{2} \;+\; \left((k+1)(k^2+k+1)\binom{2k+1}{k} + \frac{(k+1)(k+2)}{2}\right)n \;+\; (k+1).$$
*In particular, using the elementary inequality $\binom{2k}{k} \le 4^k / \sqrt{2k+1}$, we have*
$$S(k, n) \;=\; O\!\left(4^k k^{1/2} n^2 + 4^k k^{5/2} n\right),$$
*every clause in the refutation has width at most $(k+1)n$, and the total literal length (sum of widths) is $O(4^k k^{3/2} n^3 + 4^k k^{7/2} n^2)$. Consequently, $\mathrm{PHP}_{k+1, n, k}$ admits FPT-bounded refutations in both $\mathrm{Res}(1)$ and $\mathrm{p\text{-}Res}(1)$, refuting the conjecture of Dantchev–Martin (`arXiv:1204.2983`, L284; `DM14`, L1072).*

*(Remark: Adding any extra axioms—such as functionality axioms $\neg p_{i, j} \vee \neg p_{i, j'}$ or $\neg q_{j, \lambda} \vee \neg q_{j, \lambda'}$, or the parameterized clauses $\mathcal{W}_k$—only enlarges the set of available axioms, so the identical refutation proves FPT-boundedness for every strengthened variant as well.)*

### 2.2 Combinatorial Preliminaries

Define the index family
$$\mathcal{P}_k \;:=\; \bigl\{(I, H) : I \subseteq [k+1],\; H \subseteq [k],\; |I| = |H| + 1\bigr\},$$
and for $t \in \{0, 1, \dots, n\}$ and $(I, H) \in \mathcal{P}_k$, define the purely positive target clause
$$C(t, I, H) \;:=\; \bigvee_{i \in I} \bigvee_{j = t+1}^{n} p_{i, j} \;\vee\; \bigvee_{j = 1}^{t} \bigvee_{\lambda \in [k] \setminus H} q_{j, \lambda}.$$
*(Empty disjunctions are empty sets of literals; in particular, at $t = n$ and $(I, H) = ([k+1], [k]) \in \mathcal{P}_k$, both disjunctions are empty and $C(n, [k+1], [k]) = \bot$.)*

Semantically, $C(t, I, H)$ asserts that the $|I|$ pigeons in $I$ cannot all land inside the prefix $U_t := \{1, \dots, t\}$ while using only the $|H| = |I| - 1$ holes in $H$.

**Lemma 2.1 (Exact Counting Identities).** *For every integer $k \ge 1$:*
1. $|\mathcal{P}_k| = \sum_{h=0}^{k} \binom{k+1}{h+1}\binom{k}{h} = \binom{2k+1}{k}$.
2. *The number of triples $(I', H', \lambda)$ with $(I', H') \in \mathcal{P}_k$, $|H'| \le k-1$, and $\lambda \in [k] \setminus H'$ is*
   $$\sum_{h'=0}^{k-1} \binom{k+1}{h'+1}\binom{k}{h'}(k - h') \;=\; k\binom{2k}{k}.$$
3. $\binom{2k}{k} \le \frac{4^k}{\sqrt{2k+1}}$ *and* $\binom{2k+1}{k} = \frac{2k+1}{k+1}\binom{2k}{k} \le \frac{2 \cdot 4^k}{\sqrt{2k+1}}$.

*Proof.*
1. Replacing $\binom{k}{h}$ with $\binom{k}{k-h}$ and applying Vandermonde's identity gives $\sum_{h=0}^k \binom{k+1}{h+1}\binom{k}{k-h} = \binom{(k+1)+k}{k+1} = \binom{2k+1}{k}$.
2. Using $\binom{k}{h'}(k - h') = k\binom{k-1}{h'} = k\binom{k-1}{k-1-h'}$, the sum equals
   $$k \sum_{h'=0}^{k-1} \binom{k+1}{h'+1}\binom{k-1}{k-1-h'} \;=\; k \sum_{r=0}^{k} \binom{k+1}{r}\binom{k-1}{k-r} \;=\; k\binom{2k}{k},$$
   where the $r = 0$ term vanishes because $\binom{k-1}{k} = 0$.
3. We prove $\binom{2k}{k}^2 (2k+1) \le 4^{2k}$ by induction on $k \ge 0$. For $k = 0$, $1^2 \cdot 1 = 1 = 4^0$. For the inductive step $k \to k+1$, since $\binom{2k+2}{k+1} = \frac{2(2k+1)}{k+1}\binom{2k}{k} = 4 \cdot \frac{2k+1}{2k+2}\binom{2k}{k}$,
   $$\binom{2k+2}{k+1}^2 (2k+3) \;=\; 4^2 \cdot \frac{(2k+1)^2}{(2k+2)^2} (2k+3) \binom{2k}{k}^2 \;\le\; 4^2 \cdot \frac{(2k+1)(2k+3)}{(2k+2)^2} \cdot 4^{2k} \;<\; 4^{2(k+1)},$$
   because $(2k+1)(2k+3) = 4k^2 + 8k + 3 < 4k^2 + 8k + 4 = (2k+2)^2$. Finally, $\binom{2k+1}{k} = \frac{2k+1}{k+1}\binom{2k}{k} \le 2\binom{2k}{k}$ since $2k+1 < 2k+2$. $\square$

### 2.3 Construction and Proof of Theorem 1

By induction on $t = 0, 1, \dots, n$, we construct a weakening-free, non-tautological $\mathrm{Res}(1)$ derivation $\pi$ containing, for every $(I, H) \in \mathcal{P}_k$, a clause $C^*(t, I, H) \subseteq C(t, I, H)$.

**Base case ($t = 0$).** For every $(I, H) \in \mathcal{P}_k$, since $|I| = |H| + 1 \ge 1$, let $i_0 := \min(I) \in I$ and set
$$C^*(0, I, H) \;:=\; \bigvee_{j = 1}^{n} p_{i_0, j}.$$
This is the axiom (A3) for pigeon $i_0$, and clearly $C^*(0, I, H) \subseteq \bigvee_{i \in I}\bigvee_{j=1}^n p_{i, j} = C(0, I, H)$.

**Inductive step ($t - 1 \to t$, for $t = 1, \dots, n$).** Assume that for every $(I', H') \in \mathcal{P}_k$ we have already derived a clause $C^*(t-1, I', H') \subseteq C(t-1, I', H')$. Note that since $C(t-1, I', H')$ contains only positive literals, every $C^*(t-1, I', H')$ is purely positive. We advance from $t - 1$ to $t$ in three stages.

#### Stage 1 (Sweeping out $q_{j, \lambda}$ for $j < t$ via unguarded (A2))

For every triple $(I', H', \lambda)$ with $(I', H') \in \mathcal{P}_k$, $|H'| \le k-1$, and $\lambda \in [k] \setminus H'$:
Observe that
$$C(t-1, I', H') \;=\; \bigvee_{l \in I'} \bigvee_{j = t+1}^{n} p_{l, j} \;\vee\; \bigvee_{l \in I'} p_{l, t} \;\vee\; \bigvee_{j = 1}^{t-1} \bigvee_{\mu \in [k] \setminus (H' \cup \{\lambda\})} q_{j, \mu} \;\vee\; \bigvee_{j = 1}^{t-1} q_{j, \lambda}.$$
Set $D_0 := C^*(t-1, I', H')$. For $j = 1, 2, \dots, t - 1$:
- If $q_{j, \lambda} \in D_{j-1}$, resolve $D_{j-1}$ with the axiom (A2) $\neg q_{j, \lambda} \vee \neg q_{t, \lambda}$ on pivot $q_{j, \lambda}$ to obtain $D_j := (D_{j-1} \setminus \{q_{j, \lambda}\}) \cup \{\neg q_{t, \lambda}\}$.
- Otherwise ($q_{j, \lambda} \notin D_{j-1}$), set $D_j := D_{j-1}$.

**Soundness and non-tautology of Stage 1:** Since $D_0 \subseteq C(t-1, I', H')$ contains only positive literals and no $q_{t, \cdot}$ literals, and each resolution step only removes $q_{j, \lambda}$ ($j < t$) and introduces at most $\neg q_{t, \lambda}$, no step ever produces a complementary pair of literals. Setting $E(t, I', H', \lambda) := D_{t-1}$, we have
$$E(t, I', H', \lambda) \;\subseteq\; \bigvee_{l \in I'} \bigvee_{j = t+1}^{n} p_{l, j} \;\vee\; \bigvee_{l \in I'} p_{l, t} \;\vee\; \bigvee_{j = 1}^{t-1} \bigvee_{\mu \in [k] \setminus (H' \cup \{\lambda\})} q_{j, \mu} \;\vee\; \neg q_{t, \lambda},$$
using at most $t - 1$ resolution steps per triple $(I', H', \lambda)$. By Lemma 2.1(2), Stage 1 performs at most $k\binom{2k}{k}(t - 1)$ resolution steps at level $t$, hence at most
$$\sum_{t=1}^{n} k\binom{2k}{k}(t - 1) \;=\; k\binom{2k}{k}\binom{n}{2}$$
resolution steps across all $t = 1, \dots, n$.

#### Stage 2 (Deriving $F(t, I, H, i) \subseteq C(t, I, H) \vee \neg p_{i, t}$)

Fix any $(I, H) \in \mathcal{P}_k$ with $|H| = h \in \{0, 1, \dots, k\}$ and $|I| = h + 1$, and abbreviate $B := C(t, I, H)$:
$$B \;=\; \bigvee_{i \in I} \bigvee_{j = t+1}^{n} p_{i, j} \;\vee\; \bigvee_{j = 1}^{t} \bigvee_{\mu \in [k] \setminus H} q_{j, \mu}.$$
For each $i \in I$, we construct a clause $F(t, I, H, i) \subseteq B \vee \neg p_{i, t}$ as follows. Start with axiom (A4) for $(i, t)$:
$$G_0 \;:=\; \neg p_{i, t} \;\vee\; \bigvee_{\mu \in [k] \setminus H} q_{t, \mu} \;\vee\; \bigvee_{\lambda \in H} q_{t, \lambda}.$$
Note that every literal $q_{t, \mu}$ with $\mu \in [k] \setminus H$ already belongs to $B$. List $H = \{\lambda_1, \dots, \lambda_h\}$ (empty if $h = 0$). For $r = 1, \dots, h$, maintaining the invariant
$$G_{r-1} \;\subseteq\; B \;\vee\; \neg p_{i, t} \;\vee\; \bigvee_{s = r}^{h} q_{t, \lambda_s},$$
do the following:
- If $q_{t, \lambda_r} \notin G_{r-1}$, set $G_r := G_{r-1}$.
- Otherwise ($q_{t, \lambda_r} \in G_{r-1}$): set $I' := I \setminus \{i\}$ and $H' := H \setminus \{\lambda_r\}$. Then $|I'| = h = |H'| + 1$, so $(I', H') \in \mathcal{P}_k$, $|H'| = h - 1 \le k - 1$, and $\lambda_r \in [k] \setminus H'$. Thus $K_0 := E(t, I', H', \lambda_r)$ was derived in Stage 1 and satisfies
  $$K_0 \;\subseteq\; \underbrace{\bigvee_{l \in I'} \bigvee_{j = t+1}^{n} p_{l, j}}_{\subseteq B} \;\vee\; \bigvee_{l \in I'} p_{l, t} \;\vee\; \underbrace{\bigvee_{j = 1}^{t-1} \bigvee_{\mu \in [k] \setminus H} q_{j, \mu}}_{\subseteq B} \;\vee\; \neg q_{t, \lambda_r} \;\subseteq\; B \;\vee\; \bigvee_{l \in I'} p_{l, t} \;\vee\; \neg q_{t, \lambda_r}.$$
  List $I' = \{l_1, \dots, l_h\}$ and eliminate each $p_{l_a, t}$ ($a = 1, \dots, h$): if $p_{l_a, t} \in K_{a-1}$, resolve $K_{a-1}$ with axiom (A1) $\neg p_{i, t} \vee \neg p_{l_a, t}$ on pivot $p_{l_a, t}$ (valid since $l_a \in I' = I \setminus \{i\}$ implies $l_a \neq i$) to get $K_a := (K_{a-1} \setminus \{p_{l_a, t}\}) \cup \{\neg p_{i, t}\}$; otherwise set $K_a := K_{a-1}$. Set $K := K_h$.
  - **Non-tautology of $K_a$:** $K_0$ contains no literal $p_{i, t}$ (since $i \notin I'$) and no positive $q_{t, \cdot}$ literals (since all $q$-literals in $K_0$ have $j \le t - 1$), while the only negative literals ever present in $K_a$ are at most $\neg q_{t, \lambda_r}$ and $\neg p_{i, t}$. Hence no complementary pair can arise.
  - Now $K \subseteq B \vee \neg p_{i, t} \vee \neg q_{t, \lambda_r}$.
  - **Subcase (i):** If $\neg q_{t, \lambda_r} \notin K$, then $K \subseteq B \vee \neg p_{i, t}$ already; terminate the $r$-loop early and set $F(t, I, H, i) := K$.
  - **Subcase (ii):** If $\neg q_{t, \lambda_r} \in K$, resolve $G_{r-1}$ (which contains $q_{t, \lambda_r}$) with $K$ (which contains $\neg q_{t, \lambda_r}$) on pivot $q_{t, \lambda_r}$ to obtain $G_r := (G_{r-1} \setminus \{q_{t, \lambda_r}\}) \cup (K \setminus \{\neg q_{t, \lambda_r}\})$.
    - **Non-tautology of $G_r$:** The only negative literal that can appear in $G_r$ is $\neg p_{i, t}$, whereas $p_{i, t} \notin B \cup \{q_{t, \lambda_s} : s \ge r+1\}$. Thus $G_r$ is non-tautological and satisfies $G_r \subseteq B \vee \neg p_{i, t} \vee \bigvee_{s = r+1}^{h} q_{t, \lambda_s}$.

If the loop completes all $r = 1, \dots, h$, set $F(t, I, H, i) := G_h \subseteq B \vee \neg p_{i, t}$.

**Step count for Stage 2:** For each $i \in I$ and each $r \in \{1, \dots, h\}$, we perform at most $h$ resolutions to form $K$ and at most $1$ resolution to form $G_r$, i.e., at most $h(h+1)$ steps per $i \in I$, and hence at most $(h+1) \cdot h(h+1) = h(h+1)^2$ steps for $(I, H)$ at level $t$.

#### Stage 3 (Eliminating $p_{i, t}$ for $i \in I$)

Keep $(I, H) \in \mathcal{P}_k$ with $|H| = h, |I| = h+1$ and $B = C(t, I, H)$. Note that
$$C^*(t-1, I, H) \;\subseteq\; C(t-1, I, H) \;=\; \underbrace{\bigvee_{i \in I} \bigvee_{j = t+1}^{n} p_{i, j}}_{\subseteq B} \;\vee\; \bigvee_{i \in I} p_{i, t} \;\vee\; \underbrace{\bigvee_{j = 1}^{t-1} \bigvee_{\mu \in [k] \setminus H} q_{j, \mu}}_{\subseteq B} \;\subseteq\; B \;\vee\; \bigvee_{i \in I} p_{i, t}.$$
List $I = \{i_1, \dots, i_{h+1}\}$ and set $L_0 := C^*(t-1, I, H)$. For $r = 1, \dots, h+1$, maintaining $L_{r-1} \subseteq B \vee \bigvee_{s = r}^{h+1} p_{i_s, t}$:
- If $p_{i_r, t} \notin L_{r-1}$, set $L_r := L_{r-1}$.
- Otherwise ($p_{i_r, t} \in L_{r-1}$): take $F := F(t, I, H, i_r) \subseteq B \vee \neg p_{i_r, t}$ from Stage 2.
  - If $\neg p_{i_r, t} \notin F$, then $F \subseteq B$ already; terminate early and set $C^*(t, I, H) := F$.
  - Otherwise ($\neg p_{i_r, t} \in F$), resolve $L_{r-1}$ with $F$ on pivot $p_{i_r, t}$ to obtain $L_r := (L_{r-1} \setminus \{p_{i_r, t}\}) \cup (F \setminus \{\neg p_{i_r, t}\})$.
    - **Non-tautology of $L_r$:** $L_{r-1}$ is purely positive, and the only negative literal in $F$ is the pivot $\neg p_{i_r, t}$, so $L_r$ is purely positive (hence non-tautological) and satisfies $L_r \subseteq B \vee \bigvee_{s=r+1}^{h+1} p_{i_s, t}$.

If the loop completes all $r = 1, \dots, h+1$, set $C^*(t, I, H) := L_{h+1} \subseteq B = C(t, I, H)$. Stage 3 uses at most $h+1$ resolution steps for $(I, H)$ at level $t$.

#### Completion ($t = n$) and Exact Size / Width Accounting

At $t = n$, for $(I, H) = ([k+1], [k]) \in \mathcal{P}_k$, the invariant gives
$$C^*(n, [k+1], [k]) \;\subseteq\; C(n, [k+1], [k]) \;=\; \bot,$$
so $C^*(n, [k+1], [k]) = \bot$. Restricting the constructed DAG to the ancestors of this sink $\bot$ (including any case where $\bot$ is reached early, e.g., $n < k$) yields a unique-sink, weakening-free, non-tautological plain $\mathrm{Res}(1)$ refutation of $\mathrm{PHP}_{k+1, n, k}$ of at most the same size, maximum width, and total literal length.

**Total DAG size:**
- Axiom nodes: at most $M(k, n) = k\binom{n}{2} + \frac{(k+1)(k+2)}{2}n + (k+1)$.
- Stage 1 resolution nodes (across $t = 1, \dots, n$): at most $k\binom{2k}{k}\binom{n}{2}$.
- Stages 2 and 3 resolution nodes (across $t = 1, \dots, n$): for each $(I, H) \in \mathcal{P}_k$ with $|H| = h$, Stages 2 and 3 perform at most $h(h+1)^2 + (h+1) = (h+1)(h^2+h+1) \le (k+1)(k^2+k+1)$ steps per $t$. Summing over $(I, H) \in \mathcal{P}_k$ (by Lemma 2.1(1)) and $t = 1, \dots, n$ yields at most $(k+1)(k^2+k+1)\binom{2k+1}{k} n$ nodes.

Adding all three counts yields the exact upper bound claimed in Theorem 1:
$$S(k, n) \;\le\; k\left(\binom{2k}{k} + 1\right)\binom{n}{2} \;+\; \left((k+1)(k^2+k+1)\binom{2k+1}{k} + \frac{(k+1)(k+2)}{2}\right)n \;+\; (k+1).$$
Substituting Lemma 2.1(3) gives $S(k, n) = O(4^k k^{1/2} n^2 + 4^k k^{5/2} n)$.

**Maximum clause width and total literal length:**
- For any $t \in \{0, \dots, n\}$ and $(I, H) \in \mathcal{P}_k$ with $|H| = h$, $|C(t, I, H)| = (h+1)(n-t) + (k-h)t$. As a linear function of $t \in [0, n]$, its maximum occurs at an endpoint: at $t = 0$ it is $(h+1)n \le (k+1)n$, and at $t = n$ it is $(k-h)n \le kn$. Thus $|C(t, I, H)| \le (k+1)n$.
- Moreover, for $1 \le t \le n$ and $0 \le h' \le k - 1$, $|C(t-1, I', H')| = (h'+1)(n-t+1) + (k-h')(t-1)$ is linear in $t \in [1, n]$: at $t = 1$ it equals $(h'+1)n \le kn$, and at $t = n$ it equals $(h'+1) + (k-h')(n-1)$, which is linear in $h' \in [0, k-1]$ with endpoint values $1 + k(n-1) = kn - (k-1) \le kn$ ($h' = 0$) and $k + (n-1) = kn - (k-1)(n-1) \le kn$ ($h' = k-1$). Hence $|C(t-1, I', H')| \le kn$.
- Every axiom has width at most $\max(2, n, k+1) \le (k+1)n$ (for all $k, n \ge 1$).
- Every Stage 1 clause $D_j \subseteq C(t-1, I', H') \cup \{\neg q_{t, \lambda}\}$ (with $|H'| = h' \le k-1$) has width at most $|C(t-1, I', H')| + 1 \le kn + 1 \le (k+1)n$ (since $n \ge 1$).
- Every Stage 2 clause $K_a$ is obtained from $K_0 = E(t, I', H', \lambda_r)$ ($|H'| = h - 1 \le k-1$) by resolving away $p_{l, t}$ literals (each step removes a literal while adding at most the single literal $\neg p_{i, t}$); hence $|K_a| \le |K_0| \le kn + 1 \le (k+1)n$ (if no $p_{l, t}$ was resolved, $\neg p_{i, t}$ is not added; if at least one $p_{l, t}$ was resolved, removing it offsets adding $\neg p_{i, t}$).
- Every Stage 2 clause $G_r \subseteq B \cup \{\neg p_{i, t}\} \cup \{q_{t, \lambda_s} : s \ge r+1\}$ (for $t \ge 1, |H| = h$) has width at most
  $$(h+1)(n-t) + (k-h)t + h + 1 \;=\; (h+1)n + (k - 2h - 1)t + h + 1.$$
  Linear in $t \in [1, n]$: at $t = 1$ it equals $(h+1)n + (k - h) = (k+1)n - (k-h)(n-1) \le (k+1)n$; at $t = n$ it equals $(k-h)n + h + 1 = kn - h(n-1) + 1 \le kn + 1 \le (k+1)n$.
- For Stage 3: $L_0 = C^*(t-1, I, H) \subseteq C(t-1, I, H)$ has width at most $(k+1)n$ by the first bullet above, and for every $r \in \{1, \dots, h+1\}$, the Stage 3 invariant gives $L_r \subseteq B \cup \{p_{i_s, t} : s \ge r+1\}$, so $|L_r| \le |B| + (h + 1 - r) \le |B| + h < |B| + h + 1 \le (k+1)n$ by the exact endpoint bound just established for $G_r$.

Hence every clause in the refutation has width at most $(k+1)n$, so the total literal length is at most $(k+1)n \cdot S(k, n) = O(4^k k^{3/2} n^3 + 4^k k^{7/2} n^2)$. $\square$

---

## 3. Theorem 2: Matching Lower Bounds in $n$ and $k$

Theorem 1 achieves size $O(4^k k^{1/2} n^2 + 4^k k^{5/2} n)$. We now show that neither the quadratic dependence $\Theta(n^2)$ (for plain $\mathrm{Res}(1)$) nor the single-exponential dependence $2^{\Theta(k)}$ (even for full $\mathrm{p\text{-}Res}(1)$) can be substantially improved.

**Theorem 2 (Matching Lower Bounds).**
1. *(Minimal unsatisfiability and $\Omega(k n^2)$ lower bound in plain $\mathrm{Res}(1)$):* For every $k \ge 1$ and $n \ge k + 1$, $\mathrm{PHP}_{k+1, n, k}$ is **minimally unsatisfiable**: deleting any single axiom from $\mathrm{PHP}_{k+1, n, k}$ yields a satisfiable CNF. Consequently, every plain $\mathrm{Res}(1)$ refutation of $\mathrm{PHP}_{k+1, n, k}$ must use all $M(k, n)$ axioms and has DAG size strictly greater than
   $$M(k, n) \;=\; k\binom{n}{2} + \frac{(k+1)(k+2)}{2}n + (k+1) \;>\; k\binom{n}{2} \;=\; \Omega(k n^2).$$
2. *($2^{\Omega(k)}$ lower bound in full $\mathrm{p\text{-}Res}(1)$):* There exists an absolute constant $c > 0$ such that for all integers $k \ge 1$ and $n \ge 2k$, every $\mathrm{p\text{-}Res}(1)$ refutation of $\mathrm{PHP}_{k+1, n, k}$ has DAG size at least $2^{c k}$. In particular, $\mathrm{PHP}_{k+1, n, k}$ does not admit $\mathrm{poly}(k, n)$-size refutations even in $\mathrm{p\text{-}Res}(1)$.

### 3.1 Proof of Theorem 2(a)

Fix $k \ge 1$ and $n \ge k + 1$. We verify that deleting any single clause $A \in \mathrm{PHP}_{k+1, n, k}$ yields a satisfiable CNF by exhibiting an explicit truth assignment $\alpha$ (where all unspecified variables are set to $\bot$) satisfying $\mathrm{PHP}_{k+1, n, k} \setminus \{A\}$:
- **Deleted (A1) clause $\neg p_{i_1, j_0} \vee \neg p_{i_2, j_0}$ ($i_1 \neq i_2 \in [k+1], j_0 \in [n]$):** Choose $k - 1$ distinct indices $\{j_i : i \in [k+1] \setminus \{i_1, i_2\}\} \subseteq [n] \setminus \{j_0\}$ (possible since $n - 1 \ge k > k - 1$). Set $p_{i_1, j_0} = p_{i_2, j_0} = \top$, $p_{i, j_i} = \top$ for $i \notin \{i_1, i_2\}$, and map the $k$ distinct vertices $\{j_0\} \cup \{j_i : i \notin \{i_1, i_2\}\}$ bijectively to $[k]$ via $q$. Every clause except $\neg p_{i_1, j_0} \vee \neg p_{i_2, j_0}$ is satisfied.
- **Deleted (A2) clause $\neg q_{j_1, \lambda_0} \vee \neg q_{j_2, \lambda_0}$ ($j_1 \neq j_2 \in [n], \lambda_0 \in [k]$):** Choose $k - 1$ distinct indices $j_3, \dots, j_{k+1} \in [n] \setminus \{j_1, j_2\}$ (possible since $n - 2 \ge k - 1$). Set $p_{i, j_i} = \top$ for all $i \in [k+1]$, set $q_{j_1, \lambda_0} = q_{j_2, \lambda_0} = \top$, and map $\{j_3, \dots, j_{k+1}\}$ bijectively to $[k] \setminus \{\lambda_0\}$ via $q$. Every clause except $\neg q_{j_1, \lambda_0} \vee \neg q_{j_2, \lambda_0}$ is satisfied.
- **Deleted (A3) clause $\bigvee_{j \in [n]} p_{i_0, j}$ ($i_0 \in [k+1]$):** Leave $p_{i_0, j} = \bot$ for all $j \in [n]$. Map the $k$ pigeons $[k+1] \setminus \{i_0\}$ injectively to $\{1, \dots, k\} \subseteq [n]$ via $p$, and set $q_{\lambda, \lambda} = \top$ for $\lambda \in [k]$. Every clause except (A3) for $i_0$ is satisfied.
- **Deleted (A4) clause $\neg p_{i_0, j_0} \vee \bigvee_{\lambda \in [k]} q_{j_0, \lambda}$ ($i_0 \in [k+1], j_0 \in [n]$):** Choose $k$ distinct indices $\{j_i : i \in [k+1] \setminus \{i_0\}\} \subseteq [n] \setminus \{j_0\}$ (possible since $n - 1 \ge k$). Set $p_{i_0, j_0} = \top$ (with $q_{j_0, \lambda} = \bot$ for all $\lambda \in [k]$), set $p_{i, j_i} = \top$ for $i \neq i_0$, and map $\{j_i : i \neq i_0\}$ bijectively to $[k]$ via $q$. Every clause except (A4) for $(i_0, j_0)$ is satisfied.

Because any sound $\mathrm{Res}(1)$ refutation of $\mathrm{PHP}_{k+1, n, k}$ cannot derive $\bot$ from a proper satisfiable subset of its axioms, all $M(k, n)$ axioms must appear as distinct sources in the refutation DAG, together with at least one derived sink $\bot$, so the DAG size is at least $M(k, n) + 1 > k\binom{n}{2}$. $\square$

*(Remark: The assignments above have Hamming weight $2k$, $2k + 1$, or $2k + 2$—all strictly greater than $k$ for $k \ge 1$—and therefore falsify $\mathbf{W}[2]$ clauses in $\mathcal{W}_k$, so Theorem 2(a) is stated specifically for plain $\mathrm{Res}(1)$.)*

### 3.2 Proof of Theorem 2(b)

We first record the standard subclause-propagation lemma under restrictions.

**Lemma 3.1 (Restriction and Subclause Propagation).** *Let $\pi = (C_1, \dots, C_S)$ be a $\mathrm{Res}(1)$ refutation (possibly using weakening) of a CNF $\Sigma$, and let $\rho$ be a partial truth assignment such that for every axiom $A \in \Sigma$ appearing in $\pi$ with $A \restriction \rho \neq \top$, there exists $A' \in \Sigma'$ with $A' \subseteq A \restriction \rho$. Then $\Sigma'$ admits a weakening-free $\mathrm{Res}(1)$ refutation $\pi'$ of DAG size $S' \le S$.*

*Proof.* Construct $\pi'$ inductively for $m = 1, \dots, S$, maintaining the invariant that for every $m$ with $C_m \restriction \rho \neq \top$, there is a clause $D_m \in \pi'$ with $D_m \subseteq C_m \restriction \rho$, while adding at most one node to $\pi'$ per step $m$:
- If $C_m \restriction \rho = \top$, add no node.
- If $C_m \in \Sigma$ is an axiom, add $D_m := A' \in \Sigma'$ satisfying $A' \subseteq C_m \restriction \rho$ ($1$ node).
- If $C_m$ is obtained by weakening from $C_a$ ($a < m$), then $C_a \subseteq C_m$ forces $C_a \restriction \rho \neq \top$, so $D_m := D_a \subseteq C_a \restriction \rho \subseteq C_m \restriction \rho$ ($0$ new nodes).
- If $C_m = (C_a \setminus \{x\}) \cup (C_b \setminus \{\neg x\})$ is resolved from $C_a, C_b$ ($a, b < m$) on $x$:
  - If $\rho(x) = \bot$, then $C_a \restriction \rho \subseteq C_m \restriction \rho \neq \top$, so $D_m := D_a \subseteq C_m \restriction \rho$ ($0$ new nodes).
  - If $\rho(x) = \top$, symmetrically $C_b \restriction \rho \subseteq C_m \restriction \rho \neq \top$, so $D_m := D_b \subseteq C_m \restriction \rho$ ($0$ new nodes).
  - If $x \notin \mathrm{dom}(\rho)$, then $C_a \restriction \rho \neq \top$ and $C_b \restriction \rho \neq \top$. If $x \notin D_a$, set $D_m := D_a \subseteq C_m \restriction \rho$ ($0$ new nodes); if $\neg x \notin D_b$, set $D_m := D_b \subseteq C_m \restriction \rho$ ($0$ new nodes); otherwise resolve $D_a$ and $D_b$ on $x$ to obtain $D_m \subseteq C_m \restriction \rho$ ($1$ new node).

Since $C_S = \bot$ satisfies $C_S \restriction \rho = \bot \neq \top$, we obtain $D_S \subseteq \bot$, i.e., $D_S = \bot$, in $S' \le S$ nodes. $\square$

*Proof of Theorem 2(b).* Let $\pi$ be any $\mathrm{p\text{-}Res}(1)$ refutation of $\mathrm{PHP}_{k+1, n, k}$ of DAG size $S$, where $k \ge 1$ and $n \ge 2k$. If $S \ge (n/k)^{\lceil (k+1)/2 \rceil}$, then since $n/k \ge 2$ we already have $S \ge 2^{\lceil (k+1)/2 \rceil} \ge 2^{k/2}$.

Assume therefore that $S < (n/k)^{\lceil (k+1)/2 \rceil}$. Choose an injection $\sigma : [k] \hookrightarrow [n]$ uniformly at random from the $n(n-1)\cdots(n-k+1)$ injections, and define the partial assignment $\rho_\sigma$:
- $\rho_\sigma(q_{\sigma(\lambda), \lambda}) := \top$ for all $\lambda \in [k]$;
- $\rho_\sigma(q_{j, \lambda}) := \bot$ for all $\lambda \in [k]$ and all $j \in [n] \setminus \{\sigma(\lambda)\}$;
- $\rho_\sigma(p_{i, j}) := \bot$ for all $i \in [k+1]$ and all $j \in [n] \setminus \mathrm{im}(\sigma)$;
- $p_{i, \sigma(\lambda)}$ is left **unset** for all $i \in [k+1]$ and all $\lambda \in [k]$.

**Effect on $\mathrm{PHP}_{k+1, n, k}$:**
- (A1) $\neg p_{i, j} \vee \neg p_{l, j}$ becomes $\top$ if $j \notin \mathrm{im}(\sigma)$, and remains $\neg p_{i, \sigma(\lambda)} \vee \neg p_{l, \sigma(\lambda)}$ if $j = \sigma(\lambda)$.
- (A2) $\neg q_{j, \lambda} \vee \neg q_{j', \lambda}$ ($j \neq j'$) becomes $\top$ because at least one of $j, j'$ differs from $\sigma(\lambda)$.
- (A3) $\bigvee_{j \in [n]} p_{i, j}$ restricts to $\bigvee_{\lambda \in [k]} p_{i, \sigma(\lambda)}$.
- (A4) $\neg p_{i, j} \vee \bigvee_{\lambda \in [k]} q_{j, \lambda}$ becomes $\top$: if $j \notin \mathrm{im}(\sigma)$ then $\neg p_{i, j}$ is satisfied; if $j = \sigma(\lambda_0)$ then $q_{\sigma(\lambda_0), \lambda_0}$ is satisfied.

Renaming $x_{i, \lambda} := p_{i, \sigma(\lambda)}$, the non-trivial clauses of $\mathrm{PHP}_{k+1, n, k} \restriction \rho_\sigma$ are **identically** the standard pigeonhole principle $\mathrm{PHP}_{k+1, k}$ (clauses $\bigvee_{\lambda \in [k]} x_{i, \lambda}$ for $i \in [k+1]$ and $\neg x_{i, \lambda} \vee \neg x_{l, \lambda}$ for $i \neq l \in [k+1], \lambda \in [k]$).

**Effect on $\mathbf{W}[2]$ clauses $W \in \mathcal{W}_k$:** Let $W = \neg y_1 \vee \dots \vee \neg y_{k+1} \in \mathcal{W}_k$ be any cardinality-exclusion clause appearing in $\pi$. Four exhaustive cases apply:
- **Case 1:** $W$ contains $\neg p_{i, j}$ and $\neg p_{l, j}$ for some $i \neq l \in [k+1]$ and $j \in [n]$. Then under every $\rho_\sigma$, either $j \notin \mathrm{im}(\sigma)$ (so $W \restriction \rho_\sigma = \top$) or $j = \sigma(\lambda)$ (so $W \restriction \rho_\sigma$ contains the hole axiom $\neg x_{i, \lambda} \vee \neg x_{l, \lambda} \in \mathrm{PHP}_{k+1, k}$).
- **Case 2:** $W$ contains $\neg q_{j, \lambda}$ and $\neg q_{j', \lambda}$ for some $j \neq j' \in [n]$ and $\lambda \in [k]$. Since at most one of $j, j'$ equals $\sigma(\lambda)$, $W \restriction \rho_\sigma = \top$ for every $\sigma$.
- **Case 3:** $W$ contains $\neg q_{j, \lambda}$ and $\neg q_{j, \lambda'}$ for some $j \in [n]$ and $\lambda \neq \lambda' \in [k]$. Since $\sigma$ is injective, $j$ cannot equal both $\sigma(\lambda)$ and $\sigma(\lambda')$, so at least one of $q_{j, \lambda}, q_{j, \lambda'}$ is set to $\bot$ and $W \restriction \rho_\sigma = \top$ for every $\sigma$.
- **Case 4:** None of Cases 1–3 hold. Then each middle index $j \in [n]$ occurs in at most one literal $\neg p_{i, j}$ of $W$ and at most one literal $\neg q_{j, \lambda}$ of $W$. Letting $J(W) \subseteq [n]$ be the set of distinct middle indices appearing in $W$, we therefore have $s := |J(W)| \ge \lceil (k+1)/2 \rceil$. If $W \restriction \rho_\sigma \neq \top$, then no variable occurring in $W$ is set to $\bot$ by $\rho_\sigma$; since $\rho_\sigma$ sets every variable with middle index outside $\mathrm{im}(\sigma)$ to $\bot$, we must have $J(W) \subseteq \mathrm{im}(\sigma)$. Because $\mathrm{im}(\sigma)$ is a uniformly random $k$-element subset of $[n]$,
  $$\Pr_{\sigma}[W \restriction \rho_\sigma \neq \top] \;\le\; \Pr_{\sigma}[J(W) \subseteq \mathrm{im}(\sigma)] \;=\; \begin{cases} 0 & \text{if } s > k, \\[4pt] \displaystyle\frac{\binom{n-s}{k-s}}{\binom{n}{k}} = \prod_{r=0}^{s-1} \frac{k - r}{n - r} \;\le\; \left(\frac{k}{n}\right)^s \;\le\; \left(\frac{k}{n}\right)^{\lceil (k+1)/2 \rceil} & \text{if } s \le k, \end{cases}$$
  where $\frac{k-r}{n-r} \le \frac{k}{n}$ holds for $0 \le r < k \le n$ because $n(k-r) - k(n-r) = -r(n-k) \le 0$.

Since $\pi$ contains strictly fewer than $(n/k)^{\lceil (k+1)/2 \rceil}$ Case-4 clauses from $\mathcal{W}_k$, the union bound implies
$$\Pr_{\sigma}\bigl[\exists \text{ Case-4 } W \in \pi : W \restriction \rho_\sigma \neq \top\bigr] \;<\; \left(\frac{n}{k}\right)^{\lceil (k+1)/2 \rceil} \left(\frac{k}{n}\right)^{\lceil (k+1)/2 \rceil} \;=\; 1.$$
Hence there exists an injection $\sigma : [k] \hookrightarrow [n]$ for which every Case-4 clause $W \in \pi \cap \mathcal{W}_k$ satisfies $W \restriction \rho_\sigma = \top$. Under this $\rho_\sigma$, every axiom $A$ of $\mathrm{PHP}_{k+1, n, k} \cup \mathcal{W}_k$ used in $\pi$ with $A \restriction \rho_\sigma \neq \top$ contains a clause of $\mathrm{PHP}_{k+1, k}$. By Lemma 3.1, $\mathrm{PHP}_{k+1, k}$ admits a weakening-free plain $\mathrm{Res}(1)$ refutation of DAG size $S' \le S$.

By Haken's theorem (*Theoret. Comput. Sci.* **39**:297–308, 1985; see also Beame–Pitassi 1996 / Ben-Sasson–Wigderson *J. ACM* **48**(2), 2001), every plain $\mathrm{Res}(1)$ refutation of $\mathrm{PHP}_{k+1, k}$ has size at least $2^{c_0 k}$ for an absolute constant $c_0 > 0$ and all sufficiently large $k$ (and trivially $\ge 3$ for every $k \ge 1$, so choosing $c := \min(c_0, 1/2, \text{small-}k\text{ constant}) > 0$ yields $S \ge 2^{c k}$ for all $k \ge 1$ and $n \ge 2k$). $\square$

---

## 4. Theorem 3: Non-FPT Lower Bound for Tree-Like $\mathrm{p\text{-}Res}^*(1)$

Although Dantchev–Martin's conjecture fails for DAG-like $\mathrm{p\text{-}Res}(1)$, it holds in the **tree-like** restriction $\mathrm{p\text{-}Res}^*(1)$. Thus $\mathrm{PHP}_{k+1, n, k}$ gives a natural strong parameterized contradiction separating DAG-like $\mathrm{Res}(1)$ (FPT) from tree-like $\mathrm{p\text{-}Res}^*(1)$ (non-FPT).

**Theorem 3 (Tree-Like $\mathrm{p\text{-}Res}^*(1)$ Lower Bound).** *For all integers $k \ge 1$ and $n \ge 1$, every tree-like $\mathrm{p\text{-}Res}^*(1)$ refutation $\mathcal{T}$ of $\mathrm{PHP}_{k+1, n, k}$ (allowing both weakening and arbitrary cardinality-exclusion clauses from $\mathcal{W}_k$) has at least*
$$\ell(\mathcal{T}) \;\ge\; \binom{n + 1}{\lceil (k + 1)/2 \rceil}$$
*leaves, and hence tree size $|\mathcal{T}| \ge \binom{n+1}{\lceil (k+1)/2 \rceil}$ (with $\binom{n+1}{\lceil (k+1)/2 \rceil} = (n/k)^{\Omega(k)}$ for $n \ge k$, and $|\mathcal{T}| \ge 2\binom{n+1}{\lceil (k+1)/2 \rceil} - 1$ if weakening-free). In particular, $\mathrm{PHP}_{k+1, n, k}$ does not admit FPT-bounded refutations in $\mathrm{p\text{-}Res}^*(1)$.*

### 4.1 Proof of Theorem 3

Set $A := \lceil (k+1)/2 \rceil \ge 1$ and $B := n - \lfloor k/2 \rfloor$. Observe that for every integer $k \ge 1$:
- $A - 1 = \lfloor k/2 \rfloor$, so $2(A - 1) = 2\lfloor k/2 \rfloor \le k < k + 1$;
- $A - 1 = \lfloor k/2 \rfloor \le k - 1 < k$;
- $A + B = \lceil (k+1)/2 \rceil - \lfloor k/2 \rfloor + n = n + 1$.

If $n < \lfloor k/2 \rfloor$, then $n + 1 < A$ so $\binom{n+1}{A} = 0 < 1 \le \ell(\mathcal{T})$ holds trivially. If $n = \lfloor k/2 \rfloor$, then $n + 1 = A$ so $\binom{n+1}{A} = 1 \le \ell(\mathcal{T})$ holds trivially. Assume therefore that $n \ge \lfloor k/2 \rfloor + 1$, so $B \ge 1$.

Let $\mathcal{T}$ be any tree-like $\mathrm{p\text{-}Res}^*(1)$ refutation of $\mathrm{PHP}_{k+1, n, k}$ (root labelled $\bot$, internal nodes derived by binary resolution or weakening, leaves labelled by axioms of $\mathrm{PHP}_{k+1, n, k} \cup \mathcal{W}_k$). For any node $v \in \mathcal{T}$, write $C_v$ for its clause and $\ell(\mathcal{T}_v)$ for the number of leaves in the subtree $\mathcal{T}_v$ rooted at $v$.

We define an explicit Adversary state $\sigma = (\alpha, P, J_Q, H_{\text{used}}, \pi, \tau, F_p, F_q, D, a, b)$ consisting of:
- a partial assignment $\alpha$ to variables of $\mathrm{PHP}_{k+1, n, k}$;
- subsets $P \subseteq [k+1]$, $J_Q \subseteq [n]$, $H_{\text{used}} \subseteq [k]$, and $D \subseteq [n]$;
- an injection $\pi : P \hookrightarrow J_Q$ and a bijection $\tau : J_Q \xrightarrow{\sim} H_{\text{used}}$;
- sets $F_p(i) \subseteq [n]$ ($i \in [k+1]$) and $F_q(j) \subseteq [k]$ ($j \in [n]$);
- non-negative integer counters $a, b \in \mathbb{Z}_{\ge 0}$ (counting $\top$-free-choices and $\bot$-free-choices).

A state $\sigma$ is **admissible** (with $a < A$) if it satisfies all of the following invariants:
1. **(Count bounds):** $|P| \le |J_Q| = |H_{\text{used}}| \le a$, $|P| + |J_Q| \le 2a$, and $|D| \le b$.
2. **($p$-consistency):** For $i \in P$, $\alpha(p_{i, \pi(i)}) = \top$, and for $j \neq \pi(i)$ any $p_{i, j} \in \mathrm{dom}(\alpha)$ has $\alpha(p_{i, j}) = \bot$. For $i \notin P$, every $p_{i, j} \in \mathrm{dom}(\alpha)$ has $\alpha(p_{i, j}) = \bot$ and $j \in F_p(i)$.
3. **($q$-consistency):** For $j \in J_Q$, $q_{j, \tau(j)}$ is never assigned $\bot$ by $\alpha$ (if $q_{j, \tau(j)} \in \mathrm{dom}(\alpha)$ then $\alpha(q_{j, \tau(j)}) = \top$), and for $\lambda \neq \tau(j)$ any $q_{j, \lambda} \in \mathrm{dom}(\alpha)$ has $\alpha(q_{j, \lambda}) = \bot$. For $j \notin J_Q$, every $q_{j, \lambda} \in \mathrm{dom}(\alpha)$ has $\alpha(q_{j, \lambda}) = \bot$ and $\lambda \in F_q(j) \cup H_{\text{used}}$.
4. **(Charging invariant):** For every $j \notin J_Q$, $F_q(j) \neq \emptyset \implies j \in D$. For every $i \notin P$, $F_p(i) \subseteq \mathrm{im}(\pi) \cup D$.

**Adversary Transition Rules (when $a < A$ and Prover queries $x \notin \mathrm{dom}(\alpha)$):**
- **Case A: Query $x = p_{i, j}$.**
  - *A1 ($i \in P$):* Forced answer $\bot$ (since $p_{i, \pi(i)} \in \mathrm{dom}(\alpha)$ already, we have $j \neq \pi(i)$). Update $\alpha(p_{i, j}) := \bot$.
  - *A2 ($i \notin P$ and $j \in \mathrm{im}(\pi)$):* Forced answer $\bot$. Update $\alpha(p_{i, j}) := \bot$, add $j$ to $F_p(i)$ (already in $\mathrm{im}(\pi)$).
  - *A3 ($i \notin P$ and $j \in J_Q \setminus \mathrm{im}(\pi)$):* **Free choice.**
    - $\top$-branch: set $\alpha(p_{i, j}) := \top$, add $i$ to $P$ with $\pi(i) := j$, increment $a \gets a + 1$. (Notice $|P|$ increases by $1$, $|J_Q|$ is unchanged, so $|P| \le |J_Q| \le a+1$ and $|P| + |J_Q| \le 2a + 1 < 2(a+1)$; also $p_{i, j} \notin \mathrm{dom}(\alpha)$ and $j \notin \mathrm{im}(\pi)$, so $\pi$ remains injective into $J_Q$.)
    - $\bot$-branch: set $\alpha(p_{i, j}) := \bot$, add $j$ to $F_p(i)$ and to $D$, increment $b \gets b + 1$. (Both $|D| \le b+1$ and $F_p(i) \subseteq \mathrm{im}(\pi) \cup D$ are preserved.)
  - *A4 ($i \notin P$, $j \notin J_Q$, and $F_q(j) \cup H_{\text{used}} = [k]$):* Forced answer $\bot$. Update $\alpha(p_{i, j}) := \bot$ and add $j$ to $F_p(i)$. Because $a < A$, we have $|H_{\text{used}}| \le a \le \lfloor k/2 \rfloor \le k - 1 < k$, so $F_q(j) \cup H_{\text{used}} = [k]$ forces $F_q(j) \neq \emptyset$, whence $j \in D$ already by Invariant 4. Thus $F_p(i) \subseteq \mathrm{im}(\pi) \cup D$ is preserved.
  - *A5 ($i \notin P$, $j \notin J_Q$, and $F_q(j) \cup H_{\text{used}} \subsetneq [k]$):* **Free choice.**
    - $\top$-branch: pick any $\lambda \in [k] \setminus (F_q(j) \cup H_{\text{used}})$, set $\alpha(p_{i, j}) := \top$, add $i$ to $P$ with $\pi(i) := j$, add $j$ to $J_Q$ and $\lambda$ to $H_{\text{used}}$ with $\tau(j) := \lambda$, increment $a \gets a + 1$. (Check: $|P|$ and $|J_Q| = |H_{\text{used}}|$ each increase by $1$, so $|P| \le |J_Q| \le a+1$ and $|P|+|J_Q| \le 2(a+1)$; because $\lambda \notin F_q(j) \cup H_{\text{used}}$, Invariant 3 guarantees $q_{j, \lambda} \notin \mathrm{dom}(\alpha)$ so $q_{j, \lambda}$ was not assigned $\bot$ by $\alpha$; $\tau$ remains a bijection $J_Q \xrightarrow{\sim} H_{\text{used}}$.)
    - $\bot$-branch: set $\alpha(p_{i, j}) := \bot$, add $j$ to $F_p(i)$ and to $D$, increment $b \gets b + 1$.
- **Case B: Query $x = q_{j, \lambda}$.**
  - *B1 ($j \in J_Q$):* Forced answer $\top$ if $\lambda = \tau(j)$, and forced answer $\bot$ if $\lambda \neq \tau(j)$. Update $\alpha(q_{j, \lambda})$ accordingly. (No sets or counters change; Invariants 1–4 hold.)
  - *B2 ($j \notin J_Q$ and $\lambda \in H_{\text{used}}$):* Forced answer $\bot$. Update $\alpha(q_{j, \lambda}) := \bot$ without modifying $F_q(j)$ or $D$. Since $\lambda \in H_{\text{used}}$ (and $H_{\text{used}}$ is monotonically non-decreasing), Invariant 3 ($\lambda \in F_q(j) \cup H_{\text{used}}$) and Invariant 4 ($F_q(j)$ unchanged) are both preserved.
  - *B3 ($j \notin J_Q$ and $\lambda \notin H_{\text{used}}$):* **Free choice.**
    - $\top$-branch: set $\alpha(q_{j, \lambda}) := \top$, add $j$ to $J_Q$ and $\lambda$ to $H_{\text{used}}$ with $\tau(j) := \lambda$, increment $a \gets a + 1$. (Since $q_{j, \lambda} \notin \mathrm{dom}(\alpha)$, $q_{j, \lambda}$ was not previously assigned $\bot$; $|P|$ is unchanged and $|J_Q|$ increases by $1$, preserving $|P| \le |J_Q| \le a+1$ and $|P|+|J_Q| \le 2a + 1 < 2(a+1)$.)
    - $\bot$-branch: set $\alpha(q_{j, \lambda}) := \bot$, add $\lambda$ to $F_q(j)$ and $j$ to $D$, increment $b \gets b + 1$. (Preserves Invariants 1, 3, and 4.)

**No axiom falsified while $a < A$ and $b < B$:** Let $\sigma$ be any admissible state with $a < A$ and $b < B$.
- *(A1) $\neg p_{i, j} \vee \neg p_{l, j}$ ($i \neq l$):* By Invariant 2, $\alpha(p_{i, j}) = \alpha(p_{l, j}) = \top$ implies $i, l \in P$ and $\pi(i) = j = \pi(l)$, contradicting injectivity of $\pi$.
- *(A2) $\neg q_{j, \lambda} \vee \neg q_{j', \lambda}$ ($j \neq j'$):* By Invariant 3, $\alpha(q_{j, \lambda}) = \alpha(q_{j', \lambda}) = \top$ implies $j, j' \in J_Q$ and $\tau(j) = \lambda = \tau(j')$, contradicting injectivity of $\tau$.
- *(A4) $\neg p_{i, j} \vee \bigvee_{\lambda \in [k]} q_{j, \lambda}$:* If $\alpha(p_{i, j}) = \top$, then $i \in P$ and $j = \pi(i) \in J_Q$; by Invariant 3, $q_{j, \tau(j)}$ is never assigned $\bot$ by $\alpha$, so (A4) is not falsified.
- *$\mathcal{W}_k$ clause $\neg y_1 \vee \dots \vee \neg y_{k+1}$:* By Invariants 2–3, every variable assigned $\top$ by $\alpha$ belongs to $\{p_{i, \pi(i)} : i \in P\} \cup \{q_{j, \tau(j)} : j \in J_Q\}$, which has cardinality $|P| + |J_Q| \le 2a \le 2(A - 1) = 2\lfloor k/2 \rfloor \le k < k + 1$. Thus no clause of $\mathcal{W}_k$ is falsified.
- *(A3) $\bigvee_{j \in [n]} p_{i, j}$:* If (A3) for pigeon $i$ is falsified by $\alpha$, then $\alpha(p_{i, j}) = \bot$ for all $j \in [n]$. By Invariant 2, $i \notin P$ and $F_p(i) = [n]$. By Invariants 4 and 1,
  $$n \;=\; |F_p(i)| \;\le\; |\mathrm{im}(\pi)| + |D| \;=\; |P| + |D| \;\le\; a + b \;\le\; \lfloor k/2 \rfloor + b,$$
  so $b \ge n - \lfloor k/2 \rfloor = B$, contradicting $b < B$.

**Potential-function induction on $\mathcal{T}$:** Define
$$\Phi(a, b) \;:=\; \begin{cases} 1 & \text{if } a \ge A \text{ or } b \ge B, \\ \binom{(A - a) + (B - b)}{A - a} & \text{if } a < A \text{ and } b < B. \end{cases}$$
We prove by induction on the height of the subtree $\mathcal{T}_v$ that for every node $v \in \mathcal{T}$ and every state $\sigma$ with counters $(a, b)$ that is either admissible (when $a < A$) or reached on a transition with $a = A$, such that $\alpha$ falsifies $C_v$, we have $\ell(\mathcal{T}_v) \ge \Phi(a, b)$.
- *Base case ($v$ is a leaf, $\ell(\mathcal{T}_v) = 1$):* By the check above, since $\alpha$ falsifies the axiom $C_v \in \mathrm{PHP}_{k+1, n, k} \cup \mathcal{W}_k$, we cannot have both $a < A$ and $b < B$; thus $\Phi(a, b) = 1 = \ell(\mathcal{T}_v)$.
- *Inductive step ($v$ is an internal node):* If $a \ge A$ or $b \ge B$, then $\Phi(a, b) = 1 \le \ell(\mathcal{T}_v)$ trivially. Assume $a < A$ and $b < B$ (so $\sigma$ is admissible).
  - If $C_v$ is a weakening of child $C_u$, then $\alpha$ falsifies $C_u$, so $\ell(\mathcal{T}_v) \ge \ell(\mathcal{T}_u) \ge \Phi(a, b)$ by IH.
  - If $C_v$ is resolved from children $C_{u_0} = E_0 \vee x$ and $C_{u_1} = E_1 \vee \neg x$ on variable $x$:
    - If $x \in \mathrm{dom}(\alpha)$, then $\alpha$ already falsifies $C_{u_0}$ (if $\alpha(x) = \bot$) or $C_{u_1}$ (if $\alpha(x) = \top$), giving $\ell(\mathcal{T}_v) \ge \Phi(a, b)$ by IH.
    - If $x \notin \mathrm{dom}(\alpha)$ and the Adversary gives a forced answer ($\beta \in \{\bot, \top\}$), the new state $\sigma'$ is admissible with the same $(a, b)$ and falsifies the corresponding child, giving $\ell(\mathcal{T}_v) \ge \Phi(a, b)$ by IH.
    - If $x \notin \mathrm{dom}(\alpha)$ and the Adversary gives a **free choice**, the $\bot$-branch yields an admissible state with counters $(a, b+1)$ falsifying $C_{u_0}$, and the $\top$-branch yields a state with counters $(a+1, b)$ (admissible if $a+1 < A$) falsifying $C_{u_1}$. Because $\mathcal{T}$ is a tree, $\mathcal{T}_{u_0}$ and $\mathcal{T}_{u_1}$ are vertex-disjoint, so
      $$\ell(\mathcal{T}_v) \;=\; \ell(\mathcal{T}_{u_0}) + \ell(\mathcal{T}_{u_1}) \;\ge\; \Phi(a, b+1) + \Phi(a+1, b) \;=\; \Phi(a, b),$$
      where the final equality is Pascal's identity $\binom{r + s - 1}{r} + \binom{r - 1 + s}{r - 1} = \binom{r + s}{r}$ for $r := A - a \ge 1, s := B - b \ge 1$ (since $\binom{r}{r} = \binom{s}{0} = 1$ handles the boundary cases $s = 1$ and $r = 1$ seamlessly).

Applying this at the root of $\mathcal{T}$ ($C_{\text{root}} = \bot$, empty admissible state with $a = b = 0$) yields
$$|\mathcal{T}| \;\ge\; \ell(\mathcal{T}) \;\ge\; \Phi(0, 0) \;=\; \binom{A + B}{A} \;=\; \binom{n + 1}{\lceil (k + 1)/2 \rceil}. \qquad \square$$

---

## 5. Proposition 4: Explicit Verification of the FPT-Bounded $\mathrm{Res}(2)$ Refutation

For completeness against Dantchev–Martin's upper-bound claim (`main.tex` L284), we explicitly construct and bound a plain $\mathrm{Res}(2)$ refutation of $\mathrm{PHP}_{k+1, n, k}$ using the exact four rules of `main.tex` L86.

**Proposition 4 (Explicit Plain $\mathrm{Res}(2)$ Upper Bound).** *For all $k \ge 1$ and $n \ge 1$, $\mathrm{PHP}_{k+1, n, k}$ admits a plain $\mathrm{Res}(2)$ (hence $\mathrm{p\text{-}Res}(2)$) refutation of size*
$$S_{\mathrm{Res}(2)}(k, n) \;=\; O\!\left(2^k k^2 n^2\right).$$

*Proof.* Define for each $i \in [k+1]$ and $\lambda \in [k]$ the $2$-DNF $D_{i, \lambda} := \bigvee_{j \in [n]} (p_{i, j} \wedge q_{j, \lambda})$.

1. **Deriving $A_i := \bigvee_{\lambda \in [k]} D_{i, \lambda}$ ($i \in [k+1]$):** Start from axiom (A3), $R_0 := \bigvee_{j=1}^n p_{i, j}$. For $j = 1, \dots, n$, write $R_{j-1} = X \vee p_{i, j}$. Starting from axiom (A4) $W_0 := \neg p_{i, j} \vee \bigvee_{\lambda=1}^k q_{j, \lambda}$, apply $\wedge$-introduction $k$ times between $X \vee p_{i, j}$ and $W_{\lambda-1}$ on the singleton terms $p_{i, j}$ and $q_{j, \lambda}$ (size $2 \le 2$) to obtain $W_k = X \vee \neg p_{i, j} \vee \bigvee_{\lambda=1}^k (p_{i, j} \wedge q_{j, \lambda})$. Cutting $W_k$ against $X \vee p_{i, j}$ on $p_{i, j}$ yields $R_j := X \vee \bigvee_{\lambda=1}^k (p_{i, j} \wedge q_{j, \lambda})$. After $n$ iterations we obtain $R_n = A_i$ in $n(k+1)$ steps per pigeon, i.e., $(k+1)^2 n$ steps total.

2. **Weakened collision clauses:** For each $a \neq b \in [k+1]$, $\lambda \in [k]$, and $j, j' \in [n]$:
   - If $j = j'$, weaken axiom (A1) $\neg p_{a, j'} \vee \neg p_{b, j'}$ by $\neg q_{j', \lambda}$ to obtain $K_{a, b, j', j', \lambda} := \neg p_{a, j'} \vee \neg q_{j', \lambda} \vee \neg p_{b, j'}$ ($1$ weakening step).
   - If $j \neq j'$, weaken axiom (A2) $\neg q_{j, \lambda} \vee \neg q_{j', \lambda}$ by $\neg p_{a, j}$ to obtain $K_{a, b, j, j', \lambda} := \neg p_{a, j} \vee \neg q_{j, \lambda} \vee \neg q_{j', \lambda}$ ($1$ weakening step).

3. **Inductive hole elimination ($h = k, k-1, \dots, 0$):** By downward induction on $h$, we derive for every $S \subseteq [k+1]$ of size $|S| = k + 1 - h$ a subclause $C_2^*(S, h) \subseteq C_2(S, h) := \bigvee_{i \in S} \bigvee_{\lambda = 1}^{h} D_{i, \lambda}$.
   - *Base case ($h = k$):* $S = \{i\}$ has size $1$, and $C_2^*(\{i\}, k) := A_i = C_2(\{i\}, k)$.
   - *Inductive step ($h \to h - 1$, $h \ge 1$):* Fix $T \subseteq [k+1]$ with $|T| = k + 2 - h \ge 2$, let $a := \min(T)$, and abbreviate $R_T := C_2(T, h-1)$.
     - For each $b \in T \setminus \{a\}$ and each $j' \in [n]$: start with $C_2^*(T \setminus \{b\}, h) \subseteq R_T \vee \bigvee_{i \in T \setminus \{b\}} \bigvee_{j \in [n]} (p_{i, j} \wedge q_{j, h})$. Whenever a term $(p_{i, j} \wedge q_{j, h})$ ($i \in T \setminus \{b\}, j \in [n]$) is present, apply the $\mathrm{Res}(2)$ cut rule (with $I = \{1, 2\}$, $\ell_1 = \neg p_{i, j}, \ell_2 = \neg q_{j, h}$) against $K_{i, b, j, j', h}$ to remove $(p_{i, j} \wedge q_{j, h})$ while introducing at most $\neg p_{b, j'}$ (when $j = j'$) or $\neg q_{j', h}$ (when $j \neq j'$). After at most $(k+1-h)n$ cuts, we obtain a clause $U_{T, b, j'} \subseteq R_T \vee \neg p_{b, j'} \vee \neg q_{j', h}$. If either $\neg p_{b, j'}$ or $\neg q_{j', h}$ is missing, add it by weakening (at most $2$ steps) so that both literals appear in $U'_{T, b, j'} \subseteq R_T \vee \neg p_{b, j'} \vee \neg q_{j', h}$.
     - Now start from $C_2^*(T \setminus \{a\}, h) \subseteq R_T \vee \bigvee_{b \in T \setminus \{a\}} \bigvee_{j' \in [n]} (p_{b, j'} \wedge q_{j', h})$. Cut each present term $(p_{b, j'} \wedge q_{j', h})$ against $U'_{T, b, j'}$ on $(\neg p_{b, j'} \vee \neg q_{j', h})$ (at most $(k+1-h)n$ cuts) to obtain $C_2^*(T, h-1) \subseteq R_T = C_2(T, h-1)$.

At $h = 0$, $T = [k+1]$ gives $C_2^*([k+1], 0) \subseteq C_2([k+1], 0) = \bot$ (restricting to ancestors of $\bot$ yields a unique-sink $\mathrm{Res}(2)$ refutation DAG of at most the same size). Counting steps for all $k, n \ge 1$: Step 1 takes $O(k^2 n)$; Step 2 takes $\binom{k+1}{2}kn + k(k+1)n(n-1) = O(k^3 n + k^2 n^2)$ distinct weakened clauses (since $K_{a, b, j', j', \lambda}$ is symmetric in $\{a, b\}$ and $K_{a, b, j, j', \lambda}$ for $j \neq j'$ does not depend on $b$); Step 3 ranges over $\sum_{h=1}^k \binom{k+1}{k+2-h} < 2^{k+1}$ subsets $T$, each taking at most $(k+1-h)n \cdot ((k+1-h)n + 2) + (k+1-h)n \le k^2 n^2 + 3kn$ steps. Including the $M(k, n) = O(k n^2 + k^2 n)$ axioms and noting $k \le 2^k$ and $n \le n^2$ for all $k, n \ge 1$, the total $\mathrm{Res}(2)$ refutation size is $O(2^k k^2 n^2)$. $\square$

---

## 6. Conceptual Diagnosis: Unguarded $\mathrm{PHP}_{k+1, n, k}$ vs. Guarded $\mathrm{RPHP}$ (ALN16)

Why did Dantchev–Martin's conjecture fail in DAG-like $\mathrm{Res}(1)$, even though a visually almost identical "relativized pigeonhole principle" $\mathrm{RPHP}$ of Atserias–Lauria–Nordström (**ALN16**, *CCC* 2014 / *ACM ToCL* **17**(3):19, 2016, `arXiv:1409.2731` eq. (3.1a)–(3.1e)) requires DAG-like $\mathrm{Res}(1)$ size $n^{\Omega(k)}$?

Compare the second-layer injectivity axioms side by side (matching indices $k+1$ pigeons, $n$ resting places, $k$ holes):
- **Dantchev–Martin $\mathrm{PHP}_{k+1, n, k}$ (`1204.2983` L279; `DM14` L1067):**
  $$\neg q_{j, \lambda} \vee \neg q_{j', \lambda} \qquad (j \neq j' \in [n],\; \lambda \in [k]) \qquad \text{(unguarded)}.$$
- **Atserias–Lauria–Nordström $\mathrm{RPHP}$ (`1409.2731` eq. (3.1e)):**
  $$\neg r_j \vee \neg r_{j'} \vee \neg q_{j, \lambda} \vee \neg q_{j', \lambda} \qquad (j \neq j' \in [n],\; \lambda \in [k]) \qquad \text{(guarded by } r_j, r_{j'}\text{)},$$
  where $\neg p_{i, j} \vee r_j$ encodes a superset of $\mathrm{im}(p)$.

The difference is decisive in DAG-like Resolution:
1. **Why ALN16's random restriction breaks on $\mathrm{PHP}_{k+1, n, k}$:** ALN16's lower bound picks a random $(k+1)$-subset $S \subseteq [n]$, sets $r_j = \bot$ for $j \notin S$, and assigns $q_{j, \lambda} = b_j \in \{\bot, \top\}$ uniformly and independently at random for $j \notin S$. That assignment sets $q_{j, \lambda} = \top$ for roughly $n/2$ indices $j \notin S$ simultaneously, which satisfies ALN16's guarded axiom (because $r_j = \bot$) but violates Dantchev–Martin's unguarded axiom (A2) $\neg q_{j, \lambda} \vee \neg q_{j', \lambda}$.
2. **Why our Stage 1 DP sweep works on $\mathrm{PHP}_{k+1, n, k}$ and fails on guarded $\mathrm{RPHP}$:** In $\mathrm{PHP}_{k+1, n, k}$, axiom (A2) holds unconditionally across all $j < t$, allowing Stage 1 to resolve away *all* $q_{j, \lambda}$ ($j < t$) from $C^*(t-1, I', H')$ against $\neg q_{t, \lambda}$ without introducing any negative literals $\neg r_j$ or $\neg p_{l, j}$. In guarded $\mathrm{RPHP}$, the analogous resolutions would accumulate $\bigvee_{j < t} \neg r_j$ (or require branching on which $k$ indices have $r_j = \top$), destroying the $O(4^k n^2)$ dynamic program.
3. **Why DAG reuse is essential:** In tree-like $\mathrm{p\text{-}Res}^*(1)$ (Theorem 3), every node $C^*(t-1, I', H')$ would have to be re-derived along exponentially many branches, restoring the $(n/k)^{\Omega(k)}$ non-FPT lower bound even for the unguarded formula $\mathrm{PHP}_{k+1, n, k}$.

*(Historical remark: Notably, an unpublished commented-out remark in the `arXiv:1409.2731` LaTeX source of ALN16, `concludingremarks.tex` L124–133, explicitly asks whether replacing the guarded axiom `(3.1e)` with the stronger unguarded axiom $\neg q_{v, w} \vee \neg q_{v', w}$ still yields the same $n^{\Omega(k)}$ Resolution lower bound for parameterized proof complexity. Theorem 1 answers this question in the negative: removing the guards drops the DAG-like $\mathrm{Res}(1)$ complexity from $n^{\Omega(k)}$ to $O(4^k k^{1/2} n^2)$.)*

---

## 7. Computational Verification Summary (`verify.py`)

The standalone exact-arithmetic verifier [`verify.py`](verify.py) (pure Python stdlib, exact `int`/`Fraction` arithmetic only, zero floating-point operations or randomness) independently verifies all results:
1. **Suite 1:** Exact variable/clause counts $N, M(k, n)$ for $1 \le k \le 5, 1 \le n \le 8$; literal-typo satisfiability (Proposition 0) for $1 \le k \le 5, k \le n \le 8$; exhaustive minimal unsatisfiability (Theorem 2(a)) across every single deleted axiom of $\mathrm{PHP}_{k+1, n, k}$ for $(k, n) \in \{(1,2), (1,3), (2,3), (2,4), (3,4), (3,5)\}$.
2. **Suite 2:** Full construction and independent line-by-line verification of the weakening-free, non-tautological plain $\mathrm{Res}(1)$ refutation (Theorem 1) across $28$ pairs with $k \in \{1..5\}$ and $n$ up to $20$, confirming exact size bounds, max width $\le (k+1)n$, literal-length bounds, and Lemma 2.1 exact integer identities for $k = 0..50$.
3. **Suite 3:** Exhaustive random-restriction $\rho_\sigma$ audit (Theorem 2(b)) over all $(n)_k$ injections $\sigma$ for $(k, n) \in \{(1,3), (1,4), (2,3), (2,4), (2,5), (3,5)\}$, exact `Fraction` survival probabilities over all $\binom{N}{k+1}$ clauses in $\mathcal{W}_k$ for $(k, n) \in \{(1,3), (1,4), (2,3)\}$ across Cases 1–4, and explicit execution of Lemma 3.1 compressing our $\mathrm{PHP}_{k+1, n, k}$ refutation to a verified weakening-free $\mathrm{Res}(1)$ refutation of $\mathrm{PHP}_{k+1, k}$ for $(k, n) \in \{(1,3), (2,4), (3,5), (4,6)\}$.
4. **Suite 4:** Exact Pascal potential verification for $k \in \{1..10\}, n \in \{1..12\}$, exhaustive minimax tree-size verification against our Adversary (including $\mathcal{W}_k$ clauses) for $(k, n) \in \{(1,1), (1,2), (1,3), (2,1), (2,2)\}$, and Adversary invariant stress-paths for $(k, n) \in \{(2,3), (3,4), (4,6)\}$.
5. **Suite 5:** Independent from-scratch $\mathrm{Res}(2)$ proof checker verifying all four rules of `main.tex` L86 and checking our explicit $O(2^k k^2 n^2)$ plain $\mathrm{Res}(2)$ refutation (Proposition 4) across $17$ pairs ($k \in \{1, 2\}, n \in \{1,2,3,5,8\}$; $k = 3, n \in \{1,2,3,5\}$; $k = 4, n \in \{1,2,4\}$).
6. **Suite 6:** Explicit semantic separation showing that Stage 1's clause $E(t, I', H', \lambda)$ is not entailed by $C(t-1, I', H')$ plus ALN16's guarded (3.1e) axioms ($k \in \{2,3,4\}, n \in \{4,5,6\}, t \in \{2..n\}$).
7. **Suite 7:** Strict AST purity self-audit confirming zero `float`, `complex`, `/` (`ast.Div`), negative powers, `random`, or floating-point `math` calls.

---

## References

- **[ALN16]** Albert Atserias, Massimo Lauria, and Jakob Nordström, *"Narrow Proofs May Be Maximally Long"*, *ACM Transactions on Computational Logic* **17**(3), Article 19, 2016 (`DOI:10.1145/2898435`; extended abstract *CCC* 2014; `arXiv:1409.2731`).
- **[BP96]** Paul Beame and Toniann Pitassi, *"Simplified and improved resolution lower bounds"*, *Proc. 37th IEEE FOCS*, pp. 274–282, 1996.
- **[BSW01]** Eli Ben-Sasson and Avi Wigderson, *"Short proofs are narrow — resolution made simple"*, *Journal of the ACM* **48**(2):149–169, 2001.
- **[DM12/13]** Stefan Dantchev and Barnaby Martin, *"Parameterized Resolution with bounded conjunction"*, `arXiv:1204.2983` [cs.LO], Apr 2012; *Proc. 8th CSR 2013*, LNCS **7913**, pp. 139–149, Springer, 2013 (`DOI:10.1007/978-3-642-38536-0_12`).
- **[DM14]** Stefan Dantchev and Barnaby Martin, *"Relativization makes contradictions harder for Resolution"*, *Annals of Pure and Applied Logic* **165**(3):837–857, 2014 (`DOI:10.1016/j.apal.2013.10.009`; `arXiv:1304.4287v2`).
- **[DMS11]** Stefan Dantchev, Barnaby Martin, and Stefan Szeider, *"Parameterized proof complexity"*, *Computational Complexity* **20**(1):51–85, 2011 (extended abstract *FOCS* 2007).
- **[Hak85]** Armin Haken, *"The intractability of resolution"*, *Theoretical Computer Science* **39**:297–308, 1985.
- **[Kra01]** Jan Krajíček, *"On the weak pigeonhole principle"*, *Fundamenta Mathematicae* **170**:123–140, 2001.
- **[Pud00]** Pavel Pudlák, *"Proofs as games"*, *American Mathematical Monthly* **107**(6):541–550, 2000.
