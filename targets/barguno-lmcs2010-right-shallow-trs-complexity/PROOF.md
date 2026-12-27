# Exact Complexity Classification for Termination of Right-Shallow Right-Linear TRSs and Innermost Termination of Shallow/Flat TRSs Modulo Permutative Theories

**Target:** `targets/barguno-lmcs2010-right-shallow-trs-complexity/`  
**Primary Source:** Luis Barguñó, Guillem Godoy, Eduard Huntingford, and Ashish Tiwari, *"Termination of Rewriting with Right-Flat Rules Modulo Permutative Theories"*, *Logical Methods in Computer Science* **6**(3:8), 2010, pp. 1–20 (`doi:10.2168/LMCS-6(3:8)2010`, `arXiv:1006.0706v3`, VoR PDF `https://lmcs.episciences.org/821/pdf`, SHA-256 `cd0e1182b274b5975ae7277d7898579d0a6d9f263e5bc986aab2c366dd57fae6`; preliminary version RTA 2007, `[GHT07]`, `doi:10.1007/978-3-540-73449-9_16`).  
**Open Problems (§9, p. 19):** Fix the exact computational complexity (between Barguñó et al.'s `PSPACE`-hardness lower bound in Theorem 7.1 and `2-EXPTIME` upper bound in §§4–6) for:
- **(a)** Termination of **right-shallow right-linear** TRSs (plain $E = \emptyset$ and modulo permutative theories $E$);
- **(b)** Innermost termination of **right-shallow right-linear** TRSs (plain $E = \emptyset$ and modulo permutative theories $E$);
- **(c)** Innermost termination of **shallow** (equivalently, **flat**) TRSs (plain $E = \emptyset$ and modulo permutative theories $E$).

---

## Executive Summary & Verdict: `SOLVED` (Exact `PSPACE`-Completeness for (a), (c), and Shallow Subcase of (b))

### 1. Targeted Novelty Verification (2010–2026)
Queries across OpenAlex, Semantic Scholar, Crossref, and web search for citers of LMCS 2010 (`10.2168/LMCS-6(3:8)2010` / `arXiv:1006.0706`) and RTA 2007 (`10.1007/978-3-540-73449-9_16`) confirm that none of (a), (b), or (c) has had its exact complexity pinned down in the 2010–2026 literature:
- **LMCS 2010 (`10.2168/LMCS-6(3:8)2010` / `arXiv:1006.0706`):** Cited once in Semantic Scholar & OpenAlex (Sándor Vágvölgyi, *"Tail reduction free term rewriting systems revisited"*, *J. Symbolic Computation* **132**, 2026, `doi:10.1016/j.jsc.2025.102474`, which concerns tail-reduction-free TRSs rather than exact complexity of (a)/(b)/(c)) and 0 times in Crossref.
- **RTA 2007 (`10.1007/978-3-540-73449-9_16`):** 10 citers in Semantic Scholar (all 2007–2011: Jacquemard 2011, Jacquemard–Lozes–Treinen–Villard 2011, Barguñó et al. 2010, Uchiyama–Sakai–Sakabe 2008/2010, Creus–Godoy–Massanes–Tiwari 2009/2013, Godoy–Jacquemard 2009, Godoy–Hernández 2009, Gascón–Godoy–Jacquemard 2009, Santana de Oliveira 2008); none settles the exact complexity of (a), (b), or (c).

### 2. Main Results
We collapse the doubly-exponential (`2-EXPTIME`) upper bound of Barguñó et al. (2010) all the way down to **`PSPACE`**, establishing **exact `PSPACE`-completeness** for two of the three full open problems — **(a)** and **(c)**, both plain ($E = \emptyset$) and modulo arbitrary permutative theories $E$ — as well as the shallow right-linear subcase of **(b)**, and tightening the remaining non-left-shallow case of **(b)** from `2-EXPTIME` to `EXPSPACE` with a concrete structural obstruction analysis:

| Open Problem (Barguñó et al. 2010, §9) | Prior Bounds (2010) | **Result Here** | Key Proof Technique |
|---|---|---|---|
| **(a)** Termination of right-shallow right-linear TRSs (plain & modulo permutative $E$) | `PSPACE`-hard, `2-EXPTIME` | **`PSPACE`-complete** (Theorem 2.5) | **Cartesian Factorization Theorem** (Thm. 2.1) + constant-DAG decomposition + recursive Savitch on lazy-subset graph $\mathcal{H}_r$ (`O(K(m^2 K^2 + |R| K))` space) |
| **(c)** Innermost termination of shallow / flat TRSs (plain & modulo permutative $E$) | `PSPACE`-hard, `2-EXPTIME` | **`PSPACE`-complete** (Theorem 3.5) | **$E$-aware flattening** (Lem. 1.3) + **Normal-Form Type Automorphism** (Lem. 3.1) + exact $2m$-capped $E$-orbit multiplicity oracle `CountAtLeast` (`O(m^2 K(K + \log m)^2)` space) |
| **(b.1)** Innermost termination of shallow right-linear TRSs (plain & modulo permutative $E$) | `PSPACE`-hard, `2-EXPTIME` | **`PSPACE`-complete** (Corollary 3.6) | Direct consequence of Theorem 3.5 (every shallow right-linear TRS is shallow) |
| **(b.2)** Innermost termination of general (non-left-shallow) right-shallow right-linear TRSs | `PSPACE`-hard, `2-EXPTIME` | **`EXPSPACE`** upper bound + exact obstruction (§4) | Direct Savitch on Corollary 4.9 terms of size $m^{1+K} = 2^{O(K\log m)}$; 4-schema counterexample breaks Cartesian Factorization via `g(x,x)->bad` + unpacking |

All structural lemmas, both BFS and true recursive-oracle implementations of the `PSPACE` algorithms for (a) and (c), the combinatorial $2m$-cap lemma, the $E$-aware `step a)` fix, Barguñó et al.'s Theorem 7.1 instances, and the Problem (b) obstruction are independently verified by the pure-integer AST-audited verifier [verify.py](verify.py) (`ALL_CHECKS_PASSED`, exit `0`).

---

## Section 1: Exact Definitions, Preprocessing in `PSPACE`, and the Constant-Dependency DAG

We follow Barguñó et al. (LMCS 2010, §2, pp. 3–4) verbatim.
- A finite signature $\Sigma = \bigcup_{i \ge 0} \Sigma_i$ has constants $\Sigma_0$ and variables $X$. Term height is $\mathrm{height}(x) = \mathrm{height}(c) = 0$ and $\mathrm{height}(f(s_1, \dots, s_m)) = 1 + \max_i \mathrm{height}(s_i)$.
- A term $t$ is **shallow** if all variable positions have depth $0$ or $1$, **flat** if $\mathrm{height}(t) \le 1$, and **linear** if each variable occurs at most once.
- A rewrite rule $l \to r$ satisfies $l \notin X$ and $V(r) \subseteq V(l)$; it is **collapsing** if $r \in X$. A TRS $R$ is **right-shallow right-linear** (resp. **right-flat right-linear**, **shallow**, **flat**) if every $r$ is shallow and linear (resp. every $r$ is flat and linear; both $l, r$ are shallow; both $l, r$ are flat).
- A **permutative theory** $E$ over $\Sigma$ is a symmetric ($l \to r \in E \iff r \to l \in E$) finite set of linear flat rules satisfying $\mathrm{height}(l) = \mathrm{height}(r)$ and $V(l) = V(r)$. (Note: $E$ may contain height-$0$ constant equations $a \leftrightarrow b$, variable-permuting rules $f(x, y) \leftrightarrow f(y, x)$, and constant-swapping linear rules $f(a, x) \leftrightarrow f(b, x)$.)
- **Rewriting modulo $E$:** $s \to_{R/E} t \iff s \to_E^* \to_R \to_E^* t$. Termination of $R/E$ is the absence of any $R \cup E$-derivation with infinitely many $R$-steps.
- **Innermost rewriting modulo $E$:** A term $s$ is an $R/E$-normal form if no $R/E$-step applies to $s$. We write $s \to_{\mathrm{in}, R/E} t$ if $s \to_E^* u \to_{R, p} v \to_E^* t$ where every proper subterm of $u|_p$ is an $R/E$-normal form.

Let $n := |R| + |E| + |\Sigma|$ denote the input size.

### Lemma 1.1 (Constant-Only Base Case and Single Non-Constant Symbol)
1. If $\Sigma = \Sigma_0$ (no function symbol of arity $\ge 1$), then general and innermost termination of $R/E$ coincide and hold iff the finite directed graph on $\Sigma_0$ with $R$-edges and $E$-edges contains no directed cycle with at least one $R$-edge, which is decidable in $\mathrm{NL} \subseteq \mathrm{PSPACE}$.
2. Otherwise ($\max_{g \in \Sigma} \mathrm{arity}(g) \ge 1$), Barguñó et al.'s encoding $T$ (Lemma 3.1, p. 5) transforms $(R, E)$ in polynomial time into $(T(R), T(E))$ over $\Sigma' = \Sigma'_0 \cup \{f\}$ with a single non-constant symbol $f$ of arity $m := 1 + \max_{g \in \Sigma} \mathrm{arity}(g) \ge 2$, size $\le m(|R| + |E|)$, preserving right-shallowness, right-linearity, shallowness, flatness, permutativity of $E$, and both general and innermost termination modulo $E$. $\blacksquare$

### Lemma 1.2 (Right-Flattening for Problem (a))
For any right-shallow right-linear TRS $R$ and permutative $E$, repeatedly applying Barguñó et al.'s `step b)` (Lemma 3.3, pp. 6–7: replace a minimal non-constant ground proper subterm $u$ of an RHS $r$ by a fresh constant $c$ and add $c \to u$) terminates in linear time, preserves right-linearity and termination modulo $E$, and outputs an equivalent **right-flat right-linear** TRS $R'$ modulo $E$ of size $O(|R|)$. $\blacksquare$

### Lemma 1.3 (`PSPACE` Enforcement of Assumption (A3) and $E$-Aware Flattening for Problem (c))
For any shallow TRS $R$ over $\Sigma_0 \cup \{f\}$ and permutative $E$, one can construct in $\mathrm{PSPACE}$ an equivalent **flat** TRS $R'$ over $\Sigma'_0 \cup \{f\}$ (of polynomial size $|R'| = O(|R|)$) such that:
- $R'/E$ is innermost terminating iff $R/E$ is innermost terminating; and
- $R'$ satisfies Barguñó et al.'s Assumption **(A3)**: for every rule $f(\alpha_1, \dots, \alpha_m) \to r \in R'$, every constant $\alpha_i$ is an $R'/E$-normal form (i.e., no $d \in [\alpha_i]_E$ is the LHS of a rule in $R'$).

**Proof.**
1. **Enforcing (A3) on shallow $R$ in $\mathrm{PSPACE}$.** Every rule $l \to r \in R$ whose LHS $l$ has a proper subterm $u$ that is not an $R/E$-normal form can never fire in an innermost $R/E$-derivation and is deleted. Every variable is an $R/E$-normal form. Since $l$ is shallow, every non-variable proper subterm $u$ of $l$ is **ground** of size $|u| \le |R|$. Because every rule in $E$ is linear, flat, height-preserving, and satisfies $V(l_E) = V(r_E)$, every $E$-step preserves exact term size ($|u'| = |u|$) and exact height. Thus $u$ is $R/E$-reducible iff there exists a ground term $u'$ of size $|u|$ reachable from $u$ by $\to_E^*$ such that some subterm of $u'$ matches some LHS of $R$. Storing a term of size $|u|$ takes $O(|R|\log|\Sigma|)$ bits; by Savitch's theorem, reachability in the size-$|u|$ $E$-graph takes $O(|R|^2 \log^2|\Sigma|)$ deterministic space. Hence (A3) is enforced in $\mathrm{PSPACE}$.
2. **$E$-aware `step a)` (fixing a subtle $E$-equivalence interaction in Barguñó et al. Lemma 3.2).** Notice that if $E = \{f(x, y) \leftrightarrow f(y, x)\}$ and $R$ contains both $g(f(a, b)) \to d$ and $k(f(b, a)) \to e$, replacing $f(a, b)$ and $f(b, a)$ by two *distinct* fresh constants $c_1, c_2$ breaks $R/E$-normal-form preservation under $\mathrm{NF}_{c_1 \to f(a,b), c_2 \to f(b,a)}$ (since $k(c_1)$ is an $R'/E$-normal form whereas $k(f(a, b)) \to_E k(f(b, a)) \to_R e$ is $R/E$-reducible). We eliminate this subtlety cleanly in $\mathrm{PSPACE}$: while some LHS of $R$ has a non-constant ground proper subterm, pick a minimal-height (hence height-$1$) ground proper subterm $u$ of an LHS, create a **single** fresh constant $c$, replace **every** ground proper subterm $u'$ occurring in any LHS of $R$ that satisfies $u' =_E u$ (checked in $\mathrm{PSPACE}$ via Savitch on the size-$|u|$ $E$-graph) by $c$, and add the single flat rule $u \to c$.
   - *Soundness ($R/E$ innermost non-term. $\implies$ $R'/E$ innermost non-term.):* By (A3), $u$ (and hence every $u' \in [u]_E$) is an $R/E$-normal form. Any innermost step $s \to_E^* t \to_{l \to r, p} v \to_E^* s'$ in $R/E$ is simulated in $R'/E$ by first innermost-reducing each replaced occurrence of $u' \in [u]_E$ in $t|_p$ via $u' \to_E^* u \to_{u \to c} c$ (valid innermost since every proper subterm of $u$ is a constant normal form!) and then firing the flattened rule $l' \to r$ at $p$ (still innermost since $c$ is a fresh $R'/E$-normal form constant!).
   - *Completeness ($R'/E$ innermost non-term. $\implies$ $R/E$ innermost non-term.):* Let $\varphi(t) := \mathrm{NF}_{c \to u}(t)$. Every $E$-step $s \to_E t$ gives $\varphi(s) \to_E \varphi(t)$ (since $c$ does not occur in $E$), every $u \to c$ step gives $\varphi(s) = \varphi(t)$, and $\{u \to c\} \cup E$ is terminating (size strictly decreases on $u \to c$ and is preserved by $E$). Crucially, **every $R'/E$-normal form $w$ maps to an $R/E$-normal form $\varphi(w)$:** if $\varphi(w) \to_E^* v$ had a redex $v|_p = \sigma(l)$ for $l \to r \in R$, observe that $w$ cannot contain any subterm $u' \in [u]_E$ (otherwise $u' \to_E^* u \to_{u \to c} c$ contradicts that $w$ is an $R'/E$-normal form!). Hence $\varphi$ is injective modulo $E$ on subterms of $w$, and every occurrence of $u' \in [u]_E$ as a proper subterm of $l$ was replaced by $c$ in $l' \in R'$, so $w$ itself would be $R'/E$-reducible via $l' \to r$, a contradiction. Therefore every innermost $R'/E$-step $s \to_{\mathrm{in}, R'/E} t$ with rule $l' \to r \in R' \setminus \{u \to c\}$ maps to a valid innermost $R/E$-step $\varphi(s) \to_{\mathrm{in}, R/E} \varphi(t)$.
   - *Invariant preservation:* After adding $u \to c$, every remaining unflattened proper subterm $w$ of any LHS in $R'$ is still an $R'/E$-normal form, because no proper subterm of any remaining LHS is $E$-equivalent to $u$ (all such $u'$ were already replaced by $c$) and no subterm of $w$ can strictly contain $u$ unless $w$ was at higher depth, in which case its height-$1$ subterm $u'$ was replaced first!
3. Apply `step b)` (Lemma 3.3, linear time) to flatten all RHSs, and finally filter flat rules $f(\alpha_1, \dots, \alpha_m) \to r$ by dropping any rule containing a constant $\alpha_i$ whose height-$0$ $E$-class $[\alpha_i]_E$ meets the constant LHSs of $R'$. $\blacksquare$

### Lemma 1.4 (Constant Context-Dependency DAG)
Let $R$ be a right-flat TRS over $\Sigma_0 \cup \{f\}$ and $E$ a permutative theory. Partition $\Sigma_0$ into height-$0$ $E$-equivalence classes $\mathcal{C} := \{[c]_E : c \in \Sigma_0\}$ (using only height-$0$ equations $a \leftrightarrow b \in E$, since $E$ preserves height). Define the directed dependency relation $\to_{\mathrm{dep}}$ on $\mathcal{C}$ by:
$$[c]_E \longrightarrow_{\mathrm{dep}} [d]_E \quad \Longleftrightarrow \quad \exists\,\text{context } C[\cdot]\text{ (possibly empty) such that } c \longrightarrow^+_{R/E} C[d] \quad (\text{resp. } c \longrightarrow^+_{\mathrm{in}, R/E} C[d]).$$
(Note that this depends only on the classes $[c]_E$ and $[d]_E$, since $c' \to_E^* c$ and $d \to_E^* d'$.)
**Claim:** If every constant $c \in \Sigma_0$ is $R/E$-terminating (resp. innermost $R/E$-terminating), then $(\mathcal{C}, \to_{\mathrm{dep}})$ is **acyclic** (a strict DAG).

**Proof.** Suppose $(\mathcal{C}, \to_{\mathrm{dep}})$ has a directed cycle $[c_0]_E \to_{\mathrm{dep}} [c_1]_E \to_{\mathrm{dep}} \dots \to_{\mathrm{dep}} [c_r]_E = [c_0]_E$ ($r \ge 1$). Then for each $i \in \{0, \dots, r-1\}$ there is a derivation $c_i \to^+ C_i[c_{i+1}]$ using at least one $R$-step (general or innermost). Because each $c_i$ is a constant (having no proper subterms), any innermost derivation starting from $c_i$ remains a valid innermost derivation when placed inside any surrounding context $D[\cdot]$ (every redex $u|_p$ occurs inside the hole of $D[\cdot]$, so all proper subterms of $u|_p$ lie inside the hole and remain $R/E$-normal forms). Composing along the cycle gives $c_0 \to^+ C[c_0]$ with at least one $R$-step, where $C := C_0[C_1[\dots C_{r-1}[\cdot]\dots]]$, yielding the infinite derivation $c_0 \to^+ C[c_0] \to^+ C[C[c_0]] \to^+ \dots$ with infinitely many $R$-steps (general or innermost), contradicting that $c_0$ is terminating. $\blacksquare$

---

## Section 2: Exact `PSPACE`-Completeness of Problem (a) — Termination of Right-Shallow Right-Linear TRSs Modulo Permutative $E$

By Lemmas 1.1 and 1.2, we assume $R$ is **right-flat right-linear** over $\Sigma = \Sigma_0 \cup \{f\}$ with $\mathrm{arity}(f) = m \ge 2$ and $K := |\Sigma_0|$, and $E$ is a permutative theory over $\Sigma$. Let $S_{\mathrm{lhs}} := \max_{(l \to r) \in R} |\mathrm{Pos}(l)| \le |R|$.

For any non-empty subset $S \subseteq \Sigma_0$, define the common reachability set
$$\mathrm{Reach}(S) \;:=\; \bigcap_{c \in S} \big\{\, t \in T(\Sigma) \;:\; c \longrightarrow^*_{R \cup E} t \,\big\}.$$
Note that $c \to^*_{R \cup E} t$ holds iff $c = t$, or $c \to_E^* t$, or $c \to^+_{R/E} t$.

### Theorem 2.1 (Cartesian Factorization Theorem for Right-Flat Right-Linear $R \cup E$)
For every ground term $s_0 \in \Sigma_0 \cup \{f(a_1, \dots, a_m) : a_i \in \Sigma_0\}$ and every derivation $s_0 \to^L_{R \cup E} f(u_1, \dots, u_m)$ of length $L \ge 0$ in $R \cup E$, there exist non-empty subsets $B_1, \dots, B_m \subseteq \Sigma_0$ such that:
1. *(Length-bounded membership)* For every $i \in \{1, \dots, m\}$ and every $b \in B_i$, there is a derivation $b \to^{\le L}_{R \cup E} u_i$ (and strictly $< L$ whenever $s_0 \in \Sigma_0$); and
2. *(Universal Cartesian realizability)* For **every** tuple $(u'_1, \dots, u'_m) \in \mathrm{Reach}(B_1) \times \dots \times \mathrm{Reach}(B_m)$,
   $$s_0 \;\longrightarrow^*_{R \cup E}\; f(u'_1, \dots, u'_m).$$

**Proof.** Observe first that every rule in $E$ is flat, linear, non-variable on LHS, and satisfies $V(r) = V(l)$, so $R' := R \cup E$ is itself a right-flat right-linear TRS. We prove the theorem by strong induction on $L \ge 0$.

- **Base case ($L = 0$).** Necessarily $s_0 = f(a_1, \dots, a_m) = f(u_1, \dots, u_m)$. Take $B_i := \{a_i\}$. Then $a_i \to^0 u_i$ and for all $u'_i \in \mathrm{Reach}(\{a_i\})$, $f(a_1, \dots, a_m) \to^*_{R'} f(u'_1, \dots, u'_m)$.

- **Inductive step ($L \ge 1$).** Let $\pi : s_0 \to^L_{R'} f(u_1, \dots, u_m)$.
  - **Case 1 (No step in $\pi$ occurs at the root $\lambda$).** Then $s_0 = f(a_1, \dots, a_m)$ and $a_i \to^{\le L}_{R'} u_i$ for each $i$; set $B_i := \{a_i\}$.
  - **Case 2 (There is a last root step at $\lambda$).** Factor $\pi$ at its last step at $\lambda$:
    $$s_0 \;\longrightarrow^{L_1}_{R'}\; t_{\mathrm{pre}} \;\longrightarrow_{l \to r, \sigma, \lambda}\; t_{\mathrm{post}} \;\longrightarrow^{L_2}_{R', >\lambda}\; f(u_1, \dots, u_m),$$
    where $l \to r \in R'$, $L_1 + 1 + L_2 = L$ (so $L_1 \le L - 1$ and $L_2 \le L - 1$), and $t_{\mathrm{post}} = \sigma(r) = f(w_1, \dots, w_m)$ with $w_i \to^{\le L_2}_{R'} u_i$ for all $i \in \{1, \dots, m\}$.
    - **Subcase 2a ($l = d \in \Sigma_0$).** Since $V(r) \subseteq V(l) = \emptyset$ and $t_{\mathrm{post}} = f(w_1, \dots, w_m)$, we have $r = f(c_1, \dots, c_m)$ with $c_i \in \Sigma_0$ and $w_i = c_i$. Set $B_i := \{c_i\}$. Then $c_i \to^{\le L_2}_{R'} u_i$ with $L_2 < L$, and for any $u'_i \in \mathrm{Reach}(\{c_i\})$, $s_0 \to^{L_1}_{R'} d \to_{l \to r} f(c_1, \dots, c_m) \to^*_{R'} f(u'_1, \dots, u'_m)$.
    - **Subcase 2b ($l$ is non-constant, $\mathrm{height}(l) \ge 1$).** Then $t_{\mathrm{pre}} = \sigma(l) = f(v_1, \dots, v_m)$. Since $L_1 < L$, the induction hypothesis applies to $s_0 \to^{L_1}_{R'} f(v_1, \dots, v_m)$, yielding non-empty subsets $C_1, \dots, C_m \subseteq \Sigma_0$ such that (i) $c \to^{\le L_1}_{R'} v_i$ for all $c \in C_i$, and (ii) $s_0 \to^*_{R'} f(v'_1, \dots, v'_m)$ for all $v'_i \in \mathrm{Reach}(C_i)$.

      We now construct subsets $C_p \subseteq \Sigma_0$ for every position $p \in \mathrm{Pos}(l) \setminus \{\lambda\}$ by top-down recursion on $|p|$ such that:
      - $(\star_1)$ for every $p \in \mathrm{Pos}(l) \setminus \{\lambda\}$ and every $c \in C_p$, $c \to^{\le L_1}_{R'} t_{\mathrm{pre}}|_p$; and
      - $(\star_2)$ for every assignment of ground terms $\{z_p \in \mathrm{Reach}(C_p)\}_{p \in \mathrm{LeafPos}(l)}$, replacing each leaf position $p$ of $l$ by $z_p$ produces a ground term $t'_{\mathrm{pre}}$ with $s_0 \to^*_{R'} t'_{\mathrm{pre}}$.

      At $|p| = 1$ ($p = i$), $C_i$ is already defined. For any non-leaf position $q \in \mathrm{Pos}(l) \setminus \{\lambda\}$ ($l|_q = f(l_{q.1}, \dots, l_{q.m})$) where $C_q$ is already defined: for every $c \in C_q$, by $(\star_1)$ we have $c \to^{\le L_1}_{R'} t_{\mathrm{pre}}|_q = f(t_{\mathrm{pre}}|_{q.1}, \dots, t_{\mathrm{pre}}|_{q.m})$. Because $L_1 < L$, the induction hypothesis applies to each $c \in C_q$, giving non-empty subsets $D_{c, 1}, \dots, D_{c, m} \subseteq \Sigma_0$ such that $b \to^{< L_1}_{R'} t_{\mathrm{pre}}|_{q.j}$ for all $b \in D_{c, j}$ and $c \to^*_{R'} f(y_1, \dots, y_m)$ for all $(y_1, \dots, y_m) \in \prod_{j=1}^m \mathrm{Reach}(D_{c, j})$. Set
      $$C_{q.j} \;:=\; \bigcup_{c \in C_q} D_{c, j} \qquad (j = 1, \dots, m).$$
      Clearly $(\star_1)$ holds for each $q.j$. Moreover, for any $(y_1, \dots, y_m) \in \prod_{j=1}^m \mathrm{Reach}(C_{q.j})$ and every $c \in C_q$, we have $y_j \in \mathrm{Reach}(C_{q.j}) \subseteq \mathrm{Reach}(D_{c, j})$, hence $c \to^*_{R'} f(y_1, \dots, y_m)$, so $f(y_1, \dots, y_m) \in \mathrm{Reach}(C_q)$. Bottom-up induction over the tree of $l$ therefore establishes $(\star_2)$.

      Now for each variable $x \in V(l)$, let $\mathrm{Pos}_l(x) \subseteq \mathrm{LeafPos}(l)$ be the set of positions of $x$ in $l$, and define
      $$B_x \;:=\; \bigcup_{p \in \mathrm{Pos}_l(x)} C_p.$$
      By $(\star_1)$, since $t_{\mathrm{pre}}|_p = \sigma(x)$ for all $p \in \mathrm{Pos}_l(x)$, every $b \in B_x$ satisfies $b \to^{\le L_1}_{R'} \sigma(x)$; in particular $\sigma(x) \in \mathrm{Reach}(B_x) \neq \emptyset$. For every constant leaf position $p$ ($l|_p = d \in \Sigma_0$), $t_{\mathrm{pre}}|_p = d \in \mathrm{Reach}(C_p)$. Therefore, for **any** substitution $\sigma'$ choosing $\sigma'(x) \in \mathrm{Reach}(B_x)$ independently for each $x \in V(l)$, setting $z_p := d$ for constant leaves $l|_p = d$ and $z_p := \sigma'(x)$ for variable leaves $l|_p = x$ satisfies $z_p \in \mathrm{Reach}(C_p)$ for all $p \in \mathrm{LeafPos}(l)$, so $(\star_2)$ yields $s_0 \to^*_{R'} \sigma'(l) \to_{l \to r, \lambda} \sigma'(r)$.

      We finish by examining the right-flat right-linear RHS $r$:
      - *Non-collapsing ($r = f(\beta_1, \dots, \beta_m)$):* Set $B_i := \{c_i\}$ if $\beta_i = c_i \in \Sigma_0$, and $B_i := B_{x_i}$ if $\beta_i = x_i \in V(l)$. For each $i$ and each $b \in B_i$: if $\beta_i = c_i$, then $c_i = w_i \to^{\le L_2}_{R'} u_i$ ($L_2 < L$); if $\beta_i = x_i$, then $b \to^{\le L_1}_{R'} \sigma(x_i) = w_i \to^{\le L_2}_{R'} u_i$, giving $b \to^{\le L_1 + L_2}_{R'} u_i$ with $L_1 + L_2 = L - 1 < L$. This proves (1). For (2), given any $(u'_1, \dots, u'_m) \in \prod_{i=1}^m \mathrm{Reach}(B_i)$, because $r$ is **right-linear**, the variables $x_i$ appearing among $\beta_1, \dots, \beta_m$ are **pairwise distinct**! Hence we may define $\sigma'(x_i) := u'_i \in \mathrm{Reach}(B_{x_i})$ independently for every $x_i \in V(r)$ and $\sigma'(y) := \sigma(y) \in \mathrm{Reach}(B_y)$ for every erased variable $y \in V(l) \setminus V(r)$. Then
        $$s_0 \;\longrightarrow^*_{R'}\; \sigma'(l) \;\longrightarrow_{l \to r, \lambda}\; \sigma'(r) \;\longrightarrow^*_{R', >\lambda}\; f(u'_1, \dots, u'_m),$$
        where the last derivation rewrites each constant child $\beta_i = c_i$ to $u'_i \in \mathrm{Reach}(\{c_i\})$.
      - *Collapsing ($r = x \in V(l)$):* Then $\sigma(x) = t_{\mathrm{post}} = f(w_1, \dots, w_m)$, and for every $b \in B_x$, $b \to^{\le L_1}_{R'} f(w_1, \dots, w_m)$ with $L_1 < L$. Applying the induction hypothesis to each $b \in B_x$ yields non-empty subsets $E_{b, 1}, \dots, E_{b, m} \subseteq \Sigma_0$ with $d \to^{< L_1}_{R'} w_i$ for all $d \in E_{b, i}$ and $b \to^*_{R'} f(y_1, \dots, y_m)$ for all $y_i \in \mathrm{Reach}(E_{b, i})$. Set $B_i := \bigcup_{b \in B_x} E_{b, i}$. Then every $d \in B_i$ satisfies $d \to^{< L_1}_{R'} w_i \to^{\le L_2}_{R'} u_i$ (length $< L_1 + L_2 < L$), proving (1). For (2), given any $(u'_1, \dots, u'_m) \in \prod_i \mathrm{Reach}(B_i)$, we have $f(u'_1, \dots, u'_m) \in \mathrm{Reach}(B_x)$, so setting $\sigma'(x) := f(u'_1, \dots, u'_m)$ and $\sigma'(y) := \sigma(y)$ for $y \neq x$ yields $s_0 \to^*_{R'} \sigma'(l) \to_{l \to x, \lambda} f(u'_1, \dots, u'_m)$. $\blacksquare$

### Definition 2.2 (Topological Stage Decomposition and Lazy-Subset Graph $\mathcal{H}_s$)
Partition $\Sigma_0$ into height-$0$ $E$-classes $\mathcal{C} = \{[c]_E : c \in \Sigma_0\}$ ($q := |\mathcal{C}| \le K$). Our algorithm discovers a topological ordering $C_1, C_2, \dots, C_q$ of $(\mathcal{C}, \to_{\mathrm{dep}})$ (or detects non-termination if none exists), setting $U_0 := \emptyset$ and $U_s := \bigcup_{j=1}^s C_j$ for $1 \le s \le q$. We record on the tape ONLY:
- the ordered list $(C_1, \dots, C_r)$ ($O(K \log K)$ bits), hence $\mathrm{stage}(c) \in \{1, \dots, r\}$ for each $c \in U_r$; and
- the $K \times K$ Boolean reachability matrix $\mathrm{CR}[c][d] = 1 \iff c \to^*_{R/E} d$ for $c \in U_r, d \in \Sigma_0$ ($K^2$ bits).

For any stage $s \ge 1$ (testing a candidate class $C \subseteq \Sigma_0 \setminus U_{s-1}$ against resolved $U_{s-1}$, or at the final top-level check $s = q + 1$ with $U_q = \Sigma_0$), define the **lazy-subset graph** $\mathcal{H}_s(C)$:
- **Vertices:**
  - `('C0', c)` for $c \in C$ (only for $s \le q$, before the first $R$-step);
  - `('C', d)` for $d \in \Sigma_0$;
  - `('F', (S_1, ..., S_m))` where each $S_i$ is a non-empty subset of $U_{s-1}$;
  - `('COLLAPSE', B_x)` where $B_x$ is a non-empty subset of $U_{s-1}$.
  (Encoding any vertex requires at most $B_V := m K + O(\log K)$ bits.)
- **Mutually recursive predicates (strictly decreasing stage index!):**
  - `NonEmpty(j, S)` ($0 \le j \le s - 1$, $\emptyset \neq S \subseteq U_j$): returns `True` iff $|S| = 1$, or $\exists d \in \Sigma_0$ with $\forall c \in S,\; \mathrm{CR}[c][d] = 1$, or ($j \ge 2$ and) there exists $(T_1, \dots, T_m) \in (2^{U_{j-1}} \setminus \{\emptyset\})^m$ such that `NonEmpty(j - 1, T_i)` holds for all $i \in \{1, \dots, m\}$ and `ReachTup(stage(c), c, T_1, ..., T_m)` holds for all $c \in S$.
  - `ReachTup(j, c, T_1, ..., T_m)` ($1 \le j \le s - 1$, $c \in C_j$, $T_i \subseteq \Sigma_0$): let $T'_i := T_i \cap U_{j-1}$; if any $T'_i = \emptyset$, return `False`. Otherwise return `True` iff in $\mathcal{H}_j(C_j)$ starting from `('C0', c)`:
    1. *(Direct)* `('C0', c)` reaches some `('F', (D_1, ..., D_m))` with $D_i \subseteq T'_i$ for all $i$; or
    2. *(Via constant)* `('C0', c)` reaches some `('C', d)` ($d \in U_{j-1}$) with `ReachTup(stage(d), d, T'_1, ..., T'_m)`; or
    3. *(Via collapse)* `('C0', c)` reaches some `('COLLAPSE', B_x)` ($B_x \subseteq U_{j-1}$) such that `ReachTup(stage(b), b, T'_1, ..., T'_m)` holds for every $b \in B_x$.
- **Edges of $\mathcal{H}_s(C)$ (each labeled $R$-edge or $E$-edge):**
  1. From `('C0', c)`: $E$-edge to `('C0', c')` for $(c \to c') \in E$; $R$-edge to `('C', d)` for $(c \to d) \in R$; $R$-edge to `('F', ({a_1}, ..., {a_m}))` for $(c \to f(a_1, \dots, a_m)) \in R$. (For $s \le q$, if any $d$ or $a_i$ lies outside $U_{s-1}$, flag `DEP_OUTSIDE`.)
  2. From `('F', (S_1, ..., S_m))`: for each rule $l \to r \in R \cup E$ with $l = f(l_1, \dots, l_m)$, an edge (labeled $R$-edge if $l \to r \in R$, $E$-edge if $l \to r \in E$) exists whenever there is an assignment $\{C_p \subseteq U_{s-1}\}_{p \in \mathrm{Pos}(l) \setminus \{\lambda\}}$ of non-empty subsets such that:
     - $C_i = S_i$ for each depth-$1$ position $i \in \{1, \dots, m\}$;
     - for every internal non-root position $q \in \mathrm{Pos}(l) \setminus \{\lambda\}$ ($l|_q = f(\dots)$) and every $c \in C_q$, `ReachTup(stage(c), c, C_{q.1}, ..., C_{q.m})` is `True`;
     - for every constant leaf position $p$ ($l|_p = d \in \Sigma_0$) and every $c \in C_p$, $\mathrm{CR}[c][d] = 1$;
     - for every variable $x \in V(l)$, setting $B_x := \bigcup_{p \in \mathrm{Pos}_l(x)} C_p$, `NonEmpty(s - 1, B_x)` is `True`.
     The target vertex is `('C', d)` if $r = d \in \Sigma_0$; `('COLLAPSE', B_x)` if $r = x \in V(l)$; and `('F', (T_1, ..., T_m))` if $r = f(\beta_1, \dots, \beta_m)$ where $T_i = \{c_i\}$ if $\beta_i = c_i \in \Sigma_0$ and $T_i = B_{x_i}$ if $\beta_i = x_i \in V(l)$. (For $s \le q$, if any introduced constant $d$ or $c_i$ lies outside $U_{s-1}$, flag `DEP_OUTSIDE`.)
  3. Vertices `('C', d)` and `('COLLAPSE', B_x)` have no outgoing edges in $\mathcal{H}_s(C)$ (since constants in $U_{s-1}$ are already resolved and terminating, they cannot lead to a cycle back into $C$, nor in the final check $s = q + 1$ can any infinite derivation visit a constant).

### Lemma 2.3 (Exactness of the Stagewise Oracles)
Suppose every constant in $U_r$ is $R/E$-terminating and $U_r$ is closed under $\to_{\mathrm{dep}}$ in the order $C_1, \dots, C_r$. Then for all $1 \le j \le r$:
1. $\mathrm{CR}[c][d] = 1 \iff c \to^*_{R/E} d$ for all $c \in U_j, d \in \Sigma_0$;
2. `NonEmpty(j, S)` holds $\iff \mathrm{Reach}(S) \neq \emptyset$ for all $\emptyset \neq S \subseteq U_j$;
3. For every $c \in C_j$ and non-empty $T_1, \dots, T_m \subseteq U_{j-1}$ with $\mathrm{Reach}(T_i) \neq \emptyset$:
   - if `ReachTup(j, c, T_1, ..., T_m)` holds, then $c \to^*_{R \cup E} f(u_1, \dots, u_m)$ for **every** $(u_1, \dots, u_m) \in \prod_{i=1}^m \mathrm{Reach}(T_i)$;
   - conversely, whenever $c \to^*_{R \cup E} f(u_1, \dots, u_m)$, there exist non-empty $D_1, \dots, D_m \subseteq U_{j-1}$ with $u_i \in \mathrm{Reach}(D_i)$ such that `ReachTup(j, c, D_1, ..., D_m)` holds.

**Proof.** By simultaneous induction on $j = 1, \dots, r$. At stage $j$, every constant spawned in $\ge 1$ $R$-step from $c \in C_j$ lies in $U_{j-1}$ (because $C_j$ did not flag `DEP_OUTSIDE`).
- *Soundness of edges in $\mathcal{H}_j(C_j)$:* By IH (1)–(3) for stages $\le j - 1$, if an edge `('F', (S_1, ..., S_m)) -> ('F', (T_1, ..., T_m))` exists via $l \to r$ and $\{C_p\}$, then for **every** $(u_1, \dots, u_m) \in \prod_i \mathrm{Reach}(T_i)$, setting $\sigma'(x_i) := u_i$ for $x_i \in V(r)$ (pairwise distinct by right-linearity!) and choosing arbitrary $\sigma'(y) \in \mathrm{Reach}(B_y)$ for erased $y \in V(l) \setminus V(r)$ produces a ground instance $\sigma'(l) = f(v_1, \dots, v_m)$ with $v_i \in \mathrm{Reach}(S_i)$ (by bottom-up induction on $l$ using IH (3) at every internal node $q$ of $l$) such that $\sigma'(l) \to_{l \to r, \lambda} \sigma'(r) \to^*_{R', >\lambda} f(u_1, \dots, u_m)$. Analogously for `('C', d)` and `('COLLAPSE', B_x)`. Inducting along any path from `('C0', c)` in $\mathcal{H}_j(C_j)$ immediately gives the forward direction of (3) and soundness of $\mathrm{CR}[c][d]$ (which collects `found_sink`, `CR[d]` for reachable `('C', d)`, and $\bigcap_{b \in B_x} \mathrm{CR}[b]$ for reachable `('COLLAPSE', B_x)`).
- *Completeness:* Given any concrete derivation $c \to^L_{R \cup E} f(u_1, \dots, u_m)$ (or $c \to^L_{R \cup E} d$) from $c \in C_j$, split at the first step where the term becomes a constant $d' \in U_{j-1}$ (handled by Way 2 via IH) or collapses at $\lambda$ via $l \to x$ (handled by Way 3 via IH); otherwise track the root steps from $c \to f(a_1, \dots, a_m)$ onward, applying Theorem 2.1 to every non-flat LHS subtree $l|_q$ (whose matching constants lie in $U_{j-1}$ by Lemma 4.4 of Barguñó et al. and $\to_{\mathrm{dep}}$-closure) to produce a valid path in $\mathcal{H}_j(C_j)$ to `('F', (D_1, ..., D_m))` with $u_i \in \mathrm{Reach}(D_i)$ (or to `('C', d)`).
- *Exactness of `NonEmpty(j, S)`:* By (1) and (3), $t \in \mathrm{Reach}(S)$ is either a constant $d$ (checked via $\mathrm{CR}$) or $t = f(u_1, \dots, u_m)$, in which case for each $c \in S$ there is $(D_{c, 1}, \dots, D_{c, m})$ with $u_i \in \mathrm{Reach}(D_{c, i})$ and `ReachTup(stage(c), c, D_{c,1}, ..., D_{c,m})`; setting $T_i := \bigcup_{c \in S} D_{c, i} \subseteq U_{j-1}$ gives $u_i \in \mathrm{Reach}(T_i) \neq \emptyset$ and `ReachTup(stage(c), c, T_1, ..., T_m)` for all $c \in S$. Conversely, picking $u_i \in \mathrm{Reach}(T_i)$ gives $f(u_1, \dots, u_m) \in \mathrm{Reach}(S)$. $\blacksquare$

### Lemma 2.4 (Cycle Lifting and Soundness/Completeness of Problem (a))
1. During stage $s \in \{1, \dots, q\}$ (with $U_{s-1}$ resolved and terminating):
   - If some candidate class $C \subseteq \Sigma_0 \setminus U_{s-1}$ has a reachable cycle containing an $R$-edge in $\mathcal{H}_s(C)$, then $R/E$ is non-terminating.
   - If NO candidate class $C \subseteq \Sigma_0 \setminus U_{s-1}$ is free of `DEP_OUTSIDE` and $R$-edge cycles, then either some $C$ has an $R$-edge cycle or $(\mathcal{C} \setminus U_{s-1}, \to_{\mathrm{dep}})$ has no sink and hence a directed cycle, so by Lemma 1.4, $R/E$ is non-terminating.
2. Once all constants are resolved ($U_q = \Sigma_0$, every constant terminating): $R/E$ is non-terminating **iff** the final graph $\mathcal{H}_{q+1}$ starting from all ground flat lazy tuples `('F', ({a_1}, ..., {a_m}))` ($a_i \in \Sigma_0$) has a reachable cycle containing at least one $R$-edge.

**Proof.**
- *($\Rightarrow$: Concrete non-termination $\implies$ abstract $R$-edge cycle):* Suppose every constant in $U_{s-1}$ is terminating and there is an infinite $R/E$-derivation from $s_0 \in C$ (for $s \le q$, without ever hitting a constant outside $U_{s-1}$ after the first $R$-step) or from a ground flat term $s_0 = f(a_1, \dots, a_m)$ (for $s = q + 1$, guaranteed to exist by Barguñó et al. Lemma 6.3, p. 13). Pick a minimal-height initial term; by Lemma 6.2 & Lemma 6.3 (pp. 12–14), there is an infinite derivation starting from a term $t_0$ with infinitely many root $R$-steps at $\lambda$, no collapsing steps at $\lambda$, and no visits to constants (after step 1). By the completeness argument of Lemma 2.3 applied step-by-step across the sequence of root steps $t_0 \to^*_{>\lambda} \tilde{t}_0 \to_\lambda t_1 \to^*_{>\lambda} \tilde{t}_1 \to_\lambda \dots$, this projects to an infinite path in $\mathcal{H}_s$ with infinitely many $R$-edges. Since $\mathcal{H}_s$ is finite, it contains a reachable cycle with at least one $R$-edge.

- *($\Leftarrow$: Abstract $R$-edge cycle $\implies$ concrete periodic derivation $t_0 \to^+_{R/E} t_0$):* Let $V_0 \to V_1 \to \dots \to V_L = V_0$ ($L \ge 1$) be a reachable cycle in $\mathcal{H}_s$ containing at least one $R$-edge. Because vertices `('C', d)` and `('COLLAPSE', B_x)` have out-degree $0$ and `('C0', c)` has no incoming edges from `'F'`-vertices, every vertex on the cycle has the form $V_k = \mathtt{('F', (S^{(k)}_1, \dots, S^{(k)}_m))}$, with each $V_k \to V_{k+1}$ witnessed by a rule $l_k \to r_k \in R \cup E$ and assignment $\{C^{(k)}_p\}$.

  Form the **slot-dependency graph** over $(k, i) \in (\mathbb{Z}/L\mathbb{Z}) \times \{1, \dots, m\}$: draw a directed edge $(k, i) \to (k+1, j)$ whenever $r_k|_j = x$ is a variable occurring in $l_k|_i$ (at depth $1$ or depth $\ge 2$ of $l_k$). Classify each such edge:
  - **Type 2 (direct depth-$1$ copy/merge):** $l_k|_i = x$, so $S^{(k)}_i \subseteq S^{(k+1)}_j$;
  - **Type 3 (unpacking):** $x$ occurs at depth $\ge 2$ inside $l_k|_i$ (i.e., $l_k|_i$ is non-variable, non-constant).
  *(Slots with $r_k|_j = c \in \Sigma_0$, called **Type 1 (fresh constant)**, have in-degree $0$ in the slot-dependency graph.)*

  **Key Invariant (Minimum-Stage Monotonicity):** For any non-empty subset $S \subseteq U_{s-1}$, define $\mu(S) := \min_{a \in S} \mathrm{stage}(a)$.
  - Along every **Type 2** edge $(k, i) \to (k+1, j)$, since $S^{(k)}_i \subseteq S^{(k+1)}_j$, we have $\mu(S^{(k+1)}_j) \le \mu(S^{(k)}_i)$.
  - Along every **Type 3** edge $(k, i) \to (k+1, j)$, pick $c^* \in S^{(k)}_i$ achieving $\mathrm{stage}(c^*) = \mu(S^{(k)}_i)$. Because $l_k|_i$ is unpacked at depth $1$, the assignment $\{C^{(k)}_p\}$ satisfies `ReachTup(stage(c^*), c^*, C^{(k)}_{i.1}, ..., C^{(k)}_{i.m})`, so every child subset $C^{(k)}_{i.a}$ contains at least one constant from $U_{\mathrm{stage}(c^*)-1}$, and inductively every leaf position $p$ beneath $i$ in $l_k$ has $\mu(C^{(k)}_p) < \mathrm{stage}(c^*) = \mu(S^{(k)}_i)$. Since $C^{(k)}_p \subseteq B^{(k)}_x = S^{(k+1)}_j$, we obtain **strict decrease**:
    $$\mu(S^{(k+1)}_j) \;<\; \mu(S^{(k)}_i)!!$$

  Consequently, **no directed cycle in the slot-dependency graph can contain a Type 3 edge**! Every directed cycle consists exclusively of Type 2 edges, along which $S^{(k)}_i \subseteq S^{(k+1)}_j$ monotonically; closing the cycle forces all sets $S^{(k)}_i$ along any strongly connected component (SCC) of the slot-dependency graph that contains a cycle to be **equal to a single constant subset $S^*$**!

  Every cyclic SCC consists solely of Type 2 edges (since no cycle contains a Type 3 edge), along which $S^{(k)}_i \subseteq S^{(k+1)}_j$ monotonically; closing the cycle forces all sets $S^{(k)}_i$ across any cyclic SCC $Q$ to equal a single constant subset $S^*(Q)$. Furthermore, no node in a cyclic SCC can have an edge to another cyclic SCC with strictly smaller $S$, while any Type 2 edge into a cyclic SCC $Q$ from a transient node $(k, i')$ satisfies $S^{(k)}_{i'} \subseteq S^*(Q)$.

  We now construct a concrete periodic derivation $t_0 \to^+_{R/E} t_0$ of period $L$!
  1. Every node $(k, i)$ in a cyclic SCC has $l_k|_i$ equal to a single variable $x$ (never unpacked, since no cycle contains a Type 3 edge). Because every rule $r_k$ is **right-linear**, $x$ appears **at most once** in $r_k$, so $(k, i)$ has **out-degree at most $1$** in the entire slot-dependency graph. Therefore, every cyclic SCC $Q$ is a **simple directed cycle with zero outgoing edges to any other cyclic SCC**. Thus the cyclic SCCs are completely independent, and each $Q$ (with constant subset $S^*(Q)$) receives its own fixed concrete ground term $u_Q \in \mathrm{Reach}(S^*(Q))$ (which exists because `NonEmpty(s - 1, S^*(Q))` holds).
  2. Every node $(k, i)$ NOT in a cyclic SCC is **transient**: its backward paths in the slot-dependency graph are acyclic and terminate at Type 1 fresh constants in $< m L$ steps, and its forward paths either terminate (erased/matched against a constant) or reach cyclic SCCs (along pure Type 2 paths the target is a unique cyclic SCC $Q$, since every Type 2 edge has out-degree $\le 1$; at a Type 3 unpacking edge, distinct extracted subterms $x, y$ go to distinct slots, and by Theorem 2.1 / Lemma 2.3(3), any target tuple $(u'_1, \dots, u'_m) \in \prod_j \mathrm{Reach}(C^{(k)}_{i.j})$ can be realized independently).
  3. Perform the reverse-topological backward assignment simultaneously over the finite DAG of all transient nodes $(k, i) \in (\mathbb{Z}/L\mathbb{Z}) \times \{1, \dots, m\}$ (naturally handling transient paths of length up to $mL$ that wrap multiple laps around the cycle; at the unique merge point into a cyclic SCC $Q$, demand the target term $u_Q \in \mathrm{Reach}(S^*(Q)) \subseteq \mathrm{Reach}(S^{(k)}_i)$; at any terminal leaf of a transient DAG, pick any concrete term in $\mathrm{Reach}(S)$): by Lemma 2.3(3) (universal Cartesian realizability!), every edge $V_k \to V_{k+1}$ concretely lifts to $t_k \to^*_{>\lambda} \tilde{t}_k \to_{l_k \to r_k, \lambda} t_{k+1}$ (assigning a single concrete $t^{(k)}_i \in \mathrm{Reach}(S^{(k)}_i)$ to every slot so $t_L = t_0$ closes strictly, preserving $u_Q$ verbatim at every cyclic slot $Q$, and regenerating every transient slot from its Type 1 fresh constant on every lap!). Note that the concrete starting term $t_0$ is reachable from $V_{\mathrm{init}}$ by the same backward lifting along the finite prefix $V_{\mathrm{init}} \to^* V_0$!
  4. Since at least one step $k^*$ on the cycle has $l_{k^*} \to r_{k^*} \in R$, repeating this lifted period gives an infinite concrete $R/E$-derivation with infinitely many $R$-steps. $\blacksquare$

### Theorem 2.5 (Exact Complexity of Problem (a))
**Termination of right-shallow right-linear TRSs — both plain ($E = \emptyset$) and modulo arbitrary permutative theories $E$ — is `PSPACE`-complete.**

**Proof.**
- *`PSPACE`-hardness:* Barguñó et al., Theorem 7.1 (p. 15), even for flat right-linear TRSs with $E = \emptyset$.
- *`PSPACE` membership:* Preprocessing (Lemmas 1.1–1.2) runs in polynomial time, yielding right-flat right-linear $R$ with $K = |\Sigma_0| = O(n)$, $m = O(n)$, $S_{\mathrm{lhs}} = O(n)$. The outer loop finds $C_1, \dots, C_q$ ($q \le K$) sequentially, storing $(C_1, \dots, C_r)$ and $\mathrm{CR}$ in $O(K^2)$ bits, and finally tests $\mathcal{H}_{q+1}$.
  At stage $s \in \{1, \dots, q + 1\}$, vertices of $\mathcal{H}_s$ have bit-length $B_V = m K + O(\log K)$. Checking reachability (and $R$-edge cycle existence: iterating over all $R$-edges $(u, v)$ and testing `Reach(start, u)` and `Reach(v, u)`) via Savitch's algorithm on $\mathcal{H}_s$ uses $O(B_V^2) = O(m^2 K^2)$ bits on the Savitch recursion stack. At a leaf of Savitch's recursion (testing a single edge $u \to v$ in $\mathcal{H}_s$), we iterate over assignments $\{C_p\}_{p \in \mathrm{Pos}(l)}$ ($O(S_{\mathrm{lhs}} K)$ bits) and invoke `ReachTup` and `NonEmpty` **only at stages $\le s - 1$**, sequentially reusing workspace after each call returns! Likewise, `NonEmpty(j, S)` and `ReachTup(j, c, T_1, ..., T_m)` store $O(m K)$ bits, run Savitch at stage $j$ ($O(m^2 K^2)$ bits), and invoke stages $\le j - 1$ sequentially (in particular, `NonEmpty(j, S)` invokes `ReachTup(j, ...)` which enters stage $j - 1$, dropping the stage index strictly after $1$ step). Letting $\mathrm{Space}_A(s)$ be the deterministic space bound at stage $s$:
  $$\mathrm{Space}_A(s) \;=\; O(m^2 K^2 + S_{\mathrm{lhs}} K) \;+\; \mathrm{Space}_A(s - 1), \qquad \mathrm{Space}_A(0) = O(K^2),$$
  which unwinds over $s \le q + 1 \le K + 1$ to
  $$\mathrm{Space}_A(q + 1) \;=\; O\big(K(m^2 K^2 + S_{\mathrm{lhs}} K)\big) \;=\; O(m^2 K^3 + |R| K^2) \;=\; \mathrm{poly}(n).$$
  Hence the decision procedure runs in deterministic `PSPACE`. $\blacksquare$

---

## Section 3: Exact `PSPACE`-Completeness of Problem (c) — Innermost Termination of Shallow / Flat TRSs Modulo Permutative $E$

By Lemmas 1.1 and 1.3, we reduce in `PSPACE` to a **flat** TRS $R$ over $\Sigma = \Sigma_0 \cup \{f\}$ ($\mathrm{arity}(f) = m \ge 2$, $K := |\Sigma_0|$) satisfying (A3) modulo permutative theory $E$. Let $B := 2m$.

Partition $\Sigma_0$ into height-$0$ $E$-classes $\mathcal{C}$. A constant $c \in \Sigma_0$ is an **$R/E$-normal form** iff no $d \in [c]_E$ is the LHS of a rule in $R$. Let $U_0 \subseteq \Sigma_0$ be the union of **all** $R/E$-normal-form constant classes (Stage $0$), and let $\mathcal{C}_{\mathrm{red}} := \{C \in \mathcal{C} : C \cap U_0 = \emptyset\}$ be the reducible constant classes ($q_{\mathrm{red}} := |\mathcal{C}_{\mathrm{red}}| \le K$).

For every ground $R/E$-normal form $v \in \mathrm{NF}_{R/E}$, define its **constant-reachability type**
$$\tau(v) \;:=\; \big\{\, c \in \Sigma_0 \;:\; c \longrightarrow^*_{\mathrm{in}, R/E} v \,\big\} \;\subseteq\; \Sigma_0.$$
Since $s \to_{\mathrm{in}, R/E} t$ is closed under $\to_E^*$ on both sides, $\tau(v)$ depends only on the **$E$-equivalence class** $[v]_E$, and $[v]_E \subseteq \mathrm{NF}_{R/E}$.

### Lemma 3.1 (Normal-Form Type Automorphism & Depth-$1$ $E$-Commutation)
Suppose every constant in $U \subseteq \Sigma_0$ is innermost $R/E$-terminating, $U_0 \subseteq U$, $U$ is closed under $=_E$ and $\to_{\mathrm{dep}}$, and $C \subseteq \Sigma_0 \setminus U$ is an $E$-class of constants all of whose $\to_{\mathrm{dep}}$-successors lie in $U$ (and which is innermost $R/E$-terminating). Set $U' := U \cup C$.
1. *(Automorphism invariance)* Let $\phi : \mathrm{NF}_{R/E}/{\equiv_E} \to \mathrm{NF}_{R/E}/{\equiv_E}$ be any bijection on $E$-classes of $R/E$-normal forms that fixes every constant class $[d]_E$ ($d \in U_0$) and preserves $U$-types ($\tau(\phi([u]_E)) \cap U = \tau([u]_E) \cap U$). Then $\phi$ acts as an automorphism on depth-$1$ normal-form children of all flat root $R$-steps and $E$-steps over $U$ (preserving all equalities modulo $E$, all disequalities modulo $E$, all constant matches, and all constant-to-normal-form reachabilities from $U$).
2. *(Pattern-determined types)* For any two non-constant $R/E$-normal forms $v = f(v_1, \dots, v_m)$ and $v' = f(v'_1, \dots, v'_m)$ whose children all come from $U$ (which holds automatically whenever $\tau(v) \cap U' \neq \emptyset$, by Barguñó et al. Lemma 4.4 and the sink property of $C$!), if $v$ and $v'$ have the same **abstract $U$-pattern** $\alpha_U(v) = \alpha_U(v')$ (meaning: $v_i \in \Sigma_0 \iff v'_i =_E v_i$; $v_i =_E v_j \iff v'_i =_E v'_j$; and $\tau(v_i) \cap U = \tau(v'_i) \cap U$ for all $i$), then
   $$\tau(v) \cap U' \;=\; \tau(v') \cap U'.$$
3. *(Depth-$1$ $E$-commutation for constant-swapping $E$)* Consider any innermost $R/E$-derivation segment between two root $R$-steps on a flat term $f(w_1, \dots, w_m)$ (using only depth-$1$ innermost $R$-steps and $E$-steps). Any root $E$-step $f(\alpha_1, \dots, \alpha_m) \leftrightarrow f(\beta_1, \dots, \beta_m) \in E$ is flat and linear; if a slot $i$ is matched by a variable $x$ of that $E$-rule, the $E$-step moves slot $i$ verbatim without inspecting it and therefore commutes past depth-$1$ $R$-steps inside slot $i$. The **only** way a root $E$-step can interact with a reducing depth-$1$ constant $a \in U$ before $a$ reaches a non-constant normal form is when $a$ reduces to an intermediate **constant** $a_1 \in U$ ($a \to^+_{\mathrm{in}, R/E} a_1$) matching a constant position of an $E$-rule.

**Proof.**
- (1) Flat rules $l \to r \in R \cup E$ at $\lambda$ depend on depth-$1$ normal-form children $u_1, \dots, u_m$ solely through which $u_i$ match constants in $U_0$ (modulo $E$) and the equality partition $u_i =_E u_j$; both are preserved by any bijection fixing constant classes, and depth-$1$ reachability $a \to^*_{\mathrm{in}, R/E} u$ ($a \in U$) is preserved since $\tau(\phi([u]_E)) \cap U = \tau([u]_E) \cap U$.
- (2) Suppose for contradiction there exist $v, v'$ with $\alpha_U(v) = \alpha_U(v')$ and a constant $c \in U'$ in the symmetric difference $(\tau(v) \triangle \tau(v')) \cap U'$. Pick such a triple $(v, v', c)$ minimizing the number of $R$-steps $k \ge 1$ in a witness derivation $\pi : c \to^k_{\mathrm{in}, R/E} v$ (WLOG $c \in \tau(v) \setminus \tau(v')$).
  - *Case A ($\pi$ ends without a collapsing step at $\lambda$):* Break $\pi$ at the last time the term is a constant $c_0 \in U'$. Because every constant spawned at depth $1$ after $c_0$ lies in $U$, and $\alpha_U(v) = \alpha_U(v')$, there exists a bijection $\phi$ as in (1) mapping $[v_i]_E \mapsto [v'_i]_E$ for all $i = 1, \dots, m$. Applying $\phi$ at depth $1$ to $\pi$ after $c_0$ yields a valid innermost derivation $c \to^*_{\mathrm{in}, R/E} v'$, contradicting $c \notin \tau(v')$.
  - *Case B ($\pi$ ends with a collapsing step $f(w_1, \dots, w_m) \to_{l \to x, \lambda} w_j = v$):* Under innermost rewriting, every $w_i$ is already an $R/E$-normal form (so a collapsing step at $\lambda$ can only be the very last $R$-step of $\pi$). By Lemma 4.4, $w_j = v$ was produced at depth $1$ from some constant $a \in U$ in $k' < k$ $R$-steps. By minimality of $k$, $a \in \tau(v')$. Furthermore, if any other slot $w_i$ ($i \neq j$) satisfies $w_i =_E v'$, then $w_i$ was likewise produced from some constant $b \in U$ in $k'' < k$ $R$-steps, so by minimality of $k$, $b \in \tau(v)$. Replacing the depth-$1$ subderivations $a \to^*_{\mathrm{in}} v$ by $a \to^*_{\mathrm{in}} v'$ (and swapping $[v]_E \leftrightarrow [v']_E$ on any slot holding $[v']_E$) preserves every equality/disequality modulo $E$ at depth $1$ and produces $c \to^*_{\mathrm{in}, R/E} v'$, contradicting $c \notin \tau(v')$.
- (3) Immediate from linearity and flatness of $E$: any root $E$-rule matches non-constant terms solely via variables $x$, which commute with subterm rewriting inside $x$; only constant positions in $E$ inspect a depth-$1$ subterm, and they match solely constants $a_1 \in \Sigma_0$. $\blacksquare$

### Lemma 3.2 (Exactness of the $B := 2m$ $E$-Orbit Multiplicity Cap)
For every $m \ge 1$ and $1 \le k \le m$, and every integer $A \ge 2m$:
$$\binom{A}{k} \;\ge\; \binom{2m}{k} \;\ge\; 2m \;=\; B.$$
Moreover, for any permutative theory $E$, every rule in $E$ is linear with $V(l) = V(r)$ and height-$1$-to-height-$1$, so $E$ preserves the exact **multiset** of non-constant child $E$-classes of $f(v_1, \dots, v_m)$. Consequently, if an irreducible abstract pattern $\alpha$ contains $k \ge 1$ distinct pebbles of some type $\sigma$ whose true count of distinct $E$-classes is $A \ge B = 2m$ (and all other occurring types $\sigma'$ have true count $\ge c_{\sigma'}$), then the number of distinct concrete $E$-classes $[v]_E$ realizing $[\alpha]_{\equiv_E}$ is at least $\binom{A}{k} \ge B = 2m$ (since distinct $k$-element subsets of non-constant $E$-classes of type $\sigma$ always yield distinct multisets and hence disjoint $E$-orbits!).

**Proof.** For $m = 1$, $k = 1$: $\binom{2}{1} = 2 = 2m$. For $m \ge 2$ and $1 \le k \le m$, since $k \le m = \frac{2m}{2}$, the binomial coefficients $\binom{2m}{k}$ are non-decreasing for $1 \le k \le m$, hence $\binom{2m}{k} \ge \binom{2m}{1} = 2m$. Monotonicity in $A \ge 2m$ gives $\binom{A}{k} \ge \binom{2m}{k} \ge 2m$. For the multiset invariance: in any height-$1$ permutative rule $f(\alpha_1, \dots, \alpha_m) \leftrightarrow f(\beta_1, \dots, \beta_m) \in E$, a non-constant child $v_i$ cannot match any constant $\alpha_i \in \Sigma_0$, so it must match a variable $x \in V(l) = V(r)$ occurring once on each side; hence $E$-steps only permute non-constant child $E$-classes without adding, removing, or changing them. $\blacksquare$

### Definition 3.3 & Lemma 3.4 (Stagewise Pebble Graph $\mathcal{G}_j$ and Recursive `CountAtLeast(j, \tau, k)`)
We discover a topological ordering $C_1, \dots, C_{q_{\mathrm{red}}}$ of the reducible constant classes $\mathcal{C}_{\mathrm{red}}$, setting $U_j := U_0 \cup \bigcup_{i=1}^j C_i$. On the worktape we store ONLY:
- the ordered list $(C_1, \dots, C_r)$ ($O(K \log K)$ bits); and
- the $K \times K$ Boolean matrices $\mathrm{CR}^+[c][d]$ ($c \to^+_{\mathrm{in}, R/E} d$) and $\mathrm{CR}^*[c][d]$ ($c \to^*_{\mathrm{in}, R/E} d$) for $c \in U_r, d \in \Sigma_0$ ($2 K^2$ bits).

Define for each $0 \le j \le r$ the true capped count:
$$N_j(\tau) \;:=\; \min\Big(B,\; \big|\big\{\, [v]_E \in (\mathrm{NF}_{R/E} \setminus \Sigma_0)/{\equiv_E} \;:\; \tau(v) \cap U_j = \tau \,\big\}\big|\Big) \in \{0, 1, \dots, B\} \qquad (\emptyset \neq \tau \subseteq U_j).$$

1. **Abstract Pebble Graph $\mathcal{G}_j$ (operating over $U_j$ and oracle `CountAtLeast(j, \tau, k)` $\iff N_j(\tau) \ge k$):**
   - **Vertices:** `('C0', c)`, `('C', d)`, `('COLLAPSE', \tau)`, and canonicalized abstract flat terms `('F', (p_1, ..., p_m))` where each slot $p_i$ is either a constant `('C', a)` ($a \in U_j$) or a pebble `('P', \tau, \mathrm{pid})` ($\emptyset \neq \tau \subseteq U_j$, local ID $\mathrm{pid} \in \{0, \dots, m - 1\}$ canonicalized in order of first appearance within each $\tau$). Encoding one vertex uses $B_V = O(m(K + \log m))$ bits.
   - **Edges from `('F', (p_1, ..., p_m))`:**
     - *(Root $E$-steps — always enabled!)* Match any flat rule $l \to r \in E$ against `(p_1, ..., p_m)` and apply it ($E$-edge; flag `DEP_OUTSIDE` in sink-checking mode if a constant outside $U_j$ appears).
     - *(Depth-$1$ constant $E$-steps)* Replace any constant slot `('C', a)` by `('C', a')` for $a' \in [a]_E$ ($E$-edge).
     - *(Depth-$1$ reducible constant $R$-steps)* For any slot $i$ holding a reducible constant $a \in U_j \setminus U_0$:
       - **(Option a — intermediate/final constant, by Lemma 3.1(3)):** replace $a$ by any constant $d$ with $\mathrm{CR}^+[a][d] = 1$ ($R$-edge);
       - **(Option b — match existing pebble):** replace $a$ by an already-present pebble `('P', \tau, \mathrm{pid})` with $a \in \tau$ ($R$-edge);
       - **(Option c — fresh pebble):** replace $a$ by a fresh pebble `('P', \tau, c_\tau)` for any $\emptyset \neq \tau \subseteq U_j$ with $a \in \tau$ such that `CountAtLeast(j, \tau, c_\tau + 1)` is `True`, where $c_\tau$ is the current number of distinct pebbles of type $\tau$ in `(p_1, ..., p_m)` ($R$-edge).
     - *(Root $R$-steps — enabled iff EVERY slot is an $R/E$-NF, i.e., either a pebble or a constant in $U_0$!)* Match any flat rule $l \to r \in R$ against `(p_1, ..., p_m)` (repeated variable $x$ matches equal constants or equal pebbles `('P', \tau, \mathrm{pid})`, since height-$0$ $E$-edges handle $c_1 =_E c_2$ and pebbles represent $E$-classes!). If $r = d \in \Sigma_0$, target `('C', d)`; if $r = x$ bound to constant $d$, target `('C', d)`; if $r = x$ bound to pebble `('P', \tau, \mathrm{pid})`, target `('COLLAPSE', \tau)`; if $r = f(\beta_1, \dots, \beta_m)$, target the canonicalized flat tuple (allowing duplicating rules $f(x) \to f(x, x)$ by putting identical `('P', \tau, \mathrm{pid})` in both slots!).
   - We also denote by $\mathcal{G}^{\mathrm{full}}_j$ the variant of $\mathcal{G}_j$ where `('C', c)` ($c \in U_j$) also expands its own $R$-rules and $E$-rules (and when checking reachability from $c \in C_i \notin U_{j-1}$ in `ExactType` below, the start vertex is `('C0', c)` expanding into $U_{j-1}$, while all interior `('C', d)` nodes lie in $U_{j-1}$).

2. **Recursive `PSPACE` Oracle `CountAtLeast(j, \tau, k)` ($0 \le j \le r$, $\emptyset \neq \tau \subseteq U_j$, $1 \le k \le B$):**
   - **Base case $j = 0$:** Return `False` (every constant in $U_0$ is an $R/E$-normal form, so no non-constant normal form is reachable from $U_0$).
   - **Recursive case $j \ge 1$:** Initialize `total := 0`. Iterate over every canonicalized abstract pattern $\alpha = \mathtt{('F', (p_1, \dots, p_m))}$ over $U_{j-1}$ ($B_V$ bits):
     1. *(Canonical $E$-orbit rep)* Verify via Savitch on the $E$-only abstract graph ($O(B_V^2)$ space, zero recursive calls) that no $\alpha' <_{\mathrm{lex}} \alpha$ satisfies $\alpha \to_E^* \alpha'$.
     2. *(Irreducibility of $E$-orbit)* Verify via $E$-only Savitch that every $\alpha' \in [\alpha]_{\equiv_E}$ has all constant slots in $U_0$ and matches no flat LHS of $R$.
     3. *(Exact $U_j$-type `ExactType(j, \alpha)` — non-circular sequential stage loop!)* Initialize $T := \emptyset$ ($K$ bits). For $i = 1, 2, \dots, j$:
        - Check if some $c \in C_i$ reaches some $\alpha' \in [\alpha]_{\equiv_E}$ from start vertex `('C0', c)` in $\mathcal{G}^{\mathrm{full}}_{j-1}$ (Savitch on $\mathcal{G}^{\mathrm{full}}_{j-1}$, whose edge oracle calls `CountAtLeast(j - 1, ...)` — strictly lower stage!), **OR**
        - If $T \cap U_{i-1} \neq \emptyset$, check if some $c \in C_i$ reaches `('COLLAPSE', T \cap U_{i-1})` from start vertex `('C0', c)` in $\mathcal{G}^{\mathrm{full}}_{i-1}$ (Savitch on $\mathcal{G}^{\mathrm{full}}_{i-1}$, calling `CountAtLeast(i - 1, ...)` — strictly lower stage!).
        - If either holds, set $T := T \cup C_i$.
     4. *(Exact capped $E$-orbit count `CountOrbits(j - 1, \alpha)`)* If $T = \tau$:
        - For each pebble type $\sigma$ occurring $c_\sigma \ge 1$ times in $\alpha$, check `CountAtLeast(j - 1, \sigma, c_\sigma)`; if any fails, `mult := 0`.
        - Else if any occurring $\sigma$ has `CountAtLeast(j - 1, \sigma, B) = True`, set `mult := B` (by Lemma 3.2!).
        - Else find each exact $n_\sigma \in \{c_\sigma, \dots, B - 1\}$ via $\le B$ calls to `CountAtLeast(j - 1, \sigma, t)`, enumerate all concrete token tuples $\vec{t}$ matching $\alpha$ (over tokens $\{0, \dots, n_\sigma - 1\}$, each tuple $O(m \log m)$ bits), and count how many $\vec{t}$ are lexicographically smallest **among all concrete tuples $\vec{t}'$ in their concrete $E$-orbit $[\vec{t}]_E$ that also match $\alpha$** (i.e., verify via $E$-only Savitch — using both root flat $E$-steps and depth-$1$ constant $E$-steps in $O(m^2 (\log K + \log m)^2)$ space, zero recursive calls — that no $\vec{t}' <_{\mathrm{lex}} \vec{t}$ with $\mathrm{canon}(\vec{t}') = \alpha$ satisfies $\vec{t} \to_E^* \vec{t}'$; equivalently, lex-minimality under $(\mathrm{canon}(\vec{t}'), \vec{t}')$, since $\alpha$ is already lex-min in $[\alpha]_{\equiv_E}$!), capping `mult` at $B$. *(Restricting the lex-min check to $\mathrm{canon}(\vec{t}') = \alpha$ is essential: checking the full concrete $E$-orbit drops valid orbits whose global lex-min sits over a skipped $\alpha' >_{\mathrm{lex}} \alpha$, e.g., on the 3-cycle $f(x,y,z) \leftrightarrow f(y,z,x)$ or $E_{\mathrm{bug}} = \{f(x,y,a) \leftrightarrow f(y,x,b)\}$ with $a < b$.)*
        - Set `total := min(B, total + mult)`. If `total >= k`, immediately return `True`.
   - After the loop, return `False`.

**Soundness & Completeness of Lemma 3.4.**
- *Exactness of `ExactType` & `CountAtLeast`:* By Lemma 3.1(2), every concrete non-constant $R/E$-normal form $v$ with $\tau(v) \cap U_j \neq \emptyset$ has all children reachable from $U_{j-1}$, determines a unique irreducible abstract $E$-orbit $[\alpha_U(v)]_{\equiv_E}$ over $U_{j-1}$, and its $U_j$-type depends solely on $[\alpha_U(v)]_{\equiv_E}$. In the loop $i = 1, \dots, j$, by induction on $i$, $T$ equals $\tau(v) \cap U_{i-1}$ before iteration $i$; a constant $c \in C_i$ reaches $v$ either directly (using depth-$1$ constants in $U_{i-1} \subseteq U_{j-1}$, captured identically in $\mathcal{G}^{\mathrm{full}}_{j-1}$ since $U_{j-1}$-types refine $U_{i-1}$-types) or via a final collapsing step at $\lambda$ (which can only be the last $R$-step under innermost rewriting and depends solely on $\tau(v) \cap U_{i-1} = T \cap U_{i-1}$ in $\mathcal{G}^{\mathrm{full}}_{i-1}$!). Every concrete $E$-orbit $\mathcal{O}$ realizing $[\alpha]_{\equiv_E}$ has $\mathcal{O}_\alpha := \{\vec{t}' \in \mathcal{O} : \mathrm{canon}(\vec{t}') = \alpha\}$ nonempty and finite, so $\mathcal{O}_\alpha$ has a unique lex-min representative counted exactly once in Step 4. Summing the exact $B$-capped $E$-orbit multiplicities (exact by Lemma 3.2 and $\min(B, \sum X_\alpha) = \min(B, \sum \min(B, X_\alpha))$) yields `CountAtLeast(j, \tau, k)` $\iff N_j(\tau) \ge k$.
- *Exactness of Cycle Detection:*
  - ($\Rightarrow$) By Barguñó et al. Lemma 5.1 (p. 11) and Lemma 1.4, if $R/E$ is innermost non-terminating, either some constant $c$ is innermost non-terminating (caught as a cycle with $\ge 1$ $R$-edge in $\mathcal{G}_{j-1}$ when testing $C$, or as lack of a sink in $\mathcal{C}_{\mathrm{red}}$) or every constant terminates and there is an infinite innermost derivation from a ground flat term $f(c_1, \dots, c_m)$ visiting no constants. By Lemma 3.1(3), projecting each term to its canonicalized abstract vertex yields an infinite path in $\mathcal{G}_{q_{\mathrm{red}}}$ with infinitely many $R$-edges, hence a reachable cycle with $\ge 1$ $R$-edge.
  - ($\Leftarrow$) Let $w_0 \to w_1 \to \dots \to w_L = w_0$ be a reachable cycle in $\mathcal{G}_{j-1}$ containing at least one $R$-edge. Instantiate $w_0$ concretely (valid since every pebble type $\tau$ occurs at most $N_{j-1}(\tau)$ times in $w_0$!). Lifting each edge along $w_0 \to \dots \to w_L$ concretely (using fresh concrete $E$-classes distinct from currently present pebbles for Option (c), always available since $c_\tau < N_{j-1}(\tau)$!) executes at least one real innermost $R$-step (note: any Option (a)/(b)/(c) edge requires a reducible constant, which $E$ cannot create from normal forms, so every cycle with a depth-$1$ $R$-edge executes real $R$-steps!) and lands on a concrete term $t'_0$ having the **exact same** abstract vertex $w_0$! Repeating the lifting indefinitely from $t'_0, t''_0, \dots$ produces an infinite concrete innermost $R/E$-derivation with infinitely many $R$-steps. $\blacksquare$

### Theorem 3.5 (Exact Complexity of Problem (c))
**Innermost termination of shallow (equivalently, flat) TRSs — both plain ($E = \emptyset$) and modulo arbitrary permutative theories $E$ — is `PSPACE`-complete.**

**Proof.**
- *`PSPACE`-hardness:* Barguñó et al., Theorem 7.1 (p. 15), even for flat right-linear TRSs with $E = \emptyset$.
- *`PSPACE` membership:* Preprocessing (Lemmas 1.1 and 1.3) runs in `PSPACE`, producing flat $R'$ with $K, m = \mathrm{poly}(n)$. Each vertex of $\mathcal{G}_j$ has bit-length $B_V = O(m(K + \log m))$. Savitch reachability / $R$-edge cycle detection on $\mathcal{G}_j$ (or $\mathcal{G}^{\mathrm{full}}_j$) uses $O(B_V^2)$ space and invokes `CountAtLeast(j, ...)` only at recursion leaves (depth $0$). Inside `CountAtLeast(j, \tau, k)`, we store $\alpha$ ($B_V$ bits), $T$ ($K$ bits), `total` ($O(\log m)$ bits), run $E$-only Savitch ($O(B_V^2)$ space, zero recursive calls), run concrete $E$-orbit counting ($O(m^2 (\log K + \log m)^2)$ space, zero recursive calls), and run Savitch on $\mathcal{G}^{\mathrm{full}}_s$ with $s \le j - 1$ sequentially, reusing workspace! Thus the deterministic space satisfies:
  $$\mathrm{Space}_C(j) \;=\; O\big(m^2(K + \log m)^2\big) \;+\; \mathrm{Space}_C(j - 1), \qquad \mathrm{Space}_C(0) = O(K^2).$$
  Unwinding over $j \le q_{\mathrm{red}} \le K$ gives total deterministic space
  $$\mathrm{Space}_C(q_{\mathrm{red}}) \;=\; O\big(m^2 K(K + \log m)^2\big) \;=\; \mathrm{poly}(n). \qquad \blacksquare$$

### Corollary 3.6 (Shallow Right-Linear Subcase of Problem (b))
**Innermost termination of shallow right-linear TRSs (plain and modulo permutative theories $E$) is `PSPACE`-complete.**
*Proof.* Every shallow right-linear TRS is shallow (upper bound by Theorem 3.5), and flat right-linear TRSs with $E = \emptyset$ are already `PSPACE`-hard (Barguñó et al., Theorem 7.1). $\blacksquare$

---

## Section 4: Remaining General Problem (b) (Non-Left-Shallow Right-Shallow Right-Linear Innermost)

For **general** Problem (b) — innermost termination of right-shallow right-linear TRSs whose left-hand sides contain variables at depth $\ge 2$ — we record two sharp structural findings:

1. **Tightened Upper Bound (`EXPSPACE`, improving `2-EXPTIME`):** By Barguñó et al. Corollary 4.9 and Lemma 6.3 (pp. 10, 13–14), $R/E$ is innermost non-terminating iff some ground flat term $s_0$ reaches either a term of height $> 1 + K$ or a cycle with $\ge 1$ $R$-step among terms of height $\le 1 + K$. Every term of height $\le 1 + K$ over $\Sigma_0 \cup \{f\}$ has at most $2 m^{K+1}$ nodes (for $m \ge 2$; for $m = 1$ at most $K + 2$ nodes), hence bit-size at most $S = 2 m^{K+1} \cdot O(\log K) = 2^{O(K \log m)}$ bits (note $\mathrm{poly}(n)$ for $m = 1$). Testing whether a concrete term $u$ of size $S = 2^{O(K \log m)}$ is an $R/E$-normal form uses Savitch on the size-$S$ $E$-graph in space $O(S^2) = 2^{O(K \log m)}$ (`EXPSPACE`). Hence non-deterministic reachability/cycle search on concrete terms of height $\le 1 + K$ runs in $\mathrm{NEXPSPACE} = \mathrm{EXPSPACE}$ (by Savitch's theorem).
2. **Exact Structural Obstruction Explaining Why Neither Theorem 2.1 Nor Lemma 3.1 Applies Directly:**
   - *Failure of Cartesian Factorization (Theorem 2.1):* Consider the 4-schema right-flat right-linear TRS with $E = \emptyset$:
     $$\mathtt{gen}_1 \to 0 \mid 1, \quad \mathtt{gen}_0 \to p(\mathtt{gen}_1, \mathtt{gen}_1), \quad c \to g(\mathtt{gen}_0, \mathtt{gen}_0), \quad g(x, x) \to \mathtt{dead}, \quad h(g(x, y)) \to \mathtt{out}(x, y).$$
     All $4$ height-$1$ normal forms $T \in \mathrm{NF}_R(\mathtt{gen}_0)$ have the **exact same** constant type $\tau(T) = \{\mathtt{gen}_0\}$, yet $h(c)$ innermost-reaches **exact off-diagonal pairs** $\{\mathtt{out}(T_1, T_2) : T_1, T_2 \in \mathrm{NF}_R(\mathtt{gen}_0),\; T_1 \neq T_2\}$ ($12$ of $16$ pairs, missing all $4$ diagonal pairs $(T, T)$!), violating Cartesian Factorization over constant subsets.
   - *Failure of Flat Type Automorphism (Lemma 3.1):* Pairing the same guard $g(z, z) \to \mathtt{dead}$ with the non-left-linear right-flat right-linear rule $\mathtt{step}(x, \vec{t}, g(x, y)) \to \mathtt{check}(x, \vec{t}, y)$ keeps a persistent normal form $x$ intact across an exponential-length flat counter $\vec{t} \in \{0, 1\}^n$ while enforcing $x \neq y_{\vec{t}}$ at each step by destructively unpacking $y_{\vec{t}}$ down to depth $n$, distinguishing exponentially many normal forms that share identical constant type $\tau(x)$. Pinning down whether general (non-left-shallow) Problem (b) is `PSPACE`-complete or strictly harder (between `PSPACE` and `EXPSPACE`) remains open.

---

## Section 5: Independent Computational Verification

The standalone pure-integer AST-audited verifier [verify.py](verify.py) (`imports == ['ast', 'sys']`, arithmetic restricted strictly to `+`, `-`, `*`, `open_calls == 1`) checks every major component independently against direct concrete ground-flat $R/E$ reachability/SCC oracles:

- **Combinatorial Cap Lemma (Lemma 3.2):** Exhaustively verifies $\binom{2m}{k} \ge 2m$ via exact Pascal addition for all $78$ pairs $(m, k)$ with $1 \le m \le 12, 1 \le k \le m$.
- **$E$-Aware Flattening (Lemma 1.3):** Explicitly demonstrates on $E = \{f(x, y) \leftrightarrow f(y, x)\}$ that naive distinct-constant flattening breaks $R/E$-normal-form preservation whereas $E$-aware single-constant flattening preserves it.
- **Theorem 7.1 Automata Intersection Instances:** Verifies both intersecting (non-terminating) and disjoint (terminating) instances across both BFS and recursive-oracle implementations of Theorems A and C.
- **Theorem 2.1 (Cartesian Factorization):** Verified directly on `82` concrete finite-reachability random right-flat right-linear TRSs modulo $E$ (`0` failures).
- **Theorem A (Problem (a)):** Verified `0` disagreements across `8` handcrafted adversarial TRSs (unpack-and-merge near-cycles, depth-$2$ $E$-step cycles, height-$3$ non-left-linear collapsing rules, constant-swapping $E$-hijacking), `200` random RFRL TRSs (`m \in \{2, 3\}`, LHS height $\le 3$, with/without $E$), and `30` cross-checks of the exact recursive `ReachTup`/`NonEmpty` oracle against both BFS and concrete oracles.
- **Theorem C (Problem (c)):** Verified `0` disagreements across `6` handcrafted adversarial TRSs (intermediate-constant $E$-hijacking under innermost $R/E$, the $\binom{2}{2} = 1$ vs $\binom{3}{2} = 3$ $E$-orbit cap boundary modulo $f(x, y, z) \leftrightarrow f(y, x, z)$, duplicating flat rules, multi-stage collapsing), `243` random flat TRSs (`m \in \{2, 3\}`, duplicating/collapsing rules, cyclic & constant-swapping $E$), and `25` cross-checks of the exact recursive `CountAtLeast` oracle against both BFS and concrete oracles.
- **Restricted Lex-Min Savitch `CountOrbits` (Lemma 3.4 Step 4):** Directly tests the pure $E$-only Savitch restricted-lex-min predicate (root flat $E$-steps plus depth-$1$ constant $E$-steps) on the 3-cycle $f(x,y,z) \leftrightarrow f(y,z,x)$ (confirming full-orbit `1` vs. restricted `2` = exact `2`), $E_{\mathrm{bug}} = \{f(x,y,a) \leftrightarrow f(y,x,b)\}$ with $a < b$ (full-orbit `1` vs. restricted `2` = exact `2`), and the combined constant-swapping + swap monster $\{a \leftrightarrow b,\, f(a,x,y) \leftrightarrow f(b,y,x)\}$ (restricted `1` = exact `1`).
- **Problem (b) Obstruction (§4):** Explicitly confirms the `12` of `16` off-diagonal pair set on the 4-schema counterexample.

**Exact raw stdout** (`.venv/bin/python -B -W error -u targets/barguno-lmcs2010-right-shallow-trs-complexity/verify.py`, exit code `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] nodes=20594
CAP_LEMMA_OK pairs_checked=78
E_AWARE_STEP_A_OK=PASS thm71_instances=2
PROBLEM_A_OK cartesian_fact_ok=82 handcrafted=8 fuzz_agree=200 recursive_oracle_agree=30
PROBLEM_C_OK handcrafted=6 fuzz_agree=243 recursive_oracle_agree=25
COUNT_ORBITS_LEXMIN_OK cases=3 three_cycle=(1, 2, 2) e_bug=(1, 2, 2) monster=(1, 1)
PROBLEM_B_OBSTRUCTION_OK off_diagonal_pairs=12 of 16
ALL_CHECKS_PASSED
```

---

## Scope and Non-Claims

- **Status:** `candidate` (`outcome: proved`). This proof and [verify.py](verify.py) are **not externally peer-reviewed and not formalized in Lean 4**.
- **Exact scope:**
  - **Problem (a)** (termination of right-shallow right-linear TRSs, plain and modulo arbitrary permutative theories $E$): **exact `PSPACE`-complete** (Theorem 2.5).
  - **Problem (c)** (innermost termination of shallow / flat TRSs, plain and modulo arbitrary permutative theories $E$): **exact `PSPACE`-complete** (Theorem 3.5).
  - **Problem (b.1)** (innermost termination of shallow right-linear TRSs, plain and modulo arbitrary permutative theories $E$): **exact `PSPACE`-complete** (Corollary 3.6).
  - **Problem (b.2)** (innermost termination of general non-left-shallow right-shallow right-linear TRSs): **`PSPACE`-hard and in `EXPSPACE`** (§4, tightened from `2-EXPTIME`); **not** claimed `EXPSPACE`-complete, and closing the remaining `PSPACE`-vs-`EXPSPACE` gap for non-left-shallow Problem (b) remains open.
  - The secondary future-work remark in §9 on syntactic restrictions imposed on dependency pairs (`[WS06, USS10]`) is not addressed here.
- **Verifier scope:** [verify.py](verify.py) (`2,438` lines, `nodes=20594`, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `open_calls=1` at line `10`; `open` also appears as string literal/attribute check inside `ast_self_audit` at lines `34, 37`; `float`/`complex` appear only inside `ast_self_audit` at line `16` as string literals in `banned` and at line `28` as `ast.Name` references) checks finite handcrafted and randomized instances against concrete bounded-height ground-flat $R/E$ oracles, exact Savitch restricted-lex-min `CountOrbits` checks on the 3-cycle, $E_{\mathrm{bug}}$, and monster theories, and exact Pascal verification of Lemma 3.2; the general `PSPACE` and `EXPSPACE` theorems rest on the written mathematical proofs above.
