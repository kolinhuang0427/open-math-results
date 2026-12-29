# Disproof of Linear Heap-Size Resource Expressiveness for Atkey's Deep Assertion Logic with `lseg`

**Target:** Robert Atkey, *Amortised Resource Analysis with Separation Logic*, *Logical Methods in Computer Science* **7**(2:17), 2011, pp. 1–33 (`doi:10.2168/LMCS-7(2:17)2011`, `lmcs:685`, `arXiv:1104.1998v2`), §7 p. 31.

## Conjecture (Verbatim)

> *"We conjecture that the deep assertion logic we have presented here, extended with the `lseg` predicate can express resources linear in the size of the heap."*

## Answer (Complete Resolution & Dichotomy)

**FALSE** for the full deep assertion logic of §4.1 (`amortised.tex` L1685–1740) extended with the constant-credit list-segment predicate $\mathsf{lseg}(c, x, y)$ (using only fields `data` and `next`, credits $c \in \{0, 1\}$, and **zero** $R_c$ atoms, arithmetic operations, resource quantifiers, or polynomial $\mathsf{lseg}(\overrightarrow{p}, x, z)$ predicates!):

1. **Theorem 1 (Exponential Disproof — and Arbitrary Iterated-Exponential Towers):**
   - For every integer $k \ge 1$, there is an explicit closed sentence $\Psi_k$ of Atkey's deep assertion logic extended with $\mathsf{lseg}(0, -, -)$ and $\mathsf{lseg}(1, -, -)$ such that:
     1. Every model $(H, r) \models \Psi_k$ is a pure singly-linked list of length $n \ge 0$ (`|\mathrm{dom}(H)| = 2n`) and satisfies **$r \ge \mathrm{tower}_k(n) = \mathrm{tower}_k(|\mathrm{dom}(H)|/2)$** (where $\mathrm{tower}_0(n) = n$ and $\mathrm{tower}_{i+1}(n) = 2^{\mathrm{tower}_i(n)}$);
     2. Conversely, for every $n \ge 0$ and every pure $n$-node list $H_n$ ending at $\mathit{null}$, $(H_n, r) \models \Psi_k \iff r \ge \mathrm{tower}_k(n)$.
   - In particular, $\Psi_1$ forces **$r \ge 2^{|\mathrm{dom}(H)|/2}$** (exponential resource available for future execution, since $\Psi_1 \models \mathsf{lseg}(0, p, \mathit{null}) * R^{2^{|\mathrm{dom}(H)|/2}}$), and the family $\{\Psi_k\}_{k \ge 1}$ expresses every Kalmár-elementary tower bound.
   - *(The culprit is the **magic wand** $\mathbin{-\!\!*}$, which universally quantifies over arbitrarily large fresh disjoint heaps $H'$ whose size can be forced to equal $2^n$ — or $\mathrm{tower}_k(n)$ — relative to $H$ using only `data`, `next`, $\mathsf{lseg}(0, -, -)$, and first-order quantifiers, and then billed $1$ unit of resource per node via $\mathsf{lseg}(1, u_k, \mathit{null})$.)*
2. **Theorem 2 (Exact Linear Bound for the Magic-Wand-Free Fragment):**
   - Dropping $\mathbin{-\!\!*}$ leaves a fragment that **is** strictly linear: for every $\mathbin{-\!\!*}$-free formula $\phi$ built from $\top, t_1 \bowtie t_2, \mathsf{emp}, t_1.f \mapsto t_2, R_c$, and the linear inductive predicates of §4.2 ($\mathsf{lseg}(c, -, -)$, $\mathsf{lseg}^{\neq 0}(c, -, -)$, $\mathsf{dlseg}(c, -, -, -)$, $\mathsf{tree}(c, -)$) using $\land, \lor, \to, *, \forall, \exists$, there exist computable constants $C(\phi), D(\phi) \in \mathbb{N}$ such that for every environment $\eta$, heap $H$, and resource $r \ge B_\phi(|H|) := C(\phi)|\mathrm{dom}(H)| + D(\phi)$,
     $$\eta, (H, r) \models \phi \iff \eta, (H, B_\phi(|H|)) \models \phi.$$
   - Consequently, every satisfiable $\mathbin{-\!\!*}$-free formula on $H$ is already satisfied at some resource $r \le C(\phi)|\mathrm{dom}(H)| + D(\phi)$, so no $\mathbin{-\!\!*}$-free formula can force superlinear resource $\omega(|\mathrm{dom}(H)|)$ (while $\mathsf{lseg}(c, x, y) * R_b$ realizes every linear lower bound $c \cdot |\mathrm{dom}(H)|/2 + b$).

---

## Semantic Definitions (From §3.1 & §4.1–4.2)

- $\mathbb{A}$ is an infinite set of memory addresses, $\mathit{null} \notin \mathbb{A}$, $\mathbb{A}_\bot = \mathbb{A} \cup \{\mathit{null}\}$, $\mathbb{V} = \mathbb{A}_\bot + \mathbb{Z}$, and $\mathbb{F}$ contains at least $\mathsf{data}, \mathsf{next}$.
- Heaps are finite partial maps $H : (\mathbb{A} \times \mathbb{F}) \rightharpoonup_{\mathrm{fin}} \mathbb{V}$ (write $|H| := |\mathrm{dom}(H)|$); resources lie in $(\mathbb{N}, \le, +, 0)$ (the exact same proofs hold for $(\mathbb{Q}^{\ge 0}, \le, +, 0)$ and $(\mathbb{R}^{\ge 0}, \le, +, 0)$).
- Combination relation: $R((H_1, r_1), (H_2, r_2), (H_3, r_3)) \iff H_1 \# H_2 \land H_1 \uplus H_2 = H_3 \land r_1 + r_2 \le r_3$.
- Resource order: $(H_1, r_1) \sqsubseteq (H_2, r_2) \iff H_1 = H_2 \land r_1 \le r_2$.
- Syntax & semantics (§4.1 Fig. 1): $\top$, $t_1 \bowtie t_2$ ($\bowtie \in \{=, \neq\}$), $\mathsf{emp}$ ($H = \emptyset$), $t_1.f \mapsto t_2$ ($H = \{(\llbracket t_1 \rrbracket_\eta, f) \mapsto \llbracket t_2 \rrbracket_\eta\}$), $R_c$ ($H = \emptyset \land c \le r$), $\land, \lor, *, \to, \mathbin{-\!\!*}, \forall v, \exists v$, and the inductive predicate (§4.2):
  $$\mathsf{lseg}(c, x, y) \equiv (x = y \land \mathsf{emp}) \lor \bigl(\exists d, z.\; x.\mathsf{data} \mapsto d * x.\mathsf{next} \mapsto z * R_c * \mathsf{lseg}(c, z, y)\bigr).$$
  Note that on finite heaps, least and greatest fixpoints of $\mathsf{lseg}$ coincide because each recursive unfolding removes two distinct entries from $\mathrm{dom}(H)$.
- Abbreviations: $\bot :\equiv (\mathit{null} \neq \mathit{null})$, $\neg \phi :\equiv (\phi \to \bot)$, and $\phi_1 \leftrightarrow \phi_2 :\equiv (\phi_1 \to \phi_2) \land (\phi_2 \to \phi_1)$. All are directly in the §4.1 grammar.

---

## Proof of Theorem 1 (Exponential & Tower Bounds)

### Lemma 1 (Resource Independence)
Every formula $\phi$ built from $\top, t_1 \bowtie t_2, \mathsf{emp}, t_1.f \mapsto t_2, R_0$, and $\mathsf{lseg}(0, t_1, t_2)$ using $\land, \lor, \to, *, \forall, \exists$ (no $\mathbin{-\!\!*}$ and no $R_c$ with $c > 0$) is independent of $r$: for all $\eta, H, r_1, r_2$,
$$\eta, (H, r_1) \models \phi \iff \eta, (H, r_2) \models \phi.$$
Consequently, inside such subformulas, $\to$, $\neg$, and $\leftrightarrow$ coincide with classical implication, negation, and biconditional on the fixed heap $H$.

*Proof.* Immediate structural induction: the base cases do not depend on $r$ (since $0 \le r$ holds for all $r \in \mathbb{N}$); for $\phi_1 * \phi_2$, $R((H_1, r_1'), (H_2, r_2'), (H, r))$ is satisfiable with $r_1' = r_2' = 0$ for every $r \ge 0$; for $\phi_1 \to \phi_2$, $(H, r) \sqsubseteq y$ ranges over all $(H, r')$ with $r' \ge r$, on all of which $\phi_1, \phi_2$ take the same truth value by IH; $\land, \lor, \forall, \exists$ preserve independence trivially. $\square$

### Lemma 2 (Unique List-Segment Decomposition)
Let $H$ be any finite heap, $v \in \mathbb{V}$, $c \in \mathbb{N}$, and suppose $\eta, (H, r) \models \mathsf{lseg}(c, v, \mathit{null}) * \top$. Then there exists a **unique** finite sequence of distinct addresses $V_H(v) = (v_1, \dots, v_m)$ ($m \ge 0$) in $\mathbb{A}$ such that:
- if $m = 0$, then $v = \mathit{null}$;
- if $m \ge 1$, then $v_1 = v$, $H(v_i, \mathsf{next}) = v_{i+1}$ for $1 \le i < m$, and $H(v_m, \mathsf{next}) = \mathit{null}$.

Moreover, for **every** decomposition $H = H_0 \uplus H_1$ with $r_0 + r_1 \le r$ and $\eta, (H_0, r_0) \models \mathsf{lseg}(c, v, \mathit{null})$, we necessarily have $\mathrm{dom}(H_0) = \{(v_i, \mathsf{data}), (v_i, \mathsf{next}) : 1 \le i \le m\}$ and $r_0 \ge c \cdot m$.

*Proof.* Existence and exact domain/resource bounds follow by induction on the unfolding derivation of $\eta, (H_0, r_0) \models \mathsf{lseg}(c, v, \mathit{null})$: if $v = \mathit{null}$, then $\mathit{null} \notin \mathbb{A}$ gives $H_0 = \emptyset$ and $m = 0$; otherwise $H_0 = \{(v, \mathsf{data}) \mapsto d, (v, \mathsf{next}) \mapsto z\} \uplus H_0'$ with $\eta, (H_0', r_0') \models \mathsf{lseg}(c, z, \mathit{null})$ and $c + r_0' \le r_0$, so disjointness prevents $v$ from recurring in $H_0'$, and IH yields $|V_{H_0'}(z)| = m - 1$ and $r_0' \ge c(m-1)$, hence $r_0 \ge c \cdot m$. Uniqueness of $(v_1, \dots, v_m)$ holds because $H$ is a partial function on $(a, \mathsf{next})$ and $(\mathit{null}, \mathsf{next}) \notin \mathrm{dom}(H)$ (since $\mathit{null} \notin \mathbb{A}$), so following $\mathsf{next}$ from $v$ until hitting $\mathit{null}$ determines the entire sequence uniquely. $\square$

### Helper Formulas

Define the list-membership predicate (using fresh bound variables $d, w$):
$$\mathrm{InL}(v, a) :\equiv \exists d, w.\; \bigl(\mathsf{lseg}(0, v, a) * a.\mathsf{data} \mapsto d * a.\mathsf{next} \mapsto w * \mathsf{lseg}(0, w, \mathit{null}) * \top\bigr).$$
Whenever $\eta, (K, r) \models \mathsf{lseg}(0, v, \mathit{null}) * \top$, we have $\eta, (K, r) \models \mathrm{InL}(v, a) \iff a \in V_K(v)$: ($\Leftarrow$) split the unique chain at $v_k = a$ and absorb the remainder of $K$ into $\top$; ($\Rightarrow$) concatenating the witness segments $\mathsf{lseg}(0, v, a)$, node $a$, and $\mathsf{lseg}(0, w, \mathit{null})$ produces a chain witnessing $\mathsf{lseg}(0, v, \mathit{null}) * \top$ that visits $a$, so $a \in V_K(v)$ by Lemma 2.

Fix $k \ge 1$ and let $u_0 := p$, with fresh variables $u_1, \dots, u_k$. Define:
$$\mathrm{AllDisj}_k :\equiv \mathsf{lseg}(0, u_0, \mathit{null}) * \mathsf{lseg}(0, u_1, \mathit{null}) * \cdots * \mathsf{lseg}(0, u_k, \mathit{null}) * \top,$$
$$\mathrm{Mem}_k(z, x) :\equiv \exists e.\; \Bigl(\bigwedge_{j=0}^{k} \neg \mathrm{InL}(u_j, e)\Bigr) \land \bigl(e.\mathsf{data} \mapsto x * e.\mathsf{next} \mapsto z * \top\bigr),$$
and for each $i \in \{1, \dots, k\}$ (encoding that $V_K(u_i)$ is in bijection with $\mathcal{P}(V_K(u_{i-1}))$ via $S_i(z) := \{x \in V_K(u_{i-1}) \mid \mathrm{Mem}_k(z, x)\}$):
$$\begin{aligned}
\mathrm{Ext}_{k,i} &:\equiv \forall z_1, z_2.\; \Bigl(\mathrm{InL}(u_i, z_1) \land \mathrm{InL}(u_i, z_2) \land \forall x.\,\bigl(\mathrm{InL}(u_{i-1}, x) \to (\mathrm{Mem}_k(z_1, x) \leftrightarrow \mathrm{Mem}_k(z_2, x))\bigr)\Bigr) \to z_1 = z_2, \\
\mathrm{Emp}_{k,i} &:\equiv \exists z_0.\; \mathrm{InL}(u_i, z_0) \land \forall x.\;\bigl(\mathrm{InL}(u_{i-1}, x) \to \neg \mathrm{Mem}_k(z_0, x)\bigr), \\
\mathrm{Ins}_{k,i} &:\equiv \forall z, x.\; \bigl(\mathrm{InL}(u_i, z) \land \mathrm{InL}(u_{i-1}, x)\bigr) \to \exists z'.\;\Bigl(\mathrm{InL}(u_i, z') \land \forall w.\,\bigl(\mathrm{InL}(u_{i-1}, w) \to (\mathrm{Mem}_k(z', w) \leftrightarrow (\mathrm{Mem}_k(z, w) \lor w = x))\bigr)\Bigr),
\end{aligned}$$
$$\mathrm{Pow}_k(p, u_1, \dots, u_k) :\equiv \mathrm{AllDisj}_k \land \bigwedge_{i=1}^{k} \bigl(\mathrm{Ext}_{k,i} \land \mathrm{Emp}_{k,i} \land \mathrm{Ins}_{k,i}\bigr).$$
(Note that $\mathrm{AllDisj}_k$, $\mathrm{InL}$, $\mathrm{Mem}_k$, and $\mathrm{Pow}_k$ are all resource-independent by Lemma 1.) Finally, define the closed sentence:
$$\Psi_k :\equiv \exists p.\; \Bigl(\mathsf{lseg}(0, p, \mathit{null}) \land \forall u_1, \dots, u_k.\; \bigl((\mathsf{lseg}(0, u_1, \mathit{null}) * \cdots * \mathsf{lseg}(0, u_k, \mathit{null}) * \top) \mathbin{-\!\!*} (\mathrm{Pow}_k(p, u_1, \dots, u_k) \to (\mathsf{lseg}(0, p, \mathit{null}) * \mathsf{lseg}(1, u_k, \mathit{null}) * \top))\bigr)\Bigr).$$

### Exact Semantic Characterization of $\Psi_k$

**Claim.** For every finite heap $H$ and $r \in \mathbb{N}$, $(H, r) \models \Psi_k$ if and only if $H$ is a pure singly-linked list of some length $n \ge 0$ ending at $\mathit{null}$ ($|H| = 2n$) and $r \ge \mathrm{tower}_k(n)$.

*Proof.* First, the top conjunct $\mathsf{lseg}(0, p, \mathit{null})$ holds on $(H, r)$ iff $H$ is a pure singly-linked list $a_1 \to \dots \to a_n \to \mathit{null}$ of length $n \ge 0$ (so $|H| = 2n$) with $p = a_1$ (or $p = \mathit{null}$ when $n = 0$). Fix such $H$ and $p$.

**($\Leftarrow$) Assume $r \ge \mathrm{tower}_k(n)$.** Let $u_1, \dots, u_k \in \mathbb{V}$ and $(H', r')$ satisfy $H' \# H$ and $(H', r') \models \mathsf{lseg}(0, u_1, \mathit{null}) * \cdots * \mathsf{lseg}(0, u_k, \mathit{null}) * \top$. Set $K := H \uplus H'$, and let $r'' \ge r + r'$ be any resource such that $(K, r'') \models \mathrm{Pow}_k(p, u_1, \dots, u_k)$. (Note $r'' \ge r + r' \ge r \ge \mathrm{tower}_k(n)$.)

By $\mathrm{AllDisj}_k$ and Lemma 2, $V_K(u_0), V_K(u_1), \dots, V_K(u_k)$ are pairwise disjoint finite lists ending at $\mathit{null}$, with corresponding pairwise disjoint sub-heaps $K_0, K_1, \dots, K_k \subseteq K$. For each $i \in \{1, \dots, k\}$ and $z \in V_K(u_i)$, let $S_i(z) := \{x \in V_K(u_{i-1}) \mid (K, 0) \models \mathrm{Mem}_k(z, x)\}$. By Lemma 1, $\mathrm{Ext}_{k,i}$, $\mathrm{Emp}_{k,i}$, and $\mathrm{Ins}_{k,i}$ have their exact classical meanings on $K$:
- $\mathrm{Emp}_{k,i}$ gives $z_0 \in V_K(u_i)$ with $S_i(z_0) = \emptyset$;
- $\mathrm{Ins}_{k,i}$ closes $\{S_i(z) \mid z \in V_K(u_i)\}$ under adding any single element $x \in V_K(u_{i-1})$, so by induction on $|T|$ every subset $T \subseteq V_K(u_{i-1})$ equals $S_i(z)$ for some $z \in V_K(u_i)$ (note this works even when $V_K(u_{i-1}) = \emptyset$, since $\mathcal{P}(\emptyset) = \{\emptyset\}$ has size $1 = 2^0$);
- $\mathrm{Ext}_{k,i}$ makes $z \mapsto S_i(z)$ injective on $V_K(u_i)$.

Thus $z \mapsto S_i(z)$ is a bijection $V_K(u_i) \xrightarrow{\sim} \mathcal{P}(V_K(u_{i-1}))$, so $|V_K(u_i)| = 2^{|V_K(u_{i-1})|}$ for every $i = 1, \dots, k$. By induction on $i$, $|V_K(u_k)| = \mathrm{tower}_k(|V_K(p)|) = \mathrm{tower}_k(n) \le r''$. Splitting $K = K_0 \uplus K_k \uplus (K \setminus (K_0 \cup K_k))$ and $r'' = 0 + \mathrm{tower}_k(n) + (r'' - \mathrm{tower}_k(n))$ witnesses $(K, r'') \models \mathsf{lseg}(0, p, \mathit{null}) * \mathsf{lseg}(1, u_k, \mathit{null}) * \top$.

**($\Rightarrow$) Assume for contradiction that $r < \mathrm{tower}_k(n)$.** Let $U_0 := V_H(p)$ ($|U_0| = n$). Because $\mathbb{A}$ is infinite, choose pairwise disjoint finite sets of fresh addresses $U_1, \dots, U_k \subseteq \mathbb{A} \setminus (U_0 \cup \{\mathit{null}\})$ with $|U_i| = \mathrm{tower}_i(n) = 2^{|U_{i-1}|}$, and for each $i \in \{1, \dots, k\}$ fix a bijection $T_i : U_i \xrightarrow{\sim} \mathcal{P}(U_{i-1})$.
- Form $H_{u_i}$ by linking the elements of $U_i$ into a singly-linked list ending at $\mathit{null}$ with head $u_i$ (and `data = 0`).
- Allocate fresh pairwise disjoint edge addresses $e_{i, z, x} \in \mathbb{A} \setminus (\bigcup_{j=0}^k U_j \cup \{\mathit{null}\})$ for every $i \in \{1, \dots, k\}$, $z \in U_i$, and $x \in T_i(z)$, and define $H_E$ by setting $H_E(e_{i, z, x}, \mathsf{data}) = x$ and $H_E(e_{i, z, x}, \mathsf{next}) = z$.
- Set $H' := (\biguplus_{i=1}^k H_{u_i}) \uplus H_E$ and $r' := 0$.

Then $H' \# H$, and $(H', 0) \models \mathsf{lseg}(0, u_1, \mathit{null}) * \cdots * \mathsf{lseg}(0, u_k, \mathit{null}) * \top$. Set $K := H \uplus H'$. Clearly $K$ satisfies $\mathrm{AllDisj}_k$, with $V_K(u_j) = U_j$ for all $j = 0, \dots, k$. For any $i \in \{1, \dots, k\}$, $z \in U_i$, and $x \in U_{i-1}$, the only addresses in $\mathrm{dom}(K) \setminus \bigcup_{j=0}^k U_j$ are the edge addresses $e_{i', z', x'}$, which satisfy $K(e_{i', z', x'}, \mathsf{next}) = z' \in U_{i'}$ and $K(e_{i', z', x'}, \mathsf{data}) = x'$. Because $U_1, \dots, U_k$ are pairwise disjoint, $z' = z \in U_i$ forces $i' = i$, and $x' = x$ uniquely selects $e_{i, z, x}$. Therefore $(K, 0) \models \mathrm{Mem}_k(z, x) \iff x \in T_i(z)$ (no cross-level interference!). Since each $T_i : U_i \xrightarrow{\sim} \mathcal{P}(U_{i-1})$ is a bijection, Lemma 1 gives $(K, r) \models \mathrm{Pow}_k(p, u_1, \dots, u_k)$.

Applying the $\mathbin{-\!\!*}$ and $\to$ bodies at $(K, r + 0) = (K, r)$ yields $(K, r) \models \mathsf{lseg}(0, p, \mathit{null}) * \mathsf{lseg}(1, u_k, \mathit{null}) * \top$. By Lemma 2, $r \ge 1 \cdot |V_K(u_k)| = \mathrm{tower}_k(n)$, contradicting $r < \mathrm{tower}_k(n)$. $\square$

*(Remark on typing: in §3.1, heaps are untyped maps $(\mathbb{A} \times \mathbb{F}) \rightharpoonup_{\mathrm{fin}} \mathbb{V}$ with $\mathbb{V} = \mathbb{A}_\bot + \mathbb{Z}$, so storing $x \in \mathbb{A}$ in `data` is valid verbatim. Even if `data` were typed as $\mathbb{Z}$, the same argument for $\Psi_1$ holds on lists with distinct integer `data` entries by storing the integer value of $x$ in $e.\mathsf{data}$.)*

---

## Proof of Theorem 2 (Linear Bound for the $\mathbin{-\!\!*}$-Free Fragment)

Let $\phi$ be any formula built without $\mathbin{-\!\!*}$ from $\top, t_1 \bowtie t_2, \mathsf{emp}, t_1.f \mapsto t_2, R_c$ ($c \in \mathbb{N}$), and the linear inductive predicates of §4.2 ($\mathsf{lseg}(c, -, -)$, $\mathsf{lseg}^{\neq 0}(c, -, -)$, $\mathsf{dlseg}(c, -, -, -)$, $\mathsf{tree}(c, -)$) using $\land, \lor, \to, *, \forall, \exists$. Define $C(\phi), D(\phi) \in \mathbb{N}$ structurally:
- $C = 0, D = 0$ for $\top, t_1 \bowtie t_2, \mathsf{emp}, t_1.f \mapsto t_2$;
- $C = 0, D = c$ for $R_c$;
- $C = c, D = 0$ for $\mathsf{lseg}(c, -, -), \mathsf{lseg}^{\neq 0}(c, -, -), \mathsf{dlseg}(c, -, -, -), \mathsf{tree}(c, -)$;
- $C(\phi_1 \circ \phi_2) = \max(C(\phi_1), C(\phi_2))$, $D(\phi_1 \circ \phi_2) = \max(D(\phi_1), D(\phi_2))$ for $\circ \in \{\land, \lor, \to\}$;
- $C(\phi_1 * \phi_2) = \max(C(\phi_1), C(\phi_2))$, $D(\phi_1 * \phi_2) = D(\phi_1) + D(\phi_2)$;
- $C(Qv.\,\phi) = C(\phi)$, $D(Qv.\,\phi) = D(\phi)$ for $Q \in \{\forall, \exists\}$.

First, every formula of Atkey's deep assertion logic is **upward-monotone (persistent)** in $r$: if $\eta, (H, r) \models \phi$ and $r \le r'$, then $\eta, (H, r') \models \phi$ (immediate induction using $R((H_1, r_1), (H_2, r_2), (H, r)) \implies R((H_1, r_1), (H_2, r_2), (H, r'))$ for $*$ and transitivity of $\sqsubseteq$ for $\to$ and $\mathbin{-\!\!*}$).

Second, we prove by structural induction on $\mathbin{-\!\!*}$-free $\phi$ that for all $\eta, H$, writing $B_\phi(|H|) := C(\phi)|H| + D(\phi)$,
$$\forall r \ge B_\phi(|H|).\quad \eta, (H, r) \models \phi \iff \eta, (H, B_\phi(|H|)) \models \phi.$$
The $(\Leftarrow)$ direction is upward monotonicity. For $(\Rightarrow)$, assume $r \ge B_\phi(|H|)$ and $\eta, (H, r) \models \phi$:
- **$\top, t_1 \bowtie t_2, \mathsf{emp}, t_1.f \mapsto t_2$:** independent of $r$.
- **$R_c$:** $H = \emptyset$ and $c = B_{R_c}(0)$, so $\eta, (H, c) \models R_c$.
- **Inductive predicates ($\mathsf{lseg}, \mathsf{lseg}^{\neq 0}, \mathsf{dlseg}, \mathsf{tree}$):** each unfolding step consumes $2$ distinct heap entries (so at most $m \le |H|/2 \le |H|$ steps) and at most $c$ units of resource, giving total required resource $\le c \cdot m \le c |H| = B_\phi(|H|)$.
- **$\phi_1 \land \phi_2, \phi_1 \lor \phi_2$:** immediate from IH and persistence since $B_\phi(|H|) \ge \max(B_{\phi_1}(|H|), B_{\phi_2}(|H|))$.
- **$\phi_1 \to \phi_2$:** let $B := B_\phi(|H|) \ge \max(B_{\phi_1}(|H|), B_{\phi_2}(|H|))$. For any $r' \ge B$ with $\eta, (H, r') \models \phi_1$, persistence gives $\eta, (H, \max(r', r)) \models \phi_1$; since $\max(r', r) \ge r$ and $\eta, (H, r) \models \phi_1 \to \phi_2$, we obtain $\eta, (H, \max(r', r)) \models \phi_2$; since both $r'$ and $\max(r', r)$ are $\ge B_{\phi_2}(|H|)$, IH yields $\eta, (H, r') \models \phi_2$.
- **$\phi_1 * \phi_2$:** there exist $H_1 \uplus H_2 = H$ and $r_1 + r_2 \le r$ with $\eta, (H_i, r_i) \models \phi_i$. Set $r_i' := \min(r_i, B_{\phi_i}(|H_i|))$. By IH (when $r_i > B_{\phi_i}(|H_i|)$), $\eta, (H_i, r_i') \models \phi_i$, and
  $$r_1' + r_2' \le C(\phi_1)|H_1| + D(\phi_1) + C(\phi_2)|H_2| + D(\phi_2) \le \max(C(\phi_1), C(\phi_2))(|H_1| + |H_2|) + D(\phi_1) + D(\phi_2) = B_\phi(|H|).$$
  Hence $\eta, (H, B_\phi(|H|)) \models \phi_1 * \phi_2$.
- **$\forall v.\,\phi, \exists v.\,\phi$:** immediate from IH because $B_\phi(|H|)$ does not depend on $\eta$.

Therefore, if $\eta, (H, r) \models \phi$ holds for any $r \in \mathbb{N}$, then $\eta, (H, \min(r, B_\phi(|H|))) \models \phi$, proving that no satisfiable $\mathbin{-\!\!*}$-free formula can force $\omega(|H|)$ resource. $\square$

---

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/atkey-lmcs2011-sep-logic-linear-resource/verify.py
```

[verify.py](verify.py) imports only `ast` and `sys`, uses only exact integer `+`, `-`, `*` arithmetic (zero floats, complex numbers, division, modulo, exponentiation, bitwise, or shift ops), and passes AST self-audit. It verifies:
1. Exact unique `next`-chain `lseg` semantics, `InL`, and `Mem_k`, plus exact powerset-extension witnesses for $\Psi_1$ ($n = 0, 1, 2, 3$, exact thresholds $2^n \in \{1, 2, 4, 8\}$ on heaps of size $2n \in \{0, 2, 4, 6\}$) and $\Psi_2$ ($n = 0, 1$, exact thresholds $2^{2^n} \in \{2, 4\}$ with zero cross-level interference).
2. Rejection of invalid candidate graphs (missing $\emptyset$, duplicate subset violating `Ext`, missing singleton violating `Ins`, missing $\{0, 1\}$ for $n=2$) and acceptance despite extra floating junk edges and a disjoint cycle.
3. Exact AST evaluator for the $\mathbin{-\!\!*}$-free fragment (including `top`, `eq`, `neq`, `emp`, `pointsto`, `res`, `lseg`, `and`, `or`, `imp`, `forall`, `exists`, `sep`), verifying persistence and exact constancy above $B_\phi(|H|) = C(\phi)|H| + D(\phi)$ across $8$ representative formulas on lists of length $n = 0, 1, 2$ (plus `lseg(2)` on $n = 3$), and verifying $\neg(R_1 * \top) \equiv \bot$.

## Scope & Limitations

- Theorems 1 and 2 are complete, self-contained proofs for the exact §3.1/§4.1/§4.2 semantics of Atkey (2011) (for $(\mathbb{N}, \le, +, 0)$, and identically for $\mathbb{Q}^{\ge 0}, \mathbb{R}^{\ge 0}$).
- Note that the paper's *automated proof-search fragment* (§5.1, L1892–1949) forbids negative implications and arbitrary nesting of $\land, *$, which is a different, much smaller fragment than the §4.1 deep assertion logic named in the §7 conjecture; Theorem 2 isolates $\mathbin{-\!\!*}$ as the exact dividing line inside §4.1.
- [verify.py](verify.py) checks only finite concrete heap witnesses (`n <= 3`) as a sanity check on the general proofs.
- Not externally peer-reviewed and not formalized in Lean 4.
