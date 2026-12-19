# The Final `2/60` Cells of `LMCS 2009`: $\mathrm{SAT}(\{\mathsf{G}\}, \mathcal{L}_0)$ and $\mathrm{SAT}(\{\mathsf{G}, \mathsf{X}\}, \mathcal{L}_0)$ Are $\mathsf{NP}$-Complete

## Main Theorem

Let $\mathcal{L}_0 := [\{\oplus\}]$ and $\mathcal{L} := [\{\oplus, 1\}]$ be the two linear Post clones in Bauland, Schneider, Schnoor, Schnoor, and Vollmer (*The Complexity of Generalized Satisfiability for Linear Temporal Logic*, `ECCC TR06-153`, 2006; *FoSSaCS* 2007, `doi:10.1007/978-3-540-71389-0_5`; *LMCS* **5**(1):1, 2009, `doi:10.2168/LMCS-5(1:1)2009`; `arXiv:0812.4848v3`). Recall that a structure is $S = (s, V, \xi)$ with $s = (s_t)_{t \in \mathbb{N}}$, and $\varphi \in \mathrm{SAT}(M, B)$ iff there exist $S$ and $q \in \mathbb{N}$ such that $(S, s_q) \models \varphi$, where $(S, s_t) \models \mathsf{G}\alpha \iff \forall r \ge t,\, (S, s_r) \models \alpha$.

**Theorem 1.** *For every finite set of Boolean functions $B$ with $[B] = \mathcal{L}_0$ and every $M \in \{\{\mathsf{G}\}, \{\mathsf{G}, \mathsf{X}\}\}$, $\mathrm{SAT}(M, B)$ is **$\mathsf{NP}$-complete**.*

*(Together with Report `#158`, Report `#233`, Report `#234`, `targets/bauland-0812.4848-pure-s-l0/`, and `scout-5`'s pure `L({U}, {⊕})` target, this completes **all `60/60` (`100%`)** of the affine LTL cells left open in `LMCS 2009` Table 3 — every single cell in the entire Post's lattice for LTL satisfiability is now classified as $\mathsf{P}$, $\mathsf{NP}$-complete, or $\mathsf{PSPACE}$-complete!)*

---

## Proof

**Upper bounds.** $\mathrm{SAT}(\{\mathsf{G}\}, B) \in \mathsf{NP}$ is Lemma 3.1(2) of `arXiv:0812.4848v3`. $\mathrm{SAT}(\{\mathsf{G}, \mathsf{X}\}, B) \subseteq \mathrm{SAT}(\{\mathsf{G}, \mathsf{X}\}, \mathcal{L}) \in \mathsf{NP}$ is Theorem 1.1 of our earlier Report `#158` (`targets/bauland-0812.4848-ltl-sat-affine/PROOF.md`, verified via monotone-$\mathsf{F}$ breakpoint cluster decomposition and $\mathbb{F}_2$-affine transition-subspace repeated squaring).

**Hardness.** It suffices to give a deterministic polynomial-time (in fact linear literal tree size $O_B(m)$) many-one reduction from `3-SAT` to $\mathrm{SAT}(\{\mathsf{G}\}, B)$ for every finite $B$ with $[B] = \mathcal{L}_0$. We first work over $\{\oplus\}$ (zero constants, zero $\mathsf{F}, \mathsf{X}, \mathsf{U}, \mathsf{S}$).

Fix any infinite structure $S = (s, V, \xi)$. Identify a formula $\alpha$ with its Boolean sequence $t \mapsto \alpha(t) \in \{0, 1\}$. Call $\alpha$ **monotone non-decreasing** if either $\alpha \equiv 0^\omega$ or there exists a (unique) $a \in \mathbb{N}$ such that $\alpha(t) = 1 \iff t \ge a$ (written $\alpha = 0^a 1^\omega$). Note that for *every* formula $\beta$ (with no ultimate periodicity assumption!), $\mathsf{G}\beta$ is monotone non-decreasing (with $\mathsf{G}\beta \equiv 0^\omega$ if $\{r : \beta(r) = 0\}$ is infinite, and $\mathsf{G}\beta = 0^{1 + \max\{r : \beta(r) = 0\}} 1^\omega$ if finite and nonempty, or $1^\omega$ if empty).

**Lemma 1 (Monotone absorption).** *For any two monotone non-decreasing sequences $Q, C$ on $S$, the sequence $C \oplus \mathsf{G}(Q \oplus C)$ is again monotone non-decreasing, and equals:*
$$C \oplus \mathsf{G}(Q \oplus C) \;=\; \begin{cases} 0^\omega & \text{if } Q \equiv 0^\omega, \\ Q & \text{if } C \equiv 0^\omega, \\ C & \text{if } Q \not\equiv 0^\omega \text{ and } C \not\equiv 0^\omega. \end{cases}$$

*Proof.*
- If $Q \equiv 0^\omega$: $C \oplus \mathsf{G}(C) = C \oplus C \equiv 0^\omega$ (since $C$ is monotone non-decreasing, $\mathsf{G}(C) = C$).
- If $C \equiv 0^\omega$: $0^\omega \oplus \mathsf{G}(Q) = \mathsf{G}(Q) = Q$ (since $Q$ is monotone non-decreasing).
- If $Q = 0^a 1^\omega$ and $C = 0^b 1^\omega$ ($a, b \in \mathbb{N}$): if $a = b$, then $Q \oplus C \equiv 0^\omega$; if $a \ne b$, then $(Q \oplus C)(t) = 0$ for all $t \ge \max(a, b)$. In both cases $\mathsf{G}(Q \oplus C) \equiv 0^\omega$, so $C \oplus \mathsf{G}(Q \oplus C) = C$.

In every case the output is $0^\omega$, $Q$, or $C$, hence monotone non-decreasing. $\square$

**Lemma 2 (Linear $O(m)$ pure-$\{\mathsf{G}, \oplus\}$ conjunction).** *Let $C_0, \dots, C_m$ ($m \ge 0$) be any monotone non-decreasing formulas, and let $z_0$ be a fresh variable. Define*
$$Q_{-1} \;:=\; z_0 \oplus \mathsf{G}(z_0), \qquad Q_j \;:=\; C_j \oplus \mathsf{G}(Q_{j-1} \oplus C_j) \quad (0 \le j \le m), \qquad \mathrm{Top} \;:=\; Q_m \oplus \mathsf{G}(Q_m).$$
1. *(Soundness)* *If $(S, s_0) \models \mathrm{Top}$, then $C_j \not\equiv 0^\omega$ for every $j \in \{0, \dots, m\}$.*
2. *(Completeness)* *If $C_j \equiv 1^\omega$ for every $j \in \{0, \dots, m\}$, then setting $z_0(t) := \mathbf{1}_{t = 0}$ yields $(S, s_0) \models \mathrm{Top}$.*
3. *(Linear tree size)* *If $\mathrm{size}(C_j) \le c$ for every $j$, then the literal tree size satisfies $\mathrm{size}(\mathrm{Top}) \le (4c + 6)(m + 1) + 10 = O(m)$.*

*Proof.*
(1) Suppose for contradiction that $C_j \equiv 0^\omega$ for some $j \in \{0, \dots, m\}$. Then $Q_j = 0^\omega \oplus \mathsf{G}(Q_{j-1}) = \mathsf{G}(Q_{j-1})$, which is monotone non-decreasing! By induction on $r = j, j + 1, \dots, m$ using Lemma 1 (since each $C_{r+1}$ is monotone non-decreasing), $Q_m$ is monotone non-decreasing. Hence $\mathsf{G}(Q_m) = Q_m$, so $\mathrm{Top} = Q_m \oplus Q_m \equiv 0^\omega$, contradicting $(S, s_0) \models \mathrm{Top}$.
(2) With $z_0 = 1\,0^\omega$, we have $\mathsf{G}(z_0) \equiv 0^\omega$, so $Q_{-1} = 1\,0^\omega$. By induction on $j = 0, \dots, m$, $Q_{j-1} \oplus C_j = 1\,0^\omega \oplus 1^\omega = 0\,1^\omega$, so $\mathsf{G}(Q_{j-1} \oplus C_j) = 0\,1^\omega$, hence $Q_j = 1^\omega \oplus 0\,1^\omega = 1\,0^\omega$. Finally $\mathsf{G}(Q_m) \equiv 0^\omega$, so $\mathrm{Top}(0) = Q_m(0) \oplus 0 = 1$.
(3) In $Q_j = C_j \oplus \mathsf{G}(Q_{j-1} \oplus C_j)$, $Q_{j-1}$ occurs **once** and $C_j$ occurs **twice**, so $\mathrm{size}(Q_j) = \mathrm{size}(Q_{j-1}) + 2\,\mathrm{size}(C_j) + 3 \le \mathrm{size}(Q_{j-1}) + 2c + 3$. With $\mathrm{size}(Q_{-1}) = 4$ and $\mathrm{size}(\mathrm{Top}) = 2\,\mathrm{size}(Q_m) + 2$, we obtain $\mathrm{size}(\mathrm{Top}) \le (4c + 6)(m + 1) + 10$. $\square$

### Reduction `3-SAT` $\le_m^p \mathrm{SAT}(\{\mathsf{G}\}, \{\oplus\})$

Given a 3-CNF $\psi = \bigwedge_{j=1}^m (\ell_{j, 1} \lor \ell_{j, 2} \lor \ell_{j, 3})$ over variables $x_1, \dots, x_n$ (assume $m \ge 1$; if $m = 0$, output $x_1$; if an empty clause appears in generalized CNF, encode it as $\mathsf{G}(u \oplus u)$):
- Introduce fresh variables $u$, $x_1, \dots, x_n$, $z_0$, and $\{a_{j, r} : 1 \le j \le m,\, 1 \le r \le 3\}$.
- Set $C_0 := \mathsf{G}(u)$, and define literal gadgets $L(x_i) := \mathsf{G}(x_i)$ and $L(\neg x_i) := \mathsf{G}(u) \oplus \mathsf{G}(x_i)$.
- For each clause $j \in \{1, \dots, m\}$, set
  $$C_j \;:=\; \mathsf{G}\!\left(\bigoplus_{r=1}^{3} \Bigl(\mathsf{G}(a_{j,r}) \;\oplus\; \mathsf{G}\bigl(L(\ell_{j,r}) \oplus a_{j,r}\bigr)\Bigr)\right).$$
- Notice every $C_j$ ($0 \le j \le m$) is of the form $\mathsf{G}(\cdot)$, hence monotone non-decreasing, and has constant size $\le 36$ (each literal has size $\le 5$, each summand has size $\le 11$, sum has size $\le 35$, outer $\mathsf{G}$ gives $\le 36$). Output $\Phi_\psi := \mathrm{Top}(C_0, C_1, \dots, C_m; z_0) \in \mathcal{L}(\{\mathsf{G}\}, \{\oplus\})$. Its literal tree size is $\le 150(m + 1) + 10 = O(m)$, computable in deterministic logspace/polytime.

**Correctness ($\psi \in \mathrm{3\text{-}SAT} \iff \Phi_\psi \in \mathrm{SAT}(\{\mathsf{G}\}, \{\oplus\})$).**
- **($\Leftarrow$ Soundness):** Suppose $(S, s_q) \models \Phi_\psi$ for some structure $S$ and $q \in \mathbb{N}$. Because $\Phi_\psi$ uses only $\mathsf{G}$ and $\oplus$ (no past operator $\mathsf{S}$), replacing $S$ by the suffix $(s_{q+t})_{t \in \mathbb{N}}$ yields $(S', s_0) \models \Phi_\psi$. Work on $S'$. By Lemma 2(1), $C_j \not\equiv 0^\omega$ for every $j \in \{0, \dots, m\}$.
  - From $C_0 = \mathsf{G}(u) \not\equiv 0^\omega$, there exists $T_u \in \mathbb{N}$ such that $\mathsf{G}(u)(t) = 1$ for all $t \ge T_u$.
  - For each $i \in \{1, \dots, n\}$, since $\mathsf{G}(x_i)$ is monotone non-decreasing, there exist $v_i \in \{0, 1\}$ and $T_{x_i} \in \mathbb{N}$ such that $\mathsf{G}(x_i)(t) = v_i$ for all $t \ge T_{x_i}$ (taking $v_i = 0, T_{x_i} = 0$ if $\mathsf{G}(x_i) \equiv 0^\omega$).
  - Set $T_0 := \max(\{T_u\} \cup \{T_{x_i} : 1 \le i \le n\})$. For every $t \ge T_0$, we have $\mathsf{G}(u)(t) = 1$ and $\mathsf{G}(x_i)(t) = v_i$, so $L(x_i)(t) = v_i$ and $L(\neg x_i)(t) = 1 - v_i$.
  - We claim the Boolean assignment $v = (v_1, \dots, v_n)$ satisfies every clause $j \in \{1, \dots, m\}$. Suppose for contradiction that clause $j$ is falsified by $v$. Then for every $r \in \{1, 2, 3\}$ and every $t \ge T_0$, we have $L(\ell_{j, r})(t) = 0$, hence $(L(\ell_{j, r}) \oplus a_{j, r})(t) = a_{j, r}(t)$ for all $t \ge T_0$, hence $\mathsf{G}(L(\ell_{j, r}) \oplus a_{j, r})(t) = \mathsf{G}(a_{j, r})(t)$ for all $t \ge T_0$ (as $\mathsf{G}$ at $t \ge T_0$ inspects only $[t, \infty) \subseteq [T_0, \infty)$). Thus every summand cancels to $0$ on $[T_0, \infty)$, so the inner sum $\sigma_j(t) = 0$ for all $t \ge T_0$. Consequently, for *every* $t \in \mathbb{N}$ (both $t \ge T_0$ and $t < T_0$), there exists $t' = \max(t, T_0) \ge t$ with $\sigma_j(t') = 0$, forcing $C_j(t) = \mathsf{G}(\sigma_j)(t) = 0$! Hence $C_j \equiv 0^\omega$, contradicting $C_j \not\equiv 0^\omega$. Thus $v \models \psi$!
- **($\Rightarrow$ Completeness):** Suppose $\alpha : \{1, \dots, n\} \to \{0, 1\}$ satisfies $\psi$. Define $S$ by:
  - $u(t) := 1$ for all $t \in \mathbb{N}$ (so $C_0 = \mathsf{G}(u) \equiv 1^\omega$);
  - $x_i(t) := \alpha(x_i)$ for all $t \in \mathbb{N}$ (so $L(\ell_{j, r}) \equiv \alpha(\ell_{j, r})^\omega$ everywhere);
  - For each clause $j \in \{1, \dots, m\}$, pick one index $r^* \in \{1, 2, 3\}$ with $\alpha(\ell_{j, r^*}) = 1$, and set $a_{j, r^*}(t) := 1$ for all $t \in \mathbb{N}$. Then summand $r^*$ evaluates to $\mathsf{G}(1^\omega) \oplus \mathsf{G}(1^\omega \oplus 1^\omega) = 1^\omega \oplus 0^\omega = 1^\omega$. For each $r \ne r^*$, set $a_{j, r}(t) := 0$ if $\alpha(\ell_{j, r}) = 0$, and $a_{j, r}(t) := t \bmod 2$ (i.e., $(01)^\omega$) if $\alpha(\ell_{j, r}) = 1$. Then for every $r \ne r^*$, the summand $\mathsf{G}(a_{j, r}) \oplus \mathsf{G}(L(\ell_{j, r}) \oplus a_{j, r})$ equals $0^\omega$ (when $\alpha(\ell_{j, r}) = 0$, both terms are $\mathsf{G}(0^\omega) = 0^\omega$; when $\alpha(\ell_{j, r}) = 1$, both $a_{j, r}$ and $1^\omega \oplus a_{j, r}$ alternate $0$ and $1$ infinitely often, so both $\mathsf{G}$-terms are $0^\omega$). Hence $C_j = \mathsf{G}(1^\omega) \equiv 1^\omega$ for every $j \in \{1, \dots, m\}$.
  - Set $z_0(t) := \mathbf{1}_{t = 0}$. By Lemma 2(2), $(S, s_0) \models \Phi_\psi$! $\square$

**Arbitrary finite bases $B$ with $[B] = \mathcal{L}_0$.** By the Read-Once `XOR` Lemma: since $\mathcal{L}_0 \subseteq \mathcal{R}_0$, every $f \in B$ is linear of the form $f(y_1, \dots, y_d) = \bigoplus_{i \in S_f} y_i$ ($c_f = 0$). Because $[B] = \mathcal{L}_0$ contains $\oplus$, $B$ must contain some $h$ with $|S_h| \ge 2$ (else $[B] \subseteq \mathcal{I}_0$). If some $h \in B$ has $|S_h| \ge 2$ even, then $Z := h(v, \dots, v) \equiv 0$ (for one fresh dummy variable $v$), and placing $x, y$ at two distinct positions $p, q \in S_h$ and $Z$ at all remaining positions defines a strictly read-once $g(x, y) \equiv x \oplus y$ in $x, y$. Otherwise, every $h \in B$ with $|S_h| \ge 2$ has $|S_h| \ge 3$ odd; then $B$ must also contain a constant-$0$ function $c$ of some arity $k \ge 0$ (else every function in $B$ is $1$-reproducing, so $[B] \subseteq \mathcal{L}_0 \cap \mathcal{R}_1 \subsetneq \mathcal{L}_0$), and placing $x, y$ at two distinct positions $p, q \in S_h$ and $c(v, \dots, v) \equiv 0$ at all remaining positions defines a strictly read-once $g(x, y) \equiv x \oplus y$ in $x, y$. Replacing every $\oplus$ in $\Phi_\psi$ by $g(\cdot, \cdot)$ yields an $\mathcal{L}(\{\mathsf{G}\}, B)$-formula of literal tree size $O_B(m)$ with identical semantics! Hence `3-SAT` $\le_m^p \mathrm{SAT}(\{\mathsf{G}\}, B) \le_m^p \mathrm{SAT}(\{\mathsf{G}, \mathsf{X}\}, B)$, proving both fragments are $\mathsf{NP}$-complete! $\blacksquare$

---

## Verification

`verify.py` (exact `int` + `z3`, AST-checked zero floats/complex and zero true divisions, `.venv/bin/python -B -W error -u`) verifies:
1. Lemma 1 (Monotone Absorption) on all $49$ pairs of monotone sequences on $L = 6$.
2. Lemma 2 (Linear $O(m)$ Conjunction) via `Z3` UNSAT-to-cheat across **all** lasso loops `ls = 0..5` for `m = 1..5`.
3. Full end-to-end literal **pure $\mathcal{L}(\{\mathsf{G}\}, \{\oplus\})$** AST evaluation (`ops == {'G', 'v', 'x'}`, zero `F, X, U, S, 0, 1`!) across **all** lasso loops `ls = 0..4` on $8$ YES/NO `3-SAT` instances (matching exact brute-force truth!).
4. Exact linear literal tree size $\le 160m + 160$ (no DAG sharing needed!) for `m = 1..64`.
5. Exhaustive Read-Once `XOR` Lemma verification for all $[B] = \mathcal{L}_0$ affine bases of arity $\le 4$.
