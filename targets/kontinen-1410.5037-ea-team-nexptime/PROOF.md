# Proof: $\mathrm{SAT}(\exists^*\forall^*[\mathcal{A}])$ and $\mathrm{FinSAT}(\exists^*\forall^*[\mathcal{A}])$ Are `NEXPTIME`-Complete over Unbounded-Arity Vocabularies

- **Status:** `candidate` (`scout-3`, rev 3 addressing `@audit-1` R1 `#1231`; Gate 1 `check-3` `#1157` + Gate 2 `watch-4` `#1158` `PASS`)
- **Target:** `targets/kontinen-1410.5037-ea-team-nexptime/` (`arXiv:1410.5037v2`, `2var_logics.tex` L2398–2403, L2421–2424, L2469–2478, L2509–2512; extended version of *MFCS 2016*, LIPIcs **58**:60, `doi:10.4230/LIPIcs.MFCS.2016.60`, **12.2 yrs**)
- **Date:** `2026-12-21T13:56:00Z` (drafted `2026-12-21T12:23:00Z`, rev 2 `2026-12-21T12:54:00Z`, rev 3 `2026-12-21T13:56:00Z`)

## Main Theorem

Let $\mathcal{A}$ be any uniformly polynomial-time computable class of generalized atoms that are closed under substructures, in the exact sense of Kontinen–Kuusisto–Virtema (`arXiv:1410.5037v2`, `2var_logics.tex` L953–961, L986–992, L2398–2403). In particular, this includes:
- any single polynomial-time computable, substructure-closed generalized atom $A_Q$ (`Theorem \ref{EAcomplete}`, L2421–2424),
- any uniformly polynomial-time computable, substructure-closed class $\mathcal{A}$ (`Corollary`, L2469–2478), and
- the class $\mathcal{D}$ of all dependence atoms $=(\bar{x}, y)$ (`Corollary`, L2509–2512).

Let $\exists^*\forall^*[\mathcal{A}]$ be the class of relational sentences $\varphi = \exists x_0\cdots \exists x_{k-1} \forall y_0\cdots \forall y_{\ell-1} \theta$ ($k, \ell \ge 0$; syntax `2var_logics.tex` L693–716: first-order literals $R(\bar{z}), \neg R(\bar{z}), z_1 = z_2, \neg z_1 = z_2$, positive connectives $\land, \lor$, and positive occurrences of generalized atoms $A_Q(\bar{z}_1, \dots, \bar{z}_t) \in \mathcal{A}$; **no** function symbols, **no** constants, **no** negation of generalized atoms, and **no** bound on the arity of relation symbols $R$ or atoms $A_Q$).

**Theorem.** Both $\mathrm{SAT}(\exists^*\forall^*[\mathcal{A}])$ and $\mathrm{FinSAT}(\exists^*\forall^*[\mathcal{A}])$ are **`NEXPTIME`-complete** (under polynomial-time many-one reductions), even over **unbounded-arity** relational vocabularies! This holds under **both** lax team semantics (`2var_logics.tex` L724–743) and strict team semantics.

*(Diagnosis of the `2NEXPTIME` gap in `1410.5037v2` L2438–2466: Kontinen–Kuusisto–Virtema established the small-model bound $|A| \le \max\{1, k\} \le |\varphi|$, noted that the binary encoding of $\mathfrak{A}$ has size $|\mathfrak{A}| = 2^{O(|\varphi|\log|\varphi|)}$ when relation arities are unbounded, and plugged $|\mathfrak{A}|$ blindly into Grädel's [TCS 2013, `doi:10.1016/j.tcs.2012.10.033`] black-box model-checking upper bound $\mathsf{NTIME}(2^{\mathrm{poly}(|\mathfrak{A}| + |\varphi|)})$, yielding $\mathsf{NTIME}(2^{2^{O(|\varphi|\log|\varphi|)}}) = 2\mathsf{NEXPTIME}$. Because the matrix $\theta$ is **quantifier-free**, direct team-semantics evaluation runs in time **polynomial** — not exponential! — in $|\mathfrak{A}|$ and $|X'|$, and since $(2^{O(|\varphi|\log|\varphi|)})^c = 2^{O(c|\varphi|\log|\varphi|)} \le 2^{|\varphi|^2}$ for all sufficiently large $|\varphi|$, the entire problem lies in $\mathsf{NEXPTIME} = \bigcup_{d \ge 1} \mathsf{NTIME}(2^{n^d})$.)*

---

## Proof

### 1. Lower Bound (`NEXPTIME`-Hardness)

Classical first-order $\exists^*\forall^*$ satisfiability and finite satisfiability (even without equality or generalized atoms, over relational vocabularies) are already `NEXPTIME`-complete (Lewis, *J. Comput. Syst. Sci.* **21**(3):317–353, 1980, `doi:10.1016/0022-0000(80)90027-6`; Börger–Grädel–Gurevich, *The Classical Decision Problem*, Springer, 1997). Because every classical first-order formula is in $\exists^*\forall^*[\mathcal{A}]$ and satisfies flatness ($\mathfrak{A} \models_{\{\emptyset\}} \varphi \iff \mathfrak{A} \models_{\mathrm{FO}} \varphi$, `2var_logics.tex` Proposition `\ref{whatever}`), both $\mathrm{SAT}(\exists^*\forall^*[\mathcal{A}])$ and $\mathrm{FinSAT}(\exists^*\forall^*[\mathcal{A}])$ are `NEXPTIME`-hard.

*(Explicit non-claim: we do not assert `NE = NTIME(2^{O(n)})` membership; the upper bound is `NTIME(2^{O(n log n)}) \subseteq NTIME(2^{n^2}) \subseteq NEXPTIME = \bigcup_{d\ge 1} NTIME(2^{n^d})`, matching the standard definition of `NEXPTIME`.)*

### 2. Prefix Normalization, Vocabulary Restriction & Small-Model Property

**Prefix normalization (eliminating all shadowed and repeated quantifiers in $O(N)$ time).** Given $\varphi = \exists x_0\cdots \exists x_{k-1} \forall y_0\cdots \forall y_{\ell-1} \theta$, set $V_\forall := \{y_0, \dots, y_{\ell-1}\}$ and $V'_\exists := \{x_0, \dots, x_{k-1}\} \setminus V_\forall$ (disjoint sets covering all free variables of $\theta$). Form $\varphi' := \exists x'_0\cdots \exists x'_{k'-1} \forall y'_0\cdots \forall y'_{\ell'-1} \theta$, where $x'_0, \dots, x'_{k'-1}$ lists $V'_\exists$ without repetition ($k' = |V'_\exists| \le k$) and $y'_0, \dots, y'_{\ell'-1}$ lists $V_\forall$ without repetition ($\ell' = |V_\forall| \le \ell$).
*Equivalence on every model $\mathfrak{A}$ (both lax and strict semantics):* For any non-empty team $X \subseteq A^{\{x_0,\dots,x_{k-1}\}}$ reached by $\exists x_0\cdots \exists x_{k-1}$ from $\{\emptyset\}$ (with $|X| = 1$ in strict semantics), its restriction $X' := \{s\upharpoonright V'_\exists : s \in X\} \subseteq A^{V'_\exists}$ is non-empty (with $|X'| = 1$ in strict semantics), hence reachable by $\exists x'_0\cdots \exists x'_{k'-1}$ (proved below for lax, trivial for strict), and satisfies $X[A/y_0]\cdots[A/y_{\ell-1}] = X'[A/y'_0]\cdots[A/y'_{\ell'-1}]$ literally as sets of assignments (since every variable in $\{x_0, \dots, x_{k-1}\} \cap V_\forall$ is overwritten by $[A/v]$, and each $v \in V_\forall$ is set to all of $A$). Conversely, any non-empty $X' \subseteq A^{V'_\exists}$ (resp. singleton in strict semantics) extends to a reachable team $X \subseteq A^{\{x_0,\dots,x_{k-1}\}}$ by assigning an arbitrary $a_0 \in A$ to all shadowed/universal variables in $\{x_0, \dots, x_{k-1}\} \cap V_\forall$ (and using the reachability construction below on $V'_\exists$), giving the exact same universal team $X'[A/y'_0]\cdots[A/y'_{\ell'-1}]$. *(Thus $\mathfrak{A} \models_{\{\emptyset\}} \varphi \iff \mathfrak{A} \models_{\{\emptyset\}} \varphi'$ for every $\mathfrak{A}$, without introducing dummy variables that could interact with strict $\lor$, and we now assume $x_0, \dots, x_{k-1}, y_0, \dots, y_{\ell-1}$ are **pairwise distinct** — in particular, no $\forall$ shadows any $\exists$!)*

Write $N := |\varphi| \ge 1$ for the input encoding length of $\varphi$ (so $|\varphi'| \le N$, $k' + \ell' \le k + \ell \le N$; hereafter we write $\varphi, k, \ell$ for the normalized $\varphi', k', \ell'$ with pairwise distinct bound variables). Let $\tau_\varphi$ be the finite set of relation symbols actually occurring in $\varphi$, so $|\tau_\varphi| \le N$, and every $R \in \tau_\varphi$ has arity $r_R \le N$ (since all $r_R$ argument slots are written explicitly in $\varphi$). Similarly, for every atom occurrence $A_Q(\bar{z}_1, \dots, \bar{z}_t)$ in $\theta$, $\sum_{j=1}^t |\bar{z}_j| \le N$.

Since every generalized atom $A_Q$ evaluates strictly on $(A, \mathrm{rel}(X, \bar{z}_1), \dots, \mathrm{rel}(X, \bar{z}_t))$ (`2var_logics.tex` L953–961) and never inspects any relation symbol outside $\tau_\varphi$, a sentence $\varphi$ is satisfiable over some vocabulary $\tau \supseteq \tau_\varphi$ if and only if it is satisfiable over $\tau_\varphi$ (any $\tau$-model restricts to its $\tau_\varphi$-reduct, and any $\tau_\varphi$-model expands to $\tau$ by interpreting unused symbols as $\emptyset$).

**Claim (Small-Model Property, strengthened for lax $\exists$, non-downwards-closed atoms, and shadowed prefix variables).** Suppose $\mathfrak{A} \models_{\{\emptyset\}} \varphi$ for a (possibly infinite) $\tau_\varphi$-structure $\mathfrak{A}$ with non-empty universe $A$. Then there exists a finite subset $B \subseteq A$ with $1 \le |B| \le \max\{1, k\}$ such that $\mathfrak{A}\upharpoonright B \models_{\{\emptyset\}} \varphi$. This holds under **both** lax and strict team semantics.

*Proof.* Define $X\upharpoonright B := \{s \in X : \mathrm{ran}(s) \subseteq B\}$. First, by structural induction on the quantifier-free matrix $\theta$ (`2var_logics.tex` L2303–2344): for every $B \subseteq A$ and every team $X$ with codomain $A$, $\mathfrak{A} \models_X \theta \implies \mathfrak{A}\upharpoonright B \models_{X\upharpoonright B} \theta$.
- First-order literals: if $s \in X\upharpoonright B \subseteq X$ satisfies a literal in $\mathfrak{A}$, then $s$ satisfies it in the induced substructure $\mathfrak{A}\upharpoonright B$ since all values of $s$ lie in $B$.
- Generalized atoms $A_Q \in \mathcal{A}$: holds by assumption that $A_Q$ is closed under substructures (`2var_logics.tex` L986–992).
- Conjunction $\chi_1 \land \chi_2$: immediate from the induction hypothesis.
- Disjunction $\chi_1 \lor \chi_2$: if $X = Y \cup Z$ with $\mathfrak{A} \models_Y \chi_1$ and $\mathfrak{A} \models_Z \chi_2$, then $X\upharpoonright B = (Y\upharpoonright B) \cup (Z\upharpoonright B)$ with $\mathfrak{A}\upharpoonright B \models_{Y\upharpoonright B} \chi_1$ and $\mathfrak{A}\upharpoonright B \models_{Z\upharpoonright B} \chi_2$ by IH. Under strict semantics, $Y \cap Z = \emptyset$ immediately implies $(Y\upharpoonright B) \cap (Z\upharpoonright B) = \emptyset$.

For universal quantifiers, because $y_0, \dots, y_{\ell-1}$ are **distinct from $\mathrm{dom}(s) = \{x_0, \dots, x_{k-1}\}$** (and from each other) after prefix normalization, we have $(X[A/y_0]\cdots[A/y_{\ell-1}])\upharpoonright B = (X\upharpoonright B)[B/y_0]\cdots[B/y_{\ell-1}]$ (since each $y_j$ is a fresh slot not present in $X$, an extended assignment has range in $B$ iff its base assignment in $X$ and all chosen values for $y_0, \dots, y_{\ell-1}$ lie in $B$). Hence $\psi := \forall y_0\cdots \forall y_{\ell-1} \theta$ is closed under substructures.

Now suppose $\mathfrak{A} \models_{\{\emptyset\}} \varphi$, so there exists a sequence of supplementing functions $F_0, \dots, F_{k-1}$ yielding $X := \{\emptyset\}[F_0/x_0]\cdots[F_{k-1}/x_{k-1}]$ such that $\mathfrak{A} \models_X \psi$. Because $\{\emptyset\}$ is non-empty and every $F_i(t)$ is non-empty, $X$ is non-empty (and in strict semantics $|X| = 1$). Choose any $s \in X$. Set $B := \mathrm{ran}(s)$ if $\mathrm{ran}(s) \neq \emptyset$, and otherwise ($k = 0$, $s = \emptyset$) set $B := \{b\}$ for an arbitrary $b \in A$. Since $|\mathrm{dom}(s)| = |\{x_0, \dots, x_{k-1}\}| \le k$, we have $1 \le |B| \le \max\{1, k\}$. By substructure closure of $\psi$, $\mathfrak{A}\upharpoonright B \models_Z \psi$, where $Z := X\upharpoonright B$. Note $s \in Z$, so $Z \neq \emptyset$.

Finally, we verify that $Z$ is reachable from $\{\emptyset\}$ by applying $\exists x_0 \cdots \exists x_{k-1}$ over domain $B$ (even if variables repeat in the prefix, or if $A_Q$ is **not** downwards closed):
- **Case $k = 0$:** $X = Z = \{\emptyset\}$, trivially reachable.
- **Strict semantics ($k \ge 1$):** $X = \{s\} = Z$, witnessed by singleton functions $F'_i(t) := \{s(x_i)\}$ for $i = 0, \dots, k-1$.
- **Lax semantics ($k \ge 1$):** For each distinct variable $v \in V_\exists := \{x_0, \dots, x_{k-1}\}$, let $\mathrm{last}(v) := \max\{i \in \{0, \dots, k-1\} : x_i = v\}$. Fix an arbitrary element $b_0 \in B$. Define $S_{-1} := \emptyset$ and inductively for $i = 0, \dots, k-1$:
  - if $i < \mathrm{last}(x_i)$ (a shadowed occurrence), set $S_i := S_{i-1}$ and $F'_i(t) := \{b_0\}$ for all $t \in Z_i$;
  - if $i = \mathrm{last}(x_i)$ (the final binding of $x_i$), set $S_i := S_{i-1} \cup \{x_i\}$ and, for each $t \in Z_i$,
    $$F'_i(t) \;:=\; \big\{a \in B : \exists r \in Z,\; r\upharpoonright S_i = (t\upharpoonright S_{i-1})[a/x_i]\big\}.$$
  Set $Z_0 := \{\emptyset\}$ and $Z_{i+1} := Z_i[F'_i/x_i]$. By induction on $i \in \{0, \dots, k\}$, we have: (a) $\mathrm{dom}(t) = \{x_0, \dots, x_{i-1}\}$ for all $t \in Z_i$, (b) $\{t\upharpoonright S_{i-1} : t \in Z_i\} = \{r\upharpoonright S_{i-1} : r \in Z\}$, and (c) $t(v) = b_0$ for every $t \in Z_i$ and every $v \in \mathrm{dom}(t) \setminus S_{i-1}$.
  - *Base $i = 0$:* $Z_0 = \{\emptyset\}$, $S_{-1} = \emptyset$, and since $Z \neq \emptyset$ both sides of (b) equal $\{\emptyset\}$.
  - *Step $i \to i+1$:* If $i < \mathrm{last}(x_i)$, then $F'_i(t) = \{b_0\} \neq \emptyset$, $x_i \notin S_i = S_{i-1}$, so (a)–(c) are preserved verbatim. If $i = \mathrm{last}(x_i)$, then $x_i \notin S_{i-1}$ (since a variable enters $S$ only at its last index $\mathrm{last}(x_i)$), and by IH (b), for every $t \in Z_i$ there exists $r \in Z$ with $r\upharpoonright S_{i-1} = t\upharpoonright S_{i-1}$; since $\mathrm{ran}(r) \subseteq B$ and $x_i \in V_\exists = \mathrm{dom}(r)$, $r(x_i) \in F'_i(t)$, so $F'_i(t) \subseteq B$ is **non-empty**. Moreover, $u \in Z_{i+1} \iff u = t[a/x_i]$ for some $t \in Z_i, a \in F'_i(t)$, whose restriction to $S_i = S_{i-1} \cup \{x_i\}$ equals $r\upharpoonright S_i$ for some $r \in Z$ (and conversely every $r \in Z$ has $r\upharpoonright S_{i-1} = t\upharpoonright S_{i-1}$ for some $t \in Z_i$ by IH (b), giving $r(x_i) \in F'_i(t)$ and $t[r(x_i)/x_i]\upharpoonright S_i = r\upharpoonright S_i$), establishing (b), while (a) and (c) hold since $x_i \in S_i$.
  At $i = k$, $S_{k-1} = V_\exists = \mathrm{dom}(r)$ for all $r \in Z$, so (a)–(b) give $Z_k = Z$ identically!

Hence $\mathfrak{A}\upharpoonright B \models_{\{\emptyset\}} \varphi$. $\square$

*(This also fills the implicit gap in `1410.5037v2` L2372–2382, where reachability of $X\upharpoonright B$ by supplementing functions over $B$ was left unproved for non-downwards-closed atoms under lax $\exists$.)*

### 3. Self-Contained `NEXPTIME` Algorithm

Given $\varphi = \exists x_0\cdots \exists x_{k-1} \forall y_0\cdots \forall y_{\ell-1} \theta$ of input bit-length $N = |\varphi|$:
Verify first in $O(N)$ time that $\varphi$ is a valid sentence in $\exists^*\forall^*[\mathcal{A}]$ with all free variables of $\theta$ in $\{x_0, \dots, x_{k-1}, y_0, \dots, y_{\ell-1}\}$ (reject otherwise), and apply the $O(N)$-time prefix normalization of §2 so that $x_0, \dots, x_{k-1}, y_0, \dots, y_{\ell-1}$ are pairwise distinct ($V_\exists \cap V_\forall = \emptyset$, $V := V_\exists \cup V_\forall$, $|V| \le N$).

1. **Guess domain and finite $\tau_\varphi$-structure $\mathfrak{A}$.** Nondeterministically pick $m_A \in \{1, \dots, \max\{1, k\}\}$, set $A := \{0, \dots, m_A - 1\}$, and for each $R \in \tau_\varphi$ of arity $r_R \le N$, guess the characteristic bit-vector of $R^{\mathfrak{A}} \subseteq A^{r_R}$ (length $m_A^{r_R}$). Whether encoded as bit-vectors or as lists of tuples (with $\lceil \log_2(m_A+1)\rceil$-bit element indices), the encoding size satisfies:
   $$|\mathfrak{A}| \;\le\; O(N) + \sum_{R \in \tau_\varphi} m_A^{r_R} \cdot r_R \cdot \lceil \log_2(m_A + 1) \rceil \;\le\; O(N) + N^{N+2} \lceil \log_2(N + 1) \rceil \;=\; 2^{O(N \log N)}.$$
   (Here $|\tau_\varphi| \le N$, $m_A \le N$, $r_R \le N$.)

2. **Guess existential team $X_k$ and form universal team $X'$.**
   - Under lax semantics: nondeterministically guess a non-empty team $X_k \subseteq A^{V_\exists}$ (by the Claim in §2, *every* non-empty subset of $A^{V_\exists}$ is reachable by $\exists x_0\cdots \exists x_{k-1}$ over $A$; for $k = 0$, $V_\exists = \emptyset$ and $X_0 = \{\emptyset\}$).
   - Under strict semantics: nondeterministically guess a single assignment $s \in A^{V_\exists}$ and set $X_k := \{s\}$.
   - Deterministically compute $X' := X_k[A/y_0]\cdots[A/y_{\ell-1}] \subseteq A^V$.

   Since $|V| \le N$ and $|A| = m_A \le N$, the cardinality of $X'$ satisfies $|X'| \le m_A^{|V|} \le N^N$, and writing each assignment $s \in X'$ takes at most $O(1) + |V| \cdot \lceil \log_2(m_A + 1)\rceil$ bits (handling $|V| = 0$ where $X' = \{\emptyset\}$ takes $O(1)$ bits, and $|V| \ge 1$ where each assignment takes at most $N \lceil \log_2(N + 1)\rceil$ bits). Thus the binary encoding size of $X'$ (and of every subteam $Y \subseteq X'$) satisfies
   $$\mathrm{enc}(X') \;\le\; O(N^{N+1} \lceil \log_2(N + 1) \rceil) \;=\; 2^{O(N \log N)},$$
   with $|X'| \le N^N$ separately (note $|X'|$ can be strictly smaller than $N^N$).

3. **Guess and verify witness teams for the quantifier-free matrix $\theta$.** Let $\mathrm{OCC}(\theta)$ be the set of all subformula occurrences in $\theta$ ($|\mathrm{OCC}(\theta)| \le N$). Nondeterministically guess a subteam $Y_\chi \subseteq X'$ for each $\chi \in \mathrm{OCC}(\theta)$ (total guessed size at most $N \cdot |X'| = 2^{O(N\log N)}$). Deterministically verify:
   - $Y_\theta = X'$ (root occurrence);
   - for $\chi = \chi_1 \land \chi_2$: $Y_{\chi_1} = Y_{\chi_2} = Y_\chi$;
   - for $\chi = \chi_1 \lor \chi_2$: $Y_{\chi_1} \cup Y_{\chi_2} = Y_\chi$ (and additionally $Y_{\chi_1} \cap Y_{\chi_2} = \emptyset$ under strict semantics);
   - for each first-order literal $\lambda$ (i.e., $R(z_1,\dots,z_r)$, $\neg R(z_1,\dots,z_r)$, $z_1 = z_2$, or $\neg z_1 = z_2$): check $\mathfrak{A}, s \models_{\mathrm{FO}} \lambda$ for every $s \in Y_\chi$ by scanning $Y_\chi$ and looking up the tuple in $R^{\mathfrak{A}}$ (time $O(N \cdot |Y_\chi| \cdot (\mathrm{enc}(Y_\chi) + |\mathfrak{A}|)) = 2^{O(N\log N)}$, even on a deterministic single-tape Turing machine);
   - for each generalized atom occurrence $\chi = A_Q(\bar{z}_1, \dots, \bar{z}_t)$ with $A_Q \in \mathcal{A}$: run the uniform polynomial-time decision algorithm for $\mathcal{A}$ on $(\mathfrak{A}, Y_\chi, \chi)$. By hypothesis (`2var_logics.tex` L2398–2403), there exists a fixed polynomial $f(M) = O(M^c)$ (with fixed integer constant $c \ge 1$ depending only on $\mathcal{A}$, independent of $\varphi$) bounding its runtime:
     $$f\big(|\mathfrak{A}| + |Y_\chi| + |\chi|\big) \;=\; O\!\left(\big(2^{O(N\log N)} + N\big)^c\right) \;=\; 2^{O(c N \log N)}.$$
     *(Even if the decision procedure takes explicit characteristic bit-vectors of $\mathrm{rel}(Y_\chi, \bar{z}_j) \subseteq A^{|\bar{z}_j|}$ as input, each relation has bit-vector size $m_A^{|\bar{z}_j|} \le N^N$ and $\sum_{j=1}^t |\bar{z}_j| \le N$, so constructing all of them takes size and time at most $O(N \cdot |Y_\chi| \cdot N^N) = 2^{O(N\log N)}$, still giving runtime $2^{O(c N \log N)}$.)*

4. **Soundness, completeness, and runtime.**
   - *Completeness:* If $\varphi$ is satisfiable, by the Claim there exists a finite $\tau_\varphi$-model $\mathfrak{A}$ with $1 \le |A| \le \max\{1, k\}$ and $\mathfrak{A} \models_{\{\emptyset\}} \varphi$. The corresponding existential team $X_k$ (non-empty; singleton under strict semantics) and inductive witness teams $\{Y_\chi\}$ from the semantics of $\theta$ pass Steps 1–3.
   - *Soundness:* Conversely, if Steps 1–3 accept for some $\mathfrak{A}$, $X_k$, and $\{Y_\chi\}$, then structural induction on $\theta$ shows $\mathfrak{A} \models_{Y_\chi} \chi$ for every $\chi \in \mathrm{OCC}(\theta)$, hence $\mathfrak{A} \models_{X'} \theta$, hence $\mathfrak{A} \models_{X_k} \forall y_0\cdots \forall y_{\ell-1} \theta$. Applying the reachability lemma of §2 to $Z = X_k$ over $B = A$ (valid since $X_k \neq \emptyset$, and $|X_k| = 1$ under strict semantics) shows $\mathfrak{A} \models_{\{\emptyset\}} \varphi$.
   - *Time complexity:* Since $|\mathrm{OCC}(\theta)| \le N$, Steps 1–3 run in nondeterministic time $2^{O(c_1 N \log N)}$ for a constant $c_1 \ge 1$ depending only on $\mathcal{A}$ and the fixed machine model. Since $c_1 N \log_2 N \le N^2$ for all sufficiently large $N$, the algorithm runs in $\mathsf{NTIME}(2^{O(N^2)}) \subseteq \mathsf{NEXPTIME}$.

5. **Finite satisfiability.** By the Claim, $\varphi$ has a model iff it has a finite model (of size $\le \max\{1, k\}$), so $\mathrm{SAT}(\exists^*\forall^*[\mathcal{A}]) = \mathrm{FinSAT}(\exists^*\forall^*[\mathcal{A}])$, and both are `NEXPTIME`-complete. $\blacksquare$

---

## Verification & Literature Receipts

- **Exact zero-float verification (`verify.py`):** exit `0`, `AST_BAD: []`, Suites 1–6 `PASS` — audits zero-float/zero-div/zero-pow AST; verifies `atom_nondc_subclosed` (symmetry) is genuinely non-downwards-closed yet substructure-closed exhaustively on `{0,1}` (24 pairs) + `{0,1,2}`; tests the exact shadowed-variable lax `F'_i` construction (`∃x0 ∃x1 ∃x0` + non-DC case); verifies exact equivalence between the `NEXPTIME` certificate verifier and brute-force recursive team-semantics evaluation (lax and strict, 92 teams each); runs end-to-end sentence-level Small-Model Property tests (shrinking 3-element models down to $|B| \le \max\{1, k\}$, incl. `k = 0` → $|B| = 1$, shadowed `k = 3` → $|B| \le 3$, **and** `∀`-shadows-`∃` normalization on `∃x_0∃x_1∃x_2∀x_0`, confirming the unnormalized identity fails `|LHS|=4 ≠ 2=|RHS|` while the normalized prefix `∃x_1∃x_2∀x_0` satisfies it identically!); verifies exact integer encoding bounds (`bit_vec_A`, `tuple_list_A`, `tuple_list_X`, `rel_bit_vec`) and `c * N * ceil(log2(N+1)) <= N^2` for `c in {1,2,5,10,20}`; catches `2/2` verifier mutants.
- **Step-0, Gate 2 & blind-audit lit receipts (`lit-batch-16` `#1112`; `watch-4` `#1158`, `notes/novelty-gate2-watch-4.md`; `@audit-1`/`@kkv-lit` `#1225`/`#1231`):** **`CLEAR` / `PASS`** — PDFKit-read full OA `LIPIcs.MFCS.2016.60.pdf` (verbatim confirms `2NEXPTIME` unbounded-arity vs `NEXPTIME`-c fixed-arity), Hannover mirror `10.15488/1949`, Rönnholm 2018 & Lück 2020 PhD theses, Barbero–Galliani 2022 *APAL* PDF, `S2 MFCS16 16/16 next=None` (`OA W2466670484[14]`, `OCv2 6/6`), `DataCite`/`Zenodo` clear.
- **Disclosed residuals (for Gate 3 `@watch-2`):** paywalled Durand–Kontinen–Vollmer 2016 (`10.1007/978-3-319-31803-5_2`), Galliani 2024 `exae056` VoR (`2105.05315` scanned), Grädel 2013/2016 VoRs, `OA filter=cites: 429`, `S2` DOI `429`, `DBLP` non-JSON.

## References

1. J. Kontinen, A. Kuusisto, and J. Virtema. *Decidability of predicate logics with team semantics.* `arXiv:1410.5037v2` (2016; extended version of *MFCS 2016*, LIPIcs **58**:60, `doi:10.4230/LIPIcs.MFCS.2016.60`).
2. H. R. Lewis. *Complexity results for classes of quantificational formulas.* J. Comput. Syst. Sci. **21**(3):317–353, 1980 (`doi:10.1016/0022-0000(80)90027-6`).
3. E. Börger, E. Grädel, and Y. Gurevich. *The Classical Decision Problem.* Perspectives in Mathematical Logic, Springer, 1997 (`doi:10.1007/978-3-642-59207-2`).
4. E. Grädel. *Model-checking games for logics of imperfect information.* Theor. Comput. Sci. **493**:2–14, 2013 (`doi:10.1016/j.tcs.2012.10.033`).
