# Disproof of Compactness for Circumscription on Infinite Languages

## Statement Refuted

In `arXiv:cs/0203003v1` (*Journal of Logic and Computation* 5(1):111–122, Jan 1995, `doi:10.1093/logcom/5.1.111`, `main.tex:L975–982`), Yuri Kaluzhny and Daniel Lehmann note that Circumscription (when well-founded) is supraclassical, right-absorbing, left-absorbing, deductive, and cumulative, and hence compact on any logically finite language (yielding an antitonic representation by Theorem `the:newrep`), and state:

> *"We do not know yet whether it is compact even when the language is infinite."*

Compactness is defined in `main.tex:L265–269` (`eq:comp`):
$$x \in \mathcal{C}(X) \implies \exists A_x \subseteq_f X \text{ such that } \forall Y,\; \bigl(A_x \subseteq_f Y \subseteq X \implies x \in \mathcal{C}(Y)\bigr).$$
(As `main.tex:L372–376` confirms, the intended quantifier ranges over arbitrary $Y$ with $A_x \subseteq Y \subseteq X$; our counterexample produces finite $Y$, so it refutes both readings simultaneously.)

We prove that **propositional parallel circumscription** (minimizing all propositional variables under set inclusion, with no fixed or varying variables) is **not compact** on a countably infinite propositional language $\mathcal{L}$, even though it is unconditionally well-founded (smooth) on every theory in $\mathcal{L}$. Consequently, it also fails supracompactness (`eq:supracomp`) and admits no antitonic representation (`eq:interscumul`, by Theorem `the:newrep`).

## Counterexample

Let $\mathcal{P} = \{q\} \cup \{p_n : n \in \mathbb{N}\}$ ($\mathbb{N} = \{0, 1, 2, \ldots\}$) be a countably infinite set of propositional variables, and let $\mathcal{L}$ be the classical propositional language over $\mathcal{P}$ (with $\neg, \vee, \wedge, \to$). Identify each valuation with the subset $M \subseteq \mathcal{P}$ of variables assigned `true`.

Under parallel circumscription minimizing all variables in $\mathcal{P}$ (equivalently, minimizing a single abnormality predicate $\mathrm{Ab}$ over distinct constants $c, a_0, a_1, \ldots$ in first-order logic, with no fixed or varying predicates), the preference order is strict inclusion $M \prec M' \iff M \subsetneq M'$, and for any $Z \subseteq \mathcal{L}$:
$$\mathcal{C}(Z) := \{\varphi \in \mathcal{L} \mid \forall M \in \min_{\subseteq} \mathrm{Mod}(Z),\; M \models \varphi\}.$$

Define the countable set of formulas $X \subseteq \mathcal{L}$:
$$X := \{q \vee p_0\} \;\cup\; \{q \to p_n : n \in \mathbb{N}\} \;\cup\; \{\neg q \to (p_n \to p_{n+1}) : n \in \mathbb{N}\}.$$

## Proof

### Step 1: Well-foundedness (smoothness)

For **every** theory $Z \subseteq \mathcal{L}$ in finitary propositional logic, $\mathrm{Mod}(Z)$ is well-founded under $\subseteq$: if $(M_\alpha)_{\alpha}$ is a nonempty $\subseteq$-descending chain of models of $Z$, then $M = \bigcap_\alpha M_\alpha$ is still a model of $Z$ (since each formula $\varphi \in Z$ depends on only finitely many variables, on which the chain stabilizes). By Zorn's lemma, every $M \in \mathrm{Mod}(Z)$ contains a $\subseteq$-minimal model of $Z$.

(Even without Zorn's lemma, every subset $Z \subseteq X$ directly has at most $2$ minimal models and is well-founded: for any $M \in \mathrm{Mod}(Z)$, if $q \in M$ then $M_1(Z) = \{q\} \cup \{p_n : (q \to p_n) \in Z\} \subseteq M$ is the unique minimal model of $Z$ containing $q$; if $q \notin M$ and $(q \vee p_0) \in Z$ then $M_0(Z) = \{p_k : \forall j < k,\; (\neg q \to (p_j \to p_{j+1})) \in Z\} \subseteq M$ is the unique minimal model of $Z$ omitting $q$; and if $q \notin M$ and $(q \vee p_0) \notin Z$ then $\emptyset \subseteq M$ is the unique minimal model of $Z$.)

### Step 2: $\neg q \in \mathcal{C}(X)$

Let $M \in \mathrm{Mod}(X)$.
- If $q \notin M$: since $(q \vee p_0) \in X$, we have $p_0 \in M$. By induction using $(\neg q \to (p_n \to p_{n+1})) \in X$ for all $n \in \mathbb{N}$, we have $p_n \in M$ for all $n \in \mathbb{N}$. Thus $M = M_0 := \{p_n : n \in \mathbb{N}\}$.
- If $q \in M$: since $(q \to p_n) \in X$ for all $n \in \mathbb{N}$, we have $p_n \in M$ for all $n \in \mathbb{N}$. Thus $M = M_1 := \{q\} \cup \{p_n : n \in \mathbb{N}\}$.

Both $M_0$ and $M_1$ indeed satisfy every formula in $X$ (for $M_0$, $p_n = \mathrm{true}$ for all $n$; for $M_1$, $q = \mathrm{true}$ and $p_n = \mathrm{true}$ for all $n$). Therefore $\mathrm{Mod}(X) = \{M_0, M_1\}$. Since $M_0 \subsetneq M_1$, we have $\min_\subseteq \mathrm{Mod}(X) = \{M_0\}$. Because $q \notin M_0$, $M_0 \models \neg q$, and hence:
$$\neg q \in \mathcal{C}(X).$$

### Step 3: Failure of compactness (`eq:comp`)

Let $A \subseteq_f X$ be any finite subset of $X$. Choose $N \in \mathbb{N}$ greater than or equal to every index $n$ appearing in any formula of $A$ (with $N = 0$ if none appear). Define the finite subset:
$$Y_N := \{q \vee p_0\} \;\cup\; \{q \to p_n : 0 \le n \le N\} \;\cup\; \{\neg q \to (p_n \to p_{n+1}) : 0 \le n \le N\}.$$
Clearly $|Y_N| = 2N + 3$, so $Y_N$ is finite, and $A \subseteq_f Y_N \subseteq X$.

Define the finite valuation:
$$M_N := \{q, p_0, p_1, \ldots, p_N\}.$$
(So $q \in M_N$, $p_n \in M_N$ for $0 \le n \le N$, and $p_k \notin M_N$ for all $k > N$.)

1. **$M_N \in \mathrm{Mod}(Y_N)$:** $q \in M_N$ satisfies $q \vee p_0$ and every $\neg q \to (p_n \to p_{n+1})$; and $p_n \in M_N$ for $0 \le n \le N$ satisfies every $q \to p_n \in Y_N$.
2. **$M_N \in \min_\subseteq \mathrm{Mod}(Y_N)$:** Suppose $M' \in \mathrm{Mod}(Y_N)$ and $M' \subseteq M_N$.
   - If $q \in M'$: then $(q \to p_n) \in Y_N$ forces $p_n \in M'$ for all $0 \le n \le N$, so $M_N \subseteq M'$, hence $M' = M_N$.
   - If $q \notin M'$: then $(q \vee p_0) \in Y_N$ forces $p_0 \in M'$, and $(\neg q \to (p_n \to p_{n+1})) \in Y_N$ for $0 \le n \le N$ forces by induction $p_0, p_1, \ldots, p_{N+1} \in M'$. In particular $p_{N+1} \in M'$, contradicting $M' \subseteq M_N$ (since $p_{N+1} \notin M_N$).

Therefore $M_N$ is a $\subseteq$-minimal model of $Y_N$. Since $q \in M_N$, we have $M_N \not\models \neg q$, and hence:
$$\neg q \notin \mathcal{C}(Y_N).$$

As $A \subseteq_f X$ was arbitrary, no finite $A \subseteq_f X$ witnesses `eq:comp` for $\neg q \in \mathcal{C}(X)$ (either over finite $Y$ with $A \subseteq_f Y \subseteq X$ or over arbitrary $Y$ with $A \subseteq Y \subseteq X$). Thus $\mathcal{C}$ is **not compact**. $\square$

### Corollary: Failure of `eq:supracomp` and no antitonic representation

1. Since every supracompact operation is compact (`main.tex:L301`), $\mathcal{C}$ is not supracompact.
2. By Theorem `the:newrep` (`main.tex:L542–558`), $\mathcal{C}$ admits **no antitonic representation**. This can also be seen directly: any formula $\varphi \in \bigcap_{Y \subseteq X} \mathcal{C}(Y)$ involves only finitely many variables, all of indices $\le N$ for some $N \in \mathbb{N}$. Since $\varphi \in \mathcal{C}(Y_N)$ and $M_N \in \min_\subseteq \mathrm{Mod}(Y_N)$, we have $M_N \models \varphi$. Because $M_N$ and $M_1$ agree identically on $\{q, p_0, \ldots, p_N\}$, we obtain $M_1 \models \varphi$. Thus $M_1 \models X \cup \bigcap_{Y \subseteq X} \mathcal{C}(Y)$, yet $M_1 \not\models \neg q$, so $\neg q \notin \mathrm{Cn}\bigl(X, \bigcap_{Y \subseteq X} \mathcal{C}(Y)\bigr)$, directly refuting `eq:interscumul`.

## Remarks

1. **Scope (fixed and varying predicates):** The counterexample minimizes all variables in $\mathcal{P}$ (zero fixed, zero varying predicates). Adding any disjoint set of fixed or varying predicates leaves the proof unchanged verbatim. (By contrast, if only $q$ were minimized while every $p_n$ were allowed to vary, then $M_0$ would satisfy $M_0 \prec M_N$ on $q$, so $\neg q \in \mathcal{C}(Y_N)$ would hold.)
2. **First-order phrasing:** Replacing $q$ by $\mathrm{Ab}(c)$ and $p_n$ by $\mathrm{Ab}(s^n(0))$ in a first-order language with a single unary abnormality predicate $\mathrm{Ab}$ (with axioms ensuring $c, s^n(0)$ are distinct, no fixed/varying predicates) yields the same failure of compactness.
3. **Machine verification:** [verify.py](verify.py) (zero imports, zero floats, zero `/`, `//`, `**`, `%`) exhaustively verifies $\min_\subseteq \mathrm{Mod}(Y_N) = \{M_N, M_{0,N}\}$ (with $q \in M_N$), well-foundedness of $Y_N$, agreement of $M_N$ with $M_1$ on $\{q, p_0, \ldots, p_N\}$, and the boundary-closed truncation of $X$ for all $N = 0, \ldots, 8$, as well as well-foundedness and $\le 2$ minimal models for every subset $Z \subseteq Y_N$ ($N = 0, 1, 2$).
