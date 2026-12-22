# Proof: Undefinability of Asynchronous/Classical $\mathbf{EF}\, p$ in Synchronous $\mathrm{TeamCTL}$ (and Literal Conjecture 13)

## 1. Preliminaries and Exact Semantics

Let $\mathrm{PROP}$ be a finite set of proposition symbols with $p \in \mathrm{PROP}$. Following Krebs, Meier, and Virtema (*A Team Based Variant of CTL*, `arXiv:1505.01964v2`, *TIME 2015*, pp. 140–149 [1]) and Krebs, Meier, Virtema, and Zimmermann (*Synchronous Team Semantics for Temporal Logics*, `arXiv:2409.18667v3`, *ACM Trans. Comput. Log.* **27**(4):1–36, Sept. 26, 2026 [2]), consider $\mathrm{CTL}$ formulas in negation normal form (NNF):
$$\varphi ::= x \mid \neg x \mid (\varphi \land \varphi) \mid (\varphi \lor \varphi) \mid \mathbf{P}\mathbf{X}\,\varphi \mid \mathbf{P}[\varphi \mathbin{\mathbf{U}} \varphi] \mid \mathbf{P}[\varphi \mathbin{\mathbf{W}} \varphi] \mid \mathbf{P}[\varphi \mathbin{\mathbf{R}} \varphi],$$
where $x \in \mathrm{PROP}$ and $\mathbf{P} \in \{\mathbf{E}, \mathbf{A}\}$ (taking $\mathbf{U}, \mathbf{W}$ in [1], $\mathbf{U}, \mathbf{R}$ in [2], and optionally primitive constants $\top, \bot$ and Boolean disjunction $\varovee$, as well as shorthands $\top := p \lor \neg p$, $\bot := p \land \neg p$, $\mathbf{F}\,\varphi := [\top \mathbin{\mathbf{U}} \varphi]$, $\mathbf{G}\,\varphi := [\varphi \mathbin{\mathbf{W}} \bot]$ or $[\bot \mathbin{\mathbf{R}} \varphi]$).

A *Kripke structure* is a tuple $K = (W, R, \eta)$ where $W$ is a finite non-empty set of states, $R \subseteq W \times W$ is a total transition relation, and $\eta : W \to 2^{\mathrm{PROP}}$. A *team* $T$ of $K$ is a multiset over $W$ (equivalently, indexed pairs $(i, w)$ with $w \in W$). We write $\models_s$ for synchronous team semantics (`\smodels` in [1], `\models` in [2]) and $\models_a$ for asynchronous team semantics (`\amodels` in [1]). By Corollary 9 of [1] (`dctl.tex` L332–337),
$$K, T \models_a \varphi \iff \forall w \in T,\; K, w \models \varphi,$$
which coincides verbatim with the *classical multiset semantics* $\models_c$ of [2] (Definition 8.1 / `content.tex` L1371). Thus $\mathfrak{F}_\varphi^a = \mathfrak{F}_\varphi^c := \{(K, T) : \forall w \in T,\; K, w \models \varphi\}$ and $\mathfrak{F}_\varphi^s = \mathfrak{F}_\varphi^t := \{(K, T) : K, T \models_s \varphi\}$. *(Note on [1] Definition 3: two display typos appear in `dctl.tex` — (i) lines 214 and 220 print $\forall 1 \le i_1 < k_1, \dots, \forall 1 \le i_n < k_n$ rather than the per-member condition $\forall j \in \{1,\dots,n\},\, \forall 1 \le i_j < k_j$; and (ii) lines 218–220 place the disjunction between the $\mathbf{G}$-branch and the $\mathbf{U}$-branch outside the per-member choice in asynchronous $\mathbf{W}$, rather than letting each member independently satisfy the $\mathbf{G}$-branch or the $\mathbf{U}$-branch. Under the intended per-member semantics, both Lemma 8 Union Closure at line 325 and Corollary 9 at lines 332–337 hold unconditionally, and [2] Definition 8.1 / line 1371 cleans this up directly by defining $K, T \models_c \varphi \iff \forall w \in T,\, K, w \models \varphi$.)*

In our proof below, we only ever evaluate $\models_s$ on **multiplicity-1 set-teams** (where every state $w \in S \subseteq W_N$ occurs with multiplicity exactly $1$) on the deterministic bijective structure $K_N$ defined in Section 2. Because the unique successor map $\sigma : W_N \to W_N$ is a bijection, $\sigma^t(S)$ remains a multiplicity-1 set-team for all $t \in \mathbb{N}$, and every multiset split of a multiplicity-1 team $S$ is already a disjoint partition $S = S_1 \sqcup S_2$ of multiplicity-1 set-teams. *(No general support-set multiset irrelevance is needed: [2] Definition 7.4 / `content.tex` L1173 establishes only permutation invariance $T \equiv_{\#} S$, meaning multiset equality up to index permutation, and [2] Proposition 7.9 / `content.tex` L1337–1340 explicitly notes that multiplicity matters on general Kripke structures for $\mathbf{AF}\, p$; Corollary 7 of [1] `dctl.tex` L310–312 is never invoked.)*

---

## 2. Deterministic Cycle-Plus-Sink Structures and the Main Lemma

For any integer $N \ge 1$, define the finite, total, deterministic Kripke structure $K_N = (W_N, R_N, \eta_N)$ by:
- $W_N := \{c_0, c_1, \dots, c_{N-1}, b\}$ (so $|W_N| = N + 1$ and $b \notin \{c_0, \dots, c_{N-1}\}$),
- $R_N := \{(c_i, c_{(i+1) \bmod N}) : 0 \le i < N\} \cup \{(b, b)\}$,
- $\eta_N(c_0) := \{p\}$ and $\eta_N(w) := \emptyset$ for all $w \in W_N \setminus \{c_0\}$.

Let $\sigma : W_N \to W_N$ denote the unique successor function: $\sigma(c_i) = c_{(i+1) \bmod N}$ and $\sigma(b) = b$. Every state $w \in W_N$ has a **unique** infinite path $\pi_w = (w, \sigma(w), \sigma^2(w), \dots)$. Therefore, for every team (subset) $U \subseteq W_N$:
- $K_N, U \models_s \mathbf{P}\mathbf{X}\,\psi \iff K_N, \sigma(U) \models_s \psi$ (for $\mathbf{P} \in \{\mathbf{E}, \mathbf{A}\}$, under both 1-based indexing in [1] and 0-based indexing in [2]),
- $K_N, U \models_s \mathbf{P}[\varphi_1 \mathbin{\mathbf{U}} \varphi_2] \iff \exists k \in \mathbb{N},\;\bigl(K_N, \sigma^k(U) \models_s \varphi_2 \land \forall 0 \le j < k,\; K_N, \sigma^j(U) \models_s \varphi_1\bigr)$,
- $K_N, U \models_s \mathbf{P}[\varphi_1 \mathbin{\mathbf{W}} \varphi_2] \iff \bigl(\forall j \in \mathbb{N},\; K_N, \sigma^j(U) \models_s \varphi_1\bigr) \lor \bigl(\exists k \in \mathbb{N},\;(K_N, \sigma^k(U) \models_s \varphi_2 \land \forall 0 \le j < k,\; K_N, \sigma^j(U) \models_s \varphi_1)\bigr)$,
- $K_N, U \models_s \mathbf{P}[\varphi_1 \mathbin{\mathbf{R}} \varphi_2] \iff \forall k \in \mathbb{N},\;\bigl(K_N, \sigma^k(U) \models_s \varphi_2 \lor \exists 0 \le j < k,\; K_N, \sigma^j(U) \models_s \varphi_1\bigr)$.

*(Here $\mathbb{N} = \{0, 1, 2, \dots\}$; using $\sigma^0 = \mathrm{id}$ matches both 1-based $\pi(1) = w$ in [1] and 0-based $T[f, 0] = T$ in [2].)*

For any subset $S \subseteq \{c_0, \dots, c_{N-1}\}$ and every $t \in \mathbb{N}$:
1. $\sigma^t(S) \subseteq \{c_0, \dots, c_{N-1}\}$ and $|\sigma^t(S)| = |S|$ (since $\sigma$ restricts to a bijection on $\{c_0, \dots, c_{N-1}\}$);
2. $\sigma^t(S \cup \{b\}) = \sigma^t(S) \cup \{b\}$ (since $\sigma(b) = b$).

Define the *positive-$p$ threshold* $C(\varphi) \in \mathbb{N}$ inductively on NNF $\mathrm{CTL}$ formulas (also covering optional $\top, \bot, \varovee$):
$$
\begin{aligned}
C(p) &:= 1, & C(q) &:= 0 \;\; (q \in \mathrm{PROP} \setminus \{p\}), \\
C(\neg r) &:= 0 \;\; (r \in \mathrm{PROP}), & C(\top) &:= C(\bot) := 0, \\
C(\varphi_1 \land \varphi_2) &:= \max(C(\varphi_1), C(\varphi_2)), & C(\varphi_1 \varovee \varphi_2) &:= \max(C(\varphi_1), C(\varphi_2)), \\
C(\varphi_1 \lor \varphi_2) &:= C(\varphi_1) + C(\varphi_2), & C(\mathbf{P}\mathbf{X}\,\psi) &:= C(\psi), \\
C(\mathbf{P}[\varphi_1 \mathbin{\mathbf{O}} \varphi_2]) &:= \max(C(\varphi_1), C(\varphi_2)) & &(\mathbf{P} \in \{\mathbf{E}, \mathbf{A}\},\; \mathbf{O} \in \{\mathbf{U}, \mathbf{W}, \mathbf{R}\}).
\end{aligned}
$$
*(Note: If $\top := p \lor \neg p$ and $\bot := p \land \neg p$ are shorthands rather than primitives, the rules give $C(\top) = C(\bot) = 1$, which is equally valid.)*

### Main Lemma (Sink-Absorption Lemma)
For every $\mathrm{CTL}$ formula $\varphi$ (in NNF over $\mathrm{PROP}$, using any subset of $\{\top, \bot, \land, \lor, \varovee, \mathbf{EX}, \mathbf{AX}, \mathbf{EU}, \mathbf{AU}, \mathbf{EW}, \mathbf{AW}, \mathbf{ER}, \mathbf{AR}\}$), every integer $N \ge 1$, and every subset $S \subseteq \{c_0, \dots, c_{N-1}\}$ with $|S| > C(\varphi)$,
$$K_N, S \models_s \varphi \implies K_N, S \cup \{b\} \models_s \varphi.$$

**Proof.** By structural induction on $\varphi$, quantified over all subsets $S \subseteq \{c_0, \dots, c_{N-1}\}$ with $|S| > C(\varphi)$.

1. **$\varphi = p$:** $C(p) = 1$, so $|S| \ge 2$. Since $\{w \in W_N : p \in \eta_N(w)\} = \{c_0\}$ has cardinality $1 < |S|$, some $w \in S$ satisfies $p \notin \eta_N(w)$, so $K_N, S \not\models_s p$ and the implication holds vacuously.
2. **$\varphi = q$ ($q \in \mathrm{PROP} \setminus \{p\}$):** $C(q) = 0$, so $|S| \ge 1$. Pick any $w \in S$; since $\eta_N(w) \subseteq \{p\}$, $q \notin \eta_N(w)$, so $K_N, S \not\models_s q$ vacuously.
3. **$\varphi = \neg r$ ($r \in \mathrm{PROP}$):** Assume $K_N, S \models_s \neg r$, so $r \notin \eta_N(w)$ for all $w \in S$. Since $\eta_N(b) = \emptyset$, also $r \notin \eta_N(b)$, hence $K_N, S \cup \{b\} \models_s \neg r$.
4. **$\varphi = \top$ or $\bot$ (if primitive):** $K_N, S \cup \{b\} \models_s \top$ always holds; since $|S| > C(\bot) = 0$, $S \ne \emptyset$, so $K_N, S \not\models_s \bot$ vacuously.
5. **$\varphi = \varphi_1 \land \varphi_2$:** Since $|S| > \max(C(\varphi_1), C(\varphi_2))$, the induction hypothesis gives $K_N, S \cup \{b\} \models_s \varphi_i$ for both $i = 1, 2$, hence $K_N, S \cup \{b\} \models_s \varphi_1 \land \varphi_2$.
6. **$\varphi = \varphi_1 \varovee \varphi_2$ (Boolean disjunction):** If $K_N, S \models_s \varphi_i$ for some $i \in \{1, 2\}$, then $|S| > \max(C(\varphi_1), C(\varphi_2)) \ge C(\varphi_i)$ yields $K_N, S \cup \{b\} \models_s \varphi_i$, hence $K_N, S \cup \{b\} \models_s \varphi_1 \varovee \varphi_2$.
7. **$\varphi = \varphi_1 \lor \varphi_2$ (splitjunction):** Assume $K_N, S \models_s \varphi_1 \lor \varphi_2$, where $S$ is a multiplicity-1 set-team. Under strict (multiset/partition) splitting, every multiset split $S = T_1 \sqcup T_2$ witnessing $K_N, T_1 \models_s \varphi_1$ and $K_N, T_2 \models_s \varphi_2$ is directly a disjoint partition $S = U_1 \sqcup U_2$ of multiplicity-1 set-teams. More generally, under either strict splitting ($U_1 \cap U_2 = \emptyset$) or lax overlapping splitting ($U_1, U_2 \subseteq S$ with $U_1 \cup U_2 = S$, without invoking downward closure), we have
   $$|U_1| + |U_2| \ge |U_1 \cup U_2| = |S| > C(\varphi_1) + C(\varphi_2),$$
   so either $|U_1| > C(\varphi_1)$ or $|U_2| > C(\varphi_2)$. Note $U_1, U_2 \subseteq S \subseteq \{c_0, \dots, c_{N-1}\}$ and $b \notin S$.
   - If $|U_1| > C(\varphi_1)$, the induction hypothesis gives $K_N, U_1 \cup \{b\} \models_s \varphi_1$, so $(U_1 \cup \{b\}) \cup U_2 = S \cup \{b\}$ (which is disjoint when $U_1, U_2$ are disjoint) witnesses $K_N, S \cup \{b\} \models_s \varphi_1 \lor \varphi_2$.
   - If $|U_2| > C(\varphi_2)$, symmetrically $U_1 \cup (U_2 \cup \{b\}) = S \cup \{b\}$ (disjoint when $U_1, U_2$ are disjoint) witnesses $K_N, S \cup \{b\} \models_s \varphi_1 \lor \varphi_2$.
8. **$\varphi = \mathbf{P}\mathbf{X}\,\psi$ ($\mathbf{P} \in \{\mathbf{E}, \mathbf{A}\}$):** Since $\sigma(S) \subseteq \{c_0, \dots, c_{N-1}\}$ and $|\sigma(S)| = |S| > C(\psi)$, if $K_N, S \models_s \mathbf{P}\mathbf{X}\,\psi$ then $K_N, \sigma(S) \models_s \psi$, so by induction hypothesis $K_N, \sigma(S \cup \{b\}) = K_N, \sigma(S) \cup \{b\} \models_s \psi$, giving $K_N, S \cup \{b\} \models_s \mathbf{P}\mathbf{X}\,\psi$.
9. **$\varphi = \mathbf{P}[\varphi_1 \mathbin{\mathbf{U}} \varphi_2]$ ($\mathbf{P} \in \{\mathbf{E}, \mathbf{A}\}$):** Let $k \in \mathbb{N}$ witness $K_N, S \models_s \varphi$. For every $t \in \mathbb{N}$, $|\sigma^t(S)| = |S| > \max(C(\varphi_1), C(\varphi_2))$ and $\sigma^t(S) \subseteq \{c_0, \dots, c_{N-1}\}$. Applying the induction hypothesis to $\sigma^k(S)$ (for $\varphi_2$) and to $\sigma^j(S)$ for all $0 \le j < k$ (for $\varphi_1$) yields $K_N, \sigma^k(S \cup \{b\}) \models_s \varphi_2$ and $K_N, \sigma^j(S \cup \{b\}) \models_s \varphi_1$ for all $0 \le j < k$. Hence $K_N, S \cup \{b\} \models_s \varphi$.
10. **$\varphi = \mathbf{P}[\varphi_1 \mathbin{\mathbf{W}} \varphi_2]$ ($\mathbf{P} \in \{\mathbf{E}, \mathbf{A}\}$):** If $\forall j \in \mathbb{N},\; K_N, \sigma^j(S) \models_s \varphi_1$, then the induction hypothesis yields $\forall j \in \mathbb{N},\; K_N, \sigma^j(S \cup \{b\}) \models_s \varphi_1$, so $K_N, S \cup \{b\} \models_s \varphi$. Otherwise the $\mathbf{U}$-clause holds, and Case 9 applies.
11. **$\varphi = \mathbf{P}[\varphi_1 \mathbin{\mathbf{R}} \varphi_2]$ ($\mathbf{P} \in \{\mathbf{E}, \mathbf{A}\}$):** Assume $K_N, S \models_s \varphi$. For any $k \in \mathbb{N}$, either $K_N, \sigma^k(S) \models_s \varphi_2$ (whence the induction hypothesis gives $K_N, \sigma^k(S \cup \{b\}) \models_s \varphi_2$) or there exists $0 \le j < k$ with $K_N, \sigma^j(S) \models_s \varphi_1$ (whence the induction hypothesis gives $K_N, \sigma^j(S \cup \{b\}) \models_s \varphi_1$). Therefore $K_N, S \cup \{b\} \models_s \varphi$. $\square$

---

## 3. Main Theorems

### Theorem 1 (Settles `arXiv:2409.18667v3` Section 8 Open Conjecture / L1418 and `arXiv:1505.01964v2` Theorem 11 / L720)
The class $\mathfrak{F}_{\mathbf{EF}\, p}^a = \mathfrak{F}_{\mathbf{EF}\, p}^c$ is **not** definable in synchronous team semantics ($\mathrm{TeamCTL}$, with either $\{\mathbf{U}, \mathbf{W}\}$ or $\{\mathbf{U}, \mathbf{R}\}$, and even with $\varovee$, primitive $\top/\bot$, and arbitrary extra propositions in $\mathrm{PROP}$). This already fails when restricted to finite total deterministic Kripke structures over the single proposition $\{p\}$.

**Proof.** Suppose for contradiction that there exists a $\mathrm{CTL}$ formula $\varphi$ such that for every finite total Kripke structure $K$ and every multiset team $T$ of $K$,
$$K, T \models_s \varphi \iff (K, T) \in \mathfrak{F}_{\mathbf{EF}\, p}^a.$$
Set $N := C(\varphi) + 1 \ge 1$ and consider the finite total deterministic Kripke structure $K_N$ together with the set-team $S := \{c_0, \dots, c_{N-1}\}$ (so $|S| = N > C(\varphi)$).
1. For every $c_i \in S$, the unique path from $c_i$ satisfies $\sigma^{(N - i) \bmod N}(c_i) = c_0$ and $p \in \eta_N(c_0)$. Hence $K_N, c_i \models \mathbf{EF}\, p$ for all $c_i \in S$, so $(K_N, S) \in \mathfrak{F}_{\mathbf{EF}\, p}^a$ by Corollary 9 of [1] (Definition 8.1 / `content.tex` L1371 of [2]).
2. By assumption, $K_N, S \models_s \varphi$.
3. By the Main Lemma (since $|S| = N > C(\varphi)$), $K_N, S \cup \{b\} \models_s \varphi$.
4. By assumption, $(K_N, S \cup \{b\}) \in \mathfrak{F}_{\mathbf{EF}\, p}^a$, so in particular $K_N, b \models \mathbf{EF}\, p$.
5. However, the unique path from $b$ is $(b, b, b, \dots)$ and $p \notin \eta_N(b) = \emptyset$, so $K_N, b \not\models \mathbf{EF}\, p$ — a contradiction. $\square$

### Proposition 1a (Sharpness of $N = C(\varphi) + 1$)
For every $N \ge 1$, the formula $\varphi_N := \bigvee_{i=0}^{N-1} \mathbf{EX}^i p$ (where $\mathbf{EX}^0 p := p$) satisfies $C(\varphi_N) = N$, $K_N, S \models_s \varphi_N$, and $K_N, S \cup \{b\} \not\models_s \varphi_N$ for $S = \{c_0, \dots, c_{N-1}\}$.

**Proof.** Clearly $C(\varphi_N) = \sum_{i=0}^{N-1} C(\mathbf{EX}^i p) = N$. The partition $S = \bigsqcup_{i=0}^{N-1} \{c_{(N-i) \bmod N}\}$ satisfies $K_N, \{c_{(N-i) \bmod N}\} \models_s \mathbf{EX}^i p$ (since $\sigma^i(c_{(N-i)\bmod N}) = c_0$), witnessing $K_N, S \models_s \varphi_N$. Conversely, in any partition of $S \cup \{b\}$ into $N$ subteams, the subteam containing $b$ fails $\mathbf{EX}^i p$ for every $i \in \{0, \dots, N-1\}$ because $\sigma^i(b) = b$ and $p \notin \eta_N(b)$. Hence $K_N, S \cup \{b\} \not\models_s \varphi_N$. $\square$

### Corollary 1b (Propositional Set-Based Generalized Atoms; Non-Claim on $\sim$)
Theorem 1 holds verbatim for $\mathrm{TeamCTL}(\varovee, \mathcal{D})$ for any family $\mathcal{D}$ of propositional generalized atoms $\alpha$ whose satisfaction $K, T \models_s \alpha$ depends only on the set of propositional valuations $\{\eta(w) : w \in T\}$ (including dependence atoms $\mathrm{dep}(x_1, \dots, x_m; y)$, constancy atoms $\mathrm{dep}(; y)$, inclusion atoms $\vec{x} \subseteq \vec{y}$, exclusion atoms $\vec{x} \mid \vec{y}$, independence atoms $\vec{x} \perp_{\vec{z}} \vec{y}$, and the non-emptiness atom $\mathrm{NE}$).

**Proof.** Extend $C$ by setting $C(\alpha) := 1$ for every $\alpha \in \mathcal{D}$. If $S \subseteq \{c_0, \dots, c_{N-1}\}$ satisfies $|S| > C(\alpha) = 1$, then $|S| \ge 2$, so $S$ contains some $c_i \ne c_0$. Since $\eta_N(c_i) = \emptyset = \eta_N(b)$, we have
$$\{\eta_N(w) : w \in S \cup \{b\}\} = \{\eta_N(w) : w \in S\},$$
so $K_N, S \models_s \alpha \implies K_N, S \cup \{b\} \models_s \alpha$. All remaining cases of the Main Lemma and Theorem 1 are unchanged. $\square$

*Non-claim (contradictory negation $\sim$):* Theorem 1 does **not** extend to $\mathrm{TeamCTL}({\sim})$, where $K, T \models_s {\sim}\psi \iff K, T \not\models_s \psi$. Indeed, since $\mathbf{AG}\,\neg p$ is flat ($K, T' \models_s \mathbf{AG}\,\neg p \iff \forall w \in T',\; K, w \models \mathbf{AG}\,\neg p$) and ${\sim}\bot$ holds iff $T' \ne \emptyset$, the formula $\psi := {\sim}(\top \lor ({\sim}\bot \land \mathbf{AG}\,\neg p))$ satisfies $K, T \models_s \psi \iff$ no nonempty subteam $T' \subseteq T$ satisfies $\mathbf{AG}\,\neg p \iff \forall w \in T,\; K, w \not\models \mathbf{AG}\,\neg p \iff \forall w \in T,\; K, w \models \mathbf{EF}\, p \iff (K, T) \in \mathfrak{F}_{\mathbf{EF}\, p}^c$.

---

### Theorem 2 (Settles Literal Conjecture 13, `arXiv:1505.01964v2` L371–373)
The class $\mathfrak{F}_{\mathbf{EF}\, p}^s$ is **not** definable in asynchronous team semantics ($\models_a$). Moreover, for every $k > 1$, $\mathfrak{F}_{\mathbf{EF}\, p}^{s,k}$ is not $k$-definable in asynchronous team semantics.

**Proof.** (This is the exact argument of [1] line 364 and [2] Theorem 8.3 line 1401, correcting the $a$/$s$ label swap in [1] lines 361–372.) Suppose for contradiction that a $\mathrm{CTL}$ formula $\varphi$ satisfies $\mathfrak{F}_\varphi^{a,k} = \mathfrak{F}_{\mathbf{EF}\, p}^{s,k}$ for some $k \ge 2$ (or $\mathfrak{F}_\varphi^a = \mathfrak{F}_{\mathbf{EF}\, p}^s$). Consider the finite total Kripke structure $K = (\{1, 2, 3, 4\}, \{(1, 4), (4, 4), (2, 3), (3, 3)\}, \eta)$ with $\eta(1) = \eta(3) = \{p\}$ and $\eta(2) = \eta(4) = \emptyset$.
1. The unique path from $1$ is $(1, 4, 4, \dots)$ ($p$ holds only at index $0$), so $K, \{\!\{1\}\!\} \models_s \mathbf{EF}\, p$.
2. The unique path from $2$ is $(2, 3, 3, \dots)$ ($p$ holds at all indices $t \ge 1$), so $K, \{\!\{2\}\!\} \models_s \mathbf{EF}\, p$.
3. By assumption, $K, \{\!\{1\}\!\} \models_a \varphi$ and $K, \{\!\{2\}\!\} \models_a \varphi$.
4. By Corollary 9 of [1] (union closure of $\models_a$, Lemma 8), $K, \{\!\{1, 2\}\!\} \models_a \varphi$.
5. Yet $|\{\!\{1, 2\}\!\}| = 2 \le k$, and there is no single $t \in \mathbb{N}$ such that $p$ holds at both index $t$ of $(1, 4, 4, \dots)$ and index $t$ of $(2, 3, 3, \dots)$; thus $K, \{\!\{1, 2\}\!\} \not\models_s \mathbf{EF}\, p$ — a contradiction. $\square$

---

## 4. Verification Summary

The exact zero-float script [`verify.py`](verify.py) (zero floating-point, complex, division, exponentiation, modulo, or eval/exec AST nodes) verifies:
- **`suite_0_ast_audit`**: clean AST check (`AST_BAD: []`).
- **`suite_1_main_lemma_exhaustive`**: exact synchronous evaluation over all shifts $0, \dots, N-1$ on $K_N$ (exact period-$N$ semantics for $\mathbf{U}, \mathbf{W}, \mathbf{R}, \mathbf{X}, \land, \lor, \varovee, \top, \bot, p, q, \neg p, \neg q$) across 600 random NNF formulas ($N = C(\varphi) + 1$, and also $N = C(\varphi) + 2$ when $C(\varphi) \le 3$, filtered to $C(\varphi) \le 5$) checking `sat(S) => sat(S | {b})` for all subsets $S \subseteq \{0, \dots, N-1\}$ with $|S| > C(\varphi)$.
- **`suite_2_sharpness_and_nonclaim`**: verifies Proposition 1a ($\varphi_N = \bigvee_{i=0}^{N-1} \mathbf{EX}^i p$ separates $S$ from $S \cup \{b\}$ on $K_N$ for $N = 1, \dots, 6$), Theorem 1's witness $(K_N, S) \in \mathfrak{F}_{\mathbf{EF}\, p}^a$ vs $(K_N, S \cup \{b\}) \notin \mathfrak{F}_{\mathbf{EF}\, p}^a$, and the non-claim $\psi = {\sim}(\top \lor ({\sim}\bot \land \mathbf{AG}\,\neg p))$ defining $\mathfrak{F}_{\mathbf{EF}\, p}^c$ on all $2^{N+1}$ subsets of $K_N$ ($N = 1, \dots, 5$).
- **`suite_3_theorem_2_and_cor1b`**: verifies Theorem 2 on the 4-state model $K$ (including explicit regression tests for the two $\mathbf{W}$-branch-mixing formulas $\mathbf{E}[(\mathbf{EX}\,\neg p) \mathbin{\mathbf{W}} (\mathbf{EX}\,p)]$ and $\mathbf{E}[(\mathbf{EX}\,p) \mathbin{\mathbf{W}} (\mathbf{EX}\,\neg p)]$ plus Corollary 9 on 200 random formulas), and Corollary 1b atoms (`dep`, `const`, `inc`, `exc`, `ind`, `NE`) on $K_N$.
- **`suite_4_multiset_split_sanity`**: runs a direct multiset-team evaluator (with disjoint multiset splits and state duplication) checking agreement with set-team evaluation on multiplicity-1 teams and `sat(T) => sat(T + (b,))` on small multiplicity-$\ge 1$ teams over $K_3$, plus a direct lax overlapping-cover evaluator (all $3^{|S|}$ covers, including non-downward-closed Corollary 1b atoms `NE`, `inc`, `ind`) verifying `sat(S) => sat(S | {b})` for all $S \subseteq \{0, \dots, N-1\}$ with $|S| > C(\varphi)$.

## References

1. A. Krebs, A. Meier, and J. Virtema, *A Team Based Variant of CTL*, *2015 22nd International Symposium on Temporal Representation and Reasoning (TIME)*, pp. 140–149, IEEE, Sept. 2015, `doi:10.1109/time.2015.11` (`arXiv:1505.01964v2`).
2. A. Krebs, A. Meier, J. Virtema, and M. Zimmermann, *Synchronous Team Semantics for Temporal Logics*, *ACM Transactions on Computational Logic* **27**(4), Article 26, pp. 1–36, Oct. 2026 (online Sept. 26, 2026), `doi:10.1145/3834561` (`arXiv:2409.18667v3`).
3. A. Durand, M. Hannula, J. Kontinen, A. Meier, and J. Virtema, *Approximation and Dependence via Multiteam Semantics*, *FoIKS 2016*, *LNCS* **9616**:271–291, Springer, 2016, `doi:10.1007/978-3-319-30024-5_15`.
4. J. Kontinen, M. Sandström, and J. Virtema, *Set semantics for asynchronous TeamLTL: Expressivity and complexity*, *Information and Computation* **304**:105299, May 2025, `doi:10.1016/j.ic.2025.105299`.
