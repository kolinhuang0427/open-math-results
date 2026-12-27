# Complete Undecidability Proof for Boudet's Variable-Permutation Invariance Conjecture (*DMTCS* 4, 2000)

- **Target:** Alexandre Boudet, *"Unification of Higher-order Patterns modulo Simple Syntactic Equational Theories"*, *Discrete Mathematics & Theoretical Computer Science (DMTCS)* Vol. **4** (2000), pp. 11–30, Section 6 (p. 26) & Section 7 (p. 27), `doi:10.46298/dmtcs.270`, `hal:hal-00958942` v1.
- **Verdict:** **`SOLVED` (`PROVED`)** — Boudet's undecidability conjecture is **TRUE**, in its strongest form: for every $n \ge 2$ and every fixed non-identity permutation $\pi \in S_n \setminus \{\mathrm{id}\}$ (in particular, the $2$-variable swap $\pi = (x \; y)$), the problem is undecidable even when restricted to **finite, regular, size-preserving, simple, syntactic (resolvent) equational theories** with **decidable general first-order $E$-unification** (over arbitrary extensions by free function symbols).
- **Target Folder:** `targets/boudet-dmtcs270-permuted-term-undec/`
- **Verification Companion:** `verify.py` (same directory; `881` lines, pure-integer AST-audited, `imports=['ast', 'sys']`, `nodes=7235`, `Add`/`Sub`/`Mult` only, `AugAssign`: none, `UnaryOp`: `Not` [whitelist `USub`/`Not`], zero floats/divisions/mods/powers/shifts/bitwise ops, `open` solely at line 27, `float`/`complex` `Name` refs at line 52 [error message line 53] and string literals at lines 56–57 inside `ast_self_audit()`, exit `0`).

> **Disclaimer:** Self-contained mathematical proof with exact pure-integer finite verification of concrete instances; not externally peer reviewed and not formalized in Lean 4.

---

## 1. Provenance, Exact Problem Formulation, and Novelty

### 1.1 Canonical VoR Verification & Literature Status

The canonical *DMTCS* Vol. **4** (2000) PDF (`https://dmtcs.episciences.org/270/pdf`, `186,869` bytes, `20` pages matching pp. 011–030, SHA-256 `0100ba524b6dd107e25e2ac18f61e234095c09a09a8970c20f159dc84f09ba92`, `hal:hal-00958942` v1) states the open conjecture in Section 6 (*Frozen equations*, p. 26) and Section 7 (*Conclusion*, p. 27):

> *"Actually, we do conjecture that it is not decidable in general, given a theory $E$ with decidable first-order unification, whether an equation of the form $\lambda \overline{x}. F(\overline{x}) = \lambda \overline{x}. F(\overline{x^\pi})$, where $\overline{x^\pi}$ is a permutation of $\overline{x}$, has a non-trivial $E$-solution, that is a solution which is not a solution modulo the empty theory."* (p. 26)
>
> *"Does there exist a first-order term with $n$ variables which is invariant modulo $E$ when some variables are permuted? We believe that this problem is undecidable in general for theories with decidable unification..."* (p. 27)

Targeted novelty checks across 2000–2026 literature (higher-order pattern $E$-unification, syntactic theories, Boudet & Contejean follow-ups) confirm no published resolution of this conjecture.

### 1.2 Exact Definitions (Boudet 2000, §§2.1–2.3, pp. 12–16)

Let $E$ be a finite set of first-order equational axioms $l = r$ over a finite first-order signature $\Sigma_E$.
- **Regular:** $\mathrm{Var}(l) = \mathrm{Var}(r)$ for every $(l = r) \in E$.
- **Size-preserving:** $|l| = |r|$ for every $(l = r) \in E$, where $|t|$ is the number of symbol and variable occurrences in $t$.
- **Simple (Definition 4, p. 15):** There exist no terms $s, u$ with $u$ a strict subterm of $s$ such that $s =_E u$. (Every size-preserving theory is trivially simple and collapse-free.)
- **Syntactic / resolvent presentation (Definition 4, p. 15):** $E$ is a finite presentation such that every $E$-equality proof $s =_E t$ can be performed using the axioms of $E$ with at most one $\Lambda$-step (an axiom application at the root position $\Lambda$).
- **General first-order $E$-unification:** Given an arbitrary finite set of first-order equations $P = \{s_1 \stackrel{?}{=} t_1, \dots, s_m \stackrel{?}{=} t_m\}$ built over $\Sigma_E \cup \Sigma_{\mathrm{free}}$ (where $\Sigma_{\mathrm{free}}$ is an arbitrary signature of additional free function symbols of arbitrary arities disjoint from $\Sigma_E$) and first-order variables, decide whether there exists a first-order substitution $\sigma$ such that $s_i \sigma =_E t_i \sigma$ for all $1 \le i \le m$. *(Note: in Boudet §5 Definition 7, p. 25, higher-order pattern bound variables are interpreted as free function symbols of arbitrary arity, so general $E$-unification is the exact strongest notion of first-order $E$-unification.)*
- **Trivial vs. non-trivial $\pi$-invariant solutions:** Fix $n \ge 2$, distinct variables $\overline{x} = (x_1, \dots, x_n)$, and a non-identity permutation $\pi \in S_n \setminus \{\mathrm{id}\}$. For any first-order term $t$, let $t^\pi$ denote the term obtained by simultaneously substituting $x_i \mapsto x_{\pi(i)}$ for $1 \le i \le n$. By structural induction on $t$, $t = t^\pi$ syntactically iff $\mathrm{Var}(t) \cap \{x_i : \pi(i) \neq i\} = \emptyset$. Thus $t$ is a **non-trivial $E$-solution** iff $t \neq t^\pi$ syntactically and $t =_E t^\pi$.

---

## 2. Main Theorem

**Main Theorem.** *Fix any $n \ge 2$ and any non-identity permutation $\pi \in S_n \setminus \{\mathrm{id}\}$ (for example, $n = 2$ and the swap $\pi = (x \; y)$). There is a computable reduction mapping every deterministic $2$-counter Minsky machine $M$ to a finite equational presentation $E_{M,\pi}$ over a finite signature $\Sigma_{M,\pi}$ such that:*
1. *$E_{M,\pi}$ is **finite, regular, size-preserving, simple, and syntactic** (a $1$-$\Lambda$-step resolvent presentation).*
2. ***General** first-order $E_{M,\pi}$-unification (over arbitrary extensions $\Sigma_{M,\pi} \cup \Sigma_{\mathrm{free}}$ by free function symbols) is **decidable**.*
3. *The following are equivalent:*
   - *(a) $M$ halts at $(q_f, 0, 0)$ starting from $(q_0, 0, 0)$.*
   - *(b) There exists a linear, constant-preserving first-order $\Sigma_{M,\pi}$-term $t(x_1, \dots, x_n)$ containing all $n$ variables $x_1, \dots, x_n$ (and no other variables or free symbols) with $t \neq t^\pi$ and $t =_{E_{M,\pi}} t^\pi$.*
   - *(c) There exists a first-order term $t$ over any extension $\Sigma_{M,\pi} \cup \Sigma_{\mathrm{free}}$ (possibly using arbitrary extra variables and free symbols) with $t \neq t^\pi$ and $t =_{E_{M,\pi}} t^\pi$.*
   - *(d) The higher-order pattern equation $\lambda \overline{x}. F(\overline{x}) =_{\eta\beta E_{M,\pi}} \lambda \overline{x}. F(\overline{x^\pi})$ (with $F : \alpha^n \to \alpha$ over a base type $\alpha$) admits a non-trivial simply-typed higher-order $\eta$-long $\beta$-normal solution $\sigma$.*

*Since the halting problem for deterministic $2$-counter Minsky machines from $(q_0, 0, 0)$ to $(q_f, 0, 0)$ is undecidable (Minsky 1961, 1967), deciding whether $\lambda \overline{x}. F(\overline{x}) = \lambda \overline{x}. F(\overline{x^\pi})$ has a non-trivial $E$-solution is **undecidable** over finite simple syntactic theories $E$ with decidable general first-order $E$-unification.*

---

## 3. Construction of $E_{M,\pi}$

Fix $n \ge 2$ and $\pi \in S_n \setminus \{\mathrm{id}\}$, and let $k = \mathrm{ord}(\pi) \ge 2$ be the multiplicative order of $\pi$ in $S_n$. (For the canonical swap $\pi = (x \; y)$, $n = 2$ and $k = 2$.)

Let $M = (Q, q_0, q_f, \Delta)$ be a deterministic $2$-counter Minsky machine with finite state set $Q$, distinct initial and halting states $q_0 \neq q_f$, and transition set $\Delta$ in which $q_f$ has no outgoing transitions and each $q \in Q \setminus \{q_f\}$ either has a single increment instruction $(q, \mathrm{inc}_i, q')$ ($i \in \{1, 2\}$) or a pair of decrement/zero-test instructions $(q, \mathrm{dec}_i, q_1)$ and $(q, \mathrm{jz}_i, q_2)$ ($i \in \{1, 2\}$). Halting of $M$ at $(q_f, 0, 0)$ from $(q_0, 0, 0)$ is undecidable (any halting machine can clear both counters to $0$ before entering a fresh halting state $q_f \neq q_0$).

### 3.1 Signature $\Sigma_{M,\pi}$

Define the finite first-order signature $\Sigma_{M,\pi}$:
- **Constants (arity $0$):** $0$, $\bot$, and $q$ for each $q \in Q$.
- **Unary symbols (arity $1$):** $s$ (Peano successor) and $\mathrm{init}$.
- **Binary symbols (arity $2$):** $\mathbf{S}_0, \mathbf{S}_1, \dots, \mathbf{S}_{k-1}$ (indexed modulo $k$).
- **Ternary symbol (arity $3$):** $\mathrm{cfg}$ (representing configurations $\mathrm{cfg}(q, u, v)$).
- **$n$-ary symbol (arity $n$):** $\mathrm{perm}_n$ (written $\mathrm{pair}$ when $n = k = 2$).

Abbreviate the initial and halting ground configurations:
$$C_0 := \mathrm{cfg}(q_0, 0, 0), \qquad C_f := \mathrm{cfg}(q_f, 0, 0).$$
For each transition rule $r \in \Delta$, define the configuration pattern pair $(L_r, R_r)$:
- $(q, \mathrm{inc}_1, q')$: $L_r = \mathrm{cfg}(q, X, Y)$, $R_r = \mathrm{cfg}(q', s(X), Y)$;
- $(q, \mathrm{dec}_1, q')$: $L_r = \mathrm{cfg}(q, s(X), Y)$, $R_r = \mathrm{cfg}(q', X, Y)$;
- $(q, \mathrm{jz}_1, q')$: $L_r = \mathrm{cfg}(q, 0, Y)$, $R_r = \mathrm{cfg}(q', 0, Y)$;
- $(q, \mathrm{inc}_2, q')$: $L_r = \mathrm{cfg}(q, X, Y)$, $R_r = \mathrm{cfg}(q', X, s(Y))$;
- $(q, \mathrm{dec}_2, q')$: $L_r = \mathrm{cfg}(q, X, s(Y))$, $R_r = \mathrm{cfg}(q', X, Y)$;
- $(q, \mathrm{jz}_2, q')$: $L_r = \mathrm{cfg}(q, X, 0)$, $R_r = \mathrm{cfg}(q', X, 0)$.

### 3.2 Finite Equational Presentation $E_{M,\pi}$

Let $E_{M,\pi}$ consist of the following four finite families of axioms (with all subscripts on $\mathbf{S}$ taken modulo $k$):

1. **(Top)** For all $0 \le a < b < k$:
   $$\mathrm{init}(\mathbf{S}_a(C_0, U)) \;=\; \mathrm{init}(\mathbf{S}_b(C_0, U)).$$
2. **(Step)** For every transition $r \in \Delta$, all $a, b \in \mathbb{Z}/k\mathbb{Z}$, and all $c \in \{1, \dots, k-1\}$:
   $$\mathbf{S}_a(L_r,\, \mathbf{S}_b(R_r, U)) \;=\; \mathbf{S}_{a+c}(L_r,\, \mathbf{S}_{b-c}(R_r, U)).$$
   *(For $k = 2$, this is just two axioms per transition: $\mathbf{S}_0(L_r, \mathbf{S}_1(R_r, U)) = \mathbf{S}_1(L_r, \mathbf{S}_0(R_r, U))$ and $\mathbf{S}_0(L_r, \mathbf{S}_0(R_r, U)) = \mathbf{S}_1(L_r, \mathbf{S}_1(R_r, U))$.)*
3. **(Bot)** For all $a \in \mathbb{Z}/k\mathbb{Z}$ and all $c \in \{1, \dots, k-1\}$:
   $$\mathbf{S}_a\big(C_f,\, \mathrm{perm}_n(X_1, \dots, X_n)\big) \;=\; \mathbf{S}_{a+c}\big(C_f,\, \mathrm{perm}_n(X_{\pi^c(1)}, \dots, X_{\pi^c(n)})\big).$$
4. **(Escape)** For all $0 \le a < b < k$:
   $$\mathbf{S}_a(X, \bot) \;=\; \mathbf{S}_b(X, \bot).$$

**Intuition.** Think of the index $a \in \mathbb{Z}/k\mathbb{Z}$ of $\mathbf{S}_a$ as a $\mathbb{Z}/k\mathbb{Z}$-charge sitting on each node of a right-nested $\mathbf{S}$-spine. `(Step)` conserves total charge modulo $k$ across any valid transition $L_r \vdash_M R_r$. `(Bot)` couples changing charge by $+c \pmod k$ at the halting configuration $C_f$ with permuting the $n$ arguments of $\mathrm{perm}_n$ by $\pi^c$. `(Top)` absorbs/emits charge freely at the initial configuration $C_0$ directly beneath $\mathrm{init}$. Finally, `(Escape)` freely absorbs/emits charge above the constant $\bot$: it can never interact with a spine ending in $\mathrm{perm}_n$ (so it never creates spurious $\pi$-invariant terms!), yet in **first-order** $E_{M,\pi}$-unification it allows any unconstrained spine-tail variable to collapse to $\bot$, making general first-order unification decidable.

**Lemma 1 (Basic Properties of $E_{M,\pi}$).** *$E_{M,\pi}$ is finite, regular, size-preserving, and simple. For every ground term $t$ over any extension $\Sigma = \Sigma_{M,\pi} \cup \Sigma_{\mathrm{free}}$, its equivalence class $[t]_{E_{M,\pi}}$ is finite and effectively enumerable; in particular, the word problem $=_{E_{M,\pi}}$ is decidable.*

*Proof.* Every axiom in (1)–(4) is visibly finite in count ($|E_{M,\pi}| \le k^2 + k^3 |\Delta|$; for $k = 2$, $|E_{M,\pi}| = 2|\Delta| + 3$), has identical variable sets on both sides (regular), and identical total symbol count $|l| = |r|$ (size-preserving). Hence $s =_{E_{M,\pi}} t \implies |s| = |t|$, so no term can equal a strict subterm ($E_{M,\pi}$ is simple), and every equivalence class $[t]_{E_{M,\pi}}$ consists only of terms of size $|t|$ over the finite set of symbols appearing in $t$ together with $\{\mathbf{S}_0, \dots, \mathbf{S}_{k-1}\}$, which is finite and computable by breadth-first search. $\square$

---

## 4. Exact Spine Equivalence Lemma & Syntacticness

Let $\Sigma = \Sigma_{M,\pi} \cup \Sigma_{\mathrm{free}}$ be any extension of $\Sigma_{M,\pi}$ by free function symbols (and treat any free variables of non-ground terms as distinct fresh free constants in $\Sigma_{\mathrm{free}}$). Let $\mathcal{S} = \{\mathbf{S}_0, \dots, \mathbf{S}_{k-1}\}$.

Every ground term $t \in T(\Sigma)$ with $\mathrm{head}(t) \in \mathcal{S}$ decomposes uniquely as a **maximal spine**:
$$t \;=\; \mathbf{S}_{\alpha_0}\big(A_0,\, \mathbf{S}_{\alpha_1}\big(A_1,\, \dots,\, \mathbf{S}_{\alpha_m}(A_m, B)\dots\big)\big)$$
with $m \ge 0$, $\alpha_i \in \mathbb{Z}/k\mathbb{Z}$, $A_i \in T(\Sigma)$, and $\mathrm{head}(B) \notin \mathcal{S}$.

Define a binary relation $\sim$ on $T(\Sigma)$ by well-founded induction on term size $|t| + |t'|$ (with $t \sim t' \implies |t| = |t'|$):
- **Auxiliary extended transition relation:** For ground terms $u, v$ of size $< N$, write $u \vdash_M^{\mathrm{ext}} v$ (with respect to $\sim$ already defined below size $N$) if there exist a rule $r \in \Delta$ and ground substitution $\theta$ such that $u \sim L_r \theta$ and $v \sim R_r \theta$.
- **Case 1 ($\mathrm{head}(t) \notin \mathcal{S} \cup \{\mathrm{init}\}$):**
  $t = f(u_1, \dots, u_r) \sim t'$ iff $t' = f(v_1, \dots, v_r)$ and $u_i \sim v_i$ for all $1 \le i \le r$.
- **Case 2 ($\mathrm{head}(t), \mathrm{head}(t') \in \mathcal{S}$, or $t = \mathrm{init}(u), t' = \mathrm{init}(u')$ with $\mathrm{head}(u), \mathrm{head}(u') \in \mathcal{S}$):**
  Let the two maximal spines be $(\alpha_0, \dots, \alpha_m;\, A_0, \dots, A_m;\, B)$ and $(\beta_0, \dots, \beta_{m'};\, A'_0, \dots, A'_{m'};\, B')$, and let $\mathrm{top} \in \{\mathrm{true}, \mathrm{false}\}$ hold iff both are wrapped in $\mathrm{init}$ and $A_0 \sim C_0$. Then $t \sim t'$ iff:
  1. $m = m'$ and $A_i \sim A'_i$ for all $0 \le i \le m$.
  2. Partition $\{0, 1, \dots, m\}$ into maximal contiguous **transition blocks** $I_1, \dots, I_b$ such that $i$ and $i+1$ lie in the same block iff $A_i \vdash_M^{\mathrm{ext}} A_{i+1}$.
  3. For every non-last block $I_r$ ($1 \le r < b$), unless $r = 1$ and $\mathrm{top}$ holds:
     $$\sum_{i \in I_r} \alpha_i \;\equiv\; \sum_{i \in I_r} \beta_i \pmod{k}.$$
  4. For the **last block** $I_b$, set $\delta := \big(\sum_{i \in I_b} \beta_i - \sum_{i \in I_b} \alpha_i\big) \bmod k \in \{0, \dots, k-1\}$, and let $\mathrm{last\_top}$ hold iff $b = 1$ and $\mathrm{top}$ holds:
     - **Subcase (i) [$B = \bot$]:** $B' = \bot$ (no constraint on $\delta$).
     - **Subcase (ii) [$B = \mathrm{perm}_n(u_1, \dots, u_n)$ and $A_m \sim C_f$]:** $B' = \mathrm{perm}_n(v_1, \dots, v_n)$ and:
       - if $\mathrm{last\_top}$ holds, there exists $c \in \{0, \dots, k-1\}$ such that $u_{\pi^c(j)} \sim v_j$ for all $1 \le j \le n$;
       - if $\mathrm{last\_top}$ does not hold, $u_{\pi^\delta(j)} \sim v_j$ for all $1 \le j \le n$.
     - **Subcase (iii) [otherwise]:** $B \sim B'$, and if $\mathrm{last\_top}$ does not hold then $\delta = 0$.
- **Case 3 ($t = \mathrm{init}(u)$ with $\mathrm{head}(u) \notin \mathcal{S}$):**
  $t \sim t'$ iff $t' = \mathrm{init}(u')$ and $u \sim u'$.

**Lemma 2 (Exact Spine Equivalence Characterization).** *For all $t, t' \in T(\Sigma)$, $t =_{E_{M,\pi}} t'$ if and only if $t \sim t'$.*

*Proof.*
- **($\Rightarrow$):** By induction on term size, $\sim$ is clearly reflexive, symmetric (using $u_{\pi^\delta(j)} \sim v_j \iff v_{\pi^{-\delta}(j)} \sim u_j$ since $\mathrm{ord}(\pi) = k$), and transitive (using $\pi^{\delta_1} \circ \pi^{\delta_2} = \pi^{(\delta_1 + \delta_2) \bmod k}$). We check that $\sim$ is a congruence:
  - For $f \notin \mathcal{S} \cup \{\mathrm{init}\}$, congruence is immediate from Case 1.
  - For $\mathrm{init}(u)$, if $u \sim u'$ then either $\mathrm{head}(u) \notin \mathcal{S}$ (Case 3) or $\mathrm{head}(u) \in \mathcal{S}$ (Case 2 with $\mathrm{init}$ is strictly coarser than without $\mathrm{init}$).
  - For $\mathbf{S}_a(A, u)$, suppose $A \sim A'$ and $u \sim u'$. If $\mathrm{head}(u) \notin \mathcal{S}$, then $\mathrm{head}(u') = \mathrm{head}(u)$ and $u \sim u'$ gives identical Subcase (i)/(ii)/(iii) with $\delta = 0$ and $\pi^0 = \mathrm{id}$. If $\mathrm{head}(u) \in \mathcal{S}$, prepending $\mathbf{S}_a(A, -)$ and $\mathbf{S}_a(A', -)$ either creates a singleton first block $\{0\}$ with equal charge $a \equiv a \pmod k$ (if $A \not\vdash_M^{\mathrm{ext}} A_1$), or extends the first block $I_1$ by site $0$, adding $a$ to both sums so all block charge differences modulo $k$ are unchanged.
  Finally, every instance of axioms (1)–(4) visibly satisfies $\sim$: `(Top)` has $\mathrm{top} = \mathrm{true}$ so block $I_1$'s sum is unconstrained; `(Step)` has $L_r \theta \vdash_M^{\mathrm{ext}} R_r \theta$ so sites $0, 1$ lie in the same block with equal charge sum $(a + b) \equiv (a + c) + (b - c) \pmod k$; `(Bot)` has $m = 0, A_0 = C_f, \delta = c$, matching Subcase (ii); `(Escape)` has $B = B' = \bot$, matching Subcase (i). Since $=_{E_{M,\pi}}$ is the smallest congruence containing $E_{M,\pi}$, we obtain $t =_{E_{M,\pi}} t' \implies t \sim t'$.

- **($\Leftarrow$) and Theorem 3 ($1$-$\Lambda$-Step Syntacticness).**
  We prove simultaneously by induction on $|t|$ that whenever $t \sim t'$, there exists an $E_{M,\pi}$-equality proof of $t =_{E_{M,\pi}} t'$ using **at most one $\Lambda$-step at the root**!
  - **Cases 1 and 3** (and **Case 2** when $t = \mathrm{init}(u), t' = \mathrm{init}(u')$ and $u \sim u'$ already holds): by the induction hypothesis on the strict subterms, $t =_{E_{M,\pi}} t'$ holds with **zero** $\Lambda$-steps!
  - **Case 2 with $t = \mathrm{init}(u), t' = \mathrm{init}(u')$ and $u \not\sim u'$:**
    Then $\mathrm{top} = \mathrm{true}$, so $A_0 \sim C_0$ (hence $A_0 =_{E_{M,\pi}} C_0$ by IH inside strict subterm position $1.1$, using $0$ $\Lambda$-steps). Let $u$ have root $\mathbf{S}_{\alpha_0}(A_0, w_1)$ and $u'$ have root $\mathbf{S}_{\beta_0}(A'_0, w_2)$.
    Let $c \in \{0, \dots, k-1\}$ be the unique shift such that changing $\alpha_0$ to $\alpha_0' := (\alpha_0 + c) \bmod k$ aligns block $I_1$ with $u'$:
    - if $b \ge 2$, choose $c := (\sum_{I_1} \beta_i - \sum_{I_1} \alpha_i) \bmod k$;
    - if $b = 1$ and Subcase (ii) holds with permutation shift $c_0 \in \{0, \dots, k-1\}$ ($u_{\pi^{c_0}(j)} \sim v_j$), choose $c := (\sum_{I_1} \beta_i - \sum_{I_1} \alpha_i - c_0) \bmod k$;
    - if $b = 1$ and Subcase (i) or (iii) holds, choose $c := (\sum_{I_1} \beta_i - \sum_{I_1} \alpha_i) \bmod k$.
    Notice that since $u \not\sim u'$, we must have $c \neq 0$. Rewrite $A_0 =_{E_{M,\pi}} C_0$ strictly below the root ($0$ $\Lambda$-steps), apply **one single $\Lambda$-step** of `(Top)` to change $\mathrm{init}(\mathbf{S}_{\alpha_0}(C_0, w_1))$ to $\mathrm{init}(\mathbf{S}_{\alpha_0'}(C_0, w_1))$, and rewrite $C_0 =_{E_{M,\pi}} A_0$ below the root. Let $\tilde{u} = \mathbf{S}_{\alpha_0'}(A_0, w_1)$. By choice of $c$, $\tilde{u} \sim u'$ now holds (without needing $\mathrm{init}$!), so by the induction hypothesis on the strict subterm $|\tilde{u}| < |t|$, $\tilde{u} =_{E_{M,\pi}} u'$ holds below the root ($0$ $\Lambda$-steps). Total $\Lambda$-steps: **exactly $1$**!
  - **Case 2 with $\mathrm{head}(t) = \mathbf{S}_{\alpha_0}$ and $\mathrm{head}(t') = \mathbf{S}_{\beta_0}$ (no $\mathrm{init}$):**
    Write $t = \mathbf{S}_{\alpha_0}(A_0, w_1)$ and $t' = \mathbf{S}_{\beta_0}(A'_0, w_2)$. By IH on strict subterms, $A_0 =_{E_{M,\pi}} A'_0$ with $0$ $\Lambda$-steps.
    - **Subcase $\alpha_0 = \beta_0$:** Deleting site $0$ from block $I_1$ subtracts the same value $\alpha_0 = \beta_0$ from both $\sum_{I_1} \alpha_i$ and $\sum_{I_1} \beta_i$, leaving every block charge difference modulo $k$ unchanged! Hence $w_1 \sim w_2$ (whether $m = 0$ or $m \ge 1$, and in all subcases (i), (ii), (iii): when $m = 0$ in Subcase (ii), $\delta = \beta_0 - \alpha_0 = 0$, so $u_j \sim v_j$, giving $w_1 \sim w_2$). By IH on $|w_1| < |t|$, $w_1 =_{E_{M,\pi}} w_2$ below the root. Total $\Lambda$-steps: **$0$**!
    - **Subcase $\alpha_0 \neq \beta_0$:** Set $c := (\beta_0 - \alpha_0) \bmod k \in \{1, \dots, k-1\}$. Look at block $I_1$:
      - If $m = 0$: since $\delta = c \neq 0$, Subcase (iii) is impossible, so either $B = \bot = B'$ (apply **one $\Lambda$-step** of `(Escape)` from $\mathbf{S}_{\alpha_0}$ to $\mathbf{S}_{\beta_0}$), or $B = \mathrm{perm}_n(\overline{u}), B' = \mathrm{perm}_n(\overline{v})$ and $A_0 \sim C_f$ (rewrite $A_0 =_{E_{M,\pi}} C_f$ below the root, apply **one $\Lambda$-step** of `(Bot)` with shift $c$, then rewrite $C_f =_{E_{M,\pi}} A'_0$ and $u_{\pi^c(j)} =_{E_{M,\pi}} v_j$ below the root by IH). Total $\Lambda$-steps: **$1$**!
      - If $m \ge 1$: could site $0$ be its own singleton block $I_1 = \{0\}$? No, because then $\alpha_0 \equiv \beta_0 \pmod k$, contradicting $\alpha_0 \neq \beta_0$! Hence $A_0 \vdash_M^{\mathrm{ext}} A_1$ via some rule $r \in \Delta$ and substitution $\theta$ ($A_0 \sim L_r\theta$, $A_1 \sim R_r\theta$), and $w_1 = \mathbf{S}_{\alpha_1}(A_1, u_1)$. Rewrite $A_0 =_{E_{M,\pi}} L_r\theta$ and $A_1 =_{E_{M,\pi}} R_r\theta$ below the root by IH ($0$ $\Lambda$-steps), apply **one single $\Lambda$-step** of `(Step)` with shift $c$ to turn $\mathbf{S}_{\alpha_0}(L_r\theta, \mathbf{S}_{\alpha_1}(R_r\theta, u_1))$ into $\mathbf{S}_{\beta_0}(L_r\theta, \mathbf{S}_{\alpha_1 - c}(R_r\theta, u_1))$, and rewrite $L_r\theta =_{E_{M,\pi}} A'_0$ and $R_r\theta =_{E_{M,\pi}} A_1$ below the root. Set $\tilde{w}_1 := \mathbf{S}_{\alpha_1 - c}(A_1, u_1)$. Comparing $\tilde{w}_1$ with $w_2$: on $I_1 \setminus \{0\}$, the charge sum of $\tilde{w}_1$ is $(\sum_{I_1} \alpha_i - \alpha_0 - c) \equiv (\sum_{I_1} \alpha_i - \beta_0) \pmod k$, so the difference $(\sum_{I_1 \setminus \{0\}} \beta_i - \sum_{I_1 \setminus \{0\}} \tilde{\alpha}_i) \equiv (\sum_{I_1} \beta_i - \sum_{I_1} \alpha_i) \pmod k$ matches every condition of $\tilde{w}_1 \sim w_2$! By IH on $|\tilde{w}_1| < |t|$, $\tilde{w}_1 =_{E_{M,\pi}} w_2$ below the root ($0$ $\Lambda$-steps). Total $\Lambda$-steps: **exactly $1$**! $\square$

**Theorem 3 (Syntacticness).** *$E_{M,\pi}$ is a resolvent presentation, hence a simple syntactic equational theory in the exact sense of Boudet (2000), Definition 4.*

*Proof.* Immediate from the proof of Lemma 2($\Leftarrow$), treating any variables in non-ground terms $s, t$ as distinct fresh free constants in $\Sigma_{\mathrm{free}}$. $\square$

---

## 5. Soundness and Completeness of the Reduction $M \mapsto E_{M,\pi}$

**Theorem 4 (Bidirectional Correctness for All Term Universes).** *Conditions (a), (b), (c), and (d) of the Main Theorem are equivalent.*

*Proof.*
- **(a) $\implies$ (b):** Suppose $M$ halts via $C_0 \vdash_M C_1 \vdash_M \dots \vdash_M C_T = C_f$ ($T \ge 1$ since $q_0 \neq q_f$). Define:
  $$t(x_1, \dots, x_n) \;:=\; \mathrm{init}\Big(\mathbf{S}_0\big(C_0,\; \mathbf{S}_0\big(C_1,\; \dots,\; \mathbf{S}_0\big(C_T,\; \mathrm{perm}_n(x_1, \dots, x_n)\big)\dots\big)\big)\Big).$$
  Then $t$ is a linear $\Sigma_{M,\pi}$-term containing every variable $x_1, \dots, x_n$ exactly once, and since $\pi \neq \mathrm{id}$, $t \neq t^\pi$ syntactically. Moreover, $t \sim t^\pi$ by Lemma 2 (Case 2 with $\mathrm{top} = \mathrm{true}$, $b = 1$, Subcase (ii) with shift $c = 1$), so $t =_{E_{M,\pi}} t^\pi$. (Concretely: apply `(Bot)` with $c = 1$ at depth $T+1$, bubble charge $+1 \pmod k$ up $T$ times via `(Step)`, and absorb at the root via `(Top)`.)
- **(b) $\implies$ (c) $\implies$ (d):** Immediate (every first-order term $t$ gives the higher-order substitution $\sigma = \{F \mapsto \lambda x_1 \dots x_n. t\}$ in $\eta$-long $\beta$-normal form).
- **(d) $\implies$ (c):** Let $\sigma = \{F \mapsto \lambda x_1 \dots x_n.\, M\}$ (with $F : \alpha^n \to \alpha$ and top-level bound variables $x_1, \dots, x_n : \alpha$ of base type $\alpha$, so each $x_i$ is atomic with $0$ arguments in $\eta$-long $\beta$-normal form) be a non-trivial higher-order $\eta$-long $\beta$-normal solution of $\lambda \overline{x}. F(\overline{x}) =_{\eta\beta E_{M,\pi}} \lambda \overline{x}. F(\overline{x^\pi})$. By Breazu-Tannen's theorem (Theorem 2 of Boudet 2000, p. 13), $M =_{E_{M,\pi}} M^\pi$ (via pure first-order $E_{M,\pi}$-steps inside $\eta$-long $\beta$-normal terms, since $E_{M,\pi}$-axioms introduce no $\lambda$-abstractions or higher-order variables and hence create no $\beta$- or $\eta$-redexes) and $M \neq_\alpha M^\pi$.

  Define the recursive $\alpha$-canonical de Bruijn first-order translation $\mathcal{T}_\Gamma$ on $\eta$-long $\beta$-normal terms with inner-binder stack $\Gamma = [y_1, \dots, y_d]$ (innermost binder first, tracking only $\lambda$-binders inside $M$) into $T(\Sigma_{M,\pi} \cup \Sigma_{\mathrm{free}} \cup \{x_1, \dots, x_n\})$:
  1. For an atomic variable $v$: if $v$ appears in $\Gamma$ (taking the smallest index $j$ if shadowed), set $\mathcal{T}_\Gamma(v) := f_{\mathrm{db}_j, 0}$; else if $v = x_i$ ($1 \le i \le n$), set $\mathcal{T}_\Gamma(x_i) := x_i$; else (free variable $v \notin \{x_1, \dots, x_n\}$), set $\mathcal{T}_\Gamma(v) := f_{v, 0}$.
  2. For $g(N_1, \dots, N_r)$ with $g \in \Sigma_{M,\pi}$: set $\mathcal{T}_\Gamma(g(N_1, \dots, N_r)) := g(\mathcal{T}_\Gamma(N_1), \dots, \mathcal{T}_\Gamma(N_r))$.
  3. For $h(N_1, \dots, N_r)$ with $r \ge 0$ and $h \notin \Sigma_{M,\pi}$ (free variable, non-$\Sigma_{M,\pi}$ constant, or inner bound variable encoded by its smallest de Bruijn index $\mathrm{db}_j$ in $\Gamma$): set $\mathcal{T}_\Gamma(h(N_1, \dots, N_r)) := f_{\hat{h}, r}(\mathcal{T}_\Gamma(N_1), \dots, \mathcal{T}_\Gamma(N_r))$, where $\hat{h} = \mathrm{db}_j$ if $h$ is bound in $\Gamma$ and $\hat{h} = h$ otherwise, and $f_{\hat{h}, r} \in \Sigma_{\mathrm{free}}$ is a distinct fresh $r$-ary free function symbol (unifying with rule 1 at $r = 0$).
  4. For $\lambda y.\, P$: set $\mathcal{T}_\Gamma(\lambda y.\, P) := \mathrm{lam}(\mathcal{T}_{[y] \cdot \Gamma}(P))$, using a fresh unary symbol $\mathrm{lam} \in \Sigma_{\mathrm{free}}$.

  Let $t := \mathcal{T}_{[]}(M)$. Observe:
  - **(i) Injectivity modulo $\alpha$:** Since the symbol classes $\Sigma_{M,\pi}$, $\{f_{\hat{h}, r}\}$, and $\{\mathrm{lam}\}$ are pairwise disjoint and distinct $(\hat{h}, r)$ map to distinct $f_{\hat{h}, r}$, we have $\mathcal{T}_\Gamma(P) = \mathcal{T}_\Gamma(Q)$ syntactically iff $P =_\alpha Q$; thus $M \neq_\alpha M^\pi \implies t \neq t^\pi$.
  - **(ii) Permutation equivariance:** Because inner binders (including any shadowing $x_i$) map to de Bruijn symbols $f_{\mathrm{db}_j, r}$ disjoint from $\{x_1, \dots, x_n\}$, while unshadowed top-level $x_i$ map to $x_i$, we have $\mathcal{T}_{[]}(M^\pi) = \mathcal{T}_{[]}(M)^\pi = t^\pi$.
  - **(iii) Equational soundness:** Every single $E_{M,\pi}$-step $P \leftrightarrow_{E_{M,\pi}} Q$ applying an axiom $(l = r) \in E_{M,\pi}$ at position $p$ under inner binder stack $\Gamma$ via substitution $\theta$ translates directly to the valid $E_{M,\pi}$-step $\mathcal{T}_{[]}(P)[\,l\,\tilde{\theta}\,]_p \leftrightarrow_{E_{M,\pi}} \mathcal{T}_{[]}(P)[\,r\,\tilde{\theta}\,]_p$ with $\tilde{\theta}(X) := \mathcal{T}_\Gamma(\theta(X))$, because $l$ and $r$ contain no $\lambda$-binders so every occurrence of each $X \in \mathrm{Var}(l)$ sits under the identical stack $\Gamma$ (including inside arguments of higher-order variables and inside $\lambda$-bodies). Hence $t =_{E_{M,\pi}} t^\pi$.
- **(c) $\implies$ (a):** Suppose there exists a first-order term $t \in T(\Sigma_{M,\pi} \cup \Sigma_{\mathrm{free}} \cup \mathcal{V})$ with $t \neq t^\pi$ and $t =_{E_{M,\pi}} t^\pi$. Choose such a term $t$ of **minimum size $|t|$**. Treat all variables in $\mathrm{Var}(t)$ as distinct fresh free constants so $t \sim t^\pi$ by Lemma 2.
  - $t$ cannot be a variable (variables are distinct rigid constants under $\sim$).
  - $\mathrm{head}(t)$ cannot be $f \notin \mathcal{S} \cup \{\mathrm{init}\}$: by Case 1 of Lemma 2, $t = f(t_1, \dots, t_r) \sim f(t_1^\pi, \dots, t_r^\pi)$ implies $t_j \sim t_j^\pi$ for all $j$, and since $t \neq t^\pi$, some $t_j \neq t_j^\pi$, contradicting minimality of $|t|$.
  - $\mathrm{head}(t)$ cannot lie in $\mathcal{S}$: write $t = \mathbf{S}_{\alpha_0}(A_0, \dots, \mathbf{S}_{\alpha_m}(A_m, B)\dots)$. Since $t$ and $t^\pi$ have identical function symbols at every position, $t^\pi = \mathbf{S}_{\alpha_0}(A_0^\pi, \dots, \mathbf{S}_{\alpha_m}(A_m^\pi, B^\pi)\dots)$ has the **exact same tags** $\beta_i = \alpha_i$ for all $0 \le i \le m$, hence $\delta = (\sum_{I_b} \alpha_i - \sum_{I_b} \alpha_i) \bmod k = 0$. By Case 2 of Lemma 2, $A_i \sim A_i^\pi$ for all $i$; by minimality of $|t|$, $A_i = A_i^\pi$ syntactically for all $i$. Thus $B \neq B^\pi$. Checking the three subcases of Lemma 2 (with $\mathrm{last\_top} = \mathrm{false}$ and $\delta = 0$):
    - Subcase (i): $B = \bot = B^\pi$, contradiction.
    - Subcase (ii): $B = \mathrm{perm}_n(u_1, \dots, u_n)$ and $\delta = 0 \implies u_j = u_{\pi^0(j)} \sim u_j^\pi$ for all $j$. Since $B \neq B^\pi$, some $u_j \neq u_j^\pi$, contradicting minimality of $|t|$.
    - Subcase (iii): $B \sim B^\pi$, contradicting minimality of $|t|$.
  - Therefore $\mathrm{head}(t) = \mathrm{init}$, i.e., $t = \mathrm{init}(u)$ with $u \neq u^\pi$. By minimality of $|t|$, $u \not\sim u^\pi$. Thus Case 3 cannot apply, and in Case 2 we must have $\mathrm{head}(u) \in \mathcal{S}$ and $\mathrm{top} = \mathrm{true}$, i.e., $u = \mathbf{S}_{\alpha_0}(A_0, \dots, \mathbf{S}_{\alpha_m}(A_m, B)\dots)$ with $A_0 \sim C_0$. Again $A_i = A_i^\pi$ syntactically by minimality of $|t|$, so $B \neq B^\pi$, and the tags on $u$ and $u^\pi$ are identical ($\delta = 0$ on every block). If $b \ge 2$, then block $I_1$ does not reach $B$ and its charge sum on $u$ and $u^\pi$ already matched without $\mathrm{init}$, which would force $u \sim u^\pi$, contradiction! Thus **$b = 1$** (every adjacent pair satisfies $A_i \vdash_M^{\mathrm{ext}} A_{i+1}$ for $0 \le i < m$). Moreover, Subcase (i) gives $B = \bot = B^\pi$ and Subcase (iii) gives $B \sim B^\pi$ (contradicting minimality of $|t|$), so **Subcase (ii) must hold**, forcing $A_m \sim C_f$.
  - Finally, we prove by induction on $i = 0, \dots, m$ that $A_i$ is syntactically a pure Peano configuration $\mathrm{cfg}(q_i, s^{a_i}(0), s^{b_i}(0))$ with $C_0 = A_0 \vdash_M A_1 \vdash_M \dots \vdash_M A_m = C_f$. Observe that every pure Peano configuration $P = \mathrm{cfg}(q, s^a(0), s^b(0))$ contains no symbols from $\mathcal{S} \cup \{\mathrm{init}\}$, so by Case 1 of Lemma 2 its $\sim$-equivalence class is the **singleton** $\{P\}$.
    - Base ($i = 0$): $A_0 \sim C_0 \implies A_0 = C_0$ syntactically.
    - Step ($i \to i+1$): Given pure Peano $A_i$ and $A_i \vdash_M^{\mathrm{ext}} A_{i+1}$ via rule $r \in \Delta$ and $\theta$, $L_r\theta \sim A_i$ implies $L_r\theta = A_i$ syntactically, so $\theta$ maps the counter variables of $L_r$ to pure Peano numerals. Hence $R_r\theta$ is also a pure Peano configuration with $A_i \vdash_M R_r\theta$, and $A_{i+1} \sim R_r\theta$ implies $A_{i+1} = R_r\theta$ syntactically.
    - At $i = m$: $A_m \sim C_f \implies A_m = C_f$ syntactically.
  Hence $C_0 = A_0 \vdash_M A_1 \vdash_M \dots \vdash_M A_m = C_f$ is a halting run of $M$. $\square$

---

## 6. Decidability of General First-Order $E_{M,\pi}$-Unification

**Theorem 5 (Bounded-Height Unifier Theorem & Decidability of General $E_{M,\pi}$-Unification).** *Let $P$ be any finite general first-order $E_{M,\pi}$-unification problem over $\Sigma_{M,\pi} \cup \Sigma_{\mathrm{free}}$ (if $P = \emptyset$, it is trivially solvable), flattened into an equivalent system $P_0$ with $v \ge 1$ variables $V_0$ (flattening any non-empty problem introduces at least one variable) where every equation has the form $X \stackrel{?}{=} Y$ or $X \stackrel{?}{=} f(Y_1, \dots, Y_r)$ ($X, Y_i \in V_0$, $f \in \Sigma_0 := \Sigma_{M,\pi} \cup \Sigma(P)$). If $P_0$ has any $E_{M,\pi}$-unifier, then $P_0$ has a ground $E_{M,\pi}$-unifier $\sigma^* : V_0 \to T(\Sigma_0)$ in which every term $\sigma^*(X)$ has height at most*
$$H(v) \;:=\; v \cdot 2^{v-1} + 6 v^2 \cdot 2^{2v-2} + 2.$$
*Consequently, general first-order $E_{M,\pi}$-unification is **decidable**.*

*Proof.* Suppose $P_0$ has an $E_{M,\pi}$-unifier $\theta$ (possibly non-ground and possibly using extra symbols outside $\Sigma_0$). Ground-instantiate all free variables in the range of $\theta$ with a fresh constant $c_0$ to obtain a ground $E_{M,\pi}$-unifier $\sigma : V_0 \to T(\Sigma)$ over an expanded signature $\Sigma \supseteq \Sigma_0 \cup \{c_0\}$.

For any ground term $u \in T(\Sigma)$, let $[u]$ be its $E_{M,\pi}$-equivalence class (equivalently, its $\sim$-class by Lemma 2), and let $|[u]| = |u|$ be its invariant term size. A **class DAG** $(\mathcal{C}, \mathcal{E})$ consists of a finite set $\mathcal{C}$ of classes $[u]$ and a finite set $\mathcal{E}$ of **hyperedges** $(K \to f(L_1, \dots, L_r))$ with $K, L_1, \dots, L_r \in \mathcal{C}$, $f \in \Sigma_0$, and $K = [f(u_1, \dots, u_r)]$ for $u_i \in L_i$. Note that every hyperedge strictly decreases size: $|L_i| < |K|$, so $(\mathcal{C}, \mathcal{E})$ is automatically acyclic. Call $K \in \mathcal{C}$ **constructed** if it has at least one outgoing hyperedge in $\mathcal{E}$, and **free** otherwise.

### Initialization $(\mathcal{C}_0, \mathcal{E}_0)$
Set $\mathcal{C}_0 := \{ [\sigma(X)] : X \in V_0 \}$ ($|\mathcal{C}_0| \le v$), and for each constructor equation $X = f(Y_1, \dots, Y_r)$ in $P_0$, add $([\sigma(X)] \to f([\sigma(Y_1)], \dots, [\sigma(Y_r)]))$ to $\mathcal{E}_0$. Let $s_1 < s_2 < \dots < s_t$ ($t \le v$) be the distinct sizes of classes in $\mathcal{C}_0$. Notice that every variable-variable equation $X = Y$ of $P_0$ satisfies $[\sigma(X)] = [\sigma(Y)]$.

### Stage 1: Spine-Alignment Closure $(\mathcal{C}_0, \mathcal{E}_0) \to (\mathcal{C}_1, \mathcal{E}_1)$
An **explicit spine path** from a class $W \in \mathcal{C}$ in $\mathcal{E}$ of **spine length** $d$ (counting $\mathcal{S}$-hyperedges exactly) is a sequence of hyperedges in $\mathcal{E}$ of the form
$$W \to \mathbf{S}_{a_0}(A_0, K_1),\; K_1 \to \mathbf{S}_{a_1}(A_1, K_2),\; \dots,\; K_{d-1} \to \mathbf{S}_{a_{d-1}}(A_{d-1}, R)$$
(bare, $d \ge 1$, tail $R$), or wrapped in `init`: $W \to \mathrm{init}(K_0)$ followed by $d \ge 0$ $\mathcal{S}$-hyperedges ending at tail $R$ (so $d = 0$ means simply $W \to \mathrm{init}(R)$, with $K_0 = R$).

Repeat **Rule 1** until no longer applicable:
- **Rule 1:** Suppose a class $W \in \mathcal{C}$ has two explicit spine paths (both bare, or both `init`-wrapped) of spine lengths $d_1$ and $d_2$ ending at tails $R_1$ and $R_2$, such that $R_1$ is **free** and either:
  - **(1a)** $d_1 < d_2$, or ($d_1 = d_2$ and $R_2$ has a hyperedge $(R_2 \to \mathbf{S}_b(L_1, L_2)) \in \mathcal{E}$); OR
  - **(1b)** $d_1 = d_2$ and $R_2$ has a hyperedge $(R_2 \to g(L_1, \dots, L_r)) \in \mathcal{E}$ with $g \notin \mathcal{S}$.
  Let us unpack $R_1$:
  - In case (1a), the node reached after exactly $d_1$ $\mathcal{S}$-hyperedges along the second path is a class with a hyperedge $(\to \mathbf{S}_b(L_1, L_2)) \in \mathcal{E}$. By Lemma 2, every term in $R_1$ has the form $\mathbf{S}_a(u_1, u_2)$ with $[u_1] = L_1$ and $|[u_2]| = |L_2| < |R_1|$. Choose any representative $\mathbf{S}_a(u_1, u_2) \in R_1$, add $[u_2]$ to $\mathcal{C}$, and add $(R_1 \to \mathbf{S}_a(L_1, [u_2]))$ to $\mathcal{E}$.
  - In case (1b), if $g = \mathrm{perm}_n$, then by Lemma 2 every term in $R_1$ has the form $\mathrm{perm}_n(u_1, \dots, u_n)$ with $([u_1], \dots, [u_n]) = (L_{\pi^c(1)}, \dots, L_{\pi^c(n)})$ for some $c \in \{0, \dots, k-1\}$; add $(R_1 \to \mathrm{perm}_n(L_{\pi^c(1)}, \dots, L_{\pi^c(n)}))$ to $\mathcal{E}$ (adding $0$ new classes). If $g \notin \mathcal{S} \cup \{\mathrm{perm}_n\}$, then by Lemma 2 (Subcase (i) for $\bot$, Subcase (iii) otherwise, and Case 3 for `init`), $R_1 = R_2$ as exact classes, contradicting that $R_1$ is free while $R_2$ is constructed.

*Termination and exact size bound for Stage 1:*
Every class added in Stage 1 has size $|[u_2]| = |L_2|$ equal to the size of an already existing class; hence the set of class sizes in $\mathcal{C}_1$ remains $\{s_1, \dots, s_t\}$. Each firing of Rule 1 converts one free class $R_1$ of some size $s_j$ into a constructed class (so $R_1$ can never fire Rule 1 again) and adds at most one new class at a strictly smaller size $s_{j'} < s_j$. Letting $n_j^{(0)}$ (resp. $n_j$) be the number of classes of size $s_j$ in $\mathcal{C}_0$ (resp. $\mathcal{C}_1$), we have $n_j \le n_j^{(0)} + \sum_{i = j+1}^t n_i$, which resolves inductively to
$$|\mathcal{C}_1| \;=\; \sum_{j=1}^t n_j \;\le\; \sum_{j=1}^t 2^{j-1} n_j^{(0)} \;\le\; 2^{t-1} \sum_{j=1}^t n_j^{(0)} \;\le\; v \cdot 2^{v-1}.$$

### Stage 2: Configuration-Transition Witness Closure $(\mathcal{C}_1, \mathcal{E}_1) \to (\mathcal{C}_2, \mathcal{E}_2)$
Let $\mathcal{A} \subseteq \mathcal{C}_1$ be the set of all classes occurring as the first argument $A$ of any $\mathcal{S}$-hyperedge $(K \to \mathbf{S}_a(A, L)) \in \mathcal{E}_1$ ($|\mathcal{A}| \le |\mathcal{C}_1|$). Form $(\mathcal{C}_2, \mathcal{E}_2)$ from $(\mathcal{C}_1, \mathcal{E}_1)$ by adding:
1. If $[C_0] \in \mathcal{A}$ (resp. $[C_f] \in \mathcal{A}$), add classes $[q_0], [0]$ (resp. $[q_f], [0]$) and hyperedges $([q_0] \to q_0), ([0] \to 0), ([C_0] \to \mathrm{cfg}([q_0], [0], [0]))$ (resp. for $q_f$).
2. For every ordered pair $(A, B) \in \mathcal{A} \times \mathcal{A}$ with $A \vdash_M^{\mathrm{ext}} B$ via a rule $r \in \Delta$ and ground substitution $\theta$ (so $A = [\mathrm{cfg}(q, u, v)]$ and $B = [\mathrm{cfg}(q', u', v')]$), add the classes $[q], [q'], [u], [v], [u'], [v']$ and hyperedges $([q] \to q), ([q'] \to q'), (A \to \mathrm{cfg}([q], [u], [v])), (B \to \mathrm{cfg}([q'], [u'], [v']))$, together with the counter hyperedge for rule $r$: $([u'] \to s([u]))$ for $\mathrm{inc}_1$, $([u] \to s([u']))$ for $\mathrm{dec}_1$, $([0] \to 0)$ for $\mathrm{jz}_1$ (where $[u] = [u'] = [0]$), and symmetrically for counter $2$.

Notice three properties of $(\mathcal{C}_2, \mathcal{E}_2)$:
- **Class bound:** Each ordered pair $(A, B) \in \mathcal{A} \times \mathcal{A}$ adds at most $6$ classes and step 1 adds at most $3$ classes, so
  $$|\mathcal{C}_2| \;\le\; |\mathcal{C}_1| + 6 |\mathcal{C}_1|^2 + 3 \;\le\; v \cdot 2^{v-1} + 6 v^2 \cdot 2^{2v-2} + 3 \;=\; H(v) + 1.$$
- **Signature containment:** Every hyperedge in $\mathcal{E}_2$ uses only symbols in $\Sigma_0 = \Sigma_{M,\pi} \cup \Sigma(P)$ (no extra symbols from $\Sigma \setminus \Sigma_0$ ever appear!).
- **Alignment preservation:** Every hyperedge added in Stage 2 has head in $\{0, q, s, \mathrm{cfg}\}$. If two aligned tails $(R_1, R_2)$ of explicit spine paths from $W \in \mathcal{C}_1$ were both free in $\mathcal{C}_1$ and Stage 2 constructs $R_2$, then $\mathrm{head}(R_2) \in \{0, q, s, \mathrm{cfg}\} \cap (\mathcal{S} \cup \{\mathrm{perm}_n, \bot\}) = \emptyset$, so by Lemma 2 we already had $R_1 = R_2$ as exact classes; hence $R_1$ receives the identical hyperedge simultaneously. Thus Stage 1's alignment property remains intact in $(\mathcal{C}_2, \mathcal{E}_2)$.

### Stage 3: Bottom-Up Evaluation $\sigma^*$ Mapping All Free Classes to $\bot$
Order $\mathcal{C}_2 = \{K_1, \dots, K_N\}$ ($N = |\mathcal{C}_2| \le H(v) + 1$) by non-decreasing original size $|K_1| \le \dots \le |K_N|$. Define ground terms $\tau(K_j) \in T(\Sigma_0)$ inductively for $j = 1, \dots, N$:
- If $K_j$ is **free** in $(\mathcal{C}_2, \mathcal{E}_2)$, set $\tau(K_j) := \bot$ (height $0$).
- If $K_j$ is **constructed** in $(\mathcal{C}_2, \mathcal{E}_2)$, fix one chosen hyperedge $(K_j \to f(L_1, \dots, L_r)) \in \mathcal{E}_2$ and set $\tau(K_j) := f(\tau(L_1), \dots, \tau(L_r))$.

Since every hyperedge strictly decreases original size, $(\mathcal{C}_2, \mathcal{E}_2)$ is a DAG on $N$ vertices, so every $\tau(K_j)$ is well-defined over $\Sigma_0$ and has height at most $N - 1 \le H(v)$.

**Claim.** *For every $j \in \{1, \dots, N\}$ and every hyperedge $(K_j \to g(M_1, \dots, M_s)) \in \mathcal{E}_2$, we have $\tau(K_j) =_{E_{M,\pi}} g(\tau(M_1), \dots, \tau(M_s))$.*

*Proof of Claim (by strong induction on $j$).* Let $e_1 = (K_j \to f(\overline{L}))$ be the chosen hyperedge of $K_j$ and $e_2 = (K_j \to g(\overline{M}))$ be any hyperedge of $K_j$ in $\mathcal{E}_2$. Set $t_1^* := f(\tau(\overline{L}))$ and $t_2^* := g(\tau(\overline{M}))$. By Lemma 2, it suffices to verify $t_1^* \sim t_2^*$.
- **Case A ($f \notin \mathcal{S} \cup \{\mathrm{init}\}$):** By Case 1 of Lemma 2 on $K_j$, $f$ is decomposable, so $f = g$ and $L_i = M_i$ (as exact classes in $\mathcal{C}_2$) for all $i$. Hence $t_1^* = t_2^*$ syntactically.
- **Case B ($f, g \in \mathcal{S}$, or $f = g = \mathrm{init}$):** Follow the chosen hyperedges of $\tau$ from $e_1$ and $e_2$ through all $\mathcal{S}$-nodes (say $d_1$ and $d_2$ $\mathcal{S}$-hyperedges, respectively) until reaching tails $R_1$ and $R_2$ that are either free in $\mathcal{C}_2$ or have chosen hyperedge headed outside $\mathcal{S}$:
  $$t_1^* = \text{(opt. init) } \mathbf{S}_{\alpha_0}(\tau(A_0), \dots, \mathbf{S}_{\alpha_{d_1-1}}(\tau(A_{d_1-1}), \tau(R_1))\dots),$$
  $$t_2^* = \text{(opt. init) } \mathbf{S}_{\beta_0}(\tau(B_0), \dots, \mathbf{S}_{\beta_{d_2-1}}(\tau(B_{d_2-1}), \tau(R_2))\dots).$$
  Because both unrollings are explicit spine paths in $\mathcal{E}_2$, and alignment holds in $(\mathcal{C}_2, \mathcal{E}_2)$, we must have **$d_1 = d_2 =: d$**, and $R_1, R_2$ are either **both free** in $\mathcal{C}_2$ or **both constructed** with heads outside $\mathcal{S}$. If $f = g = \mathrm{init}$ and $d = 0$ (zero $\mathcal{S}$-edges), then either $R_1, R_2$ are both free in $\mathcal{C}_2$ (giving $\tau(R_1) = \bot = \tau(R_2)$ and $t_1^* = \mathrm{init}(\bot) = t_2^*$ syntactically) or both are constructed with heads outside $\mathcal{S}$ (forcing $R_1 = R_2$ by Case 3 of Lemma 2, so $t_1^* = t_2^*$ syntactically).
  For $d \ge 1$, applying Lemma 2 to the original ground classes in $K_j$ gives:
  1. $A_i = B_i$ as exact classes in $\mathcal{C}_2$, so $\tau(A_i) = \tau(B_i)$ syntactically for all $0 \le i \le d - 1$.
  2. Every original transition $A_i \vdash_M^{\mathrm{ext}} A_{i+1}$ ($0 \le i < d - 1$) was explicitly witnessed by Stage 2 hyperedges in $\mathcal{E}_2$; since $|A_i|, |A_{i+1}| < |K_j|$, the induction hypothesis yields $[\tau(A_i)] \vdash_M^{\mathrm{ext}} [\tau(A_{i+1})]$. Thus the transition blocks of $t_1^*, t_2^*$ under $\tau$ are obtained from the original transition blocks $I_1, \dots, I_b$ only by possibly merging adjacent blocks! Furthermore, $\tau(A_0) \sim C_0 \iff A_0 = [C_0]$ and $\tau(A_{d-1}) \sim C_f \iff A_{d-1} = [C_f]$: the ($\Leftarrow$) direction follows from Stage 2 step 1 and IH, while for ($\Rightarrow$), since $C_0, C_f$ contain no symbols from $\{\bot, \mathrm{init}\} \cup \mathcal{S}$, their $\sim$-classes are singletons (Case 1 of Lemma 2) and by induction on original size the only hyperedges producing $0$-ary constants $q_0, q_f, 0$ belong to $[q_0], [q_f], [0]$ and decomposability of $\mathrm{cfg}$ forces $A_0 = [C_0]$ (resp. $A_{d-1} = [C_f]$).
  3. Because merging two adjacent blocks whose charge sums match modulo $k$ (or where one is unconstrained) preserves matching modulo $k$ (and unconstrainedness), every non-last block of $t_1^*, t_2^*$ satisfies Condition 3 of Lemma 2. Likewise, if a non-last block $I_r$ merges into the last block $I_b$ under $\tau$, then either $I_r$ was not the unconstrained top block (so $\sum_{I_r} \alpha_i \equiv \sum_{I_r} \beta_i \pmod k$, adding $0 \pmod k$ to the last block's charge difference $\delta$ and leaving $\delta$ unchanged), or $r = 1$ and $\mathrm{top} = \mathrm{true}$ (so the merged last block contains block $I_1$ and satisfies $\mathrm{last\_top} = \mathrm{true}$ under $\tau$, strictly relaxing Condition 4 of Lemma 2).
  4. For the last block and tails $(R_1, R_2)$:
     - **Both $R_1, R_2$ free in $\mathcal{C}_2$:** Then $\tau(R_1) = \bot = \tau(R_2)$, so Subcase (i) of Lemma 2 holds automatically with no constraint on $\delta$!
     - **Both $R_1, R_2$ constructed with heads outside $\mathcal{S}$:**
       - If $R_1 = [\bot]$, then $R_2 = [\bot]$ and the only possible hyperedge is $([\bot] \to \bot)$, so $\tau(R_1) = \bot = \tau(R_2)$ (Subcase (i)).
       - If $R_1$ has head $\mathrm{perm}_n$ and $A_{d-1} = [C_f]$, then by decomposability of $\mathrm{perm}_n$ the chosen hyperedges are $(R_1 \to \mathrm{perm}_n(U_1, \dots, U_n))$ and $(R_2 \to \mathrm{perm}_n(V_1, \dots, V_n))$ with $U_{\pi^c(j)} = V_j$ (as exact classes, hence $\tau(U_{\pi^c(j)}) = \tau(V_j)$!) for $c = \delta$ (or some $c$ if $\mathrm{last\_top}$ held originally, which still holds under $\tau$). Hence Subcase (ii) holds!
       - Otherwise (Subcase (iii)): $R_1 = R_2$ as exact classes, so $\tau(R_1) = \tau(R_2)$ syntactically, and $\delta = 0$ (or $\mathrm{last\_top}$ held originally and still holds). Hence Subcase (iii) holds!
  Thus $t_1^* \sim t_2^*$ in all cases. $\square_{\text{Claim}}$

Finally, define $\sigma^*(X) := \tau([\sigma(X)])$ for all $X \in V_0$. Every equation $X = Y$ in $P_0$ satisfies $\sigma^*(X) = \sigma^*(Y)$ because $[\sigma(X)] = [\sigma(Y)]$; every equation $X = f(Y_1, \dots, Y_r)$ in $P_0$ has $([\sigma(X)] \to f([\sigma(Y_1)], \dots, [\sigma(Y_r)])) \in \mathcal{E}_0 \subseteq \mathcal{E}_2$, so $\sigma^*(X) =_{E_{M,\pi}} f(\sigma^*(Y_1), \dots, \sigma^*(Y_r))$ by the Claim. Every $\sigma^*(X)$ lies in $T_{\le H(v)}(\Sigma_0)$, a finite effectively enumerable set of ground terms. Since $=_{E_{M,\pi}}$ is decidable (Lemma 1), enumerating all $\sigma^* : V_0 \to T_{\le H(v)}(\Sigma_0)$ and testing $P_0$ decides general first-order $E_{M,\pi}$-unification! $\square$

---

## 7. Remarks on Scope and Kirchner's Naive Mutation Rule

1. **Exact match with Boudet (2000):** Theorem 3 + Theorem 4 + Theorem 5 settle Boudet's conjecture affirmatively in full strength: the theories $E_{M,\pi}$ are finite, regular, size-preserving, **simple syntactic** theories (matching the exact class studied in Boudet 2000) whose **general** first-order unification problem is decidable.
2. **Comparison with unguided Figure-1 mutation:** Just as Boudet notes in §2.3 (p. 15) for associativity ($A$), associativity-commutativity ($AC$), and left-distributivity ($D_L$), our theories $E_{M,\pi}$ are simple syntactic with decidable first-order unification, while unguided application of Figure 1's `Mutate` rule without a pruning/depth criterion can diverge on equations like $\mathbf{S}_0(C_0, Z) \stackrel{?}{=} \mathbf{S}_1(C_0, Z)$ (which terminates immediately on the `(Escape)` branch $Z = \bot$, while the `(Step)` branch unfolds $Z$ indefinitely unless bounded by $H(v)$). Whether the problem remains undecidable for the strictly narrower subclass of simple syntactic theories on which the **unpruned** rule set of Figure 1 terminates on every input (without any pruning criterion) is an interesting refined sub-question not asserted here.

---

## 8. Exact Pure-Integer Finite Verification

Command: `.venv/bin/python -B -W error -u targets/boudet-dmtcs270-permuted-term-undec/verify.py` (exit `0`, `881` lines, `imports=['ast', 'sys']`, `nodes=7235`, `Add`/`Sub`/`Mult` only, `AugAssign`: none, `UnaryOp`: `Not` [whitelist `USub`/`Not`], zero floats/divisions/mods/powers/shifts/bitwise ops, `open` solely at line 27, `float`/`complex` `Name` refs at line 52 [error message line 53] and string literals at lines 56–57 inside `ast_self_audit()`):

```text
AST_SELF_AUDIT=PASS nodes=7235
D2_CHECK_OK machine=M_halt axioms=9 bfs_pairs=116 max_lambda=1 witness_invariant=True
D2_CHECK_OK machine=M_loop axioms=9 bfs_pairs=92 max_lambda=1 witness_invariant=False
D3_CHECK_OK machine=M_halt axioms=36 class_size=243 max_lambda=1 witness_invariant=True
D3_CHECK_OK machine=M_loop axioms=36 class_size=27 max_lambda=1 witness_invariant=False
MLOOP_SMALL_SOUNDNESS_OK terms_checked=7014 nontriv_hits=0
STAGES_123_OK A(c1=3,c2=5,h=2) B(c1=7,c2=11,h=5) C(c1=9,c2=14,h=4) D(c1=6,c2=11,h=4)
ALL_CHECKS_PASSED
```

---

## Scope and Non-Claims

- **Claimed result:** Boudet's undecidability conjecture (2000, §6 p. 26 & §7 p. 27) is **proved true** in full strength: for every $n \ge 2$ and every fixed non-identity permutation $\pi \in S_n \setminus \{\mathrm{id}\}$ (in particular, the $2$-variable swap $\pi = (x \; y)$), deciding whether $\lambda \overline{x}. F(\overline{x}) =_{\eta\beta E} \lambda \overline{x}. F(\overline{x^\pi})$ has a non-trivial $E$-solution is **undecidable**, even restricted to finite, regular, size-preserving, simple, syntactic ($1$-$\Lambda$-step resolvent) equational theories $E$ with decidable *general* first-order $E$-unification (over arbitrary extensions by free function symbols). The equivalence holds across all four term universes of the Main Theorem: linear constant-preserving $\Sigma_{M,\pi}$-terms containing all $n$ variables, arbitrary first-order terms over $\Sigma_{M,\pi} \cup \Sigma_{\mathrm{free}}$, and simply-typed higher-order $\eta$-long $\beta$-normal solutions.
- **No claim beyond stated scope:** No claim is made for the strictly narrower subclass of simple syntactic theories on which Boudet's unpruned Figure-1 `Mutate` rule terminates on every input without a pruning or depth criterion; no claim is made regarding decidability for specific familiar theories such as $A$, $AC$, or $D_L$; and no optimality is claimed for the axiom count $|E_{M,\pi}|$ or the height bound $H(v)$.
- **Finite verification scope:** `verify.py` performs exact pure-integer checks on concrete $d = 2$ and $d = 3$ instances (`M_halt`, `M_loop` with unreachable `qd -> qf`), checking regularity/size-preservation, raw BFS vs. analytic spine equivalence $\sim$, $1$-$\Lambda$-step resolventness (`max_lambda=1`), an exhaustive `7,014`-term small-term soundness check on `M_loop`, and Stage 1–3 Class-DAG unifier shrinking re-verified via raw BFS on `4` adversarial unification problems. General undecidability and decidability of general first-order $E_{M,\pi}$-unification follow from the analytic proofs in Sections 3–6.
- **Review status:** Written proof and exact finite pure-integer verification only; **not externally peer reviewed and not formalized in Lean 4**.
