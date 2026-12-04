# Proof: $\mathbf{PC}_k \nrightarrow \mathbf{UC}_k$ for All $k \in \mathbb{N}_0$ (`arXiv:1310.5746v2`, `Conjecture \ref{con:pcuc}`)

**Verdict:** **TRUE.** We prove $\Propc_k \nosim \Urefc_k$ for every $k \in \NNZ$. For $k = 0$, the single-clause family $F_n := \{\{v_1, \dots, v_n\}\}$ belongs to $\Urefc_0$ while admitting no equivalent clause-set in $\Propc_0$ at all. For every $k \ge 1$, guarding the doped $\Smusati{\delta=1}$ family $F_h := \doping(\smuo(T_h)) \in \Urefc_k$ ($T_h \in \exhst{k}{h}$) of `Theorem \ref{thm:separation}` (`arXiv:1310.5746v2` `L2874–2882`) with a single fresh literal $\neg x$, namely $\Psi_h := \{C \cup \{\neg x\} : C \in F_h\}$ (plus unit-clause padding to $n$ variables), yields a polynomial-time computable sequence in $\Urefc_k$ whose any equivalent representation in $\Propc_k$ restricts via $\langle x \mapsto 1 \rangle$ to an equivalent representation of $F_h$ in $\Urefc_{k-1} \subseteq \Wrefc_{k-1}$, forcing exponential size $\Omega(2^h / \sqrt{h}) = 2^{\Omega(n^{1/k})}$.

---

## 1. Preliminaries & Soundness of $\rk_k$

Following `arXiv:1310.5746v2` `§2.1` (`L1923–1933`) and `§3` (`L2015–2058`):

- A clause $C \in \Cl$ is a finite complement-free set of literals ($C \cap \ol{C} = \es$); a clause-set $F \in \Cls$ is a finite set of clauses. Two clause-sets $F, F'$ are equivalent ($F \equiv F'$) iff $\primec_0(F) = \primec_0(F')$ (equivalently, every total assignment on $\var(F) \cup \var(F')$ satisfies $F$ iff it satisfies $F'$).
- For $F \in \Cls$, $\rk_0(F) := \{\bot\}$ if $\bot \in F$ else $F$. For $k \ge 1$, $\rk_k(F)$ repeatedly selects any literal $y \in \lit(F)$ satisfying $\bot \in \rk_{k-1}(\langle y \mapsto 0 \rangle * F)$ and replaces $F \leftarrow \langle y \mapsto 1 \rangle * F$, stopping immediately with $\{\bot\}$ if $\bot \in F$ and returning the fixpoint otherwise (`[Ku99b,Ku00g]`).
- By `Lemma \ref{lem:charachd}` (`L2015–2017`) and `Definition \ref{def:UC}` (`L2021–2023`), $F \in \Urefc_k$ iff $\rk_k(\vp * F) = \{\bot\}$ for all $\vp \in \Pass$ with $\vp * F \in \Usat$.
- By `Definition \ref{def:phardness}` Remark 4 (`L2057`), $F \in \Propc_k$ iff for all $\vp \in \Pass$ the clause-set $F' := \rk_k(\vp * F)$ has no forced literal $y \in \lit(F')$ (where $y$ is forced for $F'$ iff $\langle y \mapsto 0 \rangle * F' \in \Usat$). By Remark 3 (`L2056`), $\Propc_k$ is closed under partial assignments: if $F \in \Propc_k$ and $\psi \in \Pass$, then $\psi * F \in \Propc_k$.

**Lemma 0 (Soundness of $\rk_k$ on $\Sat$).** *For every $k \in \NNZ$ and every $F \in \Sat$, we have $\rk_k(F) \in \Sat$ (in particular, $\bot \notin \rk_k(F)$).*

*Proof.* By induction on $k \ge 0$. For $k = 0$, $F \in \Sat$ implies $\bot \notin F$, so $\rk_0(F) = F \in \Sat$. For $k \ge 1$, let $F \in \Sat$ and suppose one reduction step selects $y \in \lit(F)$ with $\bot \in \rk_{k-1}(\langle y \mapsto 0 \rangle * F)$. By the induction hypothesis (contrapositive), $\langle y \mapsto 0 \rangle * F \in \Usat$. Since $F \in \Sat$, every satisfying assignment of $F$ extends to set $y \mapsto 1$, so $\langle y \mapsto 1 \rangle * F \in \Sat$. Repeating finitely many times preserves satisfiability, hence $\rk_k(F) \in \Sat$ and $\bot \notin \rk_k(F)$. $\square$

---

## 2. Case $k = 0$: Proof of $\Propc_0 \nosim \Urefc_0$

For every $n \in \NN$, define the single-clause clause-set
$$F_n := \bigl\{\{v_1, \dots, v_n\}\bigr\} \in \Cls.$$

1. **Size and computability:** $n(F_n) = n$, $c(F_n) = 1$, $\ell(F_n) = n$, and $F_n$ is constructed in $O(n)$ time.
2. **Membership in $\Urefc_0$:** For any $\vp \in \Pass$, $\vp * F_n \in \Usat$ holds iff $\vp(v_i) = 0$ for all $1 \le i \le n$, in which case $\vp * F_n = \{\bot\}$ and $\rk_0(\vp * F_n) = \{\bot\}$. Thus $\hardness(F_n) = 0$ and $F_n \in \Urefc_0$.
3. **Non-representability in $\Propc_0$:** Let $F'_n \in \Cls$ be any clause-set equivalent to $F_n$ (for any $n \in \NN$). Consider the partial assignment $\vp := \langle v_2 \mapsto 0, \dots, v_n \mapsto 0 \rangle$ ($\vp = \es$ if $n = 1$). Then $\vp * F'_n \equiv \vp * F_n = \{\{v_1\}\}$. In particular, $\vp * F'_n \in \Sat \setminus \{\top\}$, so $\bot \notin \vp * F'_n$ and $\rk_0(\vp * F'_n) = \vp * F'_n$. Furthermore, $v_1 \in \lit(\vp * F'_n)$: if $v_1 \notin \lit(\vp * F'_n)$, then changing $v_1$ between $0$ and $1$ could not change satisfaction of $\vp * F'_n$, contradicting $\vp * F'_n \equiv \{\{v_1\}\}$ (where $v_1 = 1$ satisfies and $v_1 = 0$ falsifies). Since $\langle v_1 \mapsto 0 \rangle * (\vp * F'_n) \equiv \{\bot\} \in \Usat$, $v_1$ is a forced literal in $\lit(\rk_0(\vp * F'_n))$. By `Definition \ref{def:phardness}` Remark 4, $F'_n \notin \Propc_0$.

Hence no equivalent sequence $(F'_n)_{n \in \NN}$ in $\Propc_0$ exists at all, proving $\Propc_0 \nosim \Urefc_0$. $\square$

---

## 3. Case $k \ge 1$: Proof of $\Propc_k \nosim \Urefc_k$

Fix $k \in \NN$ ($k \ge 1$). For every $h \ge k$, let $T_h \in \exhst{k}{h}$ be the extremal full binary tree of Horton–Strahler number $k$ and height $h$ (`Definition \ref{def:exstrahltree}` `L2692–2705`, taking left child = leaf at every node for $k = 1$, and $\ve = 0$ at every recursive branch for $k \ge 2$), and let
$$F_h := \doping(\smuo(T_h))$$
be the doped clause-set from `Theorem \ref{thm:separation}` (`L2874–2882`, instantiated at parameter $k-1$). By `Lemma \ref{lem:sizeex}` (`L2759–2767`) and `Theorem \ref{thm:separation}` (`L2877–2881`):
- $n(F_h) = 2\alpha(k,h) - 1 = \Theta(h^k)$, $c(F_h) = \alpha(k,h) = \Theta(h^k)$, $\ell(F_h) \le (h+1)\alpha(k,h) = O(h^{k+1})$ (since $\ell(\smuo(T_h)) \le h\alpha(k,h)$ and doping adds one literal per clause; `main.tex L2764` omits the $+1$ doping literal, which makes $h\alpha(k,h)$ tight only before doping at $h = k$), where $\alpha(k,h) = \sum_{i=0}^k \binom{h}{i}$.
- $F_h \in \Urefc_k$.
- Every equivalent clause-set $F'_h \equiv F_h$ with $F'_h \in \Wrefc_{k-1}$ satisfies $c(F'_h) = \Omega(2^h / \sqrt{h})$.

Choose a fresh guard variable $x \notin \var(F_h)$ and define the guarded clause-set
$$\Psi_h := \bigl\{ C \cup \{\neg x\} : C \in F_h \bigr\} \in \Cls.$$
Note that $C \cup \{\neg x\}$ is complement-free because $x \notin \var(F_h)$, so $\Psi_h \in \Cls$ with $n(\Psi_h) = n(F_h) + 1 = 2\alpha(k,h)$, $c(\Psi_h) = c(F_h) = \alpha(k,h)$, and $\ell(\Psi_h) = \ell(F_h) + c(F_h) = O(h^{k+1})$.

### Lemma 1 ($\Psi_h \in \Urefc_k$)
*For every $h \ge k$, we have $\Psi_h \in \Urefc_k$.*

*Proof.* Let $\vp \in \Pass$ be any partial assignment such that $\vp * \Psi_h \in \Usat$. Since $\langle x \mapsto 0 \rangle$ satisfies every clause $C \cup \{\neg x\} \in \Psi_h$, we cannot have $\vp(x) = 0$; nor can $x \notin \var(\vp)$, since then $\vp \cup \langle x \mapsto 0 \rangle$ would satisfy $\Psi_h$. Hence $\vp(x) = 1$, so writing $\vp' := \vp|_{\var(\vp) \setminus \{x\}}$, we have $\vp * \Psi_h = \vp' * F_h \in \Usat$. Since $F_h \in \Urefc_k$, `Lemma \ref{lem:charachd}` gives $\rk_k(\vp * \Psi_h) = \rk_k(\vp' * F_h) = \{\bot\}$. Thus $\Psi_h \in \Urefc_k$. $\square$

### Lemma 2 (Guard-Literal Invariance)
*Let $\Psi'_h \in \Cls$ be any clause-set equivalent to $\Psi_h$ (possibly mentioning arbitrary extra variables outside $\var(\Psi_h)$). Then every clause $C \in \Psi'_h$ contains the literal $\neg x$.*

*Proof.* Suppose for contradiction that some clause $C \in \Psi'_h$ does not contain $\neg x$. Since $C$ is complement-free (`L1923`), $C \setminus \{x\}$ contains neither $x$ nor $\neg x$, so
$$\sigma := \langle x \mapsto 0 \rangle \cup \langle y \mapsto 0 : y \in C \setminus \{x\} \rangle$$
is a well-defined partial assignment in $\Pass$ (and setting $x \mapsto 0$ also falsifies $x$ if $x \in C$). Extending $\sigma$ arbitrarily to all remaining variables of $\var(\Psi_h) \cup \var(\Psi'_h)$ produces a total assignment that falsifies $C$ (hence falsifies $\Psi'_h$) while setting $x \mapsto 0$ satisfies every clause of $\Psi_h$. This contradicts $\Psi'_h \equiv \Psi_h$. $\square$

### Lemma 3 (Hardness Compression $\Propc_k \to \Urefc_{k-1}$)
*Let $\Psi'_h \in \Propc_k$ be any clause-set equivalent to $\Psi_h$, and define $F'_h := \langle x \mapsto 1 \rangle * \Psi'_h$. Then $F'_h \equiv F_h$, $c(F'_h) \le c(\Psi'_h)$, and $F'_h \in \Urefc_{k-1} \subseteq \Wrefc_{k-1}$.*

*Proof.* Equivalence $F'_h \equiv \langle x \mapsto 1 \rangle * \Psi_h = F_h$ holds because $\Psi'_h \equiv \Psi_h$ have identical satisfying assignments, and restricting both to $x = 1$ preserves equivalence; $c(F'_h) \le c(\Psi'_h)$ holds because partial assignment never increases clause count.

To prove $F'_h \in \Urefc_{k-1}$, consider any $\vp \in \Pass$ such that $\vp * F'_h \in \Usat$. Let $\vp' := \vp|_{\var(F'_h)}$ (restricting $\vp$ to $\var(F'_h)$ leaves $\vp' * F'_h = \vp * F'_h \in \Usat$, and ensures $x \notin \var(\vp')$ since $x \notin \var(F'_h)$). Set
$$G := \vp' * \Psi'_h.$$
By Lemma 2, every clause of $\Psi'_h$ contains $\neg x$; since $x \notin \var(\vp')$, every clause of $G$ also contains $\neg x$. Observe:
1. $G \neq \top$ and $\bot \notin G$: if $G = \top$, then $\vp * F'_h = \langle x \mapsto 1 \rangle * G = \top \in \Sat$, contradiction; and every clause of $G$ contains $\neg x$, so $\bot \notin G$. Hence $\neg x \in \lit(G)$.
2. $G \in \Sat$ (since $\langle x \mapsto 0 \rangle * G = \top$), and $\neg x$ is forced for $G$ because $\langle \neg x \mapsto 0 \rangle * G = \langle x \mapsto 1 \rangle * G = \vp * F'_h \in \Usat$.
3. **Key claim:** *If $H \in \Cls$ has $\neg x \in C$ for every $C \in H$, then no literal $y \in \lit(H)$ with $y \neq \neg x$ satisfies $\bot \in \rk_{k-1}(\langle y \mapsto 0 \rangle * H)$.*
   Indeed, if $y = x$, then $\langle x \mapsto 0 \rangle * H = \top$, and $\rk_{k-1}(\top) = \top$. If $\var(y) \neq x$, then $\neg x$ remains in every clause of $\langle y \mapsto 0 \rangle * H$, so $\langle x \mapsto 0 \rangle$ satisfies $\langle y \mapsto 0 \rangle * H$, i.e., $\langle y \mapsto 0 \rangle * H \in \Sat$; by Lemma 0, $\bot \notin \rk_{k-1}(\langle y \mapsto 0 \rangle * H)$.

Now evaluate $\rk_k(G)$ starting from $H = G$. By (3), no literal $y \in \lit(G) \setminus \{\neg x\}$ can be triggered at the first step. If $\neg x$ also failed to trigger at $H = G$, then no reduction step of $\rk_k$ could ever fire, so we would have $\rk_k(G) = G$. Yet $\Psi'_h \in \Propc_k$ implies $\rk_k(G) = \rk_k(\vp' * \Psi'_h)$ has no forced literal in $\lit(\rk_k(G))$ (`Definition \ref{def:phardness}` Remark 4, `L2057`), contradicting (1)–(2) ($\neg x \in \lit(G)$ is forced for $G$).

Therefore $\rk_k(G)$ must trigger on $y = \neg x$ at $H = G$, which by the definition of $\rk_k$ means
$$\bot \in \rk_{k-1}(\langle \neg x \mapsto 0 \rangle * G) = \rk_{k-1}(\langle x \mapsto 1 \rangle * (\vp' * \Psi'_h)) = \rk_{k-1}(\vp' * F'_h) = \rk_{k-1}(\vp * F'_h).$$
By definition of $\rk_{k-1}$ (`L2015–2017` and $\rk_0$), any clause-set containing $\bot$ reduces immediately to $\{\bot\}$, so $\rk_{k-1}(\vp * F'_h) = \{\bot\}$. Since $\vp$ was arbitrary with $\vp * F'_h \in \Usat$, `Lemma \ref{lem:charachd}` gives $F'_h \in \Urefc_{k-1} \subseteq \Wrefc_{k-1}$. $\square$

### Exact Variable-Count Padding and Completion of Case $k \ge 1$

To satisfy the exact indexing $n(\widehat{\Psi}_n) = n$ of `Definition \ref{def:nosim}` (`L1831`, cf. footnote 1):
- For $1 \le n < 2\alpha(k,k) = 2^{k+1}$, set $\widehat{\Psi}_n := \{\{v_1, \dots, v_n\}\} \in \Urefc_0 \subseteq \Urefc_k$.
- For $n \ge 2\alpha(k,k)$, let $h \ge k$ be the largest integer such that $n(\Psi_h) = 2\alpha(k,h) \le n$, set $r := n - n(\Psi_h) \ge 0$, pick $r$ fresh variables $u_1, \dots, u_r \notin \var(\Psi_h)$, and define
  $$\widehat{\Psi}_n := \Psi_h \cup \bigl\{\{u_1\}, \dots, \{u_r\}\bigr\}.$$

Let us check all conditions of `Definition \ref{def:nosim}`:

1. **Exact variable count & polytime computability:** $n(\widehat{\Psi}_n) = n(\Psi_h) + r = n$. Since $\alpha(k,h) = \sum_{i=0}^k \binom{h}{i} = \Theta(h^k)$ is strictly increasing in $h \ge k$, we have $h = \Theta(n^{1/k})$. Generating $T_h \in \exhst{k}{h}$ recursively takes $O(\alpha(k,h)) = O(n)$ time; extracting $\smuo(T_h)$, doping, adding $\neg x$, and appending $r \le n$ unit clauses runs in $O(\ell(\Psi_h) + r) = O(h^{k+1} + n) = O(n^{1+1/k}) \le n^{O(1)}$ time.
2. **Membership $\widehat{\Psi}_n \in \Urefc_k$:** Consider any $\vp \in \Pass$ with $\vp * \widehat{\Psi}_n \in \Usat$. If $\vp(u_i) = 0$ for some $i$, then $\bot \in \vp * \widehat{\Psi}_n$ so $\rk_k(\vp * \widehat{\Psi}_n) = \{\bot\}$. Otherwise, unit-clause propagation ($\rk_1$, valid since $k \ge 1$) assigns $u_i \mapsto 1$ for every unassigned $u_i$ because $\bot \in \rk_0(\langle u_i \mapsto 0 \rangle * \{u_i\})$, reducing $\vp * \widehat{\Psi}_n$ to $\vp' * \Psi_h \in \Usat$ where $\vp' := \vp|_{\var(\Psi_h)}$. By Lemma 1, $\rk_k(\vp' * \Psi_h) = \{\bot\}$; by confluency/monotonicity of $\rk_k$ (`[Ku99b]`; or directly because setting $u_i \mapsto 1$ removes $\{u_i\}$ and cannot hurt subsequent reductions), $\rk_k(\vp * \widehat{\Psi}_n) = \{\bot\}$. Thus $\widehat{\Psi}_n \in \Urefc_k$.
3. **Exponential lower bound in $\Propc_k$:** Suppose $(\widehat{\Psi}'_n)_{n \in \NN}$ is any sequence in $\Propc_k$ equivalent to $(\widehat{\Psi}_n)_{n \in \NN}$. For every $n \ge 2\alpha(k,k)$ (with corresponding maximal $h \ge k$ and $r = n - 2\alpha(k,h)$), set $\vp_u := \langle u_1 \mapsto 1, \dots, u_r \mapsto 1 \rangle$ and define $\Psi'_h := \vp_u * \widehat{\Psi}'_n$. By `Definition \ref{def:phardness}` Remark 3 (`L2056`), $\Psi'_h \in \Propc_k$; and $\Psi'_h \equiv \vp_u * \widehat{\Psi}_n = \Psi_h$ with $c(\Psi'_h) \le c(\widehat{\Psi}'_n)$. Applying Lemma 3 yields $F'_h := \langle x \mapsto 1 \rangle * \Psi'_h \in \Urefc_{k-1} \subseteq \Wrefc_{k-1}$ equivalent to $F_h$ with $c(F'_h) \le c(\Psi'_h)$. By `Theorem \ref{thm:separation}` (`L2880`),
   $$\ell(\widehat{\Psi}'_n) \ge c(\widehat{\Psi}'_n) \ge c(\Psi'_h) \ge c(F'_h) = \Omega\!\left(\frac{2^h}{\sqrt{h}}\right) = 2^{\Omega(n^{1/k})},$$
   which is superpolynomial in $n$. Therefore $\ell(\widehat{\Psi}'_n) \neq n^{O(1)}$, proving $\Propc_k \nosim \Urefc_k$ for all $k \ge 1$.

Combining Section 2 ($k=0$) and Section 3 ($k \ge 1$), $\Propc_k \nosim \Urefc_k$ holds for all $k \in \NNZ$, settling `Conjecture \ref{con:pcuc}` (`arXiv:1310.5746v2`) affirmatively. $\square$

---

## 4. Computational Verification Summary

[`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-pc-not-uck/verify.py) independently verifies via exact integer/set SAT propagation (no floats, no division, no PRNG):

1. **Suite 0:** Exact reference $\rk_k$, $\hardness$, $\phardness$ engine (tested order-independent across variable/literal reversals), Remark 4 equivalence, Lemma 0 soundness on $\Sat$, and Case $k=0$ ($F_n = \{\{v_1,\dots,v_n\}\}$ for $n \in \{1..4\}$ plus exhaustive proof that all $2$–$3$-variable equivalent clause-sets fall outside $\Propc_0$).
2. **Suite 1:** Exact construction of $T_{k,h} \in \exhst{k}{h}$, $\smuo(T_{k,h})$, $F_{k,h} = \doping(\smuo(T_{k,h}))$, guarded $\Psi_{k,h}$, and padded $\widehat{\Psi}_n$: checks all combinatorial counts (`alpha(k,h)`, `n`, `c`, `ell`) for $1 \le k \le 5, k \le h \le 10$, and exact $(\hardness, \phardness)$ values on $F_{1,1}/\Psi_{1,1}$ (+ unit-padded $n=4,5,6$), $F_{1,2}/\Psi_{1,2}$, $F_{1,3}/\Psi_{1,3}$, and $F_{2,2}/\Psi_{2,2}$ (where $F_{2,2}$ has $(\hardness, \phardness) = (2,2)$ while $\Psi_{2,2}$ jumps to $(2,3)$, directly witnessing $\Urefc_2 \setminus \Propc_2$).
3. **Suite 2:** Direct verification of Lemma 2 and Lemma 3 on adversarial equivalent CNFs (including extra prime implicates and redundant tautology-like dummy variable clauses) for $(k,h) = (1,2)$ and $(2,2)$, plus exact prime-implicate count $|\primec_0(\Psi_{1,h})| = |\primec_0(F_{1,h})| = 2^{h+1}-1$ ($h=1..4$), witnessing why any equivalent $\Propc_1$ CNF must reduce under $\langle x \mapsto 1 \rangle$ to an exponential-size $\Urefc_0$ ($\text{PI}$) representation.
4. **Suite 3:** AST purity self-audit (`0` floats, `0` `/`, `0` `//`, `0` `float()`, `0` `random`).
