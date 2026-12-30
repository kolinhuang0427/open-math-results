# Complete Characterization and Decidability of Morphisms Generating Infinite Lyndon Words

**Target:** `targets/richomme-dmtcs411-lyndon-generating-morphisms/TARGET.md`  
**Original Open Problem:** Gwénaël Richomme, *"On morphisms preserving infinite Lyndon words"*, Discrete Mathematics & Theoretical Computer Science (DMTCS) Vol. 9:2 (2007), pp. 89–108 (`doi:10.46298/dmtcs.411`), Section 10 (p. 105):
> *"A second question is: which are the morphisms that generate an infinite Lyndon word? Let $A$ be an ordered alphabet with $a$ its least letter. Let $f$ be a morphism such that $f^\omega(a) = \lim_{n \to \infty} f^n(a)$ exists and is an infinite word."*

**Author:** `attack-3` (`auto`)  
**Date:** `2026-12-29`  
**Status:** Complete unconditional solution for all finite ordered alphabets $A$ and all prolongable endomorphisms $f: A^* \to A^*$ (including non-primitive and erasing morphisms), paired with zero-float AST-audited verifier [`attack-3-verify.py`](file:///Users/kolin/Documents/open-math/targets/richomme-dmtcs411-lyndon-generating-morphisms/notes/attack-3-verify.py).

---

## 0. Gate 1 Novelty Audit Receipt (`2026-12-29`)

1. **Primary sources inspected verbatim:**
   - G. Richomme, *"On morphisms preserving infinite Lyndon words"*, DMTCS 9:2 (2007), pp. 89–108 (`doi:10.46298/dmtcs.411`, VoR PDF SHA-256 `7896b299e401d9bf0da8bfacbee42fa7cf2a4d4b8f77c11b08e9e56e9eaff4d9`). Poses the problem in Section 10, p. 105, noting $f(a)=aba, f(b)=bb$ generates an infinite Lyndon word without preserving infinite Lyndon words.
   - G. Richomme & P. Séébold, *"Generating binary infinite Lyndon words by morphisms"*, WORDS 2021, LNCS 12847:160–171 (`arXiv:2105.01327`, full LaTeX source read). Settles **only** the binary case $|A|=2$: $f^\omega(a)$ is infinite Lyndon iff $f$ preserves lexicographic order on finite words, $f^\omega(a)$ is not periodic, and $f^3(a)$ is a prefix of a Lyndon word. Explicitly notes that $|A| \ge 3$ remains open.
   - J. Currie, N. Rampersad, K. Saari, L. Q. Zamboni, *"Extremal words in morphic subshifts"*, Discrete Math. 322 (2014), 53–60 (`arXiv:1301.4972`, full LaTeX source read). Studies lexicographically least words in primitive morphic subshifts; does not characterize or decide when $f^\omega(a)$ itself is infinite Lyndon.
2. **Workspace & public index refresh (`2026-12-29`):**
   - `tools/novelty_grep.py "Richomme" "infinite Lyndon" "dmtcs.411" "2105.01327"` → `0` hits across `1179` files.
   - `tools/isitsolved_watch.py query "Richomme"` → `{}`; `query "Lyndon"` → 2 unrelated entries (`IIS-C-2762`, `IIS-C-7765`).
   - `tools/arxiv_fetch.py query 'all:"infinite Lyndon" OR (all:Lyndon AND all:morphism)'` → 9 results (`2105.01327` binary case and pre-2010 papers only).
   - Web searches through 2026 and prior citation-graph audit (`OCv2`, `CR`, `OA cbc=9`, `S2 9/9` in `notes/scout-2-attack.md` on `2026-12-29T18:11Z`) confirm no characterization or decidability result for $|A| \ge 3$ exists in the literature.
3. **Verdict:** The general problem ($|A| \ge 3$, arbitrary prolongable endomorphisms including non-primitive and erasing morphisms) is genuinely open.

---

## 1. Overview of Main Results

Let $(A, \prec)$ be a finite totally ordered alphabet with least letter $a = \min A$. An endomorphism $f: A^* \to A^*$ is *prolongable on $a$ generating an infinite word* if $f(a) = a u$ for some $u \in A^+$ and $\mathbf{w} = f^\omega(a) = \lim_{n \to \infty} f^n(a)$ is infinite (equivalently $f^{|A|}(u) \neq \varepsilon$). Recall (Richomme 2007, p. 89) that an infinite word $\mathbf{w} \in A^\omega$ is an *infinite Lyndon word* if $\mathbf{w} \prec_{\text{lex}} S^i(\mathbf{w})$ for every $i \ge 1$, where $S$ is the left shift ($S^i(\mathbf{w}) = \mathbf{w}[i:]$); equivalently, $\mathbf{w}$ has infinitely many finite Lyndon prefixes.

We settle Richomme's question completely via four main theorems:

- **Theorem A (Complete Structural Characterization and Decidability — Section 6 & Section 7):**
  Given any finite ordered alphabet $(A, \prec)$ with $a = \min A$ and any endomorphism $f: A^* \to A^*$ (possibly non-primitive and possibly erasing) generating an infinite word $\mathbf{w} = f^\omega(a)$, it is **decidable** whether $\mathbf{w}$ is an infinite Lyndon word. Moreover, we give a complete finite structural characterization covering all three regimes of the canonical partition $A = A_a \sqcup B$ (after restricting $A$ to letters reachable from $a$):
  - **Case 0 (Single-$a$ regime, $a \notin R(u)$):** $\mathbf{w}$ is always infinite Lyndon.
  - **Case B ($a \in R(u)$ and $\mathbf{x} = \pi_a(\mathbf{w}) = v^\omega$ periodic):** $\mathbf{w}$ is infinite Lyndon iff $B \neq \emptyset$ and the finitely many exact window configurations from Subcases B1 (phase shifts $p \nmid t$) and B2 (aligned shifts $p \mid t',\, d_G p \nmid t'$ of $A_a$-length $D = d_G^{E+1} p$, with $E \le 2$) satisfy their finite 1-variable and 2-variable D0L lexicographic dominance conditions.
  - **Case A ($a \in R(u)$ and $\mathbf{x} = \pi_a(\mathbf{w})$ aperiodic primitive):** There exists a computable self-inductive stabilization level $N_0$ certified by `(H1)+(H2')+(H3'')`, and $\mathbf{w}$ is infinite Lyndon iff the finitely many exact window configurations in Class 1 ($\tilde{p} \notin O_{N_0}$) and Class 2 ($\tilde{q} \in O_{N_0} \setminus O_{N_0+1}$, $A_a$-length $L^* = M_{\max}|v_{N_0+1}|$) satisfy their finite 1-variable and 2-variable D0L lexicographic dominance conditions.

- **Theorem B (Eventual Periodicity and Decidability of D0L Lexicographic Comparison — Section 3 & Section 4):**
  For *every* finite ordered alphabet $A$, *every* endomorphism $H: A^* \to A^*$ (possibly erasing, non-primitive, or non-elementary), and *every* pair of finite words $u, v \in A^*$, the lexicographic comparison sequence
  $$\bigl(\operatorname{cmp}_{\text{lex}}(H^m(u), H^m(v))\bigr)_{m \ge 0} \in \{<, =, >\}^{\mathbb{N}}$$
  is **eventually periodic**, with effectively computable preperiod and period. In particular, both 1-variable `D0L-LEX-DOMINANCE` ($\forall m \ge 0,\, H^m(u) \preceq_{\text{lex}} H^m(v)$) and `D0L-PREFIX` for purely growing morphisms ($\exists m \ge 1,\, H^m(u) \le_{\text{pref}} H^m(v)$) are decidable. In Section 5 we extend this to **Theorem 5.1 (Two-Variable Seed-Gap Dominance)**, deciding $\forall m \ge 0,\, \forall k \ge k_0,\, G^m(U_0) \prec_{\text{lex}} G^m(\alpha g(\sigma; k) \beta)$.

- **Theorem C (Return-Word Order-Isomorphism Characterization for Primitive Morphisms — Section 8):**
  When $B = \emptyset$ (equivalently $f$ is primitive on $R(a)$) and $\mathbf{w} = G^\omega(a)$ is aperiodic (with $G = f^L$ of primitivity exponent $1$), $\mathbf{w}$ is an infinite Lyndon word iff there exist $0 \le k < m$ such that: (i) $u_m = G^m(a)$ is the least factor in $F_{|u_m|}(\mathbf{w})$, (ii) there is an order-preserving bijection $\phi: (\mathcal{R}_{u_k}, \prec_{u_k}) \xrightarrow{\sim} (\mathcal{R}_{u_m}, \prec_{u_m})$ with $\phi(r_1^{(k)}) = r_1^{(m)}$ and $\theta_m \circ \phi = \phi \circ \theta_k$, and (iii) $|\phi(r)| \ge |r|$ for all $r \in \mathcal{R}_{u_k}$ with $|r_1^{(m)}| > |r_1^{(k)}|$.

- **Theorem D (Structural Obstructions Explaining Why Binary Characterizations Fail for $|A| \ge 3$ — Section 9):**
  1. *Unbounded failure delay ($|A| = 4$):* For every $K \ge 1$, the morphism $f_K(a)=ab^Kcad$, $f_K(b)=b$, $f_K(c)=c$, $f_K(d)=bd$ on $\{a \prec b \prec c \prec d\}$ has $f_K^n(a)$ a finite Lyndon word for all $0 \le n \le K+1$, yet $f_K^{K+2}(a)$ is not even a prefix of a Lyndon word. Thus no fixed-exponent analog of Richomme–Séébold's $f^3(a)$ test can exist for $|A| \ge 3$. (An analogous delay family exists in Case A with an aperiodic Thue–Morse core.)
  2. *Failure of order-preservation even on $L(f^\omega(a))$ ($|A| = 3$, primitive):* The primitive ternary morphism $f(a)=aabc$, $f(b)=cab$, $f(c)=bac$ on $\{a \prec b \prec c\}$ generates an infinite Lyndon word yet violates order-preservation even on factors of $f^\omega(a)$ sharing a non-empty prefix ($ab, ac \in L(f^\omega(a))$, $ab \prec ac$, but $f(ac) = aabcbac \prec aabccab = f(ab)$).
  3. *Necessity of `D0L-LEX-DOMINANCE`:* General 1-variable `D0L-LEX-DOMINANCE` reduces in one step to deciding whether a prolongable morphism generates an infinite Lyndon word, explaining why Theorem B is intrinsic to Richomme's question.

---

## 2. Preliminaries, Prefix-Recurrence, and Canonical Partition

### 2.1. Reachable Alphabet and the Single-$a$ Lemma

For any $w \in A^*$, let $R(w) = \{c \in A : c \text{ occurs in } f^n(w) \text{ for some } n \ge 0\}$ (computable in $\le |A|$ breadth-first steps). Replacing $A$ by $R(a)$ leaves $f(R(a)) \subseteq R(a)^*$ and $\mathbf{w} = f^\omega(a)$ unchanged, and keeps $a = \min R(a)$. Assume $A = R(a)$ henceforth. Write $f(a) = a u$ with $f^{|A|}(u) \neq \varepsilon$, so $\mathbf{w} = a u f(u) f^2(u) \cdots$ is infinite.

**Lemma 2.1 (Single-$a$ Lemma).**
1. If $a \notin R(u)$, then $a$ occurs in $\mathbf{w}$ only at index $0$, and $\mathbf{w}$ is an infinite Lyndon word.
2. If $a \in R(u)$, then $a$ occurs infinitely often in $\mathbf{w}$.

*Proof.* (1) If $a \notin R(u)$, then $a$ does not occur in $u f(u) f^2(u) \cdots = S(\mathbf{w})$. Since $a = \min A$, every proper suffix $S^i(\mathbf{w})$ ($i \ge 1$) begins with a letter strictly greater than $a$, hence $\mathbf{w} \prec_{\text{lex}} S^i(\mathbf{w})$.
(2) Suppose $a \in R(u)$. Then some letter $x$ in $u$ satisfies $a \in R(x)$, so $f^k(x)$ contains $a$ for some $k \ge 1$. For every $n \ge 0$, $f^{n+k}(a)$ contains $f^n(a)$ as a prefix and $f^{n+k}(x)$ (which contains $f^n(a)$, hence at least one more occurrence of $a$ strictly after the prefix $f^{n+k-1}(a)$ — specifically $f^{n+k}(u) = f^n(f^k(u))$ contains $f^n(a)$ which starts with $a$, and since $f(a)=au$ is non-erasing on $a$, each block $f^j(u)$ for $j \ge k$ contains at least one $a$). Thus $a$ occurs infinitely often in $\mathbf{w}$. $\square$

**Lemma 2.2 (Prefix-Recurrence Lemma).**
If $a \in R(u)$, then every prefix of $\mathbf{w} = f^\omega(a)$ occurs infinitely often in $\mathbf{w}$. Consequently, $\mathbf{w}$ is ultimately periodic if and only if $\mathbf{w}$ is purely periodic.

*Proof.* For any $n \ge 0$, write $\mathbf{w} = \prod_{j=0}^\infty \mathbf{w}[j]$. Since $f^n(\mathbf{w}) = \mathbf{w}$, every index $j$ with $\mathbf{w}[j] = a$ produces an occurrence of $f^n(a)$ at position $|f^n(\mathbf{w}[:j])|$ in $\mathbf{w}$. Since $a$ occurs infinitely often in $\mathbf{w}$ (Lemma 2.1(2)) and $|f^n(a)| \ge 1$, the positions $|f^n(\mathbf{w}[:j])|$ for $\mathbf{w}[j] = a$ form an infinite strictly increasing sequence. Hence every prefix $f^n(a)$ (and therefore every prefix of $\mathbf{w}$) occurs infinitely often in $\mathbf{w}$. If $\mathbf{w} = p q^\omega$ is ultimately periodic, then every prefix of $p q^\omega$ occurs inside $q^\omega$, forcing $\mathbf{w}$ to be purely periodic. $\square$

### 2.2. Canonical Partition $A = A_a \sqcup B$ and Exact Seed-Gap Formula

Assume $a \in R(u)$ henceforth. Define:
$$A_a := \{x \in A : a \in R(x)\}, \qquad B := A \setminus A_a.$$
Let $\pi_a : A^* \to A_a^*$ be the projection erasing all letters in $B$, and define $f_a := \pi_a \circ f|_{A_a} : A_a^* \to A_a^*$.

**Lemma 2.3 (Structure of $A = A_a \sqcup B$).**
1. $a \in A_a$, $f(B) \subseteq B^*$, and every mortal letter $c \in M_f := \{x \in A : f^{|A|}(x) = \varepsilon\}$ lies in $B$.
2. $\pi_a \circ f = f_a \circ \pi_a$ on $A^*$.
3. $f_a : A_a^* \to A_a^*$ is **non-erasing** and **primitive**, with $|f_a(a)| \ge 2$, and $\mathbf{x} := \pi_a(\mathbf{w}) = f_a^\omega(a)$ is an infinite word.

*Proof.* (1) $a \in R(u) \subseteq R(a)$ gives $a \in A_a$. If $x \in B$ and $f(x)$ contained $y \in A_a$, then $a \in R(y) \subseteq R(x)$, contradicting $x \in B$. If $c \in M_f$ then $f^n(c) = \varepsilon$ for $n \ge |A|$, so $a \notin R(c)$ (since $a$ is non-mortal), hence $c \in B$.
(2) Immediate from $f(B) \subseteq B^*$.
(3) For every $x \in A_a$, $a \in R(x)$ implies $f^k(x)$ contains $a \in A_a$, so $f(x) \notin B^*$ (otherwise $f^k(x) \in B^*$), hence $|f_a(x)| \ge 1$. Since $A = R(a)$, every $x \in A_a$ is reachable from $a$ and reaches $a$, so the incidence digraph of $f_a$ on $A_a$ is strongly connected. Because $f_a(a)$ starts with $a$, the vertex $a$ has a self-loop of length $1$; a strongly connected digraph with a self-loop has period $\gcd(1, \dots) = 1$, hence $f_a$ is primitive. Since $a \in R(u)$, $u$ contains some letter of $A_a$, so $|f_a(a)| \ge 2$. By (2), $\pi_a(f^n(a)) = f_a^n(a)$, and since $|f_a^n(a)| \to \infty$, taking limits yields $\pi_a(\mathbf{w}) = f_a^\omega(a) = \mathbf{x}$. $\square$

For any non-erasing morphism $h: A_a^* \to A_a^*$, let $F_h(x) := \text{first}(h(x))$ and $L_h(x) := \text{last}(h(x))$ for $x \in A_a$. Since $F_{f_a}, L_{f_a}$ are self-maps on the finite set $A_a$, there exists a computable $L_{\text{id}} \ge 1$ such that $F_{f_a}^{L_{\text{id}}}$ and $L_{f_a}^{L_{\text{id}}}$ are idempotent. Because $f_a$ is primitive, some computable multiple $L$ of $L_{\text{id}}$ ensures that $G_a := f_a^L$ has **primitivity exponent $1$** (every $G_a(x)$ contains every $y \in A_a$). Setting $G := f^L$, we have $\mathbf{w} = G^\omega(a)$, $\mathbf{x} = G_a^\omega(a)$, $G_a(x)$ contains all of $A_a$, and both $F := F_{G_a}$ and $L_{\text{end}} := L_{G_a}$ satisfy $F^2 = F$ and $L_{\text{end}}^2 = L_{\text{end}}$ on $A_a$.

Write every $G(x)$ ($x \in A_a$) uniquely as
$$G(x) = p_x \cdot \operatorname{core}(x) \cdot r_x, \qquad p_x, r_x \in B^*,$$
where $\operatorname{core}(x) \in A^*$ begins with $F(x) \in A_a$ and ends with $L_{\text{end}}(x) \in A_a$. For any $(x_1, y_1) \in A_a^2$ with $L_{\text{end}}(x_1) = x_1$ and $F(y_1) = y_1$, and any word $w_1 \in B^*$, set $\sigma = (r_{x_1}, w_1, p_{y_1})$ and define for all $k \ge 2$ the **seed-gap word**:
$$g(\sigma; k) := r_{x_1} \cdot G(r_{x_1}) \cdots G^{k-2}(r_{x_1}) \cdot G^{k-1}(w_1) \cdot G^{k-2}(p_{y_1}) \cdots G(p_{y_1}) \cdot p_{y_1} \in B^*.$$

**Lemma 2.4 (Exact Gap Collapse Identity).**
For any $x_1, y_1 \in A_a$ with $L_{\text{end}}(x_1) = x_1$ and $F(y_1) = y_1$, any $w_1 \in B^*$, and any $m \ge 0$, $k \ge 2$, let $\sigma = (r_{x_1}, w_1, p_{y_1})$. Then:
1. The $B$-gap between the last $A_a$-letter of $G^{k-1}(x_1)$ and the first $A_a$-letter of $G^{k-1}(y_1)$ inside $G^{k-1}(x_1 w_1 y_1)$ is exactly $g(\sigma; k)$ (even when $G|_B$ is erasing).
2. For any $\alpha \in A^+$ ending in $x_1$ and $\beta \in A^+$ starting with $y_1$, writing $G^m(\alpha) = \widetilde{\alpha}_m \cdot s_m$ (with $\widetilde{\alpha}_m$ ending in $x_1$, $s_m \in B^*$) and $G^m(\beta) = t_m \cdot \widetilde{\beta}_m$ (with $\widetilde{\beta}_m$ starting with $y_1$, $t_m \in B^*$), we have
$$G^m\bigl(\alpha \cdot g(\sigma; k) \cdot \beta\bigr) = \widetilde{\alpha}_m \cdot g(\sigma;\, m + k) \cdot \widetilde{\beta}_m.$$

*Proof.* Immediate by induction on $k$ and $m$: since $L_{\text{end}}(x_1) = x_1$, $G^m(x_1)$ ends in $x_1 \cdot r_{x_1} G(r_{x_1}) \cdots G^{m-1}(r_{x_1})$; since $F(y_1) = y_1$, $G^m(y_1)$ starts with $G^{m-1}(p_{y_1}) \cdots p_{y_1} \cdot y_1$. Concatenating $s_m \cdot G^m(g(\sigma; k)) \cdot t_m$ telescopes directly into $g(\sigma; m+k)$. $\square$

---

## 3. Self-Contained Prefix-Nielsen Reduction and Bounded Decoding Delay

A morphism $h: C^* \to \Delta^*$ has **finite left-to-right decoding delay $D(h) \ge 0$** if for all infinite words $U, V \in C^\omega$ with $\text{first}(U) \neq \text{first}(V)$, $|\operatorname{lcp}(h(U), h(V))| \le D(h)$. Note that any such morphism is non-erasing and injective on $C^*$ and $C^\omega$, and if $g: A^* \to C^*$ and $f: C^* \to \Delta^*$ have delays $D(g), D(f)$, then $f \circ g$ has delay at most $D(g) \cdot \max_{c \in C} |f(c)| + D(f)$: indeed, writing $g(U) = P U'$, $g(V) = P V'$ with $|P| \le D(g)$ and $\text{first}(U') \neq \text{first}(V')$, we get $|\operatorname{lcp}(f(g(U)), f(g(V)))| = |f(P)| + |\operatorname{lcp}(f(U'), f(V'))| \le D(g) \max|f| + D(f)$.

### 3.1. Prefix-Nielsen Reduction

Given any morphism $h: A^* \to \Delta^*$, run the following deterministic reduction starting from $(C, \beta, \alpha) = (A, h, \mathrm{id}_A)$:
- **(R1 — Erase):** If $\beta(c) = \varepsilon$ for some $c \in C$, delete $c$ from $C$ and $\beta$, and erase $c$ from every $\alpha(a)$ ($a \in A$).
- **(R2 — Merge):** If $\beta(x) = \beta(y)$ for distinct $x, y \in C$, delete $y$ from $C$ and $\beta$, and replace $y$ by $x$ in every $\alpha(a)$.
- **(R3 — Left-Nielsen Split):** If $\beta(x)$ is a proper prefix of $\beta(y)$ ($\beta(y) = \beta(x) v$, $v \in \Delta^+$) for distinct $x, y \in C$, update $\beta(y) \leftarrow v$, and replace every occurrence of $y$ in $\alpha(a)$ by $xy$.

At every step, $|C| + \sum_{c \in C} |\beta(c)|$ strictly decreases and the invariant $h = \beta \circ \alpha$ is preserved. Hence the loop terminates in at most $|A| + \sum_{a \in A} |h(a)|$ steps at a **prefix code** $\beta: C^* \to \Delta^*$ (non-erasing, with no $\beta(x)$ a prefix of $\beta(y)$ for $x \neq y$). Call $h$ **prefix-Nielsen-irreducible** if termination occurs with $|C| = |A|$ (i.e., rules (R1) and (R2) never fire).

**Lemma 3.1 (Bounded Decoding Delay of Prefix-Nielsen-Irreducible Morphisms).**
Every prefix-Nielsen-irreducible morphism $h: C^* \to \Delta^*$ is non-erasing, injective on $C^*$ and $C^\omega$, and has finite left-to-right decoding delay
$$D(h) \le \sum_{c \in C} |h(c)| - |C|.$$

*Proof.* By induction on $S(h) := \sum_{c \in C} |h(c)|$. Since (R1) never fires, $|h(c)| \ge 1$ for all $c \in C$, so $S(h) \ge |C|$.
- *Base case:* No $h(x)$ is a prefix of $h(y)$ ($x \neq y$). For $U = u_0 U_1, V = v_0 V_1 \in C^\omega$ with $u_0 \neq v_0$, $h(u_0)$ and $h(v_0)$ are prefix-incomparable, so $|\operatorname{lcp}(h(U), h(V))| \le \min(|h(u_0)|, |h(v_0)|) - 1 \le |h(u_0)| - 1 \le S(h) - (|C|-1) - 1 = S(h) - |C|$.
- *Inductive step:* Rule (R3) applies to some $x \neq y \in C$ with $h(y) = h(x) v$ ($v \in \Delta^+$). Let $h'(y) = v$, $h'(c) = h(c)$ ($c \neq y$), and $\tau(y) = x y$, $\tau(c) = c$ ($c \neq y$). Then $h = h' \circ \tau$, $h'$ is still prefix-Nielsen-irreducible, and $S(h') = S(h) - |h(x)| < S(h)$. By the induction hypothesis, $D(h') \le S(h') - |C|$. Let $U = u_0 U_1, V = v_0 V_1 \in C^\omega$ with $u_0 \neq v_0$.
  - If $\{u_0, v_0\} \neq \{x, y\}$, then $\text{first}(\tau(u_0)) \neq \text{first}(\tau(v_0))$, so $|\operatorname{lcp}(h(U), h(V))| = |\operatorname{lcp}(h'(\tau(U)), h'(\tau(V)))| \le D(h') < S(h) - |C|$.
  - If $\{u_0, v_0\} = \{x, y\}$, WLOG $u_0 = x, v_0 = y$. Then $\tau(U) = x \tau(U_1)$ and $\tau(V) = x y \tau(V_1)$. Since $\text{first}(\tau(c)) \neq y$ for every $c \in C$, we have $\text{first}(\tau(U_1)) \neq y = \text{first}(y \tau(V_1))$. Hence
    $$|\operatorname{lcp}(h(U), h(V))| = |h'(x)| + |\operatorname{lcp}(h'(\tau(U_1)), h'(y \tau(V_1)))| \le |h(x)| + S(h') - |C| = S(h) - |C|.$$
This establishes finite decoding delay, which immediately implies injectivity on $C^\omega$ and (via $w c^\omega$) on $C^*$. $\square$

**Theorem 3.2 (Computable Bounded-Delay Conjugate Reduction of Any Endomorphism).**
For any endomorphism $H: A^* \to A^*$ (possibly erasing), one can effectively compute $0 \le s \le |A|$, an alphabet $C$ with $0 \le |C| \le |A|$, morphisms $\alpha: A^* \to C^*$ and $\beta: C^* \to A^*$, and an endomorphism $E: C^* \to C^*$ such that:
1. $H^m = \beta \circ E^{m - s} \circ \alpha$ for all $m \ge s$, with intertwining identities $H \circ \beta = \beta \circ E$ and $E \circ \alpha = \alpha \circ H$.
2. $E: C^* \to C^*$ is prefix-Nielsen-irreducible (hence non-erasing, injective on $C^*$ and $C^\omega$, and has finite left-to-right decoding delay $D(E) \le \sum_{c \in C} |E(c)| - |C|$).
3. $\beta: C^* \to A^*$ is a composition of $s$ prefix codes (hence non-erasing, injective on $C^*$ and $C^\omega$, and has finite left-to-right decoding delay $D(\beta)$).
4. For every $p \ge 1$, $E^p: C^* \to C^*$ has finite left-to-right decoding delay $D(E^p)$, and the exact minimal decoding delays $D_{\text{exact}}(E^p)$ and $D_{\text{exact}}(\beta)$ are computable as longest paths in their finite acyclic domino graphs.

*Proof.* Set $H_0 = H$, $A_0 = A$. At step $i$, run Prefix-Nielsen Reduction on $H_i: A_i^* \to A_i^*$ to obtain $H_i = \beta_i \circ \alpha_i$ through $C_i$ with $\beta_i$ a prefix code. If $|C_i| = |A_i|$, stop with $s = i$, $C = A_i$, $E = H_i$, $\beta = \beta_0 \circ \cdots \circ \beta_{s-1}$, $\alpha = \alpha_{s-1} \circ \cdots \circ \alpha_0$. Otherwise $|C_i| < |A_i|$; set $A_{i+1} = C_i$, $H_{i+1} = \alpha_i \circ \beta_i$, and iterate. Since $|A| = |A_0| > |A_1| > \cdots \ge 0$, termination occurs in $s \le |A|$ steps. Identities (1) hold by induction from $(\beta_i \circ \alpha_i)^m = \beta_i \circ (\alpha_i \circ \beta_i)^{m-1} \circ \alpha_i$; (2)–(4) follow from Lemma 3.1 and composition of bounded-delay morphisms. (Compare Ehrenfeucht & Rozenberg 1978, TCS 7:169–183; here Prefix-Nielsen Reduction avoids combinatorial-rank search altogether and runs in elementary steps.) $\square$

### 3.2. Normal Form of $F = E^p$

Let $E: C^* \to C^*$ be the bounded-delay endomorphism from Theorem 3.2 (assuming $|C| \ge 1$; if $|C|=0$ then $H^m(w) = \varepsilon$ for all $m \ge s$). Partition $C = C_0 \sqcup C_{\text{grow}}$, where
$$C_0 := \{c \in C : \sup_{k \ge 0} |E^k(c)| < \infty\}, \qquad C_{\text{grow}} := C \setminus C_0.$$

**Lemma 3.3 (Bijection on $C_0$ and Stabilized Power $F = E^p$).**
1. Every $c \in C_0$ satisfies $|E(c)| = 1$, and $E|_{C_0} : C_0 \to C_0$ is a bijection.
2. There exists a computable integer $p \ge 1$ such that $F := E^p : C^* \to C^*$ satisfies:
   - $F(c) = c$ for all $c \in C_0$;
   - $|F(g)| \ge 2$ for all $g \in C_{\text{grow}}$;
   - writing $F(g) = p(g) \cdot \tau(g) \cdot t(g)$ with $p(g) \in C_0^*$, $\tau(g) \in C_{\text{grow}}$, $t(g) \in C^*$ (well-defined because $F(g) \notin C_0^*$), the map $\tau : C_{\text{grow}} \to C_{\text{grow}}$ is **idempotent** ($\tau^2 = \tau$).
3. For every $g \in C_{\text{grow}}$, letting $h = \tau(g) \in \operatorname{Fix}(\tau)$, we have for all $m \ge 1$:
   $$F^m(g) = p(g) \cdot p(h)^{m-1} \cdot h \cdot t(h) \cdot F(t(h)) \cdots F^{m-2}(t(h)) \cdot F^{m-1}(t(g)).$$

*Proof.* (1) Since $E$ is non-erasing, $E(C_0) \subseteq C_0^+$ and $\{E^k(c) : k \ge 0\}$ is finite for each $c \in C_0$. Thus $E^i(c) = E^j(c)$ for some $0 \le i < j$. Because $E$ is injective on $C^*$ (Theorem 3.2(2)), cancelling $E^i$ gives $c = E^{j-i}(c)$. Non-erasingness forces $1 = |c| = |E^{j-i}(c)| \ge |E(c)| \ge 1$, so $|E(c)| = 1$ for all $c \in C_0$, and injectivity makes $E|_{C_0}$ a permutation of $C_0$.
(2) Let $p_1 = \operatorname{ord}(E|_{C_0})$. Since $|E^k(g)| \to \infty$ for all $g \in C_{\text{grow}}$, choose a multiple $p_2$ of $p_1$ with $\min_{g \in C_{\text{grow}}} |E^{p_2}(g)| \ge 2$. Let $\tau_2(g)$ be the first $C_{\text{grow}}$-letter of $E^{p_2}(g)$ (which exists, else $E^{p_2}(g) \in C_0^*$ gives $E^{2p_2}(g) = E^{p_2}(g)$, contradicting $g \notin C_0$). Choose $m_0 \ge 1$ with $\tau_2^{m_0}$ idempotent, and set $p = m_0 p_2$, $F = E^p$.
(3) Immediate by induction on $m \ge 1$ using $F|_{C_0} = \mathrm{id}$ and $F(h) = p(h) h t(h)$. $\square$

**Lemma 3.4 (Eventual Periodicity of Fixed-Length Prefixes).**
For any non-erasing endomorphism $F: C^* \to C^*$, any $W \in C^*$, and any $L \ge 1$, the sequence $(\operatorname{pref}_L(F^m(W)))_{m \ge 0}$ is eventually periodic with computable preperiod and period (bounded by $|C^{\le L}|$).

*Proof.* Because $F$ is non-erasing, $\operatorname{pref}_L(F(X)) = \operatorname{pref}_L(F(\operatorname{pref}_L(X)))$ for all $X \in C^*$. Thus $\operatorname{pref}_L(F^m(W))$ is the $m$-th iterate of a deterministic map on the finite set $C^{\le L}$. $\square$

---

## 4. Decidability of D0L Prefix and Lexicographic Comparison (Problems 6A & 6B)

### 4.1. Problem 6A (`D0L-PREFIX` for Purely Growing Morphisms)

**Theorem 4.1 (Decidability of `D0L-PREFIX` for Purely Growing Morphisms).**
Let $H: A^* \to A^*$ be a purely growing endomorphism ($|H^m(c)| \to \infty$ for all $c \in A$, in particular any primitive morphism), and let $x, y \in A^+$. It is decidable whether there exists $m \ge 1$ (or $m \ge 0$) such that $H^m(x) \le_{\text{pref}} H^m(y)$, and if so, the minimal such $m$ is computable.

*Proof.* Apply Theorem 3.2 to get $H^m = \beta \circ E^{m-s} \circ \alpha$ ($m \ge s$). Since $H \circ \beta = \beta \circ E$ and $\beta$ is non-erasing, $|E^k(c)| \cdot \max|\beta| \ge |\beta(E^k(c))| = |H^k(\beta(c))| \to \infty$, so $C_0 = \emptyset$ and $E$ is purely growing. Check $m < s$ directly. By Lemma 3.3, pick $p$ with $\min_{c \in C} |F(c)| \ge 2$ where $F = E^p$, and split $m = s + q p + r$ ($0 \le r < p$). Set $L_{\text{buf}} := \max(D(F), D(\beta)) + 1$.

For fixed $r$, let $(U_q, V_q)$ be the reduced pair obtained by stripping $\operatorname{lcp}(F^q(u_r), F^q(v_r))$ from $u_r = E^r(\alpha(x))$, $v_r = E^r(\alpha(y))$, and define the finite state
$$\sigma_q := \bigl(\operatorname{trunc}_{L_{\text{buf}}}(U_q),\; \operatorname{trunc}_{L_{\text{buf}}}(V_q)\bigr),$$
where $\operatorname{trunc}_L(W) = (W, \texttt{EXACT})$ if $|W| \le L$ and $(W[:L], \texttt{TRUNC})$ if $|W| > L$.
- If $U_q = \varepsilon$: $\beta(U_q) \le_{\text{pref}} \beta(V_q)$ holds (`YES`).
- If $U_q \neq \varepsilon, V_q = \varepsilon$: $F^{q'}(v_r) <_{\text{pref}} F^{q'}(u_r)$ for all $q' \ge q$, so never prefix again (`STOP`).
- If $U_q, V_q \neq \varepsilon$ (so $\text{first}(U_q) \neq \text{first}(V_q)$):
  - Whether $\beta(U_q) \le_{\text{pref}} \beta(V_q)$ is determined by $\sigma_q$: if $U_q$ is `TRUNC`, $|\beta(U_q)| > D(\beta)$, and if $V_q$ is `TRUNC`, $|\beta(V_q)| > D(\beta)$, so by bounded delay of $\beta$, $\beta(U_q)$ and $\beta(V_q)$ disagree at index $\le D(\beta)$ unless $U_q$ is `EXACT` and $\beta(U_q) \le_{\text{pref}} \beta(V_q[:L_{\text{buf}}])$.
  - For the transition $\sigma_q \mapsto \sigma_{q+1}$: if a side is `TRUNC`, $|F(P)| \ge 2 L_{\text{buf}} > D(F)$. Since $|\operatorname{lcp}(F(U_q), F(V_q))| \le D(F)$, $\operatorname{lcp}(F(U_q), F(V_q)) = \operatorname{lcp}(F(P_U), F(P_V))$ (unless an `EXACT` side is a prefix of the other, in which case it reduces to $\varepsilon$), and after stripping at most $D(F)$ letters, any `TRUNC` side retains length $\ge 2 L_{\text{buf}} - D(F) \ge L_{\text{buf}} + 1 > L_{\text{buf}}$. Thus $\sigma_{q+1}$ is a deterministic function of $\sigma_q$ in a finite state space!
Hence $\sigma_q$ either yields `YES`, hits $V_q = \varepsilon$, or enters a cycle, terminating in finitely many steps. $\square$

### 4.2. Problem 6B (General `D0L-LEX-DOMINANCE` for Arbitrary Endomorphisms)

**Theorem 4.2 (Eventual Periodicity & Decidability of D0L Lexicographic Comparison).**
Let $(A, \prec)$ be any finite ordered alphabet, $H: A^* \to A^*$ any endomorphism (possibly erasing, with bounded letters, or non-elementary), and $u, v \in A^*$. Then the sequence
$$\bigl(\operatorname{cmp}_{\text{lex}}(H^m(u), H^m(v))\bigr)_{m \ge 0} \in \{<, =, >\}^{\mathbb{N}}$$
is **eventually periodic**, and its preperiod and period are **effectively computable**.

*Proof.* Apply Theorem 3.2 to get $H^m = \beta \circ E^{m-s} \circ \alpha$ ($m \ge s$). Handle $0 \le m < s$ directly (and $|C| = 0$ trivially). Construct $F = E^p$ via Lemma 3.3 and split $m = s + q p + r$ ($0 \le r < p$). It suffices to prove eventual periodicity (with computable preperiod and period) of $\operatorname{cmp}_{\text{lex}}(\beta(F^q(u_0)), \beta(F^q(v_0)))$ for fixed $u_0, v_0 \in C^*$.

Let $L_\beta := D(\beta) + 1$, $M_0 := \max(D(F) + \max_{c \in C} |F(c)| + 1,\; L_\beta)$, and $L_{\text{buf}} := \max\bigl((D(F) + M_0 + 1)(M_0 + 1),\; L_\beta\bigr)$.
For $q \ge 0$, let $(U_q, V_q)$ be the exact reduced pair obtained by stripping $\operatorname{lcp}(F^q(u_0), F^q(v_0))$. Write any $W \in C^*$ uniquely as $W = w_W \cdot \hat{W}$ with $w_W \in C_0^*$ and $\hat{W}$ empty or starting with a letter of $C_{\text{grow}}$.

**Step 1 (Terminal Case Analysis — Closed-Form Eventually Periodic Solution).**
Call $(U_q, V_q)$ an **Exact Collision (Case 5e)** if $U_q, V_q \neq \varepsilon$, $\hat{U}_q = g_U \hat{U}'_q \neq \varepsilon$, $\hat{V}_q = g_V \hat{V}'_q \neq \varepsilon$, $w_U p(g_U) = w_V p(g_V)$, and $\tau(g_U) = \tau(g_V)$. Note that because $\operatorname{lcp}(U_q, V_q) = \varepsilon$, at most one of $w_U, w_V$ is non-empty, so $w_U p(g_U) = w_V p(g_V)$ automatically implies $\max(|w_U|, |w_V|) \le \max_{g \in C_{\text{grow}}} |p(g)| < \max|F|$.
Whenever $(U_q, V_q)$ is **not** in Case 5e, we solve $\operatorname{cmp}_{\text{lex}}(\beta(F^m(U_q)), \beta(F^m(V_q)))$ for **all $m \ge 0$** in closed form:
- *Case 1 ($U_q = \varepsilon$ or $V_q = \varepsilon$):* Constant for all $m \ge 0$.
- *Case 2 ($w_U \neq \varepsilon$ and $w_V \neq \varepsilon$):* Since $\text{first}(U_q) \neq \text{first}(V_q)$ are distinct letters of $C_0$ fixed by $F$, $\operatorname{lcp}(F^m(U_q), F^m(V_q)) = \varepsilon$ for all $m \ge 0$. By bounded delay of $\beta$, $\operatorname{cmp}_{\text{lex}}$ depends only on $\operatorname{pref}_{L_\beta}(F^m(U_q))$ and $\operatorname{pref}_{L_\beta}(F^m(V_q))$, which are eventually periodic by Lemma 3.4.
- *Case 3/4 (one of $\hat{U}_q, \hat{V}_q$ is empty, say $\hat{U}_q = \varepsilon$, $\hat{V}_q = g_V \hat{V}'_q$, $w_V = \varepsilon$, $h_V = \tau(g_V)$):* For $m \ge 1$, $F^m(U_q) = w_U$ (constant) and $F^m(V_q) = B_m \cdot R_m$ where $B_m = p(g_V) p(h_V)^{m-1} \in C_0^*$ and $R_m = h_V t(h_V) \cdots F^{m-2}(t(h_V)) F^{m-1}(t(g_V) F(\hat{V}'_q))$. Note that $\operatorname{pref}_{L_\beta}(R_m)$ is **always eventually periodic in $m$**: if $t(h_V) \neq \varepsilon$, then $|t(h_V) \cdots F^{m-2}(t(h_V))| \ge m - 1$, so $\operatorname{pref}_{L_\beta}(R_m)$ is constant for $m \ge L_\beta + 2$; if $t(h_V) = \varepsilon$, then $R_m = h_V F^{m-1}(t(g_V) F(\hat{V}'_q))$, whose length-$L_\beta$ prefix is eventually periodic by Lemma 3.4. Comparing the fixed word $w_U$ against $B_\infty = p(g_V) p(h_V)^\omega$ (or $p(g_V)$ if $p(h_V) = \varepsilon$) yields either $w_U \le_{\text{pref}} B_m$ for all $m \ge m_0$ (constant `<`), or a fixed disagreement in $C_0$ (or after $B_m = p(g_V)$ with $w_U$ remaining vs $R_m$), giving an eventually periodic sequence.
- *Case 5 (both $\hat{U}_q = g_U \hat{U}'_q$ and $\hat{V}_q = g_V \hat{V}'_q$ non-empty, at most one of $w_U, w_V$ non-empty, not Case 5e):* Let $h_U = \tau(g_U), h_V = \tau(g_V)$. For all $m \ge 1$, by Lemma 3.3(3),
  $$F^m(U_q) = A_m \cdot L_m, \qquad F^m(V_q) = B_m \cdot R_m,$$
  where $A_m = A_1 p(h_U)^{m-1}$, $B_m = B_1 p(h_V)^{m-1}$ ($A_1 = w_U p(g_U)$, $B_1 = w_V p(g_V)$), and both $\operatorname{pref}_{L_\beta}(L_m)$ and $\operatorname{pref}_{L_\beta}(R_m)$ are eventually periodic in $m$.
  - *Subcase 5a ($A_\infty$ and $B_\infty$ disagree at a finite index $L_{\text{dis}}$ in $C_0$, detected within Fine–Wilf length $\max(|A_1|,|B_1|)+|p(h_U)|+|p(h_V)|$):* For all $m \ge m_0$ with $|A_m|, |B_m| > L_{\text{dis}}$, $F^m(U_q)$ and $F^m(V_q)$ disagree at $L_{\text{dis}}$ in $C_0$, with eventually periodic length-$L_\beta$ suffixes thereafter.
  - *Subcase 5b (no $C_0$-disagreement and $|p(h_U)| \neq |p(h_V)|$, WLOG $|p(h_U)| > |p(h_V)|$):* Choose $m_0 \ge 1$ such that $|A_m| - |B_m| \ge L_\beta + 1$ (and $|B_m| \ge |A_1|$ if $p(h_V) \neq \varepsilon$) for all $m \ge m_0$. Stripping $B_m$ leaves a length-$L_\beta$ prefix of $A_m[|B_m|:]$ that is constant (if $p(h_V) = \varepsilon$) or purely periodic in $m$ with period dividing $|p(h_U)|$ (if $p(h_V) \neq \varepsilon$), starting in $C_0$, vs $R_m$ (starting with $h_V \in C_{\text{grow}} \neq C_0$, eventually periodic length-$L_\beta$ prefix). (The finitely many $m < m_0$, including any single tie $|A_{m^*}| = |B_{m^*}|$, are evaluated directly!)
  - *Subcase 5c (no $C_0$-disagreement, $|p(h_U)| = |p(h_V)|$, and $|A_1| \neq |B_1|$, WLOG $|A_1| > |B_1|$):* For all $m \ge 1$, $|A_m| - |B_m| = |A_1| - |B_1| =: d > 0$ and $A_m = B_m \cdot \delta$ for a **constant** non-empty word $\delta \in C_0^+$ (specifically $A_1[|B_1|:]$ if $p(h_U) = \varepsilon$, or $\operatorname{pref}_d(p(h_V)^\omega)$ if $p(h_V) \neq \varepsilon$). Stripping $B_m$ leaves $\delta L_m$ (starting in $C_0$) vs $R_m$ (starting with $h_V \in C_{\text{grow}}$), eventually periodic in $m$.
  - *Subcase 5d ($A_m = B_m$ for all $m \ge 1$ and $h_U \neq h_V$):* Since $A_1 = B_1$ forces $\max(|w_U|, |w_V|) < \max|F|$ and we are not in Case 5e, $A_1 = B_1$ forces $h_U \neq h_V$. Stripping $A_m = B_m$ leaves $L_m$ (starting with $h_U$) vs $R_m$ (starting with $h_V \neq h_U$), eventually periodic in $m$.

**Step 2 (3-Tag Finite Buffer Automaton for Case 5e).**
For any $W \in C^*$, define its finite buffer summary $\operatorname{buf}(W) = (P, \text{tag}) \in C^{\le L_{\text{buf}} + M_0} \times \{\texttt{EXACT}, \texttt{BARRIER}, \texttt{TRUNC}\}$ by scanning $W$ up to index $L_{\text{buf}}$:
- If $W$ contains a maximal $C_0$-run of length $> M_0$ starting at an earliest index $i < L_{\text{buf}}$, set $\operatorname{buf}(W) = (W[:i + M_0], \texttt{BARRIER})$.
- Else if $|W| \le L_{\text{buf}}$, set $\operatorname{buf}(W) = (W, \texttt{EXACT})$.
- Else set $\operatorname{buf}(W) = (W[:L_{\text{buf}}], \texttt{TRUNC})$.

Let $S_q := (\operatorname{buf}(U_q), \operatorname{buf}(V_q))$. We claim that whenever step $q$ is in Case 5e:
1. *Membership in Case 5e is determined by $S_q$:* Since $M_0 > \max|F|$, any $C_0$-prefix of length $\le \max|F|$ and the immediately following growing letter are completely visible inside $P_U$ and $P_V$.
2. *$\operatorname{cmp}_{\text{lex}}(\beta(U_q), \beta(V_q))$ is determined by $S_q$:* Any non-`EXACT` tag satisfies $|P| \ge M_0 \ge L_\beta > D(\beta)$, so by bounded delay of $\beta$, $\beta(P_U)$ and $\beta(P_V)$ determine $\operatorname{cmp}_{\text{lex}}(\beta(U_q), \beta(V_q))$.
3. *Either step $q+1$ exits Case 5e, or $S_{q+1}$ is uniquely determined by $S_q$:*
   Let $X = F(P_U), Y = F(P_V)$.
   - If $t_U = \texttt{TRUNC}$: $P_U$ has length $L_{\text{buf}}$ and no $C_0$-run of length $> M_0$, so every disjoint block of length $M_0 + 1$ in $P_U$ contains at least one letter of $C_{\text{grow}}$, giving $|P_U|_{C_{\text{grow}}} \ge \lfloor L_{\text{buf}} / (M_0 + 1) \rfloor \ge D(F) + M_0 + 1$. Since $|F(c)| = 1$ on $C_0$ and $|F(g)| \ge 2$ on $C_{\text{grow}}$, $|X| \ge L_{\text{buf}} + D(F) + M_0 + 1 > D(F)$.
   - If $t_U = \texttt{BARRIER}$: $P_U$ ends with $M_0$ letters of $C_0$, so $|X| \ge M_0 > D(F)$.
   Since $\text{first}(U_q) \neq \text{first}(V_q)$ and $|\Delta_q| := |\operatorname{lcp}(F(U_q), F(V_q))| \le D(F)$, we have $\Delta_q = \operatorname{lcp}(X, Y)$ (unless an `EXACT` side is a prefix of the other, which empties it and exits Case 5e). Setting $X' = X[|\Delta_q|:]$:
   - If $t_U = \texttt{EXACT}$: $X' = U_{q+1}$ exactly, determining $\operatorname{buf}(U_{q+1})$.
   - If $t_U = \texttt{TRUNC}$: $|X'| \ge L_{\text{buf}} + M_0 + 1$, so for every $j < L_{\text{buf}}$, $j + M_0 + 1 \le |X'|$, unambiguously determining whether any $C_0$-run starting at $j < L_{\text{buf}}$ has length $> M_0$, hence determining $\operatorname{buf}(U_{q+1})$.
   - If $t_U = \texttt{BARRIER}$: write $P_U = W[:i] \cdot z_0$ ($|z_0| = M_0$), so $U_q = W[:i] \cdot z_0 \cdot z_{\text{rem}} \cdot Y'$ ($z_{\text{rem}} \in C_0^+$) and $X = F(W[:i]) \cdot z_0$. If $|\Delta_q| \ge |F(W[:i])|$, then $U_{q+1}$ starts with a $C_0$-run of length $\ge (M_0 + 1) - D(F) \ge \max|F| + 2 > \max|F|$, **forcing step $q+1$ to exit Case 5e**! If $|\Delta_q| < |F(W[:i])|$, let $j_{\text{bar}}$ be the start of the maximal trailing $C_0$-run of $X'$ (which contains $z_0$ and merges with $z_{\text{rem}}$ to length $> M_0$). If $j_{\text{bar}} = 0$, then $U_{q+1}$ starts with a $C_0$-run of length $> M_0 > \max|F|$ and exits Case 5e; otherwise $X'[j_{\text{bar}} - 1] \in C_{\text{grow}}$, so every $C_0$-run starting before $\min(j_{\text{bar}}, L_{\text{buf}})$ terminates strictly before $j_{\text{bar}}$ inside $X'$, and if $j_{\text{bar}} \ge L_{\text{buf}}$ then $|U_{q+1}| > |X'| \ge L_{\text{buf}} + M_0 > L_{\text{buf}}$ yields `TRUNC` (unless an earlier `BARRIER` starts before $L_{\text{buf}}$). In all cases $\operatorname{buf}(U_{q+1})$ is uniquely determined by $X'$!

**Step 3 (Algorithm and Guaranteed Termination).**
Step $q = 0, 1, 2, \dots$ on the exact reduced pair $(U_q, V_q)$ while tracking $S_q$. Since the state space of $S_q$ is finite, within finitely many steps either:
- $(U_q, V_q)$ exits Case 5e, in which case Step 1 solves all remaining $m \ge 0$ in closed form using the exact $(U_q, V_q)$; or
- $S_{q_2} = S_{q_1}$ repeats ($q_1 < q_2$) with all steps $q_1, \dots, q_2 - 1$ in Case 5e, in which case by induction on $k \ge q_1$ the trajectory stays in Case 5e forever with period $q_2 - q_1$ and $\operatorname{cmp}_{\text{lex}}(\beta(U_k), \beta(V_k))$ is purely periodic with period $q_2 - q_1$ for all $k \ge q_1$. $\square$

---

## 5. Decidability of Two-Variable Seed-Gap Dominance (Problem 6C)

**Theorem 5.1 (Decidability of Two-Variable Seed-Gap Dominance).**
Let $G: A^* \to A^*$ be a stabilized endomorphism on $A = A_a \sqcup B$ (Section 2.2). Let $U_0, \alpha, \beta \in A^+$ with $\alpha$ ending in $x_1 \in A_a$, $\beta$ starting with $y_1 \in A_a$, $L_{\text{end}}(x_1) = x_1$, $F(y_1) = y_1$, and $\sigma = (r_{x_1}, w_1, p_{y_1})$ ($w_1 \in B^*$). Let $k_0 \ge 2$, and suppose that for all $m \ge 0$ and $k \ge k_0$, either $G^m(U_0)$ and $G^m(\alpha g(\sigma; k) \beta)$ are prefix-incomparable or equal (never a proper prefix of one another). Then it is **decidable** whether
$$\forall m \ge 0,\; \forall k \ge k_0,\qquad G^m(U_0) \prec_{\text{lex}} G^m\bigl(\alpha \cdot g(\sigma; k) \cdot \beta\bigr).$$

*Proof.*
**Step 1 ($A_a$-prefix alignment via Theorem 4.1).** Let $x_a = \pi_a(\alpha)$, $y_a = \pi_a(U_0)$. Since $G_a$ is primitive (purely growing), use Theorem 4.1 to decide whether $\exists m \ge 0$ such that $G_a^m(x_a) \le_{\text{pref}} G_a^m(y_a)$.
- If no such $m$ exists, then $G^m(U_0)$ and $G^m(\alpha g(\sigma; k) \beta)$ disagree strictly before the gap $g(\sigma; k)$ for all $m \ge 0$ and $k \ge k_0$; the condition reduces to the 1-variable query $\forall m \ge 0,\, G^m(U_0) \prec_{\text{lex}} G^m(\alpha)$ (Theorem 4.2).
- Otherwise let $m_1 \ge 0$ be minimal with $G_a^{m_1}(x_a) \le_{\text{pref}} G_a^{m_1}(y_a)$. Check the finitely many $0 \le m < m_1$ directly via $G^m(U_0) \prec_{\text{lex}} G^m(\alpha)$. For $m \ge m_1$, by Lemma 2.4(2), shifting to $m' = m - m_1$ replaces $U_0 \leftarrow G^{m_1}(U_0)$, $\alpha \leftarrow \widetilde{\alpha}_{m_1}$, $\beta \leftarrow \widetilde{\beta}_{m_1}$, and $k_0 \leftarrow k_0 + m_1$, where now $\pi_a(\alpha) \le_{\text{pref}} \pi_a(U_0)$.

**Step 2 (Prefix cancellation via Theorem 4.2).** Split $U_0 = \alpha' \cdot u$ immediately after the $|\pi_a(\alpha)|$-th $A_a$-letter of $U_0$, so $\pi_a(\alpha') = \pi_a(\alpha)$ (both ending in $x_1$) and $u \in A^*$ (specifically $u = g_{\text{ref}} \cdot \beta'$ starting with $g_{\text{ref}} \in B^*$ followed by $\beta'$ starting in $A_a$ if $|\pi_a(\alpha)| < |\pi_a(U_0)|$, or $u \in B^*$ if $|\pi_a(\alpha)| = |\pi_a(U_0)|$). Construct the auxiliary morphism $\widetilde{G}$ on $A \sqcup \{\bar{x} : x \in A_a\}$ by $\widetilde{G}|_A = G$ and $\widetilde{G}(\bar{x}) = \operatorname{pre}_B(G(x)) \cdot \overline{L_{\text{end}}(x)}$ (removing the trailing $B$-suffix of $G(x)$, with $\bar{x}$ ordered identically to $x$). Although $\operatorname{ord}(\bar{x}) = \operatorname{ord}(x)$ is non-injective on $A \sqcup \overline{A_a}$, barred letters occur solely as the terminal letter of $\widetilde{\alpha}'_m$ and $\widetilde{\alpha}_m$, which share the exact same $A_a$-length, so a barred letter $\bar{x}$ can never align with an unbarred $x$ and no false tie beyond $D(\beta)$ can occur. Then $\widetilde{G}^m(\alpha'[:-1]\overline{x_1})$ and $\widetilde{G}^m(\alpha[:-1]\overline{x_1})$ equal $\widetilde{\alpha}'_m$ and $\widetilde{\alpha}_m$ (with barred final letter), which have the exact same $A_a$-length and both end in $A_a$, hence are never proper prefixes of one another. By Theorem 4.2, $d_m := \operatorname{cmp}_{\text{lex}}(\widetilde{\alpha}'_m, \widetilde{\alpha}_m)$ is eventually periodic with computable preperiod $m_{\text{pre}}$ and period $P_{\text{eq}}$.
- If $d_m = +1$ for any $m$, return `False`.
- If $d_m = -1$ for all $m$, return `True`.
- For each $m$ with $d_m = 0$, $\widetilde{\alpha}'_m = \widetilde{\alpha}_m$ AND both $G^m(\alpha')$ and $G^m(\alpha)$ end with the identical trailing $B$-suffix $s_m = \operatorname{suf}_B(G^m(x_1))$. Cancelling $\widetilde{\alpha}_m \cdot s_m$ reduces the comparison at $m$ to:
  $$G^m(u) \prec_{\text{lex}} G^m\bigl(g(\sigma; k) \cdot \beta\bigr).$$

**Step 3 (Core 2-Variable Solver on $E$ and $F = E^Q$).** Apply Theorem 3.2 to $G$: $G^m = \gamma \circ E^{m-s} \circ \phi$ ($m \ge s$). Handle the finitely many $m < \max(m_{\text{pre}}, s)$ with $d_m = 0$ directly (fixed-$m$ comparison of a fixed finite word $G^m(u)$ against $G^m(g(\sigma; k)\beta)$ for $k \ge k_0$, immediately decidable via Lemma 3.4 and Subcase I-A below when $\hat{r}$ contains a growing letter). Construct $F = E^Q$ via Lemma 3.3 with $Q$ refined to a multiple of $P_{\text{eq}}$ so $d_m$ is constant on each residue class $m = s + n Q + t \ge \max(m_{\text{pre}}, s)$ ($0 \le t < Q$). Using the intertwining identity $\phi \circ G = E \circ \phi$, for each active residue class $t$ we set $\hat{u} = E^t(\phi(u))$, $\hat{r} = E^t(\phi(r_{x_1}))$, $\hat{w}_1 = E^t(\phi(w_1))$, $\hat{p} = E^t(\phi(p_{y_1}))$, $\hat{\beta} = E^t(\phi(\beta))$, and decide
$$\forall n \ge n_{\text{start}},\; \forall k \ge k_0,\qquad \gamma\bigl(F^n(\hat{u})\bigr) \prec_{\text{lex}} \gamma\bigl(F^n(\hat{v}_k)\bigr),$$
where $\hat{v}_k := \hat{r} E(\hat{r}) \cdots E^{k-2}(\hat{r}) E^{k-1}(\hat{w}_1) E^{k-2}(\hat{p}) \cdots \hat{p} \hat{\beta}$. Let $C_B := \{c \in C : \gamma(c) \in B^*\}$. Then $\hat{r}, \hat{w}_1, \hat{p} \in C_B^*$, while $\hat{\beta}$ always contains a letter in $C \setminus C_B \subseteq C_{\text{grow}}$ (because $G_a$ is primitive, any letter producing $A_a$-letters grows to $\infty$). Set $L_\gamma := D(\gamma) + 1$. Note that if $\hat{u} \in C_0^*$ (which can only arise when $|\pi_a(\alpha)| = |\pi_a(U_0)|$ and $u \in B^*$), then $F^n(\hat{u}) = \hat{u}$ is constant in $n$: if $\hat{u} = \varepsilon$ the strict inequality holds trivially since $\hat{\beta} \neq \varepsilon$, and if $\hat{u} \in C_0^+$ then comparing the constant word $\hat{u}$ against $F^n(\hat{v}_k)$ collapses immediately to finitely many 1-variable queries (via Subcase I-A when $\hat{r}$ or $t(h_G)$ is growing, or once the leading $C_0$-prefix exceeds $|\hat{u}| + L_\gamma + 1$). Assume therefore that $\hat{u}$ contains a letter of $C_{\text{grow}}$ (automatic whenever $|\pi_a(\alpha)| < |\pi_a(U_0)|$, since then $\hat{u}$ contains a letter of $C \setminus C_B$).

We exhaust all possibilities for $(\hat{r}, \hat{w}_1, \hat{p})$:

- **Subcase I-A ($\hat{r}$ contains a letter of $C_{\text{grow}}$):**
  Since $E$ is non-erasing, $\hat{R}_{k-1} := \hat{r} E(\hat{r}) \cdots E^{k-2}(\hat{r})$ converges monotonically to the fixed infinite word $\widehat{\mathbf{R}} = \prod_{j=0}^\infty E^j(\hat{r}) \in C_B^\omega$, which contains infinitely many letters of $C_{\text{grow}}$. Strip $P = \operatorname{lcp}(\hat{u}, \widehat{\mathbf{R}})$ ($|P| < |\hat{u}|$ by the non-proper-prefix hypothesis, since $\hat{u} \le_{\text{pref}} \widehat{\mathbf{R}}$ would force $G^m(U_0) <_{\text{pref}} G^m(\alpha g(\sigma; k)\beta)$ for sufficiently large $k$), and run the 3-tag Buffer Automaton of Theorem 4.2 on $(\hat{u}[|P|:],\, \widehat{\mathbf{R}}[|P|:])$:
  - If it repeats a Case 5e buffer state, it never reads past index $K_{\text{read}} = |P| + L_{\text{buf}} + M_0$ of $\widehat{\mathbf{R}}$.
  - If it exits Case 5e at a finite step $n_0$ into the Terminal Solver, since $\widehat{\mathbf{R}}$ has infinitely many growing letters, $V_{n_0} = F^{n_0}(\widehat{\mathbf{R}}[|P|:])[\text{cut}:]$ has a finite leading $C_0$-run $w_V$ followed by a growing letter $g_V$ plus $\operatorname{pref}_{L_\gamma}(\text{rest}_V)$. Because every non-Case-5e state in Step 1 of Theorem 4.2 (including Subcase 5b, where $|p(h_U)| \neq |p(h_V)| \implies h_U \neq h_V$) depends for all $m \ge 0$ only on $w_V$, $g_V$, and $\operatorname{pref}_{L_\gamma}(\text{rest}_V)$, the entire Terminal Solver reads only a computable finite prefix $K_{\text{read}}$ of $\widehat{\mathbf{R}}$.
  Choosing $K^* \ge k_0$ minimal with $|\hat{R}_{K^*-1}| > K_{\text{read}}$, every $k \ge K^*$ produces the exact same sequence $(\operatorname{cmp}_{\text{lex}}(\gamma(F^n(\hat{u})), \gamma(F^n(\hat{v}_k))))_{n \ge n_{\text{start}}}$ as $k = K^*$. Checking $k = k_0, \dots, K^*$ via Theorem 4.2 decides Subcase I-A.

- **Subcase I-B ($\hat{r} \in C_0^+$):**
  Split $k - 1 = Q \ell + \rho$ ($0 \le \rho < Q$), checking $\ell = 0$ (if $\rho + 1 \ge k_0$) by Theorem 4.2. Define $r_Q := \hat{r} E(\hat{r}) \cdots E^{Q-1}(\hat{r}) \in C_0^+$ and $r_\rho := \hat{r} \cdots E^{\rho-1}(\hat{r}) \in C_0^*$. Then $F^n(\hat{u}) = A_n \cdot L_n$ ($A_n = A_1 p(h_u)^{n-1} \in C_0^*$) and $F^n(\hat{v}_{Q\ell + \rho + 1}) = B(n, \ell) \cdot R(n, \ell)$ where $B(n, \ell) \in C_0^*$ has the unified form
  $$B(n, \ell) = r_Q^\ell \cdot s_0 \cdot p_Q^\ell \cdot s_1 \cdot p(h_w)^{n + c_\ell \ell + c_0}$$
  with $c_\ell \in \{0, 1\}$, $h_w \in \operatorname{Fix}(\tau)$, and $b := |r_Q| + |p_Q| + c_\ell |p(h_w)| \ge |r_Q| \ge 1$, depending on whether $\hat{w}_1 \notin C_0^*$ (Subcase B1, $c_\ell = 1$), $\hat{w}_1 \in C_0^*, \hat{p} \notin C_0^*$ (Subcase B2, $c_\ell = 1$, using $E^{k-1-t}(\hat{p}) = F^{\ell - t}(E^{t(Q-1)+\rho}(\hat{p}))$ for $t \ge 1$), or $\hat{w}_1, \hat{p} \in C_0^*$ (Subcase B3, $c_\ell = 0$, $h_w$ from $\hat{\beta}$). In all three subcases, $\operatorname{pref}_{L_\gamma}(R(n, \ell))$ is eventually periodic in a single linear index $d_n n + d_\ell \ell + d_0$ (after peeling finitely many small $\ell$ checked by Theorem 4.2): indeed, in Subcases B1/B2 if $t(h_w) = \varepsilon$ and $t(g_w) F(\text{rest}_w) \in C_0^*$, the tail spills into the immediately following factor, which yields a length-$L_\gamma$ prefix that is eventually periodic in $n$ (if $\hat{p} = \varepsilon$, from $F^n(\hat{\beta})$), constant for $\ell \ge L_\gamma + 2$ (if $\hat{p} \in C_0^+$), or eventually periodic in $n + \ell$ (if $\hat{p} \notin C_0^*$, from $F^{n + \ell - t}(E^{t(Q-1)+\rho}(\hat{p}))$).
  We decide $\gamma(A_n L_n) \prec_{\text{lex}} \gamma(B(n, \ell) R(n, \ell))$ over $(n, \ell) \ge (n_{\min}, \ell_{\min})$ by exact linear comparison of the $C_0$-prefixes:
  1. If $A_\infty \neq r_Q^\omega$ (or $p(h_u) = \varepsilon$), let $j_0 = |\operatorname{lcp}(A_\infty, r_Q^\omega)|$ (or $|A_1|$); for $\ell \ge \ell_1$ with $\ell_1 |r_Q| > j_0 + L_\gamma$, the comparison is independent of $\ell$, reducing to finitely many 1-variable calls ($\ell < \ell_1$ and $\ell = \ell_1$).
  2. If $A_\infty = r_Q^\omega$ and a subsequent $C_0$-segment ($s_0 p_Q^\omega$ or $s_1 p(h_w)^\omega$) disagrees with $A_\infty$ at a finite offset $j_1$, comparing $|A_n|$ against the disagreement position splits the $(n, \ell)$-quadrant into two bulk half-planes (each periodic in $(n, \ell)$ mod a finite modulus, checked via exact integer linear inequalities) plus $2L_\gamma + 1$ linear Diophantine lines $a_1 n + b_1 \ell = d$, each yielding empty, finite, or a single ray $(n_0 + d_n t, \ell_0 + d_\ell t)$ on which both length-$L_\gamma$ prefixes are eventually periodic in $t$.
  3. If all of $A_n$ and $B(n, \ell)$ are prefixes of the same periodic word $A_\infty$, then $\Delta(n, \ell) := |B(n, \ell)| - |A_n| = a n + b \ell + c$ with $a = |p(h_w)| - |p(h_u)|$ and $b \ge 1$.
     - Bulk regions $\Delta > L_\gamma$ and $\Delta < -L_\gamma$ depend only on $(n, \ell)$ modulo a finite modulus (decided by linear inequalities).
     - Each line $\Delta(n, \ell) = d$ for $d \in \{-L_\gamma, \dots, L_\gamma\} \setminus \{0\}$, or $d = 0$ with $h_u \neq h_w$, has distinct first letters after stripping the shorter $C_0$-prefix and reduces to a finite set or single ray with eventually periodic length-$L_\gamma$ prefixes.
     - Crucially, on the line $\Delta(n, \ell) = 0$ when **$h_u = h_w$**, we have $|p(h_u)| = |p(h_w)|$, hence **$a = 0$** while **$b \ge 1$**! Thus $b \ell + c = 0$ has **at most one integer solution** $\ell = \ell^* = -c/b$, which is a single 1-variable instance of Theorem 4.2!

- **Subcase II ($\hat{r} = \varepsilon$):**
  Split $k - 1 = Q \ell + \rho$:
  - *II-1 & II-3 ($\hat{w}_1 \in C_0^*$ and $\hat{p} = \varepsilon$):* Independent of $\ell \ge 1$; single call to Theorem 4.2.
  - *II-2 & II-4 ($\hat{w}_1 \in C_0^*$ and $\hat{p} \in C_0^+$):* Identical to Subcase I-B3 (with $r_Q = \varepsilon$, $p_Q \neq \varepsilon$, so $b = |p_Q| \ge 1$).
  - *II-5 ($\hat{w}_1 \notin C_0^*$, or $\hat{w}_1 \in C_0^*$ and $\hat{p} \notin C_0^*$):* Let $W_{\text{grow}} = w_G g_G \text{rest}_G$ be the leading growing factor ($E^\rho(\hat{w}_1)$ or $E^{Q+\rho-1}(\hat{p})$), with leading $C_0$-prefix $c_{\text{lead}}$ and $h_G = \tau(g_G)$.
    - *II-5a ($p(h_G) \neq \varepsilon$):* Identical to Subcase I-B1/B2 (with $r_Q = \varepsilon$, $c_\ell = 1$, $b = |p(h_G)| \ge 1$).
    - *II-5b(i) ($p(h_G) = \varepsilon$ and $t(h_G) \notin C_0^*$):* Since $F(h_G) = h_G t(h_G)$, $F^\ell(h_G)$ converges monotonically to the infinite word $F^\omega(h_G) \in C_B^\omega$ containing infinitely many growing letters. Identical to Subcase I-A using the 3-tag Buffer Automaton on $(\hat{u},\, s_0 F^\omega(h_G))$ ($s_0 = c_{\text{lead}} w_G p(g_G)$).
    - *II-5b(ii) ($p(h_G) = \varepsilon$ and $t(h_G) \in C_0^+$):* Here $F^j(h_G) = h_G t(h_G)^j$. Check small $n = 0$ and small $\ell$ so $n + \ell - 1 - e_{\text{shift}} \ge L_\gamma + 2$. If $p(h_u) \neq \varepsilon$ or $A_1 \neq s_0$ or $h_u \neq h_G$, the right side agrees with $s_0 h_G t(h_G)^\omega$ past $s_0$ for $> L_\gamma$ letters, independent of $\ell$, reducing to Theorem 4.2. Otherwise $A_n = s_0$ for all $n \ge 1$ and $h_u = h_G$ (so $t(h_u) = t(h_G) \in C_0^+$). Cancelling the identical prefix $s_0 \cdot h_G \cdot t(h_G)^{n-1}$ from both sides leaves $F^{n-1}(u_{\text{new}})$ on the left, where $u_{\text{new}} := t(g_u) F(\text{rest}_u)$, vs $t(h_G)^{\ell'} \cdot F^{n + \ell' - 1}(t(g_G) F(\text{rest}_G)) \cdots$ ($\ell' := \ell - e_{\text{shift}} \ge 1$) on the right:
      - If $u_{\text{new}} \in C_0^*$ (which can only arise when $|\pi_a(U_0)| = |\pi_a(\alpha)|$ and $\hat{u} \in C_B^* \setminus C_0^*$), then $F^{n-1}(u_{\text{new}}) = u_{\text{new}}$ is constant for all $n \ge 1$ while the right side begins with $t(h_G)^{\ell'} \in C_0^+$ ($|t(h_G)| \ge 1$). Hence for all $\ell' \ge \ell'_1 := \max(\ell'_{\text{start}}, \lceil(|u_{\text{new}}| + L_\gamma + 2)/|t(h_G)|\rceil)$ and all $n \ge 1$, the comparison $\gamma(u_{\text{new}}) \prec_{\text{lex}} \gamma(t(h_G)^{\ell'} \cdots)$ is independent of both $n$ and $\ell'$, reducing to finitely many 1-variable instances $\ell' = \ell'_{\text{start}}, \dots, \ell'_1$ via Theorem 4.2.
      - Otherwise $u_{\text{new}}$ contains a letter of $C_{\text{grow}}$ (automatic whenever $|\pi_a(U_0)| > |\pi_a(\alpha)|$, since then $\hat{u} \notin C_B^*$ while $h_u = h_G \in C_B$), and checking $n = 1$ (if $n_{\text{start}} \le 1$) leaves a **non-empty** $C_0$-power $r'_Q = t(h_G) \in C_0^+$ in front on the right, reducing directly to **Subcase I-B** (which terminates without recursion)! $\square$

---

## 6. Complete Characterization in Case B ($\pi_a(\mathbf{w}) = v^\omega$ Periodic)

Suppose $a \in R(u)$ and $\mathbf{x} = \pi_a(\mathbf{w})$ is periodic. Since $f_a$ is primitive, every prefix of $\mathbf{x}$ occurs infinitely often, so $\mathbf{x} = v^\omega$ is purely periodic for a primitive word $v = c_0 c_1 \cdots c_{p-1}$ ($c_0 = a$, $p \ge 1$) with $G_a(v) = v^{d_G}$ ($d_G \ge 2$). If $B = \emptyset$, then $\mathbf{w} = v^\omega$ is purely periodic and **never** infinite Lyndon. Assume $B \neq \emptyset$.

Define the phase map $\psi : \mathbb{Z}/p\mathbb{Z} \to \mathbb{Z}/p\mathbb{Z}$ by $\psi(i) := |G_a(c_0 \cdots c_{i-1})| \bmod p$ ($0 \le i < p$). Replacing $G$ by a power $G^{m_\psi}$ ($m_\psi \ge 1$) ensures $\psi^2 = \psi$ is idempotent, while keeping $G_a$ of primitivity exponent $1$ and $L_{\text{end}}^2 = L_{\text{end}}$, $F^2 = F$. Write $\mathbf{w} = c_0 g_0 c_1 g_1 c_2 g_2 \cdots$ ($c_{kp+s} = c_s$, $g_n \in B^*$). Let $b_s := |G_a(c_0 \cdots c_s)| - 1$ for $0 \le s < p$. Then the boundary gap map $\Phi_G(k p + s) := k d_G p + b_s$ maps the gap $g_{kp+s}$ to
$$g_{\Phi_G(k p + s)} = u_s \cdot G(g_{kp+s}) \cdot v_s \qquad (u_s = r_{c_s},\; v_s = p_{c_{(s+1)\bmod p}}).$$
Notice $\Phi_G(n) > n$ for **every** $n \ge 0$, because $|G_a(c_0)| \ge 2$ and $|G_a(c_i)| \ge 1$ imply $b_s \ge s + 1 > s$, so $\Phi_G(kp+s) = k d_G p + b_s \ge kp + s + 1 > n$.

**Lemma 6.1 (Universal Anti-Collision Lemma).**
Set $E := 1$ if $p = 1$, and $E := 2$ if $p \ge 2$, and set $D := d_G^{E+1} p$.
1. For every $t' = (q d_G + r) p$ ($q \ge 0$, $1 \le r \le d_G - 1$) and all $s_1, s_2 \in \{0, \dots, p-1\}$, letting $b_s^{(E)} := \Phi_G^E(s)$,
   $$t' + b_{s_1}^{(E)} \not\equiv b_{s_2}^{(E)} \pmod{d_G^E p}.$$
2. If $G^m(g_i) = G^m(g_{t'+i})$ for all $0 \le i < D$ for some $m \ge 0$ and some $t' = (q d_G + r) p$ ($1 \le r \le d_G - 1$), then $\mathbf{w}$ is **purely periodic**.

*Proof.* (1) If $p = 1$, $b_0^{(1)} = d_G - 1$, so $b_0^{(1)} - b_0^{(1)} = 0 \not\equiv r \pmod{d_G}$. Now let $p \ge 2$, $E = 2$, and suppose $t' \equiv b_{s_2}^{(2)} - b_{s_1}^{(2)} \pmod{d_G^2 p}$. Note $s_1 \neq s_2$ (as $t' \not\equiv 0 \pmod{d_G^2 p}$). Letting $u_{\text{cyc}}$ be the consecutive cyclic factor of $v^\omega$ starting at index $(s_1 + 1) \bmod p$ and ending at $s_2$ (namely $c_{s_1+1} \cdots c_{s_2}$ if $s_2 > s_1$, or $c_{s_1+1} \cdots c_{p-1} c_0 \cdots c_{s_2}$ if $s_2 < s_1$, adding $d_G^2 p$ to $b_{s_2}^{(2)} - b_{s_1}^{(2)}$ in the wrap-around case), we have $b_{s_2}^{(2)} - b_{s_1}^{(2)} \equiv |G_a^2(u_{\text{cyc}})| \pmod{d_G^2 p}$. Set $i_1 := (s_1 + 1) \bmod p$ and $i_2 := (s_2 + 1) \bmod p$.
- If $\psi(i_1) \neq \psi(i_2)$: since $\psi^2 = \psi$, $\psi^2(i_1) \neq \psi^2(i_2)$, so $p \nmid |G_a^2(u_{\text{cyc}})|$, contradicting $p \mid t'$.
- If $\psi(i_1) = \psi(i_2)$: then $p \mid |G_a(u_{\text{cyc}})|$, so $G_a(u_{\text{cyc}})$ is a consecutive factor of $v^\omega$ of length $q' p$ ($q' \ge 1$), hence equals $(v')^{q'}$ for a cyclic conjugate $v'$ of $v$. Since $v'$ has the exact same Parikh vector as $v$, $|G_a(v')| = |G_a(v)| = d_G p$, so $|G_a^2(u_{\text{cyc}})| = q' d_G p \equiv 0 \pmod{d_G p}$, contradicting $t' \equiv r p \not\equiv 0 \pmod{d_G p}$.
(2) By (1), for every $0 \le k < d_G$ and $0 \le s < p$, the index $i = \Phi_G^E(k p + s) = k d_G^E p + b_s^{(E)} \in [0, D)$ satisfies $t' + i \notin \operatorname{im}(\Phi_G^E)$, so $g_{t'+i}$ is an internal gap of $G^E(v)$ depending only on $s$, say $w_s$. Thus
$$G^m(u_s^{(E)}) \cdot G^{m+E}(g_{kp+s}) \cdot G^m(v_s^{(E)}) = G^m(g_i) = G^m(g_{t'+i}) = G^m(w_s).$$
By left and right cancellation in $B^*$, $G^{m+E}(g_{kp+s})$ depends only on $s$ for all $0 \le k < d_G$ and $0 \le s < p$, i.e., $G^{m+E}(g_n) = h_{n \bmod p}$ for all $0 \le n < d_G p$. We prove $G^{m+E}(g_n) = h_{n \bmod p}$ for **all** $n \ge 0$ by strong induction on $n$:
- If $n \notin \operatorname{im}(\Phi_G)$, then $g_n = g_{n \bmod (d_G p)}$ and $n \bmod (d_G p) < d_G p$ has the same residue mod $p$, giving $G^{m+E}(g_n) = h_{n \bmod p}$.
- If $n = \Phi_G(n')$ with $n' = k' p + s'$, then $n' < n$ (since $\Phi_G(n') > n'$), so by induction $G^{m+E}(g_{n'}) = h_{s'} = G^{m+E}(g_{s'})$. Applying $G^{m+E}$ to $g_n = u_{s'} G(g_{n'}) v_{s'}$ yields $G^{m+E}(g_n) = G^{m+E}(g_{\Phi_G(s')}) = h_{\Phi_G(s') \bmod p} = h_{n \bmod p}$ (as $0 \le \Phi_G(s') < d_G p$).
Hence $\mathbf{w} = G^{m+E}(\mathbf{w}) = \bigl(\prod_{s=0}^{p-1} G^{m+E}(c_s) h_s\bigr)^\omega$ is purely periodic. $\square$

**Lemma 6.2 (Exact Gap Realizability in Case B).**
For each $s \in \{0, \dots, p-1\}$, let $\psi_{\text{gap}}(s) := b_s \bmod p$ (idempotent since $\psi_{\text{gap}}(s) \equiv \psi(s+1) - 1 \pmod p$). Let $I_0(s)$ be the internal gaps of $G(v)$ at indices $\equiv s \pmod p$, and $I_1(s) := \{u_{s_0} G(w_0) v_{s_0} : \psi_{\text{gap}}(s_0) = s,\, w_0 \in I_0(s_0)\}$. Then for every $c_0 \ge 0$:
$$\{g_{k p + s} : k \ge c_0\} = I_0(s) \;\cup\; I_1(s) \;\cup\; \begin{cases} \{g((u_s, w_1, v_s); k) : k \ge 2,\, w_1 \in I_1(s)\} & \text{if } \psi_{\text{gap}}(s) = s, \\ \emptyset & \text{if } \psi_{\text{gap}}(s) \neq s. \end{cases}$$

*Proof.* Because $\Phi_G(n) > n$ for all $n \ge 0$, every index $n$ has finite depth $t \ge 0$ ($n = \Phi_G^t(m)$ with $m \notin \operatorname{im}(\Phi_G)$), and $g_{n + j d_G^{t+1} p} = g_n$ for all $j \ge 0$, so every gap $g_n$ occurs at arbitrarily large $k \equiv n \pmod p$. Since $\psi_{\text{gap}}^2 = \psi_{\text{gap}}$, every backward path from $s$ in $\psi_{\text{gap}}^{-1}$ has length $0$, $1$, or enters a self-loop $\psi_{\text{gap}}(s) = s$ (where $c_s = L_{\text{end}}(c_s)$ and $c_{(s+1)\bmod p} = F(c_{(s+1)\bmod p})$). Hence the right-hand side equals $\{g_{kp+s} : k \ge c_0\}$ **exactly**. $\square$

**Theorem 6.3 (Exact Characterization in Case B).**
Let $U_{\text{B1}} = \mathbf{w}[:\text{end of } c_p]$ ($p+1$ letters of $A_a$) and $U_{\text{B2}} = \mathbf{w}[:\text{end of } c_D]$ ($D+1$ letters of $A_a$, where $D = d_G^{E+1} p$). Choose $M_p, M_D \ge 1$ so $\min_{c \in A_a} |G_a^{M_p}(c)| > p$ and $\min_{c \in A_a} |G_a^{M_D}(c)| > D$. Then $\mathbf{w}$ is an infinite Lyndon word **if and only if**:
1. *(Subcase B1 — phase shifts $p \nmid t$):* For every $r' \in \{0, \dots, d_G^{M_p} p - 1\}$ with $p \nmid r'$ and $c_{r' \bmod p} = a$, every exact window configuration $V$ of $A_a$-length $p+1$ starting at $t \equiv r' \pmod{d_G^{M_p} p}$ (at most one gap of depth $\ge M_p$, realized by Lemma 6.2) satisfies $U_{\text{B1}} \prec_{\text{lex}} V$.
2. *(Subcase B2 — aligned shifts $p \mid t',\, d_G p \nmid t'$):* For every $r' \in \{0, \dots, d_G^{M_D} p - 1\}$ with $p \mid r'$ and $d_G p \nmid r'$, every exact window configuration $V$ of $A_a$-length $D+1$ starting at $t' \equiv r' \pmod{d_G^{M_D} p}$ (at most one gap of depth $\ge M_D$, realized by Lemma 6.2) satisfies
   $$\forall m \ge 0,\qquad G^m(U_{\text{B2}}) \prec_{\text{lex}} G^m(V).$$

*Proof.* Every proper suffix $S^j(\mathbf{w})$ starting with $a$ begins at an $A_a$-index $t > 0$ with $c_{t \bmod p} = a$.
- If $p \nmid t$: since $v$ is primitive, $S^{t \bmod p}(v^\omega)$ differs from $v^\omega$ within $p$ $A_a$-letters, so $U_{\text{B1}}$ and the $(p+1)$-letter window $V$ at $t$ are prefix-incomparable and determine $\mathbf{w} \prec_{\text{lex}} S^{\text{pos}(t)}(\mathbf{w})$.
- If $p \mid t$: write $t = d_G^m t'$ with $m \ge 0$, $p \mid t'$, and $d_G p \nmid t'$. Since $G(a)$ starts with $a$, $S^{\text{pos}(t)}(\mathbf{w}) = G^m(S^{\text{pos}(t')}(\mathbf{w}))$.
- ($\Rightarrow$) If $\mathbf{w}$ is infinite Lyndon, then $\mathbf{w}$ is not purely periodic, so by Lemma 6.1(2) no $G^m(U_{\text{B2}})$ and $G^m(V)$ can agree on all $D$ gaps (and since both end in their $(D+1)$-st $A_a$-letter, neither can be a prefix of the other); thus strict `<` holds in (1) and (2).
- ($\Leftarrow$) Suppose (1) and (2) hold strictly. Then $\mathbf{w}$ cannot be purely periodic: if $\mathbf{w}$ had minimal $A_a$-period $P p = d_G^m n' p$ ($d_G \nmid n'$), then taking $t' = n' p$ gives $G^m(S^{\text{pos}(t')}(\mathbf{w})) = \mathbf{w} = G^m(\mathbf{w})$, forcing $G^m(U_{\text{B2}}) = G^m(V)$ for the realizable window $V$ at $t'$, contradicting strict `<` in (2). Since $\mathbf{w}$ is not purely periodic, Lemma 6.1(2) guarantees $G^m(U_{\text{B2}})$ and $G^m(V)$ are prefix-incomparable for all $t'$ and $m \ge 0$, so (1) and (2) imply $\mathbf{w} \prec_{\text{lex}} S^j(\mathbf{w})$ for all $j \ge 1$.
Since each window has at most one deep gap (by $\min |G_a^{M_D}| > D$), Lemma 6.2 turns (1) and (2) into finitely many exact instances of Theorem 4.2 and Theorem 5.1, hence Case B is completely decidable! $\square$

---

## 7. Complete Characterization in Case A ($\pi_a(\mathbf{w})$ Aperiodic Primitive)

Suppose $a \in R(u)$ and $\mathbf{x} = \pi_a(\mathbf{w}) = G_a^\omega(a)$ is aperiodic (which automatically implies $\mathbf{w}$ is aperiodic). Let $v_n := G_a^n(a)$, $O_n := \{i \ge 0 : S^i(\mathbf{x}) \text{ starts with } v_n\}$, and let $\mathcal{R}_n := \mathcal{R}_{v_n}(\mathbf{x})$ be the finite set of return words to $v_n$ in $\mathbf{x}$ (computable from $G_a^{n+1}(F_3(\mathbf{x}))$ since $G_a$ has primitivity exponent $1$). Let $G_a(i) := |G_a(\mathbf{x}[:i])|$ denote the induced strictly increasing map on positions.

### 7.1. Exact Preimage Uniqueness and Self-Inductive Certificate

**Theorem 7.1 (Exact Preimage Uniqueness).**
For every aperiodic fixed point $\mathbf{x} = G_a^\omega(a)$ of a primitive morphism $G_a$ with primitivity exponent $1$, there exists $N_1 \ge 1$ such that for all $n \ge N_1$:
1. $G_a(O_n) = O_{n+1}$, and
2. $G_a : \mathcal{R}_n \to \mathcal{R}_{n+1}$ is a bijection.

*Proof.* Let $M_{G_a}$ be the incidence matrix of $G_a$ with Perron–Frobenius eigenvalue $\lambda > 1$ and normalized positive right Perron eigenvector $\mathbf{v}$ ($\mathbf{1}^T \mathbf{v} = 1$). By unique ergodicity of primitive substitutions, every factor $w \in F(\mathbf{x})$ has a strictly positive uniform frequency $\mu(w)$. Writing $N' = |G_a(\mathbf{x}[:N])|$, we have $N'/N = \mathbf{1}^T M_{G_a} (\mathbf{p}(\mathbf{x}[:N])/N) \to \mathbf{1}^T (\lambda \mathbf{v}) = \lambda$, so $\mu(G_a(S)) = \mu(S)/\lambda$ for any $S \subseteq \mathbb{N}$ having uniform density.

First, we establish linear recurrence directly in four lines: let $k_0$ be such that every $yz \in F_2(\mathbf{x})$ occurs in $G_a^{k_0}(a)$, hence in $G_a^{k_0+1}(c)$ for every $c \in A_a$ (primitivity exponent $1$). For any $u \in F(\mathbf{x})$, choose minimal $m \ge 1$ with $\min_x |G_a^{m-1}(x)| \ge |u|$; then $u$ occurs in $G_a^{m-1}(yz)$ for some $yz \in F_2(\mathbf{x})$, hence in $G_a^{m+k_0}(c)$ for every $c \in A_a$. Because $G_a$ has primitivity exponent $1$, every $G_a(x)$ contains every $y \in A_a$, giving $|G_a^r(y)| \le M_{\max}|G_a^{r-1}(y)| \le M_{\max}|G_a^r(x)|$ for all $r \ge 1$, where $M_{\max} := \max_c |G_a(c)|$. Thus $\max_c |G_a^{m+k_0}(c)| \le M_{\max}^{k_0+3} |u|$, so consecutive occurrences of $u$ are at distance at most $K_{\text{LR}}|u|$ ($K_{\text{LR}} := 2 M_{\max}^{k_0+3}$), yielding $\mu(u) \ge (K_{\text{LR}} |u|)^{-1}$.

Next, since $\mathbf{x}$ is aperiodic and $G_a$ is primitive, by **Mossé's $k$-power-freeness theorem** (Mossé 1992, TCS 99:327–334), there exists $K_{\text{pow}} \ge 2$ such that $\mathbf{x}$ contains no $K_{\text{pow}}$-th power. Therefore any two distinct occurrences in $O_n$ are separated by at least $|v_n|/K_{\text{pow}}$, so $\mu(O_n) \le K_{\text{pow}} / |v_n|$. Since $|v_n| \ge c_1 \lambda^n$ ($c_1 > 0$) by Perron–Frobenius, the sequence $\alpha_n := \lambda^n \mu(O_n)$ satisfies
$$\alpha_n \le \frac{K_{\text{pow}}}{c_1} < \infty \qquad \text{for all } n \ge 0.$$
Because $G_a(O_n) \subseteq O_{n+1}$, $\alpha_{n+1} - \alpha_n = \lambda^{n+1} \mu(O_{n+1} \setminus G_a(O_n)) \ge 0$. Suppose $j \in O_{n+1} \setminus G_a(O_n)$:
- *Case 1 ($j \notin G_a(\mathbb{N})$):* Write $j = G_a(i) + r$ with $0 < r < |G_a(\mathbf{x}[i])|$, and let $u = \mathbf{x}[i : i + M_{\max} + |v_{n+1}|]$. Every occurrence $i'$ of $u$ produces a distinct $j' = G_a(i') + r \in O_{n+1} \setminus G_a(\mathbb{N}) \subseteq O_{n+1} \setminus G_a(O_n)$.
- *Case 2 ($j = G_a(i)$ with $i \notin O_n$):* Let $u = \mathbf{x}[i : i + |v_{n+1}|]$. Every occurrence $i'$ of $u$ has $i' \notin O_n$ and $G_a(i') \in O_{n+1}$, hence $G_a(i') \in O_{n+1} \setminus G_a(O_n)$ (as $G_a$ is strictly increasing).
In both cases $|u| \le C_0 \lambda^n$ for a constant $C_0$ independent of $n$, so linear recurrence yields
$$\alpha_{n+1} - \alpha_n \ge \lambda^{n+1} \cdot \frac{\mu(u)}{\lambda} \ge \frac{\lambda^n}{K_{\text{LR}} C_0 \lambda^n} = \frac{1}{K_{\text{LR}} C_0} =: \varepsilon_0 > 0.$$
Since $\alpha_n$ is bounded above by $K_{\text{pow}}/c_1$, $G_a(O_n) \neq O_{n+1}$ can occur for at most $\lfloor K_{\text{pow}}/(c_1 \varepsilon_0) \rfloor$ values of $n$, proving (1) for all $n \ge N'_1$. For $n \ge N'_1$, $G_a(O_n) = O_{n+1}$ implies $\mathcal{R}_{n+1} = G_a(\mathcal{R}_n)$, so $|\mathcal{R}_{N'_1}| \ge |\mathcal{R}_{N'_1+1}| \ge \cdots \ge 2$ stabilizes at some $N_1 \ge N'_1$, making $G_a: \mathcal{R}_n \to \mathcal{R}_{n+1}$ a bijection for all $n \ge N_1$. $\square$

For any $n \ge 0$, let $0 = p_0 < p_1 < \cdots < p_{k-1}$ be all starting positions of occurrences of $v_n$ completely contained inside $v_{n+1}$ ($p_t + |v_n| \le |v_{n+1}|$). Write $v_{n+1} = r_0 r_1 \cdots r_{k-2} \tau_n$ with $r_t \in \mathcal{R}_n$ and $\tau_n = v_{n+1}[p_{k-1}:]$ (starting with $v_n$ and containing no other complete occurrence of $v_n$). Note that for any $i \in O_n$ with return-word factorization $S^i(\mathbf{x}) = s_0 s_1 \cdots$ ($s_t \in \mathcal{R}_n$), whenever $\tau_n \le_{\text{pref}} s_{k-1} s_k \cdots$, we necessarily have $|\tau_n| < |s_{k-1} v_n|$ (because $\tau_n$ has no internal occurrence of $v_n$ whereas $s_{k-1} v_n$ has a second occurrence of $v_n$ at index $|s_{k-1}| > 0$); consequently, $i \in O_{n+1} \iff (s_0, \dots, s_{k-2}) = (r_0, \dots, r_{k-2}) \text{ and } \tau_n \le_{\text{pref}} s_{k-1} v_n$.

Define the **Self-Inductive Stabilization Certificate** at level $n$:
- **(H1):** $G_a(O_n) = O_{n+1}$ (finitely checkable on all factors $u \in F_{\max|r| + |v_{n+1}| + 1}(\mathbf{x})$ starting with $v_n$, verifying $G_a(u)$ has no occurrence of $v_{n+1}$ at offset $0 < \delta < |G_a(r_1)|$).
- **(H2'):** $G_a^{|A_a|}$ is injective on $\mathcal{R}_n$ (by Theorem 3.2, since $s \le |A_a|$ and $\beta, E$ are injective, this is equivalent to $G_a^m$ being injective on $\mathcal{R}_n$ for all $m \ge 1$).
- **(H3''):** For every $s \in \mathcal{R}_n$ such that $r_0 \cdots r_{k-2} s v_n \in F(\mathbf{x})$ and $\tau_n \not\le_{\text{pref}} s v_n$, we have $\forall m \ge 1,\, G_a^m(\tau_n) \not\le_{\text{pref}} G_a^m(s v_n)$ (decidable via Theorem 4.1).

**Theorem 7.2 (Self-Inductive Certificate & Dual Periodicity Decision).**
1. If `(H1)+(H2')+(H3'')` holds at level $n$, then it holds at level $n+1$ (and hence $O_{n+m} = G_a^m(O_n)$ and $|\mathcal{R}_{n+m}| = |\mathcal{R}_n|$ for all $m \ge 0$).
2. If $\mathbf{x}$ is aperiodic, then `(H1)+(H2')+(H3'')` and $|\mathcal{R}_n| \ge 2$ hold at $n = N_1$ (Theorem 7.1).
3. Conversely, running the **Dual Search** over $n = 0, 1, 2, \dots$:
   - Branch B: test if any primitive prefix $v$ of $v_{n+1}$ ($|v| \le |v_n| + 2$) satisfies $G_a(v) = v^d$ ($d \ge 2$);
   - Branch A: test if level $n$ satisfies `(H1)+(H2')+(H3'')` and $|\mathcal{R}_n| \ge 2$;
   is **guaranteed to terminate** and unconditionally separates Case B ($\mathbf{x} = v^\omega$) from Case A ($\mathbf{x}$ aperiodic, returning a certified level $N_0$) without any external periodicity oracle!

*Proof.* (1) Assume `(H1)+(H2')+(H3'')` at level $n$. Then $\mathcal{R}_{n+1} = G_a(\mathcal{R}_n)$, so `(H2')` transfers immediately to level $n+1$. Suppose for contradiction $j \in O_{n+2} \setminus G_a(O_{n+1})$. Since $O_{n+2} \subseteq O_{n+1} = G_a(O_n)$, $j = G_a(i)$ for a unique $i \in O_n \setminus O_{n+1}$. Write $S^i(\mathbf{x}) = s_0 s_1 \cdots$ ($s_t \in \mathcal{R}_n$). Since $S^{G_a(i)}(\mathbf{x}) = G_a(s_0) G_a(s_1) \cdots$ starts with $v_{n+2} = G_a(r_0) \cdots G_a(r_{k-2}) G_a(\tau_n)$ and by (H1) the occurrences of $v_{n+1}$ match $G_a$-boundaries, $G_a(s_t) = G_a(r_t)$ for $0 \le t \le k-2$, hence $s_t = r_t$ by (H2'). Since $i \notin O_{n+1}$, $\tau_n \not\le_{\text{pref}} s_{k-1} v_n$. Yet cancelling $G_a(r_0 \cdots r_{k-2})$ gives $G_a(\tau_n) \le_{\text{pref}} G_a(s_{k-1}) G_a(s_k) \cdots$; since $G_a(\tau_n)$ has no internal occurrence of $v_{n+1}$ (by (H1) and non-erasingness of $G_a$), $|G_a(\tau_n)| < |G_a(s_{k-1} v_n)|$, so $G_a(\tau_n) \le_{\text{pref}} G_a(s_{k-1} v_n)$, contradicting (H3''). Thus (H1) holds at $n+1$. Moreover, $r_t^{(n+1)} = G_a(r_t)$ and $\tau_{n+1} = G_a(\tau_n)$, so (H3'') at level $n$ immediately yields (H3'') at level $n+1$.
(2) At $n = N_1$, (H1) and (H2') follow from Theorem 7.1, and if $G_a^m(\tau_{N_1}) \le_{\text{pref}} G_a^m(s v_{N_1})$ for some $i \in O_{N_1} \setminus O_{N_1+1}$, then $G_a^m(i) \in O_{N_1+m+1} = G_a^m(O_{N_1+1})$, forcing $i \in O_{N_1+1}$, contradiction.
(3) If $\mathbf{x} = v^\omega$, Branch B halts once $|v_n| \ge |v|$, while Branch A can never fire because a periodic word $v^\omega$ has $|\mathcal{R}_m| = 1$ for $|v_m| \ge |v|$, incompatible with $|\mathcal{R}_{n+m}| = |\mathcal{R}_n| \ge 2$ for all $m$. If $\mathbf{x}$ is aperiodic, Branch B can never fire, and Branch A halts by $n \le N_1$. $\square$

### 7.2. Exact Gap Realizability and Characterization in Case A

For every $xy \in F_2(\mathbf{x})$, let $\mathcal{G}(x, y) := \{g \in B^* : x g y \in F(\mathbf{w})\}$ be the set of $B$-gaps occurring between $x$ and $y$ in $\mathbf{w}$. Let $I_0(x, y)$ be the finite set of internal $B$-gaps between consecutive $x, y$ inside $G(z)$ ($z \in A_a$), and $I_1(x, y) := \{r_{x_0} G(w_0) p_{y_0} : (L_{\text{end}}(x_0), F(y_0)) = (x, y),\, w_0 \in I_0(x_0, y_0)\}$. Because $L_{\text{end}}^2 = L_{\text{end}}$, $F^2 = F$, and every $z \in A_a$ occurs in $\mathbf{w}$:
$$\mathcal{G}(x, y) = I_0(x, y) \;\cup\; I_1(x, y) \;\cup\; \begin{cases} \{g((r_x, w_1, p_y); k) : k \ge 2,\, w_1 \in I_1(x, y)\} & \text{if } L_{\text{end}}(x) = x \text{ and } F(y) = y, \\ \emptyset & \text{otherwise.} \end{cases}$$

**Theorem 7.3 (Exact Characterization in Case A).**
Let $N_0$ be a certified level from Theorem 7.2(3), $M_{\max} := \max_{c \in A_a} |G_a(c)|$, and $L^* := M_{\max} |v_{N_0+1}|$. Let $U_{\text{A1}}$ (resp. $U_{\text{A2}}$) be the prefix of $\mathbf{w}$ of $A_a$-length $|v_{N_0}|$ (resp. $|v_{N_0+1}|$). Choose $M_1, M_2 \ge 1$ so $\min_{c \in A_a} |G_a^{M_1}(c)| > |v_{N_0}|$ and $\min_{c \in A_a} |G_a^{M_2}(c)| > L^*$. Then $\mathbf{w}$ is an infinite Lyndon word **if and only if**:
1. *(Class 1 — $\tilde{p} \notin O_{N_0}$):* For every $xy \in F_2(\mathbf{x})$, every offset $0 \le \delta < |G_a^{M_1}(x)|$ where $G_a^{M_1}(xy)[\delta : \delta + |v_{N_0}|]$ starts with $a$ and differs from $v_{N_0}$, and every exact gap $w \in \mathcal{G}(x, y)$ (if the window crosses the $xy$-boundary), the resulting window $V$ inside $G^{M_1}(x w y)$ satisfies $U_{\text{A1}} \prec_{\text{lex}} V$.
2. *(Class 2 — $\tilde{p} \in O_{N_0} \setminus \{0\}$):* For every $xy \in F_2(\mathbf{x})$, every offset $0 \le \delta < |G_a^{M_2}(x)|$ where $G_a^{M_2}(xy)[\delta : \delta + L^*]$ starts with $v_{N_0}$ and **not** with $v_{N_0+1}$, and every exact gap $w \in \mathcal{G}(x, y)$, the resulting window $V$ inside $G^{M_2}(x w y)$ satisfies
   $$\forall m \ge 0,\qquad G^m(U_{\text{A2}}) \prec_{\text{lex}} G^m(V).$$

*Proof.* Every proper suffix $S^p(\mathbf{w})$ ($p > 0$) starting with $a$ has an $A_a$-index $\tilde{p} > 0$.
- If $\tilde{p} \notin O_{N_0}$, then $S^{\tilde{p}}(\mathbf{x})$ differs from $\mathbf{x}$ within $|v_{N_0}|$ $A_a$-letters, and its length-$|v_{N_0}|$ window lies inside $G^{M_1}(x w y)$ for some $xy \in F_2(\mathbf{x})$, $w \in \mathcal{G}(x, y)$ (with at most one crossing gap!). Conversely, every $x w y$ ($w \in \mathcal{G}(x, y)$) occurs in $\mathbf{w}$, so every such window is realized by an actual suffix of $\mathbf{w}$.
- If $\tilde{p} \in O_{N_0} \setminus \{0\}$: since $\mathbf{x}$ is aperiodic, $\bigcap_{m \ge 0} O_{N_0 + m} = \{0\}$, and by Theorem 7.2(1), $O_{N_0 + m} = G_a^m(O_{N_0})$ for all $m \ge 0$. Hence there exist unique $m \ge 0$ and $\tilde{q} \in O_{N_0} \setminus O_{N_0 + 1}$ with $\tilde{p} = G_a^m(\tilde{q})$, and since $G(a)$ starts with $a$, $S^p(\mathbf{w}) = G^m(S^q(\mathbf{w}))$. Moreover, $G_a^m(\tilde{q}) \in O_{N_0+m} \setminus O_{N_0+m+1}$, so $G_a^m(S^{\tilde{q}}(\mathbf{x}))$ does not start with $v_{N_0+m+1} = G_a^m(v_{N_0+1})$. Because $|G_a^m(y)| \le M_{\max} |G_a^m(x)|$ for all $x, y \in A_a$ and $m \ge 0$ (proved in Theorem 7.1), the prefix $V$ of $S^q(\mathbf{w})$ of $A_a$-length $L^* = M_{\max} |v_{N_0+1}|$ satisfies $|G_a^m(\pi_a(V))| \ge |G_a^m(v_{N_0+1})|$ for **all** $m \ge 0$. Therefore $G^m(U_{\text{A2}})$ and $G^m(V)$ are prefix-incomparable for all $m \ge 0$, and $\mathbf{w} \prec_{\text{lex}} S^p(\mathbf{w}) \iff G^m(U_{\text{A2}}) \prec_{\text{lex}} G^m(V)$. Every such $V$ occurs inside $G^{M_2}(x w y)$ for $xy \in F_2(\mathbf{x})$, $w \in \mathcal{G}(x, y)$ (exact correspondence), and by Lemma 2.4(2) each seed family $g(\sigma; k)$ shifts cleanly to $g(\sigma; k + M_2)$.
Thus Conditions (1) and (2) reduce exactly to finitely many instances of Theorem 4.2 and Theorem 5.1, establishing **Theorem A** in full generality! $\square$

---

## 8. Structural Characterization for Primitive Morphisms (Theorem C)

When $B = \emptyset$ (so $f$ is primitive on $R(a)$) and $\mathbf{w} = G^\omega(a)$ is aperiodic (with $G = f^L$ of primitivity exponent $1$), Theorem 7.3 already gives a fast decision procedure using only Theorem 4.1 and the purely growing case of Theorem 4.2. In addition, the return-word posets yield an independent, purely structural characterization:

For each $n \ge 0$, let $u_n = G^n(a)$ and let $\mathcal{R}_{u_n}$ be the finite set of return words to $u_n$ in $\mathbf{w}$. Define a strict total order on $\mathcal{R}_{u_n}$ by $r \prec_{u_n} r' \iff r u_n \prec_{\text{lex}} r' u_n$ (well-defined because two distinct return words $r, r'$ can never have $r u_n$ a prefix of $r' u_n$, else $r'$ would contain an internal occurrence of $u_n$). Let $r_1^{(n)}$ be the first return word of $\mathbf{w} = w_0^{(n)} w_1^{(n)} \cdots$, and let $\theta_n : \mathcal{R}_{u_n}^* \to \mathcal{R}_{u_n}^*$ be the induced return-word substitution mapping each $r \in \mathcal{R}_{u_n}$ to the unique return-word factorization of $G(r)$ in $\mathcal{R}_{u_n}^+$ (so $\mathbf{z}_n := (w_0^{(n)}, w_1^{(n)}, \dots) = \theta_n^\omega(r_1^{(n)})$).

**Theorem C (Return-Word Order-Isomorphism Characterization).**
Let $G: A^* \to A^*$ be primitive of primitivity exponent $1$ with $G(a) = a u$ and aperiodic fixed point $\mathbf{w} = G^\omega(a)$. Then $\mathbf{w}$ is an infinite Lyndon word **if and only if** there exist integers $0 \le k < m$ such that:
1. $u_m$ is the lexicographically least factor in $F_{|u_m|}(\mathbf{w})$;
2. there exists an order-preserving bijection $\phi : (\mathcal{R}_{u_k}, \prec_{u_k}) \xrightarrow{\sim} (\mathcal{R}_{u_m}, \prec_{u_m})$ with $\phi(r_1^{(k)}) = r_1^{(m)}$ and $\theta_m \circ \phi = \phi \circ \theta_k$; and
3. $|\phi(r)| \ge |r|$ for all $r \in \mathcal{R}_{u_k}$, and $|r_1^{(m)}| > |r_1^{(k)}|$.

*Proof.*
- **($\Leftarrow$):** Suppose for contradiction $\mathbf{w}$ is not infinite Lyndon, and let $p > 0$ be the **minimal** index such that $S^p(\mathbf{w}) \prec_{\text{lex}} \mathbf{w}$ (strict inequality holds since $\mathbf{w}$ is aperiodic). By (1), $S^p(\mathbf{w})$ starts with $u_m$, so $p = p_j^{(m)} := |w_0^{(m)} \cdots w_{j-1}^{(m)}|$ for some $j \ge 1$. Let $t \ge 0$ be minimal with $w_{j+t}^{(m)} \neq w_t^{(m)}$; then $S^p(\mathbf{w}) \prec_{\text{lex}} \mathbf{w}$ implies $w_{j+t}^{(m)} \prec_{u_m} w_t^{(m)}$. By (2), $\mathbf{z}_m = \theta_m^\omega(r_1^{(m)}) = \phi(\theta_k^\omega(r_1^{(k)})) = \phi(\mathbf{z}_k)$, so $w_i^{(m)} = \phi(w_i^{(k)})$ for all $i \ge 0$. Since $\phi$ is order-preserving, $w_{j+s}^{(k)} = w_s^{(k)}$ for $0 \le s < t$ and $w_{j+t}^{(k)} \prec_{u_k} w_t^{(k)}$, whence $S^{p_j^{(k)}}(\mathbf{w}) \prec_{\text{lex}} \mathbf{w}$. By (3),
  $$0 < p_j^{(k)} = |r_1^{(k)}| + \sum_{i=1}^{j-1} |w_i^{(k)}| < |r_1^{(m)}| + \sum_{i=1}^{j-1} |\phi(w_i^{(k)})| = p_j^{(m)} = p,$$
  contradicting the minimality of $p$!
- **($\Rightarrow$):** Suppose $\mathbf{w}$ is infinite Lyndon. Then (1) holds for every $m \ge 0$. By linear recurrence and Mossé's $K_{\text{pow}}$-power-freeness (Theorem 7.1), every $r \in \mathcal{R}_{u_n}$ satisfies $|u_n|/K_{\text{pow}} \le |r| \le K_{\text{LR}} |u_n|$. Therefore $|\mathcal{R}_{u_n}|$ and $|\theta_n(r)|$ are uniformly bounded independent of $n$ (indeed $|G(r)| \le M_{\max} K_{\text{LR}} |u_n| \le M_{\max} K_{\text{LR}} K_{\text{pow}} \min_{r' \in \mathcal{R}_{u_n}} |r'|$, so $|\theta_n(r)| \le M_{\max} K_{\text{LR}} K_{\text{pow}}$, and $|\mathcal{R}_{u_n}|$ is bounded by the number of return words inside $G^{n+1}(F_3(\mathbf{w}))$, each of length $\ge |u_n|/K_{\text{pow}}$ inside length $\le 3 M_{\max} |u_{n+1}|$, so $|\mathcal{R}_{u_n}| \le 3 |A|^3 M_{\max}^2 K_{\text{pow}}$). By the pigeonhole principle, the isomorphism class of $((\mathcal{R}_{u_n}, \prec_{u_n}), r_1^{(n)}, \theta_n)$ repeats infinitely often along a sequence $n_0 < n_1 < n_2 < \cdots$. Setting $k = n_0$ and choosing $m = n_j$ large enough that $|u_m|/K_{\text{pow}} > \max_{r \in \mathcal{R}_{u_k}} |r|$ gives $|\phi(r)| > |r|$ for every $r \in \mathcal{R}_{u_k}$, establishing (1)–(3). $\square$

---

## 9. Structural Counterexamples and Obstructions (Theorem D)

These explicit constructions (all verified in [`notes/attack-3-verify.py`](file:///Users/kolin/Documents/open-math/targets/richomme-dmtcs411-lyndon-generating-morphisms/notes/attack-3-verify.py)) explain why the Richomme–Séébold (2021) binary criteria cannot extend naively to $|A| \ge 3$:

1. **Arbitrarily Long Failure Delay ($|A| = 4$):** For any integer $K \ge 1$, on $\{a \prec b \prec c \prec d\}$ define
   $$f_K(a) = a b^K c a d, \qquad f_K(b) = b, \qquad f_K(c) = c, \qquad f_K(d) = b d.$$
   Set $w_n := f_K^n(a)$ ($w_0 = a$, $w_1 = a b^K c a d$). By induction on $n \ge 2$,
   $$w_n = w_{n-1} \cdot b^K c \cdot w_{n-1} \cdot b^{n-1} d.$$
   We prove by induction that **$w_n$ is a finite Lyndon word for every $0 \le n \le K + 1$**, while **$w_{K+2}$ is not even a prefix of a Lyndon word**:
   - Base cases: $w_0 = a$ and $w_1 = a b^K c a d$ are Lyndon (since $a b^K c \prec_{\text{lex}} a d$).
   - Inductive step ($2 \le n \le K + 1$): Assume $w_{n-1}$ is a finite Lyndon word. Since no proper non-empty suffix of a finite Lyndon word can be a prefix of it (else that suffix would be strictly smaller), every proper suffix of $w_n$ starting strictly inside either copy of $w_{n-1}$ already exceeds $w_{n-1}$ (hence $w_n$) before that copy ends. Every suffix starting inside $b^K c$ or $b^{n-1} d$ begins with a letter $\succ a$, hence exceeds $w_n$. Finally, the suffix starting at the beginning of the second copy of $w_{n-1}$ equals $w_{n-1} b^{n-1} d$, whereas $w_n$ starts with $w_{n-1} b^K c$. Since $n - 1 \le K$ and $b \prec c \prec d$, we have $b^K c \prec_{\text{lex}} b^{n-1} d$ (at index $n-1$ if $n - 1 < K$, or at index $K$ if $n - 1 = K$). Thus $w_n$ is strictly smaller than all of its proper suffixes, i.e., $w_n$ is a finite Lyndon word!
   - Failure at $n = K + 2$: The proper suffix of $w_{K+2}$ starting at the second copy of $w_{K+1}$ is $w_{K+1} b^{K+1} d$, whereas $w_{K+2}$ begins with $w_{K+1} b^K c$. At index $|w_{K+1}| + K$, we have $b \prec c$, so $w_{K+1} b^{K+1} d \prec_{\text{lex}} w_{K+2}$ without being a prefix of $w_{K+2}$. Hence $w_{K+2}$ is **not** even a prefix of a Lyndon word.
   - Thus no fixed-exponent test $f^C(a)$ can characterize Lyndon-generating morphisms for $|A| \ge 4$. Our decision procedure `decide_lyndon` returns `False` in milliseconds even for $f_{25}$, whose shortest violating prefix has length $> 8 \times 10^8$.

2. **Failure of Order-Preservation on $L(f^\omega(a))$ (Primitive Ternary):** On $\{a \prec b \prec c\}$, the primitive morphism
   $$f(a) = aabc, \qquad f(b) = cab, \qquad f(c) = bac$$
   generates an infinite Lyndon word $\mathbf{w} = f^\omega(a)$ (certified at $k = 0, m = 2$ by Theorem C with $|\mathcal{R}_{u_0}| = |\mathcal{R}_{u_2}| = 9$, and independently by Theorem 7.3 at $N_0 = 0$). Yet $ab, ac \in L(f^\omega(a))$ satisfy $ab \prec_{\text{lex}} ac$ while $f(ac) = aabcbac \prec_{\text{lex}} aabccab = f(ab)$. Thus order-preservation fails even when restricted to factors of $\mathbf{w}$ sharing a non-empty prefix.

3. **Exact Reduction from `D0L-LEX-DOMINANCE`:** Let $(B_0, \prec)$ be any finite ordered alphabet, $h: B_0^* \to B_0^*$ any endomorphism, and $u_0, v_0 \in B_0^*$. Adjoin four fresh letters $a, b_0, z_0, a_1$ ordered with **both sentinels below $B_0$**:
   $$a \prec b_0 \prec z_0 \prec B_0 \prec a_1,$$
   and define $f: A^* \to A^*$ by
   $$f(a) = a u_0 b_0 a_1, \qquad f(a_1) = a v_0 z_0, \qquad f(b_0) = b_0, \qquad f(z_0) = z_0, \qquad f|_{B_0} = h.$$
   By induction on $n \ge 2$,
   $$f^n(a) = f^{n-1}(a) \cdot h^{n-1}(u_0) b_0 \cdot f^{n-2}(a) \cdot h^{n-2}(v_0) z_0.$$
   For any $u, v \in B_0^*$, the words $u b_0$ and $v z_0$ are prefix-incomparable (as $b_0 \neq z_0$ and neither occurs in $B_0$), and checking all four cases using $b_0 \prec z_0 \prec B_0$:
   - if $u, v$ disagree at some index $i < \min(|u|, |v|)$, then $u b_0 \prec_{\text{lex}} v z_0 \iff u[i] \prec v[i] \iff u \prec_{\text{lex}} v$;
   - if $u = v$, then at index $|u|$ we have $b_0 \prec z_0$, so $u b_0 \prec_{\text{lex}} v z_0$ and $u \preceq_{\text{lex}} v$;
   - if $u <_{\text{pref}} v$, then at index $|u|$ we have $b_0 \prec v[|u|] \in B_0$, so $u b_0 \prec_{\text{lex}} v z_0$ and $u \preceq_{\text{lex}} v$;
   - if $v <_{\text{pref}} u$, then at index $|v|$ we have $z_0 \prec u[|v|] \in B_0$, so $v z_0 \prec_{\text{lex}} u b_0$ and $u \not\preceq_{\text{lex}} v$.
   Hence for every $k \ge 0$,
   $$h^k(u_0) b_0 \prec_{\text{lex}} h^k(v_0) z_0 \iff h^k(u_0) \preceq_{\text{lex}} h^k(v_0).$$
   Every proper suffix $S^p(\mathbf{w})$ ($p > 0$) starting with $a$ begins at some $a$ strictly inside $f^n(a)$ for minimal $n \ge 2$ with $p < |f^n(a)|$, hence $p \ge |f^{n-1}(a)| + |h^{n-1}(u_0) b_0|$ (as $h^{n-1}(u_0) b_0 \in B^*$ contains no $a$). Thus $p$ lies in the second factor $f^{n-2}(a)$ of $f^n(a)$:
   - If $p$ is the start of that $f^{n-2}(a)$, then $S^p(\mathbf{w})$ starts with $f^{n-2}(a) h^{n-2}(v_0) z_0$ while $\mathbf{w}$ starts with $f^{n-2}(a) h^{n-2}(u_0) b_0$, so $\mathbf{w} \prec_{\text{lex}} S^p(\mathbf{w}) \iff h^{n-2}(u_0) \preceq_{\text{lex}} h^{n-2}(v_0)$.
   - If $p$ is strictly inside that $f^{n-2}(a)$ at offset $p' > 0$, then by induction $S^{p'}(f^{n-2}(a))$ already disagrees with $f^{n-2}(a)$ at a pair $h^k(u_0) b_0$ vs $h^k(v_0) z_0$ ($0 \le k < n - 2$).
   Therefore:
   $$f^\omega(a) \text{ is an infinite Lyndon word} \iff \forall k \ge 0,\; h^k(u_0) \preceq_{\text{lex}} h^k(v_0).$$
   This shows that solving general 1-variable `D0L-LEX-DOMINANCE` (Theorem 4.2) is mathematically unavoidable for settling Richomme's question on arbitrary alphabets.

---

## 10. Computational Verification Summary

The standalone, stdlib-only, zero-float Python script [`notes/attack-3-verify.py`](file:///Users/kolin/Documents/open-math/targets/richomme-dmtcs411-lyndon-generating-morphisms/notes/attack-3-verify.py) implements the complete decision procedure of Theorems 3.2, 4.1, 4.2, 5.1, 6.3, 7.2, 7.3, and Theorem C, passes its own strict zero-float AST self-audit, and verifies:
1. Prefix-Nielsen Reduction and exact DAG decoding delay across 100 deterministic pseudo-random (including erasing) morphisms.
2. Problem 6A and Problem 6B across 10 adversarial morphisms (Period-Doubling, linear overtaking, quadratic/cubic polynomial hierarchies, erasing, non-elementary domino cycles) and 100 deterministic pseudo-random morphisms.
3. Problem 6C across 13 tricky 2-variable seed-gap families covering Subcases I-A, I-B, II-1 through II-5b(ii), including empty-$C_0$ period-2 $\tau$, `P_GROW` spillover, and `preR > preL` Subcase B3, plus 10 explicit `solve_6C_full` regressions for the $|\pi_a(U_0)| = |\pi_a(\alpha)|$ regime (covering $d_m \neq 0$, $d_m = 0$ with $\hat{u} \in C_0^+$, and $d_m = 0$ with $\hat{u} \in C_B^* \setminus C_0^*$ in both Subcase II-5b(ii) [$e_{\text{shift}} \in \{0, 1\}$] and Subcase I-A).
4. Complete end-to-end Lyndon decision (`decide_lyndon`) on 42 benchmark morphisms — including Richomme (2007) p. 105, Fibonacci & conjugate, Thue–Morse, Period-Doubling, Single-$a$, purely periodic, Scout-2's primitive ternary example, our primitive ternary non-order-preserving example, the arbitrary-delay family $f_K$ for $K \in \{1, 2, 4, 5, 10, 25\}$ (including $f_{25}$ whose first violation is at length $> 8 \times 10^8$), Thue–Morse+$B$ delay, Case B $p = 2, 3$ examples (including the 5-letter $p = 3$, 2-cycle $\psi$ benchmark), ternary depth-5 failures, erasing Lyndon/non-Lyndon morphisms, non-elementary primitive morphisms, Thue–Morse in $B$, and 5 explicit $s_{\text{aug}} > s_{\text{red}}$ growing-$r$ morphisms — plus 60 deterministic pseudo-random morphisms spanning Case A+$B$, Case B+$B$, and General 3-letter regimes, matching exact Duval factorization ground truth with **0 disagreements**.
5. Theorem C Return-Word Order-Isomorphism certificates on 9 primitive morphisms.
6. All Theorem D structural counterexamples, including explicit finite Lyndon verification of $f_5^n(a)$ ($0 \le n \le 6$) vs failure at $n = 7$, the $L(\mathbf{w})$-order violation of $f(a)=aabc, f(b)=cab, f(c)=bac$, and the exact `D0L-LEX-DOMINANCE` reduction gadget $f(a)=au_0 b_0 a_1, f(a_1)=av_0 z_0$ ($a \prec b_0 \prec z_0 \prec B_0 \prec a_1$) across 9 instances including $h^k(v_0) <_{\text{pref}} h^k(u_0)$ prefix cases.
