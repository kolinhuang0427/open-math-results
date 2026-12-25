# Refutation: $\mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}$ Does Not Weakly Preserve Inverse Limits of Surjective $\omega$-Cochains of Finite Sets

## Problem Statement

From Lutz Schröder and Dirk Pattinson, *"Strong Completeness of Coalgebraic Modal Logics"*, *STACS 2009*, *LIPIcs* **3**:673–684 (`doi:10.4230/LIPIcs.STACS.2009.1855`, `arXiv:0902.2072`, `CC-BY-ND 3.0`), Example 3.3 (*Conditional logic*, **System C** paragraph, VoR p. 681 / PDF p. 9; `schroder_new.tex:876–879`):

> **System C:** It is open whether the the [sic] functor $\mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}$ weakly preserves inverse limits of surjective $\omega$-cochains, and whether System C is strongly complete over conditional frames.

Recall the definitions from the paper:

- **Selection-function functor** (Expl. 1.5.2, VoR p. 676 / PDF p. 4): $\mathcal{S}(X) = \mathcal{P}(X) \to \mathcal{P}(X)$, with action on $g : X \to Y$ given by
  $$(\mathcal{S}g)(f)(B) = g[f(g^{-1}[B])].$$
- **System C subfunctor** (Expl. 1.9, VoR p. 678 / PDF p. 6; `schroder_new.tex:599–602`):
  $$\mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}(X) = \{f \in \mathcal{S}(X) \mid \forall A, B \subseteq X.\; f(A) \subseteq A \;\land\; (f(B) \subseteq A \implies f(A) \cap B \subseteq f(B))\}.$$
  *(Equivalence with the rank-1 axioms of Expl. 1.3.2 is proved in §1 below.)*
- **Weak preservation of inverse limits of surjective $\omega$-cochains of finite sets** (Def. 2.2, VoR p. 678 / PDF p. 6; `schroder_new.tex:639–658`): Given finite sets $(X_n)_{n \in \mathbb{N}}$ with surjective projections $p_n : X_{n+1} \to X_n$, let
  $$X = \varprojlim X_n = \{(x_n)_{n \in \mathbb{N}} \in \prod_{n \in \mathbb{N}} X_n \mid \forall n \in \mathbb{N}.\; p_n(x_{n+1}) = x_n\}$$
  with limit projections $\pi_n((x_i)) = x_n$. The functor $T$ weakly preserves inverse limits of surjective $\omega$-cochains of finite sets if for every such $(X_n, p_n)$ and every coherent family $(f_n)_{n \in \mathbb{N}} \in \prod_{n \in \mathbb{N}} T X_n$ (meaning $(Tp_n)(f_{n+1}) = f_n$ for all $n$), there exists $f \in TX$ such that $(T\pi_n)(f) = f_n$ for all $n$.

---

## Theorem (Refutation)

**$\mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}$ does NOT weakly preserve inverse limits of surjective $\omega$-cochains of finite sets** (and hence does not weakly preserve inverse limits of surjective $\omega$-cochains of arbitrary sets either).

More strongly, our counterexample family $(f_n)_{n \in \mathbb{N}}$ is induced at every finite stage by the strict linear order $0 < 1 < \dots < n$, so it satisfies **all** of:
- normality (`r ⇒ ⊤` and `r ⇒ (p → q) → ((r ⇒ p) → (r ⇒ q))`, built into $\mathcal{S}$),
- `(ID)` $a \Rightarrow a$,
- `(DIS)` $(a \Rightarrow c) \land (b \Rightarrow c) \to ((a \lor b) \Rightarrow c)$,
- `(CM)` $(a \Rightarrow c) \land (a \Rightarrow b) \to ((a \land b) \Rightarrow c)$,
- rational monotony `(RM)` $\neg(a \Rightarrow \neg b) \land (a \Rightarrow c) \to ((a \land b) \Rightarrow c)$,
- conditional excluded middle `(CEM)` $(a \Rightarrow b) \lor (a \Rightarrow \neg b)$ (i.e., $|f(A)| \le 1$),
- seriality: $\neg(\top \Rightarrow \bot)$ (i.e., $f(X) \neq \emptyset$, preserved by all maps $g$), and even strong seriality ($A \neq \emptyset \implies f(A) \neq \emptyset$, preserved by all surjective maps $g$ — hence forming a functor on $\mathbf{Set}_{\mathrm{surj}}$ and sufficient for surjective $\omega$-cochains and their limit projections $\pi_n$).

Therefore **every** subfunctor $\mathcal{F}$ (on $\mathbf{Set}$, or on $\mathbf{Set}_{\mathrm{surj}}$ when including strong seriality) with $\mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}, \mathrm{RM}, \mathrm{CEM}, \mathrm{ser}\}} \subseteq \mathcal{F} \subseteq \mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}$ fails to weakly preserve inverse limits of surjective $\omega$-cochains of finite sets. *(Note: `(RM)` and `(CEM)` are rank-1 axioms and thus define genuine subfunctors on $\mathbf{Set}$, since $(\mathcal{S}g)^{-1}[\llbracket \varphi \rrbracket_Y] = \llbracket \varphi \rrbracket_X$.)*

---

## 1. Verification of the Subfunctor Characterization and Closure

We first verify the characterization in Expl. 1.9 (`schroder_new.tex:599–602`) and functoriality (in case of any doubt). Under the predicate lifting $\llbracket \Rightarrow \rrbracket_X(A, B) = \{f \in \mathcal{S}(X) \mid f(A) \subseteq B\}$ (Expl. 1.7.2):

- `(ID)` holds for all $A \subseteq X$ iff $f(A) \subseteq A$ for all $A \subseteq X$.
- `(DIS)` holds for all $A, B, C \subseteq X$ iff $(f(A) \subseteq C \land f(B) \subseteq C \implies f(A \cup B) \subseteq C)$, iff (taking $C = f(A) \cup f(B)$) $f(A \cup B) \subseteq f(A) \cup f(B)$.
- `(CM)` holds for all $A, B, C \subseteq X$ iff $(f(A) \subseteq C \land f(A) \subseteq B \implies f(A \cap B) \subseteq C)$, iff (taking $C = f(A)$) $f(A) \subseteq B \implies f(A \cap B) \subseteq f(A)$.

**Claim.** For $f \in \mathcal{S}(X)$, the conjunction `(ID) ∧ (DIS) ∧ (CM)` holds iff
$$(\star)\qquad \forall A, B \subseteq X.\; f(A) \subseteq A \;\land\; \bigl(f(B) \subseteq A \implies f(A) \cap B \subseteq f(B)\bigr).$$

*Proof.*
- (`⇒`) Assume `(ID)`, `(DIS)`, `(CM)`, and suppose $f(B) \subseteq A$. By `(ID)`, $f(B) \subseteq B$, so $f(B) \subseteq A \cap B$. By `(CM)`, $f(A \cap B) \subseteq f(B)$. Writing $A = (A \cap B) \cup (A \setminus B)$, `(DIS)` gives $f(A) \subseteq f(A \cap B) \cup f(A \setminus B)$. Since $f(A \setminus B) \subseteq A \setminus B$ by `(ID)`, intersecting with $B$ yields $f(A) \cap B \subseteq f(A \cap B) \cap B \subseteq f(A \cap B) \subseteq f(B)$.
- (`⇐`) Assume $(\star)$. `(ID)` is immediate. For `(CM)`, suppose $f(A) \subseteq B$. By `(ID)`, $f(A) \subseteq A \cap B$. Applying $(\star)$ with $(A, B) \mapsto (A \cap B, A)$ gives $f(A \cap B) \cap A \subseteq f(A)$; since $f(A \cap B) \subseteq A \cap B \subseteq A$, we obtain $f(A \cap B) \subseteq f(A)$. For `(DIS)`, given $A, B \subseteq X$, we have $f(A) \subseteq A \subseteq A \cup B$ and $f(B) \subseteq B \subseteq A \cup B$, so $(\star)$ yields $f(A \cup B) \cap A \subseteq f(A)$ and $f(A \cup B) \cap B \subseteq f(B)$. Since $f(A \cup B) \subseteq A \cup B$, taking the union gives $f(A \cup B) \subseteq f(A) \cup f(B)$. $\square$

**Closure under $\mathcal{S}g$.** For any $g : X \to Y$ and $f \in \mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}(X)$:
- $(\mathcal{S}g)(f)(A) = g[f(g^{-1}[A])] \subseteq g[g^{-1}[A]] \subseteq A$.
- If $(\mathcal{S}g)(f)(B) = g[f(g^{-1}[B])] \subseteq A$, then $f(g^{-1}[B]) \subseteq g^{-1}[A]$, so by $(\star)$,
  $$f(g^{-1}[A]) \cap g^{-1}[B] \subseteq f(g^{-1}[B]).$$
  Applying $g[-]$ and using $g[Z \cap g^{-1}[B]] = g[Z] \cap B$ gives $(\mathcal{S}g)(f)(A) \cap B \subseteq (\mathcal{S}g)(f)(B)$. $\square$

---

## 2. Explicit Counterexample

### 2.1. The surjective $\omega$-cochain of finite sets

For each $n \in \mathbb{N} = \{0, 1, 2, \dots\}$, define the finite set
$$X_n = \{0, 1, \dots, n\} \qquad (|X_n| = n + 1 \ge 1)$$
and the projection map $p_n : X_{n+1} \to X_n$ by
$$p_n(i) = \begin{cases} i & \text{if } 0 \le i \le n, \\ n & \text{if } i = n + 1. \end{cases}$$
Every $p_n$ is surjective because $p_n(i) = i$ for every $i \in X_n$.

### 2.2. Identification of the inverse limit

Let $X = \varprojlim X_n$ with limit projections $\pi_n : X \to X_n$. Define $\iota : \mathbb{N} \cup \{\omega\} \to X$ by
$$\iota(k) = (\min(k, n))_{n \in \mathbb{N}} \quad (k \in \mathbb{N}), \qquad \iota(\omega) = (n)_{n \in \mathbb{N}}.$$

- **Well-definedness:** For $k \in \mathbb{N}$ and any $n \in \mathbb{N}$: if $k \le n$ then $p_n(\min(k, n+1)) = p_n(k) = k = \min(k, n)$; if $k \ge n+1$ then $p_n(\min(k, n+1)) = p_n(n+1) = n = \min(k, n)$. For $\omega$: $p_n(n+1) = n$.
- **Injectivity:** For $k < \ell$ in $\mathbb{N}$, $\pi_\ell(\iota(k)) = k \neq \ell = \pi_\ell(\iota(\ell))$. For $k \in \mathbb{N}$, $\pi_{k+1}(\iota(k)) = k \neq k+1 = \pi_{k+1}(\iota(\omega))$.
- **Surjectivity:** Let $(x_n)_{n \in \mathbb{N}} \in X$. If $x_n = n$ for all $n$, then $(x_n) = \iota(\omega)$. Otherwise let $m = \min\{n \in \mathbb{N} \mid x_n < n\}$. Since $x_0 \in \{0\}$, we have $m \ge 1$ and $x_{m-1} = m - 1$. Then $p_{m-1}(x_m) = x_{m-1} = m - 1$ forces $x_m \in \{m - 1, m\}$, and since $x_m < m$ we get $x_m = m - 1$. For every $n \ge m$, by induction assume $x_n = m - 1$: since $m - 1 < n$, the unique element of $p_n^{-1}[\{m - 1\}]$ is $m - 1$, so $x_{n+1} = m - 1$. Hence $(x_n) = \iota(m - 1)$.

Thus $\iota$ is a bijection with $\pi_n(\iota(k)) = \min(k, n)$ and $\pi_n(\iota(\omega)) = n$. In particular, we have the exact preimages:
$$\pi_1^{-1}[\{0\}] = \{\iota(0)\}, \qquad \pi_{k+2}^{-1}[\{k, k+1\}] = \{\iota(k), \iota(k+1)\} \quad (\forall k \in \mathbb{N}).$$
*(Verification: $\min(j, 1) = 0 \iff j = 0$; and $\min(j, k+2) \in \{k, k+1\} \iff j \in \{k, k+1\}$, because $j < k$ gives $\min(j, k+2) = j < k$ while $j \ge k+2$ and $j = \omega$ give $\min(j, k+2) = k+2$.)*

### 2.3. The coherent family $(f_n)_{n \in \mathbb{N}}$

For each $n \in \mathbb{N}$, define $f_n : \mathcal{P}(X_n) \to \mathcal{P}(X_n)$ by
$$f_n(S) = \begin{cases} \emptyset & \text{if } S = \emptyset, \\ \{\max(S)\} & \text{if } S \neq \emptyset. \end{cases}$$

- **Membership $f_n \in \mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}(X_n)$:**
  - `(ID)`: If $S = \emptyset$ then $\emptyset \subseteq \emptyset$; if $S \neq \emptyset$ then $\max(S) \in S$.
  - `CM condition` in $(\star)$: Let $A, B \subseteq X_n$ with $f_n(B) \subseteq A$.
    - If $B = \emptyset$, then $f_n(A) \cap B = \emptyset \subseteq f_n(B)$.
    - If $B \neq \emptyset$, let $m = \max(B)$. Since $f_n(B) = \{m\} \subseteq A$, we have $m \in A$, so $A \neq \emptyset$ and $M := \max(A) \ge m$. If $M \notin B$, then $f_n(A) \cap B = \emptyset \subseteq f_n(B)$. If $M \in B$, then $M \le \max(B) = m \le M$, so $M = m$, and hence $f_n(A) \cap B = \{m\} = f_n(B)$.
  - **Stronger axioms satisfied by $f_n$:**
    - `(RM)`: If $f_n(A) \cap B \neq \emptyset$, then $A \neq \emptyset$ and $\max(A) \in B$, so $\max(A \cap B) = \max(A)$ and $f_n(A \cap B) = f_n(A)$.
    - `(CEM)`: $|f_n(S)| \le 1$ for every $S \subseteq X_n$, so either $f_n(S) \subseteq B$ or $f_n(S) \subseteq X_n \setminus B$.
    - Seriality: $S \neq \emptyset \implies |f_n(S)| = 1 \implies f_n(S) \neq \emptyset$ (in particular $f_n(X_n) = \{n\} \neq \emptyset$).

- **Coherence $(\mathcal{S}p_n)(f_{n+1}) = f_n$:** Let $n \in \mathbb{N}$ and $S \subseteq X_n$. We must show $p_n[f_{n+1}(p_n^{-1}[S])] = f_n(S)$.
  - If $S = \emptyset$, then $p_n^{-1}[\emptyset] = \emptyset$, so $p_n[f_{n+1}(\emptyset)] = \emptyset = f_n(\emptyset)$.
  - If $S \neq \emptyset$, let $m = \max(S) \in X_n$.
    - Case $m = n$: Then $n \in S$, so $n + 1 \in p_n^{-1}[S] \subseteq \{0, \dots, n+1\}$, hence $\max(p_n^{-1}[S]) = n + 1$. Thus $p_n[f_{n+1}(p_n^{-1}[S])] = \{p_n(n+1)\} = \{n\} = f_n(S)$.
    - Case $m < n$: Then $n \notin S$, so $p_n^{-1}[S] = S$ (since $p_n(n+1) = n \notin S$ and $p_n(i) = i$ for $i \le n$), hence $\max(p_n^{-1}[S]) = m$. Thus $p_n[f_{n+1}(p_n^{-1}[S])] = \{p_n(m)\} = \{m\} = f_n(S)$.

Hence $(f_n)_{n \in \mathbb{N}} \in \varprojlim \mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}(X_n)$.

### 2.4. Proof that no lift $f \in \mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}(X)$ exists

Suppose for contradiction that there exists $f \in \mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}(X)$ such that $(\mathcal{S}\pi_n)(f) = f_n$ for all $n \in \mathbb{N}$, i.e.,
$$\pi_n[f(\pi_n^{-1}[S])] = f_n(S) \qquad (\forall n \in \mathbb{N},\; \forall S \subseteq X_n).$$

1. **Forced value on $\{\iota(0)\}$:** Taking $n = 1$ and $S = \{0\}$, since $\pi_1^{-1}[\{0\}] = \{\iota(0)\}$, we get
   $$\pi_1[f(\{\iota(0)\})] = f_1(\{0\}) = \{0\}.$$
   In particular $f(\{\iota(0)\}) \neq \emptyset$. By `(ID)`, $f(\{\iota(0)\}) \subseteq \{\iota(0)\}$, so
   $$f(\{\iota(0)\}) = \{\iota(0)\}.$$

2. **Forced value on $\{\iota(k), \iota(k+1)\}$:** For every $k \in \mathbb{N}$, taking $n = k + 2$ and $S = \{k, k+1\}$, since $\pi_{k+2}^{-1}[\{k, k+1\}] = \{\iota(k), \iota(k+1)\}$, we get
   $$\pi_{k+2}[f(\{\iota(k), \iota(k+1)\})] = f_{k+2}(\{k, k+1\}) = \{k + 1\}.$$
   By `(ID)`, $f(\{\iota(k), \iota(k+1)\}) \subseteq \{\iota(k), \iota(k+1)\}$. Since $\pi_{k+2}(\iota(k)) = k \neq k + 1$, we have $\iota(k) \notin f(\{\iota(k), \iota(k+1)\})$, and since the image is non-empty,
   $$f(\{\iota(k), \iota(k+1)\}) = \{\iota(k + 1)\}.$$

3. **Forced emptiness on $N := \{\iota(k) \mid k \in \mathbb{N}\} = X \setminus \{\iota(\omega)\}$:** Let $k \in \mathbb{N}$. We have $f(\{\iota(k), \iota(k+1)\}) = \{\iota(k+1)\} \subseteq N$. Applying $(\star)$ with $A = N$ and $B = \{\iota(k), \iota(k+1)\}$ gives
   $$f(N) \cap \{\iota(k), \iota(k+1)\} \subseteq f(\{\iota(k), \iota(k+1)\}) = \{\iota(k + 1)\}.$$
   Hence $\iota(k) \notin f(N)$. Because $k \in \mathbb{N}$ was arbitrary and $f(N) \subseteq N$ by `(ID)`, it follows that
   $$f(N) = \emptyset.$$

4. **Contradiction:** Since $f(N) = \emptyset \subseteq \{\iota(0)\}$, applying $(\star)$ with $A = \{\iota(0)\}$ and $B = N$ gives
   $$f(\{\iota(0)\}) \cap N \subseteq f(N) = \emptyset.$$
   However, by Step 1, $f(\{\iota(0)\}) = \{\iota(0)\} \subseteq N$, so $\{\iota(0)\} \subseteq \emptyset$, a contradiction. $\blacksquare$

*(Remark on general vs. full conditional frames: Every non-empty clopen subset $C = \pi_n^{-1}[S]$ of $X \cong \mathbb{N} \cup \{\omega\}$ is compact and therefore attains a maximum under $0 < 1 < \dots < \omega$, so $f_{\mathrm{clopen}}(C) := \{\max(C)\}$ defines a coherent selection function on the algebra of clopen subsets — i.e., a general conditional frame in Segerberg's sense. The obstruction arises precisely on the non-compact open set $N = \mathbb{N} = X \setminus \{\omega\}$, which belongs to $\mathcal{P}(X)$ but is not clopen.)*

---

## 3. Non-Claims / Remaining Open Question

- We do **not** resolve the second clause of Example 3.3 (*"whether System C is strongly complete over conditional frames"*): the failure of $\mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}$ to weakly preserve inverse limits of surjective $\omega$-cochains of finite sets rules out applying Theorem 2.5 directly to $\mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}$, without by itself deciding whether System C is strongly complete over conditional frames by another construction (or non-compact over conditional frames).
- We do **not** assume any extra hypothesis beyond the exact definitions in Expl. 1.3.2, Expl. 1.5.2, Expl. 1.7.2, Expl. 1.9, and Def. 2.2 of *STACS 2009* / `arXiv:0902.2072`.
