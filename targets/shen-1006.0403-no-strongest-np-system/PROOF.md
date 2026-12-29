# Non-Existence of a Strongest NP-Logic System under Model-Equivalent Reductions

**Resolves:** Conjecture in Yuping Shen and Xishun Zhao, *"NP-Logic Systems and Model-Equivalence Reductions"*, `arXiv:1006.0403` (*EPTCS* `24`, pp. 130–138, 2010, `doi:10.4204/EPTCS.24.17`; journal version *JCST* 2010, `doi:10.1007/s11390-010-9408-z`), `zhao-cca-2010.tex` lines 788–790:

> We conjecture that there is no strongest NP-system under some conjecture in computational complexity.

We confirm the conjecture across every natural reading of "NP-system":
1. **Unconditionally** for unrestricted poly-size NP-systems (under both $\preceq_{\mathrm{ptime}}$ and $\preceq_{\mathrm{pspace}}$);
2. **Unconditionally** for computable (decidable) poly-size NP-systems (under both $\preceq_{\mathrm{ptime}}$ and $\preceq_{\mathrm{pspace}}$);
3. **Unconditionally** against any fixed class $\mathcal{C}$ such as $\mathrm{PSPACE}$ or $\mathrm{EXPTIME}$ (under $\preceq_{\mathrm{ptime}}$, via Space/Time Hierarchy Theorems);
4. **Under $\mathrm{PH}$ non-collapse** strictly *within* the class of poly-size NP-systems with model checking in $\mathrm{PH}$ (under $\preceq_{\mathrm{ptime}}$; indeed every $\mathrm{PH}$-NP-system admits a strictly stronger $\mathrm{PH}$-NP-system via disjoint union).

Moreover, all four proofs depend only on $|\mathrm{Mod}_{R_1}(t)| = |\mathrm{Mod}_{R_2}(f(t))|$, so they hold verbatim under both the literal Definition 2 (`g_t` a bijection $\mathrm{Mod}_{R_1}(t) \to \mathrm{Mod}_{R_2}(f(t))$) and the stronger reading where $g_t$ is a bijection $S_1 \to S_2$ preserving membership (and even if $g$ were not required to be computable).

---

## 1. The Parity-Free Indicator System $\mathcal{L}_A$

For any language $A \subseteq \{0, 1\}^*$, define the logic system
$$\mathcal{L}_A = (\Gamma_A, \Delta_A, T_A, S_A, R_A)$$
with $\Gamma_A = \{0, 1\}$, $\Delta_A = \{a, b\}$, $T_A = \{0, 1\}^*$, $S_A = \{a, b\}^*$, and
$$R_A(t, w) \;\iff\; |w| = |t| + 1 \;\land\; \Big(w = a^{|t|+1} \;\lor\; \big(w = b^{|t|+1} \land t \in A\big)\Big).$$

**Lemma 1 (Properties of $\mathcal{L}_A$).**
1. $\Gamma_A$ and $\Delta_A$ are nonempty, finite, and disjoint; $T_A$ and $S_A$ are decidable in polynomial time (Definition `\ref{d-1}`).
2. $\mathcal{L}_A$ is a poly-size logic system with exact polynomial $p(n) = n + 1$ (Definition `\ref{d-3}`: $R_A(t, w) \implies |w| = |t| + 1$).
3. $\mathcal{L}_A$ is an NP-logic system: for every $t \in T_A$, $a^{|t|+1} \in S_A$ satisfies $R_A(t, a^{|t|+1})$, so $\{t \in T_A : \exists w \in S_A,\, R_A(t, w)\} = \{0, 1\}^* \in \mathrm{P} \subseteq \mathrm{NP}$.
4. For every $t \in \{0, 1\}^*$, since $|t| + 1 \ge 1$ implies $a^{|t|+1} \neq b^{|t|+1}$, we have
   $$\mathrm{Mod}_{R_A}(t) = \begin{cases} \{a^{|t|+1}, b^{|t|+1}\} & \text{if } t \in A, \\ \{a^{|t|+1}\} & \text{if } t \notin A, \end{cases} \qquad\text{so}\qquad |\mathrm{Mod}_{R_A}(t)| = \begin{cases} 2 & \text{if } t \in A, \\ 1 & \text{if } t \notin A. \end{cases}$$
5. If $\mathcal{L}_A \preceq_{\mathrm{ptime}} \mathcal{L}^*$ (or $\mathcal{L}_A \preceq_{\mathrm{pspace}} \mathcal{L}^*$) for some logic system $\mathcal{L}^* = (\Gamma^*, \Delta^*, T^*, S^*, R^*)$ via $(f, g)$, then for every $t \in \{0, 1\}^*$, we have $f(t) \in T^*$ and
   $$t \in A \;\iff\; |\mathrm{Mod}_{R^*}(f(t))| = 2.$$

*Proof.* Items (1)–(4) are immediate. For (5), Definition `\ref{d-2}` gives a bijection $g_t : \mathrm{Mod}_{R_A}(t) \to \mathrm{Mod}_{R^*}(f(t))$ for every $t \in T_A = \{0, 1\}^*$, so $|\mathrm{Mod}_{R^*}(f(t))| = |\mathrm{Mod}_{R_A}(t)| \in \{1, 2\}$, which equals $2$ iff $t \in A$. $\square$

---

## 2. Unconditional Theorems

### Theorem 1 (Unrestricted Poly-Size NP-Systems)
Under Definition `\ref{d-1}`–`\ref{d-3}`, there is **no** strongest poly-size NP-logic system under either $\preceq_{\mathrm{ptime}}$ or $\preceq_{\mathrm{pspace}}$.

*Proof.* Suppose $\mathcal{L}^* = (\Gamma^*, \Delta^*, T^*, S^*, R^*)$ is any poly-size NP-logic system. There are only countably many polynomial-space (hence also polynomial-time) computable functions $f : \{0, 1\}^* \to (\Gamma^*)^*$. For each such $f$, at most one language $A_f \subseteq \{0, 1\}^*$ can satisfy $A_f = \{t \in \{0, 1\}^* : |\mathrm{Mod}_{R^*}(f(t))| = 2\}$. Since $\mathcal{P}(\{0, 1\}^*)$ is uncountable ($2^{\aleph_0} > \aleph_0$), there exists $A \subseteq \{0, 1\}^*$ distinct from every $A_f$. By Lemma 1(5), $\mathcal{L}_A \not\preceq_{\mathrm{pspace}} \mathcal{L}^*$ (and hence $\mathcal{L}_A \not\preceq_{\mathrm{ptime}} \mathcal{L}^*$). $\square$

### Theorem 2 (Computable Poly-Size NP-Systems)
There is **no** strongest poly-size NP-logic system with computable relation $R$ under either $\preceq_{\mathrm{ptime}}$ or $\preceq_{\mathrm{pspace}}$.

*Proof.* Suppose $\mathcal{L}^* = (\Gamma^*, \Delta^*, T^*, S^*, R^*)$ is any poly-size NP-logic system with computable $R^*$ and polynomial witness-length bound $p^*(n)$. Since $S^*$ is poly-time decidable and $\Delta^*$ is finite, the model count
$$c(u) := \begin{cases} |\{w \in S^* \cap (\Delta^*)^{p^*(|u|)} : R^*(u, w)\}| & \text{if } u \in T^*, \\ 0 & \text{if } u \notin T^* \end{cases}$$
is a total computable function $(\Gamma^*)^* \to \mathbb{N}$ (we only need to enumerate the finitely many strings of length $p^*(|u|)$ over $\Delta^*$).

Let $\{f_e\}_{e \in \mathbb{N}}$ be a standard effective enumeration of all total polynomial-space computable functions $f : \{0, 1\}^* \to (\Gamma^*)^*$ (enumerating pairs $(M_i, k)$ of deterministic transducers $M_i$ and degree bounds $k \ge 1$, enforcing a work-tape space cap $B := |t|^k + k$ and the exact configuration-count step clock $|Q_i| \cdot (|t| + 2) \cdot B \cdot |\Sigma_i|^B$ — depending uniformly on $(i, k, |t|)$ — so every $f_e$ is total and halts, returning the empty string if a branch exceeds its space or time bound; note that every genuine poly-space transducer $f$ agrees with some $f_e$ on all inputs!).

Define the language
$$A := \{ 0^{e+1} : e \in \mathbb{N} \text{ and } c(f_e(0^{e+1})) \neq 2 \}.$$
Since $f_e$ and $c$ are total computable functions (uniformly in $e$), $A$ is **computable**, and hence $R_A$ is **computable**. By Lemma 1(1)–(3), $\mathcal{L}_A$ is a computable poly-size NP-logic system. Yet for every poly-space (in particular, every poly-time) computable function $f : \{0, 1\}^* \to (\Gamma^*)^*$, choosing $e$ with $f = f_e$ gives:
- if $0^{e+1} \in A$, then $c(f(0^{e+1})) \neq 2 = |\mathrm{Mod}_{R_A}(0^{e+1})|$;
- if $0^{e+1} \notin A$, then $c(f(0^{e+1})) = 2 \neq 1 = |\mathrm{Mod}_{R_A}(0^{e+1})|$.

By Lemma 1(5), $\mathcal{L}_A \not\preceq_{\mathrm{pspace}} \mathcal{L}^*$ (and hence $\mathcal{L}_A \not\preceq_{\mathrm{ptime}} \mathcal{L}^*$). $\square$

*(Remark: replacing $0^{e+1}$ by a strict ordering of inputs allows making $A$ strictly computable in deterministic time/space bounded by a single recursive envelope, and in fact restricting to poly-time transducers yields a strictly stronger computable system $\mathcal{L}^* \prec_{\mathrm{ptime}} \mathcal{L}^* \oplus \mathcal{L}_A$ via Section 3 below.)*

### Theorem 3 (Against Fixed Complexity Classes $\mathcal{C}$: `PSPACE`, `EXPTIME`, `ELEMENTARY`)
Let $\mathcal{C}$ be any complexity class closed under polynomial-time many-one reductions ($\le_m^p$) such that:
1. for every poly-size logic system $\mathcal{L}^*$ with $R^* \in \mathcal{C}$, the language $E_2(\mathcal{L}^*) := \{u \in T^* : |\mathrm{Mod}_{R^*}(u)| = 2\}$ belongs to $\mathcal{C}$; and
2. there exists a language $A \notin \mathcal{C}$.

Then no $\mathcal{C}$-model-checking poly-size NP-system $\mathcal{L}^*$ satisfies $\mathcal{L}_A \preceq_{\mathrm{ptime}} \mathcal{L}^*$. In particular, unconditionally:
- for $\mathcal{C} = \mathrm{PSPACE}$: $E_2(\mathcal{L}^*) \in \mathrm{PSPACE}$ (scan all $w \in (\Delta^*)^{p^*(|u|)}$ in polynomial space, maintaining a count capped at $3$ and checking count $= 2$), while $A \in \mathrm{DSPACE}(2^n) \setminus \mathrm{PSPACE}$ exists by the Space Hierarchy Theorem (Stearns–Hartmanis–Lewis 1965);
- for $\mathcal{C} = \mathrm{EXPTIME} = \bigcup_{c \ge 1} \mathrm{DTIME}(2^{n^c})$: $E_2(\mathcal{L}^*) \in \mathrm{EXPTIME}$ (at most $|\Delta^*|^{p^*(|u|)} = 2^{O(|u|^d)}$ candidates, each checked in time $2^{O((|u|+p^*(|u|))^c)}$), while $A \in \mathrm{DTIME}(2^{2^n}) \setminus \mathrm{EXPTIME}$ exists by the Time Hierarchy Theorem (Hartmanis–Stearns 1965);
- for $\mathcal{C} = \mathrm{ELEMENTARY}$: $E_2(\mathcal{L}^*) \in \mathrm{ELEMENTARY}$, while $A \notin \mathrm{ELEMENTARY}$ exists by diagonalization.

*Proof.* If $\mathcal{L}_A \preceq_{\mathrm{ptime}} \mathcal{L}^*$ via poly-time $f$, then by Lemma 1(5), $t \in A \iff f(t) \in E_2(\mathcal{L}^*)$, so $A \le_m^p E_2(\mathcal{L}^*) \in \mathcal{C}$, contradicting $A \notin \mathcal{C}$. $\square$

*(Remark: for $\mathcal{C} = \mathrm{ELEMENTARY}$, choosing $A$ outside $\mathrm{ELEMENTARY}$ shows no $\mathrm{ELEMENTARY}$ system dominates all computable systems; moreover, strictly **within** $\mathrm{ELEMENTARY}$ itself, Theorem 3(1) applies to every fixed tower level $k\text{-}\mathrm{EXPTIME}$ and jumps to $(k+1)\text{-}\mathrm{EXPTIME} \subseteq \mathrm{ELEMENTARY}$, so unconditionally there is **no** strongest $\mathrm{ELEMENTARY}$-model-checking NP-system **within** $\mathrm{ELEMENTARY}$ under $\preceq_{\mathrm{ptime}}$!)*

---

## 3. Strictly Within $\mathrm{PH}$-Model-Checking NP-Systems (Under $\mathrm{PH}$ Non-Collapse)

### Lemma 2 (Disjoint Union $\mathcal{L}_1 \oplus \mathcal{L}_A$)
Let $\mathcal{L}^* = (\Gamma^*, \Delta^*, T^*, S^*, R^*)$ be any poly-size NP-logic system with witness-length bound $|v| = p^*(|u|)$. Because Definition `\ref{d-3}` requires exact equality $|v| = p^*(|u|)$, we keep $p^*(|u|)$ for evaluating the source witness length and choose a monotone bounding polynomial $q(n) := C(n+1)^r \ge \max_{0 \le m \le n} p^*(m)$ with integers $C, r \ge 1$ (if $p^*(|u|) < 0$ for some small $|u|$, then $\mathrm{Mod}_{R^*}(u) = \emptyset$ and $R_\oplus(0\,\mathrm{enc}_\Gamma(u), w)$ is simply false for all $w$).

Fix fixed-width injective encodings $\mathrm{enc}_\Gamma : \Gamma^* \to \{0, 1\}^c$ and $\mathrm{enc}_\Delta : \Delta^* \to \{a, b\}^d$ (with constants $c, d \ge 1$, extended letter-by-letter to strings), and define the monotone polynomial
$$p_\oplus(n) := d \cdot q(n) + n + 1 \ge 1.$$
Define $\mathcal{L}_\oplus = (\{0, 1\}, \{a, b\}, T_\oplus, S_\oplus, R_\oplus)$ by:
- $T_\oplus := \{0\,\mathrm{enc}_\Gamma(u) : u \in T^*\} \cup \{1\,u : u \in \{0, 1\}^*\}$ (poly-time decidable, since the leading bit identifies the branch, $c \mid (|t|-1)$ and injectivity allow poly-time decoding of $u$, and $T^*$ is poly-time decidable);
- $S_\oplus := \{a, b\}^*$ (poly-time decidable);
- For $t \in T_\oplus$ of length $n = |t|$ and $w \in \{a, b\}^*$, set $R_\oplus(t, w)$ iff $|w| = p_\oplus(n)$ and:
  - if $t = 0\,\mathrm{enc}_\Gamma(u)$: $w = \mathrm{enc}_\Delta(v)\, a^{p_\oplus(n) - d\,p^*(|u|)}$ for some $v \in S^*$ with $|v| = p^*(|u|)$ and $R^*(u, v)$;
  - if $t = 1\,u$: $w = a^{p_\oplus(n)}$ or ($w = b^{p_\oplus(n)}$ and $u \in A$).

Then:
1. $\mathcal{L}_\oplus$ is a poly-size NP-logic system with disjoint alphabets $\{0,1\} \cap \{a,b\} = \emptyset$ and exact witness length $|w| = p_\oplus(|t|)$.
   *(Check nonnegativity of padding: since $|u| \le 1 + c|u| = n$, we have $d\,p^*(|u|) \le d\,q(|u|) \le d\,q(n) < p_\oplus(n)$. Check model existence in $\mathrm{NP}$: on $0\,\mathrm{enc}_\Gamma(u)$ run the $\mathrm{NP}$ decider for $\exists v\, R^*(u, v)$; on $1\,u$ accept unconditionally since $a^{p_\oplus(n)}$ is a model.)*
2. $\mathcal{L}^* \preceq_{\mathrm{ptime}} \mathcal{L}_\oplus$ via $f_1(u) = 0\,\mathrm{enc}_\Gamma(u)$ and $g_1(u, v) = \mathrm{enc}_\Delta(v)\, a^{p_\oplus(1+c|u|) - d\,p^*(|u|)}$.
   *(Since $\mathrm{enc}_\Delta$ is injective and the suffix length is fixed by $|u|$, $g_{1, u}$ is a poly-time bijection $\mathrm{Mod}_{R^*}(u) \to \mathrm{Mod}_{R_\oplus}(f_1(u))$.)*
3. $\mathcal{L}_A \preceq_{\mathrm{ptime}} \mathcal{L}_\oplus$ via $f_2(u) = 1\,u$ and $g_2(u, w) = a^{p_\oplus(|u|+1)}$ if $w = a^{|u|+1}$, else $b^{p_\oplus(|u|+1)}$.
   *(Since $p_\oplus(|u|+1) \ge 1$, $a^{p_\oplus(|u|+1)} \neq b^{p_\oplus(|u|+1)}$, so $g_{2, u}$ is a poly-time bijection $\mathrm{Mod}_{R_A}(u) \to \mathrm{Mod}_{R_\oplus}(f_2(u))$.)*
4. If $R^* \in \mathcal{C}_1$ and $A \in \mathcal{C}_2$ with $\mathcal{C}_1 \subseteq \mathcal{C}_2$ (and $\mathcal{C}_2$ closed under $\le_m^p$ / poly-time branching), then $R_\oplus \in \mathcal{C}_2$.

*(Note: in `L_\oplus`, even if one asks that model existence be `NP`-complete rather than trivial `P`, whenever $\mathcal{L}^*$ has `NP`-complete model existence — e.g., take $\mathcal{L}^* \oplus (\mathrm{PF}, \mathrm{TA}, \mathrm{Sat})$ — $\mathcal{L}_\oplus$ inherits `NP`-complete model existence too.)*

### Theorem 4 (No Strongest $\mathrm{PH}$-Model-Checking NP-System under $\mathrm{PH}$ Non-Collapse)
Assume the Polynomial Hierarchy $\mathrm{PH} = \bigcup_{k \ge 0} \Sigma_k^p$ does not collapse (i.e., $\Sigma_k^p \neq \Pi_k^p$ for all $k \ge 1$). Then there is **no** strongest poly-size NP-logic system with model checking in $\mathrm{PH}$ under $\preceq_{\mathrm{ptime}}$. In fact, for every poly-size NP-logic system $\mathcal{L}^*$ with $R^* \in \mathrm{PH}$, there exists a poly-size NP-logic system $\mathcal{L}_\oplus$ with $R_\oplus \in \mathrm{PH}$ such that
$$\mathcal{L}^* \;\prec_{\mathrm{ptime}}\; \mathcal{L}_\oplus$$
(i.e., $\mathcal{L}^* \preceq_{\mathrm{ptime}} \mathcal{L}_\oplus$ and $\mathcal{L}_\oplus \not\preceq_{\mathrm{ptime}} \mathcal{L}^*$).

*Proof.* Let $R^* \in \Sigma_k^p$ for some $k \ge 0$, and set $m := \max(1, k)$. Consider the two predicates on $u \in (\Gamma^*)^*$:
- $E_{\ge 2}(u) :\iff u \in T^* \land \exists w_1, w_2 \in S^* \cap (\Delta^*)^{p^*(|u|)},\ \big(w_1 \neq w_2 \land R^*(u, w_1) \land R^*(u, w_2)\big)$;
- $E_{\ge 3}(u) :\iff u \in T^* \land \exists w_1, w_2, w_3 \in S^* \cap (\Delta^*)^{p^*(|u|)},\ \big(w_1, w_2, w_3 \text{ pairwise distinct} \land R^*(u, w_1) \land R^*(u, w_2) \land R^*(u, w_3)\big)$.

Because $T^*, S^* \in \mathrm{P}$, $p^*(|u|)$ is polynomial, $R^* \in \Sigma_k^p \subseteq \Sigma_m^p$, and $\Sigma_m^p$ ($m \ge 1$) is closed under finite conjunctions and polynomially bounded existential quantification, both $E_{\ge 2}$ and $E_{\ge 3}$ lie in $\Sigma_m^p$. Consequently,
$$E_2(\mathcal{L}^*) = \{u \in T^* : |\mathrm{Mod}_{R^*}(u)| = 2\} = E_{\ge 2} \cap \overline{E_{\ge 3}} \;\in\; \Sigma_m^p \land \Pi_m^p \;\subseteq\; \Sigma_{m+1}^p$$
(since $\Sigma_m^p, \Pi_m^p \subseteq \Sigma_{m+1}^p$ and $\Sigma_{m+1}^p$ is closed under finite intersection).

Because $\mathrm{PH}$ does not collapse, $\Pi_{m+1}^p \neq \Sigma_{m+1}^p$, so choose any language $A \in \Pi_{m+1}^p \setminus \Sigma_{m+1}^p$. Form $\mathcal{L}_\oplus = \mathcal{L}^* \oplus \mathcal{L}_A$ as in Lemma 2:
- $R_\oplus \in \Pi_{m+1}^p \subseteq \mathrm{PH}$ (since $\Sigma_k^p \subseteq \Sigma_m^p \subseteq \Pi_{m+1}^p$ and $A \in \Pi_{m+1}^p$);
- $\mathcal{L}^* \preceq_{\mathrm{ptime}} \mathcal{L}_\oplus$ by Lemma 2(2);
- If $\mathcal{L}_\oplus \preceq_{\mathrm{ptime}} \mathcal{L}^*$, then by Lemma 2(3) and transitivity of $\preceq_{\mathrm{ptime}}$ (`zhao-cca-2010.tex` L327), we get $\mathcal{L}_A \preceq_{\mathrm{ptime}} \mathcal{L}^*$ via some poly-time computable $f$. By Lemma 1(5), $t \in A \iff f(t) \in E_2(\mathcal{L}^*)$, so $A \le_m^p E_2(\mathcal{L}^*) \in \Sigma_{m+1}^p$, implying $A \in \Sigma_{m+1}^p$ — contradiction!

Hence $\mathcal{L}^* \prec_{\mathrm{ptime}} \mathcal{L}_\oplus$. $\square$

---

## 4. Verification Summary

[verify.py](verify.py) (zero floats, zero `/`, pure stdlib, `.venv/bin/python -B -W error -u verify.py`) verifies finite exact models of all constructions:
1. $\mathcal{L}_A$ properties on arbitrary languages $A \subseteq \{0, 1\}^{\le 4}$ (disjoint alphabets, exact witness length $|w| = |t|+1$, model-existence always true, $|\mathrm{Mod}_{R_A}(t)| = 1 + \mathbf{1}_A(t)$ including $t = \lambda$).
2. Effective diagonalization of Theorem 2 on a concrete finite family of transducers $\{f_0, \dots, f_7\}$ and target system $\mathcal{L}^*$, verifying $|\mathrm{Mod}_{R_A}(0^{e+1})| \neq c(f_e(0^{e+1}))$ for every $e$.
3. Disjoint union $\mathcal{L}_\oplus = \mathcal{L}^* \oplus \mathcal{L}_A$ of Lemma 2 on a concrete non-binary system $\mathcal{L}^*$ ($\Gamma^* = \{x, y, z\}$, $\Delta^* = \{u, v, w\}$, $p^*(n) = n^2 + 1$), verifying exact disjointness $\{0,1\} \cap \{a,b\} = \emptyset$, exact witness length $|w| = p_\oplus(|t|)$, and exact bijections $g_{1, u}$ and $g_{2, u}$ across all theories and all candidate witnesses.
4. Theorem 4 predicate equivalence $E_2 = E_{\ge 2} \land \neg E_{\ge 3}$ across all model counts $0, 1, 2, 3, 4$, and exact $\mathrm{ELEMENTARY}$ tower-level separation sanity check (`2^n` vs `n^c`).
