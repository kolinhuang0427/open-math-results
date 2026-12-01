# Proof: Sharpness of the Non-Mersenne Upper Bound on Full Clauses in Lean Clause-Sets

This document settles **Question `que:maxnumfullcl`** from Oliver Kullmann and Xishun Zhao, *Bounds for variables with few occurrences in conjunctive normal forms* (`arXiv:1408.0629v5`, Section 12.1, `L4127–4130`, and Section 15.1, `L4638`), proving that Corollary `cor:maxnumfullcl` (`L4124`) is sharp for **every** deficiency $k \in \mathbb{N}$:
$$\forall k \in \mathbb{N}, \qquad \nu\mathrm{fc}(\mathcal{LEAN}_{\delta=k}) = \mathrm{nM}(k).$$

---

## 1. Preliminaries & Exact Definitions (`arXiv:1408.0629v5`)

Following `arXiv:1408.0629v5` (`L2333–2367, L2537–2552, L3457–3459, L4085–4087`), let $\mathbb{N} = \{1, 2, \dots\}$ and $\mathrm{ld}(x) := \log_2(x)$, $\lfloor \mathrm{ld}(x) \rfloor := \lfloor \log_2(x) \rfloor$.
- A *clause* $C \subset \mathbb{Z} \setminus \{0\}$ is a finite clash-free set ($C \cap (-C) = \emptyset$), and a *clause-set* $F \in \mathrm{Cls}$ is a finite set of distinct clauses.
- $\mathrm{var}(F) = \{|x| : x \in C \in F\}$, $n(F) = |\mathrm{var}(F)|$, $c(F) = |F|$, and $\delta(F) = c(F) - n(F)$.
- $A(V) = \{C \in \mathrm{Cl} : \mathrm{var}(C) = V\}$ is the set of all $2^{|V|}$ full clauses over $V$, and $\mathrm{fc}(F) = |F \cap A(\mathrm{var}(F))|$ is the number of full clauses in $F$.
- A partial assignment $\varphi : U \to \{0,1\}$ (for finite $U \subset \mathbb{N}$) is an *autarky* for $F$ if every clause $C \in F$ touched by $\varphi$ ($\mathrm{var}(C) \cap U \ne \emptyset$) contains at least one literal satisfied by $\varphi$. An autarky is *trivial* if $U \cap \mathrm{var}(F) = \emptyset$. A clause-set $F$ is *lean* ($F \in \mathcal{LEAN}$) if it has no non-trivial autarky (`L2543`).
- By `Theorem thm:solveN` (`L3457–3459`), for all $k \in \mathbb{N}$:
  $$\mathrm{nM}(k) = k + \left\lfloor \mathrm{ld}\big(k + 1 + \lfloor \mathrm{ld}(k+1) \rfloor\big) \right\rfloor,$$
  and `Corollary cor:maxnumfullcl` (`L4124`) states $\nu\mathrm{fc}(\mathcal{LEAN}_{\delta=k}) \le \mathrm{nM}(k)$.

---

## 2. Main Theorem

**Theorem 1.** *For every $k \in \mathbb{N}$, there exists a lean clause-set $F_k \in \mathcal{LEAN}_{\delta=k}$ (with distinct clauses, no multiplicities) satisfying $\mathrm{fc}(F_k) = \mathrm{nM}(k)$. Combined with Corollary `cor:maxnumfullcl`, this yields*
$$\nu\mathrm{fc}(\mathcal{LEAN}_{\delta=k}) = \mathrm{nM}(k) \qquad \text{for all } k \in \mathbb{N}.$$

### Step 1: Exact Bracket Lemma for $\mathrm{nM}(k)$

Given $k \in \mathbb{N}$, define
$$s := \lfloor \mathrm{ld}(k + 1) \rfloor \ge 1, \qquad r := \lfloor \mathrm{ld}(k + 1 + s) \rfloor, \qquad n := r + 1.$$
By `Theorem thm:solveN`, $\mathrm{nM}(k) = k + r$. We claim that
$$2^{n-1} = 2^r \le \mathrm{nM}(k) \le 2^r \cdot 2 - 2 = 2^n - 2.$$

*Proof of Step 1.* Since $k \ge 1$, we have $s \ge 1$ and $2^s \le k + 1 \le 2^{s+1} - 1$. Furthermore, since $s \le 2^s - 1$ for all integers $s \ge 1$, we obtain
$$2^s < k + 1 + s \le (2^{s+1} - 1) + (2^s - 1) < 2^{s+2},$$
so $r = \lfloor \mathrm{ld}(k + 1 + s) \rfloor \in \{s, s + 1\}$.
- **Case 1 ($r = s$):** Then $k + 1 + s < 2^{s+1}$, so $\mathrm{nM}(k) = k + s \le 2^{s+1} - 2 = 2^n - 2$. Also $k + 1 \ge 2^s$ and $s \ge 1$ give $\mathrm{nM}(k) = k + s \ge 2^s = 2^r = 2^{n-1}$.
- **Case 2 ($r = s + 1$):** Then $k + 1 + s \ge 2^{s+1}$, so $\mathrm{nM}(k) = k + s + 1 \ge 2^{s+1} = 2^r = 2^{n-1}$. Also $k + 1 \le 2^{s+1} - 1$ and $s \le 2^{s+1} - 2$ (for all $s \ge 1$) give $\mathrm{nM}(k) = k + s + 1 \le (2^{s+1} - 1) + (2^{s+1} - 2) = 2^{s+2} - 3 < 2^n - 2$.

Thus in both cases $2^{n-1} \le \mathrm{nM}(k) \le 2^n - 2$ and $n = r + 1 \ge 2$. $\square$

### Step 2: Explicit Construction of $F_k$

Let $V := \{1, \dots, n\}$ and $t := \mathrm{nM}(k) - 2^{n-1}$. By Step 1, $0 \le t \le 2^{n-1} - 2$. Fix any subset $S_k \subseteq \big\{\{1\} \cup C : C \in A(\{2, \dots, n\})\big\}$ with $|S_k| = t$ (for instance, the lexicographically first $t$ such full clauses). Define:
$$F_k := \big\{\{1\}\big\} \;\cup\; \big\{\{-1\} \cup C : C \in A(\{2, \dots, n\})\big\} \;\cup\; S_k.$$

### Step 3: Verification of Size, Deficiency, Full-Clause Count, and Leanness

1. **Distinctness, variables, size, and deficiency:**
   Because $n \ge 2$, the unit clause $\{1\}$ has length $1 < n$, whereas every clause in $\{-1\} \times A(\{2, \dots, n\})$ and $S_k$ belongs to $A(V)$ and has length $n$. Moreover, clauses in $\{-1\} \times A(\{2, \dots, n\})$ contain $-1$ while clauses in $S_k$ contain $+1$, so all three parts of $F_k$ are pairwise disjoint and contain pairwise distinct clauses. Hence
   $$c(F_k) = 1 + 2^{n-1} + t = 1 + \mathrm{nM}(k) = 1 + k + r = (r + 1) + k = n + k.$$
   Since $2^{n-1} \ge 2$ full clauses over $V$ lie in $F_k$, we have $\mathrm{var}(F_k) = V$, $n(F_k) = n$, and therefore
   $$\delta(F_k) = c(F_k) - n(F_k) = (n + k) - n = k.$$

2. **Full-clause count:**
   Every clause of $F_k$ except $\{1\}$ belongs to $A(V)$ and $\{1\}$ is not full (as $n \ge 2$), so
   $$\mathrm{fc}(F_k) = 2^{n-1} + t = \mathrm{nM}(k).$$

3. **Leanness ($F_k \in \mathcal{LEAN}_{\delta=k}$):**
   We give a direct 4-line proof (and note the immediate deduction from `arXiv:1408.0629v5` itself).
   Suppose $\varphi : U \to \{0, 1\}$ is an autarky for $F_k$ with $\emptyset \ne U \subseteq V$:
   - If $1 \in U$ and $\varphi(1) = 0$, then $\varphi$ touches and falsifies the unit clause $\{1\} \in F_k$, contradicting that $\varphi$ is an autarky.
   - Otherwise ($1 \notin U$ or $\varphi(1) = 1$), extend $\varphi$ to a total assignment $\psi : V \to \{0, 1\}$ with $\psi(1) = 1$, and let
     $$C_\psi := \{-1\} \cup \big\{ -v : v \in \{2,\dots,n\},\ \psi(v) = 1 \big\} \cup \big\{ v : v \in \{2,\dots,n\},\ \psi(v) = 0 \big\} \in \{-1\} \times A(\{2,\dots,n\}) \subseteq F_k.$$
     Since $\mathrm{var}(C_\psi) = V$ and $U \ne \emptyset$, $\varphi$ touches $C_\psi$; yet $\psi$ extends $\varphi$ and falsifies every literal of $C_\psi$, so $\varphi$ satisfies no literal of $C_\psi$. Again $\varphi$ is not an autarky.
   Thus $F_k$ admits no non-trivial autarky, i.e., $F_k \in \mathcal{LEAN}_{\delta=k}$.

   *(Alternative proof citing `arXiv:1408.0629v5`:)* $F_k^{(0)} := \{\{1\}\} \cup \{\{-1\} \cup C : C \in A(\{2,\dots,n\})\}$ is the full singular unit-extension (`Definition def:extucl`, `L2971`) of $A(\{2,\dots,n\}) \in \mathcal{MU} \subset \mathcal{LEAN}$ by $\{1\}$, hence $F_k^{(0)} \in \mathcal{LEAN}$ by `Lemma lem:fullsingue`, Part `6` (`L2992`). Since $\mathrm{var}(S_k) \subseteq V = \mathrm{var}(F_k^{(0)})$, `Example exp:LEAN`, Part `3` (`L2549`) immediately yields $F_k = F_k^{(0)} \cup S_k \in \mathcal{LEAN}$. $\quad \blacksquare$

---

## 3. Concrete First Test-Case ($k = 3$) and Comparison with $\mathcal{MU}_{\delta=k}$

- At $k = 3$ (`L4130`): $\mathrm{nM}(3) = 5$, $r = 2$, $n = 3$, $t = 1$, yielding
  $$F_3 = \big\{\{1\},\ \{-1,-2,-3\},\ \{-1,-2,3\},\ \{-1,2,-3\},\ \{-1,2,3\},\ \{1,-2,-3\}\big\} \in \mathcal{LEAN}_{\delta=3}$$
  with $n(F_3) = 3$, $c(F_3) = 6$, $\delta(F_3) = 3$, and $\mathrm{fc}(F_3) = 5 = \mathrm{nM}(3) > 4 = \mathrm{FCM}(3)$.
- Notice why $\nu\mathrm{fc}(\mathcal{LEAN}_{\delta=k}) = \mathrm{nM}(k)$ can strictly exceed $\mathrm{FCM}(k) = \nu\mathrm{fc}(\mathcal{MU}_{\delta=k})$ (for example at $k = 3, 6, 7, 8, 10, 13, 14$): whenever $t = \mathrm{nM}(k) - 2^{n-1} \ge 1$, the $t$ full clauses in $S_k$ are redundant for unsatisfiability (so $F_k \in \mathcal{LEAN} \setminus \mathcal{MU}$), yet they do not create any autarky because $F_k^{(0)} \subseteq F_k$ is already lean on all variables $V$.
