# Proof: Realization for $\mathcal{L}_n^C$ and $\mathcal{PAL}_n$ is $\mathrm{PSPACE}$-Complete

## Theorem

Let $A = \{1, \dots, n\}$ be a finite set of agents. Consider the realization problem on finite knowledge structures $F = (V, \Gamma, O_1, \dots, O_n)$: given $(F, \phi)$, decide whether $F \models \phi$ (i.e., $(F, s) \models \phi$ for every assignment $s \subseteq V$ satisfying $\Gamma$).

1. **(Upper bound, all $n \ge 1$ and variable $n$):** The realization problem for $\mathcal{PAL}_n$ (and hence its fragments $\mathcal{L}_n^C$ and $\mathcal{L}_n$) is in $\mathrm{PSPACE}$. This holds whether $\Gamma$ is given as a finite set of propositional formulas, a Boolean circuit, or a BDD over $V$.
2. **(Lower bound, all fixed $n \ge 2$ and variable $n$):** The realization problem for $\mathcal{L}_n$ (and hence $\mathcal{L}_n^C$ and $\mathcal{PAL}_n$) is $\mathrm{PSPACE}$-hard via deterministic logspace/polynomial-time many-one reduction from $\mathrm{TQBF}$, even when the background knowledge $\Gamma = \{\theta\}$ is a single CNF formula of size $O(m^2)$ (which also admits an $O(m^2)$-node OBDD).

Consequently, for every $n \ge 2$ (and for $n$ given in the input), the realization problem is **$\mathrm{PSPACE}$-complete** for both $\mathcal{L}_n^C$ and $\mathcal{PAL}_n$, confirming the conjecture of Su, Sattar, Lv, and Zhang (*JAIR* **35**, 2009, Section 6, p. 703).

---

## Preliminaries and Notation

Let $\phi \in \mathcal{PAL}_n(V)$ be parsed as an ordered syntax tree (AST) whose nodes are indexed by integers in $\{1, \dots, |\phi|\}$, where the **size** $|\chi|$ of a subformula $\chi$ is the number of AST nodes in $\chi$:
- $|p| = 1$ for $p \in V$ (and $|\top| = |\bot| = 1$ if constants are included);
- $|\neg \alpha| = |\alpha| + 1$;
- $|\alpha \land \beta| = |\alpha| + |\beta| + 1$;
- $|K_i \alpha| = |\alpha| + 1$ for $i \in A$;
- $|C_\Delta \alpha| = |\alpha| + 1$ for $\Delta \subseteq A$;
- $|[\psi]\alpha| = |\psi| + |\alpha| + 1$.

Derived Boolean connectives ($\lor, \Rightarrow, \Leftrightarrow$) are expanded using $\neg, \land$ (or handled directly in the AST with the same strict size decrease). Note that $|\chi| \ge 1$ for every formula $\chi$.

Given a knowledge structure $F = (V, \Gamma, O_1, \dots, O_n)$ and a finite sequence of announcements $L = (\psi_1, \dots, \psi_d)$ ($d \ge 0$), define iterated public-announcement updates inductively by:
$$F^{(0)} := F, \qquad F^{(r)} := F^{(r-1)} \mid \psi_r \quad (1 \le r \le d).$$
Let $W(F, L) \subseteq 2^V$ denote the set of states of $F^{(d)}$. By §5.2 (p. 697) of Su et al. (2009), for every $t \subseteq V$:
$$t \in W(F, L) \iff \bigl(t \models \Gamma\bigr) \;\land\; \forall r \in \{1, \dots, d\},\; \bigl(F^{(r-1)}, t\bigr) \models \psi_r. \tag{1}$$
*(Proof of (1):* By induction on $d$. For $d = 0$, $t \in W(F, ()) \iff t \models \Gamma$. For $d \ge 1$, $t$ is a state of $F^{(d)} = F^{(d-1)} \mid \psi_d$ iff $t$ is a state of $F^{(d-1)}$ and $(F^{(d-1)}, t) \models \psi_d$. Note that if $(F, L, s)$ arises inside evaluating $[\psi_1]\cdots[\psi_d]\alpha$, then each guard $(F^{(r-1)}, s) \models \psi_r$ has already succeeded, so $s \in W(F, L)$ and in particular $W(F, L) \neq \emptyset$. Even if $W(F, L)$ were empty, the definition of $F^{(d)}$ as the structure with state set $\emptyset$ makes (1) hold identically.*)

**Conventions for $\Delta = \emptyset$ and $\Gamma$:**
- For every nonempty $\Delta \subseteq A$, $E_{V_\Delta}$ is reflexive because $s \cap O_i = s \cap O_i$ for any $i \in \Delta$; hence the transitive closure and reflexive-transitive closure of $E_{V_\Delta}$ coincide.
- For $\Delta = \emptyset$, $E_{V_\emptyset} = \emptyset$. Under reflexive-transitive closure (consistent with Lemma 10(4), p. 684, which writes $(s, s) \in E_{V_\Delta}$), $E_{V_\emptyset}^* = \{(s, s) \mid s \in W(F, L)\}$, so $C_\emptyset \alpha \Leftrightarrow \alpha$. Under irreflexive transitive closure, $E_{V_\emptyset}^* = \emptyset$, so $C_\emptyset \alpha$ is vacuously true. Both cases are handled trivially by the base step of `Reach` below (and our lower bound does not use $C_\emptyset$).
- For the semantics of $[\phi]\psi$, we follow §5.1–5.2 (p. 697): $(F, s) \models [\phi]\psi$ iff $(F, s) \models \phi$ implies $(F \mid \phi, s) \models \psi$. (Remark 29, p. 700, omits the guard $\llbracket \phi \rrbracket_\theta \Rightarrow$ in its displayed equation $\llbracket [\phi]\alpha \rrbracket_\theta = \llbracket \alpha \rrbracket_{\theta \land \llbracket \phi \rrbracket_\theta}$, which is a typographical omission; the actual definition in §5.1–5.2 and Proposition 28 is unambiguous.)
- Note also that the proof of Proposition 28(1) in Su et al. (2009, p. 698) extends directly to $C_\Delta$: since $M(F \mid \phi) = M(F) \mid \phi$ has the exact same world set and accessibility relations $K_i^{M(F \mid \phi)} = K_i^{M(F) \mid \phi}$ for all $i \in A$, the closures $C_\Delta^{M(F \mid \phi)}$ and $C_\Delta^{M(F) \mid \phi}$ coincide identically, so $(F, s) \models \alpha \iff (M(F), s) \models \alpha$ for all $\alpha \in \mathcal{PAL}_n$.

---

## Proof of Part 1: Membership in $\mathrm{PSPACE}$

### Algorithm

Fix the input knowledge structure $F = (V, \Gamma, O_1, \dots, O_n)$ and target formula $\phi \in \mathcal{PAL}_n(V)$, stored as an immutable read-only AST with node identifiers in $\{1, \dots, |\phi|\}$. Write $m := |V|$ and $N := |\phi|$.

An *announcement list* $L = (\psi_1, \dots, \psi_d)$ is represented as an immutable tuple (local to each stack frame, **not** a mutable global array) of $d$ AST node identifiers pointing to subformulas of $\phi$. For $0 \le r \le d$, let $L_{< r} := (\psi_1, \dots, \psi_{r-1})$ (for $1 \le r \le d$) denote the prefix of length $r - 1$, and $L \Vert (\psi) := (\psi_1, \dots, \psi_d, \psi)$.

Define three mutually recursive Boolean procedures (with $F$ and the AST of $\phi$ read-only):

1. **`Alive(L, t)`** (for $t \subseteq V$, $L = (\psi_1, \dots, \psi_d)$):
   - If $t \not\models \Gamma$, return `false`.
   - For $r = 1, \dots, d$:
     - If `Eval(L_{< r}, t, ψ_r)` returns `false`, return `false`.
   - Return `true`.

2. **`Reach(L, Δ, s, t, k)`** (for $\Delta \subseteq A$, $s, t \subseteq V$, integer $k \ge 0$):
   - If $k = 0$:
     - If `not Alive(L, s)` or `not Alive(L, t)`, return `false`.
     - If $\Delta = \emptyset$: return `true` if $s = t$ (under reflexive-transitive closure; or return `false` under irreflexive transitive closure).
     - Return `true` if $s = t$ or there exists $i \in \Delta$ with $s \cap O_i = t \cap O_i$; else return `false`.
   - If $k > 0$:
     - For every assignment $u \subseteq V$ (iterated lexicographically using an $m$-bit counter):
       - If `Reach(L, Δ, s, u, k - 1)` and `Reach(L, Δ, u, t, k - 1)`, return `true`.
     - Return `false`.

3. **`Eval(L, s, χ)`** (for $s \subseteq V$ with $s \in W(F, L)$, subformula $\chi$ of $\phi$):
   - Case $\chi = p \in V$: return `true` iff $p \in s$.
   - Case $\chi = \neg \alpha$: return `not Eval(L, s, α)`.
   - Case $\chi = \alpha \land \beta$: return `Eval(L, s, α) and Eval(L, s, β)`.
   - Case $\chi = K_i \alpha$:
     - For every assignment $t \subseteq V$ (iterated via an $m$-bit counter):
       - If $t \cap O_i = s \cap O_i$ and `Alive(L, t)`:
         - If `not Eval(L, t, α)`, return `false`.
     - Return `true`.
   - Case $\chi = C_\Delta \alpha$:
     - For every assignment $t \subseteq V$ (iterated via an $m$-bit counter):
       - If `Reach(L, Δ, s, t, m)` and `not Eval(L, t, α)`, return `false`.
     - Return `true`.
   - Case $\chi = [\psi]\alpha$:
     - If `not Eval(L, s, ψ)`, return `true`.
     - Return `Eval(L || (ψ), s, α)`.

4. **Top-level `Realized(F, φ)`:**
   - For every assignment $s \subseteq V$ (iterated via an $m$-bit counter):
     - If $s \models \Gamma$ and `not Eval((), s, φ)`, return `false`.
   - Return `true`.

*(Note on `C_Δ` when $m = 0$:* $|2^V| = 1$, so the only possible state is $\emptyset$, and `Reach(L, Δ, ∅, ∅, 0)` checks `Alive(L, ∅)` and $(\emptyset, \emptyset) \in E_{V_\Delta}^*$, which is exact. For $m \ge 1$, $|W(F, L)| \le 2^m$, so any simple path in $(W(F, L), E_{V_\Delta})$ has at most $2^m - 1 < 2^m$ edges.)

### Step 1: Potential Function and Termination

For any call `Eval(L, s, χ)` with $L = (\psi_1, \dots, \psi_d)$, define the nonnegative integer potential:
$$\Phi(L, \chi) := |\chi| + \sum_{r=1}^{d} |\psi_r|.$$
At the top-level call `Eval((), s, φ)`, we have $\Phi((), \phi) = |\phi| = N$.

We verify that every call from `Eval(L, s, χ)` to another `Eval(L', s', χ')` — whether directly or via `Alive` / `Reach` — strictly decreases $\Phi$:

1. **Boolean connectives ($\neg \alpha$, $\alpha \land \beta$):** $L' = L$ and $|\chi'| \le |\chi| - 1$, so $\Phi(L', \chi') \le \Phi(L, \chi) - 1$.
2. **`K_i α`:**
   - Calls to `Alive(L, t)` invoke `Eval(L_{< r}, t, ψ_r)` for $1 \le r \le d$:
     $$\Phi(L_{< r}, \psi_r) = |\psi_r| + \sum_{j=1}^{r-1} |\psi_j| = \sum_{j=1}^{r} |\psi_j| \le \sum_{j=1}^{d} |\psi_j| \le \Phi(L, K_i \alpha) - 1,$$
     since $|K_i \alpha| = |\alpha| + 1 \ge 2 > 0$.
   - The recursive call `Eval(L, t, α)` satisfies $\Phi(L, \alpha) = \Phi(L, K_i \alpha) - 1$.
3. **`C_Δ α`:**
   - `Reach(L, Δ, s, t, m)` recurses only on `k - 1` (at most $m$ times, strictly decreasing $k$ to $0$), and at $k = 0$ invokes `Alive(L, s)` and `Alive(L, t)`. Each resulting `Eval(L_{< r}, ·, ψ_r)` has potential
     $$\Phi(L_{< r}, \psi_r) = \sum_{j=1}^{r} |\psi_j| \le \sum_{j=1}^{d} |\psi_j| \le \Phi(L, C_\Delta \alpha) - 1.$$
   - The recursive call `Eval(L, t, α)` satisfies $\Phi(L, \alpha) = \Phi(L, C_\Delta \alpha) - 1$.
4. **`[ψ] α`:**
   - `Eval(L, s, ψ)` has $|\psi| \le |[\psi]\alpha| - 2$, so $\Phi(L, \psi) \le \Phi(L, [\psi]\alpha) - 2$.
   - `Eval(L || (ψ), s, α)` has
     $$\Phi(L \Vert (\psi), \alpha) = |\alpha| + |\psi| + \sum_{r=1}^{d} |\psi_r| = (|[\psi]\alpha| - 1) + \sum_{r=1}^{d} |\psi_r| = \Phi(L, [\psi]\alpha) - 1.$$

Since $\Phi(L, \chi) \ge 1$ always, every branch of the recursion terminates. Moreover, along every root-to-leaf path in the dynamic call stack:
- There are **at most $N$ active `Eval` frames** simultaneously (since $\Phi$ starts at $N$ and strictly decreases by at least $1$ from each `Eval` frame to the next).
- For every active `Eval(L, s, χ)` frame, $|L| = d \le \sum_{r=1}^d |\psi_r| \le \Phi(L, \chi) - 1 \le N - 1$ (since each $|\psi_r| \ge 1$).

### Step 2: Correctness

We prove jointly by well-founded induction — ordered lexicographically by $(\Phi(L, \chi), 0)$ for `Eval(L, s, χ)`, $(S(L), 1)$ for `Alive(L, t)`, and $(S(L), 2, k)$ for `Reach(L, Δ, s, t, k)`, where $S(L) := \sum_{r=1}^{d} |\psi_r|$ (so when `Alive(L, t)` calls `Eval(L_{< r}, t, ψ_r)` we have $\Phi(L_{< r}, \psi_r) \le S(L)$, hence $(\Phi(L_{< r}, \psi_r), 0) < (S(L), 1)$ even at $r = d$, and when `Reach(L, Δ, s, t, 0)` calls `Alive(L, ·)` we have $(S(L), 1) < (S(L), 2, 0)$) — that:
- **(A)** `Alive(L, t)` returns `true` iff $t \in W(F, L)$.
- **(R)** `Reach(L, Δ, s, t, k)` returns `true` iff $s, t \in W(F, L)$ and there is a path in $(W(F, L), E_{V_\Delta})$ from $s$ to $t$ of length at most $2^k$ (under reflexive-transitive closure; for $\Delta = \emptyset$ and irreflexive closure, returns `false`).
- **(E)** For every $s \in W(F, L)$, `Eval(L, s, χ)` returns `true` iff $(F^{(|L|)}, s) \models \chi$.

*Proof of (A):* By (1), $t \in W(F, L)$ iff $t \models \Gamma$ and $(F^{(r-1)}, t) \models \psi_r$ for all $1 \le r \le d$. Since $\Phi(L_{< r}, \psi_r) \le \sum_{j=1}^d |\psi_j|$, and `Alive(L, t)` checks $r = 1, 2, \dots, d$ in increasing order, whenever it invokes `Eval(L_{< r}, t, ψ_r)`, all preceding checks $1, \dots, r-1$ (plus $t \models \Gamma$) have already returned `true`, so $t \in W(F, L_{< r})$ by IH! Hence `Eval(L_{< r}, t, ψ_r)` correctly decides $(F^{(r-1)}, t) \models \psi_r$ by IH.

*Proof of (R):* Base $k = 0$: by (A), `Alive(L, s)` and `Alive(L, t)` correctly check $s, t \in W(F, L)$. For $\Delta \neq \emptyset$, $s = t$ or $\exists i \in \Delta\,(s \cap O_i = t \cap O_i)$ holds iff $(s, t)$ is reachable in $\le 1 = 2^0$ step of $E_{V_\Delta}$ (and for $\Delta = \emptyset$, $s = t$ checks reachability in $0$ steps). Step $k > 0$: a path of length $\le 2^k$ from $s$ to $t$ in $(W(F, L), E_{V_\Delta})$ exists iff there exists a midpoint $u \in W(F, L)$ with a path of length $\le 2^{k-1}$ from $s$ to $u$ and a path of length $\le 2^{k-1}$ from $u$ to $t$ (if the path has length $\le 2^{k-1}$, take $u = t$ with reflexive $0$-step loop, or for $\Delta = \emptyset$ irreflexive there are no paths). By secondary IH on $k - 1$, `Reach(L, Δ, s, t, k)` is exact.

In particular, for $k = m = |V|$, since $|W(F, L)| \le 2^m$, any shortest path between two vertices of $W(F, L)$ visits at most $2^m$ distinct vertices and thus has at most $2^m - 1 < 2^m$ edges. Therefore `Reach(L, Δ, s, t, m)` returns `true` iff $s, t \in W(F, L)$ and $(s, t) \in E_{V_\Delta}^*$.

*Proof of (E):* The cases $p$, $\neg \alpha$, $\alpha \land \beta$ are immediate from Definition 9 and IH.
- Case $K_i \alpha$: `Eval` checks every $t \subseteq V$ with $t \cap O_i = s \cap O_i$ and $t \in W(F, L)$ (by (A), using strictly smaller potential $\Phi(L_{< r}, \psi_r) < \Phi(L, K_i \alpha)$) and verifies $(F^{(d)}, t) \models \alpha$ (by IH, since $\Phi(L, \alpha) < \Phi(L, K_i \alpha)$). This matches Definition 9(3).
- Case $C_\Delta \alpha$: `Eval` checks every $t \subseteq V$ with `Reach(L, Δ, s, t, m)` (exact for $(s, t) \in E_{V_\Delta}^*$ by (R), using strictly smaller potential) — which in particular guarantees $t \in W(F, L)$ — and verifies $(F^{(d)}, t) \models \alpha$ (by IH). This matches Definition 9(4).
- Case $[\psi]\alpha$: `Eval` first checks $(F^{(d)}, s) \models \psi$ (by IH). If false, $(F^{(d)}, s) \models [\psi]\alpha$ holds vacuously and it returns `true`. If true, then $s \in W(F, L \Vert (\psi))$ and $F^{(d+1)} = F^{(d)} \mid \psi$, so by IH `Eval(L || (ψ), s, α)` correctly decides $(F^{(d)} \mid \psi, s) \models \alpha$.

Finally, `Realized(F, φ)` checks `Eval((), s, φ)` for every $s \subseteq V$ satisfying $\Gamma$, which holds iff $F \models \phi$.

*(No aliasing hazard:* Because each `Eval` frame stores its own immutable copy of the announcement list $L$, when `Eval(L, s, K_i α)` or `Eval(L, s, C_Δ α)` calls `Alive(L, t)` which calls `Eval(L_{< r}, t, ψ_r)` and `ψ_r` itself contains an announcement $[\psi']\beta$, appending $\psi'$ creates a fresh local tuple $L_{< r} \Vert (\psi')$ without overwriting $\psi_r, \dots, \psi_d$ in the caller's list $L$.)

### Step 3: Polynomial Space Analysis

Let $|F|$ denote the encoding length of $F = (V, \Gamma, O_1, \dots, O_n)$ (so $m = |V| \le |F|$ and $n \le |F|$). For a single assignment $t \subseteq V$, deciding $t \models \Gamma$ uses deterministic workspace polynomial in $|F|$ (immediate when $\Gamma$ is a set of propositional formulas, a Boolean circuit, or a BDD over $V$).

Each active frame on the call stack belongs to one of three types:
1. **An `Eval(L, s, χ)` frame:** stores the subformula index $\chi \in \{1, \dots, N\}$ ($O(\log N)$ bits), the immutable list $L$ of $d \le N - 1$ node indices ($O(N \log N)$ bits), the current state $s$ ($m$ bits), the loop counter $t$ ($m$ bits), and local loop/control state ($O(\log(N + n))$ bits). Total: $O(N \log N + m + \log n)$ bits. (The space used to test $t \models \Gamma$ is reused across iterations, or bounded by $\mathrm{poly}(|F|)$ once because `Alive` never recurses while evaluating $\Gamma$.)
2. **An `Alive(L, t)` frame:** sits directly beneath an `Eval` or `Reach(k=0)` frame and stores only $t$ ($m$ bits), the loop index $r \in \{1, \dots, d\}$ ($O(\log N)$ bits), and a pointer to $L$ (no copy needed since `L` is immutable in its caller). Total: $O(m + \log N)$ bits.
3. **A `Reach(L, Δ, s, t, k)` frame:** sits between an `Eval(L, s, C_Δ α)` frame and at most one `Alive(L, ·)` call. It stores $s, t, u$ ($3m$ bits), $k \in \{0, \dots, m\}$ ($O(\log(m+1))$ bits), and a pointer to $(L, \Delta)$ in its enclosing `Eval` frame. Total: $O(m + \log(m+1))$ bits.

Since every `Eval` frame strictly decreases $\Phi$ from $N$ to $\ge 1$, there are at most $N$ active `Eval` frames on the call stack simultaneously. Each `Eval` frame spawns at most one active `Alive` frame, and at most one active `Reach` sub-stack of depth at most $m + 1$ (since $k$ decreases from $m$ to $0$). Therefore, the total space used by the entire call stack (including one $\mathrm{poly}(|F|)$ scratchpad for testing $t \models \Gamma$) is:
$$O\Bigl(N \cdot \bigl(N \log N + m + \log n + (m + 1) m\bigr)\Bigr) + \mathrm{poly}(|F|) = O\bigl(N^2 \log N + N m^2 + N \log n\bigr) + \mathrm{poly}(|F|),$$
which is strictly polynomial in $|F| + |\phi|$. Thus $\mathcal{PAL}_n$-realization (and a fortiori $\mathcal{L}_n^C$-realization) is in $\mathrm{PSPACE}$.

*(Remark on input syntax:* Notice the proof also handles $C_\Delta$ with arbitrary $\Delta \subseteq A$ without copying $\Delta$, and handles $n$ either fixed or part of the input. In fact, if $\mathcal{L}_n^C$ is considered alone without $[\psi]\alpha$, then $L = ()$ always, simplifying the stack space further to $O(N m^2 + N \log N) + \mathrm{poly}(|F|)$.)

---

## Proof of Part 2: $\mathrm{PSPACE}$-Hardness (for All $n \ge 2$)

We give a self-contained polynomial-time reduction from $\mathrm{TQBF}$ to the realization problem for $\mathcal{L}_2$ (which contains neither $C_\Delta$ nor $[\psi]\alpha$, and is therefore a fragment of both $\mathcal{L}_n^C$ and $\mathcal{PAL}_n$ for every $n \ge 2$).

*(Remark:* Su et al. (2009) already proved Proposition 30 for $\mathcal{L}_2$; we present an independent, simpler self-contained reduction below so that the hardness proof does not rely on any external step. In particular, note that in the printed proof of Proposition 30 of Su et al. (2009, p. 701), putting $c \in O_1$ prevents the $\neg c$ transition at depth $j = 2$ when $m = 3$ from advancing from $d_2 \land \neg d_3$ to $d_3$, since $K_1$ fixes $c = 1$ at states arrived at from depth $1$. Our construction below avoids this issue completely by using alternating odd/even step counters $a_r, b_s$ and masked copies $z_i, w_i$.)

### Reduction

Consider an arbitrary closed quantified Boolean formula in prenex normal form. By inserting dummy quantified variables if necessary, we may assume without loss of generality that the number of variables $m \ge 2$ is even and that the quantifiers strictly alternate starting with $\forall$:
$$\Upsilon \;=\; \forall x_1\, \exists x_2\, \forall x_3\, \exists x_4 \cdots \forall x_{m-1}\, \exists x_m \; A(x_1, \dots, x_m),$$
where $A$ is a quantifier-free propositional formula over $\{x_1, \dots, x_m\}$ (write $k := m/2 \ge 1$).

Construct the $2$-agent knowledge structure $F_m = (V_m, \{\theta_m\}, O_1, O_2)$ as follows:
- **Variables ($|V_m| = 4m + 1$):**
  $$V_m := \{a_0, a_1, \dots, a_k\} \cup \{b_1, \dots, b_k\} \cup \{x_1, \dots, x_m\} \cup \{z_1, \dots, z_m\} \cup \{w_1, \dots, w_m\}.$$
  Intuitively, $a_r = 1$ encodes odd step $d = 2r + 1 \in \{1, 3, \dots, m+1\}$ and $b_s = 1$ encodes even step $d' = 2s \in \{2, 4, \dots, m\}$.
- **Observables:**
  $$O_1 := \{a_0, \dots, a_k\} \cup \{z_1, \dots, z_m\}, \qquad O_2 := \{b_1, \dots, b_k\} \cup \{w_1, \dots, w_m\}.$$
- **Background formula $\theta_m$** (conjunction of clauses 1–4):
  1. Exactly one $a_r$ holds: $\bigl(\bigvee_{r=0}^{k} a_r\bigr) \land \bigwedge_{0 \le r < r' \le k} (\neg a_r \lor \neg a_{r'})$.
  2. Exactly one $b_s$ holds: $\bigl(\bigvee_{s=1}^{k} b_s\bigr) \land \bigwedge_{1 \le s < s' \le k} (\neg b_s \lor \neg b_{s'})$.
  3. Step adjacency ($|d - d'| = 1$):
     $$\bigwedge_{s=1}^{k} \bigl(b_s \Rightarrow (a_{s-1} \lor a_s)\bigr).$$
     (Combined with (1)–(2), a pair $(r, s)$ is allowed iff $s \in \{r, r + 1\}$, i.e., $r \in \{s - 1, s\}$.)
  4. Prefix masking: for every $i \in \{1, \dots, m\}$,
     $$\bigwedge_{r=0}^{k} \begin{cases} a_r \Rightarrow (z_i \Leftrightarrow x_i) & \text{if } i \le 2r, \\ a_r \Rightarrow \neg z_i & \text{if } i > 2r, \end{cases} \qquad\text{and}\qquad \bigwedge_{s=1}^{k} \begin{cases} b_s \Rightarrow (w_i \Leftrightarrow x_i) & \text{if } i \le 2s - 1, \\ b_s \Rightarrow \neg w_i & \text{if } i > 2s - 1. \end{cases}$$
- **Formula $\Phi_m \in \mathcal{L}_2(V_m)$:** Define inductively from $r = k$ down to $0$:
  $$\Psi_k := A(x_1, \dots, x_m),$$
  $$\Psi_{s-1} := K_1\bigl(b_s \Rightarrow \neg K_2 \neg (a_s \land \Psi_s)\bigr) \qquad (s = k, k - 1, \dots, 1),$$
  $$\Phi_m := a_0 \Rightarrow \Psi_0.$$

*(Note:* For any $n > 2$, simply add empty observable sets $O_3 = \dots = O_n = \emptyset$; since $\Phi_m$ only mentions $K_1, K_2$, the truth value of $F_m \models \Phi_m$ is unchanged.)

### Characterization of States, Size, and Consistency

A subset $t \subseteq V_m$ is a state of $F_m$ (satisfies $\theta_m$) iff it is uniquely determined by choosing:
- integers $r \in \{0, \dots, k\}$ and $s \in \{1, \dots, k\}$ with $r \in \{s - 1, s\}$ (setting $a_r = 1$, $b_s = 1$, all other $a, b$ false), and
- an arbitrary assignment $x = (x_1, \dots, x_m) \in \{0, 1\}^m$,

which then uniquely forces:
$$z_i(t) = \begin{cases} x_i & i \le 2r, \\ 0 & i > 2r, \end{cases} \qquad w_i(t) = \begin{cases} x_i & i \le 2s - 1, \\ 0 & i > 2s - 1. \end{cases}$$
Write this unique state as $\sigma(r, s, x)$.

- **Consistency:** $\sigma(0, 1, 0^m)$ is a valid state (indeed, there are exactly $2k \cdot 2^m = m \cdot 2^m$ states), so $\{\theta_m\}$ is consistent.
- **Size and polynomial-time constructibility:** $|V_m| = 4m + 1$. Formula $\theta_m$ is a CNF with $O(m^2)$ clauses of length at most $k + 1 = O(m)$, so $|\theta_m| = O(m^2)$. Moreover, under the variable order $(a_0, \dots, a_k, b_1, \dots, b_k, x_1, z_1, w_1, \dots, x_m, z_m, w_m)$, the reduced OBDD of $\theta_m$ has size $O(m^2)$ (the $(a, b)$-prefix has $O(m)$ valid branches reaching $2k = m$ states $(r, s)$, and for each fixed $(r, s)$ the triples $(x_i, z_i, w_i)$ are mutually independent constraints of $O(1)$ nodes per $i$). Finally, $|\Phi_m| = O(m) + |A|$. Clearly $(F_m, \Phi_m)$ is computable in polynomial time (in fact deterministic logspace) from $\Upsilon$.

### Correctness Lemma

For each $r \in \{0, \dots, k\}$, let $Q_{> 2r}(x_1, \dots, x_{2r})$ abbreviate the closed-suffix truth value:
$$Q_{> 2r}(x_1, \dots, x_{2r}) \;\equiv\; \forall x_{2r+1}\, \exists x_{2r+2} \cdots \forall x_{m-1}\, \exists x_m \; A(x_1, \dots, x_{2r}, x_{2r+1}, \dots, x_m)$$
(for $r = k$, $Q_{> m}(x_1, \dots, x_m) \equiv A(x_1, \dots, x_m)$; for $r = 0$, $Q_{> 0}() \equiv \Upsilon$).

**Claim.** For every $r \in \{0, \dots, k\}$ and every state $t = \sigma(r, s, x)$ of $F_m$ (with $s \in \{r, r + 1\} \cap \{1, \dots, k\}$ and $x \in \{0, 1\}^m$):
$$(F_m, \sigma(r, s, x)) \models \Psi_r \iff Q_{> 2r}(x_1, \dots, x_{2r}).$$

*Proof.* By downward induction on $r = k, k - 1, \dots, 0$.

- **Base case ($r = k$):** $\Psi_k = A(x_1, \dots, x_m)$, so $(F_m, \sigma(k, k, x)) \models \Psi_k \iff A(x_1, \dots, x_m) \equiv Q_{> m}(x_1, \dots, x_m)$.
- **Inductive step ($r = s_0 - 1$ for some $s_0 \in \{1, \dots, k\}$):** Let $t = \sigma(s_0 - 1, s, x)$ be any state with $a_{s_0 - 1}(t) = 1$. Recall $\Psi_{s_0 - 1} = K_1(b_{s_0} \Rightarrow \neg K_2 \neg (a_{s_0} \land \Psi_{s_0}))$.
  - What is the $O_1$-equivalence class of $t$? A state $u = \sigma(r', s', x')$ satisfies $u \cap O_1 = t \cap O_1$ iff $r' = s_0 - 1$ and $z_i(u) = z_i(t)$ for all $i \in \{1, \dots, m\}$, which holds iff $x'_i = x_i$ for all $1 \le i \le 2s_0 - 2$ (and $x'_{2s_0 - 1}, \dots, x'_m \in \{0, 1\}$ are completely unconstrained, as is $s' \in \{s_0 - 1, s_0\} \cap \{1, \dots, k\}$).
  - Restricting to those $u$ satisfying $b_{s_0}(u) = 1$ selects precisely all states $u = \sigma(s_0 - 1, s_0, x')$ with $x'_i = x_i$ for $1 \le i \le 2s_0 - 2$ and arbitrary $(x'_{2s_0 - 1}, \dots, x'_m) \in \{0, 1\}^{m - 2s_0 + 2}$. (Note $s_0 \in \{s_0 - 1, s_0\}$ and $1 \le s_0 \le k$, so every such $x'$ yields a valid state!)
  - Fix any such $u = \sigma(s_0 - 1, s_0, x')$. What is the $O_2$-equivalence class of $u$? A state $v = \sigma(r'', s'', x'')$ satisfies $v \cap O_2 = u \cap O_2$ iff $s'' = s_0$ and $w_i(v) = w_i(u)$ for all $i \in \{1, \dots, m\}$, which holds iff $x''_i = x'_i$ for all $1 \le i \le 2s_0 - 1$ (and $x''_{2s_0}, \dots, x''_m \in \{0, 1\}$ and $r'' \in \{s_0 - 1, s_0\}$ are completely unconstrained).
  - Restricting to those $v$ satisfying $a_{s_0}(v) = 1$ selects precisely all states $v = \sigma(s_0, s_0, x'')$ with $x''_i = x'_i$ for $1 \le i \le 2s_0 - 1$ and arbitrary $(x''_{2s_0}, \dots, x''_m) \in \{0, 1\}^{m - 2s_0 + 1}$.
  - By the inductive hypothesis (applied at $r = s_0$), $(F_m, \sigma(s_0, s_0, x'')) \models \Psi_{s_0}$ iff $Q_{> 2s_0}(x''_1, \dots, x''_{2s_0})$. Since $x''_i = x'_i$ for $i \le 2s_0 - 1$ and $x''_{2s_0}, \dots, x''_m$ vary freely (with $Q_{> 2s_0}$ depending only on $x''_{1..2s_0}$), we obtain:
    $$(F_m, u) \models \neg K_2 \neg (a_{s_0} \land \Psi_{s_0}) \iff \exists x''_{2s_0} \in \{0, 1\},\; Q_{> 2s_0}(x'_1, \dots, x'_{2s_0 - 1}, x''_{2s_0}).$$
  - Now universally quantifying over all $(x'_{2s_0 - 1}, \dots, x'_m) \in \{0, 1\}^{m - 2s_0 + 2}$ (with $x'_i = x_i$ for $i \le 2s_0 - 2$; the right-hand side depends only on $x'_{2s_0 - 1}$), we obtain:
    $$(F_m, t) \models \Psi_{s_0 - 1} \iff \forall x'_{2s_0 - 1} \in \{0, 1\}\, \exists x''_{2s_0} \in \{0, 1\},\; Q_{> 2s_0}(x_1, \dots, x_{2s_0 - 2}, x'_{2s_0 - 1}, x''_{2s_0}) \iff Q_{> 2s_0 - 2}(x_1, \dots, x_{2s_0 - 2}).$$
This completes the induction. $\square$

Finally, check $F_m \models \Phi_m$: every state $t = \sigma(r, s, x)$ with $r \ge 1$ has $a_0(t) = 0$ and satisfies $a_0 \Rightarrow \Psi_0$ vacuously. Every state with $r = 0$ has the form $\sigma(0, 1, x)$ (and $\sigma(0, 1, 0^m)$ exists, so this set is nonempty); by the Claim at $r = 0$, $(F_m, \sigma(0, 1, x)) \models \Psi_0 \iff Q_{> 0}() \equiv \Upsilon$. Therefore:
$$F_m \models \Phi_m \iff \Upsilon \text{ is true.}$$

This establishes $\mathrm{PSPACE}$-hardness of realization for $\mathcal{L}_n$ (and hence $\mathcal{L}_n^C$ and $\mathcal{PAL}_n$) for every fixed $n \ge 2$ and for variable $n$. Together with Part 1, the realization problem for both $\mathcal{L}_n^C$ and $\mathcal{PAL}_n$ is $\mathrm{PSPACE}$-complete for every $n \ge 2$. $\blacksquare$

---

## Scope and Non-Claims

1. **Exact problem settled:** Settles the exact conjecture stated in Su, Sattar, Lv, and Zhang (*JAIR* **35**, 2009, Section 6, p. 703): the realization problem ($F \models \phi$ for a finite knowledge structure $F = (V, \Gamma, O_1, \dots, O_n)$) is $\mathrm{PSPACE}$-complete for both $\mathcal{L}_n^C$ and $\mathcal{PAL}_n$ (for all $n \ge 2$, and for $n$ given in the input).
2. **Single-agent boundary ($n = 1$):** Part 1 ($\mathrm{PSPACE}$ membership) holds for $n = 1$ as well; Part 2 requires $n \ge 2$. For $n = 1$ without announcements, $\mathcal{L}_1$ and $\mathcal{L}_1^C$ coincide with single-agent $S5$ (since $C_{\{1\}} \alpha \Leftrightarrow K_1 \alpha$ and $K_1$ reduces to a single quantifier block $\forall(V \setminus O_1)$), so $\mathcal{L}_1$- and $\mathcal{L}_1^C$-realization are $\mathrm{coNP}$-complete rather than $\mathrm{PSPACE}$-complete. We do not claim $\mathrm{PSPACE}$-completeness for $\mathcal{PAL}_1$ (only $\mathrm{PSPACE}$ membership).
3. **Beyond $\mathcal{PAL}_n$:** We do not address arbitrary public announcement logic ($\mathrm{APAL}$), action-model / ontic-change $\mathrm{DEL}$ with common knowledge, general non-$S5$ belief structures with common knowledge, satisfiability problems, or parameterized/tractable fragments (such as $\mathcal{L}_n^{+K}$ from Proposition 31).
4. **Input encoding of $\Gamma$:** Part 1 holds for any representation of $\Gamma$ admitting polynomial-space evaluation of $t \models \Gamma$ (sets of propositional formulas as in Definition 8, Boolean circuits, or OBDDs). Part 2 produces a single propositional CNF $\theta_m$ of size $O(m^2)$ that also has an $O(m^2)$-node OBDD, so hardness holds under all three representations simultaneously.
5. **Minor source discrepancies noted:**
   - In Remark 29 (p. 700), $\llbracket [\phi]\alpha \rrbracket_\theta$ omits the guard $\llbracket \phi \rrbracket_\theta \Rightarrow$; we strictly follow the semantic definition in §5.1–5.2 (p. 697).
   - For $\Delta = \emptyset$, we explicitly handle both reflexive-transitive closure (matching Lemma 10(4), p. 684) and irreflexive transitive closure.
   - In the printed proof of Proposition 30 (p. 701), placing $c \in O_1$ fails at $m = 3$ (verified numerically); Part 2 supplies a self-contained replacement reduction with verified correctness for all even $m \ge 2$.
