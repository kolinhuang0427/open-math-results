# Undecidability of Finite Satisfiability for $\mathsf{C}^2(*, 1, \{<_1, <_2\})$

**Target:** `charatonik-witkowski-lmcs2016-c2-two-orders-gen-sat` (Witold Charatonik and Piotr Witkowski, *Two-Variable Logic with Counting and a Linear Order*, *Logical Methods in Computer Science* **12**(2:8), 2016, pp. 1–31, §7 p. 29; `doi:10.2168/LMCS-12(2:8)2016`; `arXiv:1604.06038`).

**Result:** **Settles one of the two explicitly named unsolved finite-satisfiability cases in §7 (p. 29):**

1. **Theorem 1 (Undecidability of $\mathsf{C}^2(*, 1, \{<_1, <_2\})$):** The finite satisfiability problem for $\mathsf{C}^2(*, 1, \{<_1, <_2\})$ (arbitrary unary predicates, **a single** uninterpreted directed binary predicate $s$, and two distinguished strict linear orders $<_1, <_2$) is **undecidable**. This sharpens Corollary 3.3 of *LMCS* **12**(2:8) from $\#b = 2$ to $\#b = 1$, and already holds for the subfragment whose only counting quantifier is $\exists^{\le 1}$ (via $\exists^{=1} v\,\chi \equiv (\exists v\,\chi) \land (\exists^{\le 1} v\,\chi)$).
2. **Proposition 2 (General packing lemma & $\mathsf{C}^2(*, 0, \{<_1, +1_1, <_2, +1_2\})$ reduction):** The exact same linear-time translation packs *any* pair of subrelations $(R_1, R_2)$ with $R_1 \subseteq {<}_1$ and $R_2 \subseteq {<}_2$ into a single uninterpreted binary predicate $s$ via an explicit bijection (ignoring diagonal pairs $(a, a) \in s$). Consequently, finite satisfiability of $\mathsf{C}^2(*, 0, \{<_1, +1_1, <_2, +1_2\})$ (with arbitrary counting bounds) also reduces in linear time to finite satisfiability of $\mathsf{C}^2(*, 1, \{<_1, <_2\})$.

> **Scope note (L15 disclosure):** Section 7 (p. 29) of *LMCS* **12**(2:8) mentions three open directions: finite satisfiability of $\mathsf{C}^2(*, 1, \{<_1, <_2\})$, finite satisfiability of $\mathsf{C}^2(*, 0, \{<_1, <_2\})$, and general satisfiability (over possibly infinite structures) of $\mathsf{C}^2$ with linear orders. This proof **completely resolves $\mathsf{C}^2(*, 1, \{<_1, <_2\})$** (for arbitrary directed binary predicate $s$, matching §2 p. 3 and §5 p. 9 of the source paper; note $s$ may also be taken irreflexive, though **not** symmetric — Proposition 2 uses $s(u, v)$ and $s(v, u)$ independently). We do **not** claim any resolution of $\mathsf{C}^2(*, 0, \{<_1, <_2\})$ (zero extra binary predicates), symmetric-only $s$, or general satisfiability over infinite structures (where Lemma 3.1 does not exclude interleaved $\mathbb{Z}$-chains).

---

## 1. Key Idea: Packing Two Suborder Relations into One Directed Binary Predicate

For any distinct elements $u, v$ ordered with $u <_1 v$, a single general binary predicate $s$ carries **two independent bits** on the unordered pair $\{u, v\}$: the $<_1$-forward bit $s(u, v)$ and the $<_1$-backward bit $s(v, u)$. We assign the $<_1$-forward bit to encode $+1_1$, and the $<_1$-backward bit to encode $+1_2$ (oriented according to $<_2$):

$$\sigma_1(x, y) \;:=\; (x <_1 y) \land s(x, y),$$
$$\sigma_2(x, y) \;:=\; (x <_2 y) \land \bigl((x <_1 y \land s(y, x)) \lor (y <_1 x \land s(x, y))\bigr).$$

Observe that $\sigma_1(x, y)$ and $\sigma_2(x, y)$ are quantifier-free formulas using only the variables $\{x, y\}$ and the binary predicates $\{<_1, <_2, s\}$. *(If a formulation uses non-strict linear orders $\le_1, \le_2$, replace $u <_i v$ by $(u \le_i v) \land (u \neq v)$.)*

---

## 2. Proof of Theorem 1 and Proposition 2

We follow the exact notation and conventions of *LMCS* **12**(2:8), §2 (p. 3): structures are finite and nonempty, $<_1, <_2$ are strict linear orders (irreflexive, transitive, total on distinct elements), $+1_i$ denotes the immediate successor relation of $<_i$, and $\mathsf{C}^2(\#u, \#b, I)$ allows $\#u$ unary predicates, $\#b$ uninterpreted (general directed) binary predicates, and distinguished predicates $I$. (Without loss of generality, formulas use only the two variables $x, y$.)

### Lemma 1 (Exact Bijection Between $s$ and Suborder Pairs $(R_1, R_2)$)

Let $M$ be any finite nonempty set equipped with two strict linear orders $<_1^M$ and $<_2^M$. Let
$$\mathcal{S}_{\mathrm{irr}}(M) := \{s \subseteq M^2 : \forall a \in M,\, (a, a) \notin s\}, \qquad \mathcal{P}(M, <_1^M, <_2^M) := \{(R_1, R_2) : R_1 \subseteq {<}_1^M,\; R_2 \subseteq {<}_2^M\}.$$
For any $s \subseteq M^2$ (not necessarily irreflexive), write $\sigma_i^s := \{(a, b) \in M^2 : (M, <_1^M, <_2^M, s) \models \sigma_i(a, b)\}$ for $i \in \{1, 2\}$. Define $\Phi(s) := (\sigma_1^s, \sigma_2^s)$ and
$$\Psi(R_1, R_2) := \bigl\{(a, b) \in M^2 : \bigl(a <_1^M b \land (a, b) \in R_1\bigr) \;\lor\; \bigl(b <_1^M a \land ((a, b) \in R_2 \lor (b, a) \in R_2)\bigr)\bigr\}.$$
Then:
1. For every $s \subseteq M^2$, $\sigma_1^s \subseteq {<}_1^M$, $\sigma_2^s \subseteq {<}_2^M$, and $\sigma_i^s = \sigma_i^{s \setminus \mathrm{id}_M}$ (diagonal pairs $(a, a) \in s$ have no effect on $\sigma_1$ or $\sigma_2$).
2. $\Phi : \mathcal{S}_{\mathrm{irr}}(M) \to \mathcal{P}(M, <_1^M, <_2^M)$ and $\Psi : \mathcal{P}(M, <_1^M, <_2^M) \to \mathcal{S}_{\mathrm{irr}}(M)$ are mutual inverses.

**Proof.**
1. By definition of $\sigma_i$, $(a, b) \in \sigma_i^s$ implies $a <_i^M b$. Since $<_1^M, <_2^M$ are irreflexive, $(a, a) \notin \sigma_i^s$. For $a \neq b$, neither $\sigma_1(a, b)$ nor $\sigma_2(a, b)$ queries a diagonal atom $s(a, a)$ or $s(b, b)$.
2. Clearly $\Phi(s) \in \mathcal{P}(M, <_1^M, <_2^M)$ by (1), and $\Psi(R_1, R_2) \in \mathcal{S}_{\mathrm{irr}}(M)$ by irreflexivity of $<_1^M$.
   - **Check $\Phi(\Psi(R_1, R_2)) = (R_1, R_2)$:** Set $s := \Psi(R_1, R_2)$ and fix any $(a, b) \in M^2$.
     - *First component:* If $\neg(a <_1^M b)$, then $(a, b) \notin \sigma_1^s$ and $(a, b) \notin R_1$ (as $R_1 \subseteq {<}_1^M$). If $a <_1^M b$, then $\neg(b <_1^M a)$ by asymmetry of $<_1^M$, so $(a, b) \in \sigma_1^s \iff (a, b) \in s \iff (a, b) \in R_1$.
     - *Second component:* If $\neg(a <_2^M b)$, then $(a, b) \notin \sigma_2^s$ and $(a, b) \notin R_2$ (as $R_2 \subseteq {<}_2^M$). Assume now $a <_2^M b$. Then $a \neq b$, and by asymmetry of $<_2^M$ and $R_2 \subseteq {<}_2^M$ we have $(b, a) \notin R_2$. By trichotomy and asymmetry of $<_1^M$, exactly one of $a <_1^M b$ or $b <_1^M a$ holds:
       - If $a <_1^M b$: $\sigma_2(a, b)$ evaluates to $(b, a) \in s$. In the definition of $\Psi$ applied to the pair $(b, a)$, the condition $a <_1^M b$ triggers the second disjunct (and $\neg(b <_1^M a)$ disables the first), giving $(b, a) \in s \iff ((b, a) \in R_2 \lor (a, b) \in R_2) \iff (a, b) \in R_2$.
       - If $b <_1^M a$: $\sigma_2(a, b)$ evaluates to $(a, b) \in s$. In the definition of $\Psi$ applied to $(a, b)$, $b <_1^M a$ triggers the second disjunct (and $\neg(a <_1^M b)$ disables the first), giving $(a, b) \in s \iff ((a, b) \in R_2 \lor (b, a) \in R_2) \iff (a, b) \in R_2$.
   - **Check $\Psi(\Phi(s)) = s$ for $s \in \mathcal{S}_{\mathrm{irr}}(M)$:** Set $(R_1, R_2) := \Phi(s)$ and fix $(a, b) \in M^2$.
     - If $a = b$: neither side contains $(a, a)$.
     - If $a <_1^M b$: $(a, b) \in \Psi(R_1, R_2) \iff (a, b) \in R_1 = \sigma_1^s \iff (a, b) \in s$.
     - If $b <_1^M a$: $(a, b) \in \Psi(R_1, R_2) \iff ((a, b) \in \sigma_2^s \lor (b, a) \in \sigma_2^s)$. By trichotomy and asymmetry of $<_2^M$, exactly one of $a <_2^M b$ or $b <_2^M a$ holds:
       - If $a <_2^M b$: $(b, a) \notin \sigma_2^s$, and $(a, b) \in \sigma_2^s \iff (b <_1^M a \land (a, b) \in s) \iff (a, b) \in s$.
       - If $b <_2^M a$: $(a, b) \notin \sigma_2^s$, and $(b, a) \in \sigma_2^s \iff (b <_1^M a \land (a, b) \in s) \iff (a, b) \in s$ (substituting $x = b, y = a$ into $(x <_1 y \land s(y, x)) \lor (y <_1 x \land s(x, y))$ selects the first disjunct $b <_1^M a \land s(a, b)$). $\square$

### Lemma 2 (Defining Both Successors $+1_1, +1_2$ with a Single Binary Predicate $s$)

For each $i \in \{1, 2\}$, define the $\mathsf{C}^2(\emptyset, \{s\}, \{<_1, <_2\})$ sentence (modeled on Lemma 3.1, *LMCS* **12**(2:8), p. 3):
$$\phi_{\sigma_i} \;:=\; \forall x \forall y\,\bigl(\sigma_i(x, y) \to x <_i y\bigr) \;\land\; \forall x\,\Bigl(\bigl(\forall y\,(y <_i x \lor y = x)\bigr) \lor \exists^{=1} y\,\sigma_i(x, y)\Bigr) \;\land\; \forall y\,\Bigl(\bigl(\forall x\,(y <_i x \lor y = x)\bigr) \lor \exists^{=1} x\,\sigma_i(x, y)\Bigr).$$
Then for every finite nonempty structure $M' = (M, \Sigma^M, <_1^M, <_2^M, s^M)$ with strict linear orders $<_1^M, <_2^M$:
$$M' \models \phi_{\sigma_1} \land \phi_{\sigma_2} \iff \bigl(\sigma_1^{s^M} = {+1}_1^M \;\land\; \sigma_2^{s^M} = {+1}_2^M\bigr).$$

**Proof.** Fix $i \in \{1, 2\}$ and write $R_i := \sigma_i^{s^M}$. Let $e_{\min}$ and $e_{\max}$ be the unique $<_i^M$-least and $<_i^M$-greatest elements of the finite nonempty order $(M, <_i^M)$.
- $(\Leftarrow)$ If $R_i = {+1}_i^M$, then $R_i \subseteq {<}_i^M$, every $a \in M \setminus \{e_{\max}\}$ has exactly one immediate successor, and every $b \in M \setminus \{e_{\min}\}$ has exactly one immediate predecessor. *(Note: $\forall y\,(y <_i x \lor y = x)$ holds iff $x = e_{\max}$, and $\forall x\,(y <_i x \lor y = x)$ holds iff $y = e_{\min}$. This corrects a minor prose swap of "least"/"greatest" in LMCS 2016 p. 3; the formulas (3.2)–(3.3) themselves are exact.)* Thus $M' \models \phi_{\sigma_i}$.
- $(\Rightarrow)$ Suppose $M' \models \phi_{\sigma_i}$. By the first conjunct (already guaranteed by Lemma 1(1)), $R_i \subseteq {<}_i^M$. In particular, $R_i$ is acyclic (as $<_i^M$ is irreflexive and transitive), $e_{\max}$ has out-degree $0$ in $(M, R_i)$, and $e_{\min}$ has in-degree $0$ in $(M, R_i)$. By the second and third conjuncts, every vertex in $M \setminus \{e_{\max}\}$ has out-degree exactly $1$ and every vertex in $M \setminus \{e_{\min}\}$ has in-degree exactly $1$. Thus $(M, R_i)$ is a finite directed graph in which every vertex has in-degree $\le 1$ and out-degree $\le 1$, with no directed cycles, a unique vertex of in-degree $0$ ($e_{\min}$), and a unique vertex of out-degree $0$ ($e_{\max}$). Every such graph decomposes into vertex-disjoint directed paths from in-degree-$0$ vertices to out-degree-$0$ vertices, so $(M, R_i)$ consists of a single Hamiltonian directed path $e_1 \to e_2 \to \dots \to e_k$ ($k = |M| \ge 1$) with $e_1 = e_{\min}$ and $e_k = e_{\max}$. *(For $k = 1$, $e_{\min} = e_{\max}$ and $R_i = \emptyset = {+1}_i^M$.)* Since $R_i \subseteq {<}_i^M$, we have $e_1 <_i^M e_2 <_i^M \dots <_i^M e_k$, so $e_1, \dots, e_k$ is the unique $<_i^M$-increasing enumeration of $M$, whence $R_i = \{(e_j, e_{j+1}) : 1 \le j < k\} = {+1}_i^M$. $\square$

*(Remark: replacing each $\exists^{=1} v\,\chi$ by $(\exists v\,\chi) \land (\exists^{\le 1} v\,\chi)$ expresses $\phi_{\sigma_1} \land \phi_{\sigma_2}$ using only the counting quantifier $\exists^{\le 1}$.)*

### Linear-Time Reduction (Completing Theorem 1 and Proposition 2)

Let $\psi$ be any sentence of $\mathsf{C}^2(\Sigma, \emptyset, \{<_1, +1_1, <_2, +1_2\})$ (in particular, any sentence of $\mathsf{FO}^2(*, 0, \{<_1, +1_1, <_2, +1_2\})$), where $\Sigma$ consists solely of unary predicates and $s \notin \Sigma$ is a fresh binary predicate. Define $\tau(\psi)$ by replacing every atomic occurrence of $+1_i(u, v)$ ($i \in \{1, 2\}$, $u, v \in \{x, y\}$) with $\bot$ (abbreviating $\neg(u = u)$) when $u = v$, and with $\sigma_i(u, v)$ when $u \neq v$; leave all other atoms, Boolean connectives, and quantifiers (including any counting quantifiers $\exists^{\bowtie k}$) unchanged. Set:
$$\widehat{\psi} \;:=\; \tau(\psi) \;\land\; \phi_{\sigma_1} \;\land\; \phi_{\sigma_2}.$$

- **Syntax and complexity:** Because each $\sigma_i(u, v)$ is quantifier-free and mentions only $\{u, v\} \subseteq \{x, y\}$ and $\{<_1, <_2, s\}$, no variable capture occurs (even under shadowed re-quantifications of $x$ or $y$), $\widehat{\psi} \in \mathsf{C}^2(\Sigma, \{s\}, \{<_1, <_2\}) \subseteq \mathsf{C}^2(*, 1, \{<_1, <_2\})$, and $|\widehat{\psi}| = O(|\psi|)$ is computable in deterministic linear time. If $\psi \in \mathsf{FO}^2(*, 0, \{<_1, +1_1, <_2, +1_2\})$, then $\widehat{\psi}$ uses only the counting quantifier $\exists^{\le 1}$ (via $\exists^{=1} \equiv \exists \land \exists^{\le 1}$).
- **Semantic equivalence on matching models:** By immediate structural induction on subformulas $\chi$ of $\psi$, for every finite nonempty structure $M' = (M, \Sigma^M, <_1^M, <_2^M, s^M)$ and every variable assignment $\alpha : \{x, y\} \to M$,
  $$M', \alpha \models \tau(\chi) \iff (M, \Sigma^M, <_1^M, \sigma_1^{s^M}, <_2^M, \sigma_2^{s^M}), \alpha \models \chi.$$
  (For any quantifier $Q v\,\chi_1$, including counting quantifiers $\exists^{\bowtie k} v\,\chi_1$, the domain $M$ is identical and $\alpha[v \mapsto d]$ ranges over the exact same $d \in M$ on both sides; for atomic $+1_i(u, v)$, $\bot$ matches irreflexivity when $u = v$, and $\sigma_i(u, v)$ matches $\sigma_i^{s^M}$ by definition when $u \neq v$.)
- **Equisatisfiability over finite models:**
  - $(\Rightarrow)$ If $M_0 = (M, \Sigma^M, <_1^M, +1_1^M, <_2^M, +1_2^M) \models \psi$ is a finite nonempty model, then $+1_i^M \subseteq {<}_i^M$ for $i \in \{1, 2\}$. Put $s^M := \Psi(+1_1^M, +1_2^M) \in \mathcal{S}_{\mathrm{irr}}(M)$ and $M' := (M, \Sigma^M, <_1^M, <_2^M, s^M)$. By Lemma 1(2), $\sigma_1^{s^M} = {+1}_1^M$ and $\sigma_2^{s^M} = {+1}_2^M$. Hence $M' \models \phi_{\sigma_1} \land \phi_{\sigma_2}$ by Lemma 2, and $M' \models \tau(\psi)$ by structural induction. Thus $M' \models \widehat{\psi}$.
  - $(\Leftarrow)$ If $M' = (M, \Sigma^M, <_1^M, <_2^M, s^M) \models \widehat{\psi}$ is a finite nonempty model, then $M' \models \phi_{\sigma_1} \land \phi_{\sigma_2}$, so Lemma 2 yields $\sigma_1^{s^M} = {+1}_1^M$ and $\sigma_2^{s^M} = {+1}_2^M$. Since $M' \models \tau(\psi)$, structural induction yields $(M, \Sigma^M, <_1^M, +1_1^M, <_2^M, +1_2^M) \models \psi$.

This proves Proposition 2. Since finite satisfiability of $\mathsf{FO}^2(*, 0, \{<_1, +1_1, <_2, +1_2\})$ is undecidable (Amaldev Manuel, *Two Variables and Two Successors*, *MFCS 2010*, LNCS **6281**, pp. 513–524, Theorem 4; cited as `[21]` in *LMCS* **12**(2:8), p. 4, and confirmed as Theorem 4 for unary signatures in Bednarczyk–Kojelis–Szymański, `arXiv:2610.20937v2`, p. 3, Table 1), Theorem 1 follows immediately. $\square$

---

## 3. Mechanized Verification

Command: `.venv/bin/python -B -W error -u targets/charatonik-witkowski-lmcs2016-c2-two-orders-gen-sat/verify_c2_one_binary.py` (exit `0`, pure exact integer stdlib `ast`/`sys` only, zero floats/div/mod/pow/shifts/bitwise/asserts). Verifies:
1. **Exhaustive Lemma 1 bijection check** ($\Phi(\Psi(R_1, R_2)) = (R_1, R_2)$ and $\Psi(\Phi(s)) = s$) across ALL $n!$ order pairs $(<_1, <_2)$ and ALL $2^{n(n-1)}$ irreflexive relations $s$ for $n = 1, 2, 3, 4$ ($1 \times 1 + 2 \times 4 + 6 \times 64 + 24 \times 4096 = 98,697$ pairs checked), plus full diagonal-loop invariance $\sigma_i^s = \sigma_i^{s \setminus \mathrm{id}}$ for all $n = 1, 2$ relations (incl. self-loops).
2. **Exhaustive Lemma 2 evaluation** of $\phi_{\sigma_1} \land \phi_{\sigma_2}$ across ALL $n!$ order pairs and ALL $2^{n(n-1)}$ irreflexive relations $s$ for $n = 1, 2, 3, 4$ (and all $2^{n^2}$ relations incl. self-loops for $n = 1, 2$), confirming exact equivalence with $(\sigma_1^s = +1_1 \land \sigma_2^s = +1_2) \iff s \setminus \mathrm{id} = \Psi(+1_1, +1_2)$.
3. **End-to-end $\tau(\psi)$ semantic equivalence** on a concrete $\mathsf{FO}^2(*, 0, \{<_1, +1_1, <_2, +1_2\})$ sentence $\psi$ exercising $+1_1(x,y), +1_1(y,x), +1_2(x,y), +1_2(y,x), +1_1(x,x), +1_2(y,y)$ and variable shadowing, over all $n = 1, 2, 3$ order pairs and unary labelings.
4. **Non-symmetry witness ($n = 2$, $<_1 = <_2$):** confirms $\Psi(+1_1, \emptyset)$, $\Psi(\emptyset, +1_2)$, and $\Psi(+1_1, +1_2)$ are pairwise distinct directed relations with the exact same symmetric closure, illustrating why directed $s$ is essential in Proposition 2.

*(Gate 1 novelty receipt, `2026-12-29`: `lmcs1640.pdf` SHA-256 `8f256fb155e52ec79c97458f40755767c6a1f06d46bb30acce721115a43a5dd6`; `OCv2 10.2168/LMCS-12(2:8)2016` = `7/7` resolved [incl. `1611.02112`, `TIME 2020.17`, `2404.03377`/`LMCS 21(1:25)2025`, `TOCL 2983622`, `JLC exac002`, `FoSSaCS 2021`]; `OCv2 MFCS 2010` = `6`; `OCv2 SIGLOG18` = `7`; `arXiv:2610.20937v2` [Dec 25, 2026, STACS 2027] covers `FO^2` only, confirms Manuel 2010 Thm. 4 for unary signatures; `NG/IIS/ZN/web` clear; res `CR 429` on direct lookups, `OA/S2` skipped. `TARGET.md` and `verify.py` untouched.)*
