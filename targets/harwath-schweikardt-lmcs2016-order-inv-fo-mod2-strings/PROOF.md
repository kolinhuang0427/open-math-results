# Complete Resolution: Decidable Algebraic Characterization and Effective Syntax for $\mathord{<}\text{-inv-FO+MOD}_2$ on Strings

- **Target:** `targets/harwath-schweikardt-lmcs2016-order-inv-fo-mod2-strings/`
- **Primary Source:** Frederik Harwath and Nicole Schweikardt, *"On the Locality of $\mathrm{arb}$-Invariant First-Order Formulas with Modulo Counting Quantifiers"*, *Logical Methods in Computer Science* **12**(4:8), 2016, pp. 1–34 (`doi:10.2168/LMCS-12(4:8)2016`, `arXiv:1611.07716v3`, VoR PDF SHA-256 `94ec18510edafc0108ad35970b5feb5c15c7d76a1f4b614c3d644200903d7e91`), Section 5 (*Conclusion*), p. 33.
- **Author:** `attack-4` (`auto` / Gemini Pro Next)
- **UTC:** `2026-12-29T22:15Z`
- **Status / Label:** Complete written proof with exact pure-integer AST-audited verification (`notes/attack-4-verify.py`); not yet externally peer-reviewed and not formalized in Lean 4.

---

## Gate 1 Novelty Receipt (`2026-12-29`)

- **UTC:** `2026-12-29T21:45Z`
- **Primary source checked verbatim:** `arXiv:1611.07716v3` (`paper.tex` unpacked from `tools/.arxiv_cache/eprint/1611.07716.src`; Sections 1, 2, 3.2–3.3, 4, and 5 read verbatim, including Example 2.4, Proposition 3.5, Theorem 3.7, Theorems 3.8–3.9, Propositions 4.3/4.4, Theorem 4.6, Lemma 4.9, and Section 5 lines 2985–2998).
- **Local & live databases queried:**
  - `tools/novelty_grep.py "Harwath" "1611.07716" "FO+MOD"`: 3 unrelated database-update hits (Berkholz–Keppeler–Schweikardt 2017/2018, Keppeler 2020).
  - `tools/isitsolved_watch.py query "order-invariant"`: `IIS-O-5280` (*Order-invariant queries*, open); 0 resolutions.
  - `tools/arxiv_fetch.py query`:
    - `all:"order-invariant" AND (all:"MOD" OR all:"modulo" OR all:"strings")` (17 results up to `2026-12-02`): inspected `2612.03765v1` (Yaghoubi–Filasto, cut-invariant `RAB[FO]`, no `MOD_2`), `2605.10841v1` (Adler–Stimpson, constant-time property testing of `FOMOD` on bounded-component-size graphs, no order-invariance on strings), `1611.07716v3` (primary source), `1606.06557v1` (Elberfeld–Frickenschmidt–Grohe, MSO/FO), `1603.09055v1` (Eickmeyer–Elberfeld–Harwath, bounded tree-depth).
    - `(cat:cs.LO OR cat:cs.FL OR cat:math.LO) AND (all:"order-invariant" OR all:"FO+MOD" OR all:"Harwath")` (33 results up to `2026-12-02`): inspected `2611.01501v1` (Aoki, order-invariant CFO vs local-order-invariant FO), `2604.27693v3` (Ghasemi–Grange, cluster FO on bounded degree), `2601.21882v2` (GNN key-invariance), `2507.12450v1` (Hanf locality and invariant elementary definability).
  - `search_web` (6 queries covering `"Harwath" "Schweikardt" "FO+MOD" strings algebraic characterization`, `"order-invariant" "FO+MOD2" "effective syntax"`, `"order-invariant" "FO+MOD" 2024..2026`, `"shift locality" "disjoint swaps"`, `"Locally Commutative" "Therien"`, `"LCom"`): 0 resolutions of either question from Harwath & Schweikardt (2016) §5.
- **Disclosed residuals:** OpenAlex live API returned `HTTP 429` during this refresh (prior `scout-2` receipt `#3354` on `2026-12-29T18:08Z` checked OpenCitations, Crossref, and Semantic Scholar with 0 resolutions); Chattopadhyay–Thérien (ICALP 2003, *Locally Commutative Categories*) and Niemistö (2007, PhD thesis) full PDFs were not retrieved directly (and neither is relied upon in any step of our self-contained proof).

---

## 1. Exact Statement of the Open Questions and Main Theorem

### 1.1 Setting (Harwath–Schweikardt 2016, Section 2)

Let $\Sigma$ be a finite non-empty alphabet, and let $\sigma_\Sigma := \{E\} \cup \{P_a : a \in \Sigma\}$, where $E$ is binary and each $P_a$ is unary. Each non-empty finite string $w = w_1 w_2 \cdots w_n \in \Sigma^+$ ($n \ge 1$) is represented by the finite $\sigma_\Sigma$-structure $\mathcal{S}_w$ with universe $\{1, \dots, n\}$, successor relation $E^{\mathcal{S}_w} = \{(i, i+1) : 1 \le i < n\}$, and unary predicates $P_a^{\mathcal{S}_w} = \{i \in \{1, \dots, n\} : w_i = a\}$. Let $\mathfrak{C}_{\Sigma} := \Sigma\textit{-strings}$ be the isomorphism closure of $\{\mathcal{S}_w : w \in \Sigma^+\}$.

A formula $\varphi \in \mathrm{FO+MOD}_2(\sigma_\Sigma \cup \{<\})$ is:
- **order-invariant** (written $\varphi \in \mathord{<}\text{-inv-FO+MOD}_2(\sigma_\Sigma)$) if for every finite $\sigma_\Sigma$-structure $\mathcal{A}$ and every two linear orders $<_1, <_2$ on $A$, $(\mathcal{A}, <_1) \models \varphi \iff (\mathcal{A}, <_2) \models \varphi$;
- **order-invariant on strings** (written $\varphi \in \mathord{<}\text{-inv-FO+MOD}_2^{\mathfrak{C}_\Sigma}(\sigma_\Sigma)$) if this holds for every $\mathcal{A} \in \mathfrak{C}_\Sigma$.

A string language $L \subseteq \Sigma^+$ is definable in $\mathord{<}\text{-inv-FO+MOD}_2(\sigma_\Sigma)$ (resp., $\mathord{<}\text{-inv-FO+MOD}_2^{\mathfrak{C}_\Sigma}(\sigma_\Sigma)$) if there is a sentence $\varphi$ in that class such that $L = \{w \in \Sigma^+ : \mathcal{S}_w \models \varphi\}$.

### 1.2 Open Questions (Harwath–Schweikardt 2016, Section 5, p. 33)

> *"Is there a decidable algebraic characterisation of the $\mathord{<}\text{-inv-FO+MOD}_2$-definable languages? Is there a logic with the same expressive power as $\mathord{<}\text{-inv-FO+MOD}_2$ but with an effective syntax?"*

### 1.3 Effective Syntax $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})$

For any finite relational signature $\sigma$, define the logic $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma)$ by extending $\mathrm{FO}(\sigma)$ with two syntactic formula-building operators:

1. **Power-of-2 modulo counting quantifiers:** For every integer $q \ge 1$ and every $r \in \{0, 1, \dots, 2^q - 1\}$, if $\varphi(x, \bar{y})$ is a formula, then $\exists^{r \bmod 2^q} x\, \varphi(x, \bar{y})$ is a formula with free variables $\bar{y}$, satisfied in $(\mathcal{A}, \bar{b})$ iff
   $$|\{a \in A : \mathcal{A} \models \varphi[a, \bar{b}]\}| \equiv r \pmod{2^q}.$$
2. **Even-Cycles operator:** If $\varphi_{\mathrm{dom}}(u, \bar{y})$ and $\varphi_{\mathrm{edge}}(u, v, \bar{y})$ are formulas (with distinct bound variables $u, v$ not occurring in $\bar{y}$), then
   $$\mathrm{EC}_{u, v}\bigl(\varphi_{\mathrm{dom}}(u, \bar{y}),\; \varphi_{\mathrm{edge}}(u, v, \bar{y})\bigr)$$
   is a formula with free variables $\bar{y}$, satisfied in $(\mathcal{A}, \bar{b})$ iff the directed graph $(D, R)$ with vertex set $D := \{a \in A : \mathcal{A} \models \varphi_{\mathrm{dom}}[a, \bar{b}]\}$ and edge set $R := \{(a, a') \in D \times D : \mathcal{A} \models \varphi_{\mathrm{edge}}[a, a', \bar{b}]\}$ is a disjoint union of directed cycles (every $a \in D$ has in-degree $1$ and out-degree $1$ in $R$) and the number of directed cycles of even length in $(D, R)$ is even.

Clearly $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma)$ has an **effective (recursive) syntax**: well-formedness is purely syntactic and decidable in linear time.

### 1.4 Algebraic Pseudovariety $\mathbf{L(Com \cap \overline{G_2})}$

For a regular language $L \subseteq \Sigma^+$, let $\eta_L : \Sigma^+ \to S(L)$ denote its **syntactic semigroup** (the quotient of $\Sigma^+$ by the syntactic congruence $u \sim_L v \iff \forall x, y \in \Sigma^*\, (x u y \in L \leftrightarrow x v y \in L)$). Let $E(S) := \{e \in S : e^2 = e\}$ denote the set of idempotents of a finite semigroup $S$.

Define the pseudovariety $\mathbf{L(Com \cap \overline{G_2})} = \mathbf{LCom} \cap \overline{\mathbf{G}_2}$ of all finite semigroups $S$ satisfying:
- **(A1) Local commutativity ($\mathbf{LCom}$):** For every idempotent $e \in E(S)$, the local submonoid $e S e$ is commutative; equivalently,
  $$\forall e \in E(S),\; \forall x, y \in S:\qquad e x e y e = e y e x e.$$
- **(A2) $2$-group condition ($\overline{\mathbf{G}_2}$):** Every subgroup of $S$ is a $2$-group (automatically abelian by (A1)); equivalently, for every $s \in S$, the period $p(s) := \min\{p \ge 1 : s^\omega s^p = s^\omega\}$ (where $s^\omega$ is the unique idempotent in $\langle s \rangle$) is a power of $2$.

### 1.5 Main Theorem (Affirmative Resolution of Both Open Questions)

**Theorem 1.1.** *Let $\Sigma$ be a finite non-empty alphabet and let $L \subseteq \Sigma^+$. The following four conditions are equivalent:*
1. *$L$ is definable by a sentence of $\mathord{<}\text{-inv-FO+MOD}_2(\sigma_\Sigma)$ (order-invariant on all finite $\sigma_\Sigma$-structures).*
2. *$L$ is definable by a sentence of $\mathord{<}\text{-inv-FO+MOD}_2^{\mathfrak{C}_\Sigma}(\sigma_\Sigma)$ (order-invariant on $\Sigma$-strings).*
3. *$L$ is regular and its syntactic semigroup $S(L)$ belongs to $\mathbf{L(Com \cap \overline{G_2})}$.*
4. *$L$ is definable by a sentence of the effective-syntax logic $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma_\Sigma)$.*

*Consequently:*
- *Membership of a regular language $L \subseteq \Sigma^+$ (given by a DFA/NFA/regular expression) in $\mathord{<}\text{-inv-FO+MOD}_2(\sigma_\Sigma)$ is **decidable** (in polynomial time in $|S(L)|$, namely $O(|E(S)| \cdot |S|^2)$ from the multiplication table of $S(L)$).*
- *$\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma_\Sigma)$ has an **effective syntax** and captures the exact expressive power of both $\mathord{<}\text{-inv-FO+MOD}_2(\sigma_\Sigma)$ and $\mathord{<}\text{-inv-FO+MOD}_2^{\mathfrak{C}_\Sigma}(\sigma_\Sigma)$ on strings.*

**Proof Roadmap.** The implication $(1) \implies (2)$ is immediate from the definitions. We prove:
- **Section 2:** $(4) \implies (1)$ (effective translation of $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma)$ into $\mathord{<}\text{-inv-FO+MOD}_2(\sigma)$ on all finite $\sigma$-structures).
- **Section 3:** $(2) \implies (3)$ (regularity and $\overline{\mathbf{G}_2}$ via $\mathrm{MSO}(<)$ and Smolensky's theorem; local commutativity $\mathbf{LCom}$ via Harwath–Schweikardt's Shift Locality Theorem 3.7 at $p = 2, t = 3$, plus an algebraic remark showing $\mathbf{LCom}$ is equivalent to the disjoint $3$-shift identity).
- **Section 4:** Pure Graph-Theoretic Core — the **Eulerian Loop-Commutation Theorem** (Theorems 4.1 and 4.3), showing that on any Eulerian directed multigraph, equivalence under local loop commutations is completely determined by the boundary-matching parities $\sigma_{C_j}$ of the connected components $C_j$ of the multiplicity-$\ge 2$ graph $H_{\ge 2}$.
- **Section 5:** $(3) \implies (4)$ (Overlap Loop Commutation Lemma for de Bruijn graphs $G_{K+1}$ over $\mathbf{LCom}$, Common Cycle-Pumping Lemma over $\overline{\mathbf{G}_2}$, and explicit definability of the finite profile and component-sign invariants $\Phi_{C_j}$ in $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma_\Sigma)$).

---

## 2. Proof of $(4) \implies (1)$: Soundness of the Effective Syntax on All Finite Structures

**Proposition 2.1.** *For every finite relational signature $\sigma$, every formula $\psi(\bar{y}) \in \mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma)$ can be effectively translated into a formula $\psi^*(\bar{y}) \in \mathord{<}\text{-inv-FO+MOD}_2(\sigma)$ (order-invariant on the class of all finite $\sigma$-structures) that is equivalent to $\psi(\bar{y})$ on all finite $\sigma$-structures.*

*Proof.* We proceed by structural induction on $\psi(\bar{y})$. Atomic formulas, Boolean connectives, and first-order quantifiers $\exists, \forall$ are translated homomorphically, manifestly preserving order-invariance on all finite $\sigma$-structures.

**Case 1: $\psi(\bar{y}) = \exists^{r \bmod 2^q} x\, \varphi(x, \bar{y})$ ($q \ge 1$, $0 \le r < 2^q$).**
By the induction hypothesis, $\varphi(x, \bar{y})$ has an equivalent translation $\varphi^*(x, \bar{y}) \in \mathord{<}\text{-inv-FO+MOD}_2(\sigma)$. For any $k \ge 1$, define the $\mathrm{FO+MOD}_2(\sigma \cup \{<\})$-formula (choosing fresh bound variables $x_1, \dots, x_k$):
$$\theta_k(\bar{y}) \;:=\; \exists^{1 \bmod 2} x_1\, \exists^{1 \bmod 2} x_2 \cdots \exists^{1 \bmod 2} x_k\, \Bigl(\bigwedge_{i=1}^{k-1} (x_i < x_{i+1}) \;\wedge\; \bigwedge_{i=1}^k \varphi^*(x_i, \bar{y})\Bigr).$$
Fix any finite $\sigma$-structure $\mathcal{A}$, any assignment $\bar{b}$ to $\bar{y}$, and any linear order $<$ on $A$. Let $P := \{a \in A : \mathcal{A} \models \varphi[a, \bar{b}]\}$ and $m := |P|$; because $\varphi^*$ is order-invariant on $\mathcal{A}$, $P$ is independent of $<$. Let $f(a_1, \dots, a_k) \in \{0, 1\}$ be the indicator of $(a_1 < \dots < a_k \wedge a_1, \dots, a_k \in P)$. Because reduction modulo $2$ is a ring homomorphism $\mathbb{Z} \to \mathbb{Z}/2\mathbb{Z}$, iterated modulo-$2$ counting satisfies by induction on $k$:
$$\sum_{a_1 \in A} \Bigl(\cdots \Bigl(\sum_{a_k \in A} f(a_1, \dots, a_k) \bmod 2\Bigr) \cdots \bmod 2\Bigr) \;\equiv\; \sum_{(a_1, \dots, a_k) \in A^k} f(a_1, \dots, a_k) \;=\; \binom{m}{k} \pmod 2.$$
Hence $(\mathcal{A}, <) \models \theta_k[\bar{b}] \iff \binom{m}{k} \equiv 1 \pmod 2$, which depends only on $m = |P|$ and is therefore independent of $<$. By Lucas's Theorem, the $j$-th binary digit ($0 \le j < q$) of $m$ equals $\binom{m}{2^j} \bmod 2$. Letting $r = \sum_{j=0}^{q-1} r_j 2^j$ ($r_j \in \{0, 1\}$), the formula
$$\psi^*(\bar{y}) \;:=\; \bigwedge_{\substack{0 \le j < q \\ r_j = 1}} \theta_{2^j}(\bar{y}) \;\wedge\; \bigwedge_{\substack{0 \le j < q \\ r_j = 0}} \neg \theta_{2^j}(\bar{y})$$
is in $\mathord{<}\text{-inv-FO+MOD}_2(\sigma)$ and holds in $(\mathcal{A}, <, \bar{b})$ iff $m \equiv r \pmod{2^q}$.

**Case 2: $\psi(\bar{y}) = \mathrm{EC}_{u, v}(\varphi_{\mathrm{dom}}(u, \bar{y}), \varphi_{\mathrm{edge}}(u, v, \bar{y}))$.**
By the induction hypothesis, we have equivalent translations $\varphi_{\mathrm{dom}}^*(u, \bar{y}), \varphi_{\mathrm{edge}}^*(u, v, \bar{y}) \in \mathord{<}\text{-inv-FO+MOD}_2(\sigma)$. Following Niemistö (Example 2.4 of Harwath–Schweikardt 2016), define (using fresh variables $x, y, z, x', y'$ avoiding capture):
$$\begin{aligned}
\psi_{\mathrm{cyc}}(\bar{y}) &\;:=\; \forall x \Bigl(\varphi_{\mathrm{dom}}^*(x, \bar{y}) \to \bigl(\exists! y\, (\varphi_{\mathrm{dom}}^*(y, \bar{y}) \wedge \varphi_{\mathrm{edge}}^*(x, y, \bar{y})) \;\wedge\; \exists! z\, (\varphi_{\mathrm{dom}}^*(z, \bar{y}) \wedge \varphi_{\mathrm{edge}}^*(z, x, \bar{y}))\bigr)\Bigr), \\
\psi_{\mathrm{inv}}(\bar{y}) &\;:=\; \exists^{0 \bmod 2} x\, \exists^{1 \bmod 2} y\, \Bigl(\varphi_{\mathrm{dom}}^*(x, \bar{y}) \wedge \varphi_{\mathrm{dom}}^*(y, \bar{y}) \wedge x < y \\
&\qquad\qquad \wedge\; \exists x'\, \exists y'\, \bigl(\varphi_{\mathrm{dom}}^*(x', \bar{y}) \wedge \varphi_{\mathrm{dom}}^*(y', \bar{y}) \wedge \varphi_{\mathrm{edge}}^*(x, x', \bar{y}) \wedge \varphi_{\mathrm{edge}}^*(y, y', \bar{y}) \wedge y' < x'\bigr)\Bigr),
\end{aligned}$$
and set $\psi^*(\bar{y}) := \psi_{\mathrm{cyc}}(\bar{y}) \wedge \psi_{\mathrm{inv}}(\bar{y})$. Fix any finite $\sigma$-structure $\mathcal{A}$, assignment $\bar{b}$, and linear order $<$ on $A$. Because $\varphi_{\mathrm{dom}}^*$ and $\varphi_{\mathrm{edge}}^*$ are order-invariant on $\mathcal{A}$, the induced graph $(D, R)$ is independent of $<$.
- If $(D, R)$ is not a disjoint union of directed cycles, then $\psi_{\mathrm{cyc}}(\bar{b})$ is false for every $<$, so $\psi^*(\bar{b})$ is false independently of $<$.
- If $(D, R)$ is a disjoint union of directed cycles, then $R$ is the graph of a permutation $\pi : D \to D$. By the same mod-$2$ linearity of iterated counting, $\psi_{\mathrm{inv}}(\bar{b})$ holds iff the number of inversions $\mathrm{inv}_<(\pi) := |\{(a, a') \in D^2 : a < a' \wedge \pi(a') < \pi(a)\}|$ is even. For every finite permutation $\pi$ on a linearly ordered set $(D, <)$, $\mathrm{inv}_<(\pi) \equiv |D| - c(\pi) \equiv \#(\text{even-length cycles of }\pi) \pmod 2$ (including $D = \emptyset$, where both sides are $0$). Thus $\psi^*(\bar{b})$ holds iff $(D, R)$ is a disjoint union of cycles with an even number of even-length cycles, independently of $<$.

Hence $\psi^* \in \mathord{<}\text{-inv-FO+MOD}_2(\sigma)$. $\blacksquare$

---

## 3. Proof of $(2) \implies (3)$: Necessity of $\mathbf{L(Com \cap \overline{G_2})}$

Assume $L \subseteq \Sigma^+$ is defined by a sentence $\varphi \in \mathord{<}\text{-inv-FO+MOD}_2^{\mathfrak{C}_\Sigma}(\sigma_\Sigma)$.

### 3.1 Regularity and the $2$-Group Condition ($\overline{\mathbf{G}_2}$)

**Proposition 3.1.** *$L$ is regular and every subgroup of its syntactic semigroup $S(L)$ is a $2$-group.*

*Proof.* Because $\varphi$ is order-invariant on $\mathfrak{C}_\Sigma$, evaluating $\varphi$ with $<$ interpreted as the natural left-to-right string order $<_{\mathrm{str}}$ on $\{1, \dots, |w|\}$ defines the exact same language $L$. Since $E^{\mathcal{S}_w}$ is $\mathrm{FO}(<_{\mathrm{str}})$-definable, $L$ is definable in $\mathrm{FO+MOD}_2(<_{\mathrm{str}})$.

1. **Regularity:** Every $\mathrm{FO+MOD}_2(<_{\mathrm{str}})$-formula translates into $\mathrm{MSO}(<_{\mathrm{str}})$: inductively, $\exists^{r \bmod 2} x\, \alpha(x, \bar{y})$ is equivalent to the existence of a monadic set $X$ recording the prefix parity of $\{x : \alpha(x, \bar{y})\}$ along $<_{\mathrm{str}}$ (specifically, at the first element $1$, $X(1) \leftrightarrow \alpha(1)$; at each successor $(u, v)$, $X(v) \leftrightarrow (X(u) \oplus \alpha(v))$; and at the last element $n$, $X(n)$ iff $r = 1$). By the Büchi–Elgot–Trakhtenbrot theorem, $L$ is regular.

2. **$2$-group condition ($\overline{\mathbf{G}_2}$):** Suppose for contradiction that $S(L)$ contains a subgroup that is not a $2$-group. By Cauchy's theorem, there exists an element $g \in S(L)$ of odd prime order $r \ge 3$ inside some subgroup with identity $e = g^r \in E(S(L))$, so $e g = g e = g$, $g^r = e$, and $g \neq e$. Pick words $w_e, w_g \in \Sigma^+$ with $\eta_L(w_e) = e$, $\eta_L(w_g) = g$. Because $g \neq e$ in the syntactic semigroup $S(L)$, there exist $\alpha, \beta \in \Sigma^*$ such that $\alpha w_e \beta \in L \iff \alpha w_g \beta \notin L$.

   Introduce a fresh dummy letter $\# \notin \Sigma$ and relativize every quantifier (both $\exists, \forall$ and $\exists^{i \bmod 2}$) of the $\mathrm{FO+MOD}_2(<_{\mathrm{str}})$-sentence $\varphi$ to $\neg P_\#(x)$ (while replacing $E(u, v)$ by its $\mathrm{FO}(<_{\mathrm{str}})$-definition among $\neg P_\#$-positions: $u < v \wedge \neg \exists z\, (u < z \wedge z < v \wedge \neg P_\#(z))$). Let $\widehat{\varphi} \in \mathrm{FO+MOD}_2(\sigma_{\Sigma \cup \{\#\}} \cup \{<_{\mathrm{str}}\})$ be the resulting sentence; then for every $W \in (\Sigma \cup \{\#\})^+$ containing at least one letter from $\Sigma$, $\mathcal{S}_W \models \widehat{\varphi} \iff \mathrm{erase}_\#(W) \in L$.

   Set $\ell_0 := |w_e| + |w_g|$ and define equal-length gadget words over $\Sigma \cup \{\#\}$:
   $$u_0 := w_e \cdot \#^{|w_g|}, \qquad u_1 := w_g \cdot \#^{|w_e|}, \qquad |u_0| = |u_1| = \ell_0.$$
   For each $m \ge 1$ and each bitstring $b = b_1 \cdots b_m \in \{0, 1\}^m$, define the fixed-length string
   $$W_m(b) := \alpha \, u_{b_1} \, u_{b_2} \cdots u_{b_m} \, \beta \in (\Sigma \cup \{\#\})^N, \qquad N := |\alpha| + |\beta| + m \ell_0.$$
   Its erasure maps under $\eta_L$ to $\eta_L(\alpha) \cdot e^{m - |b|_1} g^{|b|_1} \cdot \eta_L(\beta) = \eta_L(\alpha) \cdot g^{|b|_1 \bmod r} \cdot \eta_L(\beta)$ (using $e g = g e = g$ and $g^r = e$). Hence the truth value $f(|b|_1 \bmod r) := \mathbf{1}[W_m(b) \in \widehat{L}]$ depends only on $|b|_1 \bmod r$, and satisfies $f(0) \neq f(1)$. Replacing $\widehat{\varphi}$ by $\neg \widehat{\varphi}$ if necessary, assume $f(0) = 1$ and $f(1) = 0$.

   Since $r$ is prime, for each $k \in \{1, \dots, r-1\}$ the sequence $0, k, 2k, \dots, (r-1)k \bmod r$ visits all of $\mathbb{Z}/r\mathbb{Z}$; because $f$ takes both values $0$ and $1$, there exists $c_k \in \{0, \dots, r-1\}$ such that $f(c_k \bmod r) = 1$ and $f((k + c_k) \bmod r) = 0$. By Harwath–Schweikardt Theorem 3.9 (`thm:formula2circuit`), there exist constants $d, s \in \mathbb{N}$ such that for every $m$, evaluating $\widehat{\varphi}$ on $W_{m + r}(b \cdot 1^{c_k} \cdot 0^{r - c_k})$ is computed by a $\mathrm{MOD}_2$-circuit $C_{m, k}(b)$ of depth $d$ and size $O(m^s)$ (hard-wiring the fixed bits of $\alpha, \beta$, the fixed order $<_{\mathrm{str}}$, and replacing each input bit of $u_{b_i}$ by $b_i$, $\neg b_i$, $0$, or $1$). Taking the conjunction $C_m(b) := \bigwedge_{k=1}^{r-1} C_{m, k}(b)$ yields a $\mathrm{MOD}_2$-circuit family of constant depth $d + 1$ and polynomial size $O(r m^s)$ accepting $b \in \{0, 1\}^m$ iff $|b|_1 \equiv 0 \pmod r$ (for $k \equiv |b|_1 \not\equiv 0 \pmod r$, $C_{m, k}(b) = f((k + c_k) \bmod r) = 0$; for $|b|_1 \equiv 0 \pmod r$, every $C_{m, k}(b) = f(c_k \bmod r) = 1$). This contradicts Smolensky's theorem (Harwath–Schweikardt Theorem 3.8, `thm:smolensky`, with prime power $p = 2$ and odd prime $r$). $\blacksquare$

### 3.2 Local Commutativity ($\mathbf{LCom}$) via Shift Locality at $t = 3$

**Proposition 3.2.** *If a regular language $L \subseteq \Sigma^+$ is definable in $\mathrm{arb}\text{-inv-FO+MOD}_2^{\mathfrak{C}_\Sigma}(\sigma_\Sigma)$ (and in particular in $\mathord{<}\text{-inv-FO+MOD}_2^{\mathfrak{C}_\Sigma}(\sigma_\Sigma)$), then $S(L) \in \mathbf{LCom}$; that is, $e a e b e = e b e a e$ for all $e \in E(S(L))$ and all $a, b \in S(L)$.*

*Proof.* Suppose for contradiction that there exist $e \in E(S(L))$ and $a, b \in S(L)$ with $e a e b e \neq e b e a e$ in $S(L)$. Pick words $w_e, w_a, w_b \in \Sigma^+$ mapping under $\eta_L$ to $e, a, b$, and contexts $\alpha, \beta \in \Sigma^*$ such that $\alpha w_e w_a w_e w_b w_e \beta \in L \iff \alpha w_e w_b w_e w_a w_e \beta \notin L$. Set non-empty $\alpha' := \alpha w_e$ and $\beta' := w_e \beta$.

For each integer $m \ge 3$, define the five non-empty blocks
$$\mathbf{x} := \alpha' w_e^m, \qquad \mathbf{u}_0 := w_e^m w_a w_e^m, \qquad \mathbf{u}_1 := w_e^m w_b w_e^m, \qquad \mathbf{u}_2 := w_e^m w_e w_e^m, \qquad \mathbf{z} := w_e^m \beta',$$
and the two strings
$$W_m := \mathbf{x} \, \mathbf{u}_0 \, \mathbf{u}_1 \, \mathbf{u}_2 \, \mathbf{z}, \qquad W'_m := \mathbf{x} \, \mathbf{u}_1 \, \mathbf{u}_2 \, \mathbf{u}_0 \, \mathbf{z}.$$
Since $e^2 = e$, we have $\eta_L(W_m) = \eta_L(\alpha) e a e b e \eta_L(\beta)$ and $\eta_L(W'_m) = \eta_L(\alpha) e b e a e \eta_L(\beta)$, whence $W_m \in L \iff W'_m \notin L$ for every $m \ge 3$.

Let $\tilde{\sigma} := \sigma_\Sigma \cup \{F, X, Z\}$ where $F$ is binary and $X, Z$ are unary. Let $p_0 := |\mathbf{x}|$, $q_0 := p_0 + |\mathbf{u}_0|$, $q_1 := q_0 + |\mathbf{u}_1|$, $q_2 := q_1 + |\mathbf{u}_2|$, and set $s_0 := p_0 + 1$, $t_0 := q_0$, $s_1 := q_0 + 1$, $t_1 := q_1$, $s_2 := q_1 + 1$, $t_2 := q_2$. Define the $\tilde{\sigma}$-structure $\mathcal{A}_m$ on the universe $\{1, \dots, |W_m|\}$ of $\mathcal{S}_{W_m}$ by:
- $P_c^{\mathcal{A}_m} := P_c^{\mathcal{S}_{W_m}}$ for all $c \in \Sigma$;
- $E^{\mathcal{A}_m} := E^{\mathcal{S}_{W_m}} \setminus \{(p_0, p_0 + 1),\; (q_0, q_0 + 1),\; (q_1, q_1 + 1),\; (q_2, q_2 + 1)\}$;
- $F^{\mathcal{A}_m} := \{(s_0, t_0),\; (s_1, t_1),\; (s_2, t_2)\}$;
- $X^{\mathcal{A}_m} := \{p_0\}$ and $Z^{\mathcal{A}_m} := \{q_2 + 1\}$.

Let $\mathfrak{C} := \{\mathcal{A}_m : m \ge 3\}$ (closed under isomorphism). Let $r_m := m |w_e| - 2 \ge 1$. Check the $r_m$-neighborhoods of $s_0, s_1, s_2$ in $\mathcal{A}_m$:
1. **Pairwise disjointness:** Because all four inter-block $E$-edges are deleted and $F^{\mathcal{A}_m}$ only pairs $s_i$ with $t_i$ inside $\mathbf{u}_i$, the three blocks $\mathbf{u}_0, \mathbf{u}_1, \mathbf{u}_2$ lie in pairwise distinct connected components of the Gaifman graph of $\mathcal{A}_m$. Hence $N_{r_m}^{\mathcal{A}_m}(s_0)$, $N_{r_m}^{\mathcal{A}_m}(s_1)$, $N_{r_m}^{\mathcal{A}_m}(s_2)$ are pairwise disjoint.
2. **Rooted isomorphism:** From $s_i$, vertices at distance $\le r_m$ in $\mathcal{A}_m$ consist precisely of the forward prefix $[s_i, s_i + r_m]$ (of length $r_m + 1 = m|w_e| - 1 < m|w_e|$, contained strictly inside the leading $w_e^m$ of $\mathbf{u}_i$) together with—via the single $F$-edge $(s_i, t_i)$—the backward suffix $[t_i - (r_m - 1), t_i]$ (of length $r_m = m|w_e| - 2 < m|w_e|$, contained strictly inside the trailing $w_e^m$ of $\mathbf{u}_i$). Because $|\mathbf{u}_i| \ge 2m|w_e| + 1$, the gap between $s_i + r_m$ and $t_i - (r_m - 1)$ is at least $4$, so no $E$-edge connects the prefix to the suffix, neither $X$ nor $Z$ occurs in $\mathbf{u}_i$, and the unique $F$-edge is $(s_i, t_i)$. Because the labels on both ends depend only on $w_e^m$, we have
   $$(\mathcal{N}_{r_m}^{\mathcal{A}_m}(s_0), s_0) \;\cong\; (\mathcal{N}_{r_m}^{\mathcal{A}_m}(s_1), s_1) \;\cong\; (\mathcal{N}_{r_m}^{\mathcal{A}_m}(s_2), s_2).$$

Now let $\varphi \in \mathrm{arb}\text{-inv-FO+MOD}_2^{\mathfrak{C}_\Sigma}(\sigma_\Sigma)$ define $L$, and construct the $3$-ary formula $\psi(x_0, x_1, x_2) \in \mathrm{FO+MOD}_2(\tilde{\sigma}_{\mathrm{arb}})$:
$$\psi(x_0, x_1, x_2) \;:=\; \exists \tilde{x}_0\, \exists \tilde{x}_1\, \exists \tilde{x}_2\, \Bigl(\bigwedge_{0 \le i < j \le 2} (x_i \neq x_j) \;\wedge\; \bigwedge_{i=0}^2 F(x_i, \tilde{x}_i) \;\wedge\; \varphi'(x_0, \tilde{x}_0, x_1, \tilde{x}_1, x_2, \tilde{x}_2)\Bigr),$$
where $\varphi'$ is obtained from $\varphi$ (after renaming bound variables to avoid $\{x_0, \tilde{x}_0, x_1, \tilde{x}_1, x_2, \tilde{x}_2\}$) by replacing every atom $E(\mu, \nu)$ with
$$\chi_E(\mu, \nu) \;:=\; E(\mu, \nu) \;\vee\; (X(\mu) \wedge \nu = x_0) \;\vee\; (\mu = \tilde{x}_0 \wedge \nu = x_1) \;\vee\; (\mu = \tilde{x}_1 \wedge \nu = x_2) \;\vee\; (\mu = \tilde{x}_2 \wedge Z(\nu)).$$
In $\mathcal{A}_m$, if $(a_0, a_1, a_2)$ is a permutation $(s_{\sigma(0)}, s_{\sigma(1)}, s_{\sigma(2)})$ of $(s_0, s_1, s_2)$, then $\chi_E$ defines the exact successor relation of the string structure $\mathcal{S}_{W_\sigma}$ for $W_\sigma := \mathbf{x} \, \mathbf{u}_{\sigma(0)} \, \mathbf{u}_{\sigma(1)} \, \mathbf{u}_{\sigma(2)} \, \mathbf{z} \in \mathfrak{C}_\Sigma$; hence $\psi[a_0, a_1, a_2]$ is $\mathrm{arb}$-invariant on $\mathcal{A}_m$ and holds iff $W_\sigma \in L$. If $(a_0, a_1, a_2)$ is not a permutation of $(s_0, s_1, s_2)$, the guard $\bigwedge_{i < j} (x_i \neq x_j) \wedge \bigwedge_i F(x_i, \tilde{x}_i)$ is false independently of all numerical predicates. Therefore $\psi \in \mathrm{arb}\text{-inv-FO+MOD}_2^{\mathfrak{C}}(\tilde{\sigma})$.

Yet for every $m \ge 3$, $\mathcal{A}_m \models \psi[s_0, s_1, s_2] \iff W_m \in L$ and $\mathcal{A}_m \models \psi[s_1, s_2, s_0] \iff W'_m \in L$, so $\mathcal{A}_m \models \psi[s_0, s_1, s_2] \iff \mathcal{A}_m \not\models \psi[s_1, s_2, s_0]$. Since $n_m := |\mathcal{A}_m| = |\alpha'| + |\beta'| + |w_a| + |w_b| + (8m + 1)|w_e| = \Theta(m)$ while $r_m = m|w_e| - 2 = \Omega(n_m)$, we have $r_m > (\log n_m)^c$ for every $c \in \mathbb{N}$ once $m$ is sufficiently large. This contradicts Harwath–Schweikardt's Shift Locality Theorem (Theorem 3.7, `thm:CyclicShiftLocality`) with prime power $p = 2$, $k = 1$, and $t = 3$ ($\gcd(2, 3) = 1$). $\blacksquare$

**Remark 3.3 (Algebraic Equivalence with Disjoint $3$-Shifts).** In any semigroup $S$, the local commutativity identity $e x e y e = e y e x e$ ($\forall e \in E(S), x, y \in S^1$) is equivalent to the **disjoint $3$-shift identity**
$$e u_0 f \, y_1 \, e u_1 f \, y_2 \, e u_2 f \;=\; e u_1 f \, y_1 \, e u_2 f \, y_2 \, e u_0 f \qquad (\forall e, f \in E(S),\; \forall u_0, u_1, u_2, y_1, y_2 \in S^1).$$
Indeed, setting $f = e$, $y_1 = y_2 = u_2 = e$ recovers $e u_0 e u_1 e = e u_1 e u_0 e$; conversely, assuming $\mathbf{LCom}$, two commutations (first in $e S e$, then in $f S f$) yield
$$(e u_0 f y_1 e)(e u_1 f y_2 e) u_2 f = (e u_1 f y_2 e)(e u_0 f y_1 e) u_2 f = e u_1 (f y_2 e u_0 f)(f y_1 e u_2 f) = e u_1 (f y_1 e u_2 f)(f y_2 e u_0 f).$$
This directly fulfills the heuristic of Harwath–Schweikardt §5 (p. 33) connecting shift locality to a variant of disjoint swap operations!

---

## 4. Pure Graph-Theoretic Core: The Eulerian Loop-Commutation Theorem

Let $G = (V, E)$ be a finite connected directed Eulerian multigraph (meaning every vertex $v \in V$ has $\mathrm{in\text{-}deg}(v) = \mathrm{out\text{-}deg}(v) =: d(v) \ge 1$ and the underlying graph is connected).

### 4.1 All-Distinct Edges Case (Theorem 4.1)

Assume first that all edges $e \in E$ are **distinctly labeled** (multiplicity $1$). An **Eulerian circuit** $C$ of $G$ is a cyclic ordering of $E$ respecting edge incidence; equivalently, $C$ is uniquely determined by its family of transition bijections
$$\pi_v(C) : \mathrm{In}(v) \xrightarrow{\;\sim\;} \mathrm{Out}(v) \qquad (v \in V)$$
whose disjoint union $\Pi_C := \bigsqcup_{v \in V} \pi_v(C) : E \to E$ consists of a single cycle of length $|E|$.

Two Eulerian circuits $C, C'$ of $G$ are related by a **local loop commutation** at a vertex $u \in V$ if $C$ decomposes cyclically at $u$ into three non-empty closed walks $C = A \cdot B \cdot R$ (based at $u$) and $C' = B \cdot A \cdot R$. Let $\equiv_{\mathrm{LCom}}$ denote the reflexive-symmetric-transitive closure of local loop commutations on the set of Eulerian circuits of $G$.

Note that for any two Eulerian circuits $C, C'$ and any $v \in V$, the composition $\pi_v(C)^{-1} \circ \pi_v(C')$ is a permutation of $\mathrm{In}(v)$, so its sign $\mathrm{sgn}(\pi_v(C)^{-1} \circ \pi_v(C')) \in \{+1, -1\}$ is canonically defined without choosing any reference orderings of $\mathrm{In}(v)$ or $\mathrm{Out}(v)$.

**Lemma 4.1 (Invariance of Vertex Signs under Loop Commutation).** *If $C'$ is obtained from $C$ by a local loop commutation at $u$, then $\pi_v(C') = \pi_v(C)$ for all $v \neq u$, and $\pi_u(C)^{-1} \circ \pi_u(C')$ is a $3$-cycle on $\mathrm{In}(u)$ (hence even). In particular, $C \equiv_{\mathrm{LCom}} C'$ implies $\mathrm{sgn}(\pi_v(C)^{-1} \circ \pi_v(C')) = +1$ for all $v \in V$.*

*Proof.* Write $C = A \cdot B \cdot R$ and $C' = B \cdot A \cdot R$ at $u$, where $A, B, R$ are non-empty edge-disjoint closed walks based at $u$, starting with distinct $b_1, b_2, b_3 \in \mathrm{Out}(u)$ and ending with distinct $a_1, a_2, a_3 \in \mathrm{In}(u)$, respectively. Every transition inside $A$, $B$, or $R$ is untouched, so $\pi_v(C') = \pi_v(C)$ for all $v \neq u$, and $\pi_u(C')(a) = \pi_u(C)(a)$ for all $a \in \mathrm{In}(u) \setminus \{a_1, a_2, a_3\}$. On $\{a_1, a_2, a_3\}$, $\pi_u(C)$ maps $(a_3, a_1, a_2) \mapsto (b_1, b_2, b_3)$ while $\pi_u(C')$ maps $(a_3, a_1, a_2) \mapsto (b_2, b_3, b_1)$. Thus $\pi_u(C)^{-1} \circ \pi_u(C') = (a_3 \; a_1 \; a_2)$, a $3$-cycle, which is even. $\blacksquare$

**Theorem 4.2 (Eulerian Loop-Commutation Theorem, All-Distinct Case).** *Let $G = (V, E)$ be a finite connected directed Eulerian multigraph with distinctly labeled edges, and let $C, C'$ be two Eulerian circuits of $G$. Then:*
$$C \equiv_{\mathrm{LCom}} C' \;\iff\; \forall v \in V,\quad \mathrm{sgn}\bigl(\pi_v(C)^{-1} \circ \pi_v(C')\bigr) = +1.$$

*Proof.* The forward direction is Lemma 4.1. We prove the converse by induction on $|E| \ge 1$.
- **Base case ($|E| = 1$):** There is a unique Eulerian circuit, so $C = C'$.
- **Inductive step ($|E| \ge 2$):** Assume the theorem holds for every connected directed Eulerian multigraph with strictly fewer than $|E|$ edges. Suppose for contradiction that there exist Eulerian circuits $C, C'$ of $G$ satisfying $\mathrm{sgn}(\pi_v(C)^{-1} \circ \pi_v(C')) = +1$ for all $v \in V$, yet $C \not\equiv_{\mathrm{LCom}} C'$.

**Claim 1 (No shared transition across the classes).** *For every pair $(\widetilde{C}, \widetilde{C}')$ with $\widetilde{C} \equiv_{\mathrm{LCom}} C$ and $\widetilde{C}' \equiv_{\mathrm{LCom}} C'$, there is no vertex $v \in V$ and edge $e_1 \in \mathrm{In}(v)$ with $\pi_v(\widetilde{C})(e_1) = \pi_v(\widetilde{C}')(e_1)$.*

*Proof of Claim 1.* Suppose $\pi_v(\widetilde{C})(e_1) = \pi_v(\widetilde{C}')(e_1) =: e_2 \in \mathrm{Out}(v)$. Since $|E| \ge 2$ and $\widetilde{C}$ is a single cycle, $e_1 \neq e_2$. Let $e_1 : u \to v$ and $e_2 : v \to w$. Construct the directed Eulerian multigraph $G'$ with $|E| - 1$ edges by replacing the two edges $e_1, e_2$ with a single fresh edge $e_{12} : u \to w$ (removing $v$ from $V$ iff $d_G(v) = 1$). Both $\widetilde{C}$ and $\widetilde{C}'$ immediately project (by collapsing $e_1 \to e_2$ into $e_{12}$) to Eulerian circuits $\overline{C}, \overline{C}'$ of $G'$, so $G'$ is connected and Eulerian. We check that $\mathrm{sgn}(\pi_x(\overline{C})^{-1} \circ \pi_x(\overline{C}')) = +1$ for every $x \in V(G')$:
- For every $x \in V(G') \setminus \{v\}$: $\mathrm{In}_{G'}(x)$ and $\mathrm{Out}_{G'}(x)$ are obtained from $\mathrm{In}_G(x)$ and $\mathrm{Out}_G(x)$ by at most renaming $e_2 \mapsto e_{12}$ (when $x = w$) and/or $e_1 \mapsto e_{12}$ (when $x = u$), under which $\pi_x(\overline{C})$ and $\pi_x(\overline{C}')$ coincide with $\pi_x(\widetilde{C})$ and $\pi_x(\widetilde{C}')$.
- For $x = v$ (when $d_G(v) \ge 2$): we check all four incidence cases of $u, w$ relative to $v$:
  1. $u \neq v, w \neq v$: $\mathrm{In}_{G'}(v) = \mathrm{In}_G(v) \setminus \{e_1\}$ and $\mathrm{Out}_{G'}(v) = \mathrm{Out}_G(v) \setminus \{e_2\}$; $\pi_v(\overline{C})$ and $\pi_v(\overline{C}')$ are the exact restrictions of $\pi_v(\widetilde{C})$ and $\pi_v(\widetilde{C}')$.
  2. $u = v, w \neq v$ ($e_1$ is a self-loop at $v$): $\mathrm{In}_{G'}(v) = \mathrm{In}_G(v) \setminus \{e_1\}$ and $\mathrm{Out}_{G'}(v) = (\mathrm{Out}_G(v) \setminus \{e_1, e_2\}) \cup \{e_{12}\}$. Identifying $e_{12} \leftrightarrow e_1$ identifies $\mathrm{Out}_{G'}(v)$ with $\mathrm{Out}_G(v) \setminus \{e_2\}$, under which every $a \in \mathrm{In}_G(v) \setminus \{e_1\}$ satisfies $\pi_v(\overline{C})(a) = \pi_v(\widetilde{C})(a)$ (when $\pi_v(\widetilde{C})(a) = e_1$, the subpath $a \to e_1 \to e_2$ collapses to $a \to e_{12} \leftrightarrow e_1$; otherwise $\pi_v(\widetilde{C})(a) \notin \{e_1, e_2\}$ is unchanged), and likewise for $\overline{C}'$.
  3. $u \neq v, w = v$ ($e_2$ is a self-loop at $v$): symmetrically, identifying $e_{12} \leftrightarrow e_2$ identifies $\mathrm{In}_{G'}(v)$ with $\mathrm{In}_G(v) \setminus \{e_1\}$ and $\mathrm{Out}_{G'}(v) = \mathrm{Out}_G(v) \setminus \{e_2\}$, under which $\pi_v(\overline{C})$ and $\pi_v(\overline{C}')$ are again the exact restrictions of $\pi_v(\widetilde{C})$ and $\pi_v(\widetilde{C}')$.
  4. $u = v, w = v$ (both $e_1, e_2$ are distinct self-loops at $v$): if $|E| = 2$, $G$ has only one Eulerian circuit $(e_1, e_2)$, contradicting $C \not\equiv_{\mathrm{LCom}} C'$. Hence $|E| \ge 3$, so neither $\widetilde{C}$ nor $\widetilde{C}'$ maps $e_2 \mapsto e_1$. Identifying $e_{12} \leftrightarrow e_2$ in $\mathrm{In}_{G'}(v)$ and $e_{12} \leftrightarrow e_1$ in $\mathrm{Out}_{G'}(v)$ identifies $\pi_v(\overline{C})$ and $\pi_v(\overline{C}')$ with the exact restrictions of $\pi_v(\widetilde{C})$ and $\pi_v(\widetilde{C}')$ to $\mathrm{In}_G(v) \setminus \{e_1\} \to \mathrm{Out}_G(v) \setminus \{e_2\}$.

In all four cases, $\pi_v(\overline{C})^{-1} \circ \pi_v(\overline{C}')$ is the restriction of $\pi_v(\widetilde{C})^{-1} \circ \pi_v(\widetilde{C}')$ obtained by deleting the fixed point $e_1$, and therefore has the exact same sign $+1$ (since $\mathrm{sgn}(\pi_v(\widetilde{C})^{-1} \circ \pi_v(\widetilde{C}')) = \mathrm{sgn}(\pi_v(C)^{-1} \circ \pi_v(C')) = +1$ by Lemma 4.1).

By the induction hypothesis applied to $G'$, $\overline{C} \equiv_{\mathrm{LCom}} \overline{C}'$ in $G'$. Replacing each occurrence of the edge $e_{12}$ by the length-$2$ path $e_1 \to e_2$ lifts every local loop commutation in $G'$ directly to a valid local loop commutation in $G$. Thus $\widetilde{C} \equiv_{\mathrm{LCom}} \widetilde{C}'$, contradicting $C \not\equiv_{\mathrm{LCom}} C'$. $\square_{\text{Claim 1}}$

**Claim 2 (Minimum degree $\ge 3$).** *Every vertex $v \in V$ satisfies $d(v) \ge 3$.*

*Proof of Claim 2.* If $d(v) \le 2$, the only even permutation of $\mathrm{In}(v)$ is the identity, so $\pi_v(C)^{-1} \circ \pi_v(C') = \mathrm{id}$, giving a shared transition $\pi_v(C) = \pi_v(C')$ and contradicting Claim 1. $\square_{\text{Claim 2}}$

For any Eulerian circuit $D$ of $G$, define the deterministic map $F(D) : E \to E$ as follows: at each vertex $v \in V$, decompose $D$ cyclically into its $d(v)$ minimal $v$-to-$v$ loops $L_1, \dots, L_{d(v)}$, where $L_i$ starts with $b_i \in \mathrm{Out}(v)$ and ends with $a_i \in \mathrm{In}(v)$; set $F(D)(a_i) := b_i$ for each $i \in \{1, \dots, d(v)\}$. Notice that $F(D)$ depends solely on $D$.

**Claim 3 (Forced rigid pairing).** *For every pair $(\widetilde{C}, \widetilde{C}')$ with $\widetilde{C} \equiv_{\mathrm{LCom}} C$ and $\widetilde{C}' \equiv_{\mathrm{LCom}} C'$, we have $\Pi_{\widetilde{C}} = F(\widetilde{C}')$.*

*Proof of Claim 3.* Fix any vertex $v \in V$, and let $\widetilde{C}'$ decompose cyclically at $v$ into minimal $v$-to-$v$ loops $L'_1, \dots, L'_d$ ($d = d(v) \ge 3$), where $L'_i$ starts with $b'_i \in \mathrm{Out}(v)$ and ends with $a'_i \in \mathrm{In}(v)$, so $\pi_v(\widetilde{C}')(a'_i) = b'_{i+1 \bmod d}$. Fix any $i \in \{1, \dots, d\}$; by cyclic relabeling, assume $i = d$. By Claim 1, $\pi_v(\widetilde{C})(a'_d) \neq b'_1$. Suppose for contradiction that $\pi_v(\widetilde{C})(a'_d) = b'_k$ for some $k \in \{2, \dots, d - 1\}$. Writing $\widetilde{C}' = A \cdot B \cdot R$ with non-empty closed walks $A := L'_1 \cdots L'_{k-1}$, $B := L'_k \cdots L'_{d-1}$, and $R := L'_d$ based at $v$, a single local loop commutation at $v$ produces $\widetilde{C}'_1 := B \cdot A \cdot R \equiv_{\mathrm{LCom}} \widetilde{C}' \equiv_{\mathrm{LCom}} C'$ in which $R$ (ending with $a'_d$) is followed by $B$ (starting with $b'_k$), so $\pi_v(\widetilde{C}'_1)(a'_d) = b'_k = \pi_v(\widetilde{C})(a'_d)$, contradicting Claim 1! Hence $\pi_v(\widetilde{C})(a'_i) = b'_i = F(\widetilde{C}')(a'_i)$ for all $v \in V$ and all $i$, i.e., $\Pi_{\widetilde{C}} = F(\widetilde{C}')$. $\square_{\text{Claim 3}}$

**Final Contradiction.** Choose any vertex $u \in V$. Since $d(u) \ge 3$ (Claim 2), decompose $C$ cyclically at $u$ into its $d(u)$ minimal loops $L_1, L_2, \dots, L_{d(u)}$ (starting with distinct $b_1, b_2, \dots, b_{d(u)} \in \mathrm{Out}(u)$ and ending with $a_1, \dots, a_{d(u)} \in \mathrm{In}(u)$), and set $R := L_3 \cdots L_{d(u)}$. Performing one local loop commutation at $u$ yields $C^* := L_2 \cdot L_1 \cdot R \equiv_{\mathrm{LCom}} C$. On the one hand, $\Pi_{C^*}(a_{d(u)}) = b_2 \neq b_1 = \Pi_C(a_{d(u)})$, so $\Pi_{C^*} \neq \Pi_C$. On the other hand, applying Claim 3 to both $(C, C')$ and $(C^*, C')$ gives
$$\Pi_C = F(C') = \Pi_{C^*},$$
a contradiction. This completes the induction and proves Theorem 4.2. $\blacksquare$

---

### 4.2 Arbitrary Edge Multiplicities Case (Theorem 4.4)

Now let $G = (V, E)$ be a finite directed multigraph with **labeled edge types** $a \in T$, where each edge type $a : \mathrm{src}(a) \to \mathrm{dst}(a)$ has multiplicity $m(a) \ge 1$, together with $v_{\mathrm{start}}, v_{\mathrm{end}} \in V$, assuming $G$ has at least one Eulerian path from $v_{\mathrm{start}}$ to $v_{\mathrm{end}}$. Add one distinguished virtual return edge $e_{\mathrm{ret}} : v_{\mathrm{end}} \to v_{\mathrm{start}}$ of multiplicity $1$ (with a fresh label $\mathrm{RET} \notin T$) to obtain the connected Eulerian multigraph $\widehat{G} := G \cup \{e_{\mathrm{ret}}\}$.

Each Eulerian path $P$ from $v_{\mathrm{start}}$ to $v_{\mathrm{end}}$ in $G$ (a sequence of edge-type labels in $T$ using each $a \in T$ exactly $m(a)$ times) corresponds bijectively to the Eulerian circuit $\widehat{P} := P \cdot e_{\mathrm{ret}}$ of $\widehat{G}$ cut at $e_{\mathrm{ret}}$. Let $\equiv_{\mathrm{LCom}}$ be the equivalence relation on Eulerian paths from $v_{\mathrm{start}}$ to $v_{\mathrm{end}}$ in $G$ generated by **linear local loop commutations** $\alpha \cdot L_1 \cdot L_2 \cdot \beta \sim \alpha \cdot L_2 \cdot L_1 \cdot \beta$ (where $L_1, L_2$ are consecutive closed walks based at some vertex $v \in V$, neither containing $e_{\mathrm{ret}}$).

**Observation (Linear vs. Cyclic Loop Commutation).** *Linear local loop commutations on $P$ generate the exact same equivalence relation as cyclic local loop commutations on $\widehat{P} = P \cdot e_{\mathrm{ret}}$.*
Indeed, if $\widehat{P}$ decomposes at $u$ into $d$ loops $(L_0, L_1, \dots, L_{d-1})$ with $e_{\mathrm{ret}}$ lying inside $L_0$, then swapping $L_0$ with any adjacent block $L_1 \cdots L_s$ produces $(L_1 \cdots L_s, L_0, L_{s+1} \cdots L_{d-1})$, which as a cyclic circuit equals $(L_0, L_{s+1} \cdots L_{d-1}, L_1 \cdots L_s)$—literally swapping the two non-$e_{\mathrm{ret}}$ linear blocks $L_1 \cdots L_s$ and $L_{s+1} \cdots L_{d-1}$ inside $P$!

Now define the **multiplicity-$\ge 2$ undirected graph** $H_{\ge 2}$ on $V$ (the set of vertices visited by $\widehat{G}$) with undirected edge set
$$E(H_{\ge 2}) \;:=\; \bigl\{\{\mathrm{src}(a), \mathrm{dst}(a)\} : a \in T,\; m(a) \ge 2,\; \mathrm{src}(a) \neq \mathrm{dst}(a)\bigr\},$$
and let $C_1, \dots, C_r$ be the connected components of $H_{\ge 2}$.

For each component $C_j$, let
$$\begin{aligned}
E_{\mathrm{in}}(C_j) &\;:=\; \{e \in T \cup \{\mathrm{RET}\} : \mathrm{src}(e) \notin C_j,\; \mathrm{dst}(e) \in C_j\}, \\
E_{\mathrm{out}}(C_j) &\;:=\; \{e \in T \cup \{\mathrm{RET}\} : \mathrm{src}(e) \in C_j,\; \mathrm{dst}(e) \notin C_j\}.
\end{aligned}$$
By definition of $H_{\ge 2}$, **every edge in $E_{\mathrm{in}}(C_j) \cup E_{\mathrm{out}}(C_j)$ has multiplicity $1$** in $\widehat{G}$, and $|E_{\mathrm{in}}(C_j)| = |E_{\mathrm{out}}(C_j)|$ because $\widehat{G}$ is Eulerian. Thus any Eulerian path $P$ induces a canonical bijection $\mu_{C_j}(P) : E_{\mathrm{in}}(C_j) \xrightarrow{\sim} E_{\mathrm{out}}(C_j)$ mapping each entry edge $b \in E_{\mathrm{in}}(C_j)$ to the first exit edge $a \in E_{\mathrm{out}}(C_j)$ encountered after $b$ along $\widehat{P}$. Fixing an arbitrary reference bijection $\tau_{C_j} : E_{\mathrm{out}}(C_j) \xrightarrow{\sim} E_{\mathrm{in}}(C_j)$, define the **component sign**
$$\sigma_{C_j}(P) \;:=\; \mathrm{sgn}\bigl(\tau_{C_j} \circ \mu_{C_j}(P)\bigr) \;=\; (-1)^{|E_{\mathrm{in}}(C_j)| - c(\tau_{C_j} \circ \mu_{C_j}(P))} \in \{+1, -1\}$$
(taking $\sigma_{C_j}(P) := +1$ when $E_{\mathrm{in}}(C_j) = \emptyset$, i.e., when $C_j = V$).

**Lemma 4.3 (Component-Sign Product Identity).** *Let $\widetilde{G}$ be the all-distinct edge lift of $\widehat{G}$ (replacing each $a \in T$ of multiplicity $m(a)$ by distinct copies $a^{(1)}, \dots, a^{(m(a))}$, plus $e_{\mathrm{ret}}$), and let $C \subseteq V$ be any subset of vertices whose boundary edges $E_{\mathrm{in}}(C), E_{\mathrm{out}}(C)$ all have multiplicity $1$. Then for any two Eulerian circuits $\widetilde{P}, \widetilde{Q}$ of $\widetilde{G}$ (projecting to $P, Q$ in $G$):*
$$\prod_{v \in C} \mathrm{sgn}\bigl(\pi_v(\widetilde{P})^{-1} \circ \pi_v(\widetilde{Q})\bigr) \;=\; \sigma_C(P) \cdot \sigma_C(Q).$$

*Proof.* Let $E_{\mathrm{int}}(C) \subseteq E(\widetilde{G})$ be the set of edges with both endpoints in $C$, and set $X_C := E_{\mathrm{int}}(C) \sqcup E_{\mathrm{in}}(C)$. Then $\bigsqcup_{v \in C} \mathrm{In}_{\widetilde{G}}(v) = X_C$ and $\bigsqcup_{v \in C} \mathrm{Out}_{\widetilde{G}}(v) = E_{\mathrm{int}}(C) \sqcup E_{\mathrm{out}}(C)$. Extending $\tau_C : E_{\mathrm{out}}(C) \xrightarrow{\sim} E_{\mathrm{in}}(C)$ by the identity on $E_{\mathrm{int}}(C)$ gives a bijection $\widehat{\tau}_C := \mathrm{id}_{E_{\mathrm{int}}(C)} \sqcup \tau_C : E_{\mathrm{int}}(C) \sqcup E_{\mathrm{out}}(C) \xrightarrow{\sim} X_C$. Define the permutations on $X_C$:
$$\Pi_C(\widetilde{P}) \;:=\; \widehat{\tau}_C \circ \Bigl(\bigsqcup_{v \in C} \pi_v(\widetilde{P})\Bigr), \qquad \Pi_C(\widetilde{Q}) \;:=\; \widehat{\tau}_C \circ \Bigl(\bigsqcup_{v \in C} \pi_v(\widetilde{Q})\Bigr).$$
First, $\widehat{\tau}_C$ cancels in the ratio:
$$\Pi_C(\widetilde{P})^{-1} \circ \Pi_C(\widetilde{Q}) \;=\; \bigsqcup_{v \in C} \bigl(\pi_v(\widetilde{P})^{-1} \circ \pi_v(\widetilde{Q})\bigr) \;\implies\; \mathrm{sgn}(\Pi_C(\widetilde{P})) \cdot \mathrm{sgn}(\Pi_C(\widetilde{Q})) = \prod_{v \in C} \mathrm{sgn}\bigl(\pi_v(\widetilde{P})^{-1} \circ \pi_v(\widetilde{Q})\bigr).$$
Second, compute $\mathrm{sgn}(\Pi_C(\widetilde{P}))$:
- If $E_{\mathrm{in}}(C) = \emptyset$, then $C = V$ (by connectedness), so $\Pi_C(\widetilde{P}) = \Pi_{\widetilde{P}}$ and $\Pi_C(\widetilde{Q}) = \Pi_{\widetilde{Q}}$ are both single cycles of length $|E(\widetilde{G})|$, giving $\mathrm{sgn}(\Pi_C(\widetilde{P})) \cdot \mathrm{sgn}(\Pi_C(\widetilde{Q})) = +1 = \sigma_C(P) \cdot \sigma_C(Q)$.
- If $E_{\mathrm{in}}(C) \neq \emptyset$, every edge of $E_{\mathrm{int}}(C)$ lies on the single Eulerian circuit $\widetilde{P}$, hence on some maximal segment inside $C$ from an entry $b \in E_{\mathrm{in}}(C)$ to its matched exit $\mu_C(P)(b) \in E_{\mathrm{out}}(C)$, which $\widehat{\tau}_C$ maps to $\tau_C(\mu_C(P)(b)) \in E_{\mathrm{in}}(C)$. Thus the cycles of $\Pi_C(\widetilde{P})$ on $X_C$ are in bijection with the cycles of $\tau_C \circ \mu_C(P)$ on $E_{\mathrm{in}}(C)$, giving $c(\Pi_C(\widetilde{P})) = c(\tau_C \circ \mu_C(P))$ and likewise for $\widetilde{Q}$. Therefore
  $$\mathrm{sgn}(\Pi_C(\widetilde{P})) \cdot \mathrm{sgn}(\Pi_C(\widetilde{Q})) = (-1)^{(|X_C| - c(\tau_C \circ \mu_C(P))) + (|X_C| - c(\tau_C \circ \mu_C(Q)))} = (-1)^{c(\tau_C \circ \mu_C(P)) + c(\tau_C \circ \mu_C(Q))} = \sigma_C(P) \cdot \sigma_C(Q).$$
Combining the two expressions yields the identity. $\blacksquare$

**Theorem 4.4 (Eulerian Loop-Commutation Theorem, General Multiplicities).** *For any two Eulerian paths $P, Q$ from $v_{\mathrm{start}}$ to $v_{\mathrm{end}}$ in $G$:*
$$P \equiv_{\mathrm{LCom}} Q \;\iff\; \forall j \in \{1, \dots, r\},\quad \sigma_{C_j}(P) = \sigma_{C_j}(Q).$$

*Proof.*
- **($\Rightarrow$):** If $P \equiv_{\mathrm{LCom}} Q$, any local loop commutation in $G$ lifts to a local loop commutation in $\widetilde{G}$ between lifts $\widetilde{P}, \widetilde{Q}$ of $P, Q$. By Lemma 4.1, $\mathrm{sgn}(\pi_v(\widetilde{P})^{-1} \circ \pi_v(\widetilde{Q})) = +1$ for every $v \in V$; hence by Lemma 4.3, $\sigma_{C_j}(P) \cdot \sigma_{C_j}(Q) = +1$ for all $j$.
- **($\Leftarrow$):** Suppose $\sigma_{C_j}(P) = \sigma_{C_j}(Q)$ for all $j \in \{1, \dots, r\}$. Choose arbitrary lifts $\widetilde{P}, \widetilde{Q}$ of $\widehat{P}, \widehat{Q}$ in $\widetilde{G}$, and define the difference parity vector $\mathbf{d} \in \mathbb{F}_2^V$ by $(-1)^{d_v} := \mathrm{sgn}(\pi_v(\widetilde{P})^{-1} \circ \pi_v(\widetilde{Q}))$. By Lemma 4.3, for every connected component $C_j$ of $H_{\ge 2}$,
  $$\sum_{v \in C_j} d_v \equiv 0 \pmod 2.$$
  In any connected undirected graph $H_{\ge 2}[C_j]$, every even-weight vector in $\mathbb{F}_2^{C_j}$ is a sum of edge vectors $\mathbf{1}_u + \mathbf{1}_v$ for edges $\{u, v\} \in E(H_{\ge 2}[C_j])$ (pick a spanning tree of $H_{\ge 2}[C_j]$ and clear leaves bottom-up; even total weight forces the root to $0$). For each edge $\{u, v\} \in E(H_{\ge 2}[C_j])$, there exists an edge type $a : u \to v$ (or $v \to u$) with $m(a) \ge 2$. Transposing the two distinct copy labels $a^{(1)} \leftrightarrow a^{(2)}$ inside $\widetilde{Q}$ yields another valid lift $\widetilde{Q}'$ of the exact same unlabeled circuit $\widehat{Q}$; this transposes $a^{(1)}, a^{(2)}$ once inside $\mathrm{Out}(u)$ and once inside $\mathrm{In}(v)$ (leaving all $w \notin \{u, v\}$ unchanged), which adds exactly $\mathbf{1}_u + \mathbf{1}_v$ to $\mathbf{d} \in \mathbb{F}_2^V$. Applying this relabeling for each edge in the $\mathbb{F}_2$-decomposition of $\mathbf{d}$ yields a lift $\widetilde{Q}^*$ of $\widehat{Q}$ with $\mathrm{sgn}(\pi_v(\widetilde{P})^{-1} \circ \pi_v(\widetilde{Q}^*)) = +1$ for **every** $v \in V$. By Theorem 4.2, $\widetilde{P} \equiv_{\mathrm{LCom}} \widetilde{Q}^*$ in $\widetilde{G}$ (cyclically, and hence linearly by the Observation above). Forgetting copy superscripts gives $P \equiv_{\mathrm{LCom}} Q$ in $G$. $\blacksquare$

---

## 5. Proof of $(3) \implies (4)$: De Bruijn Graph Construction, Pumping, and Effective Syntax

Let $L \subseteq \Sigma^+$ be a regular language whose syntactic semigroup $S := S(L)$ belongs to $\mathbf{L(Com \cap \overline{G_2})}$, with syntactic morphism $\eta : \Sigma^+ \to S$.

### 5.1 Semigroup Constants and the Overlap Loop Commutation Lemma

Fix constants depending only on $S$ and $\Sigma$:
- Let $R := R_{|S|}(3) \ge 1$ be the multicolor Ramsey number such that every $|S|$-coloring of the complete graph on $\{0, 1, \dots, R\}$ contains a monochromatic triangle $0 \le i < j < \ell \le R$ (finite by Ramsey's theorem; explicitly $R \le 3 |S|!$). Then every word $p \in \Sigma^R$ contains an idempotent factor: coloring each pair $\{i, j\}$ ($0 \le i < j \le R$) by $\eta(p[i+1..j]) \in S$, a monochromatic triangle $0 \le i < j < \ell \le R$ of color $e \in S$ satisfies $e = \eta(p[i+1..\ell]) = \eta(p[i+1..j])\eta(p[j+1..\ell]) = e^2 \in E(S)$, so $p = p_L p_E p_R$ with $\eta(p_E) = e \in E(S)$.
- Set $t := |S|$ and choose $q \ge 1$ minimal such that $2^q \ge \max(|S|, 2)$, and set $\omega := 2^q$. For every $s \in S$, its cyclic subsemigroup $\langle s \rangle$ has index $\le |S| = t$ and period $p(s)$ dividing $2^q$ (since $p(s)$ is the order of a cyclic subgroup of $S$, hence a power of $2$ with $p(s) \le |S| \le 2^q$). Therefore, for **every** $s \in S$:
  $$s^{t + 2^q} = s^t, \qquad \text{and} \qquad (s^\omega)^2 = s^{2\omega} = s^\omega \in E(S).$$
- Set $K := (2\omega + 2) R$, $M := |\Sigma|^{K+1}$, and $T := (M + 1)(t + 1) + 1 \ge t + 2 \ge 3$.

For any string $w \in \Sigma^+$ of length $n \ge K + 1$, define its **de Bruijn multigraph** $G_{K+1}(w)$:
- Vertex set: $V(w) := \{w[i..i+K-1] : 1 \le i \le n - K + 1\} \subseteq \Sigma^K$, with $v_{\mathrm{start}}(w) := w[1..K]$ and $v_{\mathrm{end}}(w) := w[n-K+1..n]$.
- Edge types: each $(K+1)$-factor $a \in \Sigma^{K+1}$ is a directed edge from $\mathrm{pref}_K(a)$ to $\mathrm{suff}_K(a)$, occurring with multiplicity $m_w(a) := |\{i \in \{1, \dots, n - K\} : w[i..i+K] = a\}|$.
- The string $w$ corresponds bijectively to the Eulerian path $P_w$ in $G_{K+1}(w)$ from $v_{\mathrm{start}}(w)$ to $v_{\mathrm{end}}(w)$ whose $i$-th edge is $w[i..i+K]$.

**Lemma 5.1 (Overlap Loop Commutation Lemma).** *Let $u \in \Sigma^K$ and let $x_1, x_2, y_1, y_2 \in \Sigma^+$ satisfy $x_1 u = u y_1$ and $x_2 u = u y_2$ (i.e., two non-empty closed walks at vertex $u$ in $G_{K+1}$, possibly shorter than $K$). Then $\eta(x_1 x_2 u) = \eta(x_2 x_1 u)$ in $S$.*

*Proof.* Without loss of generality assume $|x_1| \le |x_2|$ (the opposite case is symmetric).
- **Case 1: $|x_1| \ge R$ (hence $|x_2| \ge R$).** Because $x_1 u = u y_1$ and $x_2 u = u y_2$ both start with $u$, and $K > R$, the prefix $p := \mathrm{pref}_R(u) \in \Sigma^R$ is a prefix of all three words $x_1, x_2, u$: write $x_1 = p \tilde{x}_1$, $x_2 = p \tilde{x}_2$, $u = p \tilde{u}$. By choice of $R$, write $p = p_L p_E p_R$ with $e := \eta(p_E) \in E(S)$. Using $e = e^2$ and commutativity of $e S e$:
  $$\begin{aligned}
  \eta(x_1 x_2 u) &= \eta(p_L p_E p_R \tilde{x}_1 p_L p_E p_R \tilde{x}_2 p_L p_E p_R \tilde{u}) \\
  &= \eta(p_L) \cdot \bigl(e \, \eta(p_R \tilde{x}_1 p_L) \, e\bigr) \cdot \bigl(e \, \eta(p_R \tilde{x}_2 p_L) \, e\bigr) \cdot \eta(p_R \tilde{u}) \\
  &= \eta(p_L) \cdot \bigl(e \, \eta(p_R \tilde{x}_2 p_L) \, e\bigr) \cdot \bigl(e \, \eta(p_R \tilde{x}_1 p_L) \, e\bigr) \cdot \eta(p_R \tilde{u}) = \eta(x_2 x_1 u).
  \end{aligned}$$
- **Case 2: $|x_1| < R$ and $|x_2| < \omega R$.** Then $|x_1| + |x_2| < (\omega + 1) R \le K = |u|$. Since $u$ is a prefix of $x_1 u$ and of $x_2 u$, the word $u$ has both periods $|x_1|$ and $|x_2|$. By the Fine–Wilf theorem, $x_1$ and $x_2$ are powers of a common word, so $x_1 x_2 = x_2 x_1$ already as strings, hence $\eta(x_1 x_2 u) = \eta(x_2 x_1 u)$.
- **Case 3: $|x_1| < R$ and $|x_2| \ge \omega R$.** Since $u$ has period $|x_1|$ and $|u| = (2\omega + 2)R > 2\omega |x_1|$, the prefix of $u$ of length $2\omega |x_1|$ is $x_1^{2\omega}$: write $u = x_1^{2\omega} u'$. Since $|x_2| \ge \omega R > \omega |x_1|$ and $x_2 u$ starts with $u$, $x_2$ starts with $x_1^\omega$: write $x_2 = x_1^\omega \tilde{x}_2$. Let $e := \eta(x_1^\omega) \in E(S)$. Using $e^2 = e$, string commutation $x_1 \cdot x_1^\omega = x_1^\omega \cdot x_1$, and commutativity of $e S e$:
  $$\begin{aligned}
  \eta(x_1 x_2 u) &= \eta(x_1 \cdot x_1^\omega \tilde{x}_2 \cdot x_1^\omega \cdot x_1^\omega u') = \eta(x_1^\omega \cdot x_1 \cdot x_1^\omega \cdot \tilde{x}_2 \cdot x_1^\omega \cdot x_1^\omega u') \\
  &= \bigl(e \, \eta(x_1) \, e\bigr) \cdot \bigl(e \, \eta(\tilde{x}_2) \, e\bigr) \cdot \eta(x_1^\omega u') \\
  &= \bigl(e \, \eta(\tilde{x}_2) \, e\bigr) \cdot \bigl(e \, \eta(x_1) \, e\bigr) \cdot \eta(x_1^\omega u') \\
  &= \eta(x_1^\omega \tilde{x}_2 \cdot x_1^\omega x_1 x_1^\omega \cdot x_1^\omega u') = \eta(x_1^\omega \tilde{x}_2 \cdot x_1 \cdot x_1^{2\omega} u') = \eta(x_2 x_1 u). \quad \blacksquare
  \end{aligned}$$

**Corollary 5.2.** *If $w, w' \in \Sigma^{\ge K+1}$ satisfy $G_{K+1}(w) = G_{K+1}(w')$, $v_{\mathrm{start}}(w) = v_{\mathrm{start}}(w')$, $v_{\mathrm{end}}(w) = v_{\mathrm{end}}(w')$, and $\sigma_{C_j}(P_w) = \sigma_{C_j}(P_{w'})$ for every connected component $C_j$ of $H_{\ge 2}(G_{K+1}(w))$, then $\eta(w) = \eta(w')$.*

*Proof.* By Theorem 4.4, $P_w \equiv_{\mathrm{LCom}} P_{w'}$ via a finite sequence of linear local loop commutations. Each linear local loop commutation at a vertex $u \in \Sigma^K$ replaces a factor $x_1 x_2 u$ (with $x_1 u = u y_1$, $x_2 u = u y_2$) by $x_2 x_1 u$, preserving $\eta$ by Lemma 5.1. $\blacksquare$

### 5.2 Cycle-Pumping Lemma

**Lemma 5.3 (Single-Cycle Pumping).** *Let $w \in \Sigma^{\ge K+1}$, and let $D$ be a simple directed cycle in $G_{K+1}(w)$ whose every edge $a \in D$ has multiplicity $m_w(a) \ge t + 2$. Then there exists $w_1 \in \Sigma^{\ge K+1}$ such that:*
1. *$\eta(w_1) = \eta(w)$;*
2. *$v_{\mathrm{start}}(w_1) = v_{\mathrm{start}}(w)$, $v_{\mathrm{end}}(w_1) = v_{\mathrm{end}}(w)$, and $m_{w_1}(a) = m_w(a) + 2^q \cdot \mathbf{1}[a \in D]$ for all $a \in \Sigma^{K+1}$ (hence $H_{\ge 2}(G_{K+1}(w_1)) = H_{\ge 2}(G_{K+1}(w))$);*
3. *$\sigma_{C_i}(P_{w_1}) = \sigma_{C_i}(P_w)$ for every connected component $C_i$ of $H_{\ge 2}(G_{K+1}(w))$.*

*Proof.* Set $G := G_{K+1}(w)$ and $G' := G - t D$ (decreasing $m_w(a)$ by $t$ for each edge $a \in D$). Since $m_w(a) \ge t + 2$ for every $a \in D$, every edge of $D$ retains multiplicity $\ge 2$ in $G'$; hence $G'$ has the exact same vertex set, edge support, and multiplicity-$\ge 2$ graph $H_{\ge 2}$ as $G$, and all vertices of $D$ lie inside a single connected component $C_j$ of $H_{\ge 2}$.

We construct an Eulerian path $Q_0$ in $G'$ from $v_{\mathrm{start}}$ to $v_{\mathrm{end}}$ with $\sigma_{C_i}(Q_0) = \sigma_{C_i}(P_w)$ for all $i \in \{1, \dots, r\}$:
- If $C_j = V(G)$ (so $r = 1$ and $E_{\mathrm{in}}(C_j) = \emptyset$), then $G' \cup \{e_{\mathrm{ret}}\}$ is balanced and strongly connected (same support as $G \cup \{e_{\mathrm{ret}}\}$), so by Euler's theorem it has an Eulerian circuit $\widehat{Q}_0$; cutting at $e_{\mathrm{ret}}$ gives $Q_0$, and $\sigma_{C_1}(Q_0) = +1 = \sigma_{C_1}(P_w)$ trivially.
- If $C_j \subsetneq V(G)$, then $E_{\mathrm{in}}(C_j)$ and $E_{\mathrm{out}}(C_j)$ are non-empty of equal size $d \ge 1$. Along $\widehat{P}_w$, each maximal external excursion outside $C_j$ leaves $C_j$ via some $f \in E_{\mathrm{out}}(C_j)$ and re-enters via $\nu_{\mathrm{out}}(f) \in E_{\mathrm{in}}(C_j)$. Contract each such external excursion into a single directed edge $e_f^{\mathrm{ext}} : \mathrm{src}(f) \to \mathrm{dst}(\nu_{\mathrm{out}}(f))$ on $C_j$, forming the directed multigraph $\widetilde{G}_j := G'[C_j] \cup \{e_f^{\mathrm{ext}} : f \in E_{\mathrm{out}}(C_j)\}$ (note that if $v_{\mathrm{start}}, v_{\mathrm{end}} \in C_j$, then $e_{\mathrm{ret}}$ is included in $G'[C_j]$; otherwise $e_{\mathrm{ret}}$ lies inside one of the contracted external excursions). Because subtracting $t D \subseteq G[C_j]$ preserves degree balance at every $v \in C_j$ and keeps every edge of $D$ at multiplicity $\ge 2 \ge 1$, $\widetilde{G}_j$ is balanced and strongly connected (same edge support as $G[C_j] \cup \{e_f^{\mathrm{ext}}\}$, which carries the contracted circuit $\widehat{P}_w$). By Euler's theorem, $\widetilde{G}_j$ has an Eulerian circuit $\widetilde{Q}$. Expanding each $e_f^{\mathrm{ext}}$ back into its exact external excursion of $\widehat{P}_w$ yields an Eulerian circuit $\widehat{Q}_0$ of $G' \cup \{e_{\mathrm{ret}}\}$ (cutting at $e_{\mathrm{ret}}$ to give $Q_0$ in $G'$). For every $i \neq j$, all segments inside $C_i$ are identical to those of $\widehat{P}_w$, so $\sigma_{C_i}(Q_0) = \sigma_{C_i}(P_w)$. For $i = j$, $\widehat{Q}_0$ has the exact same external matching $\nu_{\mathrm{out}}$ as $\widehat{P}_w$, and since both $\widehat{Q}_0$ and $\widehat{P}_w$ are single Eulerian circuits, both $\nu_{\mathrm{out}} \circ \mu_{C_j}(Q_0)$ and $\nu_{\mathrm{out}} \circ \mu_{C_j}(P_w)$ are single $d$-cycles on $E_{\mathrm{in}}(C_j)$ (each of sign $(-1)^{d-1}$). Hence
  $$\sigma_{C_j}(Q_0) = \mathrm{sgn}(\tau_{C_j} \circ \nu_{\mathrm{out}}^{-1}) \cdot (-1)^{d-1} = \sigma_{C_j}(P_w).$$

Fix any vertex $u \in V(D)$. Since $Q_0$ visits $u$, write the string corresponding to $Q_0$ as $w_{Q_0} = \alpha u \beta$ (where $\alpha, \beta \in \Sigma^*$), and let $x, y \in \Sigma^{|D|}$ be the shift words of the cycle $D$ based at $u$, so $x u = u y$. By induction on $k \ge 0$, $x^k u = u y^k$ starts and ends with $u$, and replacing $u$ by $x^k u$ in $\alpha u \beta$ inserts $k$ consecutive copies of the cycle $D$ at $u$ into $Q_0$ (without changing $v_{\mathrm{start}}$, $v_{\mathrm{end}}$, or any $\mu_{C_i}$, since $D \subseteq C_j$). Set
$$w_Q := \alpha x^t u \beta, \qquad w_1 := \alpha x^{t + 2^q} u \beta.$$
Then $G_{K+1}(w_Q) = G' + t D = G = G_{K+1}(w)$, and $\sigma_{C_i}(P_{w_Q}) = \sigma_{C_i}(Q_0) = \sigma_{C_i}(P_w)$ for all $i$. By Corollary 5.2, $\eta(w_Q) = \eta(w)$. Finally, since $\eta(x)^{t + 2^q} = \eta(x)^t$ in $S$, we obtain $\eta(w_1) = \eta(\alpha) \eta(x)^{t + 2^q} \eta(u \beta) = \eta(\alpha) \eta(x)^t \eta(u \beta) = \eta(w_Q) = \eta(w)$, with $m_{w_1} = m_w + 2^q \mathbf{1}_D$ and $\sigma_{C_i}(P_{w_1}) = \sigma_{C_i}(Q_0) = \sigma_{C_i}(P_w)$ for all $i$. $\blacksquare$

### 5.3 Profile-and-Sign Equivalence and Definability in $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma_\Sigma)$

For any string $w \in \Sigma^{\ge K+1}$, define its **finite profile** $\mathcal{P}(w)$ to be the tuple consisting of:
1. $v_{\mathrm{start}}(w) \in \Sigma^K$ and $v_{\mathrm{end}}(w) \in \Sigma^K$;
2. for every $a \in \Sigma^{K+1}$, the threshold count $\min(m_w(a), T) \in \{0, 1, \dots, T\}$;
3. for every $a \in \Sigma^{K+1}$, the residue $m_w(a) \bmod 2^q \in \{0, 1, \dots, 2^q - 1\}$.

Notice that $\mathcal{P}(w)$ takes only finitely many values, and completely determines $V(w)$, $E_{\ge 1}(w)$, $E_{\ge 2}(w)$, $H_{\ge 2}(G_{K+1}(w))$, its connected components $C_1, \dots, C_r$, and for each $C_j$ the boundary edge sets $E_{\mathrm{in}}(C_j)$ and $E_{\mathrm{out}}(C_j)$ (each of multiplicity $1$). Fix for each possible profile $\mathcal{P}$ and each component $C_j$ of $H_{\ge 2}(\mathcal{P})$ a canonical bijection $\tau_{C_j} : E_{\mathrm{out}}(C_j) \xrightarrow{\sim} E_{\mathrm{in}}(C_j)$, and define the **component-sign vector**
$$\vec{\sigma}(w) \;:=\; \bigl(\sigma_{C_1}(P_w), \dots, \sigma_{C_r}(P_w)\bigr) \in \{+1, -1\}^r.$$

**Proposition 5.4 (Profile-and-Sign Determinacy).** *If $w, w' \in \Sigma^{\ge K+1}$ satisfy $\mathcal{P}(w) = \mathcal{P}(w')$ and $\vec{\sigma}(w) = \vec{\sigma}(w')$, then $\eta(w) = \eta(w')$ (and hence $w \in L \iff w' \in L$).*

*Proof.* Let $E_{\ge s} := \{a \in \Sigma^{K+1} : m_w(a) \ge s\} = \{a \in \Sigma^{K+1} : m_{w'}(a) \ge s\}$ for every $s \le T$ (well-defined because $\min(m_w, T) = \min(m_{w'}, T)$).

**Step 1 (Every edge in $E_{\ge T}$ lies on a directed cycle in $E_{\ge t+2}$).** Let $a : u \to v$ belong to $E_{\ge T}$, and let $U \subseteq V(w)$ be the set of vertices reachable from $v$ using only edges in $E_{\ge t+2}$. If $u \notin U$, then $a$ enters $U$ in $G_{K+1}(w) \cup \{e_{\mathrm{ret}}\}$, so total multiplicity entering $U$ is at least $m_w(a) \ge T$; by Eulerian balance, total multiplicity leaving $U$ is at least $T$. Yet by definition of $U$, no edge of $E_{\ge t+2}$ leaves $U$, so each of the at most $M + 1$ edge types in $\Sigma^{K+1} \cup \{\mathrm{RET}\}$ leaving $U$ has multiplicity at most $t + 1$, giving total outgoing multiplicity at most $(M + 1)(t + 1) < T$, a contradiction. Thus $u \in U$, so $a$ lies on a simple directed cycle $D_a$ contained entirely in $E_{\ge t+2}$.

**Step 2 (Common pumping).** Because $m_w(a) \equiv m_{w'}(a) \pmod{2^q}$ for all $a \in \Sigma^{K+1}$ and $m_w(a) = m_{w'}(a)$ whenever $a \notin E_{\ge T}$, we have $m_w - m_{w'} = 2^q \delta$ for an integer circulation $\delta \in \mathbb{Z}^{\Sigma^{K+1}}$ (zero divergence at every vertex, as both $m_w$ and $m_{w'}$ are Eulerian flows from $v_{\mathrm{start}}$ to $v_{\mathrm{end}}$) supported on $E_{\ge T}$. Set $D_{\mathrm{all}} := \sum_{a \in E_{\ge T}} \mathbf{1}_{D_a}$ and $C := \max_a |\delta(a)| \in \mathbb{N}$. Define
$$\gamma' := C \cdot D_{\mathrm{all}}, \qquad \gamma := C \cdot D_{\mathrm{all}} + \delta.$$
Both $\gamma'$ and $\gamma$ are non-negative integer circulations supported inside $E_{\ge t+2}$ (for $a \in E_{\ge T}$, $D_{\mathrm{all}}(a) \ge 1 \implies \gamma(a) \ge C - C = 0$; for $a \notin E_{\ge T}$, $\delta(a) = 0 \implies \gamma(a) \ge 0$), and
$$m_w + 2^q \gamma' \;=\; m_{w'} + 2^q \gamma.$$
Every non-negative integer circulation decomposes as a finite sum of indicator vectors of simple directed cycles inside its support $E_{\ge t+2}$ (by induction on total weight: follow positive-weight edges until a vertex repeats). Applying Lemma 5.3 sequentially along the simple directed cycles of $\gamma'$ starting from $w$ (note that edge multiplicities only increase at each step, staying $\ge t + 2$ on $E_{\ge t+2}$) yields $\widehat{w}$ with $\eta(\widehat{w}) = \eta(w)$, $m_{\widehat{w}} = m_w + 2^q \gamma'$, and $\vec{\sigma}(\widehat{w}) = \vec{\sigma}(w)$. Applying Lemma 5.3 sequentially along the simple directed cycles of $\gamma$ starting from $w'$ yields $\widehat{w}'$ with $\eta(\widehat{w}') = \eta(w')$, $m_{\widehat{w}'} = m_{w'} + 2^q \gamma = m_{\widehat{w}}$, and $\vec{\sigma}(\widehat{w}') = \vec{\sigma}(w') = \vec{\sigma}(w) = \vec{\sigma}(\widehat{w})$. By Corollary 5.2, $\eta(w) = \eta(\widehat{w}) = \eta(\widehat{w}') = \eta(w')$. $\blacksquare$

**Proposition 5.5 (Definability in $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma_\Sigma)$).** *Every language $L \subseteq \Sigma^+$ with $S(L) \in \mathbf{L(Com \cap \overline{G_2})}$ is definable by a sentence of $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma_\Sigma)$.*

*Proof.* Partition $L = L_{\le K} \cup L_{\ge K+1}$ into words of length $\le K$ and words of length $\ge K + 1$.
1. **Short words ($|w| \le K$):** $L_{\le K}$ is finite, and each singleton $\{a_1 \cdots a_\ell\}$ ($\ell \ge 1$) is definable in $\mathrm{FO}(\sigma_\Sigma)$ by
   $$\exists x_1 \cdots \exists x_\ell \Bigl(\bigwedge_{i=1}^{\ell-1} E(x_i, x_{i+1}) \wedge \bigwedge_{i=1}^\ell P_{a_i}(x_i) \wedge \forall y\, \bigvee_{i=1}^\ell (y = x_i)\Bigr).$$
2. **Long words ($|w| \ge K + 1$):** By Proposition 5.4, $L_{\ge K+1}$ is a finite union of equivalence classes of pairs $(\mathcal{P}, \vec{\sigma})$. It suffices to express, for each fixed realizable profile $\mathcal{P}$ and sign vector $\vec{\sigma} = (\epsilon_1, \dots, \epsilon_r) \in \{+1, -1\}^r$, the predicate "$|w| \ge K + 1 \wedge \mathcal{P}(w) = \mathcal{P} \wedge \vec{\sigma}(w) = \vec{\sigma}$" in $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma_\Sigma)$.
   - For any factor $u = c_1 \cdots c_s \in \Sigma^s$ ($s \in \{K, K+1\}$), the $\mathrm{FO}(\sigma_\Sigma)$-formula
     $$\mathrm{fac}_u(x) \;:=\; \exists x_1 \cdots \exists x_s \Bigl(x_1 = x \wedge \bigwedge_{i=1}^{s-1} E(x_i, x_{i+1}) \wedge \bigwedge_{i=1}^s P_{c_i}(x_i)\Bigr)$$
     holds at position $i$ of $\mathcal{S}_w$ iff $i + s - 1 \le |w|$ and $w[i..i+s-1] = u$.
   - The unique first position $1$ is defined by $\mathrm{first}(x) := \neg \exists y\, E(y, x)$; the unique last position $n$ is defined by $\mathrm{last}(x) := \neg \exists y\, E(x, y)$; and the unique position $n - K + 1$ (distinct from $1$ whenever $n \ge K + 1$) is defined by $\mathrm{end}_K(x) := \exists x_1 \cdots \exists x_K\, (x_1 = x \wedge \bigwedge_{i=1}^{K-1} E(x_i, x_{i+1}) \wedge \mathrm{last}(x_K))$.
   - Hence $|w| \ge K + 1$, $v_{\mathrm{start}}(w) = v_0$, $v_{\mathrm{end}}(w) = v_1$, and $\min(m_w(a), T) = c_a$ are all directly definable in $\mathrm{FO}(\sigma_\Sigma)$, while $m_w(a) \equiv r_a \pmod{2^q}$ is defined by $\exists^{r_a \bmod 2^q} x\, \mathrm{fac}_a(x)$. Let $\psi_{\mathcal{P}}$ be their conjunction.
   - For each connected component $C_j$ of $H_{\ge 2}(\mathcal{P})$ with $E_{\mathrm{in}}(C_j) \neq \emptyset$ (when $E_{\mathrm{in}}(C_j) = \emptyset$, $\sigma_{C_j} \equiv +1$ identically), define two $\mathrm{FO}(\sigma_\Sigma)$-formulas representing the vertex set $D_j(w) := \{i \in \{1, \dots, n - K + 1\} : w[i..i+K-1] \in C_j\}$ and edge relation $\Gamma_{C_j}(w)$:
     $$\varphi_{\mathrm{dom}, j}(x) \;:=\; \bigvee_{u \in C_j} \mathrm{fac}_u(x),$$
     and $\varphi_{\mathrm{edge}, j}(x, y)$ is the disjunction of:
     - $E(x, y) \wedge \varphi_{\mathrm{dom}, j}(x) \wedge \varphi_{\mathrm{dom}, j}(y)$ (real edges staying inside $C_j$);
     - $\mathrm{end}_K(x) \wedge \mathrm{first}(y)$ if $v_{\mathrm{start}}, v_{\mathrm{end}} \in C_j$ (when $e_{\mathrm{ret}}$ is internal to $C_j$);
     - for every exit edge $a \in E_{\mathrm{out}}(C_j)$ with matched entry edge $b := \tau_{C_j}(a) \in E_{\mathrm{in}}(C_j)$, the formula $\alpha_a(x) \wedge \beta_b(y)$, where:
       - $\alpha_a(x) := \mathrm{fac}_a(x)$ if $a \in \Sigma^{K+1}$, and $\alpha_{\mathrm{RET}}(x) := \mathrm{end}_K(x)$ if $a = \mathrm{RET}$;
       - $\beta_b(y) := \exists z\, (\mathrm{fac}_b(z) \wedge E(z, y))$ if $b \in \Sigma^{K+1}$, and $\beta_{\mathrm{RET}}(y) := \mathrm{first}(y)$ if $b = \mathrm{RET}$.

     Under $\psi_{\mathcal{P}}$, every $a \in E_{\mathrm{out}}(C_j)$ and every $b \in E_{\mathrm{in}}(C_j)$ has multiplicity $1$ in $\widehat{G}_{K+1}(w)$, so each $\alpha_a$ and $\beta_b$ picks out a unique position in $D_j(w)$ (distinct for distinct edges, since $1 \neq n - K + 1$ for $n \ge K + 1$). Along the cyclic path $1 \to 2 \to \dots \to (n - K + 1) \to 1$, the maximal contiguous intervals inside $D_j(w)$ start at the unique entry positions $p_{\mathrm{in}}(b)$ ($b \in E_{\mathrm{in}}(C_j)$), step along internal edges inside $D_j(w)$, end at the unique exit positions $p_{\mathrm{out}}(\mu_{C_j}(P_w)(b))$, and jump via $\alpha_a \wedge \beta_{\tau_{C_j}(a)}$ to $p_{\mathrm{in}}(\tau_{C_j}(\mu_{C_j}(P_w)(b)))$ (including intervals of length $1$ where $p_{\mathrm{in}}(b) = p_{\mathrm{out}}(a)$). Thus $(D_j(w), \Gamma_{C_j}(w))$ is a disjoint union of directed cycles whose cycle count equals $c(\tau_{C_j} \circ \mu_{C_j}(P_w))$.

     Hence $\mathrm{EC}_{x, y}(\varphi_{\mathrm{dom}, j}, \varphi_{\mathrm{edge}, j})$ holds iff $|D_j(w)| - c(\tau_{C_j} \circ \mu_{C_j}(P_w)) \equiv 0 \pmod 2$. Combining with $\exists^{0 \bmod 2} x\, \varphi_{\mathrm{dom}, j}(x)$ (which tests $|D_j(w)| \equiv 0 \pmod 2$), the biconditional
     $$\Phi_{C_j}^{\mathrm{even}} \;:=\; \Bigl(\mathrm{EC}_{x, y}(\varphi_{\mathrm{dom}, j}, \varphi_{\mathrm{edge}, j}) \;\leftrightarrow\; \exists^{0 \bmod 2} x\, \varphi_{\mathrm{dom}, j}(x)\Bigr)$$
     holds iff $c(\tau_{C_j} \circ \mu_{C_j}(P_w)) \equiv 0 \pmod 2$, which determines $\sigma_{C_j}(P_w) = (-1)^{|E_{\mathrm{in}}(C_j)| - c(\tau_{C_j} \circ \mu_{C_j}(P_w))}$! Taking the finite disjunction over all accepting pairs $(\mathcal{P}, \vec{\sigma})$ (together with the short-word disjunction for $L_{\le K}$) yields a sentence of $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma_\Sigma)$ defining $L$. $\blacksquare$

Combining Propositions 2.1, 3.1, 3.2, and 5.5 completes the proof of **Theorem 1.1**. $\blacksquare$

---

## 6. Concrete Separations and Corollaries

Theorem 1.1 immediately classifies every natural test language in the strict hierarchy
$$\mathrm{FO+MOD}_2(\sigma_\Sigma) \;\subsetneq\; \mathrm{FO+MOD}_{2^*}(\sigma_\Sigma) \;\subsetneq\; \mathord{<}\text{-inv-FO+MOD}_2(\sigma_\Sigma) \;\subsetneq\; \mathrm{FO+MOD}_2(<_{\mathrm{str}}):$$

1. **In $\mathord{<}\text{-inv-FO+MOD}_2(\sigma_\Sigma) \setminus \mathrm{FO+MOD}_q(\sigma_\Sigma)$ ($\forall q$):**
   - $L_{\mathrm{left}} = 1^+ 2 0^+ 1^+ 0^+$ and $L_{\mathrm{HS}} = L_{\mathrm{even}} \cup L_{\mathrm{odd}}$ (Harwath–Schweikardt Prop. 4.3/4.4): $S(L) \in \mathbf{L(Com \cap \overline{G_2})}$, violating the Beauquier–Pin $2$-swap identity $e u f y e v f = e v f y e u f$.
   - The $3$-block parity language $L^* = \{1^+ x 0^+ a 1^+ y 0^+ b 1^+ z 0^+ : (x,y,z) \text{ even}\} \cup \{1^+ x 0^+ b 1^+ y 0^+ a 1^+ z 0^+ : (x,y,z) \text{ odd}\}$ (with $\{x, y, z\} = \{2, 3, \varepsilon\}$): $S(L^*) \in \mathbf{L(Com \cap \overline{G_2})} \setminus \mathbf{LTT}$.
   - $L_{\mathrm{even\text{-}mod4}} = \{w \in L_{\mathrm{left}} : |w|_1 \equiv 0 \pmod 4\} \cup \{w \in L_{\mathrm{right}} : |w|_1 \equiv 2 \pmod 4\}$: non-aperiodic, non-Hanf-local language in $\mathbf{L(Com \cap \overline{G_2})}$.
2. **In $\mathrm{FO+MOD}_2(<_{\mathrm{str}}) \setminus \mathord{<}\text{-inv-FO+MOD}_2(\sigma_\Sigma)$ (violating $\mathbf{LCom}$):**
   - $L_{AB} = 1^* A 1^* B 1^*$ ($e = [1]$ has $e A e B e \neq e B e A e$).
   - $L_3 = 1^+ 2 0^+ 1^+ 0^+ 1^+ 0^+$ ($e = [1]$ has $e (20) e (10) e \neq e (10) e (20) e$).
   - $L_{\mathrm{cyc}} = (1^+ 2 0^+ 1^+ 3 0^+ 1^+ 0^+) \cup (1^+ 0^+ 1^+ 2 0^+ 1^+ 3 0^+) \cup (1^+ 3 0^+ 1^+ 0^+ 1^+ 2 0^+)$ ($e = [1]$ has $e (20) e (30) e \neq e (30) e (20) e$).
   - $L_{\mathrm{parity1}} = \{1^a 2 0^b 1^c 0^d : a \text{ even}\}$ ($e = [11]$ has $e (1) e (20) e \neq e (20) e (1) e$).
   - The word problem of the dihedral $2$-group $D_4$ ($e = 1_{D_4}$ has non-abelian $e D_4 e = D_4$).
3. **Outside $\mathrm{FO+MOD}_2(<_{\mathrm{str}})$ (violating $\overline{\mathbf{G}_2}$):**
   - $L_{\mathrm{mod3}} = \{w \in \{0, 1\}^+ : |w|_1 \equiv 0 \pmod 3\}$ ($S(L_{\mathrm{mod3}}) \cong \mathbb{Z}/3\mathbb{Z} \notin \overline{\mathbf{G}_2}$, though $S(L_{\mathrm{mod3}}) \in \mathbf{LCom}$).

---

## 7. Exact Verification

All key algebraic, graph-theoretic, and logical claims of Theorem 1.1 are independently checked by the pure-integer, zero-float, AST-audited stdlib-only verifier `notes/attack-4-verify.py`:
- Command: `.venv/bin/python -B -W error -u targets/harwath-schweikardt-lmcs2016-order-inv-fo-mod2-strings/notes/attack-4-verify.py`
- Scope: AST self-audit (`imports=['ast', 'sys']`, zero floats/div/mod/pow/shifts/bitwise ops); exact syntactic semigroup classification and Remark 3.3 verification across all 11 benchmark languages; exhaustive verification of Theorems 4.2 and 4.4 and Lemma 4.3 across 16 diverse Eulerian multigraphs (including `Adv A`–`Adv M`, $K_3$, $K_4-e$, 5-vertex graphs, cut-vertices, and self-loops); verification of all 4 self-loop contraction subcases of Claim 1 and $\mathcal{S}(G' + D) = \mathcal{S}(G')$; exact evaluation and order-invariance testing of Lucas $\theta_{2^j}$ and Niemistö $\mathrm{EC}$ + de Bruijn $\Gamma_{C_j}$ on concrete strings and non-string graphs; and exact rooted-neighborhood verification of the Proposition 3.2 structure $\mathcal{A}_m$ for $L_{AB}$ and $L_{\mathrm{cyc}}$.
