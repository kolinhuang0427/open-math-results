# Disproof of the Dantchev–Martin Conjecture on $\mathrm{PHP}_{k+1,n,k}$ in $\mathrm{p\mbox{-}Res}(1)$ and Exact Tree-Like vs. DAG-Like Separation (`arXiv:1304.4287v2` §6)

## Main Results

We settle the open conjecture of Stefan Dantchev and Barnaby Martin (*"Relativization makes contradictions harder for Resolution"*, `arXiv:1304.4287v2` / *Annals of Pure and Applied Logic* 165(3):837–857, 2014, §6 *Final remarks*, `APALfinal.tex` lines 1063–1072) on the 3-layer relativized pigeonhole principle $\mathrm{PHP}_{k+1,n,k}$:

> *"Define the contradiction $\mathrm{PHP}_{k+1,n,k}$, on variables $P_{i,j}$ ($i \in [k+1]$ and $j \in [n]$) and $Q_{i,j}$ ($i \in [n]$ and $j \in [k]$), and with clauses:*
> $$\begin{array}{ll}
> \neg P_{i,j} \vee \neg P_{l,j} & i \neq l \in [k+1];\; j \in [n] \\
> \neg Q_{i,j} \vee \neg Q_{l,j} & i \neq l \in [n];\; j \in [k] \\
> \bigvee_{j \in [n]} P_{i,j} & i \in [k+1] \quad \text{(printed literally as } i \in [k]\text{ in line 1068)} \\
> \neg P_{i,j} \vee \bigvee_{l \in [k]} Q_{j,l} & i \in [k+1],\; j \in [n] \quad \text{(}i\text{ omitted in line 1069)}
> \end{array}$$
> *We conjecture that this principle, which admits fpt-bounded refutation in $\mathrm{p\mbox{-}Res}(2)$, does not in $\mathrm{p\mbox{-}Res}(1)$."*

We **refute** this conjecture in full generality—in fact, without using any parameterized axioms or weakening rules—and prove a sharp complementary lower bound showing that $\mathrm{PHP}_{k+1,n,k}$ instead separates **tree-like** $\mathrm{p\mbox{-}Res}^*(1)$ from **DAG-like** $\mathrm{Res}(1)$:

1. **Theorem 1 (Disproof of the Dantchev–Martin Conjecture — FPT-Bounded Unparameterized $\mathrm{Res}(1)$ Refutation of $\mathrm{PHP}_{k+1,n,k}$).**
   For **every** integer $k \ge 1$ and $n \ge 1$, the intended contradiction $\mathrm{PHP}_{k+1,n,k}$ admits an explicit, deterministic, **unparameterized** binary Resolution ($\mathrm{Res}(1)$) refutation—using **zero weakening steps** and **zero parameterized axioms**—having:
   - at most
     $$
     (k+1)n \;+\; \sum_{s=2}^{k+1} \binom{k+1}{s}\binom{k}{k+1-s}\left(\frac{s(s-1)}{2}\,n^2 + s^3 n\right) \;\le\; \binom{2k+1}{k+1}\left(\frac{k(k+1)}{2}\,n^2 + (k+1)^3 n\right)
     $$
     binary resolution steps (quadratic in $n$, and **linear** in $|\mathrm{PHP}_{k+1,n,k}| = \Theta(kn^2 + k^2 n)$ for fixed $k$),
   - maximum clause width at most $(k+1)n + k + 1$, and
   - total symbol length $O\bigl(k^3 \binom{2k+1}{k+1} n^3 + k^4 \binom{2k+1}{k+1} n^2\bigr) = f(k)\cdot |\mathrm{PHP}_{k+1,n,k}|^{O(1)}$.

   Hence $(\mathrm{PHP}_{k+1,n,k}, k)$ admits **fpt-bounded** refutations in ordinary $\mathrm{Res}(1)$, and therefore in $\mathrm{p\mbox{-}Res}(1)$ (under every parameter choice, including $k$ and $2k$, and under both clause-count and symbol-size measures), **disproving** Dantchev and Martin's conjecture.

2. **Theorem 2 (Sharp Tree-Like vs. DAG-Like Separation — $\mathrm{PHP}_{k+1,n,k}$ Is Not FPT-Bounded in Tree-Like $\mathrm{p\mbox{-}Res}^*(1)$).**
   For all integers $k \ge 4$ and $n \ge 16 k^2$, **every tree-like parameterized Resolution ($\mathrm{p\mbox{-}Res}^*(1)$) refutation** of $(\mathrm{PHP}_{k+1,n,k}, k)$ (with full access to all negative $(k+1)$-clauses $\neg v_1 \vee \dots \vee \neg v_{k+1}$) has size (number of rule applications) at least
   $$
   \min\!\left(\frac{1}{2}\Bigl(\frac{8\sqrt{n}}{9}\Bigr)^{\lceil k/4 \rceil},\;\; \lfloor\sqrt{n}\rfloor^{\lceil k/2 \rceil / 2},\;\; e^{\frac{1}{2} n^{1/4}}\right) - 1.
   $$
   For every fixed $k \ge 4$ as $n \to \infty$ — and uniformly whenever $n \ge \max\bigl(16 k^2, (k \ln n)^4\bigr)$ (in particular $n = \Omega((k \log k)^4)$), where $\frac{1}{2} n^{1/4} \ge \frac{k}{2} \ln n$ ensures $e^{\frac{1}{2} n^{1/4}}$ strictly exceeds both of the first two terms — this lower bound equals $n^{\Omega(k)}$. In particular, $\mathrm{PHP}_{k+1,n,k}$ is **not** fpt-bounded in tree-like $\mathrm{p\mbox{-}Res}^*(1)$, cleanly explaining the intuition behind Dantchev–Martin's conjecture while yielding a natural separation between tree-like $\mathrm{p\mbox{-}Res}^*(1)$ and DAG-like $\mathrm{Res}(1)$.

---

## 1. Exact Definitions and Primary-Source Audit (`APALfinal.tex` §§2.1–2.3, §6)

Let $[m] := \{1, 2, \dots, m\}$. Following Dantchev–Martin (`arXiv:1304.4287v2`, `APALfinal.tex` §2.1 lines 129–146 and §2.3 lines 179–192):

- **$\mathrm{Res}(1)$ (Resolution):** Refutes a CNF $\mathcal{F}$ by deriving the empty clause $\bot$ using the binary resolution rule
  $$
  \frac{C_1 \vee x \qquad C_2 \vee \neg x}{C_1 \vee C_2}
  $$
  (and optionally the weakening rule $C \mapsto C \vee \ell$, which Theorem 1 never uses). A refutation is a DAG whose sources are clauses of $\mathcal{F}$ and whose unique sink is $\bot$; its **size** is the number of internal nodes (applications of derivation rules; §2.1 lines 136–138). A refutation is **tree-like** ($\mathrm{Res}^*(1)$) if the underlying DAG is a tree.
- **$\mathrm{p\mbox{-}Res}(1)$ and $\mathrm{p\mbox{-}Res}^*(1)$:** Given a parameterized contradiction $(\mathcal{F}, k)$ over variables $V$, a $\mathrm{p\mbox{-}Res}(1)$ (resp. $\mathrm{p\mbox{-}Res}^*(1)$) refutation is a $\mathrm{Res}(1)$ (resp. $\mathrm{Res}^*(1)$) refutation of
  $$
  \mathcal{F} \;\cup\; \bigl\{ \neg v_1 \vee \dots \vee \neg v_{k+1} : v_1, \dots, v_{k+1} \in V \text{ pairwise distinct} \bigr\},
  $$
  counting only the parameterized clauses actually used (§2.3 Eq. `(1)`, lines 186–192). A parameterized proof system is **fpt-bounded** on a family $\{(\mathcal{F}_{n,k}, k)\}$ if there exist a computable function $f : \mathbb{N} \to \mathbb{N}$ and a constant $c$ such that every instance has a refutation of size at most $f(k)\cdot |\mathcal{F}_{n,k}|^c$ (§2.3 line 183).
- **Exact clauses of $\mathrm{PHP}_{k+1,n,k}$ (primary-source typo disambiguation):**
  Over the $(k+1)n + nk = (2k+1)n$ Boolean variables $\{P_{i,j} : i \in [k+1],\; j \in [n]\} \cup \{Q_{j,l} : j \in [n],\; l \in [k]\}$ (matching `APALfinal.tex` §6 lines 1063–1069, where the printed `Q_{i,j}` with `i in [n], j in [k]` is written `Q_{j,l}` with `j in [n], l in [k]` to match line 1069):
  1. *(Layer-1 injectivity):* $\neg P_{i,j} \vee \neg P_{i',j}$ for all $1 \le i < i' \le k+1$ and $j \in [n]$;
  2. *(Layer-2 injectivity):* $\neg Q_{j,l} \vee \neg Q_{j',l}$ for all $1 \le j < j' \le n$ and $l \in [k]$;
  3. *(Pigeon totality):* $\bigvee_{j=1}^{n} P_{i,j}$ for all $i \in [k+1]$;
  4. *(Middle-layer propagation):* $\neg P_{i,j} \vee \bigvee_{l=1}^{k} Q_{j,l}$ for all $i \in [k+1]$ and $j \in [n]$.

  *(Primary-source note:* `APALfinal.tex` line 1068 literally prints $i \in [k]$ instead of $i \in [k+1]$, and line 1069 omits the quantifier $i \in [k+1]$. With literal $i \in [k]$, setting $P_{i,i} = Q_{i,i} = 1$ for $i \in [k]$ and all remaining variables to $0$ satisfies every clause when $n \ge k$ (even with line 1069 quantified over all $i \in [k+1]$), so the literal typo is satisfiable. The intended contradiction $\mathrm{PHP}_{k+1,n,k}$ has $i \in [k+1]$ in both (3) and (4), which is unsatisfiable for all $k \ge 1, n \ge 1$ and has total clause count $\binom{k+1}{2}n + k\binom{n}{2} + (k+1) + (k+1)n = \Theta(kn^2 + k^2 n)$.)

---

## 2. Proof of Theorem 1: FPT-Bounded Pure $\mathrm{Res}(1)$ Refutation of $\mathrm{PHP}_{k+1,n,k}$

### Intuition (Decision-DAG / Prover–Adversary View)

Turned upside down into a decision DAG (`APALfinal.tex` §2.2), Prover maintains records of the form
$$
\neg T(S, t, L_0) \;=\; \Bigl(\bigwedge_{i \in S} \bigwedge_{j=t+1}^{n} \neg P_{i,j}\Bigr) \;\wedge\; \Bigl(\bigwedge_{j=1}^{t} \bigwedge_{l \in L_0} \neg Q_{j,l}\Bigr)
$$
for subsets $S \subseteq [k+1]$ ($|S| = s \ge 1$), $L_0 \subseteq [k]$ with $|L_0| = k + 1 - s$, and prefixes $\{1, \dots, t\}$ ($0 \le t \le n$). Semantically, $\neg T(S, t, L_0)$ asserts that all $s$ pigeons in $S$ are forced into the first $t$ middle holes $\{1, \dots, t\}$, while those $t$ middle holes are forbidden from using any of the $k + 1 - s$ final holes in $L_0$, leaving only $k - |L_0| = s - 1 < s$ final holes for $s$ pigeons—a contradiction for every $(S, t, L_0)$!

To move from prefix $t$ down to $t - 1$ (i.e., forward in Resolution from $t - 1$ to $t$), Prover asks whether any pigeon $i^* \in S$ sits in middle hole $t$:
- If no ($P_{i^*,t} = 0$ for all $i^* \in S$), Prover forgets $\neg Q_{t,l}$ ($l \in L_0$) and merges into $\neg T(S, t-1, L_0)$.
- If yes ($P_{i^*,t} = 1$), middle hole $t$ must take some available final hole $l^* \in [k] \setminus L_0$ ($Q_{t,l^*} = 1$). By injectivity, no other pigeon $i \in S \setminus \{i^*\}$ can sit in middle hole $t$ and no earlier hole $j < t$ can use $l^*$; forgetting $P_{i^*,t} = 1$ and $Q_{t,l^*} = 1$ immediately merges into the smaller-pigeon record $\neg T(S \setminus \{i^*\}, t-1, L_0 \cup \{l^*\})$.

Because there are only $\sum_{s=1}^{k+1} \binom{k+1}{s}\binom{k}{k+1-s} = \binom{2k+1}{k+1}$ pairs $(S, L_0)$ and $n + 1$ prefixes $t$, the entire DAG has FPT size $O\bigl(k^2 \binom{2k+1}{k+1} n^2\bigr)$!

### Formal Zero-Weakening Binary Resolution Derivation

Fix arbitrary integers $k \ge 1$ and $n \ge 1$. For every $s \in \{1, \dots, k+1\}$, every $S \subseteq [k+1]$ with $|S| = s$, every $L_0 \subseteq [k]$ with $|L_0| = k + 1 - s$, and every $t \in \{0, 1, \dots, n\}$, define the **positive target template**:
$$
T(S, t, L_0) \;:=\; \Bigl(\bigvee_{i \in S} \bigvee_{j = t+1}^{n} P_{i, j}\Bigr) \;\vee\; \Bigl(\bigvee_{j = 1}^{t} \bigvee_{l \in L_0} Q_{j, l}\Bigr)
$$
(where an empty disjunction over $j \in \emptyset$ or $l \in \emptyset$ denotes the empty set of literals). Note that $T(S, t, L_0)$ consists **exclusively of positive literals**, and at the final index $([k+1], n, \emptyset)$ (where $s = k + 1$ and $|L_0| = 0$) we have $T([k+1], n, \emptyset) = \bot$.

**Claim (Inductive Subclause Derivation).**
By outer induction on $s = 1, 2, \dots, k + 1$ and inner induction on $t = 0, 1, \dots, n$, we derive from $\mathrm{PHP}_{k+1,n,k}$ using **only binary resolution** (zero weakening steps, zero tautological resolvents) an explicit clause $D(S, t, L_0) \subseteq T(S, t, L_0)$ for every valid triple $(S, t, L_0)$.

*Proof of Claim.*

#### Base Case $s = 1$ ($S = \{i\}$, $L_0 = [k]$)
- For $t = 0$: take the pigeon totality axiom $D(\{i\}, 0, [k]) := \bigvee_{j=1}^{n} P_{i,j} = T(\{i\}, 0, [k])$ ($0$ steps).
- For $t = 1, \dots, n$: suppose $D(\{i\}, t-1, [k]) \subseteq T(\{i\}, t-1, [k])$ has been derived.
  - If $P_{i,t} \notin D(\{i\}, t-1, [k])$, set $D(\{i\}, t, [k]) := D(\{i\}, t-1, [k]) \subseteq T(\{i\}, t, [k])$ ($0$ steps).
  - If $P_{i,t} \in D(\{i\}, t-1, [k])$, resolve $D(\{i\}, t-1, [k])$ with the middle-layer propagation axiom $\neg P_{i,t} \vee \bigvee_{l=1}^{k} Q_{t,l}$ on pivot $P_{i,t}$ ($1$ step). Since every literal of $D(\{i\}, t-1, [k])$ is positive and $\neg P_{i,t}$ is the sole negative literal of the axiom, the resolvent is non-tautological and is a subclause of $T(\{i\}, t, [k])$.

Total steps for $s = 1$ across all $i \in [k+1]$: at most $(k+1)n$.

#### Inductive Step $s \in \{2, \dots, k+1\}$
Fix $S \subseteq [k+1]$ with $|S| = s$ and $L_0 \subseteq [k]$ with $|L_0| = k + 1 - s$ (note $|[k] \setminus L_0| = s - 1 \ge 1$). Assume $D(S', t', L_0') \subseteq T(S', t', L_0')$ has already been derived for all triples with $|S'| = s - 1$ and all $t' \in \{0, \dots, n\}$.

- **Inner base $t = 0$:** Fix any $i_0 \in S$. The pigeon totality axiom $D(S, 0, L_0) := \bigvee_{j=1}^{n} P_{i_0, j}$ already satisfies $D(S, 0, L_0) \subseteq T(S, 0, L_0)$ ($0$ steps).
- **Inner step $t - 1 \to t$ ($t \in [n]$):** Assume $D(S, t-1, L_0) \subseteq T(S, t-1, L_0)$ has been derived. Initialize $C := D(S, t-1, L_0)$. We process each $i^* \in S$ in turn to eliminate $P_{i^*, t}$:
  - If $P_{i^*, t} \notin C$, proceed to the next element of $S$.
  - Otherwise ($P_{i^*, t} \in C$), set $S' := S \setminus \{i^*\}$ ($|S'| = s - 1$) and initialize $E$ to the middle-layer propagation axiom
    $$
    E_0 \;:=\; \neg P_{i^*, t} \;\vee\; \bigvee_{l=1}^{k} Q_{t, l}.
    $$
    We process each $l^* \in [k] \setminus L_0$ in turn to eliminate $Q_{t, l^*}$ from $E$:
    1. If $Q_{t, l^*} \notin E$, proceed to the next $l^*$.
    2. Otherwise, start from the already-derived clause $F_0 := D(S', t-1, L_0 \cup \{l^*\}) \subseteq T(S', t-1, L_0 \cup \{l^*\})$. Because $F_0$ is purely positive and every $Q$-variable in $F_0$ has middle-hole index $j \le t - 1 < t$, we have $Q_{t, l^*} \notin F_0$.
    3. *(Eliminate $Q_{j, l^*}$ for $j < t$):* For each $j \in \{1, \dots, t - 1\}$ with $Q_{j, l^*} \in F$, resolve $F$ with the Layer-2 injectivity axiom $\neg Q_{j, l^*} \vee \neg Q_{t, l^*}$ on pivot $Q_{j, l^*}$ (at most $t - 1$ steps). Because $Q_{t, l^*} \notin F_0$ and only $\neg Q_{t, l^*}$ is added, every resolvent is non-tautological. After this loop,
       $$
       F \;\subseteq\; \Bigl(\bigvee_{i \in S'} \bigvee_{j = t}^{n} P_{i, j}\Bigr) \;\vee\; \Bigl(\bigvee_{j = 1}^{t-1} \bigvee_{l \in L_0} Q_{j, l}\Bigr) \;\vee\; \neg Q_{t, l^*}.
       $$
    4. *(Eliminate $P_{i, t}$ for $i \in S'$):* Because $i^* \notin S'$, we have $P_{i^*, t} \notin F$. For each $i \in S'$ with $P_{i, t} \in F$, resolve $F$ with the Layer-1 injectivity axiom $\neg P_{i, t} \vee \neg P_{i^*, t}$ on pivot $P_{i, t}$ (at most $s - 1$ steps). Only $\neg P_{i^*, t}$ is added and $P_{i^*, t}, Q_{t, l^*} \notin F$, so every resolvent is non-tautological. Denote the resulting clause by $F'(i^*, l^*)$; it satisfies
       $$
       F'(i^*, l^*) \;\subseteq\; \Bigl(\bigvee_{i \in S'} \bigvee_{j = t+1}^{n} P_{i, j}\Bigr) \;\vee\; \Bigl(\bigvee_{j = 1}^{t-1} \bigvee_{l \in L_0} Q_{j, l}\Bigr) \;\vee\; \neg P_{i^*, t} \;\vee\; \neg Q_{t, l^*}.
       $$
    5. *(Eliminate $Q_{t, l^*}$ from $E$):*
       - If $\neg Q_{t, l^*} \notin F'(i^*, l^*)$, then $F'(i^*, l^*)$ already satisfies
         $$
         F'(i^*, l^*) \;\subseteq\; \Bigl(\bigvee_{i \in S'} \bigvee_{j = t+1}^{n} P_{i, j}\Bigr) \;\vee\; \Bigl(\bigvee_{j = 1}^{t} \bigvee_{l \in L_0} Q_{j, l}\Bigr) \;\vee\; \neg P_{i^*, t};
         $$
         set $E := F'(i^*, l^*)$ and terminate the $l^*$-loop immediately ($0$ steps).
       - If $\neg Q_{t, l^*} \in F'(i^*, l^*)$, resolve $E$ with $F'(i^*, l^*)$ on pivot $Q_{t, l^*}$ ($1$ step). Because the sole negative literal in $E$ is $\neg P_{i^*, t}$, the sole negative literals in $F'(i^*, l^*)$ are $\neg P_{i^*, t}$ and the pivot $\neg Q_{t, l^*}$, and $P_{i^*, t}$ occurs positively in neither clause, the resolvent is non-tautological and never re-introduces any previously eliminated $Q_{t, l'}$ ($l' \notin L_0$).

    Upon completion of the $l^*$-loop, the derived clause $E(i^*) := E$ satisfies
    $$
    E(i^*) \;\subseteq\; \Bigl(\bigvee_{i \in S'} \bigvee_{j = t+1}^{n} P_{i, j}\Bigr) \;\vee\; \Bigl(\bigvee_{j = 1}^{t} \bigvee_{l \in L_0} Q_{j, l}\Bigr) \;\vee\; \neg P_{i^*, t}.
    $$
    - If $\neg P_{i^*, t} \notin E(i^*)$, then $E(i^*) \subseteq T(S, t, L_0)$; set $C := E(i^*)$ and terminate the $i^*$-loop immediately ($0$ steps).
    - If $\neg P_{i^*, t} \in E(i^*)$, resolve $C$ with $E(i^*)$ on pivot $P_{i^*, t}$ ($1$ step). Since $C$ is purely positive and $\neg P_{i^*, t}$ is the sole negative literal of $E(i^*)$, the resolvent is purely positive (hence non-tautological); furthermore $E(i^*)$ contains no literal $P_{i, t}$ for any $i \in S$, so previously eliminated literals $P_{i, t}$ are never re-introduced.

  After the $i^*$-loop finishes, $C$ contains no literal $P_{i, t}$ ($i \in S$), and therefore setting $D(S, t, L_0) := C$ yields $D(S, t, L_0) \subseteq T(S, t, L_0)$, completing the induction. $\square$

At $s = k + 1$, $S = [k+1]$, $L_0 = \emptyset$, $t = n$, we obtain $D([k+1], n, \emptyset) \subseteq T([k+1], n, \emptyset) = \emptyset$, i.e., the empty clause $\bot$.

### Exact Size, Width, and Symbol-Length Bounds

- **Resolution step count:** For each fixed pair $(S, L_0)$ with $|S| = s \ge 2$ and $|L_0| = k + 1 - s$, the step $t - 1 \to t$ performs at most $s \cdot \bigl((s - 1)((t - 1) + (s - 1) + 1) + 1\bigr) = s(s-1)(t - 1 + s) + s$ binary resolution steps. Summing over $t = 1, \dots, n$:
  $$
  \sum_{t=1}^{n} \bigl(s(s-1)(t - 1 + s) + s\bigr) \;=\; \frac{s(s-1)}{2}\,n(n-1) + s^2(s-1)n + s n \;\le\; \frac{s(s-1)}{2}\,n^2 + s^3 n.
  $$
  Summing over all $\binom{k+1}{s}\binom{k}{k+1-s}$ pairs $(S, L_0)$ for $s = 2, \dots, k+1$ (using Vandermonde's identity $\sum_{s=0}^{k+1} \binom{k+1}{s}\binom{k}{k+1-s} = \binom{2k+1}{k+1}$) and adding at most $(k+1)n$ steps for $s = 1$ gives total resolution steps
  $$
  N_{\mathrm{steps}}(k, n) \;\le\; (k+1)n + \sum_{s=2}^{k+1} \binom{k+1}{s}\binom{k}{k+1-s}\left(\frac{s(s-1)}{2}\,n^2 + s^3 n\right) \;\le\; \binom{2k+1}{k+1}\left(\frac{k(k+1)}{2}\,n^2 + (k+1)^3 n\right).
  $$
- **Maximum clause width and total symbol size:** For every template $T(S, t, L_0)$,
  $$
  |T(S, t, L_0)| \;=\; s(n - t) + t(k + 1 - s) \;\le\; \max(s, k + 1 - s)\cdot n \;\le\; (k+1)n.
  $$
  Each intermediate clause $C$ during the $i^*$-loop satisfies $|C| \le s(n - t + 1) + t(k + 1 - s) \le (k+1)n$, and each intermediate clause $F, F', E$ contains at most $k + 1$ additional literals (from $E_0$ and $\neg Q_{t, l^*}$), so every clause in the refutation has width at most $(k+1)n + k + 1$. Consequently, the total symbol length is $O\bigl(k^3 \binom{2k+1}{k+1} n^3 + k^4 \binom{2k+1}{k+1} n^2\bigr) = f(k)\cdot |\mathrm{PHP}_{k+1,n,k}|^{O(1)}$.

This proves Theorem 1 and refutes Dantchev and Martin's conjecture. $\blacksquare$

---

## 3. Proof of Theorem 2: Non-FPT Lower Bound for Tree-Like $\mathrm{p\mbox{-}Res}^*(1)$ ($n^{\Omega(k)}$ for Fixed $k$)

We prove Theorem 2 in two self-contained lemmas: a matching-and-deletion random restriction eliminating all parameterized $(k+1)$-clauses (cleanly handling single-hole parameterized clauses via axiom subsumption + random injection), followed by a randomized Prover–Delayer game on unparameterized tree-like $\mathrm{Res}^*(1)$.

### Lemma 1 (Matching-and-Deletion Random Restriction for $\mathrm{PHP}_{k+1,n,k}$)

Let $k \ge 4$, $r := \lfloor k/2 \rfloor$, $k' := k - r = \lceil k/2 \rceil$, and $n \ge 16 k^2$ (so $m := \lfloor \sqrt{n} \rfloor \ge 4k \ge 16$ and $m + r \le \frac{9}{8}\sqrt{n}$). Define a random partial assignment $\rho = \rho(\pi, S)$ as follows:
1. Choose an injective map $\pi : [r] \hookrightarrow [n]$ uniformly at random, and set $M := \mathrm{im}(\pi) \subseteq [n]$ ($|M| = r$).
2. Conditioned on $\pi$, choose a subset $S \subseteq [n] \setminus M$ of size $m = \lfloor \sqrt{n} \rfloor$ uniformly at random.
3. Set:
   - $P_{i, \pi(i)} := 1$ and $Q_{\pi(i), i} := 1$ for all $i \in [r]$;
   - $P_{i, j} := 0$ for all $i \in [r]$ and $j \in [n] \setminus \{\pi(i)\}$;
   - $Q_{j, l} := 0$ for all $l \in [r]$ and $j \in [n] \setminus \{\pi(l)\}$;
   - $P_{i, j} := 0$ for all $i \in \{r+1, \dots, k+1\}$ and $j \in [n] \setminus S$;
   - $Q_{j, l} := 0$ for all $l \in \{r+1, \dots, k\}$ and $j \in [n] \setminus S$;
   - leave all variables $P_{i, j}$ ($i \in \{r+1, \dots, k+1\}, j \in S$) and $Q_{j, l}$ ($j \in S, l \in \{r+1, \dots, k\}$) unset.

Then:
1. For every outcome $(\pi, S)$, $\rho(\mathrm{PHP}_{k+1,n,k})$ is identical (up to variable renaming) to $\mathrm{PHP}_{k'+1, m, k'}$.
2. Let $C = \neg v_1 \vee \dots \vee \neg v_{k+1}$ be any parameterized clause that is **not subsumed** by any injectivity axiom of $\mathrm{PHP}_{k+1,n,k}$ (i.e., $C$ contains neither $\{\neg P_{i,j}, \neg P_{i',j}\}$ for $i \neq i'$ nor $\{\neg Q_{j,l}, \neg Q_{j',l}\}$ for $j \neq j'$). Then
   $$
   \Pr_{\rho}\bigl[\rho(C) \neq 1\bigr] \;\le\; \left(\frac{m + r}{n}\right)^{\lceil k/4 \rceil} \;\le\; \left(\frac{9}{8\sqrt{n}}\right)^{\lceil k/4 \rceil}.
   $$

*Proof of Lemma 1.*
(1) Direct verification on the four axiom groups:
- Layer-1 injectivity $\neg P_{i,j} \vee \neg P_{i',j}$ ($i < i'$): if $j \notin S \cup M$ both literals are $1$; if $j = \pi(i_0) \in M$ at least one of $i, i'$ differs from $i_0$ and its literal is $1$; if $j \in S$ and $i \le r$ then $\neg P_{i,j} = 1$; if $j \in S$ and $i, i' > r$ the clause survives verbatim.
- Layer-2 injectivity $\neg Q_{j,l} \vee \neg Q_{j',l}$ ($j < j'$): if $l \le r$ at least one of $j, j'$ differs from $\pi(l)$ so its literal is $1$; if $l > r$ and $\{j, j'\} \not\subseteq S$ at least one literal is $1$; if $l > r$ and $j, j' \in S$ the clause survives verbatim.
- Pigeon totality $\bigvee_{j=1}^n P_{i,j}$: satisfied via $P_{i,\pi(i)} = 1$ for $i \le r$, and restricts to $\bigvee_{j \in S} P_{i,j}$ for $i > r$.
- Middle-layer propagation $\neg P_{i,j} \vee \bigvee_{l=1}^k Q_{j,l}$: if $i \le r$ and $j = \pi(i)$, satisfied via $Q_{\pi(i), i} = 1$; if $(i \le r, j \neq \pi(i))$ or $(i > r, j \notin S)$, satisfied via $\neg P_{i,j} = 1$; if $i > r$ and $j \in S$, every $l \le r$ has $j \neq \pi(l)$ so $Q_{j,l} = 0$, leaving $\neg P_{i,j} \vee \bigvee_{l=r+1}^k Q_{j,l}$.

Thus $\rho(\mathrm{PHP}_{k+1,n,k}) \equiv \mathrm{PHP}_{k'+1, m, k'}$.

(2) Let $C$ contain $a$ literals of type $\neg P_{i,j}$ and $b$ literals of type $\neg Q_{j,l}$, with $a + b = k + 1$. Because $C$ is not subsumed by any injectivity axiom, the $a$ $P$-literals touch $a$ **pairwise distinct** middle holes $J_P(C) \subseteq [n]$, and the $b$ $Q$-literals touch $b$ **pairwise distinct** final holes $L_Q(C) \subseteq [k]$. Note that $S \cup M$ is a uniformly random subset of $[n]$ of size $m + r$, and $\pi : [r] \hookrightarrow [n]$ is a uniformly random injection. Set $c := \lceil k/4 \rceil$.
- **Case 1 ($a \ge c$):** For every $j \in J_P(C)$, if $j \notin S \cup M$ then $\rho(P_{i,j}) = 0$ for all $i \in [k+1]$, giving $\rho(C) = 1$. Hence
  $$
  \Pr_{\rho}[\rho(C) \neq 1] \;\le\; \Pr[J_P(C) \subseteq S \cup M] \;=\; \frac{\binom{n - a}{m + r - a}}{\binom{n}{m + r}} \;=\; \prod_{u=0}^{a-1} \frac{m + r - u}{n - u} \;\le\; \left(\frac{m + r}{n}\right)^a \;\le\; \left(\frac{m + r}{n}\right)^c.
  $$
- **Case 2 ($a \le c - 1$):** Then $b = k + 1 - a \ge k + 2 - c$. By the pigeonhole principle on $[k]$, the intersection $L_Q(C) \cap [r]$ has size
  $$
  s \;:=\; |L_Q(C) \cap [r]| \;\ge\; b + r - k \;\ge\; \lfloor k/2 \rfloor - \lceil k/4 \rceil + 2 \;\ge\; \lceil k/4 \rceil \;=\; c
  $$
  (verified modulo $4$: for $k = 4q, 4q+1, 4q+2, 4q+3$, the left-hand side is $q+2, q+1, q+2, q+2$, always $\ge \lceil k/4 \rceil$). Let $\neg Q_{j_1, l_1}, \dots, \neg Q_{j_s, l_s}$ be the $s$ literals of $C$ with distinct final holes $l_1, \dots, l_s \in [r]$. Because $\rho$ sets $Q_{j, l_u} = 0$ for all $j \neq \pi(l_u)$, the event $\rho(C) \neq 1$ requires $\pi(l_u) = j_u$ for every $u \in [s]$.
  - If $j_u = j_{u'}$ for any $u \neq u'$ (including all single-hole clauses!), injectivity of $\pi$ gives $\Pr[\rho(C) \neq 1] = 0$.
  - If $j_1, \dots, j_s$ are pairwise distinct, then since $s \le k \le n/2$ and $m + r \ge 2$,
    $$
    \Pr_{\rho}[\rho(C) \neq 1] \;\le\; \Pr[\forall u \in [s],\; \pi(l_u) = j_u] \;=\; \frac{1}{n(n-1)\cdots(n-s+1)} \;\le\; \left(\frac{2}{n}\right)^s \;\le\; \left(\frac{m + r}{n}\right)^c.
    $$
Finally, $m + r \le \sqrt{n} + \frac{k}{2} \le \sqrt{n} + \frac{\sqrt{n}}{8} = \frac{9}{8}\sqrt{n}$ gives $\frac{m+r}{n} \le \frac{9}{8\sqrt{n}}$. $\square$

### Lemma 2 (Asymmetric Prover–Delayer Lower Bound for Tree-Like $\mathrm{Res}^*(1)$ on $\mathrm{PHP}_{t+1, m, t}$)

For all integers $t \ge 1$ and $m \ge 4 t$, every binary decision tree $T$ solving the search problem of $\mathrm{PHP}_{t+1, m, t}$ (and hence every tree-like $\mathrm{Res}^*(1)$ refutation of $\mathrm{PHP}_{t+1, m, t}$) has at least
$$
\min\!\left(m^{t/2},\;\; e^{(m - t)/\sqrt{m}}\right)
$$
leaves.

*Proof of Lemma 2.*
Set $q := 1 / \sqrt{m} \in (0, 1)$. We specify a randomized Delayer that traces a random root-to-leaf path in $T$ while maintaining a consistent partial assignment $(\alpha, Z_P, Z_Q)$:
- $\alpha$ is a partial 3-layer matching consisting of matched pigeons $I_\alpha \subseteq [t+1]$, matched middle holes $M_\alpha \subseteq [m]$, matched final holes $L_\alpha \subseteq [t]$ with $|I_\alpha| = |M_\alpha| = |L_\alpha| \le t$, and bijections $f_\alpha : I_\alpha \xrightarrow{\sim} M_\alpha$ and $g_\alpha : M_\alpha \xrightarrow{\sim} L_\alpha$. Under $\alpha$, $P_{i, f_\alpha(i)} = 1$ and $Q_{f_\alpha(i), g_\alpha(f_\alpha(i))} = 1$ for all $i \in I_\alpha$, while all conflicting variables ($P_{i, j}$ for $i \in I_\alpha, j \neq f_\alpha(i)$ or $i \notin I_\alpha, j \in M_\alpha$; and $Q_{j, l}$ for $l \in L_\alpha, j \neq g_\alpha^{-1}(l)$ or $l \notin L_\alpha, j \in M_\alpha$) are set to $0$.
- $Z_P \subseteq ([t+1] \setminus I_\alpha) \times ([m] \setminus M_\alpha)$ and $Z_Q \subseteq ([m] \setminus M_\alpha) \times ([t] \setminus L_\alpha)$ record previously queried unmatched variables answered $0$.
- An unmatched middle hole $j \in [m] \setminus M_\alpha$ is called **alive** if there exists $l \in [t] \setminus L_\alpha$ with $(j, l) \notin Z_Q$, and **dead** otherwise.

At each internal query node of $T$, Delayer responds as follows (once $|I_\alpha| = t$, Delayer stops random branching and answers $0$ deterministically to every remaining undetermined variable—which extends $(\alpha, Z_P, Z_Q)$ consistently to a full critical assignment):
1. If the queried variable is already determined by $(\alpha, Z_P, Z_Q)$, answer with its determined value (probability $1$).
2. **Query $P_{i, j}$ ($i \notin I_\alpha,\; j \notin M_\alpha,\; |I_\alpha| < t$):**
   - If $j$ is **dead**, answer $0$ (probability $1$) and add $(i, j)$ to $Z_P$.
   - If $j$ is **alive**, let $l^* \in [t] \setminus L_\alpha$ be the smallest final hole with $(j, l^*) \notin Z_Q$. With probability $q$, answer $1$ and extend $\alpha$ by $i \mapsto j \mapsto l^*$ (pruning $(i, \cdot), (\cdot, j)$ from $Z_P$ and $(j, \cdot), (\cdot, l^*)$ from $Z_Q$); with probability $1 - q$, answer $0$ and add $(i, j)$ to $Z_P$.
3. **Query $Q_{j, l}$ ($j \notin M_\alpha,\; l \notin L_\alpha,\; |I_\alpha| < t$):**
   - If there is **no** unmatched pigeon $i^* \notin I_\alpha$ with $(i^*, j) \notin Z_P$, answer $0$ (probability $1$) and add $(j, l)$ to $Z_Q$.
   - Otherwise, let $i^* \notin I_\alpha$ be the smallest unmatched pigeon with $(i^*, j) \notin Z_P$. With probability $q$, answer $1$ and extend $\alpha$ by $i^* \mapsto j \mapsto l$ (pruning $(i^*, \cdot), (\cdot, j)$ from $Z_P$ and $(j, \cdot), (\cdot, l)$ from $Z_Q$); with probability $1 - q$, answer $0$ and add $(j, l)$ to $Z_Q$.

**Consistency invariant:** At every step prior to reaching $|I_\alpha| = t$, whenever Delayer sets $P_{i, j} = 1$ or $Q_{j, l} = 1$, both matched variables were previously undetermined, injectivity on $P$ and $Q$ is preserved, and every $P_{i, j} = 1$ is immediately paired with $Q_{j, l} = 1$. Hence no injectivity axiom and no middle-layer propagation axiom $\neg P_{i, j} \vee \bigvee_l Q_{j, l}$ is ever falsified.

**Path-probability bound at any leaf $\ell$ of $T$:**
- **Case A (The path to $\ell$ reaches $|I_\alpha| = t$):** Each increment of $|I_\alpha|$ occurs on a $1$-branch of probability $q$, so $\Pr[\text{reach } \ell] \le q^t = m^{-t/2}$.
- **Case B (At leaf $\ell$, $|I_\alpha(\ell)| < t$):** By consistency, leaf $\ell$ must falsify a pigeon totality axiom $\bigvee_{j=1}^m P_{i_0, j}$ for some unmatched pigeon $i_0 \notin I_\alpha(\ell)$. Thus for **every** middle hole $j \in [m] \setminus M_\alpha(\ell)$ (of which there are $m - |I_\alpha(\ell)| > m - t$ distinct holes), the path to $\ell$ queried $P_{i_0, j}$ and received $0$. Consider any fixed $j \in [m] \setminus M_\alpha(\ell)$ and the **first** query of $P_{i_0, j}$ along the path to $\ell$; because $I_\alpha, M_\alpha$ only grow along the path, at that step $i_0 \notin I_\alpha$, $j \notin M_\alpha$, and $(i_0, j) \notin Z_P$, so Rule 1 does not apply and Rule 2 is invoked:
  - If $j$ was **alive** at that step, the query $P_{i_0, j}$ itself took a $(1 - q)$-branch.
  - If $j$ was **dead** at that step, then because $|L_\alpha(\ell)| = |I_\alpha(\ell)| < t$, pick any final hole $l_1 \in [t] \setminus L_\alpha(\ell)$; since $j$ was dead, $Q_{j, l_1}$ was already queried and answered $0$ at some strictly earlier step along the path to $\ell$. At the **first** query of $Q_{j, l_1}$, we had $j \notin M_\alpha$, $l_1 \notin L_\alpha$, $(j, l_1) \notin Z_Q$ (so Rule 3 applied), and $i_0$ was still unmatched with $(i_0, j) \notin Z_P$ (as $P_{i_0, j}$ had not yet been queried). Therefore that earlier query $Q_{j, l_1}$ necessarily took a $(1 - q)$-branch!

  Because these $(1 - q)$-branches query variables with **pairwise distinct** middle-hole coordinates $j \in [m] \setminus M_\alpha(\ell)$, they correspond to at least $m - t$ distinct probabilistic steps along the path to $\ell$, giving
  $$
  \Pr[\text{reach } \ell] \;\le\; (1 - q)^{m - t} \;\le\; e^{-q(m - t)} \;=\; e^{-(m - t)/\sqrt{m}}.
  $$

Since the probabilities of all leaves sum to $1$, $T$ has at least $\min\bigl(m^{t/2},\; e^{(m - t)/\sqrt{m}}\bigr)$ leaves. $\square$

### Proof of Theorem 2

Let $\Pi^*$ be any tree-like $\mathrm{p\mbox{-}Res}^*(1)$ refutation of $(\mathrm{PHP}_{k+1,n,k}, k)$ of size $S$ (at most $S + 1$ leaves in the corresponding upside-down decision tree $T$). Suppose $S + 1 < \frac{1}{2}\bigl(\frac{8\sqrt{n}}{9}\bigr)^{\lceil k/4 \rceil}$. By Lemma 1(2) and a union bound over all at most $S + 1$ leaves of $T$ labelled by non-subsumed parameterized clauses, the probability that any non-subsumed parameterized clause survives $\rho(\pi, S_{\mathrm{mid}})$ is strictly less than $1/2 < 1$. Fix a restriction $\rho_0$ killing every non-subsumed parameterized clause used in $\Pi^*$.

Restricting the decision tree $T$ by $\rho_0$ (replacing every internal node querying a variable fixed by $\rho_0$ by its matching child) never increases the number of leaves, prunes every leaf whose parameterized clause is satisfied by $\rho_0$ (since any such leaf's path assignment falsifies that clause and thus disagrees with $\rho_0$ on some queried variable), and maps every leaf labelled by an injectivity-subsumed parameterized clause $C \supseteq A$ to a leaf falsifying $\rho_0(A) \in \rho_0(\mathrm{PHP}_{k+1,n,k})$. Hence $T|_{\rho_0}$ is a valid decision tree of at most $S + 1$ leaves solving the search problem of $\rho_0(\mathrm{PHP}_{k+1,n,k}) = \mathrm{PHP}_{k'+1, m, k'}$ ($k' = \lceil k/2 \rceil$, $m = \lfloor\sqrt{n}\rfloor$).

For $k \ge 4$ and $n \ge 16 k^2$, we have $m \ge 4k \ge 16$, $m \ge \frac{15}{16}\sqrt{n}$, and $k' \le \frac{5}{8} k \le \frac{5}{32} m < \frac{m}{4}$, so $(m - k')/\sqrt{m} \ge \frac{3}{4}\sqrt{m} \ge \frac{3}{4}\cdot\frac{\sqrt{15}}{4}\,n^{1/4} > \frac{1}{2} n^{1/4}$. By Lemma 2, $S + 1 \ge \min\bigl(m^{k'/2},\; e^{\frac{1}{2} n^{1/4}}\bigr)$. Combining the two cases yields Theorem 2. $\blacksquare$
