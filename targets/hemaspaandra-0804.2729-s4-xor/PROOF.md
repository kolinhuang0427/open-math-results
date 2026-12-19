# $\mathbf{NP}$-Hardness of All $\mathbf{S4}$ Affine Modal Circuit Problems ($\mathrm{CM\text{-}SAT}_{\mathbf{S4}}^M(k, B)$)

## 1. Preliminaries & Main Theorem (`arXiv:0804.2729v1` / *JCSS* 2010)

We use the exact definitions of Hemaspaandra, Schnoor, and Schnoor (`arXiv:0804.2729v1`, `modal_sat_CoRR.tex` §2 `L185–271`, *J. Comput. Syst. Sci.* **76**(7):561–578, 2010, `doi:10.1016/j.jcss.2009.10.011`; *STACS 2006*, `doi:10.1007/11672142_41`). An $\mathbf{S4}_k$-model is a tuple $M = (W, R_1, \dots, R_k, \xi)$ where each $R_i \subseteq W \times W$ is **reflexive** ($\forall w,\, w R_i w$) and **transitive** ($\forall u, v, w,\, (u R_i v \land v R_i w) \implies u R_i w$). For $k = 1$, write $R := R_1$ and $R(w) := \{v \in W : w R v\}$. A modal $B$-circuit $C \in \mathcal{C}_M^k(B)$ is a finite DAG whose gates have types in $B \cup X$ plus unary $\Box_i$ (if $\Box \in M$) or $\Diamond_i$ (if $\Diamond \in M$), evaluated semantically via its formula expansion $\varphi_C$ (`L231–239`). Note that $\mathcal{L}_0 = [\{\oplus\}]$ and $\mathcal{L} = [\{\oplus, 1\}]$; `§6 L1032` prints $\mathcal{L}_0, \mathcal{L}_1$ for the two clones $\mathcal{L}, \mathcal{L}_0$ left open in `§3 L430`.

**Theorem 1.** *For every $k \ge 1$, every nonempty $M \subseteq \{\Box, \Diamond\}$, and every finite set of Boolean functions $B$ with $[B] \in \{\mathcal{L}, \mathcal{L}_0\}$:*
1. *$\mathrm{CM\text{-}SAT}_{\mathbf{S4}}^M(k, B)$ is **$\mathbf{NP}$-hard** under deterministic logspace many-one reductions $\le_m^{\log}$ (and lies in $\mathbf{PSPACE}$ by `0804.2729` Theorem `th:circuit-to-formula`, `L462–465`).*
2. *If $[B] = \mathcal{L}$, then $\mathrm{CM\text{-}TAUT}_{\mathbf{S4}}^M(k, B)$ is **$\mathbf{coNP}$-hard** under $\le_m^{\log}$ (and lies in $\mathbf{PSPACE}$); if $[B] = \mathcal{L}_0$, then $\mathrm{CM\text{-}TAUT}_{\mathbf{S4}}^M(k, B) = \emptyset \in \mathbf{P}$ since $\mathcal{L}_0 \subseteq \mathcal{R}_0$.*

*Hence, assuming $\mathbf{P} \ne \mathbf{NP}$, the polynomial-time conjecture of `0804.2729` §6 (`L1032`) fails for every $\mathbf{S4}$ modal circuit satisfiability fragment $\mathrm{CM\text{-}SAT}_{\mathbf{S4}}^M(k, B)$ (and for every dual $\mathrm{CM\text{-}TAUT}_{\mathbf{S4}}^M(k, B)$ with $[B] = \mathcal{L}$).*

---

## 2. Self-Contained Reductions (`3-SAT` $\le_m^{\log} \mathrm{CM\text{-}SAT}_{\mathbf{S4}}^{\{\mathrm{op}\}}(1, \{\oplus\})$)

By `0804.2729` Lemma `lemma:classes work multi-modal` (`L359–361`, since $\{\oplus\} \subseteq [B]$ for $[B] \in \{\mathcal{L}, \mathcal{L}_0\}$) and Proposition `prop:trivial reductions` (`L269`), it suffices to prove $\mathbf{NP}$-hardness for $k = 1$, $B = \{\oplus\}$, and each singleton modality $M = \{\Box\}$ and $M = \{\Diamond\}$. (Part 2 is proved in §5.)

Given a 3-CNF instance $\psi = \bigwedge_{j=1}^m (\ell_{j, 1} \lor \ell_{j, 2} \lor \ell_{j, 3})$ over variables $x_1, \dots, x_n$:
- If $m = 0$ (empty conjunction, satisfiable), output the single variable gate $t$ (satisfied on the reflexive singleton).
- If an empty clause occurs (unsatisfiable), output $t \oplus t$ (unsatisfiable on every model).
- Otherwise $m \ge 1$ and $n \ge 1$. Introduce $n + 1$ propositional input gates $x_1, \dots, x_n, t$. Fix $\mathrm{op} \in \{\Box, \Diamond\}$, set the anchor gate $H_0 := \mathrm{op}(t)$, and for any variable $x_i$ and any already-constructed gate $H$ define:
  $$\mathrm{Gate}_{\mathrm{op}}(+i, H) \;:=\; \mathrm{op}(x_i \oplus H) \oplus \mathrm{op}(x_i), \qquad \mathrm{Gate}_{\mathrm{op}}(-i, H) \;:=\; H \oplus \mathrm{Gate}_{\mathrm{op}}(+i, H).$$
  For $j = 1, \dots, m$, construct inductively (reusing gate $H_{j-1}$ via DAG fanout $2$):
  $$H_j \;:=\; H_{j-1} \oplus \mathrm{Gate}_{\mathrm{op}}\Bigl(\overline{\ell}_{j, 1},\; \mathrm{Gate}_{\mathrm{op}}\bigl(\overline{\ell}_{j, 2},\; \mathrm{Gate}_{\mathrm{op}}(\overline{\ell}_{j, 3},\; H_{j-1})\bigr)\Bigr),$$
  where $\overline{x_i} := -i$ and $\overline{\neg x_i} := +i$. Let $C_\psi^{\mathrm{op}}$ be the DAG circuit with output gate $H_m$ (using strictly gates in $\{\mathrm{op}, \oplus\}$ plus input gates $x_1, \dots, x_n, t$; zero constants `0, 1`!). Call all gates $H_0, \dots, H_m$ and all intermediate $\mathrm{Gate}_{\mathrm{op}}(\cdot, \cdot)$ outputs the **$H$-wires** of $C_\psi^{\mathrm{op}}$.
- Define the two output circuits:
  $$\Phi_\psi^{\Box} \;:=\; \Box\!\bigl(C_\psi^{\Box}\bigr) \;\in\; \mathcal{C}_{\{\Box\}}^1(\{\oplus\}), \qquad \Phi_\psi^{\Diamond} \;:=\; H_0 \oplus \Diamond\!\bigl(H_0 \oplus C_\psi^{\Diamond}\bigr) \;\in\; \mathcal{C}_{\{\Diamond\}}^1(\{\oplus\}).$$

**Size & logspace computability.** $C_\psi^{\mathrm{op}}$ has at most $(n + 1) + 1 + 16m = n + 16m + 2$ gates ($H_0$ adds $1$ gate; each literal gadget adds at most $5$ gates, each clause adds $1$ final $\oplus$ gate). Hence $|\Phi_\psi^{\Box}| \le n + 16m + 3$ and $|\Phi_\psi^{\Diamond}| \le n + 16m + 5$. Both circuits are clearly output in deterministic logarithmic space.

---

## 3. Lemma 1 (Self-Contained Finite Model Property for $\mathbf{S4}_1$)

**Lemma 1.** *Let $\mathrm{op} \in \{\Box, \Diamond\}$ and let $\varphi \in \mathcal{F}_{\{\mathrm{op}\}}^1(\{\oplus\})$ be any modal formula. If $\varphi$ is satisfied at some world of a (possibly infinite) $\mathbf{S4}_1$-model, then $\varphi$ is satisfied at some world $w_0$ of a **finite** $\mathbf{S4}_1$-model $M' = (W', R', \xi')$ (with $|W'| \le 2^{|\mathrm{Sub}(\varphi)|}$).*

*Proof.* Let $M = (W, R, \xi)$ be an $\mathbf{S4}_1$-model with $(M, w^*) \models \varphi$, and let $\Sigma := \mathrm{Sub}(\varphi)$ be the finite set of all subformulas of $\varphi$. Define $u \sim v$ iff $\forall \alpha \in \Sigma,\, ((M, u) \models \alpha \iff (M, v) \models \alpha)$, and set $W' := W / {\sim}$ (so $|W'| \le 2^{|\Sigma|}$). Set $\xi'([u], p) := \xi(u, p)$ for each variable $p \in \Sigma$ (and $\emptyset$ otherwise); well-defined because $p \in \Sigma$. Define $R' \subseteq W' \times W'$ by:
- If $\mathrm{op} = \Box$: $[u] \mathbin{R'} [v] \iff \forall \Box\alpha \in \Sigma,\; ((M, u) \models \Box\alpha \implies (M, v) \models \Box\alpha)$.
- If $\mathrm{op} = \Diamond$: $[u] \mathbin{R'} [v] \iff \forall \Diamond\alpha \in \Sigma,\; ((M, v) \models \Diamond\alpha \implies (M, u) \models \Diamond\alpha)$.

Both definitions are well-defined (since every $\mathrm{op}\,\alpha \in \Sigma$), **reflexive**, and **transitive** (directly from reflexivity and transitivity of $\implies$), so $(W', R')$ is a finite $\mathbf{S4}_1$-frame. Moreover, $u R v \implies [u] R' [v]$:
- for $\Box$: if $(M, u) \models \Box\alpha$ and $u R v$, then for every $z \in R(v)$ transitivity gives $u R z$, so $(M, z) \models \alpha$, hence $(M, v) \models \Box\alpha$;
- for $\Diamond$: if $(M, v) \models \Diamond\alpha$ and $u R v$, then $\exists z \in R(v)$ with $(M, z) \models \alpha$; transitivity gives $u R z$, so $(M, u) \models \Diamond\alpha$.

We verify $(M', [u]) \models \alpha \iff (M, u) \models \alpha$ for all $\alpha \in \Sigma$ and $u \in W$ by structural induction on $\alpha$:
- Variables $p$ and $\alpha_1 \oplus \alpha_2$: immediate from $\xi'$ and the IH.
- $\alpha = \Box\beta$: $(\Leftarrow)$ If $(M, u) \models \Box\beta$ and $[u] R' [v]$, then $(M, v) \models \Box\beta$ by definition of $R'$, hence $(M, v) \models \beta$ by reflexivity of $R$, hence $(M', [v]) \models \beta$ by IH; so $(M', [u]) \models \Box\beta$. $(\Rightarrow)$ Contrapositively, if $(M, u) \not\models \Box\beta$, pick $v \in R(u)$ with $(M, v) \not\models \beta$; then $[u] R' [v]$ and $(M', [v]) \not\models \beta$ by IH, so $(M', [u]) \not\models \Box\beta$.
- $\alpha = \Diamond\beta$: $(\Leftarrow)$ If $(M, u) \models \Diamond\beta$, pick $v \in R(u)$ with $(M, v) \models \beta$; then $[u] R' [v]$ and $(M', [v]) \models \beta$ by IH, so $(M', [u]) \models \Diamond\beta$. $(\Rightarrow)$ Contrapositively, if $(M, u) \not\models \Diamond\beta$ and $[u] R' [v]$, then $(M, v) \not\models \Diamond\beta$ by definition of $R'$, hence $(M, v) \not\models \beta$ by reflexivity of $R$, hence $(M', [v]) \not\models \beta$ by IH; so $(M', [u]) \not\models \Diamond\beta$.

Taking $w_0 := [w^*]$ yields $(M', w_0) \models \varphi$. $\square$

---

## 4. Correctness of Both Reductions ($\psi \in \mathrm{3\text{-}SAT} \iff \Phi_\psi^{\mathrm{op}} \in \mathrm{CM\text{-}SAT}_{\mathbf{S4}}^{\{\mathrm{op}\}}(1, \{\oplus\})$)

Let $M' = (W', R', \xi')$ be any finite $\mathbf{S4}_1$-model. For a gate/formula $\gamma$ and world $w \in W'$, write $\gamma(w) \in \{0, 1\}$ for its truth value at $(M', w)$.

**Lemma 2 (Sink-cluster evaluation of $C_\psi^{\mathrm{op}}$, $m \ge 1$).** *Let $K \subseteq W'$ be nonempty and let $Z \subseteq W'$ be disjoint from $K$ such that $R'(u) = K \sqcup Z$ for every $u \in K$. Assume that every $H$-wire $H$ of $C_\psi^{\mathrm{op}}$ satisfies $H(v) = 0$ for all $v \in Z$, and that $H_0(u) = h_0 \in \{0, 1\}$ is constant across all $u \in K$.*
1. *If $h_0 = 0$, then $C_\psi^{\mathrm{op}}(u) = 0$ for every $u \in K$.*
2. *If $h_0 = 1$, define for each $i \in \{1, \dots, n\}$:*
   $$g_i \;:=\; \begin{cases} 1 & \text{if } x_i \text{ is constant on } K \text{ AND } (\mathrm{op} = \Box \text{ or } \forall v \in Z,\, x_i(v) = 0), \\ 0 & \text{otherwise.} \end{cases}$$
   *Assume in addition that if $\mathrm{op} = \Box$ then $Z = \emptyset$. Then $C_\psi^{\mathrm{op}}(u) = \psi(g_1, \dots, g_n)$ for every $u \in K$.*

*Proof.* First observe that for any $H$-wire $H$ that is constant on $K$ (say $H(u) = h \in \{0, 1\}$ for all $u \in K$) and satisfies $H|_Z \equiv 0$, we claim $\mathrm{Gate}_{\mathrm{op}}(+i, H)(u) = g_i \land h$ for all $u \in K$ (in case (1), read $g_i$ arbitrarily since $h = 0$):
- If $h = 0$: then $H(w) = 0$ for all $w \in K \sqcup Z = R'(u)$, so $(x_i \oplus H)(w) = x_i(w)$ on all of $R'(u)$. Thus $\mathrm{op}(x_i \oplus H)(u) = \mathrm{op}(x_i)(u)$, so $\mathrm{Gate}_{\mathrm{op}}(+i, H)(u) = 0 = g_i \land 0$.
- If $h = 1$: then $(x_i \oplus H)(w) = 1 - x_i(w)$ for $w \in K$, and $(x_i \oplus H)(w) = x_i(w)$ for $w \in Z$.
  - For $\mathrm{op} = \Box$ (with $Z = \emptyset$, so $R'(u) = K$): $\Box(x_i)(u) = 1 \iff x_i \equiv 1$ on $K$, and $\Box(1 - x_i)(u) = 1 \iff x_i \equiv 0$ on $K$. These two events are disjoint, so their XOR equals $1$ iff $x_i$ is constant on $K$, i.e., $g_i$.
  - For $\mathrm{op} = \Diamond$ (with $R'(u) = K \sqcup Z$):
    - If $\exists v \in Z$ with $x_i(v) = 1$: then $x_i(v) = 1$ and $(x_i \oplus H)(v) = 1$, so $\Diamond(x_i \oplus H)(u) = \Diamond(x_i)(u) = 1$, giving XOR $= 0 = g_i$.
    - If $x_i|_Z \equiv 0$ and $x_i$ takes both $0$ and $1$ on $K$: then $1 - x_i$ also takes $1$ on $K$, so $\Diamond(x_i \oplus H)(u) = \Diamond(x_i)(u) = 1$, giving XOR $= 0 = g_i$.
    - If $x_i|_Z \equiv 0$ and $x_i|_K \equiv 0$: then $\Diamond(x_i \oplus H)(u) = 1$ and $\Diamond(x_i)(u) = 0$, giving XOR $= 1 = g_i$.
    - If $x_i|_Z \equiv 0$ and $x_i|_K \equiv 1$: then $\Diamond(x_i \oplus H)(u) = 0$ and $\Diamond(x_i)(u) = 1$, giving XOR $= 1 = g_i$.

Hence in every case $\mathrm{Gate}_{\mathrm{op}}(+i, H)|_K \equiv g_i \land h$, and consequently $\mathrm{Gate}_{\mathrm{op}}(-i, H)|_K \equiv h \oplus (g_i \land h) = (1 - g_i) \land h$. By structural induction on $j = 0, 1, \dots, m$:
- In case (1) ($h_0 = 0$), every $H$-wire evaluates to $0$ across $K$, so $C_\psi^{\mathrm{op}}|_K = H_m|_K \equiv 0$.
- In case (2) ($h_0 = 1$), each $H_j$ is constant on $K$ with value $h_j \in \{0, 1\}$ satisfying
  $$h_j = h_{j-1} \oplus \bigl(\overline{\ell}_{j, 1}(g) \land \overline{\ell}_{j, 2}(g) \land \overline{\ell}_{j, 3}(g) \land h_{j-1}\bigr) = h_{j-1} \land \bigl(\ell_{j, 1}(g) \lor \ell_{j, 2}(g) \lor \ell_{j, 3}(g)\bigr).$$
  Thus $C_\psi^{\mathrm{op}}(u) = H_m(u) = h_m = \psi(g_1, \dots, g_n)$ for every $u \in K$. $\square$

### Completeness ($\psi \in \mathrm{3\text{-}SAT} \implies \Phi_\psi^{\mathrm{op}}$ is $\mathbf{S4}_1$-satisfiable)

Let $\alpha : \{x_1, \dots, x_n\} \to \{0, 1\}$ satisfy $\psi$. Take the `2`-world $\mathbf{S5}_1$ (hence $\mathbf{S4}_1$) model $M = (W, R, \xi)$ with $W = \{w_0, w_1\}$, $R = W \times W$, $t(w_0) = t(w_1) = 1$, and $x_i(w_0) = 0$, $x_i(w_1) = 1 - \alpha(x_i)$ for $i = 1, \dots, n$. Apply Lemma 2(2) with $K = W$ and $Z = \emptyset$: we have $H_0 = \mathrm{op}(t) \equiv 1$ on $W$, and $x_i$ is constant on $W$ iff $\alpha(x_i) = 1$, so $g_i = \alpha(x_i)$. Hence $C_\psi^{\mathrm{op}}(w_0) = C_\psi^{\mathrm{op}}(w_1) = \psi(\alpha) = 1$. Therefore:
- $(M, w_0) \models \Box(C_\psi^{\Box}) = \Phi_\psi^{\Box}$;
- $(M, w_0) \models H_0 \oplus \Diamond(H_0 \oplus C_\psi^{\Diamond}) = \Phi_\psi^{\Diamond}$ (since $H_0(w_0) = 1$ and $H_0 \oplus C_\psi^{\Diamond} = 1 \oplus 1 = 0$ on all of $W$).

### Soundness ($\Phi_\psi^{\mathrm{op}}$ is $\mathbf{S4}_1$-satisfiable $\implies \psi \in \mathrm{3\text{-}SAT}$)

By `0804.2729` Def. 2.2 (`L231–239`) and Lemma 1 applied to the formula expansion of $\Phi_\psi^{\mathrm{op}}$, there exists a **finite** $\mathbf{S4}_1$-model $M' = (W', R', \xi')$ and a world $w_0 \in W'$ with $(M', w_0) \models \Phi_\psi^{\mathrm{op}}$. Recall that in any finite preorder $(A, R'|_A)$ with $A \subseteq W'$ nonempty, partitioning $A$ by mutual reachability $u \approx v \iff (u R' v \land v R' u)$ yields a finite nonempty quotient poset, which necessarily possesses a maximal element (sink SCC) $K \subseteq A$ satisfying: $K \ne \emptyset$, $K \times K \subseteq R'$, and $\forall u \in K,\, \forall v \in A,\, (u R' v \implies v \in K)$.

- **Case $\mathrm{op} = \Box$:** Take a sink SCC $K$ of $A := R'(w_0)$ (nonempty since $w_0 \in R'(w_0)$ by reflexivity). For every $u \in K$, transitivity gives $R'(u) \subseteq R'(w_0) = A$, so maximality of $K$ in $A$ gives $R'(u) = K$ (i.e., $Z = \emptyset$). Since $H_0 = \Box(t)$ and $R'(u) = K$ for all $u \in K$, $H_0$ takes a constant value $h_0 \in \{0, 1\}$ on $K$. Pick any $u^* \in K$. Because $(M', w_0) \models \Box(C_\psi^{\Box})$ and $w_0 R' u^*$, we have $C_\psi^{\Box}(u^*) = 1$. By Lemma 2(1), $h_0$ cannot be $0$, so $h_0 = 1$. By Lemma 2(2), $1 = C_\psi^{\Box}(u^*) = \psi(g_1, \dots, g_n)$, so $\psi \in \mathrm{3\text{-}SAT}$!

- **Case $\mathrm{op} = \Diamond$:**
  - *Zero-propagation claim:* If $v \in W'$ has $H_0(v) = 0$, then for every $w \in R'(v)$ we have $H_0(w) = 0$ and $H(w) = 0$ for every $H$-wire $H$ of $C_\psi^{\Diamond}$. *Proof:* $H_0(v) = \Diamond(t)(v) = 0$ implies $t \equiv 0$ on $R'(v)$; by transitivity, $R'(w) \subseteq R'(v)$ for all $w \in R'(v)$, so $H_0(w) = 0$. Now induct on every $H$-wire: if $H \equiv 0$ on $R'(v)$, then for any $w \in R'(v)$ we have $H|_{R'(w)} \equiv 0$ (again by transitivity), so $\Diamond(x_i \oplus H)(w) = \Diamond(x_i)(w)$ and $\mathrm{Gate}_{\Diamond}(+i, H)(w) = 0$; gates $\mathrm{Gate}_{\Diamond}(-i, H) = H \oplus \mathrm{Gate}_{\Diamond}(+i, H)$ and $H_j = H_{j-1} \oplus \mathrm{inner}$ evaluate to $0 \oplus 0 = 0$. $\square$
  - Now if $H_0(w_0) = 0$, then the zero-propagation claim gives $H_0 \equiv 0$ and $C_\psi^{\Diamond} \equiv 0$ on $R'(w_0)$, forcing $\Phi_\psi^{\Diamond}(w_0) = 0 \oplus \Diamond(0)(w_0) = 0$, contradicting $(M', w_0) \models \Phi_\psi^{\Diamond}$. Hence $H_0(w_0) = 1$, which together with $\Phi_\psi^{\Diamond}(w_0) = 1$ forces $\Diamond(H_0 \oplus C_\psi^{\Diamond})(w_0) = 0$, i.e., $H_0(v) = C_\psi^{\Diamond}(v)$ for every $v \in R'(w_0)$.
  - Let $S := \{v \in R'(w_0) : H_0(v) = 1\}$. Since $w_0 \in S$ (by reflexivity), $S$ is nonempty and finite. Take a sink SCC $K$ of $S$, fix any $u^* \in K$, and define $Z := R'(u^*) \setminus S$. For every $u \in K$, mutual reachability and transitivity yield $R'(u) = R'(u^*)$; moreover, $R'(u^*) \subseteq R'(w_0)$, and maximality of $K$ in $S$ gives $R'(u^*) \cap S = K$, so $R'(u) = K \sqcup Z$ for every $u \in K$.
  - Every $v \in Z$ lies in $R'(w_0) \setminus S$, so $H_0(v) = 0$, and by the zero-propagation claim (plus reflexivity $v \in R'(v)$) every $H$-wire satisfies $H(v) = 0$ for all $v \in Z$. Also $H_0(u) = 1$ for all $u \in K \subseteq S$.
  - By Lemma 2(2), $C_\psi^{\Diamond}(u^*) = \psi(g_1, \dots, g_n)$. Since $u^* \in K \subseteq S$, we have $C_\psi^{\Diamond}(u^*) = H_0(u^*) = 1$, so $\psi \in \mathrm{3\text{-}SAT}$! $\square$

---

## 5. Dual Tautology Result (`Part 2`: $\mathrm{CM\text{-}TAUT}_{\mathbf{S4}}^M(k, B)$)

- **Case $[B] = \mathcal{L}$:** Since $1 \in [B]$ and $\{\oplus\} \subseteq [B]$, by `0804.2729` Lemma `lemma:classes work multi-modal` (`L359–361`) and Proposition `prop:trivial reductions` (`L269`) it suffices to show $\mathrm{CM\text{-}TAUT}_{\mathbf{S4}}^{\{\mathrm{op}\}}(1, \{\oplus, 1\})$ is $\mathbf{coNP}$-hard for each $\mathrm{op} \in \{\Box, \Diamond\}$. Given a 3-CNF $\psi$, output $1 \oplus \Phi_\psi^{\mathrm{op}} \in \mathcal{C}_{\{\mathrm{op}\}}^1(\{\oplus, 1\})$ (computed in logspace). Then $1 \oplus \Phi_\psi^{\mathrm{op}}$ holds at every world of every $\mathbf{S4}_1$-model iff $\Phi_\psi^{\mathrm{op}}$ is $\mathbf{S4}_1$-unsatisfiable iff $\psi \notin \mathrm{3\text{-}SAT}$ (equivalently, apply `0804.2729` §5 duality `L990–1023`, noting $\dual{\mathcal{L}} = \mathcal{L}$). Membership in $\mathbf{PSPACE}$ follows from $\mathrm{CM\text{-}SAT}_{\mathbf{S4}}^M(k, B \cup \{1\}) \in \mathbf{PSPACE}$ (`th:circuit-to-formula`, `L462–465`).
- **Case $[B] = \mathcal{L}_0$:** Since $\mathcal{L}_0 \subseteq \mathcal{R}_0$, every Boolean function $f \in B$ satisfies $f(0, \dots, 0) = 0$. On the reflexive singleton model with every propositional variable set to $0$, induction on the circuit gives $C \mapsto 0$ (since $\Box(0) = \Diamond(0) = 0$). Hence no circuit in $\mathcal{C}_M^k(B)$ is an $\mathbf{S4}_k$-tautology, so $\mathrm{CM\text{-}TAUT}_{\mathbf{S4}}^M(k, B) = \emptyset \in \mathbf{P}$. (By `0804.2729` §5 duality `L990–1023`, $\dual{\mathcal{L}_0} = \mathcal{L}_1$, so Part 1 equivalently proves that $\mathrm{CM\text{-}TAUT}_{\mathbf{S4}}^M(k, B')$ is $\mathbf{coNP}$-hard for every finite $B'$ with $[B'] = \mathcal{L}_1$, while $\mathrm{CM\text{-}SAT}_{\mathbf{S4}}^M(k, B')$ is universal by `corollary:r1 and d satisfiable and in p`.) $\square$

---

## 6. Arbitrary Bases $[B] \in \{\mathcal{L}, \mathcal{L}_0\}$

By `0804.2729` Lemma `lemma:classes work multi-modal` (`L359–361`), for every finite $B$ with $[B] \in \{\mathcal{L}, \mathcal{L}_0\}$, we have $\{\oplus, 0\} \subseteq [B]$ (noting $0$ is computed as a constant-$0$ gate if $0 \in B$, or as $f_0(v, \dots, v)$ for a single dummy input variable $v$ and an even-support linear $f_0 \in [B]$ with $c_{f_0} = 0$, reused via DAG fanout). Replacing each $\oplus$-gate in $\Phi_\psi^{\mathrm{op}}$ by a fixed constant-size $B$-circuit computing $x \oplus y$ (using that shared $0$-wire if needed) yields an $\mathbf{S4}_1$-equivalent circuit in $\mathcal{C}_{\{\mathrm{op}\}}^1(B)$ computable in logspace. Proposition `prop:trivial reductions` (`L269`) lifts $\mathbf{NP}$-hardness to all $k \ge 1$ and all $M \supseteq \{\mathrm{op}\}$. $\blacksquare$
