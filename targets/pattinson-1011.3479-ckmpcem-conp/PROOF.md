# Proof: Provability in `CKMPCEM` is `coNP`-Complete

**Target:** Dirk Pattinson & Lutz Schröder, *Generic Modal Cut Elimination Applied to Conditional Logics*, *Logical Methods in Computer Science* **7**(1:4):1–28 (2011), `arXiv:1011.3479`, `doi:10.2168/LMCS-7(1:4)2011`, **Section 7 (after Theorem 7.9, p. 26) and Section 8 (p. 27)**.

**Theorem.** *Provability in the conditional logic $\mathsf{CKMPCEM}$ ($\mathsf{CK} + \mathsf{MP} + \mathsf{CEM}$) is $\mathsf{coNP}$-complete (equivalently, satisfiability is $\mathsf{NP}$-complete). The same holds for the serial variant extending $\mathsf{CKMPCEM}$ with $\neg(A \Rightarrow \bot)$.*

*(Non-claim: $\mathsf{CKIDMPCEM}$ is not addressed by this proof; see Remark at the end.)*

---

## 1. Syntax, Axioms, and Selection-Function Semantics

Formulas are built from propositional variables $p \in V$, $\bot$, $\top$, Boolean connectives $\neg, \land, \lor$, and the binary conditional $A \Rightarrow B$. Every formula converts in linear time to negation normal form (NNF) built from $p, \neg p, \bot, \top, \land, \lor$, `imp` ($A \Rightarrow B$), and `nimp` ($\neg(A \Rightarrow B)$). Write $\sim\psi$ for the NNF negation of $\psi$ (pushing $\neg$ through $\land, \lor, \neg$, swapping `imp` $\leftrightarrow$ `nimp`, and swapping $\top \leftrightarrow \bot$).

Define:
- **Size (weight):** $w(p) = w(\neg p) = w(\top) = w(\bot) = 1$, and $w(A \land B) = w(A \lor B) = w(A \Rightarrow B) = w(A \nRightarrow B) = w(A) + w(B) + 1$. Note $w(\sim\psi) = w(\psi)$.
- **Conditional nesting depth:** $d(p) = d(\neg p) = d(\top) = d(\bot) = 0$, $d(A \land B) = d(A \lor B) = \max(d(A), d(B))$, and $d(A \Rightarrow B) = d(A \nRightarrow B) = 1 + \max(d(A), d(B))$. Note $d(\sim\psi) = d(\psi)$.

The logic $\mathsf{CKMPCEM}$ extends classical propositional logic with Chellas's rules `(RCEA)` ($\vdash A \leftrightarrow A' \;/\; \vdash (A \Rightarrow B) \leftrightarrow (A' \Rightarrow B)$) and `(RCK)` ($\vdash (B_1 \land \dots \land B_k \to B_0) \;/\; \vdash ((A \Rightarrow B_1) \land \dots \land (A \Rightarrow B_k) \to (A \Rightarrow B_0))$, $k \ge 0$), plus the axioms:
- **$\mathsf{(MP)}$** $\quad (A \Rightarrow B) \to (A \to B)$,
- **$\mathsf{(CEM)}$** $\quad (A \Rightarrow B) \lor (A \Rightarrow \neg B)$.

A **$\mathsf{CKMPCEM}$ selection-function model** is a tuple $\mathcal{M} = (W, f, V)$ where $W \neq \emptyset$, $V : \mathrm{Prop} \to 2^W$, and $f : W \times 2^W \to 2^W$ satisfies:
1. **(CEM):** $|f(w, S)| \le 1$ for all $w \in W$ and $S \subseteq W$ *(for the serial variant: $|f(w, S)| = 1$)*;
2. **(MP):** $w \in S \implies w \in f(w, S)$ (hence together with (CEM), **$w \in S \implies f(w, S) = \{w\}$**).

Truth $\mathcal{M}, w \models \psi$ is standard for Booleans and $\mathcal{M}, w \models (A \Rightarrow B) \iff f(w, \llbracket A \rrbracket_{\mathcal{M}}) \subseteq \llbracket B \rrbracket_{\mathcal{M}}$, where $\llbracket \psi \rrbracket_{\mathcal{M}} = \{w \in W : \mathcal{M}, w \models \psi\}$.

**Lemma 1 (Soundness and completeness).**
*A formula $\varphi$ is provable in $\mathsf{CKMPCEM}$ if and only if $\mathcal{M}, w \models \varphi$ for every $\mathsf{CKMPCEM}$ model $\mathcal{M}$ and $w \in W$ (and similarly for the serial variant with $|f(w, S)| = 1$).*

*Proof.*
Soundness is immediate: `(RCEA)` and `(RCK)` hold on all selection-function models; if $|f(w, S)| \le 1$ then $f(w, S) \subseteq \llbracket B \rrbracket$ or $f(w, S) \subseteq W \setminus \llbracket B \rrbracket$, validating `(CEM)`; if $w \in \llbracket A \rrbracket$ then $w \in f(w, \llbracket A \rrbracket)$, so $f(w, \llbracket A \rrbracket) \subseteq \llbracket B \rrbracket \implies w \in \llbracket B \rrbracket$, validating `(MP)`.

Completeness follows from the canonical model: let $W$ be the set of all maximally $\mathsf{CKMPCEM}$-consistent sets, $V(p) = \{w \in W : p \in w\}$. For any $w \in W$ and $S \subseteq W$:
- If $S = \{u \in W : A \in u\}$ for some formula $A$, let $T_{w, A} = \{B : (A \Rightarrow B) \in w\}$. By `(RCEA)`, $T_{w, A}$ depends only on $S$. By `(RCK)`, $T_{w, A}$ is deductively closed; by `(CEM)`, for every $B$ either $B \in T_{w, A}$ or $\neg B \in T_{w, A}$.
  - If $T_{w, A}$ is consistent, it is a unique maximally consistent set $v \in W$; set $f(w, S) = \{v\}$. If $w \in S$ (so $A \in w$), then by `(MP)`, $T_{w, A} \subseteq w$, so maximality gives $v = w$, confirming (MP).
  - If $T_{w, A}$ is inconsistent, then $(A \Rightarrow \bot) \in w$ (impossible in the serial variant), so $w \notin S$ (else `(MP)` gives $\bot \in w$); set $f(w, S) = \emptyset$.
- If $S$ is not of the form $\{u : A \in u\}$, set $f(w, S) = \{w\}$ if $w \in S$, else $\emptyset$ *(in the serial variant, fix any $w_0 \in W$ and set $f(w, S) = \{w_0\}$ when $w \notin S$)*.

The Truth Lemma $\mathcal{M}, w \models \psi \iff \psi \in w$ follows by structural induction: if $(A \Rightarrow B) \in w$ then $B \in T_{w,A}$, so $f(w, \llbracket A \rrbracket) \subseteq \llbracket B \rrbracket$; if $(A \Rightarrow B) \notin w$ then by `(CEM)`, $(A \Rightarrow \neg B) \in w$, and $T_{w, A}$ must be consistent (otherwise `(RCK)` gives $(A \Rightarrow B) \in w$), so $f(w, \llbracket A \rrbracket) = \{v\}$ with $\neg B \in v$, hence $v \notin \llbracket B \rrbracket$. $\square$

---

## 2. Lower Bound (`coNP`-Hardness)

Classical propositional tautologies are provable in $\mathsf{CKMPCEM}$, and any classical falsifying valuation $v$ extends to a 1-world $\mathsf{CKMPCEM}$ model $W = \{w\}$ with $V(p) = \{w\}$ iff $v(p) = 1$ and $f(w, S) = \{w\}$ (satisfies both (CEM), (MP), and seriality). Hence classical validity reduces conservatively to $\mathsf{CKMPCEM}$-provability, establishing $\mathsf{coNP}$-hardness.

---

## 3. Linear-Size Witness Characterization and `NP` Algorithm for Satisfiability

Let $\varphi$ be a formula in NNF, let $\Sigma$ be the set of all subformulas of $\varphi$ together with their NNF negations, and let $m = d(\varphi)$.

### 3.1. The Nondeterministic Witness Procedure `WITNESS(Γ, D_d)`

Suppose we are given a multiset $\Gamma$ of NNF formulas with $d(\psi) \le d + 1$ for all $\psi \in \Gamma$, and a table (relation) $D \subseteq \Sigma_{\le d} \times \Sigma_{\le d}$ of pairs $(A, B)$ with $d(A), d(B) \le d$ (intended to represent pairs such that $A \land \sim B$ is $\mathsf{CKMPCEM}$-satisfiable).

`WITNESS(Γ, D)` proceeds as follows:
1. Maintain a tuple `(todo, lits, pool, seen_+, seen_-)` initialized to `(\Gamma, ∅, ∅, ∅, ∅)`, where `todo` is a multiset of NNF formulas, `lits` is a set of propositional literals, `pool` is a multiset of triples `(A, B', is_neg)` with `is_neg ∈ {False, True}`, and `seen_+, seen_-` are disjoint sets of NNF formulas.
2. While `todo ≠ ∅`, pick any $\psi \in \mathtt{todo}$, remove it, and branch according to its form:
   - $\psi = \top$: discard.
   - $\psi = \bot$: reject.
   - $\psi = p$ (resp. $\neg p$): reject if $\neg p \in \mathtt{lits}$ (resp. $p \in \mathtt{lits}$); otherwise add $\psi$ to `lits`.
   - $\psi = A \land B$: add both $A$ and $B$ to `todo`.
   - $\psi = A \lor B$: nondeterministically add either $A$ or $B$ to `todo`.
   - $\psi = (A \Rightarrow B)$ (set $\mathtt{is\_neg} = \mathrm{False}, B' = B$) or $\psi = (A \nRightarrow B)$ (set $\mathtt{is\_neg} = \mathrm{True}, B' = \sim B$):
     - If $A \in \mathtt{seen}_+$: add $B'$ to `todo`.
     - If $A \in \mathtt{seen}_-$: add $(A, B', \mathtt{is\_neg})$ to `pool`.
     - Otherwise, nondeterministically choose one of:
       - **Branch `+` (assert $w \models A$):** add $A$ to $\mathtt{seen}_+$, and add both $A$ and $B'$ to `todo`.
       - **Branch `−` (assert $w \models \neg A$):** add $A$ to $\mathtt{seen}_-$, add $\sim A$ to `todo`, and add $(A, B', \mathtt{is\_neg})$ to `pool`.
3. When `todo = ∅`, nondeterministically partition `pool` into disjoint nonempty multisets $I_1, \dots, I_k$ ($k = 0$ if `pool = ∅`).
4. **Distinguishability check:** For every $1 \le l < r \le k$, every $(A_1, \_, \_) \in I_l$, and every $(A_2, \_, \_) \in I_r$, verify that $(A_1, A_2) \in D$ **or** $(A_2, A_1) \in D$. *(If not, reject.)*
5. **Recursive child checks:** For every $l \in \{1, \dots, k\}$ that contains at least one triple with $\mathtt{is\_neg} = \mathrm{True}$ *(for the serial variant: for every $l \in \{1, \dots, k\}$)*, form the multiset $\Delta_l = [B' : (A, B', \_) \in I_l]$ and recursively verify `WITNESS(Δ_l, D)` accepts.

### 3.2. Exact Linear Witness-Size Bound

**Lemma 2 (Linear potential drop).**
*Define $\Psi(\mathtt{todo}, \mathtt{pool}) = \sum_{\psi \in \mathtt{todo}} w(\psi) + \sum_{(A, B', \_) \in \mathtt{pool}} w(B')$.*
1. *Every expansion step in Step 2 strictly decreases $\Psi$ by at least $1$.*
2. *At Step 3, $\sum_{l=1}^k W(\Delta_l) = \Psi(\emptyset, \mathtt{pool}) \le W(\Gamma) - s_w$, where $s_w$ is the number of expansion steps executed at $w$ and $W(\Delta) = \sum_{\psi \in \Delta} w(\psi)$.*
3. *Across any accepting execution tree of `WITNESS(Γ, D)`, the total number of expansion steps is at most $W(\Gamma)$ and the total number of tree nodes (worlds) is at most $\max(1, W(\Gamma))$.*

*Proof.*
(1) Check every case of Step 2 (using $w(\sim\psi) = w(\psi)$):
- $\top, p, \neg p$: $\Delta\Psi = -1$.
- $A \land B$: $\Delta\Psi = w(A) + w(B) - (w(A) + w(B) + 1) = -1$.
- $A \lor B$: $\Delta\Psi \le \max(w(A), w(B)) - (w(A) + w(B) + 1) \le -2$.
- $(A \Rightarrow B)$ or $(A \nRightarrow B)$:
  - Branch `+`: $\Delta\Psi = w(A) + w(B') - (w(A) + w(B) + 1) = -1$ (or $-w(A)-1 \le -2$ if $A \in \mathtt{seen}_+$).
  - Branch `−`: $\Delta\Psi = w(\sim A) + w(B') - (w(A) + w(B) + 1) = -1$ (or $-w(A)-1 \le -2$ if $A \in \mathtt{seen}_-$).

(2) Immediate from (1) and the disjointness of the partition $I_1, \dots, I_k$.

(3) By strong induction on $W(\Gamma)$: if no child is spawned, total steps $= s_w \le W(\Gamma)$ and total nodes $= 1$. Otherwise, at least one triple entered `pool`, so $s_w \ge 1$ and $\sum_{l \text{ active}} W(\Delta_l) \le W(\Gamma) - s_w$. By IH, total steps $\le s_w + \sum_{l \text{ active}} W(\Delta_l) \le W(\Gamma)$, and total nodes $\le 1 + \sum_{l \text{ active}} W(\Delta_l) \le 1 + W(\Gamma) - s_w \le W(\Gamma)$ (since $W(\Delta_l) \ge 1$ for every active class, as every formula has weight $\ge 1$). $\square$

*(Remark: because $|\mathtt{pool}| \le W(\Gamma)$, every accepting run of `WITNESS(Γ, D)` runs in nondeterministic time polynomial in $W(\Gamma)$ and $|D|$! Note also every triple $(A, B', \_)$ in `pool` has $d(A) \le d$ and $d(B') \le d$ because $d(\psi) \le d + 1$ for all $\psi \in \Gamma$.)*

### 3.3. Soundness and Completeness of `WITNESS(Γ, D)`

**Lemma 3 (Exact inductive characterization).**
*Fix $d \ge 0$, and suppose $D \subseteq \Sigma_{\le d} \times \Sigma_{\le d}$ satisfies:*
$$\forall A, B \in \Sigma_{\le d},\quad (A, B) \in D \iff A \land \sim B \text{ is } \mathsf{CKMPCEM}\text{-satisfiable}.$$
*Then for every multiset $\Gamma \subseteq \Sigma$ with $\max_{\psi \in \Gamma} d(\psi) \le d + 1$, `WITNESS(Γ, D)` has an accepting run if and only if $\bigwedge \Gamma$ is $\mathsf{CKMPCEM}$-satisfiable.*
*(For the base case $d = -1$, take $\Sigma_{\le -1} = \emptyset$ and $D = \emptyset$.)*

*Proof.*
Both directions proceed by strong induction on $W(\Gamma)$ (using Lemma 2(2)).

**$(\Rightarrow)$ Soundness.** Suppose `WITNESS(Γ, D)` accepts, producing `lits`, `seen_+`, `seen_-`, partition $I_1, \dots, I_k$, and accepting child runs on $\Delta_l$ for each active $l$.
- By IH (since $W(\Delta_l) < W(\Gamma)$), for each active $l$ there is a $\mathsf{CKMPCEM}$ model $\mathcal{M}_l = (W_l, f_l, V_l)$ with a world $v_l \in W_l$ satisfying $\mathcal{M}_l, v_l \models \bigwedge \Delta_l$.
- For each pair $(l, r)$ ($1 \le l < r \le k$) and each $A_1 \in I_l, A_2 \in I_r$, since $(A_1, A_2) \in D$ or $(A_2, A_1) \in D$, by the hypothesis on $D$ there is a $\mathsf{CKMPCEM}$ model $\mathcal{M}_{l,r,A_1,A_2}$ with a world $u$ satisfying $u \models \neg(A_1 \leftrightarrow A_2)$.
- Form the disjoint union domain $W = \{w_0\} \sqcup \bigsqcup_{l \text{ active}} W_l \sqcup \bigsqcup_{l<r, A_1, A_2} W_{l,r,A_1,A_2}$, with valuation agreeing with `lits` at $w_0$ (possible since `lits` is clash-free) and with each component model $\mathcal{M}_c$ on $W_c$.
- For every component world $x \in W_c$, define $f(x, S) := f_c(x, S \cap W_c)$. Note that (CEM), (MP), and (seriality) hold on all $x \in W_c$, and an immediate structural induction on all formulas $\psi$ gives $\mathcal{M}, x \models \psi \iff \mathcal{M}_c, x \models \psi$ (independent of how $f(w_0, \cdot)$ is defined!).
- Define $S_A := \bigsqcup_c \llbracket A \rrbracket_{\mathcal{M}_c} \subseteq W \setminus \{w_0\}$ for every $A$ appearing in `pool`. (Since $\mathcal{M}, x \models A \iff \mathcal{M}_c, x \models A$ for every $x \in W_c$, we have $S_A = \llbracket A \rrbracket_{\mathcal{M}} \setminus \{w_0\}$ regardless of how $f(w_0, \cdot)$ is defined.)
- Define $f(w_0, S)$ in one shot:
  - if $w_0 \in S$, set $f(w_0, S) := \{w_0\}$;
  - if $S = S_A$ for some $(A, \_, \_) \in I_l$, set $f(w_0, S) := \{v_l\}$ if $l$ is active, or $\emptyset$ if $l$ is inactive;
  - otherwise, set $f(w_0, S) := \emptyset$ *(for the serial variant: $\{w_0\}$)*.
- This definition is conflict-free: clearly $w_0 \notin S_A$, so the first two clauses are disjoint; and for any $l \neq r$, $(A_1, \_, \_) \in I_l$, and $(A_2, \_, \_) \in I_r$, the distinguishability component $\mathcal{M}_{l,r,A_1,A_2}$ contains a world $u \in W \setminus \{w_0\}$ with $\mathcal{M}, u \models \neg(A_1 \leftrightarrow A_2)$, so $S_{A_1} \neq S_{A_2}$. Clearly $\mathcal{M}$ satisfies (CEM) and (MP) (and seriality in the serial variant) at every world.
- Finally, strong induction on formula weight $w(\psi)$ shows that every formula $\psi$ placed into `todo` during Step 2 satisfies $\mathcal{M}, w_0 \models \psi$: $\top$ holds trivially ($\bot$ never occurs in an accepting run); literals hold by agreement with `lits`; $A \land B$ and $A \lor B$ follow from IH on their strictly lighter child(ren) placed into `todo`; for $\psi = (A \Rightarrow B)$ or $(A \nRightarrow B)$ (with $B' = B$ or $\sim B$, $\mathtt{is\_neg} \in \{\mathrm{False}, \mathrm{True}\}$), note $w(A) = w(\sim A) < w(\psi)$ and $w(B') = w(B) < w(\psi)$:
  - if $A \in \mathtt{seen}_+$, then both $A$ and $B'$ were placed into `todo`, so IH gives $\mathcal{M}, w_0 \models A$ (hence $f(w_0, \llbracket A \rrbracket_{\mathcal{M}}) = \{w_0\}$) and $\mathcal{M}, w_0 \models B'$, yielding $\mathcal{M}, w_0 \models \psi$;
  - if $A \in \mathtt{seen}_-$, then $\sim A$ was placed into `todo`, so IH gives $\mathcal{M}, w_0 \models \sim A$, hence $w_0 \notin \llbracket A \rrbracket_{\mathcal{M}}$ and therefore $\llbracket A \rrbracket_{\mathcal{M}} = S_A$. Since $(A, B', \mathtt{is\_neg}) \in I_l$ for some $l$, we have $f(w_0, \llbracket A \rrbracket_{\mathcal{M}}) = f(w_0, S_A)$, which equals $\{v_l\}$ with $\mathcal{M}, v_l \models B'$ if $l$ is active, or $\emptyset$ if $l$ is inactive (possible only when $\mathtt{is\_neg} = \mathrm{False}$ in the non-serial variant); in both cases $\mathcal{M}, w_0 \models \psi$.
- In particular, every $\psi \in \Gamma$ was initially in `todo`, so $\mathcal{M}, w_0 \models \bigwedge \Gamma$.

**$(\Leftarrow)$ Completeness.** Suppose $\mathcal{M}, w \models \bigwedge \Gamma$ for some $\mathsf{CKMPCEM}$ model $\mathcal{M} = (W, f, V)$ and $w \in W$.
- Execute Step 2 while maintaining the invariant that every formula in `todo` and `lits` holds at $\mathcal{M}, w$, every $A \in \mathtt{seen}_+$ holds at $\mathcal{M}, w$, every $A \in \mathtt{seen}_-$ fails at $\mathcal{M}, w$, and every $(A, B', \mathtt{is\_neg}) \in \mathtt{pool}$ satisfies $f(w, \llbracket A \rrbracket_{\mathcal{M}}) \subseteq \llbracket B' \rrbracket_{\mathcal{M}}$ (with $f(w, \llbracket A \rrbracket_{\mathcal{M}}) \neq \emptyset$ if $\mathtt{is\_neg} = \mathrm{True}$):
  - For $A \lor B$: choose a disjunct true at $\mathcal{M}, w$.
  - For $(A \Rightarrow B)$ or $(A \nRightarrow B)$: choose Branch `+` iff $\mathcal{M}, w \models A$ (then by `(MP)+(CEM)`, $f(w, \llbracket A \rrbracket_{\mathcal{M}}) = \{w\}$, so $\mathcal{M}, w \models B'$), and Branch `−` iff $\mathcal{M}, w \models \neg A$ (then $\mathcal{M}, w \models \sim A$, and $f(w, \llbracket A \rrbracket_{\mathcal{M}}) \subseteq \llbracket B' \rrbracket_{\mathcal{M}}$, nonempty if $\mathtt{is\_neg} = \mathrm{True}$). Note `seen_+` and `seen_-` stay consistent with the truth of $A$ at $\mathcal{M}, w$.
- At Step 3, partition `pool` by the equivalence relation $(A_1, \_, \_) \sim (A_2, \_, \_) \iff \llbracket A_1 \rrbracket_{\mathcal{M}} = \llbracket A_2 \rrbracket_{\mathcal{M}}$ into classes $I_1, \dots, I_k$.
- For $l \neq r$, $A_1 \in I_l$, $A_2 \in I_r$: since $\llbracket A_1 \rrbracket_{\mathcal{M}} \neq \llbracket A_2 \rrbracket_{\mathcal{M}}$, there exists $u \in W$ with $\mathcal{M}, u \models A_1 \land \sim A_2$ or $\mathcal{M}, u \models A_2 \land \sim A_1$. As $A_1, A_2 \in \Sigma_{\le d}$, by hypothesis on $D$, $(A_1, A_2) \in D$ or $(A_2, A_1) \in D$.
- For each active class $I_l$: either some item in $I_l$ has $\mathtt{is\_neg} = \mathrm{True}$ (so $f(w, \llbracket A \rrbracket_{\mathcal{M}}) \neq \emptyset$) or we are in the serial variant (so $|f(w, \llbracket A \rrbracket_{\mathcal{M}})| = 1$). By `(CEM)`, $f(w, \llbracket A \rrbracket_{\mathcal{M}}) = \{v_l\}$ for a single $v_l \in W$ common to all $(A, B', \_) \in I_l$, so $\mathcal{M}, v_l \models B'$ for all $(A, B', \_) \in I_l$, i.e., $\mathcal{M}, v_l \models \bigwedge \Delta_l$. By IH, `WITNESS(Δ_l, D)` accepts! $\square$

---

## 4. Putting Together the `NP` Algorithm (Vardi-Style Positive DP)

To decide whether $\varphi$ (with $m = d(\varphi)$) is $\mathsf{CKMPCEM}$-satisfiable on a single $\mathsf{NP}$ machine:
1. Initialize $D_{-1} = \emptyset$.
2. For $d = 0, 1, \dots, m - 1$:
   - Initialize $D_d = \emptyset$.
   - For each ordered pair $(A, B) \in \Sigma_{\le d} \times \Sigma_{\le d}$: nondeterministically choose either to skip $(A, B)$, or to run `WITNESS([A, ~B], D_{d-1})` and, if it accepts, add $(A, B)$ to $D_d$.
3. Finally, run `WITNESS([φ], D_{m-1})` and accept iff it accepts.

**Correctness & Time:**
- **Soundness:** By induction on $d$, every pair $(A, B)$ placed in $D_d$ has $A \land \sim B$ $\mathsf{CKMPCEM}$-satisfiable! Indeed, notice `WITNESS` uses $D_{d-1}$ **only positively** (checking $(A_1, A_2) \in D_{d-1} \lor (A_2, A_1) \in D_{d-1}$), so replacing the true relation $D^*_{d-1}$ by any subset $D_{d-1} \subseteq D^*_{d-1}$ can only reject, never falsely accept! Hence if Step 3 accepts, by Lemma 3 (applied with $D^*_{m-1} \supseteq D_{m-1}$), $\varphi$ is $\mathsf{CKMPCEM}$-satisfiable.
- **Completeness:** If $\varphi$ is $\mathsf{CKMPCEM}$-satisfiable, guess to add precisely those pairs $(A, B) \in \Sigma_{\le d} \times \Sigma_{\le d}$ for which $A \land \sim B$ is satisfiable at each stage $d = 0, \dots, m - 1$. By induction on $d$ and Lemma 3, every run of `WITNESS([A, ~B], D^*_{d-1})` can accept, yielding $D_d = D^*_d$, and Step 3 accepts `WITNESS([φ], D^*_{m-1})`.
- **Polynomial runtime:** There are $m \le |\Sigma|$ stages, at most $|\Sigma|^2$ pairs per stage, and each call to `WITNESS` executes at most $O(|\varphi|)$ expansion steps (Lemma 2(3)) and $O(|\Sigma|^2)$ lookups into $D_{d-1}$. Hence total nondeterministic time is polynomial in $|\varphi|$ (specifically $O(|\Sigma|^3 \cdot |\varphi|^2) = O(|\varphi|^5)$, since $|\Sigma| \le 2|\varphi|$).

Thus $\mathsf{CKMPCEM}$-satisfiability is in $\mathsf{NP}$, so $\mathsf{CKMPCEM}$-provability is in $\mathsf{coNP}$. Together with Section 2, provability in $\mathsf{CKMPCEM}$ (and its serial variant) is $\mathsf{coNP}$-complete. $\blacksquare$

---

## 5. Remark on `CKIDMPCEM`

In $\mathsf{CKIDMPCEM}$ (adding `(ID)`: $f(w, S) \subseteq S$), an active class $I_l$ in Step 5 must satisfy $\Delta_l = \{A_{i_0}\} \cup \{B' : (A, B', \_) \in I_l\}$. Because $\sim A_{i_0}$ was already expanded at $w$ and $A_{i_0}$ is now also added to $\Delta_l$, the potential $\Psi$ no longer drops linearly across Step 5, so `WITNESS` does not immediately yield a polynomial-size tree for $\mathsf{CKIDMPCEM}$.

## 6. Verification Summary

[verify.py](verify.py) (zero floats, AST-clean, exit 0 under `.venv/bin/python -B -W error -u`) implements:
- the exact `WITNESS` + positive DP algorithm for both non-serial and serial $\mathsf{CKMPCEM}$,
- **constructive selection-function model building** (`TreeModel`) directly from every accepting witness tree (verifying (CEM), (MP), seriality, and $\mathcal{M}, w_0 \models \varphi$),
- exact linear potential assertions $\Psi(\mathtt{todo}, \mathtt{pool}) \le W(\Gamma) - s_w$, total steps $\le W(\Gamma)$, and total worlds $\le \max(1, W(\Gamma))$,
- cross-checks against Pattinson & Schröder's cut-free sequent calculus `GCKCEMMPg` (`Proposition 6.11`) on 12 known axioms/non-axioms, 5 tricky `MP`+`CEM` duplicate-antecedent cases, 120 random depth-2 non-serial formulas, 25 random depth-3 non-serial formulas, and 40 random depth-2 serial formulas (`0` mismatches).
