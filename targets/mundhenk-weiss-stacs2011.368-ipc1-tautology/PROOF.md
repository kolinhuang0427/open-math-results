# Exact Complexity of One-Variable Intuitionistic Logic Tautology and `EqRNformula`: Complete for $\mathsf{NC}^1$

**Target:** `mundhenk-weiss-stacs2011.368-ipc1-tautology`  
**Primary source:** Martin Mundhenk and Felix Weiß, *The model checking problem for propositional intuitionistic logic with one variable is $\mathrm{AC}^1$-complete*, STACS 2011, LIPIcs Vol. 9, pp. 368–379 (`doi:10.4230/LIPIcs.STACS.2011.368`, §7 p. 378), and extended version *The model checking problem for intuitionistic propositional logic with one variable is $\mathrm{AC}^1$-complete*, `arXiv:1012.3828v3` (§2 p. 2, §3 pp. 3–7, §6 Theorem 6.3(2) p. 17, Appendix A p. 19).  
**Result status:** Full settlement — closes the exact open question of Mundhenk–Weiß (STACS 2011 §7 p. 378 / `1012.3828v3` Theorem 6.3(2) p. 17) completely.

---

## Main Theorem

**Theorem 1.** *In standard parenthesized formula encoding, both the validity (tautology) problem $\mathrm{TAUT}(\mathrm{IPC}_1)$ for one-variable intuitionistic propositional logic and the Rieger–Nishimura index decision problem $\mathrm{EqRNformula}$ are complete for $\mathrm{DLOGTIME}$-uniform $\mathsf{NC}^1 = \mathsf{ALOGTIME}$ under first-order ($\mathsf{FO}$) reductions.*

This resolves the open problem in Mundhenk–Weiß (STACS 2011 §7 p. 378, *"tautology problem"* in $\mathsf{LOGDCFL} \cap \mathsf{SPACE}(\log n \cdot \log \log n)$; `1012.3828v3` §6 Theorem 6.3(2) p. 17, *"validity problem"* in $\mathsf{SPACE}(\log n \cdot \log \log n) \cap \mathsf{LOGdetCFL}$), strictly tightening the previous upper bound (and the intermediate $\mathsf{L}$ upper bound) all the way down to matching the $\mathsf{NC}^1$-hardness lower bound from $\mathrm{IPC}_0$.

**Scope remark.** For formulas represented as directed acyclic graphs (circuits/graphs), validity for $\mathrm{IPC}_1$ remains $\mathsf{P}$-complete (Theorem 6.4(3) of `1012.3828v3`), and the model checking problem $\mathrm{IPC}_1\text{-Mc}$ remains logspace-uniform $\mathsf{AC}^1$-complete (Theorem 6.1(2)).

**Proof overview.** Four self-contained ingredients combine to yield a $\mathrm{DLOGTIME}$-uniform polynomial-size, $O(\log n)$-depth fan-in-2 Boolean circuit:
1. **Full ladder embedding (§1):** Any $\mathrm{IL}_1$-formula $\alpha$ of input length $n$ has Rieger–Nishimura rank at most $M - 2$, where $M := 2\lceil \log_2(n + 1) \rceil + 3 = O(\log n)$. Evaluating $\alpha$ in the finite Heyting algebra $U(L_M)$ of upsets of the full ladder $L_M = \{1, \dots, M\}$ (without a gap at $M - 1$) satisfies $\alpha \in \mathrm{TAUT}(\mathrm{IPC}_1) \iff M \in \llbracket \alpha \rrbracket_{L_M}$ and injects all Rieger–Nishimura classes of rank $\le M - 2$ into $U(L_M)$.
2. **The Gap-4 Theorem and Type-`R` Factoring (§2):** Every monotone 1-hole context $f \in S(L_M)$ paired with the intersection $T = \bigcap c_i \in U(L_M)$ of its left-implication parameters $L_{c_i}$ satisfies a tight invariant: for every world $w \in L_M$, the $t$-vector entry $t_f(w)$ is either $\bot$, $\emptyset$, the standard entry $\mathrm{succ}(w) \cap T$, or an upset whose maximum lies in $[\max(T) - 4,\; \max(T)]$ (13 tags total). Every non-monotone 1-hole context $f \in M(L_M)$ (containing at least one right-implication generator $R_c$ on its spine) factors through at most two threshold upsets within gap $\le 4$ of a single tracked upset $S_f \in U(L_M)$ whose composition law is associative ($S_{f_1 \circ f_2} = S_{f_2}$ for `M o R`/`R o R`, and $S_{f_1 \circ f_2} = S_{f_1} \cap T_{f_2}$ for `R o M`).
3. **Dyadic heavy-path balancing in $\mathrm{DLOGTIME}$-uniform $\mathsf{TC}^0$ (§3):** Any binary syntax tree of size $\le n$ embeds injectively in $\mathrm{DLOGTIME}$-uniform $\mathsf{TC}^0$ into the fixed complete binary tree $\mathcal{T}_{\mathrm{full}}$ of height $H := 5\lceil \log_2(n + 1) \rceil + 3$ (size $O(n^5)$), assigning each node $p \in \{0, 1\}^{\le H}$ its constant-bit operation and static context type (`0`-hole, Type-`M`, or Type-`R`).
4. **Pipelined linear-ripple fan-in-2 circuit (§4):** On $\mathcal{T}_{\mathrm{full}}$, every node $p$ at height $h = H - |p|$ computes all its $w$-indexed representation wires at fan-in-2 depth $\le D_0 + c_1 h + 2w$ (with absolute constant $c_1$ independent of $n$ and $M$). Because the slope in $w$ is $2$, every prefix-OR and prefix-AND over $u \le w$ executes via a simple $\mathrm{DLOGTIME}$-uniform linear ripple chain $R(u) = R(u-1) \lor I(u)$ adding only $+1$ gate of depth — completely eliminating the $\log M = \log \log n$ per-level composition blowup. At the root ($h = H = O(\log n)$, $w = M = O(\log n)$), total depth is $O(\log n)$.

---

## Section 1. Syntax, Exact Complexity Conventions, and Full Ladder Embedding

Following `arXiv:1012.3828v3` §2 (p. 2), the language $\mathrm{IL}_1$ of one-variable intuitionistic propositional formulas over the single variable $a$ is defined by the fully parenthesized grammar
$$\varphi ::= a \mid \bot \mid (\varphi \wedge \varphi) \mid (\varphi \vee \varphi) \mid (\varphi \to \varphi),$$
with standard abbreviations $\neg \varphi := (\varphi \to \bot)$ and $\top := (\bot \to \bot)$. *(Remark: if primitive tokens $\top$ or unary $(\neg \varphi)$ are also permitted directly in the input alphabet, our Stage 1 and Stage 2 constructions handle $\top$ via a constant leaf and unary $(\neg \varphi)$ as a single $R_\bot$ generator on $\varphi$ with no change in asymptotics.)* The formula size $|\alpha|$ (footnote 5, p. 4 of `1012.3828v3`) counts occurrences of variables, connectives, and constants, so $|\alpha| \le n$ where $n \ge 1$ is the input string length.

Complexity conventions follow `1012.3828v3` §2 (p. 2) and Ruzzo (1981) / Barrington–Immerman–Straubing (1990) / Vollmer (1999):
- $\mathsf{NC}^1 = \mathsf{ALOGTIME}$ is the class of languages decided by $\mathrm{DLOGTIME}$-uniform families of polynomial-size, $O(\log n)$-depth circuits over $\{\wedge, \vee, \neg\}$ with fan-in $2$ for $\wedge, \vee$ and fan-in $1$ for $\neg$.
- $\mathrm{DLOGTIME}$-uniform $\mathsf{TC}^0$ (equivalently $\mathsf{FO}(\mathrm{BIT}, \mathrm{MAJ})$) is contained in $\mathrm{DLOGTIME}$-uniform $\mathsf{NC}^1$ (every $\mathrm{MAJ}_m$ gate has a standard $\mathrm{DLOGTIME}$-uniform fan-in-2 carry-save/Wallace realization of depth $O(\log m)$).
- $\mathsf{NC}^1$-hardness is under first-order ($\mathsf{FO} \subseteq \mathrm{DLOGTIME}$-uniform $\mathsf{AC}^0$) many-one reductions.

### 1.1. The full ladder Heyting algebra $U(L_M)$

For any integer $M \ge 3$, define the finite poset (Kripke frame) $L_M := (\{1, 2, \dots, M\}, \preceq)$ by
$$u \preceq w \;\iff\; (u = w \;\text{ or }\; w \ge u + 2),$$
with upward-closed (accessible) successor set $\mathrm{succ}_{L_M}(w) := \{u \in L_M : u \preceq w\} = \{1, \dots, w - 2\} \cup \{w\}$ (for $w \ge 2$; $\mathrm{succ}_{L_M}(1) = \{1\}$) and valuation $\xi(a) := \{1\}$.

A subset $x \subseteq L_M$ is an *upset* (closed under Kripke accessibility $(w, u) \in E$, i.e., equivalently a downset of $\preceq$) if $w \in x \implies \mathrm{succ}_{L_M}(w) \subseteq x$. Let $U(L_M)$ be the family of all upsets of $L_M$. Under $\cup$, $\cap$, $\emptyset$, $L_M$, and relative pseudocomplement
$$x \to y \;:=\; \bigl\{w \in L_M : \mathrm{succ}_{L_M}(w) \cap x \subseteq y\bigr\},$$
$(U(L_M), \cap, \cup, \to, \emptyset, L_M)$ is a finite Heyting algebra. For any $\alpha \in \mathrm{IL}_1$, let $\llbracket \alpha \rrbracket_{L_M} := \{w \in L_M : (L_M, \preceq, \xi), w \models \alpha\} \in U(L_M)$, which is the exact Heyting-algebra evaluation sending $a \mapsto \{1\}$, $\bot \mapsto \emptyset$, $\top \mapsto L_M$.

**Lemma 1.1 (Structure of $U(L_M)$).** *For every $M \ge 3$, $|U(L_M)| = 2M$, and every upset $x \in U(L_M)$ has one of the following forms:*
1. $\emptyset$,
2. $U_m := \{1, \dots, m\}$ *(shape $\psi$, maximum $m$, for $1 \le m \le M$)*,
3. $U_{m-2, m} := \{1, \dots, m - 2\} \cup \{m\}$ *(shape $\phi$, maximum $m$, for $2 \le m \le M$; for $m = 2$, $U_{0, 2} = \{2\}$).*

*Proof.* If $x \in U(L_M)$ is nonempty with maximum $m = \max(x) \in \{1, \dots, M\}$, then $\mathrm{succ}_{L_M}(m) = \{1, \dots, m - 2\} \cup \{m\} \subseteq x \subseteq \{1, \dots, m\}$. If $m = 1$ this forces $x = \{1\} = U_1$; if $m \ge 2$ only membership of $m - 1$ is free, yielding $U_m$ (if $m - 1 \in x$) or $U_{m-2, m}$ (if $m - 1 \notin x$). Counting gives $1 + M + (M - 1) = 2M$. $\square$

Let $\mathrm{fib}(0) = 1$, $\mathrm{fib}(1) = 1$, $\mathrm{fib}(k + 2) = \mathrm{fib}(k + 1) + \mathrm{fib}(k)$ for $k \ge 0$. Recall Claim 1 of Mundhenk–Weiß (`1012.3828v3` p. 5): every $\alpha \in \mathrm{IL}_1$ satisfies $|\alpha| \ge \mathrm{fib}(\mathrm{rank}(\alpha))$.

**Lemma 1.2 (Exact embedding of $\mathrm{TAUT}(\mathrm{IPC}_1)$ and $\mathrm{EqRNformula}$ into $U(L_M)$).** *For any input string of length $n \ge 1$, set*
$$M \;:=\; 2 \lceil \log_2(n + 1) \rceil + 3 \;\ge\; 5.$$
*Then for every $\alpha \in \mathrm{IL}_1$ of string length $n$:*
1. $\mathrm{rank}(\alpha) \le M - 2$.
2. *For every $w \in L_M$, the submodel of $(L_M, \preceq, \xi)$ generated by $w$ is identical to the canonical Rieger–Nishimura Kripke model $H_w = (W_w, E_w, \xi_w)$ of `1012.3828v3` p. 6.*
3. *The $2M - 2$ Rieger–Nishimura equivalence classes of rank $\le M - 2$ map injectively into $U(L_M)$ via $\bot \mapsto \emptyset$, $\top \mapsto L_M = U_M$, $\psi_k \mapsto U_k$ ($1 \le k \le M - 2$), and $\phi_k \mapsto U_{k-1, k+1}$ ($1 \le k \le M - 2$).*
4. $\alpha \in \mathrm{TAUT}(\mathrm{IPC}_1)$ *if and only if $M \in \llbracket \alpha \rrbracket_{L_M}$.*
5. *For $\mathrm{EqRNformula}(\alpha, (i, x))$: if $i > M - 2$ (or $(i, x)$ is not a valid Rieger–Nishimura index), then $\mathrm{RNindex}(\alpha) \ne (i, x)$; otherwise $\mathrm{RNindex}(\alpha) = (i, x)$ if and only if $\llbracket \alpha \rrbracket_{L_M}$ equals the unique upset assigned to $(i, x)$ in (3).*

*Proof.* First, $\mathrm{fib}(2k + 1) \ge 2^k$ holds for all $k \ge 0$: for $k = 0$, $\mathrm{fib}(1) = 1 = 2^0$; inductively, $\mathrm{fib}(2k + 3) = 2\mathrm{fib}(2k + 1) + \mathrm{fib}(2k) > 2\mathrm{fib}(2k + 1) \ge 2^{k+1}$. Letting $k := \lceil \log_2(n + 1) \rceil \ge 1$, we have $M - 1 = 2k + 2$, and since $\mathrm{fib}(m)$ is strictly increasing for $m \ge 1$,
$$\mathrm{fib}(\mathrm{rank}(\alpha)) \;\le\; |\alpha| \;\le\; n \;<\; n + 1 \;\le\; 2^k \;\le\; \mathrm{fib}(2k + 1) \;<\; \mathrm{fib}(2k + 2) \;=\; \mathrm{fib}(M - 1),$$
so $\mathrm{rank}(\alpha) \le M - 2$, proving (1).

For (2), $\mathrm{succ}_{L_M}(1) = \{1\} = W_1$ with $\xi(a) \cap \{1\} = \{1\} = \xi_1(a)$; $\mathrm{succ}_{L_M}(2) = \{2\} = W_2$ with $\xi(a) \cap \{2\} = \emptyset = \xi_2(a)$; and for $3 \le w \le M$, $\mathrm{succ}_{L_M}(w) = \{1, \dots, w - 2\} \cup \{w\} = W_w$ with $\xi(a) \cap W_w = \{1\} = \xi_w(a)$. Since Kripke satisfaction depends only on the generated submodel, $w \in \llbracket \alpha \rrbracket_{L_M} \iff H_w, w \models \alpha$ for all $w \in L_M$.

For (3), by Theorem 3.4 of `1012.3828v3` (p. 7), for every $w \in L_M$ and $k \ge 1$, $H_w, w \models \psi_k \iff w \le k$ and $H_w, w \models \phi_k \iff (w < k \text{ or } w = k + 1)$. Hence $\llbracket \psi_k \rrbracket_{L_M} = U_k$ (maximum $k \le M - 2$, containing $k - 1$ if $k \ge 2$) and $\llbracket \phi_k \rrbracket_{L_M} = U_{k-1, k+1}$ (maximum $k + 1 \le M - 1$, omitting $k$). Together with $\llbracket \bot \rrbracket_{L_M} = \emptyset$ and $\llbracket \top \rrbracket_{L_M} = U_M$, all $2M - 2$ upsets are pairwise distinct, and $U_M$ is the unique one containing $M$. Statements (4) and (5) follow immediately. $\square$

---

## Section 2. The Gap-4 Theorem for $S(L_M)$ and Exact Type-`R` Factoring for $M(L_M)$

Define the four families of unary generator operations on $U(L_M)$ parameterized by $c \in U(L_M)$:
$$J_c(x) := x \cup c, \qquad M_c(x) := x \cap c, \qquad L_c(x) := c \to x, \qquad R_c(x) := x \to c.$$
Let $S(L_M) := \langle J_c, M_c, L_c : c \in U(L_M) \rangle \subseteq U(L_M)^{U(L_M)}$ be the monotone 1-hole context submonoid, and let $M(L_M) := \langle J_c, M_c, L_c, R_c : c \in U(L_M) \rangle$ be the full 1-hole context monoid.

### 2.1. The $t$-vector representation and Gap-4 Theorem for $S(L_M)$

**Lemma 2.1 ($t$-vector representation).** *Every $f \in S(L_M)$ is induced by a map $t : L_M \to U(L_M) \cup \{\bot\}$ via*
$$w \in f(x) \;\iff\; t(w) \ne \bot \;\text{ and }\; t(w) \subseteq x \qquad (\forall w \in L_M,\; \forall x \in U(L_M)),$$
*starting from $t_0(w) := \mathrm{succ}_{L_M}(w)$ (for $\mathrm{id}$) with left-generator actions:*
- $(J_a \circ t)(w) = \emptyset$ if $w \in a$, else $t(w)$;
- $(M_b \circ t)(w) = \bot$ if $w \notin b$, else $t(w)$;
- $(L_c \circ t)(w) = \bot$ if some $u \in c \cap \mathrm{succ}_{L_M}(w)$ has $t(u) = \bot$, else $\bigcup_{u \in c \cap \mathrm{succ}_{L_M}(w)} t(u)$.

*Under composition of two $t$-vectors $t_1, t_2$:*
$$(t_1 \circ t_2)(w) \;=\; \begin{cases} \bot & \text{if } t_1(w) = \bot \text{ or } \exists u \in t_1(w): t_2(u) = \bot, \\ \bigcup_{u \in t_1(w)} t_2(u) & \text{otherwise.} \end{cases}$$

*Proof.* Immediate induction: $w \in f(x) \cup a \iff (w \in a) \lor (w \in f(x))$; $w \in f(x) \cap b \iff (w \in b) \land (w \in f(x))$; $w \in (c \to f(x)) \iff \forall u \in c \cap \mathrm{succ}_{L_M}(w),\, u \in f(x)$. For composition, $w \in f_1(f_2(x)) \iff t_1(w) \ne \bot \land \forall u \in t_1(w),\, (t_2(u) \ne \bot \land t_2(u) \subseteq x)$. Each non-$\bot$ entry belongs to $U(L_M)$ since $U(L_M)$ contains $\emptyset$ and $\mathrm{succ}_{L_M}(w)$ and is closed under union. $\square$

Given any word $g_1 \circ g_2 \circ \dots \circ g_r$ of generators in $\{J_c, M_c, L_c\}$, define its *tracked pure mask* $T \in U(L_M)$ to be the intersection of all $L_c$-parameters appearing in the word (with empty intersection $L_M$): equivalently, track $(t, T)$ from $(t_0, L_M)$ by leaving $T$ unchanged under $J_a$ and $M_b$, updating $T \mapsto T \cap c$ under $L_c$, and composing via $(t_1, T_1) \circ (t_2, T_2) := (t_1 \circ t_2,\; T_1 \cap T_2)$. Notice that $T$ depends only on the multiset of $L_c$-generators in the word and is completely associative across any binary parenthesization.

**Theorem 2.2 (Gap-4 Theorem for $S(L_M)$).** *For every $M \ge 3$, every pair $(t, T)$ reachable from $(t_0, L_M)$ by generators $\{J_c, M_c, L_c\}$, and every $w \in L_M$:*
1. *(Domination)* If $t(w) \ne \bot$, then $t(w) \subseteq \mathrm{succ}_{L_M}(w) \cap T$.
2. *(Monotonicity)* If $u \preceq w$ and $t(w) \ne \bot$, then $t(u) \ne \bot$ and $t(u) \subseteq t(w)$.
3. *(Gap-4 Bound)* If $t(w) \notin \{\bot, \emptyset, \mathrm{succ}_{L_M}(w) \cap T\}$, then $T \ne \emptyset$ and
   $$\max(T) - 4 \;\le\; \max\bigl(t(w)\bigr) \;\le\; \max(T).$$

*Proof.* By induction on the word length (left composition by generators). For the base $(t_0, L_M)$, $t_0(w) = \mathrm{succ}_{L_M}(w) = \mathrm{succ}_{L_M}(w) \cap L_M$, so (1)–(3) hold immediately (for (2), $u \preceq w \implies \mathrm{succ}_{L_M}(u) \subseteq \mathrm{succ}_{L_M}(w)$). Assume (1)–(3) hold for $(t, T)$.

- **Generator $M_b$** ($T' = T$): entries $w \notin b$ become $\bot$ and entries $w \in b$ are unchanged. Since $b$ is an upset, $w \in b \land u \preceq w \implies u \in b$, so (1)–(3) are preserved.
- **Generator $J_a$** ($T' = T$): entries $w \in a$ become $\emptyset$ and entries $w \notin a$ are unchanged. Since $a$ is an upset, $w \in a \land u \preceq w \implies u \in a$, so (1)–(3) are preserved.
- **Generator $L_c$** ($T' = T \cap c$): write $t' := L_c \circ t$.
  - *Domination (1):* Suppose $t'(w) \ne \bot$. For every $u \in c \cap \mathrm{succ}_{L_M}(w)$, because $c$ is an upset we have $\mathrm{succ}_{L_M}(u) \subseteq c$, and since $u \preceq w$ we have $\mathrm{succ}_{L_M}(u) \subseteq \mathrm{succ}_{L_M}(w)$. By IH (1), $t(u) \subseteq \mathrm{succ}_{L_M}(u) \cap T \subseteq \mathrm{succ}_{L_M}(w) \cap c \cap T = \mathrm{succ}_{L_M}(w) \cap T'$. Taking the union over $u \in c \cap \mathrm{succ}_{L_M}(w)$ gives $t'(w) \subseteq \mathrm{succ}_{L_M}(w) \cap T'$.
  - *Monotonicity (2):* If $u' \preceq w$, then $c \cap \mathrm{succ}_{L_M}(u') \subseteq c \cap \mathrm{succ}_{L_M}(w)$, so $t'(w) \ne \bot$ implies $t'(u') \ne \bot$ and $t'(u') \subseteq t'(w)$.
  - *Gap-4 Bound (3):* Suppose $t'(w) \notin \{\bot, \emptyset, \mathrm{succ}_{L_M}(w) \cap T'\}$. Since $\emptyset \ne t'(w) \subseteq T'$ by (1), $T' \ne \emptyset$ and $\max(t'(w)) \le \max(T')$. Write $m' := \max(T') \ge 1$. If $m' \le 4$, then $\max(t'(w)) \ge 1 > 0 \ge m' - 4$ holds automatically; assume now $m' \ge 5$.

    Set $V := c \cap \mathrm{succ}_{L_M}(w) \in U(L_M)$ and $S := \{u \in V : t(u) \ne \emptyset\} \ne \emptyset$.
    - *Case 1:* Some $u \in S$ satisfies $t(u) \ne \mathrm{succ}_{L_M}(u) \cap T$. By IH (3), $\max(t(u)) \ge \max(T) - 4$. Since $T' \subseteq T$ and $t(u) \subseteq t'(w)$, we obtain $\max(t'(w)) \ge \max(t(u)) \ge \max(T) - 4 \ge m' - 4$.
    - *Case 2:* Every $u \in S$ satisfies $t(u) = \mathrm{succ}_{L_M}(u) \cap T$. Then
      $$t'(w) \;=\; \Bigl(\bigcup_{u \in S} \mathrm{succ}_{L_M}(u)\Bigr) \cap T.$$
      Let $A := V \setminus S = \{u \in V : t(u) = \emptyset\}$. By IH (2), $A$ is an upset of $L_M$. Consider the set $\max_{\preceq}(V)$ of $\preceq$-maximal elements of the nonempty upset $V$:
      - If $\max_{\preceq}(V) \subseteq S$, then $\bigcup_{u \in S} \mathrm{succ}_{L_M}(u) = V$, whence $t'(w) = V \cap T = \mathrm{succ}_{L_M}(w) \cap c \cap T = \mathrm{succ}_{L_M}(w) \cap T'$, contradicting our assumption.
      - If $\max_{\preceq}(V) \subseteq A$, then $V \subseteq A$ (since $A$ is an upset), contradicting $S \ne \emptyset$.

      By Lemma 1.1, an upset $V \in U(L_M)$ has $|\max_{\preceq}(V)| \le 2$, with $|\max_{\preceq}(V)| = 2$ only when $V = U_{v_2} = \{1, \dots, v_2\}$ ($v_2 \ge 2$) and $\max_{\preceq}(V) = \{v_2 - 1, v_2\}$. Thus $V = U_{v_2}$ and exactly one element $q \in \{v_2 - 1, v_2\}$ lies in $S$, giving $\mathrm{succ}_{L_M}(q) \cap T \subseteq t'(w)$ with $q \ge v_2 - 1$.

      We now lower-bound $v_2 = \max(V)$ in terms of $m' = \max(T \cap c)$. First, $w \notin c$, because otherwise $w$ would be the unique $\preceq$-maximum of $V = c \cap \mathrm{succ}_{L_M}(w)$, contradicting $|\max_{\preceq}(V)| = 2$. Since $c$ is an upset omitting $w$, no $u \ge w + 2$ lies in $c$ (else $w \in \mathrm{succ}_{L_M}(u) \subseteq c$), so $\max(c) \le w + 1$ and $\max(c) \ne w$. Moreover $V = c \cap \{1, \dots, w - 2\}$. Also $\max(c) \ge \max(T \cap c) = m' \ge 5$. There are three cases:
      1. $\max(c) \le w - 2$: then $V = c$, so $v_2 = \max(c) \ge m'$.
      2. $\max(c) = w - 1$: since $c$ is an upset containing $w - 1 \ge 5$, $w - 3 \in \mathrm{succ}_{L_M}(w - 1) \subseteq c$, so $w - 3 \in V$ and $v_2 \ge w - 3 = \max(c) - 2 \ge m' - 2$.
      3. $\max(c) = w + 1$: since $c$ is an upset containing $w + 1$, $\{1, \dots, w - 1\} \subseteq c$, so $w - 2 \in V$ and $v_2 \ge w - 2 = \max(c) - 3 \ge m' - 3$.

      In all three cases, $v_2 \ge m' - 3$, hence $q \ge v_2 - 1 \ge m' - 4$. Finally, since $m' \in T$ and $T$ is an upset of $L_M$, $\{1, \dots, m' - 2\} \subseteq T$.
      - If $q \le m' - 2$, then $q \in \mathrm{succ}_{L_M}(q) \cap T \subseteq t'(w)$, giving $\max(t'(w)) \ge q \ge m' - 4$.
      - If $q \in \{m' - 1, m'\}$, then $q - 2 \in \{m' - 3, m' - 2\} \subseteq \mathrm{succ}_{L_M}(q) \cap T \subseteq t'(w)$, giving $\max(t'(w)) \ge m' - 3 > m' - 4$.
      - If $q \ge m' + 1$, then $m' - 2 \le q - 3 \in \mathrm{succ}_{L_M}(q)$ and $m' - 2 \in T$, giving $\max(t'(w)) \ge m' - 2 > m' - 4$.

      In every case, $\max(t'(w)) \ge m' - 4$. $\blacksquare$

**Corollary 2.3 (13-tag representation of $S(L_M)$).** *For any upset $T \in U(L_M)$, any shift $d \in \{0, 1, 2, 3, 4\}$, and $\mathrm{kind} \in \{\psi, \phi\}$, define $\mathrm{SH}(T, d, \mathrm{kind}) \in U(L_M)$ to be $\emptyset$ if $T = \emptyset$ or $\max(T) - d \le 0$, and otherwise:*
$$\mathrm{SH}(T, d, \psi) := \{u \in L_M : u \le \max(T) - d\}, \qquad \mathrm{SH}(T, d, \phi) := \{u \in L_M : u \le \max(T) - d - 2 \text{ or } u = \max(T) - d\}.$$
*Then for every reachable $(t, T)$ in $S(L_M)$ and every $w \in L_M$, $t(w)$ is represented by a tag $\tau \in \mathcal{T}_{\mathrm{M}}$ of cardinality $13$:*
$$\mathcal{T}_{\mathrm{M}} \;:=\; \{\mathrm{BOT},\; \mathrm{EMPTY},\; \mathrm{STD}\} \;\cup\; \bigl\{\mathrm{SH}(d, \mathrm{kind}) : d \in \{0, 1, 2, 3, 4\},\; \mathrm{kind} \in \{\psi, \phi\}\bigr\},$$
*decoding to $\bot$, $\emptyset$, $\mathrm{succ}_{L_M}(w) \cap T$, and $\mathrm{SH}(T, d, \mathrm{kind})$, respectively. (When $\max(T) - d = 1$, $\mathrm{SH}(T, d, \psi) = \mathrm{SH}(T, d, \phi) = \{1\}$; the re-encoding engine `combine_pair_tags` in §4.2 breaks this tie canonically in favor of $\psi$, while `MakeGen('R')` Case 8 assigns the single $w$-independent tag $\mathrm{SH}(0, \phi)$ across all non-constant worlds when $c = U_{0,2} = \{2\}$, which decodes identically to $\{1\}$.)*

### 2.2. Exact Type-`R` Gap-4 factoring for $M(L_M)$

For any $c \in U(L_M)$, let $\mathrm{Min}_c := \min_{\preceq}(L_M \setminus c)$. Since any three distinct integers contain two differing by at least $2$, $L_M$ has poset width $2$, so $|\mathrm{Min}_c| \le 2$. Explicitly, by Lemma 1.1:
- $\mathrm{Min}_\emptyset = \{1, 2\}$;
- $\mathrm{Min}_{U_m} = \{m + 1, m + 2\}$ for $1 \le m \le M - 2$;
- $\mathrm{Min}_{U_{M-1}} = \{M\}$;
- $\mathrm{Min}_{U_{m-2, m}} = \{m - 1\}$ for $2 \le m \le M$ (every $v \ge m + 1$ satisfies $m - 1 \preceq v$);
- $\mathrm{Min}_{L_M} = \emptyset$.

Define the upset $\widetilde{\mathrm{cap}}(c) \in U(L_M)$ by
$$\widetilde{\mathrm{cap}}(c) \;:=\; \begin{cases} L_M & \text{if } c = L_M, \\ \bigcup_{u \in \mathrm{Min}_c} \mathrm{succ}_{L_M}(u) & \text{if } c \ne L_M. \end{cases}$$
Explicitly: $\widetilde{\mathrm{cap}}(\emptyset) = U_2$, $\widetilde{\mathrm{cap}}(U_m) = U_{m+2}$ ($1 \le m \le M - 2$), $\widetilde{\mathrm{cap}}(U_{M-1}) = U_{M-2, M}$, $\widetilde{\mathrm{cap}}(U_{m-2, m}) = U_{m-3, m-1}$ ($2 \le m \le M$, with $U_{-1, 1} = \{1\}$), and $\widetilde{\mathrm{cap}}(L_M) = L_M$.

**Lemma 2.4 (2-bit Heyting implication lemma).** *For all $t, c, x \in U(L_M)$,*
$$t \subseteq (x \to c) \;\iff\; \forall u \in \mathrm{Min}_c \cap t,\; u \notin x.$$

*Proof.* By definition of Heyting implication, $t \subseteq (x \to c) \iff x \cap t \subseteq c \iff x \cap (t \setminus c) = \emptyset$. The forward implication holds since $\mathrm{Min}_c \cap t \subseteq t \setminus c$. Conversely, for any $v \in t \setminus c$, finiteness of $L_M$ gives $u \in \mathrm{Min}_c$ with $u \preceq v$; since $t$ is an upset, $u \in \mathrm{Min}_c \cap t$, so $u \notin x$, and since $x$ is an upset, $v \notin x$. $\square$

**Lemma 2.5 (Truncation homomorphism).** *For every $w \in L_M$, the restriction map $\rho_w : U(L_M) \to U(L_w)$ given by $\rho_w(x) := x \cap \{1, \dots, w\}$ is a Heyting algebra homomorphism.*

*Proof.* Intersection and union commute with $\cap L_w$ immediately. For implication, every $u \in L_w$ has $\mathrm{succ}_{L_M}(u) \subseteq L_w$, so $\mathrm{succ}_{L_M}(u) \cap x \subseteq y \iff \mathrm{succ}_{L_w}(u) \cap (x \cap L_w) \subseteq (y \cap L_w)$, giving $\rho_w(x \to y) = \rho_w(x) \to_{L_w} \rho_w(y)$. $\square$

**Theorem 2.6 (Exact Type-`R` Gap-4 representation and world bound).** *Let $f \in M(L_M)$ be realized by a generator word containing at least one $R$-generator. Factor the word at its rightmost (deepest) $R$-generator as $f = g_{\mathrm{top}} \circ R_c \circ g_{\mathrm{bot}}$, where $g_{\mathrm{bot}} \in S(L_M)$ has tracked pair $(t_{\mathrm{bot}}, T_{\mathrm{bot}})$ and $g_{\mathrm{top}} \in M(L_M)$. Set*
$$S_f \;:=\; \widetilde{\mathrm{cap}}(c) \cap T_{\mathrm{bot}} \;\in\; U(L_M).$$
*Write $\mathrm{Min}_c = \{u_1, u_2\}$ with $u_1 < u_2$ (or $\{u_1\}$, or $\emptyset$; setting $U_i := t_{\mathrm{bot}}(u_i)$ if $u_i$ exists, else $U_i := \emptyset$). For every $(b_1, b_2) \in \{0, 1\}^2$, define the canonical upset*
$$R_c^{(b_1, b_2)} \;:=\; \bigl\{v \in L_M : \forall i \in \{1, 2\},\; (u_i \text{ exists and } u_i \preceq v \implies b_i = 0)\bigr\} \;\in\; U(L_M),$$
*and let $\tilde{b}_i(b_i) := 0$ if $U_i = \bot$, $1$ if $U_i = \emptyset$, and $b_i$ otherwise. Define the canonical 4-bit Boolean truth table $V_w : \{0, 1\}^2 \to \{0, 1\}$ for every $w \in L_M$ by*
$$V_w(b_1, b_2) \;:=\; \mathbf{1}\!\left[w \in g_{\mathrm{top}}\!\left(R_c^{(\tilde{b}_1(b_1),\, \tilde{b}_2(b_2))}\right)\right] \qquad \bigl(\forall (b_1, b_2) \in \{0, 1\}^2\bigr).$$
*Then:*
1. *(Global 2-bit factoring)* For every $w \in L_M$ and every $x \in U(L_M)$,
   $$\mathbf{1}[w \in f(x)] \;=\; V_w\bigl(\mathbf{1}[U_1 \ne \bot \land U_1 \subseteq x],\; \mathbf{1}[U_2 \ne \bot \land U_2 \subseteq x]\bigr).$$
2. *(Gap-4 bound for $U_1, U_2$)* For each $i \in \{1, 2\}$ with $U_i \notin \{\bot, \emptyset\}$, we have $U_i \subseteq S_f$ and
   $$\max(S_f) - 4 \;\le\; \max(U_i) \;\le\; \max(S_f).$$
   *Hence each $U_i$ is encoded by a tag $\tau_i \in \mathcal{T}_{\mathrm{R}} := \mathcal{T}_{\mathrm{M}} \setminus \{\mathrm{STD}\}$ relative to $S_f$.*
3. *(World bound and partial-independence for canonical $V_w$)* For every $w \in L_M$:
   - if $c = L_M$ or $w < u_1$, then $V_w$ is constant on all four inputs $(b_1, b_2) \in \{0, 1\}^2$;
   - if $w < u_2$ (in particular when $w = u_1 < u_2 = w + 1$), then $V_w(b_1, 0) = V_w(b_1, 1)$ is independent of $b_2$;
   - consequently, every non-constant world $w \in L_M$ satisfies $\mathrm{Min}_c \ne \emptyset$, $w \ge u_1$, and
     $$\max(U_1) \;\le\; u_1 \;\le\; w, \qquad \max(U_2) \;\le\; u_2 \;\le\; w + 1, \qquad \max(S_f) \;\le\; u_{\max} \;\le\; w + 1$$
     *(where $u_{\max} := \max(\mathrm{Min}_c) \le u_1 + 1$).*
4. *(Associative composition of $S_f$)* For any $f_1, f_2 \in M(L_M)$:
   - if $f_2$ is Type-`R` (whether $f_1$ is Type-`M` or Type-`R`), $S_{f_1 \circ f_2} = S_{f_2}$;
   - if $f_1$ is Type-`R` and $f_2$ is Type-`M` with tracked mask $T_{f_2}$, $S_{f_1 \circ f_2} = S_{f_1} \cap T_{f_2}$.

*Proof.* (1) For any $x \in U(L_M)$, let $b_i := \mathbf{1}[U_i \ne \bot \land U_i \subseteq x]$. By Lemma 2.1, whenever $u_i \in \mathrm{Min}_c$ exists, $\mathbf{1}[u_i \in g_{\mathrm{bot}}(x)] = b_i = \tilde{b}_i(b_i)$ (since $U_i = \bot \implies b_i = 0$ and $U_i = \emptyset \implies b_i = 1$). Applying Lemma 2.4 to $t = \mathrm{succ}_{L_M}(v)$ shows $v \in R_c(g_{\mathrm{bot}}(x)) \iff \forall i,\, (u_i \text{ exists and } u_i \preceq v \implies \tilde{b}_i(b_i) = 0)$, i.e., $R_c(g_{\mathrm{bot}}(x)) = R_c^{(\tilde{b}_1(b_1), \tilde{b}_2(b_2))}$. Post-composing $g_{\mathrm{top}}$ gives (1).

(2) Assume $U_i \notin \{\bot, \emptyset\}$ (so $u_i \in \mathrm{Min}_c$ exists, hence $c \ne L_M$). By Theorem 2.2(1), $U_i \subseteq \mathrm{succ}_{L_M}(u_i) \cap T_{\mathrm{bot}} \subseteq \widetilde{\mathrm{cap}}(c) \cap T_{\mathrm{bot}} = S_f$, so $S_f \ne \emptyset$ and $\max(U_i) \le \max(S_f)$. Write $m_S := \max(S_f)$. If $m_S \le 4$, $\max(U_i) \ge 1 \ge m_S - 4$ trivially; assume $m_S \ge 5$.
- If $U_i \ne \mathrm{succ}_{L_M}(u_i) \cap T_{\mathrm{bot}}$, then Theorem 2.2(3) gives $\max(U_i) \ge \max(T_{\mathrm{bot}}) - 4 \ge m_S - 4$ (as $S_f \subseteq T_{\mathrm{bot}}$).
- If $U_i = \mathrm{succ}_{L_M}(u_i) \cap T_{\mathrm{bot}}$:
  - When $|\mathrm{Min}_c| = 1$, $\widetilde{\mathrm{cap}}(c) = \mathrm{succ}_{L_M}(u_1)$, so $U_1 = S_f$ and $\max(U_1) = m_S$.
  - When $|\mathrm{Min}_c| = 2$, $u_1 = r - 1$ and $u_2 = r$ where $r := \max(\widetilde{\mathrm{cap}}(c)) = u_2$, and $\widetilde{\mathrm{cap}}(c) = U_r$, so $S_f = U_r \cap T_{\mathrm{bot}}$ and $m_S \le r$. Since $m_S \in T_{\mathrm{bot}}$ (upset), $\{1, \dots, m_S - 2\} \subseteq T_{\mathrm{bot}}$.
    - For $u_2 = r$: $\mathrm{succ}_{L_M}(r) = \{1, \dots, r - 2\} \cup \{r\}$. If $m_S = r$ or $m_S \le r - 2$, then $m_S \in \mathrm{succ}_{L_M}(r) \cap T_{\mathrm{bot}} = U_2$; if $m_S = r - 1$, then $m_S - 2 = r - 3 \in \mathrm{succ}_{L_M}(r) \cap T_{\mathrm{bot}} = U_2$. Thus $\max(U_2) \ge m_S - 2$.
    - For $u_1 = r - 1$: $\mathrm{succ}_{L_M}(r - 1) = \{1, \dots, r - 3\} \cup \{r - 1\}$. If $m_S = r - 1$ or $m_S \le r - 3$, then $m_S \in U_1$; if $m_S = r$, then $m_S - 3 = r - 3 \in U_1$; if $m_S = r - 2$, then $m_S - 2 = r - 4 \in U_1$. Thus $\max(U_1) \ge m_S - 3 > m_S - 4$.

(3) If $c = L_M$ ($\mathrm{Min}_c = \emptyset$) or $w < u_1$, then no $u_i \in \mathrm{Min}_c$ satisfies $u_i \preceq v$ for any $v \in L_w$, so $\rho_w(R_c^{(b_1, b_2)}) = L_w$ for all four $(b_1, b_2) \in \{0, 1\}^2$. By Lemma 2.5, $\rho_w(g_{\mathrm{top}}(R_c^{(\tilde{b}_1, \tilde{b}_2)})) = \rho_w(g_{\mathrm{top}}(L_w))$ is identical for all $(b_1, b_2)$, so $V_w$ is constant on all four inputs. Similarly, if $u_2$ does not exist or $w < u_2$, then no $v \in L_w$ satisfies $u_2 \preceq v$, so $\rho_w(R_c^{(b_1, 0)}) = \rho_w(R_c^{(b_1, 1)})$ and Lemma 2.5 gives $V_w(b_1, 0) = V_w(b_1, 1)$ for all $b_1 \in \{0, 1\}$. Consequently every non-constant world $w$ satisfies $\mathrm{Min}_c \ne \emptyset$ and $w \ge u_1$, and since $u_{\max} \le u_1 + 1$ (from the explicit list of $\mathrm{Min}_c$), $U_i \subseteq \mathrm{succ}_{L_M}(u_i)$, and $S_f \subseteq \widetilde{\mathrm{cap}}(c) \subseteq \{1, \dots, u_{\max}\}$, we get $\max(U_1) \le u_1 \le w$, $\max(U_2) \le u_2 \le w + 1$, and $\max(S_f) \le u_{\max} \le w + 1$.

(4) In $f_1 \circ f_2$, the rightmost $R$-generator lies in $f_2$ whenever $f_2$ is Type-`R` (preserving both $R_c$ and $g_{\mathrm{bot}}$, hence $S_{f_1 \circ f_2} = S_{f_2}$), and lies in $f_1$ when $f_1$ is Type-`R` and $f_2$ is Type-`M` (replacing $g_{\mathrm{bot}, 1}$ by $g_{\mathrm{bot}, 1} \circ f_2$, whose tracked mask is $T_{\mathrm{bot}, 1} \cap T_{f_2}$, hence $S_{f_1 \circ f_2} = \widetilde{\mathrm{cap}}(c) \cap T_{\mathrm{bot}, 1} \cap T_{f_2} = S_{f_1} \cap T_{f_2}$). $\square$

---

## Section 3. Stage 1: Dyadic Heavy-Path Balancing in $\mathrm{DLOGTIME}$-Uniform $\mathsf{TC}^0$

Let $\alpha$ be an input string of length $n \ge 1$. Stage 1 validates well-formedness of $\alpha$ and embeds its binary syntax tree $T = (V, E)$ ($|V| \le n$) into a fixed complete binary tree $\mathcal{T}_{\mathrm{full}}$ of height
$$H \;:=\; 5 \lceil \log_2(n + 1) \rceil + 3,$$
whose nodes are binary strings $p \in \{0, 1\}^{\le H}$ ($|\mathcal{T}_{\mathrm{full}}| = 2^{H+1} - 1 = O(n^5)$).

### 3.1. Heavy-light decomposition and dyadic subinterval addressing

For every node $v \in V$, let $s(v) := |\mathrm{subtree}_T(v)| \ge 1$. For every internal node $v$ with children $c_L, c_R$, designate $\mathrm{heavy}(v) := c_L$ and $\mathrm{light}(v) := c_R$ if $s(c_L) \ge s(c_R)$, else $\mathrm{heavy}(v) := c_R$ and $\mathrm{light}(v) := c_L$. Decompose $V$ into maximal heavy paths $P = (v_1, v_2, \dots, v_L)$ where $v_{i+1} = \mathrm{heavy}(v_i)$ ($1 \le i < L$), $v_1 =: h_P$ is either the root of $T$ or a light child of its parent, and $v_L$ is a leaf of $T$.

For each heavy path $P = (v_1, \dots, v_L)$:
- Define $k_P := \lceil \log_2 s(h_P) \rceil$ (with $k_P = 0$ when $s(h_P) = 1$, i.e. $L = 1$).
- For each $v_i \in P$, define its cumulative offset $S(v_i) := s(h_P) - s(v_i)$ and its heavy-path weight $w_P(v_i) := s(v_i) - s(v_{i+1}) = 1 + s(\mathrm{light}(v_i))$ for $i < L$, and $w_P(v_L) := 1$. The half-open intervals $I(v_i) := [S(v_i),\; S(v_i) + w_P(v_i))$ ($1 \le i \le L$) partition $[0, s(h_P)) \subseteq [0, 2^{k_P})$ in strict left-to-right order.
- Choose $J(v_i) = [a_i 2^{r_i},\; (a_i + 1) 2^{r_i}) \subseteq I(v_i)$ to be the *largest leftmost dyadic subinterval* contained in $I(v_i)$ (maximizing $r_i \in \{0, \dots, k_P\}$ and minimizing $a_i$ for that $r_i$). Its local binary address $\mathrm{loc}(v_i) \in \{0, 1\}^{k_P - r_i}$ is the $(k_P - r_i)$-bit binary expansion of $a_i$ (empty string $\varepsilon$ when $k_P = r_i = 0$).

For any heavy path $P$ reached from the root of $T$ by crossing light edges $u_1 = \mathrm{light}(z_1), \dots, u_{t-1} = \mathrm{light}(z_{t-1})$ in top-down order, define the root address of $P$ in $\mathcal{T}_{\mathrm{full}}$ by
$$\mathrm{code}_0(h_P) \;:=\; \mathrm{loc}(z_1) \cdot \mathrm{0} \cdot \mathrm{loc}(z_2) \cdot \mathrm{0} \cdots \mathrm{loc}(z_{t-1}) \cdot \mathrm{0},$$
and for any prefix $q$ of $\mathrm{loc}(v_i)$ ($v_i \in P$), assign the dyadic node $(h_P, q)$ the binary address $\mathrm{code}(h_P, q) := \mathrm{code}_0(h_P) \cdot q$.

**Lemma 3.1 (Height bound, prefix-freeness, and injectivity).**
1. *For every heavy path $P$ and $v_i \in P$, $2^{r_i} > \frac{1}{4} w_P(v_i)$ and $|\mathrm{loc}(v_i)| < \log_2(s(h_P) / w_P(v_i)) + 3$.*
2. *Every active node $(h_P, q)$ satisfies $|\mathrm{code}(h_P, q)| \le H = 5 \lceil \log_2(n + 1) \rceil + 3$.*
3. *The map $(h_P, q) \mapsto \mathrm{code}(h_P, q) \in \{0, 1\}^{\le H}$ is injective across all active nodes.*

*Proof.* (1) If $s(h_P) = 1$, $k_P = r_1 = 0$, $w_P(v_1) = 1$, and $2^0 = 1 > 1/4$ with $|\mathrm{loc}(v_1)| = 0 < 3$. Assume $s(h_P) \ge 2$, so $2^{k_P} < 2 s(h_P)$. Let $m := \lfloor \log_2 w_P(v_i) \rfloor \ge 0$, so $2^m \le w_P(v_i) < 2^{m+1}$. If $m = 0$ ($w_P(v_i) = 1$), $r = 0$ fits with $2^0 = 1 > 1/4$. If $m \ge 1$, set $r := m - 1$; then $w_P(v_i) \ge 2 \cdot 2^r$, so the smallest multiple $a \cdot 2^r \ge S(v_i)$ satisfies $(a + 1) 2^r < S(v_i) + 2 \cdot 2^r \le S(v_i) + w_P(v_i)$, proving $2^{r_i} \ge 2^{m-1} > w_P(v_i) / 4$. Hence
$$2^{|\mathrm{loc}(v_i)|} \;=\; \frac{2^{k_P}}{2^{r_i}} \;<\; \frac{2 s(h_P)}{w_P(v_i) / 4} \;=\; 8 \cdot \frac{s(h_P)}{w_P(v_i)},$$
giving $|\mathrm{loc}(v_i)| < \log_2(s(h_P) / w_P(v_i)) + 3$.

(2) Along the sequence of heavy paths $P^{(1)}, \dots, P^{(t)}$ from the root to $P = P^{(t)}$ via light children $u_j = \mathrm{light}(z_j) = h_{P^{(j+1)}}$, we have $w_{P^{(j)}}(z_j) = 1 + s(u_j) > s(u_j)$ and $s(u_j) \le \frac{1}{2} s(h_{P^{(j)}})$, so $t - 1 \le \lfloor \log_2 s(h_{P^{(1)}}) \rfloor \le \lfloor \log_2 n \rfloor$. Summing (1) telescopes:
$$|\mathrm{code}(h_P, q)| \;\le\; \sum_{j=1}^{t-1} \bigl(|\mathrm{loc}(z_j)| + 1\bigr) + |\mathrm{loc}(v_i)| \;<\; \sum_{j=1}^{t-1}\left(\log_2\frac{s(h_{P^{(j)}})}{s(h_{P^{(j+1)}})} + 4\right) + \log_2 s(h_{P^{(t)}}) + 3$$
$$=\; \log_2 s(h_{P^{(1)}}) + 4(t - 1) + 3 \;\le\; 5 \log_2 n + 3 \;\le\; H.$$

(3) First, for any fixed heavy path $P$ with $L \ge 2$, the intervals $I(v_i)$ are pairwise disjoint and each $w_P(v_i) < s(h_P) \le 2^{k_P}$, so the dyadic subintervals $J(v_i)$ are pairwise disjoint and strictly contained in $[0, 2^{k_P})$; hence the strings $\mathrm{loc}(v_1), \dots, \mathrm{loc}(v_L)$ are nonempty, pairwise prefix-free, and ordered lexicographically as $\mathrm{loc}(v_1) < \dots < \mathrm{loc}(v_L)$. Now suppose $\mathrm{code}(h_{P_1}, q_1) = \mathrm{code}(h_{P_2}, q_2)$. If $P_1 = P_2$ then $q_1 = q_2$. Otherwise let $P^*$ be the last heavy path shared by the root paths to $P_1$ and $P_2$.
- If $P_1$ and $P_2$ exit $P^*$ at distinct nodes $z_1 \ne z_2 \in P^*$, then after $\mathrm{code}_0(h_{P^*})$ the two strings begin with $\mathrm{loc}(z_1)$ and $\mathrm{loc}(z_2)$, which are prefix-free — impossible.
- If (w.l.o.g.) $P_1 = P^*$ and $P_2$ exits $P_1$ at $z \in P_1$, then after $\mathrm{code}_0(h_{P_1})$ the second string starts with $\mathrm{loc}(z) \cdot \mathrm{0}$ (length $> |\mathrm{loc}(z)|$), whereas $q_1$ is a prefix of some $\mathrm{loc}(v')$ ($v' \in P_1$): if $v' = z$ then $|q_1| \le |\mathrm{loc}(z)|$ (shorter), and if $v' \ne z$ then $q_1$ cannot extend $\mathrm{loc}(z)$ by prefix-freeness (so it diverges or is strictly shorter) — impossible. $\square$

### 3.2. Operations on $\mathcal{T}_{\mathrm{full}}$ and $\mathrm{DLOGTIME}$-uniform $\mathsf{TC}^0$ computation

Every active node $(h_P, q)$ at address $p = \mathrm{code}(h_P, q)$ represents either a $0$-hole subformula (when $q$ is a prefix of $\mathrm{loc}(v_L)$, the rightmost leaf of $P$) or a $1$-hole context (otherwise, with static type `Type-R` iff some $v_i \in P$ with $q$ a prefix of $\mathrm{loc}(v_i)$ is an implication node whose heavy child is its left child, and `Type-M` otherwise):
- If $q = \mathrm{loc}(v_L)$: $\mathrm{op}(p) = \mathrm{Leaf}_{v_L.\mathrm{label}}$ (`0`-hole).
- If $q = \mathrm{loc}(v_i)$ ($i < L$): $\mathrm{op}(p) = \mathrm{MakeGen}_{v_i} \in \{\mathrm{Make}_J, \mathrm{Make}_M, \mathrm{Make}_L, \mathrm{Make}_R\}$ (reading its left child $p\mathrm{0} = \mathrm{code}_0(\mathrm{light}(v_i))$: `J` for $\vee$, `M` for $\wedge$, `R` for $\to$ with heavy left child, `L` for $\to$ with heavy right child).
- If $q$ is a strict prefix of some $\mathrm{loc}(v_i)$:
  - if only $q\mathrm{0}$ (resp. only $q\mathrm{1}$) extends to some $\mathrm{loc}(v_j)$ in $P$: $\mathrm{op}(p) = \mathrm{PassLeft}$ (resp. $\mathrm{PassRight}$);
  - if both $q\mathrm{0}$ and $q\mathrm{1}$ extend to leaves in $P$: $\mathrm{op}(p) = \mathrm{Apply}$ if $q\mathrm{1}$ is a prefix of $\mathrm{loc}(v_L)$ (noting $v_L$ is rightmost, so $q\mathrm{0}$ can never contain $v_L$), else $\mathrm{op}(p) = \mathrm{Compose}$.

By induction over the prefix trie of each heavy path $P$ (in lexicographic order $\mathrm{loc}(v_1) < \dots < \mathrm{loc}(v_L)$), the root node $p = \varepsilon$ evaluates to the exact Heyting algebra element $\llbracket \alpha \rrbracket_{L_M} \in U(L_M)$.

**Lemma 3.2 (Stage 1 complexity).** *Given $\alpha$ of length $n$, validating syntax and computing the constant-bit control tuple $\mathrm{ctrl}(p) := (\mathrm{op}(p), \mathrm{kind}(p), \mathrm{kind}(p\mathrm{0}), \mathrm{kind}(p\mathrm{1}))$ for all $p \in \{0, 1\}^{\le H}$ is in $\mathrm{DLOGTIME}$-uniform $\mathsf{TC}^0 \subseteq \mathrm{DLOGTIME}$-uniform $\mathsf{NC}^1$.*

*Proof.* We express every step in $\mathsf{FO}(\mathrm{BIT}, \mathrm{MAJ}) = \mathrm{DLOGTIME}$-uniform $\mathsf{TC}^0$ (Barrington–Immerman–Straubing 1990, Theorem 8.3):
1. Parenthesis depths `depth(i)` = prefix sum of `+1` for `(` and `-1` for `)` ($\mathsf{TC}^0$); matching parenthesis `match(i)` = least $j > i$ with `depth(j) = depth(i) - 1` and all intermediate depths $\ge \mathrm{depth}(i)$ ($\mathsf{AC}^0$); syntax validation and parse-tree intervals $[l_v, r_v]$ ($\mathsf{AC}^0$).
2. Subtree sizes $s(v)$ = count of tree nodes inside $[l_v, r_v]$ ($\mathsf{TC}^0$); `heavy(v)`, `light(v)`, ancestor relation `anc(u, v)`, same-heavy-path relation `same_hp(u, v)`, heavy-path head `head(v)`, and heavy-path leaf `tail(head(v))` (all $\mathsf{AC}^0$ over the $\le n$ nodes).
3. For every $v \in V$: $k_P = \lceil \log_2 s(\mathrm{head}(v)) \rceil$, $S(v) = s(\mathrm{head}(v)) - s(v)$, $w_P(v)$, and the largest leftmost dyadic subinterval $J(v) = [a_v 2^{r_v}, (a_v + 1)2^{r_v}) \subseteq [S(v), S(v) + w_P(v))$ (checked in parallel across all $r \in \{0, \dots, \lceil \log_2 n \rceil\}$ via $O(\log n)$-bit addition and shifts: $\mathsf{TC}^0$), yielding $\mathrm{loc}(v)$ and its length $|\mathrm{loc}(v)|$.
4. For every $v \in V$, its light-edge ancestors are $U_v := \{u \in V : \mathrm{anc}(u, v) \text{ and } u = \mathrm{light}(\mathrm{parent}(u))\}$. For each $u \in U_v$ with parent $z = \mathrm{parent}(u)$, the bit offset $\mathrm{off}_v(u) := \sum_{u' \in U_v,\, \mathrm{strict\_anc}(u', u)} (|\mathrm{loc}(\mathrm{parent}(u'))| + 1)$ is an iterated sum of at most $n$ integers of $O(\log n)$ bits ($\mathsf{TC}^0$). Thus every bit $j \in \{0, \dots, H - 1\}$ of $\mathrm{code}_0(\mathrm{head}(v))$ and of every ancestor prefix $\mathrm{code}(\mathrm{head}(v), q)$ ($q$ a prefix of $\mathrm{loc}(v)$ of length $d \in \{0, \dots, |\mathrm{loc}(v)|\}$) is computable in $\mathsf{TC}^0$.
5. Finally, there are at most $n(\lceil \log_2 n \rceil + 1)$ pairs $(v, d)$ generating all active nodes $(h_P, q)$. For $n \ge 2$, since $|p| \le H = 5\lceil \log_2(n + 1) \rceil + 3 \le 16 \lfloor \log_2 n \rfloor$, each fixed address $p \in \{0, 1\}^{\le H}$ (together with $|p|$) is encoded by at most $16$ fixed-width $\lfloor \log_2 n \rfloor$-bit first-order variables in $\{0, \dots, n - 1\}$ (with $n = 1$ hardcoded as a constant-size circuit). Checking in parallel over all $(v, d)$ whether $\mathrm{code}(\mathrm{head}(v), \mathrm{loc}(v)[0..d)) = p$ ($\mathsf{AC}^0$ string equality) and inspecting all $v' \in P$ sharing prefix $q$ determines $\mathrm{ctrl}(p)$ in $\mathrm{DLOGTIME}$-uniform $\mathsf{TC}^0$. $\square$

---

## Section 4. Stage 2: Fixed-Wiring Pipelined Fan-in-2 Circuit in $\mathrm{DLOGTIME}$-Uniform $\mathsf{NC}^1$

Every node $p \in \mathcal{T}_{\mathrm{full}}$ at height $h := H - |p| \in \{0, 1, \dots, H\}$ carries a fixed-width bundle of $46 M$ wires (indexed by $w \in \{1, \dots, M\}$), holding the disjoint union of the three formats:
- **0-hole slot ($1$ wire per $w$):** $X_p(w) = \mathbf{1}[w \in x_p]$.
- **Type-`M` slot ($14$ wires per $w$):** $T_p(w) = \mathbf{1}[w \in T_p]$ and the $13$-bit one-hot vector $\mathrm{tag}_p(w, \tau)$ ($\tau \in \mathcal{T}_{\mathrm{M}}$).
- **Type-`R` slot ($31$ wires per $w$):** $S_p(w) = \mathbf{1}[w \in S_p]$, two $13$-bit one-hot tag vectors $\tau_{p, 1}(w, \cdot), \tau_{p, 2}(w, \cdot)$ (with `STD` always `0`, normalized to `EMPTY` whenever the world $w$ is constant), and the $4$-bit truth table $V_p(w, b_1 b_2)$ ($b_1, b_2 \in \{0, 1\}$).

Out-of-range world indices ($u \le 0$ or $u > M$) evaluate to constant $0$.

### 4.1. The Linear Ripple Lemma and local upset helpers

**Lemma 4.1 (Linear Ripple Prefix Lemma).** *Suppose Boolean wires $I(1), \dots, I(M)$ satisfy $\mathrm{depth}(I(u)) \le D + 2u$ for all $u \in \{1, \dots, M\}$. Define the fan-in-2 linear ripple chains*
$$\mathrm{PrefOr}(I)[1] := I(1), \quad \mathrm{PrefOr}(I)[u] := \mathrm{PrefOr}(I)[u - 1] \lor I(u) \qquad (2 \le u \le M),$$
*and analogously $\mathrm{PrefAnd}(I)[u] := \mathrm{PrefAnd}(I)[u - 1] \land I(u)$. Then for every $u \in \{1, \dots, M\}$:*
1. $\mathrm{depth}(\mathrm{PrefOr}(I)[u]) \le D + 2u + 1$ and $\mathrm{depth}(\mathrm{PrefAnd}(I)[u]) \le D + 2u + 1$;
2. *for any fixed constant shift $\Delta \ge 0$, $\mathrm{depth}(\mathrm{PrefOr}(I)[\min(M, w + \Delta)]) \le (D + 2\Delta + 1) + 2w$;*
3. *the $\mathrm{succ}$-reductions $I(w) \lor \mathrm{PrefOr}(I)[w - 2]$ and $I(w) \land \mathrm{PrefAnd}(I)[w - 2]$ (for $w \ge 3$, else $I(w)$) have depth $\le D + 2w + 1$.*

*Proof.* By induction on $u$: for $u = 1$, $\mathrm{depth}(I(1)) \le D + 2 < D + 3$. For $u \ge 2$,
$$\mathrm{depth}(\mathrm{PrefOr}(I)[u]) \;=\; 1 + \max\bigl(\mathrm{depth}(\mathrm{PrefOr}(I)[u - 1]),\; \mathrm{depth}(I(u))\bigr) \;\le\; 1 + \max(D + 2u - 1,\; D + 2u) \;=\; D + 2u + 1.$$
(2) substitutes $u = \min(M, w + \Delta) \le w + \Delta$; (3) uses $\mathrm{depth}(\mathrm{PrefOr}(I)[w - 2]) \le D + 2w - 3 < D + 2w$. $\square$

For any upset $T \in U(L_M)$ with $\mathrm{depth}(T(u)) \le D + 2u$, define the constant-offset local predicates (for $u \in \{1, \dots, M\}$):
- $\mathrm{IsMax}(T, u) := T(u) \land \neg T(u + 1) \land \neg T(u + 2)$ (true iff $u = \max(T)$; depth $\le D + 2u + 7$);
- $\mathrm{IsMaxPsi}(T, u) := \mathrm{IsMax}(T, u) \land T(u - 1)$ (for $u \ge 2$; $\mathrm{IsMax}(T, 1)$ for $u = 1$; true iff $T = U_u$);
- $\mathrm{IsMaxPhi}(T, u) := \mathrm{IsMax}(T, u) \land \neg T(u - 1)$ (for $u \ge 2$; $0$ for $u = 1$; true iff $T = U_{u-2, u}$);
- Membership in $\mathrm{SH}(T, d, \mathrm{kind})$ ($d \in \{0, \dots, 4\}$): because an upset $T \in U(L_M)$ satisfies $\max(T) \ge k \iff T(k) \lor T(k + 1)$ for every $k \ge 1$ (if $\max(T) \ge k + 2$ then $k \in \mathrm{succ}(\max(T)) \subseteq T$), we have exact local formulas
  $$\mathbf{1}[u \in \mathrm{SH}(T, d, \psi)] \;=\; T(u + d) \lor T(u + d + 1),$$
  $$\mathbf{1}[u \in \mathrm{SH}(T, d, \phi)] \;=\; T(u + d + 2) \lor T(u + d + 3) \lor \mathrm{IsMax}(T, u + d),$$
  each of depth $\le D + 2u + 16$ (and likewise for $d = 5$, $\mathrm{kind} = \phi$, depth $\le D + 2u + 18$).

**Indicator lookup gadget:** Given an indicator vector $\mathrm{ind}(u)$ (at most one $1$, depth $\le D_1 + 2u$) and a target bit-vector $B(u)$ (depth $\le D_2 + 2u$), the linear ripple chain $\mathrm{PrefOr}_u(\mathrm{ind}(u) \land B(u))[w]$ computes $\bigvee_{u \le w} (\mathrm{ind}(u) \land B(u))$ at depth $\le \max(D_1, D_2) + 2w + 2$ by Lemma 4.1.

### 4.2. Pipelined fan-in-2 realizations of `MakeGen`, `Apply`, and `Compose`

Assume input nodes at height $h - 1$ have all wires at world $u$ ready at depth $\le D + 2u$. We give the exact fan-in-2 circuit for each block and bound its worst-case depth overhead $\Delta_D := \max_{w}(\mathrm{depth}(\text{out}, w) - 2w) - D$, independent of $M$:

1. **`MakeGen` (`J`, `M`, `L`, `R`) on 0-hole input $c \in U(L_M)$:**
   - `J`: $T(w) = 1$, $\mathrm{tag}(w, \mathrm{EMPTY}) = c(w)$, $\mathrm{tag}(w, \mathrm{STD}) = \neg c(w)$ ($\Delta_D = 1$).
   - `M`: $T(w) = 1$, $\mathrm{tag}(w, \mathrm{STD}) = c(w)$, $\mathrm{tag}(w, \mathrm{BOT}) = \neg c(w)$ ($\Delta_D = 1$).
   - `L`: $T(w) = c(w)$, $\mathrm{tag}(w, \mathrm{STD}) = 1$ ($\Delta_D = 0$).
   - `R`:
     - *Threshold upset $S = \widetilde{\mathrm{cap}}(c)$:* For every $v \in L_M$, let $\mathrm{inMin}(v) := 1$ if $v \le 2$, $c(1)$ if $v = 3$, and $c(v - 2) \land c(v - 3)$ if $v \ge 4$ (so when $c(v) = 0$, $v \in \mathrm{Min}_c \iff \mathrm{inMin}(v) = 1$). Directly from the explicit characterization of $\widetilde{\mathrm{cap}}(c)$ in §2.2:
       - for $v = M$: $S(M) = (c(M) \land c(M - 1)) \lor (\neg c(M) \land \mathrm{inMin}(M))$;
       - for $v = M - 1$: $S(M - 1) = c(M) \lor (\neg c(M - 1) \land \mathrm{inMin}(M - 1))$;
       - for $v \le M - 2$: $S(v) = (c(v + 2) \land c(v + 1)) \lor (\neg c(v + 2) \land (c(v + 1) \lor (c(v) \land (1 \text{ if } v = 1 \text{ else } c(v - 1))) \lor (\neg c(v) \land \mathrm{inMin}(v))))$.
       Every bit $S(v)$ inspects only $c(v - 3), \dots, c(v + 2)$ (depth $\le D + 2v + 10$).
     - *Per-world summary $(\tau_1(w), \tau_2(w), V_w)$:* Precompute the ripple prefix-ORs $P_\psi[w] := \mathrm{PrefOr}(\mathrm{IsMaxPsi}(c))[w]$ and $P_\phi[w] := \mathrm{PrefOr}(\mathrm{IsMaxPhi}(c))[w]$, plus $c_{\mathrm{emp}} := \neg c(1) \land \neg c(2)$. At world $w$, partition into eight mutually exclusive cases:
       1. $c(w) = 1$: constant $(1, 1, 1, 1)$, $\tau_1 = \tau_2 = \mathrm{EMPTY}$.
       2. $\neg c(w) \land c_{\mathrm{emp}}$ ($c = \emptyset$, $\mathrm{Min}_c = \{1, 2\}$, $S = U_2$): $\tau_1 = \mathrm{SH}(1, \psi)$, $\tau_2 = \mathrm{SH}(0, \phi)$, $V_w(b_1, b_2) = \neg(\mathbf{1}[1 \preceq w] \land b_1) \land \neg(\mathbf{1}[2 \preceq w] \land b_2)$.
       3. $\neg c(w) \land \mathrm{IsMaxPsi}(c, w - 1)$ ($2 \le w \le M - 1$, $c = U_{w-1}$, $\mathrm{Min}_c = \{w, w + 1\}$, $S = U_{w+1}$): $\tau_1 = \mathrm{SH}(1, \phi)$, $\tau_2 = \mathrm{SH}(0, \phi)$, $V_w = (1, 1, 0, 0)$.
       4. $\neg c(w) \land \mathrm{IsMaxPsi}(c, M - 1)$ ($w = M$, $c = U_{M-1}$, $\mathrm{Min}_c = \{M\}$, $S = U_{M-2, M}$): $\tau_1 = \mathrm{SH}(0, \phi)$, $\tau_2 = \mathrm{EMPTY}$, $V_w = (1, 1, 0, 0)$.
       5. $\neg c(w) \land \mathrm{IsMaxPsi}(c, w - 2)$ ($w \ge 3$, $c = U_{w-2}$, $\mathrm{Min}_c = \{w - 1, w\}$): $\tau_1 = \mathrm{SH}(1, \phi)$, $\tau_2 = \mathrm{SH}(0, \phi)$, $V_w = (1, 0, 1, 0)$.
       6. $\neg c(w) \land \mathrm{IsMaxPsi}(c, w - 3)$ ($w \ge 4$, $c = U_{w-3}$, $\mathrm{Min}_c = \{w - 2, w - 1\}$): $\tau_1 = \mathrm{SH}(1, \phi)$, $\tau_2 = \mathrm{SH}(0, \phi)$, $V_w = (1, 1, 0, 0)$.
       7. $\neg c(w) \land P_\psi[w - 4]$ ($w \ge 5$, $c = U_m$ with $m \le w - 4$, both $m + 1, m + 2 \preceq w$): $\tau_1 = \mathrm{SH}(1, \phi)$, $\tau_2 = \mathrm{SH}(0, \phi)$, $V_w = (1, 0, 0, 0)$.
       8. $\neg c(w) \land P_\phi[\min(M, w + 1)]$ ($c = U_{m-2, m}$ with $2 \le m \le w + 1$, $m \ne w$, $\mathrm{Min}_c = \{m - 1\}$ with $m - 1 \preceq w$ always): $\tau_1 = \mathrm{SH}(0, \phi)$, $\tau_2 = \mathrm{EMPTY}$, $V_w = (1, 1, 0, 0)$.
       Every non-constant world $w$ receives the exact global tag pair $(\tau_1, \tau_2)$ of Theorem 2.6, with worst-case depth overhead $\Delta_D \le 12$.

2. **`Apply` ($f(x)$ for Type-`M` or Type-`R` $f$ and 0-hole $x$):**
   For $T$ (resp. $S$), compute the subset test $\mathrm{subOk}(w, \tau) = \mathbf{1}[\mathrm{decode}(T, w, \tau) \subseteq x]$ for every $\tau \in \mathcal{T}_{\mathrm{M}}$:
   - $\mathrm{BOT} \mapsto 0$; $\mathrm{EMPTY} \mapsto 1$;
   - $\mathrm{STD}$: $\mathrm{succ}$-AND over $u \preceq w$ of $(\neg T(u) \lor x(u))$ via Lemma 4.1(3);
   - $\mathrm{SH}(d, \mathrm{kind})$: $\mathrm{PrefAnd}_{u \le \min(M, w + 1)}(\neg \mathrm{SH}(T, d, \mathrm{kind})(u) \lor x(u))$ via Lemma 4.1(2) (valid because by Theorem 2.2(1) and Theorem 2.6(3), every active shift tag at world $w$ has maximum $\le w + 1$).
   Then MUX by $\mathrm{tag}_f(w)$ (for Type-`M`, $\Delta_D \le 24$) or evaluate $V_w(b_1, b_2)$ with $b_i = \bigvee_\tau (\tau_{f, i}(w, \tau) \land \mathrm{subOk}(w, \tau))$ (for Type-`R`, $\Delta_D \le 29$).

3. **`Compose` (`M o M` and `R o M` — the 17-candidate re-encoding engine):**
   Given $f_1$ with tracked upset $T_1$ (resp. $S_1$) and Type-`M` $f_2 = (T_2, \mathrm{tag}_2)$:
   - Output tracked upset is $T_{\mathrm{new}} := T_1 \cap T_2$ (resp. $S_{\mathrm{new}} := S_1 \cap T_2$), computed bitwise at depth $\le D + 1 + 2w$.
   - For every world $w$ and every input tag $\tau_1 \in \mathcal{T}_{\mathrm{M}}$ of $f_1$, we compute the output tag of $f_2(U_1) := \bigcup_{v \in \max_{\preceq}(U_1)} t_2(v)$ relative to $T_{\mathrm{new}}$, where $U_1 := \mathrm{decode}(T_1, w, \tau_1)$:
     - **Locating maximal elements $\{v_1, v_2\} = \max_{\preceq}(U_1)$ and looking up $\mathrm{tag}_2(v_1), \mathrm{tag}_2(v_2)$:**
       - If $\tau_1 = \mathrm{SH}(d, \psi)$ ($0 \le d \le 4$): $v_1 = \max(T_1) - d$ (indicator $\mathrm{IsMax}(T_1, u + d)$) and $v_2 = \max(T_1) - d - 1$ (indicator $\mathrm{IsMax}(T_1, u + d + 1)$). Lookup $\mathrm{tag}_2(v_1), \mathrm{tag}_2(v_2)$ via indicator-lookup ripples at index $\min(M, w + 1)$ (defaulting to `EMPTY` if no indicator fires).
       - If $\tau_1 = \mathrm{SH}(d, \phi)$ ($0 \le d \le 4$): unique maximal element $v_1 = \max(T_1) - d$ (indicator $\mathrm{IsMax}(T_1, u + d)$), $v_2$ absent (`EMPTY`).
       - If $\tau_1 = \mathrm{STD}$ (`M o M` only, $U_1 = \mathrm{succ}_{L_M}(w) \cap T_1$): partition into six mutually exclusive local cases of $T_1$ near $w$:
         - *Case 0 ($T_1(w) = 1$):* unique maximal element $v_1 = w$ (direct lookup $\mathrm{tag}_2(w)$).
         - *Case 1 ($\neg T_1(w) \land T_1(w - 2) \land T_1(w - 3)$):* maximal elements $\{w - 2, w - 3\}$; since $\neg T_1(w)$ and $T_1(w - 2)$, $\max(T_1) \in \{w - 2, w - 1, w + 1\}$, so $(w - 2, w - 3) = (\max(T_1) - d_A, \max(T_1) - d_B)$ for $(d_A, d_B) \in \{(0, 1), (1, 2), (3, 4)\}$ determined locally by $T_1(w + 1)$ and $T_1(w - 1)$.
         - *Case 2 ($\neg T_1(w) \land T_1(w - 2) \land \neg T_1(w - 3)$):* unique maximal element $v_1 = w - 2$, with $d_A \in \{0, 1, 3\}$ as in Case 1.
         - *Case 3a ($\neg T_1(w) \land \neg T_1(w - 2) \land T_1(w - 3) \land T_1(w - 4)$):* maximal elements $\{w - 3, w - 4\}$; since $\neg T_1(w) \land \neg T_1(w - 2) \land T_1(w - 3)$, $T_1(w + 1) = 0$ (as $w - 2 \preceq w + 1$), so $\max(T_1) \in \{w - 3, w - 1\}$ determined locally by $T_1(w - 1)$, giving $(d_A, d_B) \in \{(0, 1), (2, 3)\}$.
         - *Case 3b ($\neg T_1(w) \land \neg T_1(w - 2) \land T_1(w - 3) \land \neg T_1(w - 4)$):* unique maximal element $v_1 = w - 3$, with $d_A \in \{0, 2\}$ as in Case 3a.
         - *Case 4 ($\neg T_1(w) \land \neg T_1(w - 2) \land \neg T_1(w - 3)$):* if $w \le 4$ then $\mathrm{succ}_{L_M}(w) \cap T_1 = \emptyset$ (`EMPTY`); if $w \ge 5$, then $T_1(w - 1) = 0$ (else $w - 3 \preceq w - 1$ gives $T_1(w - 3) = 1$), so $T_1 \subseteq \{1, \dots, w - 4\}$ and $\mathrm{succ}_{L_M}(w) \cap T_1 = T_1$, whose maximal elements are $v_1 = \max(T_1)$ (indicator $\mathrm{IsMax}(T_1, u)$, $d_A = 0$) and $v_2 = \max(T_1) - 1$ when $T_1$ is $\psi$ (indicator $\mathrm{IsMaxPsi}(T_1, u + 1)$, $d_B = 1$), looked up at index $w - 4$.
     - **`STD` shortcut and 17-candidate `PrefAnd` re-encoding:**
       - Whenever $\tau_1 = \mathrm{STD}$ (`M o M` only) and every existing maximal element $v_i$ has $\mathrm{tag}_2(v_i) = \mathrm{STD}$, we have $t_2(v_1) \cup t_2(v_2) = (\mathrm{succ}(v_1) \cup \mathrm{succ}(v_2)) \cap T_2 = \mathrm{succ}(w) \cap T_1 \cap T_2 = \mathrm{succ}(w) \cap T_{\mathrm{new}}$, so we immediately output `STD`.
       - In **every other** non-`BOT` branch, we claim $\max(T_{\mathrm{new}}) \le w + 6$ and $\max(t_2(v_1) \cup t_2(v_2)) \le w + 1$:
         - If $\tau_1 = \mathrm{SH}(d_1, \cdot)$: $\max(U_1) \le w + 1 \implies \max(T_1) \le w + 5 \implies \max(T_{\mathrm{new}}) \le w + 5$.
         - If $\tau_1 = \mathrm{STD}$ and $T_1(w) = 1$ (Case 0) with $\mathrm{tag}_2(w) = \mathrm{SH}(d_2, \cdot)$: $\max(t_2(w)) \le w \implies \max(T_2) \le w + 4 \implies \max(T_{\mathrm{new}}) \le w + 4$.
         - If $\tau_1 = \mathrm{STD}$ and $T_1(w) = 0$ (Cases 1–4): $\neg T_1(w)$ forces $\max(T_1) \le w + 1 \implies \max(T_{\mathrm{new}}) \le w + 1$.
         - Always $t_2(v_i) \subseteq \mathrm{succ}(v_i)$ with $v_i \le w + 1$, so $\max(t_2(v_1) \cup t_2(v_2)) \le w + 1$.
       - Moreover, each $t_2(v_i)$ belongs to the fixed family of $17$ candidate bit-vectors (all independent of $w$ and ready at depth $\le D + O(1) + 2u$): $\emptyset$ ($1$ vector), $\mathrm{SH}(T_2, d_2, \mathrm{kind}_2)$ ($10$ vectors), and $\mathrm{SH}(T_1, d, \phi) \cap T_2$ for $d \in \{0, 1, 2, 3, 4, 5\}$ ($6$ vectors, since $\mathrm{succ}(v_i) = \mathrm{SH}(T_1, d, \phi)$ whenever $v_i = \max(T_1) - d$).
       - Precompute for every unordered pair $0 \le a \le b < 17$ and every target shift $\sigma \in \{\mathrm{SH}(d, \mathrm{kind})\}$ the ripple equality test
         $$\mathrm{Eq}_{a, b, \sigma}[u] \;:=\; \mathrm{PrefAnd}_{r \le u}\Bigl(\bigl(C_a(r) \lor C_b(r)\bigr) \leftrightarrow \mathrm{SH}(T_{\mathrm{new}}, \sigma)(r)\Bigr)$$
         and emptiness test $\mathrm{Emp}_{a, b}[u] := \mathrm{PrefAnd}_{r \le u}(\neg C_a(r) \land \neg C_b(r))$. Evaluating at $u = \min(M, w + 6)$ decides exact set equality on all of $L_M$ (because both sets are subsets of $\{1, \dots, \min(M, w + 6)\}$) at depth $\le D + O(1) + 2w$, with canonical tie-breaking $\psi$ before $\phi$ (`EMPTY` strictly taking priority over all `SH` tags).
       - **Inductive invariants for `combine_pair_tags` (non-empty `SH` & `STD`-coincidence one-hotness):**
         1. *(Non-empty `SH` invariant):* No reachable Type-`M` or Type-`R` node emits a `SH(d, kind)` tag decoding to $\emptyset$. This holds for `MakeGen` (all emitted `SH` tags decode to nonempty $\mathrm{succ}_{L_M}(u_i)$) and is preserved by `combine_pair_tags` because `EMPTY` takes strict priority over `SH` (`not_be = ~is_bot & ~is_emp`). In particular, in Case 0 (`T_1(w) = 1`), setting `c0_out[EMPTY] = tag_2(w, EMPTY)` (without reading `c0_sh[EMPTY]`) is exact because any active $\mathrm{SH}$ tag of $f_2$ at $w$ decodes to a nonempty upset.
         2. *(One-hotness when `combine_pair_tags` hits $Z = \mathrm{succ}_{L_M}(w) \cap T_{\mathrm{new}} \ne \emptyset$):* Whenever `combine_pair_tags` runs on a non-`BOT`, nonempty result $Z := t_2(v_1) \cup t_2(v_2) \ne \emptyset$, we have $Z \subseteq T_{\mathrm{new}}$ (so $\max(Z) \le m_n := \max(T_{\mathrm{new}})$), and if $m_n \le 4$ then $\max(Z) \ge 1 \ge m_n - 4$ trivially. For $m_n \ge 5$, if $Z \ne \mathrm{succ}_{L_M}(w) \cap T_{\mathrm{new}}$ then Theorem 2.2(3) / Theorem 2.6(2) directly gives $\max(Z) \ge m_n - 4$. Even if $Z = \mathrm{succ}_{L_M}(w) \cap T_{\mathrm{new}}$ (possible in `M o M` when $\tau_1 = \mathrm{SH}$, Case 0 with $\mathrm{tag}_2(w) = \mathrm{SH}$, or Cases 1–4 when not all existing maximal elements have `STD`), we still have $w \ge m_n - 4$: for $\tau_1 = \mathrm{SH}(d_1, \cdot)$, non-empty `SH` and Theorem 2.2(1) give $w \ge \max(U_1) = \max(T_1) - d_1 \ge m_n - 4$; for Case 0 with $\mathrm{tag}_2(w) = \mathrm{SH}(d_2, \cdot)$, $w \ge \max(t_2(w)) = \max(T_2) - d_2 \ge m_n - 4$; and for Cases 1–4 ($T_1(w) = 0$), $\max(T_1) \le w + 1 \implies w \ge m_n - 1 > m_n - 4$. Since $T_{\mathrm{new}}$ is an upset with $m_n \ge 5$, $\{1, \dots, m_n - 2\} \cup \{m_n\} \subseteq T_{\mathrm{new}}$, whence checking $w \in [m_n - 4, m_n - 2]$ ($w \in Z$), $w = m_n - 1$ ($w - 2 = m_n - 3 \in Z$), $w = m_n$ or $w \ge m_n + 2$ ($m_n \in Z$), and $w = m_n + 1$ ($m_n - 2 \in Z$) proves $\max(Z) \ge m_n - 4$ in all cases. Hence at least one of the 10 shift targets matches $Z$, preserving strict one-hotness.
       - **For `R o M` (folding & global tag identity):** Applying this engine to $\tau_{1, 1}(w)$ and $\tau_{1, 2}(w)$ updates $(\tau_1, \tau_2)$ and folds any `BOT` ($\mapsto 0$) or `EMPTY` ($\mapsto 1$) coordinate into $V_w$, preserving the canonical 4-bit truth table $V_w(b_1, b_2) = \mathbf{1}[w \in g_{\mathrm{top}, 1}(R_{c_1}^{(\tilde{b}_1(b_1), \tilde{b}_2(b_2))})]$ of Theorem 2.6 for $g_{\mathrm{bot}, 1} \circ f_2$ (and resetting $\tau_1 = \tau_2 = \mathrm{EMPTY}$ if $V_w$ becomes constant on all four inputs; when only one coordinate collapses to `BOT`/`EMPTY`, $V_w$ becomes independent of that coordinate and leaving `BOT`/`EMPTY` in that slot is harmless because downstream `Apply`, `R o M`, and `R o R` map `BOT` to $0$/`BOT`/`ZERO_FLAT` and `EMPTY` to $1$/`EMPTY`/`ONE_FLAT` while $V_w$ ignores that input). Moreover, every non-constant world $w$ of $f_1 \circ f_2$ is already non-constant in $f_1$, so by inductive hypothesis it receives the exact same input tag pair $(\tau_1^*, \tau_2^*)$, satisfies $v_j \le \min(M, w + 1)$ for all active $v_j \in \max_\preceq(U_{i, 1})$ (Theorem 2.6(3)), and has $t_2(v_j), S_{\mathrm{new}} \subseteq \{1, \dots, \min(M, w + 6)\}$. Hence the `PrefOr` lookup at $\min(M, w + 1)$ and `PrefAnd` checks at $\min(M, w + 6)$ evaluate the exact full-$L_M$ values independent of $w$, and `combine_pair_tags`'s deterministic priority tie-break emits the **identical canonical tag pair** across all non-constant worlds of $f_1 \circ f_2$.
       - Exact unsimplified fan-in-2 worst-case depth overheads (independent of $M$): $\Delta_D = 67$ for `M o M` and $\Delta_D = 65$ for `R o M`.

4. **`Compose` (`M o R` and `R o R`):**
   - Output tracked upset is $S_{\mathrm{new}} := S_2$ (depth $\le D + 2w$).
   - For each $u \in L_M$, pack $\mathrm{sum}_{f_2}(u) = (\tau_{2, 1}(u), \tau_{2, 2}(u), V_{f_2, u})$ together with the non-constancy bit $\mathrm{nc}_2(u) := \neg(\bigwedge_k V_{f_2, u}(k) \lor \bigwedge_k \neg V_{f_2, u}(k))$ into $31$ wires.
   - For every world $w$ and input tag $\tau_1$ of $f_1$, locate the maximal elements $\{v_1, v_2\}$ of $U_1 = \mathrm{decode}(T_1, w, \tau_1)$ using the exact same local cases (Cases 0–4 for `STD`, indicator lookups for `SH`) to obtain the two $31$-bit bundles $F_A = \mathrm{sum}_{f_2}(v_1)$ and $F_B = \mathrm{sum}_{f_2}(v_2)$.
   - By the inductive global tag-identity invariant (established in `MakeGen('R')`, preserved in `R o M`, and preserved here), every non-constant world of $f_2$ shares the exact same global tag pair $(\tau_{2, 1}^*, \tau_{2, 2}^*)$ and carries the canonical truth table $V_{f_2, u}(c_1, c_2) = \mathbf{1}[u \in g_{\mathrm{top}, 2}(R_{c_2}^{(\tilde{c}_1, \tilde{c}_2)})]$. Thus combining $F_A$ and $F_B$ for $U_1 \subseteq g_{\mathrm{top}, 2}(R_{c_2}^{(\tilde{c}_1, \tilde{c}_2)})$ takes the bitwise conjunction $V_{A \land B}(k) := V_A(k) \land V_B(k)$ ($k \in \{0, 1, 2, 3\}$) and selects $(\tau_{2, 1}^*, \tau_{2, 2}^*)$ from whichever of $F_A, F_B$ is non-constant (or `EMPTY, EMPTY` if $V_{A \land B}$ is constant on all four inputs).
   - For `M o R`, MUX across $\mathrm{tag}_{f_1}(w)$ ($\Delta_D = 37$); this directly preserves the canonical 4-bit formula for $(f_1 \circ g_{\mathrm{top}, 2})(R_{c_2}^{(\tilde{c}_1, \tilde{c}_2)})$. For `R o R`, evaluate on $\tau_{1, 1}(w)$ and $\tau_{1, 2}(w)$ to get $F_1, F_2$ and compose their truth tables through $V_{f_1, w}$: $V_{\mathrm{new}}(k) := V_{f_1, w}(V_{F_1}(k), V_{F_2}(k))$ ($k \in \{0, 1, 2, 3\}$, $\Delta_D = 41$), resetting tags to `EMPTY, EMPTY` if $V_{\mathrm{new}}$ is constant. By Theorem 2.6(1) applied to $x = g_{\mathrm{top}, 2}(R_{c_2}^{(\tilde{c}_1, \tilde{c}_2)})$, this preserves the exact canonical 4-bit truth table for all four $(c_1, c_2) \in \{0, 1\}^2$. In particular, at the boundary case $w = u_{1, 1} < u_{2, 1} = w + 1 = u_{1, 2}$ where $F_2$ reads $\mathrm{sum}_{f_2}(w + 1)$ (non-constant in $f_2$) while $F_1$ reads only worlds $\le w < u_{1, 2}$ (constant in $f_2$), Theorem 2.6(3) guarantees that $V_{f_1, w}$ is independent of $b_2$, so $V_{\mathrm{new}}$ ignores $V_{F_2}$ and remains constant on all four inputs, preserving both Theorem 2.6(3) and global tag identity.

### 4.3. Fixed-wiring node MUX, total depth, total size, and $U_E$-uniformity ($\mathrm{DLOGTIME}$-uniform $\mathsf{NC}^1 = \mathsf{ALOGTIME}$)

At every node $p \in \mathcal{T}_{\mathrm{full}}$ of height $h = H - |p|$:
- If $h = 0$ ($|p| = H$), $p$ has no active children by Lemma 3.1(2); it outputs the constant `Leaf` wires selected by $\mathrm{ctrl}(p)$ at depth $\le D_{\mathrm{S1}} + 5 =: D_0$, where $D_{\mathrm{S1}} = O(\log n)$ is the fan-in-2 depth of Stage 1.
- If $h \ge 1$, $p$ runs `Leaf` (`a`, `bot`; embedded leaves may sit at $|p| < H$), `PassLeft`, `PassRight`, `MakeGen` (`J, M, L, R`), `Apply` (`M, R`), and `Compose` (`M o M, M o R, R o M, R o R`) in parallel on its fixed children $p\mathrm{0}, p\mathrm{1}$ and MUXes the $46 M$ output wires using $\mathrm{ctrl}(p)$ (ready at depth $D_{\mathrm{S1}} \le D_0 + c_1(h - 1)$). Each of the three output slots (`0`-hole, Type-`M`, Type-`R`) selects among at most $6$ candidate blocks (or $7$ if primitive $\top$ is included), so pre-decoding $\mathrm{ctrl}(p)$ into one-hot block-select bits (at depth $\le D_0$) and taking a balanced 1-of-6 MUX adds at most $4$ gates of depth ($67 + 4 = 71 \le 76$). Setting $c_1 := 76$, induction on $h$ proves that every wire at node $p$ and world $w \in L_M$ has fan-in-2 depth
$$\mathrm{depth}(p, w) \;\le\; D_0 + 76 h + 2 w.$$
At the root $p = \varepsilon$ ($h = H = 5\lceil \log_2(n + 1) \rceil + 3$, $w \le M = 2\lceil \log_2(n + 1) \rceil + 3$), every output wire $X_\varepsilon(w) = \mathbf{1}[w \in \llbracket \alpha \rrbracket_{L_M}]$ has fan-in-2 depth
$$D_0 + 76 H + 2 M \;=\; O(\log n).$$

**Size:** Stage 1 has size $\mathrm{poly}(n)$. Each of the $2^{H+1} - 1 = O(n^5)$ nodes of $\mathcal{T}_{\mathrm{full}}$ contains $O(M) = O(\log n)$ fan-in-2 gates (the $17 \times 18 / 2 \times 11 = 1683$ ripple chains of length $M$ contribute $O(M)$ gates per node), so Stage 2 has size $O(n^5 \log n) = \mathrm{poly}(n)$.

**$U_E$-uniformity ($\mathrm{DLOGTIME}$-uniform $\mathsf{NC}^1 = \mathsf{ALOGTIME}$):** By Ruzzo (1981) and Vollmer (1999, Theorem 4.28), membership in $\mathrm{DLOGTIME}$-uniform $\mathsf{NC}^1 = \mathsf{ALOGTIME}$ is equivalent to deciding the *extended connection language*
$$L_{EC} \;:=\; \bigl\{\langle 1^n, g, \pi, h \rangle : \pi \in \{L, R\}^{\le c \log n} \text{ traces from gate } g \text{ to gate } h \text{ in } C_n\text{ (or gives } \mathrm{type}(g) \text{ if } \pi = \varepsilon\text{)}\bigr\}$$
in deterministic $O(\log n)$ time on a random-access Turing machine. Stage 1 computes $\mathrm{ctrl}(p)$ in $\mathsf{FO}(\mathrm{BIT}, \mathrm{MAJ}) = U_E\text{-uniform }\mathsf{TC}^0 \subseteq U_E\text{-uniform }\mathsf{NC}^1$ (Barrington–Immerman–Straubing 1990, Theorem 8.3). Each Stage 2 gate is addressed by the $O(\log n)$-bit tuple $(\mathrm{stage2}, p, \mathrm{block}, \mathrm{sub\_id}, w)$, where $p \in \{0, 1\}^{\le H}$ has $O(\log n)$ bits, $(\mathrm{block}, \mathrm{sub\_id})$ takes values in a **fixed constant-size set** (every internal `or_tree`, `and_tree`, `mux`, and local case inside a single node has $O(1)$ gates independent of $n$ and $M$), and $w \in \{1, \dots, M\}$ has $O(\log\log n)$ bits.

To decide $\langle 1^n, g, \pi, h \rangle \in L_{EC}$ in deterministic $O(\log n)$ time:
1. Using random access to $1^n$, determine $n$ in binary in $O(\log n)$ time and compute $M = 2\lceil\log_2(n + 1)\rceil + 3$ and $H = 5\lceil\log_2(n + 1)\rceil + 3$. If $g$ lies in Stage 1, immediately invoke Stage 1's $U_E$-uniformity decider in $O(\log n)$ time.
2. Otherwise ($g = (\mathrm{stage2}, p, \mathrm{block}, \mathrm{sub\_id}, w)$), initialize four work tapes in $O(\log n)$ time:
   - Tape 1 holds $p$ with head at its rightmost bit ($O(|p|) = O(H) = O(\log n)$);
   - Tape 2 holds the unary height $1^{H - |p|}$ ($O(H) = O(\log n)$);
   - Tapes 3 and 4 hold the **unary** world index $1^w$ and its **unary** complement $1^{M - w}$ ($O(M) = O(\log n)$, avoiding the $O(\log\log n)$ per-step overhead of binary arithmetic);
   - finite-state control stores $(\mathrm{block}, \mathrm{sub\_id})$.
3. Step sequentially through $\pi = \pi_1 \dots \pi_t$ ($t = O(\log n)$):
   - Every boundary check required by the fixed wiring ($w \le 4$, $w = 1$, $M - w \le 5$, $H - |p| = 0$) peeks at most $6$ cells on Tapes 2–4 in $O(1)$ time.
   - Any intra-node wire step updates $(\mathrm{block}, \mathrm{sub\_id})$ and shifts $w$ by a constant $\Delta \in [-6, +6]$ (with `[1, M]` clamping, including `w -> w - 1` along linear ripple chains and `w -> min(M, w + 6)` at `PrefAnd` lookups), which moves Tapes 3 and 4 by $|\Delta| \le 6$ cells in **$O(1)$ worst-case time**.
   - Any child-crossing wire step to $p\mathrm{0}$ or $p\mathrm{1}$ appends `0` or `1` to Tape 1 and decrements Tape 2 by $1$ cell in **$O(1)$ time**.
   - If a wire crosses from Stage 2 into Stage 1 at $(\mathrm{stage2}, p, \mathrm{ctrl}) \to (\mathrm{stage1}, p, \mathrm{ctrl})$, all remaining steps $\pi_{i+1}\dots\pi_t$ stay inside Stage 1: in $O(\log n)$ time, partition $p$ on Tape 1 into at most $16$ $\lfloor \log_2 n \rfloor$-bit blocks (for $n \ge 2$; $n = 1$ hardcoded) and hand the remaining suffix $\pi_{i+1}\dots\pi_t$ to Stage 1's $U_E$-uniformity decider.
4. If $\pi$ ends inside Stage 2, convert unary $1^w$ on Tape 3 back to binary in $O(M) = O(\log n)$ time and compare with $h$.

Total time is $O(\log n) + |\pi| \cdot O(1) + O(\log n) = O(\log n)$, establishing $L_{EC} \in \mathrm{DLOGTIME}$ (and directly yielding an $\mathsf{ALOGTIME}$ top-down evaluation algorithm with the same unary-tape state).

---

## Section 5. $\mathsf{NC}^1$-Completeness of $\mathrm{TAUT}(\mathrm{IPC}_1)$ and $\mathrm{EqRNformula}$

**Upper bounds ($\in \mathrm{DLOGTIME}$-uniform $\mathsf{NC}^1 = \mathsf{ALOGTIME}$):**
- For $\mathrm{TAUT}(\mathrm{IPC}_1)$: by Lemma 1.2(4), output the single root wire $X_\varepsilon(M)$ (gated by Stage 1's syntax-validity bit). Total depth $O(\log n)$, size $\mathrm{poly}(n)$, $U_E$-uniform by §4.3.
- For $\mathrm{EqRNformula}(\alpha, (i, x))$: given total input length $n$, we have $|\alpha| \le n$; Stage 1 locates the pair delimiter in $\mathsf{FO}$ and parses the prefix substring $\alpha$ before it. The index $(i, x)$ is validated in $\mathrm{DLOGTIME}$-uniform $\mathsf{AC}^0$: reject immediately if syntax is invalid, $(i, x)$ is malformed (e.g., $(0, \psi)$, $(0, \phi)$, or $(i, \top)/(i, \bot)$ with $i \ge 1$), or $i > M - 2$ (for binary $i$, a direct $\mathsf{FO}(\mathrm{BIT})$ comparison; for contiguous unary `1^i`, an $\mathsf{FO}(\mathrm{BIT})$ substring length check). Otherwise construct the $M$-bit target upset vector $Y(w)$ of $(i, x)$ from Lemma 1.2(3) in $\mathrm{DLOGTIME}$-uniform $\mathsf{AC}^0$ and output $\bigwedge_{w=1}^M (X_\varepsilon(w) \leftrightarrow Y(w))$ via a balanced binary AND-tree of depth $\lceil \log_2 M \rceil + 3 = O(\log \log n)$. In $L_{EC}$, descending at most $\lceil \log_2 M \rceil$ steps from the root of this AND-tree directly yields the binary index $w \in \{1, \dots, M\}$ in $O(\log M) = O(\log\log n)$ time before entering Stage 2's $O(M) = O(\log n)$ unary-tape initialization or the $\mathsf{FO}(\mathrm{BIT})$ circuit for $Y(w)$. Total depth $O(\log n)$, size $\mathrm{poly}(n)$, $U_E$-uniform.

**Lower bounds ($\mathsf{NC}^1$-hardness under first-order reductions):**
We reduce from the $\mathsf{NC}^1$-complete **balanced alternating monotone Boolean formula value problem** ($\mathrm{AMBFVP}$; Buss 1987; Barrington–Immerman–Straubing 1990; Vollmer 1999): given a bitstring $y = y_0 \dots y_{2^d - 1} \in \{0, 1\}^{2^d}$ ($d \ge 0$, input length $N = 2^d$), decide whether the complete binary tree of height $d$ — with leaves $y_0, \dots, y_{2^d - 1}$ and internal nodes at depth $r \in \{0, \dots, d - 1\}$ labeled $\circ_r = \wedge$ (even $r$) or $\circ_r = \vee$ (odd $r$) — evaluates to $1$.

Map $y$ to a fully parenthesized variable-free formula $F(y) \in \mathrm{IL}_0 \subseteq \mathrm{IL}_1$ over the exact $7$-symbol alphabet $\{a, \bot, (, ), \wedge, \vee, \to\}$ recursively by setting
- for leaf $b \in \{0, 1\}^d$: $F_b := (\bot \wedge \bot)$ if $y_b = 0$, and $F_b := (\bot \to \bot)$ if $y_b = 1$ (both of fixed length $L(0) = 5$, evaluating in $U(L_M)$ to $\emptyset$ and $L_M$, respectively);
- for internal node $p \in \{0, 1\}^r$ ($0 \le r < d$): $F_p := (F_{p\mathrm{0}} \circ_r F_{p\mathrm{1}})$.

Every subtree of height $h = d - r$ has exact, $y$-independent symbol length $L(h) = 2 L(h - 1) + 3 = 2^{h+3} - 3$ (so $|F(y)| = 2^{d+3} - 3 = 8N - 3$). Writing $\mathrm{val}(p) := \sum_{j=0}^{r-1} p_j 2^{r-1-j}$ and $\mathrm{popcount}(p) := \sum_{j=0}^{r-1} p_j$, an immediate induction on $r$ gives the exact $0$-indexed starting position of subtree $p \in \{0, 1\}^r$ inside $F(y)$:
$$\mathrm{start}_r(p) \;=\; r + 2^{d - r + 3} \mathrm{val}(p) - 2\,\mathrm{popcount}(p)$$
(base $\mathrm{start}_0(\varepsilon) = 0$; left child $\mathrm{start}_{r+1}(p\mathrm{0}) = \mathrm{start}_r(p) + 1$; right child $\mathrm{start}_{r+1}(p\mathrm{1}) = \mathrm{start}_r(p) + 1 + L(d - r - 1) + 1 = \mathrm{start}_r(p) + 2^{d-r+2} - 1$). The $3$ structural symbols of internal node $p \in \{0, 1\}^r$ ($0 \le r < d$, $h = d - r \ge 1$) occupy positions $\mathrm{start}_r(p)$ (`(`), $\mathrm{start}_r(p) + 2^{h+2} - 2$ ($\circ_r$), and $\mathrm{start}_r(p) + 2^{h+3} - 4$ (`)`), while leaf $b \in \{0, 1\}^d$ occupies $[\mathrm{start}_d(b),\; \mathrm{start}_d(b) + 5)$ with `(`, $\bot$, ($\wedge$ if $y_b = 0$ else $\to$), $\bot$, `)` — only the middle symbol depends on $y_b$.

Since $r \le d = \log_2 N$, the function $\mathrm{popcount}(p)$ on $O(\log N)$ bits is computable in $\mathsf{FO}(\mathrm{BIT}) = \mathrm{DLOGTIME}$-uniform $\mathsf{AC}^0$ (Denenberg–Gurevich–Shelah 1986; Barrington–Immerman–Straubing 1990; Vollmer 1999: partitioning $p$ into $O(\log N / \log\log N)$ blocks of $\lfloor \frac{1}{2}\log_2\log_2 N \rfloor$ bits, existentially quantifying the running block-count sequence in $O(1)$ first-order variables of $\log_2 N$ bits, and checking each block transition in $\mathsf{FO}(\mathrm{BIT})$). Every output position $i \in \{0, \dots, 8N - 4\}$ matches a unique $(r, p)$ (quantifiable with $O(1)$ first-order variables), so $y \mapsto F(y)$ is a $\mathrm{DLOGTIME}$-uniform $\mathsf{FO}(\mathrm{BIT})$ reduction. Appending the fixed constant-length suffix for `(0, \top)` yields an $\mathsf{FO}(\mathrm{BIT})$ reduction to $\mathrm{EqRNformula}$. Because variable-free formulas evaluate identically in $U(L_M)$ and classical Boolean logic ($\llbracket F(y) \rrbracket_{L_M} = L_M$ iff $\mathrm{val}_{\mathrm{Bool}}(y) = 1$, else $\emptyset$),
$$\mathrm{val}_{\mathrm{Bool}}(y) = 1 \;\iff\; F(y) \in \mathrm{TAUT}(\mathrm{IPC}_1) \;\iff\; \langle F(y), (0, \top) \rangle \in \mathrm{EqRNformula}.$$
Combining upper and lower bounds proves Theorem 1. $\blacksquare$

---

## Verification

Machine verification is performed by the exact zero-float, AST-self-audited verifier [`verify.py`](verify.py) under `.venv/bin/python -B -W error -u`:
1. AST self-audit (zero floats, zero float division, zero prohibited imports).
2. Exact $L_M$ Heyting algebra vs. Appendix A Rieger–Nishimura operation table, injectivity for rank $\le M - 2$ ($M = 5..11$), and Fibonacci bound $\mathrm{fib}(2k + 1) \ge 2^k$.
3. Exact Gap-4 Theorem verification across all reachable $(t, T)$ pairs in $S^\circ(L_M)$ ($M = 4, 6, 8, 10$: up to $1{,}994$ pairs) and full $S(L_M)$ ($M = 3..6$: up to $1{,}075$ pairs), confirming `subset_fails = 0` and `max_gap = 4` identically.
4. Exhaustive gate-level circuit verification (`make_gen`, `apply_ctx`, `compose_ctx`) with strict one-hot invariants across all upsets on $L_3..L_{12}$, full reachable monoid closure on $L_3$ ($348$ states / $39$ functions) and $L_4$ ($1{,}033$ states / $123$ functions), the explicit Case 3a witness $L_{\{1,2\}} \circ R_\emptyset$ on $L_5$, and $600$ composed 4-type stress pairs across $L_5, L_6, L_8, L_{10}$.
5. Strict unsimplified (zero constant-folding) fan-in-2 depth measurements across $M = 20, 24, 32, 48$, confirming strictly $M$-invariant worst-case depth overheads `(MakeGen, Apply, M o M, M o R, R o M, R o R) = (12, 29, 67, 37, 65, 41)`.
6. End-to-end Stage 1 (dyadic heavy-path addressing, height bound $H$, strict injectivity of $\mathrm{code}(h_P, q)$, explicit fixed-tree $\mathcal{T}_{\mathrm{full}}$ evaluation) + Stage 2 gate-level circuit evaluation on Rieger–Nishimura formulas $\psi_1..\psi_8, \phi_1..\phi_8$, tautologies, combs, ladder-climber + `R/M` wraps, random trees, and the exact balanced alternating monotone `BFVP` $\mathsf{FO}(\mathrm{BIT})$ string/offset reduction (`L(h) = 2^{h+3} - 3`, `start_r(p) = r + 2^{d-r+3}\mathrm{val}(p) - 2\,\mathrm{popcount}(p)` over $d = 0..4$).
