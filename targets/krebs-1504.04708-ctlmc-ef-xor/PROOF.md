# Exact Complexity of $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$: $\mathrm{AC}^1$-Completeness

**Primary source.** Andreas Krebs, Arne Meier, and Martin Mundhenk, *"The model checking fingerprints of CTL operators"*, `arXiv:1504.04708v2` (2015; §4 `Theorem \ref{EF-fingerprint}` and §5 Conclusion, `remainingOperators.tex` L47–64, `conclusion.tex` L38–64, `Appendix-EF.tex` L103–626, `Preliminaries.tex` L4–130; *TIME 2015*, `doi:10.1109/time.2015.13`; *Acta Informatica* **56**(6):487–519, 2019, `doi:10.1007/s00236-018-0326-9`), together with the Post's-lattice framework of Olaf Beyersdorff, Arne Meier, Martin Mundhenk, Thomas Schneider, Michael Thomas, and Heribert Vollmer, *"Model Checking CTL is Almost Always Inherently Sequential"*, *Logical Methods in Computer Science* **7**(2:12):1–21, 2011 (`doi:10.2168/LMCS-7(2:12)2011`, §5, p. 19).

**Main result.** We prove that $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus, 0, 1\}) \in \mathrm{AC}^1$ (Section 4, Theorem 2; under both the alternating logspace Turing machine definition of KMM15 and $\mathrm{DLOGTIME}$-uniform / $\mathrm{L}$-uniform circuits, Proposition 3). Combined with the $\mathrm{AC}^1$-hardness of $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$ proved by Krebs, Meier, and Mundhenk (`arXiv:1504.04708v2`, Theorem `\ref{EF-fingerprint}`(2) and `Appendix-EF.tex` L103–626), this settles the open problem affirmatively (Section 5, Corollary 4):

> $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$, its dual $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{AG}\}, \{\oplus\})$, and more generally $\mathrm{CTL}\text{-}\mathrm{MC}(T, B)$ for every $T \in \{\{\mathrm{EF}\}, \{\mathrm{AG}\}, \{\mathrm{EF}, \mathrm{AG}\}\}$ and every finite Boolean basis $B$ with $[B \cup \{0, 1\}] = L$, are **$\mathrm{AC}^1$-complete** under deterministic logspace many-one reductions ($\le_m^{\log}$).

**Proof overview.** The proof rests on two ingredients:
1. **Unconditional collapse of unary $\mathrm{EF}$-$\oplus$ chains (Theorem 1).** Rewrite any formula $\varphi$ over $\{\mathrm{EF}, \oplus, 0, 1\}$ as a rooted tree $T$ of $\mathrm{EF}$-occurrences whose nodes compute $\mathrm{val}(v) = \mathrm{EF}\!\left(\alpha_v \oplus \bigoplus_{c \in \mathrm{ch}(v)} \mathrm{val}(c)\right)$. Along any root-to-leaf path $v_1, \dots, v_k$ (fixing the XOR contribution $a_j$ of $\alpha_{v_j}$ and all side branches at each step $j$), the iterated chain $y_0 \equiv 0$, $y_j = \mathrm{EF}(a_j \oplus y_{j-1})$ satisfies an exact closed-form characterization over the strongly connected component (SCC) poset of $K$: $y_k(u) = 0$ forces $y_j(C) = \bigoplus_{q=j+1}^k a_q(C)$ on every "still-untriggered" SCC $C$ reachable from $u$, so $y_k(u) = 1$ reduces to a constant-alternation first-order query over reachability $R^*$, atomic SCC-nonconstancy, and linear suffix parities $p(w, r) = \bigoplus_{q=r}^k a_q(w)$ (which flatten directly back into a single XOR over atoms and side-branch subformulas).
2. **Heavy-light decomposition with size-bucketed parity verification (Theorem 2).** Choosing heavy children in $T$ makes every side branch $c$ attached to a heavy path rooted at $v$ (of subtree size $S = s(v)$) satisfy $1 \le s(c) < S/2$, with $\sum_c s(c) \le S - 1$. Partitioning those side branches into $d_{\max} = \lfloor \log_2 S \rfloor$ dyadic size buckets $B_d = \{c : S < 2^{d+1} s(c) \le 2S\}$ ensures $|B_d| < 2^{d+1}$ and $\lfloor \log_2 s(c) \rfloor \le \lfloor \log_2 S \rfloor - d$. A tail-recursive alternating logspace Turing machine guesses all $d_{\max} = O(\log n)$ bucket parities $(\beta_1, \dots, \beta_{d_{\max}})$ simultaneously in one existential block, universally selects a bucket $d$, and verifies $\bigoplus_{c \in B_d} \mathrm{val}(c)(w) = \beta_d$ by balanced binary halving in at most $2(d + 1)$ mode switches before recursing on a single child $c \in B_d$. The additive cost $2d + 7$ is strictly dominated by the potential drop $9d$ in $9 \lfloor \log_2 S \rfloor + 5$, yielding $O(\log n)$ workspace and at most $9 \lfloor \log_2 t \rfloor + 10$ alternations overall.

---

## 1. Preliminaries and Notation

**Kripke structures and CTL semantics.** Following KMM15 (`Preliminaries.tex` L4–52), a *(total) Kripke structure* over a set of atomic propositions $\mathrm{PROP}$ is a triple $K = (W, R, \xi)$, where $W$ is a finite nonempty set of states ($m := |W| \ge 1$), $R \subseteq W \times W$ is a total transition relation ($\forall w \in W\,\exists w' \in W\, (w, w') \in R$), and $\xi : W \to 2^{\mathrm{PROP}}$ is a labeling function. Write $R^*$ for the reflexive-transitive closure of $R$, and $R^*(w) := \{v \in W : (w, v) \in R^*\}$. Because $R$ is total, every finite path starting at $w$ extends to an infinite path in $\Pi(w)$, and conversely every prefix of an infinite path is a finite path; therefore, for every CTL formula $\psi$ and state $w \in W$,
$$K, w \models \mathrm{EF}\,\psi \iff \exists v \in R^*(w):\, K, v \models \psi,$$
and dually $K, w \models \mathrm{AG}\,\psi \iff \forall v \in R^*(w):\, K, v \models \psi \iff K, w \models 1 \oplus \mathrm{EF}(1 \oplus \psi)$. Constants satisfy $K, w \not\models 0$ and $K, w \models 1$, atoms satisfy $K, w \models p \iff p \in \xi(w)$, and $\oplus$ denotes exclusive-OR (addition modulo $2$ in $\mathbb{F}_2 = \{0, 1\}$, where we identify truth values with $\{0, 1\}$: $0$ for false, $1$ for true).

For a set $T \subseteq \{\mathrm{EF}, \mathrm{AG}\}$ and a finite set $B$ of Boolean functions, $\mathrm{CTL}\text{-}\mathrm{MC}(T, B)$ is the decision problem: given $\langle K, w_0, \varphi \rangle$ where $K = (W, R, \xi)$ is a finite total Kripke structure, $w_0 \in W$, and $\varphi$ is a well-formed formula (tree) over atomic propositions in $\mathrm{PROP}$, connectives in $B$, and temporal operators in $T$, decide whether $K, w_0 \models \varphi$. (Note that KMM15 writes $\mathrm{CTL}\text{-}\mathrm{MC}(T \cup B)$ and also permits $\top$; both $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$ and $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus, 0, 1\})$ are covered below.) Let $n := |\langle K, w_0, \varphi \rangle|$ denote the total encoding length (with $n \ge 2$). Note that $m \le n$ and the number of occurrences of $\mathrm{EF}$ in $\varphi$, denoted $t$, satisfies $t \le n$.

**SCC preorder and poset.** Given $K = (W, R, \xi)$, define two binary relations on $W$:
$$w' \sim w \iff (w, w') \in R^* \land (w', w) \in R^*, \qquad z \prec w \iff (w, z) \in R^* \land (z, w) \notin R^*.$$
Then $\sim$ is an equivalence relation whose classes $[w] \in \mathcal{P} := W / {\sim}$ are the strongly connected components (SCCs) of $(W, R)$. Defining
$$[z] \le [w] \iff (w, z) \in R^*$$
gives a well-defined finite partial order $(\mathcal{P}, \le)$ (reflexivity and transitivity follow from $R^*$, and antisymmetry follows from the definition of $\sim$), with strict order $[z] < [w] \iff z \prec w$. Note the orientation: reachable states lie *below* or equal, so terminal SCCs are minimal elements of $\mathcal{P}$. For $U \in \mathcal{P}$, write $\downarrow U := \{C \in \mathcal{P} : C \le U\} = \{[w] : w \in R^*(u)\}$ for any $u \in U$.

**Complexity class $\mathrm{AC}^1$.** Following KMM15 (`Preliminaries.tex` L122–123), $\mathrm{AC}^1$ is the class of languages decided by alternating Turing machines (ATMs) operating in $O(\log n)$ work-tape space with $O(\log n)$ alternations between existential and universal states. Formally, an ATM has a read-only input tape, a fixed-alphabet work tape of length $O(\log n)$, and state set partitioned as $Q = Q_\exists \sqcup Q_\forall \sqcup \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$, where $q_{\mathrm{acc}}, q_{\mathrm{rej}}$ are halting (outdegree $0$) and every non-halting configuration has outdegree $\ge 1$ (without loss of generality, outdegree $1$ for deterministic steps and outdegree $2$ for nondeterministic choices). A deterministic subroutine runs inside whichever mode ($Q_\exists$ or $Q_\forall$) is currently active by keeping two identical finite-control copies (one using outdegree-$1$ transitions in $Q_\exists$, one in $Q_\forall$), thus incurring $0$ alternations. A finite-domain existential choice $\exists x \in \{0, \dots, M-1\}$ (for $M \ge 1$) writes $b = \lceil \log_2 \max(2, M) \rceil$ bits via binary branching in $Q_\exists$ and deterministically enters $q_{\mathrm{rej}}$ if the resulting integer is $\ge M$; dually, $\forall x \in \{0, \dots, M-1\}$ writes $b$ bits via binary branching in $Q_\forall$ and deterministically enters $q_{\mathrm{acc}}$ if the integer is $\ge M$. An *alternation* along a computation path is a single-step transition between a configuration in $Q_\exists$ and a configuration in $Q_\forall$ (in either direction). In Section 4 (Proposition 3) we also verify self-containedly that every language decided by a halting ATM in $O(\log n)$ space and $O(\log n)$ alternations lies in $\mathrm{DLOGTIME}$-uniform $\mathrm{AC}^1$ (and hence also in $\mathrm{L}$-uniform and non-uniform $\mathrm{AC}^1$). Note also that $\mathrm{AC}^1$ is closed under deterministic logspace many-one reductions $\le_m^{\log}$ (recomputing each queried output bit of the logspace reduction deterministically on the fly in $O(\log n)$ space and $0$ alternations) and under complementation ($\mathrm{AC}^1 = \mathrm{coAC}^1$, swapping $Q_\exists \leftrightarrow Q_\forall$ and $q_{\mathrm{acc}} \leftrightarrow q_{\mathrm{rej}}$).

---

## 2. Exact Collapse of Iterated $\mathrm{EF}$-$\oplus$ Chains

For any Boolean vector $x : W \to \{0, 1\}$, write $\mathrm{EF}(x) : W \to \{0, 1\}$ for $(\mathrm{EF}(x))(u) := \bigvee_{v \in R^*(u)} x(v)$.

Fix an integer $k \ge 1$ and arbitrary vectors $a_1, \dots, a_k : W \to \{0, 1\}$. Define $y_0, y_1, \dots, y_k : W \to \{0, 1\}$ inductively by
$$y_0(w) := 0 \quad (w \in W), \qquad y_j := \mathrm{EF}(a_j \oplus y_{j-1}) \quad (1 \le j \le k).$$
Because $R^*$ is transitive, for every $j \in \{0, \dots, k\}$ and $(u, v) \in R^*$ we have $R^*(v) \subseteq R^*(u)$, so $y_j(v) \le y_j(u)$. In particular, $y_j$ is constant on each SCC $C \in \mathcal{P}$; let $\hat{y}_j(C) \in \{0, 1\}$ denote its common value on $C$. Then $\hat{y}_0 \equiv 0$, and each $\hat{y}_j : \mathcal{P} \to \{0, 1\}$ is monotone ($D \le C \implies \hat{y}_j(D) \le \hat{y}_j(C)$).

For each $j \in \{1, \dots, k\}$ and SCC $C \in \mathcal{P}$, define the three-valued summary $\bar{a}_j(C) \in \{0, 1, \mathsf{F}\}$ by
$$\bar{a}_j(C) := \begin{cases}
0 & \text{if } a_j(w) = 0 \text{ for all } w \in C,\\
1 & \text{if } a_j(w) = 1 \text{ for all } w \in C,\\
\mathsf{F} & \text{otherwise (i.e., } a_j \text{ is non-constant on } C\text{).}
\end{cases}$$
Define $g : \{0, 1, \mathsf{F}\} \times \{0, 1\} \to \{0, 1\}$ by $g(0, b) := b$, $g(1, b) := 1 - b$, and $g(\mathsf{F}, b) := 1$.

**Lemma 1 (SCC quotient recurrence).** *For all $j \in \{1, \dots, k\}$ and $C \in \mathcal{P}$,*
$$\hat{y}_j(C) = \bigvee_{D \le C} g\big(\bar{a}_j(D),\, \hat{y}_{j-1}(D)\big).$$

*Proof.* Pick any $u \in C$. Since $R^*(u) = \bigcup_{D \le C} D$ and $y_{j-1}$ equals the constant $b := \hat{y}_{j-1}(D)$ on every $D \in \mathcal{P}$,
$$\hat{y}_j(C) = \bigvee_{D \le C} \bigvee_{v \in D} (a_j(v) \oplus b).$$
If $\bar{a}_j(D) = c \in \{0, 1\}$, every term in the inner disjunction equals $c \oplus b = g(c, b)$ (and $D \ne \emptyset$). If $\bar{a}_j(D) = \mathsf{F}$, both $0 \oplus b$ and $1 \oplus b$ occur in the inner disjunction, so it equals $1 = g(\mathsf{F}, b)$. $\square$

For each $C \in \mathcal{P}$ and $r \in \{0, 1, \dots, k\}$, define the predicates (with empty universal quantifiers over $\{k+1, \dots, k\} = \emptyset$ and empty XOR sums equal to $\mathrm{true}$ and $0$, respectively):
$$\begin{aligned}
\mathrm{clear}(C, r) &\iff \forall D \in \mathcal{P}\;\big(D < C \implies \forall q \in \{r+1, \dots, k\}:\; \bar{a}_q(D) = 0\big),\\
\mathrm{noF}(C, r) &\iff \forall q \in \{r+1, \dots, k\}:\; \bar{a}_q(C) \ne \mathsf{F}.
\end{aligned}$$
Whenever $\mathrm{noF}(C, r)$ holds, we have $\bar{a}_q(C) \in \{0, 1\}$ for all $q \in \{r+1, \dots, k\}$, and we set
$$\hat{p}(C, r+1) := \bigoplus_{q=r+1}^k \bar{a}_q(C) \in \{0, 1\} \qquad (\text{so } \hat{p}(C, k+1) = 0).$$
For $C \in \mathcal{P}$, define the three obstruction conditions:
- **(T1)** $\exists r \in \{1, \dots, k\}$ such that $\mathrm{clear}(C, r)$, $\mathrm{noF}(C, r)$, $\bar{a}_r(C) = \mathsf{F}$, and $\hat{p}(C, r+1) = 0$.
- **(T2)** $\exists r \in \{1, \dots, k\}$ such that $\mathrm{clear}(C, r)$, $\mathrm{noF}(C, r-1)$, $\exists D \in \mathcal{P}$ with $D < C$ and $\bar{a}_r(D) \ne 0$, and $\hat{p}(C, r) = 0$.
- **(T3)** $\mathrm{clear}(C, 0)$, $\mathrm{noF}(C, 0)$, and $\hat{p}(C, 1) = 1$.

Notice that for $C \in \mathcal{P}$, $D < C$, and $j \in \{0, \dots, k\}$, if $\mathrm{clear}(C, j)$ holds then: (i) $\mathrm{clear}(D, j)$ holds (since $E < D \implies E < C$ by transitivity of $<$), (ii) $\mathrm{noF}(D, j)$ holds (since $\bar{a}_q(D) = 0 \ne \mathsf{F}$ for all $q \in \{j+1, \dots, k\}$), and (iii) $\hat{p}(D, j+1) = 0$. We call this the *downward propagation property*.

**Theorem 1 (Unary-chain collapse).** *For every $u \in W$, letting $U := [u]$, we have $y_k(u) = 1$ if and only if some $C \in \downarrow U$ satisfies **(T1)**, **(T2)**, or **(T3)**. Equivalently, writing $p(w, r) := \bigoplus_{q=r}^k a_q(w)$ (with $p(w, k+1) := 0$), we have $y_k(u) = 1$ if and only if there exists $w \in R^*(u)$ satisfying $\Psi_1(w) \lor \Psi_2(w) \lor \Psi_3(w)$, where:*
$$\begin{aligned}
\Psi_1(w) &\equiv \exists r \in \{1, \dots, k\},\; \exists w_1 \in W:\; w_1 \sim w \land a_r(w_1) \ne a_r(w) \\
&\qquad \land \big(\forall q \in \{r+1, \dots, k\}\,\forall w_2 \in W:\; w_2 \sim w \implies a_q(w_2) = a_q(w)\big) \\
&\qquad \land \big(\forall q \in \{r+1, \dots, k\}\,\forall z \in W:\; z \prec w \implies a_q(z) = 0\big) \land \big(p(w, r+1) = 0\big),\\[4pt]
\Psi_2(w) &\equiv \exists r \in \{1, \dots, k\},\; \exists z_0 \in W:\; z_0 \prec w \land a_r(z_0) = 1 \\
&\qquad \land \big(\forall q \in \{r, \dots, k\}\,\forall w_2 \in W:\; w_2 \sim w \implies a_q(w_2) = a_q(w)\big) \\
&\qquad \land \big(\forall q \in \{r+1, \dots, k\}\,\forall z \in W:\; z \prec w \implies a_q(z) = 0\big) \land \big(p(w, r) = 0\big),\\[4pt]
\Psi_3(w) &\equiv \big(\forall q \in \{1, \dots, k\}\,\forall w_2 \in W:\; w_2 \sim w \implies a_q(w_2) = a_q(w)\big) \\
&\qquad \land \big(\forall q \in \{1, \dots, k\}\,\forall z \in W:\; z \prec w \implies a_q(z) = 0\big) \land \big(p(w, 1) = 1\big).
\end{aligned}$$

*Proof.* We prove the first equivalence (on $\mathcal{P}$) by proving both contrapositive directions: $\hat{y}_k(U) = 0$ if and only if no $C \in \downarrow U$ satisfies (T1), (T2), or (T3).

*Direction ($\Rightarrow$): assume $\hat{y}_k(U) = 0$.* We first prove by downward induction on $j = k, k-1, \dots, 0$ that for every $C \in \downarrow U$,
$$\mathrm{clear}(C, j) \land \mathrm{noF}(C, j) \implies \hat{y}_j(C) = \hat{p}(C, j+1). \tag{$\star$}$$
- *Base case $j = k$:* Since $C \le U$ and $\hat{y}_k$ is monotone, $\hat{y}_k(C) \le \hat{y}_k(U) = 0$, so $\hat{y}_k(C) = 0 = \hat{p}(C, k+1)$.
- *Inductive step ($j \to j-1$, for $1 \le j \le k$):* Suppose $C \in \downarrow U$ satisfies $\mathrm{clear}(C, j-1)$ and $\mathrm{noF}(C, j-1)$. Since $\{j+1, \dots, k\} \subseteq \{j, \dots, k\}$, both $\mathrm{clear}(C, j)$ and $\mathrm{noF}(C, j)$ hold, so the induction hypothesis gives $\hat{y}_j(C) = \hat{p}(C, j+1)$. Also $\mathrm{noF}(C, j-1)$ yields $\bar{a}_j(C) \in \{0, 1\}$. For every $D \in \mathcal{P}$ with $D < C$, we have $D \in \downarrow U$, and by the downward propagation property applied to $(C, j)$, both $\mathrm{clear}(D, j)$ and $\mathrm{noF}(D, j)$ hold with $\hat{p}(D, j+1) = 0$; hence the induction hypothesis gives $\hat{y}_j(D) = 0$, so Lemma 1 implies $g(\bar{a}_j(D), \hat{y}_{j-1}(D)) = 0$. Applying Lemma 1 to $(j, C)$, all terms with $D < C$ vanish, leaving
  $$\hat{p}(C, j+1) = \hat{y}_j(C) = g(\bar{a}_j(C), \hat{y}_{j-1}(C)) = \bar{a}_j(C) \oplus \hat{y}_{j-1}(C).$$
  Adding $\bar{a}_j(C)$ modulo $2$ yields $\hat{y}_{j-1}(C) = \bar{a}_j(C) \oplus \hat{p}(C, j+1) = \hat{p}(C, j)$, proving $(\star)$.

Now fix any $C \in \downarrow U$ and rule out (T1), (T2), and (T3):
- If (T1) held with witness $r \in \{1, \dots, k\}$, then $(\star)$ at $(C, r)$ would give $\hat{y}_r(C) = \hat{p}(C, r+1) = 0$, contradicting Lemma 1 since $g(\bar{a}_r(C), \hat{y}_{r-1}(C)) = g(\mathsf{F}, \hat{y}_{r-1}(C)) = 1$.
- If (T2) held with witnesses $r \in \{1, \dots, k\}$ and $D < C$ ($\bar{a}_r(D) \ne 0$), then for every $D' < C$, downward propagation from $\mathrm{clear}(C, r)$ gives $\mathrm{clear}(D', r)$, $\mathrm{noF}(D', r)$, and $\hat{p}(D', r+1) = 0$, so $(\star)$ yields $\hat{y}_r(D') = 0$ and Lemma 1 yields $g(\bar{a}_r(D'), \hat{y}_{r-1}(D')) = 0$. Taking $D' = D$ and using $\bar{a}_r(D) \ne 0$ forces $\bar{a}_r(D) = 1$ and $\hat{y}_{r-1}(D) = 1$ (since $g(\mathsf{F}, \cdot) = 1$ and $g(1, 0) = 1$). On the other hand, $\mathrm{noF}(C, r-1)$ implies $\mathrm{noF}(C, r)$ and $\bar{a}_r(C) \in \{0, 1\}$, so $(\star)$ gives $\hat{y}_r(C) = \hat{p}(C, r+1)$, and Lemma 1 (with all $D' < C$ terms equal to $0$) gives $\hat{p}(C, r+1) = \bar{a}_r(C) \oplus \hat{y}_{r-1}(C)$. Hence $\hat{y}_{r-1}(C) = \bar{a}_r(C) \oplus \hat{p}(C, r+1) = \hat{p}(C, r) = 0$, contradicting monotonicity of $\hat{y}_{r-1}$ since $D < C$ and $\hat{y}_{r-1}(D) = 1$.
- If (T3) held, then $(\star)$ at $(C, 0)$ would give $\hat{y}_0(C) = \hat{p}(C, 1) = 1$, contradicting $\hat{y}_0 \equiv 0$.

*Direction ($\Leftarrow$): assume no $C \in \downarrow U$ satisfies (T1), (T2), or (T3).* We prove $(\star)$ for all $j \in \{0, \dots, k\}$ and all $C \in \downarrow U$ by well-founded lexicographic induction on $(j, |\{D \in \mathcal{P} : D < C\}|)$ (finite because $\mathcal{P}$ is finite).
- *Base case $j = 0$:* If $\mathrm{clear}(C, 0)$ and $\mathrm{noF}(C, 0)$ hold, then failure of (T3) at $C$ forces $\hat{p}(C, 1) = 0 = \hat{y}_0(C)$.
- *Inductive step ($j \ge 1$):* Assume $\mathrm{clear}(C, j)$ and $\mathrm{noF}(C, j)$ hold. For every $D \in \mathcal{P}$ with $D < C$, we have $D \in \downarrow U$ and $|\{E \in \mathcal{P} : E < D\}| < |\{E \in \mathcal{P} : E < C\}|$; by downward propagation, $\mathrm{clear}(D, j)$ and $\mathrm{noF}(D, j)$ hold with $\hat{p}(D, j+1) = 0$. The induction hypothesis at $(j, D)$ yields $\hat{y}_j(D) = 0$, so Lemma 1 gives $g(\bar{a}_j(D), \hat{y}_{j-1}(D)) = 0$ for all $D < C$. Applying Lemma 1 at $(j, C)$ therefore gives $\hat{y}_j(C) = g(\bar{a}_j(C), \hat{y}_{j-1}(C))$. We examine three exhaustive cases:
  1. *$\bar{a}_j(C) = \mathsf{F}$:* Then $\hat{y}_j(C) = g(\mathsf{F}, \hat{y}_{j-1}(C)) = 1$. Failure of (T1) at $C$ (for $r = j$) gives $\hat{p}(C, j+1) = 1$, so $\hat{y}_j(C) = \hat{p}(C, j+1)$.
  2. *$\bar{a}_j(C) \in \{0, 1\}$ and $\bar{a}_j(D) = 0$ for all $D < C$:* Then both $\mathrm{clear}(C, j-1)$ and $\mathrm{noF}(C, j-1)$ hold. The induction hypothesis at $(j-1, C)$ gives $\hat{y}_{j-1}(C) = \hat{p}(C, j)$, so $\hat{y}_j(C) = \bar{a}_j(C) \oplus \hat{p}(C, j) = \hat{p}(C, j+1)$.
  3. *$\bar{a}_j(C) \in \{0, 1\}$ and $\bar{a}_j(D) \ne 0$ for some $D < C$:* From $g(\bar{a}_j(D), \hat{y}_{j-1}(D)) = 0$ and $\bar{a}_j(D) \ne 0$, we obtain $\bar{a}_j(D) = 1$ and $\hat{y}_{j-1}(D) = 1$. By monotonicity of $\hat{y}_{j-1}$, $\hat{y}_{j-1}(C) = 1$. Moreover, $\mathrm{noF}(C, j)$ and $\bar{a}_j(C) \ne \mathsf{F}$ imply $\mathrm{noF}(C, j-1)$, so failure of (T2) at $C$ (for $r = j$) forces $\hat{p}(C, j) = 1$. Hence $\hat{y}_j(C) = \bar{a}_j(C) \oplus 1 = \bar{a}_j(C) \oplus \hat{p}(C, j) = \hat{p}(C, j+1)$.

This completes the induction. Setting $j = k$ and $C = U \in \downarrow U$, both $\mathrm{clear}(U, k)$ and $\mathrm{noF}(U, k)$ hold vacuously, so $(\star)$ yields $\hat{y}_k(U) = \hat{p}(U, k+1) = 0$.

*Translation to $W$.* The elements $C \in \downarrow [u]$ are precisely $\{[w] : w \in R^*(u)\}$. For any $w \in W$, $C = [w]$, and $q \in \{1, \dots, k\}$:
- $\bar{a}_q(C) \ne \mathsf{F} \iff \forall w_2 \in W\,(w_2 \sim w \implies a_q(w_2) = a_q(w))$, and $\bar{a}_r(C) = \mathsf{F} \iff \exists w_1 \in W\,(w_1 \sim w \land a_r(w_1) \ne a_r(w))$;
- since $\bigcup_{D < C} D = \{z \in W : z \prec w\}$, we have $(\forall D < C:\, \bar{a}_q(D) = 0) \iff \forall z \in W\,(z \prec w \implies a_q(z) = 0)$, and $(\exists D < C:\, \bar{a}_r(D) \ne 0) \iff \exists z_0 \in W\,(z_0 \prec w \land a_r(z_0) = 1)$;
- whenever $\mathrm{noF}(C, r)$ holds, $\bar{a}_q(C) = a_q(w)$ for all $q \in \{r+1, \dots, k\}$, so $\hat{p}(C, r+1) = \bigoplus_{q=r+1}^k a_q(w) = p(w, r+1)$ (and similarly $\hat{p}(C, r) = p(w, r)$ under $\mathrm{noF}(C, r-1)$).

Substituting these equivalences into (T1), (T2), and (T3) yields $\Psi_1(w)$, $\Psi_2(w)$, and $\Psi_3(w)$ verbatim. $\square$

---

## 3. The $\mathrm{EF}$-Tree and Heavy-Light Decomposition

Consider an instance $\langle K, w_0, \varphi \rangle$ of $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus, 0, 1\})$. Fix the fully parenthesized grammar
$$\varphi ::= p \mid 0 \mid 1 \mid \mathrm{EF}(\varphi) \mid (\varphi \oplus \varphi)$$
(any standard infix, prefix/Polish, or explicit syntax-tree encoding of a formula over $\{\mathrm{EF}, \oplus, 0, 1\}$ translates to this tokenized form in deterministic logspace, so this loses no generality by $\le_m^{\log}$-closure of $\mathrm{AC}^1$). Index the tokens of $\varphi$ from $1$ to $N \le n$.

**Definition of the $\mathrm{EF}$-tree $T$.** Let $V_{\mathrm{EF}}$ be the set of indices $i \in \{1, \dots, N\}$ of $\mathrm{EF}$ tokens in $\varphi$, and set $t := |V_{\mathrm{EF}}|$. Introduce a synthetic root $\rho := 0$ and put $V(T) := \{\rho\} \cup V_{\mathrm{EF}}$. For each $v \in V_{\mathrm{EF}}$, its token $v+1$ is `(`, and we let $\mathrm{end}(v)$ be the index of the matching `)`. For each atom or constant token $x$ in $\varphi$, put $\mathrm{end}(x) := x$. For any token $x \in V_{\mathrm{EF}}$ or any atom/constant token $x$, define its $T$-parent $\mathrm{parent}_T(x) \in V(T)$ to be the largest $v \in V_{\mathrm{EF}}$ with $v < x$ and $\mathrm{end}(v) > \mathrm{end}(x)$, or $\rho$ if no such $v$ exists. Because subformula spans $[v, \mathrm{end}(v)]$ are properly nested, $T$ is a rooted tree with root $\rho$ in which the descendants of $v \in V_{\mathrm{EF}}$ (including $v$ itself) are precisely $\{u \in V_{\mathrm{EF}} : v \le u \le \mathrm{end}(v)\}$.

For each $v \in V(T)$, write $\mathrm{ch}(v) := \{c \in V_{\mathrm{EF}} : \mathrm{parent}_T(c) = v\}$ and let $\mathrm{At}(v)$ be the set of atom/constant token indices $x$ with $\mathrm{parent}_T(x) = v$. Define the *atomic parity* $\alpha_v : W \to \{0, 1\}$ by
$$\alpha_v(w) := \bigoplus_{x \in \mathrm{At}(v)} \mathrm{val}_0(x, w), \qquad \mathrm{val}_0(x, w) := \begin{cases} 0 & \text{if token } x \text{ is } 0,\\ 1 & \text{if token } x \text{ is } 1,\\ \mathbf{1}[p \in \xi(w)] & \text{if token } x \text{ is atom } p. \end{cases}$$
For each $v \in V_{\mathrm{EF}}$, let $\mathrm{val}(v)(w) \in \{0, 1\}$ be the truth value of the subformula spanning $[v, \mathrm{end}(v)]$ at state $w$ in $K$. By associativity and commutativity of $\oplus$ (and induction on subformulas),
$$\mathrm{val}(v) = \mathrm{EF}\!\left(\alpha_v \oplus \bigoplus_{c \in \mathrm{ch}(v)} \mathrm{val}(c)\right) \quad (v \in V_{\mathrm{EF}}), \qquad \mathbf{1}[K, w_0 \models \varphi] = \alpha_\rho(w_0) \oplus \bigoplus_{c \in \mathrm{ch}(\rho)} \mathrm{val}(c)(w_0). \tag{1}$$

**Heavy paths and dyadic size buckets.** For every $v \in V_{\mathrm{EF}}$, define its subtree size
$$s(v) := |\{u \in V_{\mathrm{EF}} : v \le u \le \mathrm{end}(v)\}| = 1 + \sum_{c \in \mathrm{ch}(v)} s(c) \ge 1.$$
If $\mathrm{ch}(v) \ne \emptyset$, define the *heavy child* $\mathrm{heavy}(v)$ to be the unique $c \in \mathrm{ch}(v)$ maximizing $s(c)$, breaking ties in favor of the smallest token index $c$; otherwise $\mathrm{heavy}(v) := \bot$. Put $L(v) := \mathrm{ch}(v) \setminus \{\mathrm{heavy}(v)\}$ (the *light children* of $v$).

For any $v \in V_{\mathrm{EF}}$, iterating $\mathrm{heavy}(\cdot)$ downward from $v$ until reaching a leaf of $T$ produces a unique *heavy path*
$$v_k = v, \quad v_{k-1} = \mathrm{heavy}(v_k), \quad \dots, \quad v_1 = \mathrm{heavy}(v_2), \qquad \text{with } \mathrm{ch}(v_1) = \emptyset \text{ and } 1 \le k \le s(v).$$
For $j \in \{1, \dots, k\}$ and $w \in W$, define
$$a_{v, j}(w) := \alpha_{v_j}(w) \oplus \bigoplus_{c \in L(v_j)} \mathrm{val}(c)(w).$$
Since $\mathrm{ch}(v_1) = \emptyset$ and $\mathrm{ch}(v_j) = \{v_{j-1}\} \sqcup L(v_j)$ for $j \ge 2$, equation $(1)$ shows that $y_0 \equiv 0$, $y_j := \mathrm{val}(v_j)$ ($1 \le j \le k$) satisfies the exact recurrence $y_j = \mathrm{EF}(a_{v, j} \oplus y_{j-1})$, with $y_k = \mathrm{val}(v)$. Moreover:
- **Atomic SCC-constancy:** For every $c \in L(v_j)$, $\mathrm{val}(c) = \mathrm{EF}(\cdots)$ is constant on each SCC, so whenever $w' \sim w$ we have $\mathrm{val}(c)(w') = \mathrm{val}(c)(w)$ and hence
  $$a_{v, j}(w') = a_{v, j}(w) \iff \alpha_{v_j}(w') = \alpha_{v_j}(w). \tag{2}$$
- **Flattened suffix parity:** For any $1 \le \mathrm{lo} \le \mathrm{hi} \le k$, letting $L'(v, \mathrm{lo}, \mathrm{hi}) := \bigcup_{j=\mathrm{lo}}^{\mathrm{hi}} L(v_j)$ (a disjoint union, since every node of $T$ has a unique parent),
  $$\bigoplus_{j=\mathrm{lo}}^{\mathrm{hi}} a_{v, j}(w) = \left(\bigoplus_{j=\mathrm{lo}}^{\mathrm{hi}} \alpha_{v_j}(w)\right) \oplus \bigoplus_{c \in L'(v, \mathrm{lo}, \mathrm{hi})} \mathrm{val}(c)(w). \tag{3}$$

For any positive integer $M$, write $h(M) := \lfloor \log_2 M \rfloor$ (the unique integer $h \ge 0$ with $2^h \le M < 2^{h+1}$).

**Lemma 2 (Dyadic bucketing).** *Let $S \ge 1$ be an integer, and let $\mathcal{L} \subseteq V_{\mathrm{EF}}$ be a set of pairwise ancestor-descendant-incomparable nodes satisfying $\sum_{c \in \mathcal{L}} s(c) \le S - 1$ and $s(c) \le S / 2$ for every $c \in \mathcal{L}$ (i.e., $2 s(c) \le S$). Set $d_{\max} := h(S)$, and for each $d \in \{1, \dots, d_{\max}\}$ define*
$$B_d := \{c \in \mathcal{L} : S < 2^{d+1} s(c) \le 2S\}.$$
*Then:*
1. *$\mathcal{L} = \bigsqcup_{d=1}^{d_{\max}} B_d$ is a partition of $\mathcal{L}$ into pairwise disjoint subsets (if $S = 1$, then $d_{\max} = 0$ and $\mathcal{L} = \emptyset$);*
2. *for every $d \in \{1, \dots, d_{\max}\}$, $|B_d| \le 2^{d+1} - 1$;*
3. *for every $d \in \{1, \dots, d_{\max}\}$ and every $c \in B_d$, $h(s(c)) \le h(S) - d$.*

*Proof.*
1. If $S = 1$, the bound $\sum_{c \in \mathcal{L}} s(c) \le 0$ and $s(c) \ge 1$ force $\mathcal{L} = \emptyset$. For any $c \in \mathcal{L}$, since $2 s(c) \le S$, let $d := \max\{i \ge 1 : 2^i s(c) \le S\}$. Because $s(c) \ge 1$, $2^d \le S < 2^{h(S)+1}$, so $1 \le d \le h(S) = d_{\max}$. By maximality of $d$, $2^{d+1} s(c) > S$, and multiplying $2^d s(c) \le S$ by $2$ gives $2^{d+1} s(c) \le 2S$. Conversely, $S < 2^{d+1} s(c) \le 2S$ implies $2^d s(c) \le S < 2^{d+1} s(c)$, uniquely determining $d$.
2. Multiplying $S < 2^{d+1} s(c)$ and summing over $c \in B_d$ yields
   $$|B_d| \cdot S < 2^{d+1} \sum_{c \in B_d} s(c) \le 2^{d+1} (S - 1) < 2^{d+1} S.$$
   Dividing by $S > 0$ gives $|B_d| < 2^{d+1}$, so $|B_d| \le 2^{d+1} - 1$.
3. For $c \in B_d$, $2^d s(c) \le S < 2^{h(S)+1}$, so $s(c) < 2^{h(S) - d + 1}$. Since $h(S) - d \ge 0$ and $s(c)$ is a positive integer, $h(s(c)) \le h(S) - d$. $\square$

*Two instantiations of Lemma 2:*
- For any $v \in V_{\mathrm{EF}}$ and $1 \le \mathrm{lo} \le \mathrm{hi} \le k$, take $S := s(v)$ and $\mathcal{L} := L'(v, \mathrm{lo}, \mathrm{hi})$. All subtrees $\{T_c : c \in \mathcal{L}\}$ are pairwise disjoint subsets of $T_v \setminus \{v\}$, so $\sum_{c \in \mathcal{L}} s(c) \le s(v) - 1 = S - 1$. Each $c \in L(v_j)$ has a sibling $v_{j-1} = \mathrm{heavy}(v_j)$ with $s(v_{j-1}) \ge s(c)$ and disjoint subtree inside $T_{v_j} \setminus \{v_j\} \subseteq T_v \setminus \{v_j\}$, so $2 s(c) \le s(c) + s(v_{j-1}) \le S - 1 < S$. Thus Lemma 2 applies!
- For the root $\rho$ when $t \ge 1$, take $S_\rho := 2t$ and $\mathcal{L} := \mathrm{ch}(\rho)$. The subtrees $\{T_c : c \in \mathrm{ch}(\rho)\}$ partition $V_{\mathrm{EF}}$, so $\sum_{c \in \mathrm{ch}(\rho)} s(c) = t \le 2t - 1 = S_\rho - 1$, and every $c \in \mathrm{ch}(\rho)$ satisfies $2 s(c) \le 2t = S_\rho$. Thus Lemma 2 applies!

**Logspace navigation.** Every structural query on $T$ is computable deterministically in $O(\log n)$ space using only bounded counters and scans of $\varphi$: $\mathrm{end}(v)$ counts parenthesis depth; $\mathrm{parent}_T(x)$ scans backward from $x - 1$ to $1$ and checks $\mathrm{end}(v) > \mathrm{end}(x)$; $s(v)$ counts $\mathrm{EF}$ tokens in $[v, \mathrm{end}(v)]$; $\mathrm{heavy}(v)$ scans $\mathrm{EF}$ tokens $c \in (v, \mathrm{end}(v))$ with $\mathrm{parent}_T(c) = v$; the heavy path length $k$ and the $j$-th vertex $v_j$ (for $1 \le j \le k$) are obtained by iterating $\mathrm{heavy}(\cdot)$ from $v$ ($k - j$ times for $v_j$); $\alpha_v(w)$ scans tokens in $[v, \mathrm{end}(v)]$ (or in $[1, N]$ when $v = \rho$) with $\mathrm{parent}_T(x) = v$ and maintains a single parity bit (testing $p \in \xi(w)$ by scanning $\xi(w)$ symbol-by-symbol in $O(\log n)$ space); membership $c \in \mathrm{ch}(\rho)$ checks $\mathrm{parent}_T(c) = \rho$, and membership $c \in L'(v, \mathrm{lo}, \mathrm{hi})$ checks whether $\mathrm{parent}_T(c) = v_j$ for some $j \in \{\mathrm{lo}, \dots, \mathrm{hi}\}$ and $c \ne \mathrm{heavy}(v_j)$; and membership $c \in B_d$ computes $s(c)$ and $S$, then tests whether repeatedly doubling $s(c)$ exactly $d$ times stays $\le S$ while doubling once more exceeds $S$ (all intermediate integers are $\le 2S \le 4n$, fitting in $O(\log n)$ bits). Thus $|B_d|$ and the $\ell$-th element $c_\ell$ of $B_d$ (ordered by increasing token index) are computable deterministically in $O(\log n)$ space.

---

## 4. Alternating Logspace Algorithm and $\mathrm{DLOGTIME}$-Uniform $\mathrm{AC}^1$

**Theorem 2.** *$\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus, 0, 1\}) \in \mathrm{AC}^1$. More precisely, there is an alternating Turing machine $M$ that halts on every computation branch, uses $O(\log n)$ work-tape space, makes at most $9 \lfloor \log_2 \max(1, t) \rfloor + 10$ alternations on every computation path (and $0$ when $t = 0$, where $t$ is the number of $\mathrm{EF}$ occurrences in $\varphi$), and accepts $\langle K, w_0, \varphi \rangle$ if and only if $K, w_0 \models \varphi$.*

*Proof.* We specify $M$ via five tail-recursive subroutines sharing a single flat $O(\log n)$-bit work tape (no call stack: upon jumping to the next subroutine, all variables no longer needed are overwritten in place).

### Subroutine 1: $\mathrm{Reach}(x, y)$ and $\mathrm{NonReach}(x, y)$
- $\mathrm{Reach}(x, y)$ (accepts iff $(x, y) \in R^*$): set $\mathrm{cur} \leftarrow x$, $\mathrm{step} \leftarrow 0$. While $\mathrm{step} \le m - 1$: if $\mathrm{cur} = y$, accept; if $\mathrm{step} = m - 1$, reject; enter $Q_\exists$ and guess $\mathrm{nxt} \in W$; deterministically verify $(\mathrm{cur}, \mathrm{nxt}) \in R$ (if not, reject); set $\mathrm{cur} \leftarrow \mathrm{nxt}$, $\mathrm{step} \leftarrow \mathrm{step} + 1$.
- $\mathrm{NonReach}(x, y)$ (accepts iff $(x, y) \notin R^*$): exact dual of $\mathrm{Reach}(x, y)$ — if $\mathrm{cur} = y$, reject; if $\mathrm{step} = m - 1$, accept; enter $Q_\forall$ and pick $\mathrm{nxt} \in W$; if $(\mathrm{cur}, \mathrm{nxt}) \notin R$, accept; set $\mathrm{cur} \leftarrow \mathrm{nxt}$, $\mathrm{step} \leftarrow \mathrm{step} + 1$.

Because a shortest path between two vertices in an $m$-vertex directed graph has at most $m - 1$ edges, $\mathrm{Reach}$ and $\mathrm{NonReach}$ are exact, halt on every branch in at most $m$ iterations, use $O(\log m)$ space, and execute entirely within $Q_\exists$ (resp. $Q_\forall$).

### Subroutine 2: $\mathrm{CheckSum}(\mathcal{L}, S, w, b_{\mathrm{rem}})$
Given a specification of $(\mathcal{L}, S)$ — either `root` ($\mathcal{L} = \mathrm{ch}(\rho)$, $S = 2t$, with $t \ge 1$) or `(v, lo, hi)` ($\mathcal{L} = L'(v, \mathrm{lo}, \mathrm{hi})$, $S = s(v)$, with $v \in V_{\mathrm{EF}}$ and $1 \le \mathrm{lo} \le \mathrm{hi} \le k$) — together with $w \in W$ and $b_{\mathrm{rem}} \in \{0, 1\}$, this procedure verifies $\bigoplus_{c \in \mathcal{L}} \mathrm{val}(c)(w) = b_{\mathrm{rem}}$:
1. Deterministically compute $d_{\max} := h(S)$. If $d_{\max} = 0$ (so $S = 1$ and $\mathcal{L} = \emptyset$ by Lemma 2(1)), accept iff $b_{\mathrm{rem}} = 0$.
2. Enter $Q_\exists$ and guess $d_{\max}$ bits $\beta_1, \dots, \beta_{d_{\max}} \in \{0, 1\}$ (using $d_{\max} \le \lfloor \log_2(2t) \rfloor \le \log_2 n + 1$ work-tape bits). Deterministically check $\bigoplus_{d=1}^{d_{\max}} \beta_d = b_{\mathrm{rem}}$; if not, reject.
3. Enter $Q_\forall$ and pick $d \in \{1, \dots, d_{\max}\}$. Copy $\gamma \leftarrow \beta_d$ and erase $\beta_1, \dots, \beta_{d_{\max}}$.
4. Deterministically compute $M_d := |B_d|$ (where $B_d = \{c \in \mathcal{L} : S < 2^{d+1} s(c) \le 2S\}$). If $M_d = 0$, accept iff $\gamma = 0$.
5. Set $\mathrm{left} \leftarrow 1$, $\mathrm{right} \leftarrow M_d$. While $\mathrm{left} < \mathrm{right}$:
   - Enter $Q_\exists$ and guess $\gamma_L \in \{0, 1\}$.
   - Enter $Q_\forall$ and pick $\mathrm{side} \in \{0, 1\}$.
   - Deterministically set $\mathrm{mid} \leftarrow \lfloor (\mathrm{left} + \mathrm{right}) / 2 \rfloor$. If $\mathrm{side} = 0$, set $\mathrm{right} \leftarrow \mathrm{mid}$ and $\gamma \leftarrow \gamma_L$; if $\mathrm{side} = 1$, set $\mathrm{left} \leftarrow \mathrm{mid} + 1$ and $\gamma \leftarrow \gamma \oplus \gamma_L$.
6. Now $\mathrm{left} = \mathrm{right}$. Deterministically locate the $\mathrm{left}$-th element $c$ of $B_d$ (ordered by token index), overwrite the work tape with $(v, u, \gamma) \leftarrow (c, w, \gamma)$, and jump to $\mathrm{Eval}(c, w, \gamma)$.

*Helper $\mathrm{CheckInterval}(v, \mathrm{lo}, \mathrm{hi}, w, b)$* (for $v \in V_{\mathrm{EF}}$, $1 \le \mathrm{lo} \le \mathrm{hi} \le k$, $w \in W$, $b \in \{0, 1\}$): deterministically compute $b_{\mathrm{rem}} := b \oplus \bigoplus_{j=\mathrm{lo}}^{\mathrm{hi}} \alpha_{v_j}(w)$ and jump to $\mathrm{CheckSum}(L'(v, \mathrm{lo}, \mathrm{hi}), s(v), w, b_{\mathrm{rem}})$.

### Subroutine 3: $\mathrm{Eval}(v, u, 1)$
Given $v \in V_{\mathrm{EF}}$ and $u \in W$, this verifies $\mathrm{val}(v)(u) = 1$ using Theorem 1 together with the SCC-constancy equivalence $(2)$ and flattened suffix parity $(3)$ along $v$'s heavy path $v_1, \dots, v_k$ ($v_k = v$):
1. Deterministically compute $k$. Enter $Q_\exists$ and guess $w \in W$ and $\tau \in \{1, 2, 3\}$; if $\tau = 1$, also guess $r \in \{1, \dots, k\}$ and $w_1 \in W$; if $\tau = 2$, also guess $r \in \{1, \dots, k\}$ and $z_0 \in W$.
2. Enter $Q_\forall$ and universally select a clause to verify (erasing unused guesses upon entering the chosen branch):
   - **Common clause (all $\tau$):** check $(u, w) \in R^*$ via $\mathrm{Reach}(u, w)$.
   - **If $\tau = 1$:** also check:
     - *(1a)* $\mathrm{Reach}(w, w_1)$;
     - *(1b)* $\mathrm{Reach}(w_1, w)$;
     - *(1c)* deterministically accept iff $\alpha_{v_r}(w_1) \ne \alpha_{v_r}(w)$;
     - *(1d)* if $r = k$, accept; else universally pick $q \in \{r+1, \dots, k\}$ and $w_2 \in W$; deterministically check $\alpha_{v_q}(w_2) = \alpha_{v_q}(w)$ (if true, accept); else enter $Q_\exists$, pick $i \in \{1, 2\}$, and run $\mathrm{NonReach}(w, w_2)$ (if $i = 1$) or $\mathrm{NonReach}(w_2, w)$ (if $i = 2$);
     - *(1e)* if $r = k$, accept; else universally pick $q \in \{r+1, \dots, k\}$ and $z \in W$; enter $Q_\exists$, pick $i \in \{1, 2, 3\}$, and run $\mathrm{NonReach}(w, z)$ ($i = 1$), $\mathrm{Reach}(z, w)$ ($i = 2$), or $\mathrm{CheckInterval}(v, q, q, z, 0)$ ($i = 3$);
     - *(1f)* if $r = k$, accept; else run $\mathrm{CheckInterval}(v, r+1, k, w, 0)$.
   - **If $\tau = 2$:** also check:
     - *(2a)* $\mathrm{Reach}(w, z_0)$;
     - *(2b)* $\mathrm{NonReach}(z_0, w)$;
     - *(2c)* same as *(1d)* with $q \in \{r, \dots, k\}$ (nonempty since $r \le k$);
     - *(2d)* same as *(1e)* (with $q \in \{r+1, \dots, k\}$, accepting immediately if $r = k$);
     - *(2e)* $\mathrm{CheckInterval}(v, r, r, z_0, 1)$;
     - *(2f)* $\mathrm{CheckInterval}(v, r, k, w, 0)$.
   - **If $\tau = 3$:** also check:
     - *(3a)* same as *(1d)* with $q \in \{1, \dots, k\}$;
     - *(3b)* same as *(1e)* with $q \in \{1, \dots, k\}$;
     - *(3c)* $\mathrm{CheckInterval}(v, 1, k, w, 1)$.

### Subroutine 4: $\mathrm{Eval}(v, u, 0)$
Given $v \in V_{\mathrm{EF}}$ and $u \in W$, this verifies $\mathrm{val}(v)(u) = 0$ by executing the exact De Morgan dual of $\mathrm{Eval}(v, u, 1)$:
1. Deterministically compute $k$. Enter $Q_\forall$ and pick $w \in W$, $\tau \in \{1, 2, 3\}$, and (if $\tau = 1$) $r \in \{1, \dots, k\}, w_1 \in W$, or (if $\tau = 2$) $r \in \{1, \dots, k\}, z_0 \in W$.
2. Enter $Q_\exists$ and guess one clause from Step 2 of $\mathrm{Eval}(v, u, 1)$ to refute:
   - **Common clause:** run $\mathrm{NonReach}(u, w)$.
   - **$\neg$(1a), $\neg$(1b), $\neg$(2a):** run $\mathrm{NonReach}(w, w_1)$, $\mathrm{NonReach}(w_1, w)$, resp. $\mathrm{NonReach}(w, z_0)$.
   - **$\neg$(2b):** run $\mathrm{Reach}(z_0, w)$.
   - **$\neg$(1c):** deterministically accept iff $\alpha_{v_r}(w_1) = \alpha_{v_r}(w)$.
   - **$\neg$(1d) / $\neg$(2c) / $\neg$(3a)** (with range $I = \{r+1, \dots, k\}$, $\{r, \dots, k\}$, resp. $\{1, \dots, k\}$): if $I = \emptyset$, reject; else existentially guess $q \in I$ and $w_2 \in W$; deterministically reject if $\alpha_{v_q}(w_2) = \alpha_{v_q}(w)$; else enter $Q_\forall$, pick $i \in \{1, 2\}$, and run $\mathrm{Reach}(w, w_2)$ ($i = 1$) or $\mathrm{Reach}(w_2, w)$ ($i = 2$).
   - **$\neg$(1e) / $\neg$(2d) / $\neg$(3b)** (with range $I = \{r+1, \dots, k\}$, $\{r+1, \dots, k\}$, resp. $\{1, \dots, k\}$): if $I = \emptyset$, reject; else existentially guess $q \in I$ and $z \in W$; enter $Q_\forall$, pick $i \in \{1, 2, 3\}$, and run $\mathrm{Reach}(w, z)$ ($i = 1$), $\mathrm{NonReach}(z, w)$ ($i = 2$), or $\mathrm{CheckInterval}(v, q, q, z, 1)$ ($i = 3$).
   - **$\neg$(1f):** if $r = k$, reject; else run $\mathrm{CheckInterval}(v, r+1, k, w, 1)$.
   - **$\neg$(2e), $\neg$(2f), $\neg$(3c):** run $\mathrm{CheckInterval}(v, r, r, z_0, 0)$, $\mathrm{CheckInterval}(v, r, k, w, 1)$, resp. $\mathrm{CheckInterval}(v, 1, k, w, 0)$.

### Subroutine 5: $\mathrm{EvalRoot}(w_0)$ (start of $M$)
Start in $Q_\exists$. Deterministically validate input syntax (rejecting malformed inputs) and compute $t = |V_{\mathrm{EF}}|$. If $t = 0$, deterministically compute $\alpha_\rho(w_0)$ and accept iff $\alpha_\rho(w_0) = 1$. If $t \ge 1$, deterministically compute $b_{\mathrm{rem}} := 1 \oplus \alpha_\rho(w_0)$ and jump to $\mathrm{CheckSum}(\mathrm{ch}(\rho), 2t, w_0, b_{\mathrm{rem}})$.

---

### Correctness, Termination, Space, and Alternation Analysis

**1. Correctness.** We prove by strong induction on $s(v) \ge 1$ that for every $v \in V_{\mathrm{EF}}$, $u \in W$, and $\gamma \in \{0, 1\}$, $\mathrm{Eval}(v, u, \gamma)$ accepts iff $\mathrm{val}(v)(u) = \gamma$.
Assume this holds for all $c \in V_{\mathrm{EF}}$ with $s(c) < s(v)$. Consider any call $\mathrm{CheckSum}(\mathcal{L}, S, w, b_{\mathrm{rem}})$ where every $c \in \mathcal{L}$ satisfies the claim (this holds for $\mathcal{L} = L'(v, \mathrm{lo}, \mathrm{hi})$ with $S = s(v)$, since $s(c) \le s(v)/2 < s(v)$). Let $B_d = \{c_{d, 1}, \dots, c_{d, M_d}\}$ in increasing token-index order.
- By induction on $\mathrm{right} - \mathrm{left} \ge 0$, the halving loop in Steps 5–6 accepts from $(\mathrm{left}, \mathrm{right}, \gamma)$ iff $\gamma = \bigoplus_{\ell=\mathrm{left}}^{\mathrm{right}} \mathrm{val}(c_{d, \ell})(w)$: for $\mathrm{left} = \mathrm{right}$ this is the induction hypothesis on $c_{d, \mathrm{left}}$; for $\mathrm{left} < \mathrm{right}$, there exists $\gamma_L \in \{0, 1\}$ with $\gamma_L = \bigoplus_{\ell=\mathrm{left}}^{\mathrm{mid}} \mathrm{val}(c_{d, \ell})(w)$ and $\gamma \oplus \gamma_L = \bigoplus_{\ell=\mathrm{mid}+1}^{\mathrm{right}} \mathrm{val}(c_{d, \ell})(w)$ iff $\gamma$ equals their XOR $\bigoplus_{\ell=\mathrm{left}}^{\mathrm{right}} \mathrm{val}(c_{d, \ell})(w)$.
- By Lemma 2(1), $\mathcal{L} = \bigsqcup_{d=1}^{d_{\max}} B_d$, so there exist $\beta_1, \dots, \beta_{d_{\max}} \in \{0, 1\}$ with $\bigoplus_{d=1}^{d_{\max}} \beta_d = b_{\mathrm{rem}}$ and $\beta_d = \bigoplus_{c \in B_d} \mathrm{val}(c)(w)$ for all $d$ iff $\bigoplus_{c \in \mathcal{L}} \mathrm{val}(c)(w) = b_{\mathrm{rem}}$ (including the cases $d_{\max} = 0$ and $M_d = 0$, where the empty sum is $0$).

Hence $\mathrm{CheckInterval}(v, \mathrm{lo}, \mathrm{hi}, w, b)$ accepts iff $\bigoplus_{j=\mathrm{lo}}^{\mathrm{hi}} a_{v, j}(w) = b$, by $(3)$. Substituting this and $(2)$ into Theorem 1:
- $\mathrm{Eval}(v, u, 1)$ directly evaluates $\exists w \in W\,\big((u, w) \in R^* \land (\Psi_1(w) \lor \Psi_2(w) \lor \Psi_3(w))\big)$ (noting that $(1d)$ checks $\alpha_{v_q}(w_2) = \alpha_{v_q}(w) \lor (w, w_2) \notin R^* \lor (w_2, w) \notin R^* \equiv (w_2 \sim w \implies a_{v, q}(w_2) = a_{v, q}(w))$, and $(1e)$ checks $(w, z) \notin R^* \lor (z, w) \in R^* \lor a_{v, q}(z) = 0 \equiv (z \prec w \implies a_{v, q}(z) = 0)$), so it accepts iff $\mathrm{val}(v)(u) = 1$.
- $\mathrm{Eval}(v, u, 0)$ evaluates the exact negation $\forall w \in W\,\big((u, w) \notin R^* \lor (\neg \Psi_1(w) \land \neg \Psi_2(w) \land \neg \Psi_3(w))\big)$, rewriting each $\neg \exists$ as $\forall \neg$, each $\neg \forall$ as $\exists \neg$, and each $\neg(A \land B)$ as $\neg A \lor \neg B$, so it accepts iff $\mathrm{val}(v)(u) = 0$.

This completes the induction on $s(v)$. Finally, for $\mathrm{EvalRoot}(w_0)$, if $t = 0$ then $(1)$ gives $\mathbf{1}[K, w_0 \models \varphi] = \alpha_\rho(w_0)$; if $t \ge 1$, the same $\mathrm{CheckSum}$ argument applies to $\mathcal{L} = \mathrm{ch}(\rho)$ and $S_\rho = 2t$, so $M$ accepts iff $\bigoplus_{c \in \mathrm{ch}(\rho)} \mathrm{val}(c)(w_0) = 1 \oplus \alpha_\rho(w_0)$, iff $K, w_0 \models \varphi$ by $(1)$.

**2. Termination and acyclicity.** Every call from $\mathrm{Eval}(v, \cdot, \cdot)$ to $\mathrm{Eval}(c, \cdot, \cdot)$ strictly decreases $s(v)$ (since $s(c) < s(v)$). Within a single call to $\mathrm{CheckSum}$, Step 2 increments a bit-index counter strictly from $1$ to $d_{\max}$, Step 3 transitions strictly to Step 4, and Step 5 strictly decreases $\mathrm{right} - \mathrm{left} + 1$ on every iteration until reaching $1$. Within $\mathrm{Reach}$ and $\mathrm{NonReach}$, $\mathrm{step}$ strictly increases from $0$ to $m - 1$. Every deterministic subroutine consists of bounded-counter scans over $[1, N]$ or $W$ and terminates (and hence never repeats a configuration). Because the subroutines and steps use disjoint finite-control states and preserve $v$ (resp. the root flag) and the active loop counter on the work tape, the tuple $(s(v), \text{subroutine phase}, \text{loop counter})$ moves strictly forward across non-deterministic steps, so $M$ halts on every computation branch and no configuration repeats along any computation path from $C_{\mathrm{start}}$.

**3. Space bound.** Because every recursive transition is a tail call, the work tape simultaneously stores only $O(1)$ indices in $W$ or $\{0, \dots, 2N\}$ (each $O(\log n)$ bits), $O(1)$ single-bit flags, the single bit-vector $\beta_1, \dots, \beta_{d_{\max}}$ of length $d_{\max} \le \lfloor \log_2(2n) \rfloor = O(\log n)$, and $O(\log n)$ reusable scratch space for the current deterministic navigation subroutine or $\mathrm{Reach}/\mathrm{NonReach}$. Total work-tape space is $O(\log n)$.

**4. Alternation bound.** Define a *mode entry* as any step entering $Q_\exists$ or $Q_\forall$ from a different mode (counting the very first mode entry of $M$ as $1$ mode entry, so the number of alternations on a path with $E \ge 1$ mode entries is $E - 1$). Note that we count at most $+1$ whenever a step says "enter $Q_\exists$" or "enter $Q_\forall$", regardless of the prior mode:
- In $\mathrm{Eval}(v, u, 1)$: Step 1 enters $Q_\exists$ ($\le 1$); Step 2 enters $Q_\forall$ ($\le 2$, merging the universal selection of $(q, w_2)$ or $(q, z)$ in the same $Q_\forall$ block).
  - Halting branches: common clause, *(1a)*, *(1b)*, *(2a)* enter $Q_\exists$ ($\le 3$) and halt; *(2b)* stays in $Q_\forall$ ($\le 2$) and halts; *(1c)* halts deterministically ($\le 2$); *(1d)*, *(2c)*, *(3a)* enter $Q_\exists$ ($\le 3$) and then $Q_\forall$ for $\mathrm{NonReach}$ ($\le 4$) and halt; the $i \in \{1, 2\}$ subbranches of *(1e)*, *(2d)*, *(3b)* enter $Q_\exists$ ($\le 3$) and then at most $Q_\forall$ for $\mathrm{NonReach}$ ($\le 4$) and halt.
  - Branches invoking $\mathrm{CheckInterval}$: *(1f)*, *(2e)*, *(2f)*, *(3c)* arrive with $\le 2$ entries; the $i = 3$ subbranch of *(1e)*, *(2d)*, *(3b)* arrives with $\le 3$ entries.
- In $\mathrm{Eval}(v, u, 0)$: by exact $Q_\exists \leftrightarrow Q_\forall$ symmetry, every halting branch makes $\le 4$ mode entries and every branch invoking $\mathrm{CheckInterval}$ makes $\le 3$ mode entries.
- In $\mathrm{CheckSum}(\mathcal{L}, S, w, b_{\mathrm{rem}})$: if $d_{\max} = 0$, $0$ mode entries; otherwise Step 2 enters $Q_\exists$ ($\le 1$), Step 3 enters $Q_\forall$ ($\le 2$). If $M_d = 0$, it halts with $\le 2$ mode entries. Otherwise, by Lemma 2(2), $M_d \le 2^{d+1} - 1 < 2^{d+1}$. Each iteration of Step 5 replaces $\mathrm{len} := \mathrm{right} - \mathrm{left} + 1$ by at most $\lceil \mathrm{len} / 2 \rceil$, so after at most $d + 1$ iterations $\mathrm{len} \le 1$ (by induction: $\mathrm{len} < 2^{r+1} \implies \mathrm{len} \le 2^{r+1} - 1 \implies \lceil \mathrm{len}/2 \rceil \le 2^r$, reaching $\mathrm{len} = 1$ in at most $d + 1$ halvings). Each iteration makes $2$ mode entries ($Q_\exists$, then $Q_\forall$), so Step 5 adds at most $2(d + 1)$ entries before calling $\mathrm{Eval}(c, w, \gamma)$. Total inside $\mathrm{CheckSum}$ for chosen bucket $d$: at most $2 + 2(d + 1) = 2d + 4$ entries.

We prove by strong induction on $S = s(v) \ge 1$ that starting from $\mathrm{Eval}(v, u, \gamma)$ (in any mode), every path makes at most $9 h(S) + 5$ mode entries:
- *Base case $S = 1$ ($h(1) = 0$):* Every call to $\mathrm{CheckSum}$ has $d_{\max} = 0$ and halts immediately, so every path makes at most $\max(4, 3 + 0) = 4 \le 5 = 9 h(1) + 5$ entries.
- *Inductive step ($S \ge 2$):* Any branch that halts inside $\mathrm{Eval}$ or at $M_d = 0$ makes at most $\max(4, 3 + 2) = 5 \le 9 h(S) + 5$ entries. Any branch that selects bucket $d \in \{1, \dots, h(S)\}$ and calls $\mathrm{Eval}(c, w, \gamma)$ satisfies $h(s(c)) \le h(S) - d$ by Lemma 2(3), so by the induction hypothesis its total mode entries are at most
  $$3 + (2d + 4) + \big(9(h(S) - d) + 5\big) = 9 h(S) + 5 - 7(d - 1) \le 9 h(S) + 5 \qquad (\text{since } d \ge 1).$$

Finally, for $\mathrm{EvalRoot}(w_0)$: if $t = 0$, $M$ makes $0$ alternations. If $t \ge 1$, then $S_\rho = 2t$, so $h(S_\rho) = h(t) + 1 \ge 1$. Either $\mathrm{CheckSum}$ halts at $M_d = 0$ ($\le 2$ mode entries, $\le 1$ alternation), or it picks $d \in \{1, \dots, h(t) + 1\}$ and calls $\mathrm{Eval}(c, w_0, \gamma)$ with $h(s(c)) \le h(t) + 1 - d$ by Lemma 2(3), using at most
$$(2d + 4) + \big(9(h(t) + 1 - d) + 5\big) = 9 h(t) + 18 - 7d \le 9 h(t) + 11$$
mode entries (since $d \ge 1$). Hence the number of alternations on every path is at most $9 \lfloor \log_2 t \rfloor + 10 = O(\log n)$. $\square$

---

**Proposition 3 (Circuit uniformity: $\mathrm{DLOGTIME}$-uniform $\mathrm{AC}^1$).** *$\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus, 0, 1\})$ also lies in $\mathrm{DLOGTIME}$-uniform $\mathrm{AC}^1$ (polynomial-size, $O(\log n)$-depth circuits of unbounded-fan-in $\land$ and $\lor$ gates over input literals $\{x_i, \neg x_i\}$ and constants $\{0, 1\}$), and hence in $\mathrm{L}$-uniform and non-uniform $\mathrm{AC}^1$.*

*Proof.* This is a standard equivalence (cf. Ruzzo 1981; Immerman 1989; Barrington–Immerman–Straubing 1990); we include the short construction for completeness. Fix the ATM $M$ of Theorem 2 and an input length $n$. Let $C_{\mathrm{start}}$ be its initial configuration, let $\mathrm{Conf}_n = C_\exists \sqcup C_\forall \sqcup C_{\mathrm{acc}} \sqcup C_{\mathrm{rej}}$ be the set of all configurations encoded as fixed-width $O(\log n)$-bit tuples $(q, p, h, \tau)$ (state, input-head position, work-head position, work-tape contents), so $P_n := |\mathrm{Conf}_n| = n^{O(1)}$, and let $A_n := 9 \lfloor \log_2 n \rfloor + 10$. For any input $x \in \{0, 1\}^n$ and $C_1, C_2 \in \mathrm{Conf}_n$, the single-step predicate $\mathbf{1}[C_1 \vdash_x C_2]$ depends only on the symbol at $C_1$'s input-head position $p_1$ (either the bit $x_{p_1}$ for $1 \le p_1 \le n$, or a fixed input endmarker at $p_1 \in \{0, n+1\}$), so it is directly equal to one of $0, 1, x_{p_1}, \neg x_{p_1}$ (decidable in deterministic time $O(\log n)$ by scanning the two tuples $C_1, C_2$).

Define Boolean matrices $E_0, U_0$ indexed by $C_\exists$ (resp. $C_\forall$):
$$E_0[C_1, C_2] := \mathbf{1}[C_1 = C_2] \lor \mathbf{1}[C_1 \vdash_x C_2], \qquad U_0[C_1, C_2] := \mathbf{1}[C_1 = C_2] \lor \mathbf{1}[C_1 \vdash_x C_2].$$
Set $r_n := \lceil \log_2 P_n \rceil = O(\log n)$ and compute $E_{s+1}[C_1, C_2] := \bigvee_{D \in C_\exists} (E_s[C_1, D] \land E_s[D, C_2])$ for $s = 0, \dots, r_n - 1$ (and identically for $U_s$ on $C_\forall$). Then $E_{r_n}$ (resp. $U_{r_n}$) is exact reachability within $C_\exists$ (resp. $C_\forall$). Define the first-exit reachability predicates
$$\begin{aligned}
E^*[C_1, C_2] &:= \bigvee_{D \in C_\exists} \big(E_{r_n}[C_1, D] \land \mathbf{1}[D \vdash_x C_2]\big) && (C_1 \in C_\exists,\; C_2 \in C_\forall \cup C_{\mathrm{acc}} \cup C_{\mathrm{rej}}),\\
U^*[C_1, C_2] &:= \bigvee_{D \in C_\forall} \big(U_{r_n}[C_1, D] \land \mathbf{1}[D \vdash_x C_2]\big) && (C_1 \in C_\forall,\; C_2 \in C_\exists \cup C_{\mathrm{acc}} \cup C_{\mathrm{rej}}),
\end{aligned}$$
and their De Morgan negations $\overline{U^*}[C_1, C_2] := \bigwedge_{D \in C_\forall} \big(\overline{U}_{r_n}[C_1, D] \lor \neg \mathbf{1}[D \vdash_x C_2]\big)$ using dual gates $\overline{U}_0[C_1, C_2] := \neg U_0[C_1, C_2]$ and $\overline{U}_{s+1}[C_1, C_2] := \bigwedge_{D \in C_\forall} (\overline{U}_s[C_1, D] \lor \overline{U}_s[D, C_2])$ (so all negations remain strictly at the inputs). Now define $\mathrm{Acc}_j(C)$ for $j = 0, 1, \dots, A_n$:
$$\begin{aligned}
\mathrm{Acc}_0(C) &:= \bigvee_{C' \in C_{\mathrm{acc}}} E^*[C, C'] \quad (C \in C_\exists),\\
\mathrm{Acc}_0(C) &:= \bigwedge_{C' \in C_{\mathrm{rej}} \cup C_\exists} \overline{U^*}[C, C'] \quad (C \in C_\forall),\\
\mathrm{Acc}_j(C) &:= \left(\bigvee_{C' \in C_{\mathrm{acc}}} E^*[C, C']\right) \lor \bigvee_{C' \in C_\forall} \big(E^*[C, C'] \land \mathrm{Acc}_{j-1}(C')\big) \quad (C \in C_\exists,\; j \ge 1),\\
\mathrm{Acc}_j(C) &:= \left(\bigwedge_{C' \in C_{\mathrm{rej}}} \overline{U^*}[C, C']\right) \land \bigwedge_{C' \in C_\exists} \big(\overline{U^*}[C, C'] \lor \mathrm{Acc}_{j-1}(C')\big) \quad (C \in C_\forall,\; j \ge 1),
\end{aligned}$$
with output gate $\mathrm{Acc}_{A_n}(C_{\mathrm{start}})$ (noting $C_{\mathrm{start}} \in C_\exists$). Because the configuration graph reachable from $C_{\mathrm{start}}$ is a finite DAG in which every non-halting configuration has outdegree $\ge 1$, every maximal same-mode path from a reachable $C \in C_\exists$ (resp. $C_\forall$) exits into $C_\forall \cup C_{\mathrm{acc}} \cup C_{\mathrm{rej}}$ (resp. $C_\exists \cup C_{\mathrm{acc}} \cup C_{\mathrm{rej}}$). A straightforward induction on $j$ shows that $\mathrm{Acc}_j(C) = 1$ iff $M$ accepts from $C$ via an accepting computation subtree with at most $j$ alternations along every path. Since $M$ uses at most $A_n$ alternations on every path from $C_{\mathrm{start}}$, $\mathrm{Acc}_{A_n}(C_{\mathrm{start}}) = 1$ iff $M$ accepts $x$. The circuit has size $O((r_n + A_n) P_n^3) = \mathrm{poly}(n)$ and depth $2 r_n + 2 A_n + O(1) = O(\log n)$. Each gate name is encoded using fixed-width $O(\log n)$-bit fields determined solely from $w_n := \lceil \log_2(n + 2) \rceil$ (found from $n$ in $O(\log n)$ time by binary search on the random-access input tape), specifying its layer, gate kind, and at most three configurations (with explicit intermediate $\land$/$\lor$ gates for the pairwise terms inside $E_{s+1}, \overline{U}_{s+1}, E^*, \overline{U^*}, \mathrm{Acc}_j$). Hence the direct connection language $L_{\mathrm{DC}}$ (which defines $\mathrm{DLOGTIME}$-uniformity for unbounded-fan-in $\mathrm{AC}^k$ circuits, Barrington–Immerman–Straubing 1990) is decidable in deterministic time $O(\log n)$ by comparing fixed-width $O(\log n)$-bit fields, adding $1$ to $s$ or $j$, and checking $\mathbf{1}[C_1 \vdash_x C_2]$. $\square$

---

## 5. $\mathrm{AC}^1$-Completeness and Closing the Post's-Lattice Classification

Let $L := [\{\oplus, 0, 1\}]$ denote the Post clone of all affine Boolean functions, i.e., functions of the form $f(x_1, \dots, x_r) = c_f \oplus \bigoplus_{i \in S_f} x_i$ with $c_f \in \{0, 1\}$ and $S_f \subseteq \{1, \dots, r\}$. Recall that there are five clones $[B]$ satisfying $[B \cup \{0, 1\}] = L$: all affine functions $[\{\oplus, 1\}]$, the $0$-reproducing affine functions $[\{\oplus\}]$, the $1$-reproducing affine functions $[\{\leftrightarrow\}]$ (where $x \leftrightarrow y = x \oplus y \oplus 1$), the self-dual affine functions $[\{x \oplus y \oplus z \oplus 1\}]$, and the $0$- and $1$-reproducing affine functions $[\{x \oplus y \oplus z\}]$.

**Corollary 4 (Exact classification).** *For every $T \in \{\{\mathrm{EF}\}, \{\mathrm{AG}\}, \{\mathrm{EF}, \mathrm{AG}\}\}$ and every finite set $B$ of Boolean functions with $[B \cup \{0, 1\}] = L$ — in particular, for $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$, $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{AG}\}, \{\oplus\})$, and $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}, \mathrm{AG}\}, \{\oplus, 0, 1\})$ — the problem $\mathrm{CTL}\text{-}\mathrm{MC}(T, B)$ is **$\mathrm{AC}^1$-complete** under $\le_m^{\log}$.*

*Proof.*
- **Membership in $\mathrm{AC}^1$.** Since $B$ is a fixed finite subset of $L$, each $r$-ary $f \in B$ has a fixed affine representation $f(x_1, \dots, x_r) = c_f \oplus \bigoplus_{i \in S_f} x_i$ in which each active variable $x_i$ ($i \in S_f$) occurs **once** (read-once). Given $\langle K, w_0, \varphi \rangle$ in $\mathrm{CTL}\text{-}\mathrm{MC}(T, B)$, perform a standard deterministic logspace tree traversal of $\varphi$ (using matching parentheses) that: (i) replaces every subformula $f(\psi_1, \dots, \psi_r)$ with $c_f$ if $S_f = \emptyset$, or with $c_f \oplus \bigoplus_{i \in S_f} \psi'_i$ (omitting all dummy arguments $i \notin S_f$, skipping past their balanced spans in logspace, and parenthesizing left-associatively); and (ii) replaces every $\mathrm{AG}(\psi)$ with $(1 \oplus \mathrm{EF}((1 \oplus \psi')))$. Because every replacement is read-once in each subformula, the resulting equivalent formula $\varphi'$ over $\{\mathrm{EF}, \oplus, 0, 1\}$ has length $O(|\varphi|)$ and is produced in deterministic logspace. Thus $\mathrm{CTL}\text{-}\mathrm{MC}(T, B) \le_m^{\log} \mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus, 0, 1\}) \in \mathrm{AC}^1$ by Theorem 2 (and since recomputing output bits of a deterministic logspace reduction on the fly inside a halting ATM preserves halting, acyclicity, $O(\log n)$ space, and $O(\log n)$ alternations, Proposition 3 also places $\mathrm{CTL}\text{-}\mathrm{MC}(T, B)$ in $\mathrm{DLOGTIME}$-uniform $\mathrm{AC}^1$).
- **$\mathrm{AC}^1$-hardness under $\le_m^{\log}$.** By KMM15 (`arXiv:1504.04708v2`, Theorem `\ref{EF-fingerprint}`(2) and `Appendix-EF.tex` L103–626), $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$ is $\mathrm{AC}^1$-hard under $\le_m^{\log}$ (via a logspace reduction from $\mathrm{ASAGAP}_{\log}$, using a fresh all-true atom $s$ to express $\mathrm{AG}\,\alpha \equiv s \oplus \mathrm{EF}(s \oplus \alpha)$, with no syntactic constants required).
  - First, $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\}) \le_m^{\log} \mathrm{CTL}\text{-}\mathrm{MC}(T, \{\oplus\})$: trivial when $\mathrm{EF} \in T$, and when $T = \{\mathrm{AG}\}$, add a fresh atom $p_1$ satisfied at every state of $K$ and replace each $\mathrm{EF}(\psi)$ by $(p_1 \oplus \mathrm{AG}((p_1 \oplus \psi')))$ (linear-size, read-once, computable in deterministic logspace).
  - Second, $\mathrm{CTL}\text{-}\mathrm{MC}(T, \{\oplus\}) \le_m^{\log} \mathrm{CTL}\text{-}\mathrm{MC}(T, B)$: since $[B] \subseteq L$ and $[B \cup \{0, 1\}] = L$ contains $\oplus$ (which depends on two variables), at least one $f \in B$ has $|S_f| \ge 2$ (otherwise $[B \cup \{0, 1\}]$ contains only functions depending on at most one variable). Fix distinct $i_1, i_2 \in S_f$. Setting $x_j := 0$ for all $j \notin \{i_1, i_2\}$ yields a read-once expression $g(x, y) = x \oplus y \oplus c_f$ over $\{f, 0\}$. If $c_f = 0$, then $g(x, y) = x \oplus y$; if $c_f = 1$, then $g(g(x, y), 0) = (x \oplus y \oplus 1) \oplus 0 \oplus 1 = x \oplus y$, which is still read-once in $x$ and $y$ and uses only $f$ and $0$. Adding a fresh atom $p_0$ satisfied at no state of $K$ (so $p_0 \equiv 0$) and substituting this fixed constant-size read-once pattern for every $\oplus$ in $\varphi$ gives a deterministic logspace many-one reduction to $\mathrm{CTL}\text{-}\mathrm{MC}(T, B)$. (In particular, for $B = \{\oplus\}$ itself and any $B \ni \oplus$, this is the identity.) $\square$

**Remark 1 (Completing the Post's-lattice classification of $\mathrm{CTL}\text{-}\mathrm{MC}$).** In KMM15 (`arXiv:1504.04708v2`, Conclusion `conclusion.tex` L38–40), the only two unresolved pairs among all single-CTL-operator fragments were $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{ER}\}, \{\land\})$ (and dual $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{AU}\}, \{\lor\})$) and $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$ (and dual $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{AG}\}, \{\oplus\})$). Together with the companion classification of the other $7{,}165$ of the $7{,}168 = 2^{10} \times 7$ pairs $(T, [B \cup \{0, 1\}])$ in `targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/PROOF.md` (building on BMMSTV11, KMM15, and `targets/krebs-1504.04708-ctlmc-er-and/PROOF.md`), Corollary 4 resolves the final $3$ open pairs ($T \in \{\{\mathrm{EF}\}, \{\mathrm{AG}\}, \{\mathrm{EF}, \mathrm{AG}\}\}$, $C = L$), completing all $7{,}168 / 7{,}168$ pairs: $7$ propositional ($T = \emptyset$), $7{,}052$ $\mathrm{P}$-complete, $3$ $\mathrm{AC}^1$-complete, $50$ $\mathrm{LOGCFL}$-complete, and $56$ $\mathrm{NL}$-complete.

**Remark 2 (Modal logic $\mathbf{S4}$).** Since every finite reflexive-transitive $\mathbf{S4}$ Kripke frame is a total Kripke structure with $R^* = R$ on which $\Diamond$ coincides with $\mathrm{EF}$ and $\Box$ coincides with $\mathrm{AG}$, the identical upper bound places $\mathbf{S4}\text{-}\mathrm{MC}(T, B) \in \mathrm{AC}^1$ for every $T \subseteq \{\Diamond, \Box\}$ and finite $B$ with $[B] \subseteq L$. (We do not claim a $\le_m^{\log}$-hardness reduction for $\mathbf{S4}$ here, since computing $R^*$ of a general graph is $\mathrm{NL}$-complete.)

**Remark 3 (Verification status and non-claims).**
- This proof resolves formula model checking $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$ (where $\varphi$ is a formula/tree, as in KMM15 and BMMSTV11), **not** circuit/DAG-compressed CTL formulas.
- Extensions to $\mathrm{ECTL}$, $\mathrm{CTL}^+$, $\mathrm{ECTL}^+$, or $\mathrm{CTL}^\star$ are not addressed.
- This is an internal written proof; it has not undergone external peer review and is not formalized in Lean 4.
- [verify.py](verify.py) (pure stdlib `ast, sys`, exact integer/set arithmetic, zero floats, zero true-division `/`, deterministic) independently checks: (1) its own AST purity (`13,955` AST nodes); (2) Theorem 1 (and Subclaim $(\star)$ and Lemma 1) on `31,286` chains total — exhaustively across all $1$-state ($1$) and $2$-state ($9$) total Kripke frames for $k = 1\text{--}4$, all $3$-state ($343$) frames for $k = 1, 2$, plus $3{,}500$ deterministic pseudorandom instances ($500$ on $m = 3$, $k = 3\text{--}6$, and $3{,}000$ on $m = 4\text{--}9$, $k = 1\text{--}12$); (3) the token-level logspace $\mathrm{EF}$-tree parser, $\alpha_v$, heavy-light decomposition, SCC-constancy $(2)$, and Lemma 2 dyadic bucketing; (4) the exact dual-polarity ATM subroutines $\mathrm{EvalRoot}$, $\mathrm{Eval}(\cdot, \cdot, 1)$, $\mathrm{Eval}(\cdot, \cdot, 0)$ (independently, without shortcutting), $\mathrm{CheckSum}$, $\mathrm{Reach}$, and $\mathrm{NonReach}$ across `863` instances ($60$ structured edge cases including depth-$4$ balanced trees of size $t = 31$, length-$14$ chains, wide XORs, and mixed-bucket caterpillars; KMM15's $\varphi_1, \varphi_2, \varphi_3$; and $800$ pseudorandom instances) against an independent recursive-descent CTL evaluator, verifying exact complementarity and the exact mode-switch bounds $9 h(S) + 5$ and $9 h(t) + 10$ alternations on every branch (plus an exhaustive integer check of the recurrence over all $1 \le S \le 2{,}048$); (5) the explicit $\mathrm{AC}^1$ configuration-DAG circuit of Proposition 3 on $300$ deterministic acyclic ATM configuration graphs plus an explicit $8$-case $2$-state $\mathrm{EF}(p)$ DAG; (6) Corollary 4's $\mathrm{AG} \leftrightarrow \mathrm{EF}$ duality (`2,782` checks), all $16$ ternary affine Boolean functions (read-once $\oplus$ synthesis for all $8$ functions of essential arity $\ge 2$), and `100` end-to-end affine-basis translations with dummy arguments; and (7) KMM15's $\mathrm{ASAGAP}_{\log}$ hardness construction on `100` deterministic instances and the `7,168` Post's-lattice partition count.
