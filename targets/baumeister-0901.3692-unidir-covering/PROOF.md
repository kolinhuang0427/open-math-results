# Exact $\Sigma_2^p$-Completeness of $\mathrm{MCu\text{-}MEMBER}$ and $\mathrm{MCd\text{-}MEMBER}$, and $\Theta_2^p$ Membership of $\mathrm{MCu\text{-}UNIQUE}$ and $\mathrm{MCd\text{-}UNIQUE}$ (`arXiv:0901.3692v3` / *Theory Comput. Syst.* 2013)

- **Source paper:** Dorothea Baumeister, Felix Brandt, Felix Fischer, Jan Hoffmann, and Jörg Rothe, *"The Complexity of Computing Minimal Unidirectional Covering Sets"*, `arXiv:0901.3692v3 [cs.CC]` (15 Jul 2009; *CIAC 2010*, LNCS 6078, pp. 299–310; *Theory of Computing Systems* 53(3):467–502, 2013, `doi:10.1007/s00224-012-9437-9`).
- **Age:** **17.9 yr** from `arXiv:0901.3692v1` (23 Jan 2009; **17.5 yr** from `v3`, 15 Jul 2009; **14.1 yr** from *ToCS* online publication, 18 Nov 2012).
- **Exact open problems settled (`arXiv:0901.3692v3` Abstract, Table 1 p. 5, Theorems 5.2, 5.4(3), 5.11 & 5.12(3); author-hosted *ToCS* 2013 manuscript Tables 1–2 p. 8, Theorems 12, 14(3), 30 & 31(3), Section 6 p. 31):**
  - $\mathrm{MCu\text{-}MEMBER}$: previously $\Theta_2^p$-hard and in $\Sigma_2^p$ $\longrightarrow$ **$\Sigma_2^p$-complete** (Theorem 1).
  - $\mathrm{MCd\text{-}MEMBER}$: previously $\Theta_2^p$-hard and in $\Sigma_2^p$ $\longrightarrow$ **$\Sigma_2^p$-complete** (Theorem 2).
  - $\mathrm{MCu\text{-}UNIQUE}$: previously $\mathrm{coNP}$-hard and in $\Sigma_2^p$ $\longrightarrow$ **$\mathrm{coNP}$-hard and in $\Theta_2^p$** (Theorem 3(a)).
  - $\mathrm{MCd\text{-}UNIQUE}$: previously $\mathrm{coNP}$-hard and in $\Sigma_2^p$ $\longrightarrow$ **$\mathrm{coNP}$-hard and in $\Theta_2^p$** (Theorem 3(b)).
- **Construction notes (repaired/simplified vs. `0901.3692v3`):**
  1. In Construction 4.2 (`coveringnocom.tex:1379` and Fig. 2(c) `up_nil.tex:7`), when variable $w_i$ does not occur in clause $f_j$, the source puts $e_j \succ u'_i$ and $e'_j \succ \overline{u}'_i$. While that does block $\overline{u}_i \succ u'_i$ / $u'_i \succ \overline{u}'_i$ (forcing $C_i \subseteq M$ when paired with Lemma A), our Theorem 1 uses $e_r \succ u_j$ and $e'_r \succ \overline{u}_j$ directly, which forces $C_{y_j} \subseteq M$ unconditionally in two lines (and preserves identical dominators for $e_r, e'_r$).
  2. In Construction 4.12 (`coveringnocom.tex:2296` and Fig. `down_conp.tex:21`), the source defines $b \succ \widehat{a}$, $a \succ \widehat{a}$, and $\widehat{a} \succ d$ for every $a \in A_1 \cup A_2$ (with **no** $b \succ a$ edge). Theorem 2 follows the exact same pattern; `verify.py` also includes a sanity check confirming that adding $b \succ a$ would break internal stability of $M = A$.

## 1. Preliminaries

A *dominance graph* is a finite directed graph $G = (A, \succ)$ where $\succ \subseteq A \times A$ is irreflexive and asymmetric. For $B \subseteq A$ and $x, y \in B$:
- $x$ *upward covers* $y$ in $B$ ($x C_u^B y$) iff $x \succ y$ and $\forall z \in B,\ (z \succ x \Rightarrow z \succ y)$.
- $x$ *downward covers* $y$ in $B$ ($x C_d^B y$) iff $x \succ y$ and $\forall z \in B,\ (y \succ z \Rightarrow x \succ z)$.

For $t \in \{u, d\}$, a subset $B \subseteq A$ is a *$t$-covering set* ($t$-CS; UCS for $t=u$, DCS for $t=d$) for $G$ iff:
1. *(Internal stability)* no $x, y \in B$ satisfy $x C_t^B y$;
2. *(External stability)* for every $y \in A \setminus B$, there exists $x \in B$ with $x C_t^{B \cup \{y\}} y$.

(Notice that in external stability, since $x \succ y$ and $\succ$ is asymmetric, $y \not\succ x$; hence $x C_u^{B \cup \{y\}} y$ iff $x \succ y$ and $\forall z \in B,\ (z \succ x \Rightarrow z \succ y)$, and $x C_d^{B \cup \{y\}} y$ iff $x \succ y$ and $\forall z \in B,\ (y \succ z \Rightarrow x \succ z)$.)

A $t$-CS $M$ is *(inclusion-)minimal* if no proper subset $M' \subsetneq M$ is a $t$-CS. The decision problems are:
- $\mathrm{MC}t\text{-}\mathrm{MEMBER}$: given $(A, \succ, d)$ with $d \in A$, does there exist a minimal $t$-CS $M$ with $d \in M$?
- $\mathrm{MC}t\text{-}\mathrm{UNIQUE}$: given $(A, \succ)$, does there exist a unique minimal $t$-CS?

We reduce from $\mathrm{QBF}_{2,\exists}$: given a quantified Boolean formula $\Psi = \exists x_1 \cdots \exists x_n \forall y_1 \cdots \forall y_k\ \psi(x, y)$, decide whether $\Psi$ is true (which is $\Sigma_2^p$-complete; Stockmeyer 1976). By negating $\psi$ into a 3-CNF formula $\varphi(x, y) = f_1 \wedge \cdots \wedge f_\ell$ (using standard Tseitin variables placed into the $\forall$-block if needed, since $\neg\exists t\ \chi(x, y, t) \equiv \forall t\ \neg\chi(x, y, t)$), deciding $\Psi$ is equivalent in polynomial time to deciding whether there exists $x \in \{0,1\}^n$ such that $\varphi(x, \cdot)$ is unsatisfiable, i.e., $\exists x \in \{0,1\}^n\ \forall y \in \{0,1\}^k\ \neg\varphi(x, y)$.

By polynomial-time preprocessing we may assume: (i) $n \ge 1$, $k \ge 1$, $\ell \ge 1$; (ii) no clause $f_r$ is empty (otherwise answer YES immediately); (iii) no clause $f_r$ is tautological (drop any clause containing both $v$ and $\neg v$; if no clauses remain, answer NO immediately); (iv) no clause contains duplicate literals.

We also say a vertex $z \in M$ *blocks* $x \succ y$ for upward covering if $z \succ x$ and $z \not\succ y$, and *blocks* $x \succ y$ for downward covering if $y \succ z$ and $x \not\succ z$.

---

## 2. Two Elementary Gadget Lemmas

**Lemma A (4-cycle $C_4$ for UCS).** Let $C = \{v_0, v_1, v_2, v_3\}$ induce the directed 4-cycle $v_0 \succ v_1 \succ v_2 \succ v_3 \succ v_0$ (with no other edges among its vertices) in a dominance graph $G = (A, \succ)$ such that every vertex $v_s \in C$ has no dominator in $A \setminus C$ except possibly vertices $e$ that are themselves blocked from upward covering any vertex of $C$ (i.e., for each such $e \in M$ there exists $a \in M$ with $a \succ e$ and $a \not\succ v_s$ for all $v_s \in C$). Then for every UCS $M$ of $G$,
$$M \cap C \in \big\{\{v_0, v_2\},\ \{v_1, v_3\},\ C\big\}.$$

*Proof.* Set $B = M \cap C$. Any vertex $v_s \in C \setminus B$ must be upward covered in $M \cup \{v_s\}$ by some $x \in M$. By hypothesis no $e \in M \setminus C$ upward covers $v_s$, so $x = v_{s-1}$ (indices mod $4$) must lie in $B$, and moreover $v_{s-2} \notin B$ (since $v_{s-2} \succ v_{s-1}$ and $v_{s-2} \not\succ v_s$). In particular, if $v_s \notin B$ then $v_{s-1} \in B$ and $v_{s-2} \notin B$. If $B$ is a proper subset of $C$, pick $v_s \notin B$: then $v_{s-1} \in B$ and $v_{s-2} \notin B$; applying the same implication to $v_{s-2} \notin B$ gives $v_{s-3} \in B$ and $v_s \notin B$. Hence $B = \{v_{s-1}, v_{s-3}\}$, which is either $\{v_0, v_2\}$ or $\{v_1, v_3\}$. $\square$

**Lemma B (6-cycle $D_6$ with nested 3-cycles for DCS).** Let $D = \{p, \overline{p}, p', \overline{p}', p'', \overline{p}''\}$ induce in a dominance graph $G = (A, \succ)$ the 6-cycle $p \succ \overline{p} \succ p' \succ \overline{p}' \succ p'' \succ \overline{p}'' \succ p$ together with the two 3-cycles $p \succ p' \succ p'' \succ p$ and $\overline{p} \succ \overline{p}' \succ \overline{p}'' \succ \overline{p}$, with no other edges among its vertices (so out-neighborhoods inside $D$ form the cyclic sequence $N_D^+(p) = \{\overline{p}, p'\}$, $N_D^+(\overline{p}) = \{p', \overline{p}'\}$, $N_D^+(p') = \{\overline{p}', p''\}$, $N_D^+(\overline{p}') = \{p'', \overline{p}''\}$, $N_D^+(p'') = \{\overline{p}'', p\}$, $N_D^+(\overline{p}'') = \{p, \overline{p}\}$). Let $M$ be any DCS of $G$ such that:
1. $D$ has no outgoing edges to $M \setminus D$;
2. $p', p'', \overline{p}', \overline{p}''$ have no incoming edges from $M \setminus D$;
3. every incoming edge $w \succ v$ from $M \setminus D$ to $v \in \{p, \overline{p}\}$ satisfies $w \not\succ u$ for all $u \in D \setminus \{v\}$.

Then
$$M \cap D \in \big\{\{p, p', p''\},\ \{\overline{p}, \overline{p}', \overline{p}''\},\ D\big\}.$$

*Proof.* Write the cyclic order as $d_0 = p, d_1 = \overline{p}, d_2 = p', d_3 = \overline{p}', d_4 = p'', d_5 = \overline{p}''$ (indices mod $6$), so $N_D^+(d_s) = \{d_{s+1}, d_{s+2}\}$ and $N_D^-(d_s) = \{d_{s-1}, d_{s-2}\}$. Set $B = M \cap D$.

Note first: for any $s$, if $d_s \notin B$ is downward covered by $d_{s-2} \in B$, then since $d_{s+1} \in N_D^+(d_s) \setminus N_D^+(d_{s-2})$, we must have $d_{s+1} \notin B$. If $d_s \notin B$ is downward covered by $d_{s-1} \in B$, then since $d_{s+2} \in N_D^+(d_s) \setminus N_D^+(d_{s-1})$, we must have $d_{s+2} \notin B$. If $d_s \in \{d_0, d_1\}$ is downward covered by an external vertex $w \in M \setminus D$, then by (3) we must have $d_{s+1}, d_{s+2} \notin B$. Also, by internal stability and (1), if both $d_s, d_{s+1} \in B$ then $d_{s+3} \in B$ (since $N_D^+(d_{s+1}) \setminus N_D^+(d_s) = \{d_{s+3}\}$ and $d_{s+1}$ has no out-neighbors in $M \setminus D$).

We claim that $d_s \in B \implies d_{s+2} \in B$ for every $s$. Assume for contradiction that $d_s \in B$ and $d_{s+2} \notin B$.
- *Case 1: $d_{s+2} \notin \{d_0, d_1\}$* (no external coverer). Then $d_{s+2}$ is covered by $d_s$ or $d_{s+1}$:
  - *Subcase 1a:* $d_s$ covers $d_{s+2}$. Then $d_{s+3} \notin B$ (since $d_{s+3} \in N_D^+(d_{s+2}) \setminus N_D^+(d_s)$). Look at $d_{s+1}$: if $d_{s+1} \in B$, then $d_s, d_{s+1} \in B$ forces $d_{s+3} \in B$, contradiction. So $d_{s+1} \notin B$. Now $d_{s+3} \notin B$ cannot be covered by $d_{s+2} \notin B$ or $d_{s+1} \notin B$, so it can only be covered externally (requiring $d_{s+3} \in \{d_0, d_1\}$ by (2)):
    - If $d_{s+3} \notin \{d_0, d_1\}$, immediate contradiction (no coverer of $d_{s+3}$).
    - If $d_{s+3} \in \{d_0, d_1\}$, then because $d_{s+2} \notin \{d_0, d_1\}$ we must have $s = 3$, so $d_{s+2} = d_5$, $d_{s+3} = d_0$, $d_{s+4} = d_1$, and $d_{s+5} = d_2$. Since $d_0$ must be externally covered, (3) forces $d_1, d_2 \notin B$; then $d_2 \notin \{d_0, d_1\}$ has only dominators $d_0, d_1 \notin B$, a contradiction.
  - *Subcase 1b:* $d_{s+1} \in B$ covers $d_{s+2}$. Then $d_{s+4} \notin B$ (since $d_{s+4} \in N_D^+(d_{s+2}) \setminus N_D^+(d_{s+1})$). Since $d_s, d_{s+1} \in B$, internal stability of $d_s \succ d_{s+1}$ forces $d_{s+3} \in B$. Now $d_{s+4} \notin B$ has $d_{s+3} \in B$ as a dominator, and since $d_{s+4} \succ d_{s+5}, d_s$ with $d_s \in B$ and $d_{s+3} \not\succ d_s$, $d_{s+3}$ cannot cover $d_{s+4}$! Nor can $d_{s+2} \notin B$. Hence $d_{s+4}$ must be externally covered (so $d_{s+4} \in \{d_0, d_1\}$), which requires $d_{s+6} = d_s \notin B$ by (3), contradicting $d_s \in B$!
- *Case 2: $d_{s+2} \in \{d_0, d_1\}$*. If $d_{s+2}$ is covered internally by $d_s$ or $d_{s+1}$, the exact same argument as Subcases 1a–1b yields a contradiction (in Subcase 1a, if $d_{s+2} = d_0$ then $d_{s+3} = d_1$ could be externally covered, forcing $d_2, d_3 \notin B$ by (3), leaving $d_3 \notin \{d_0, d_1\}$ with only dominators $d_1, d_2 \notin B$; Subcase 1b is unchanged because $d_{s+4} \in \{d_2, d_3\} \notin \{d_0, d_1\}$). If instead $d_{s+2}$ is externally covered, (3) forces $d_{s+3}, d_{s+4} \notin B$. If $d_{s+2} = d_1$ then $d_{s+3} = d_2 \notin \{d_0, d_1\}$ has only dominators $d_{s+1}$ and $d_{s+2} \notin B$, so $d_{s+1} \in B$ covers $d_{s+3}$, forcing $d_{s+5} \notin B$; then $d_s, d_{s+1} \in B$ forces $d_{s+3} \in B$ by internal stability, contradiction! If $d_{s+2} = d_0$ (so $s = 4$, $d_{s+3} = d_1$, $d_{s+4} = d_2$, $d_{s+5} = d_3$): then $d_{s+4} = d_2 \notin \{d_0, d_1\}$ has dominators $d_{s+2} = d_0 \notin B$ and $d_{s+3} = d_1 \notin B$, so $d_2$ has no coverer at all, contradiction!

Thus $d_s \in B \implies d_{s+2} \in B$ for all $s \in \mathbb{Z}_6$. Consequently, each of the two 3-cycles $\{d_0, d_2, d_4\}$ and $\{d_1, d_3, d_5\}$ is either wholly contained in $B$ or wholly disjoint from $B$. Finally, $B \neq \emptyset$ because $d_2$ has no dominator in $M \setminus D$ by (2). Hence $B \in \{\{p, p', p''\}, \{\overline{p}, \overline{p}', \overline{p}''\}, D\}$. $\square$

*(Note: Lemma B is also verified directly across all $2^6 = 64$ subsets of $D$ for all $4$ subsets of externally covered vertices in $\{p, \overline{p}\}$ by `verify.py`.)*

---

## 3. Theorem 1: $\mathrm{MCu\text{-}MEMBER}$ is $\Sigma_2^p$-Complete

**Theorem 1.** $\mathrm{MCu\text{-}MEMBER}$ is $\Sigma_2^p$-complete.

*Proof.* Membership in $\Sigma_2^p$ was already proved in `0901.3692v3` Theorem 5.2 (guess $M \subseteq A$ with $d \in M$, verify in $\mathrm{P}$ that $M$ is a UCS, and check with a $\mathrm{coNP}$ oracle that no proper subset $M' \subsetneq M$ is a UCS).

For $\Sigma_2^p$-hardness, take a preprocessed instance $\Psi = \exists x_1 \cdots \exists x_n \forall y_1 \cdots \forall y_k\ \neg\varphi(x, y)$ where $\varphi(x, y) = f_1 \wedge \cdots \wedge f_\ell$ is a 3-CNF ($n, k, \ell \ge 1$, no empty, tautological, or duplicate-literal clauses). We build a dominance graph $G = (A, \succ)$ with distinguished vertex $d$ as follows:

- **Anchor 3-cycle:** vertices $a_1, a_2, a_3$ with $a_1 \succ a_2 \succ a_3 \succ a_1$.
- **$\exists$-variable 4-cycles:** for each $i \in \{1, \dots, n\}$, a 4-cycle $C_{x_i} = \{x_i, \overline{x}_i, x'_i, \overline{x}'_i\}$ with $x_i \succ \overline{x}_i \succ x'_i \succ \overline{x}'_i \succ x_i$.
- **$\forall$-variable 4-cycles:** for each $j \in \{1, \dots, k\}$, a 4-cycle $C_{y_j} = \{u_j, \overline{u}_j, u'_j, \overline{u}'_j\}$ with $u_j \succ \overline{u}_j \succ u'_j \succ \overline{u}'_j \succ u_j$.
- **Collapse detector (on $C_{y_1}$):** three vertices $w_1, w_2, d$ with $u_1 \succ w_1$, $\overline{u}_1 \succ w_2$, $w_1 \succ d$, and $w_2 \succ d$.
- **Clause gadgets:** for each $r \in \{1, \dots, \ell\}$, two vertices $e_r, e'_r$ with $a_1 \succ e_r$ and $a_1 \succ e'_r$, plus:
  - for each $i \in \{1, \dots, n\}$: if $x_i \in f_r$, add $x_i \succ e_r, e'_r$; if $\neg x_i \in f_r$, add $\overline{x}_i \succ e_r, e'_r$;
  - for each $j \in \{1, \dots, k\}$:
    - if $y_j \in f_r$, add $u_j \succ e_r, e'_r$ and $e_r, e'_r \succ \overline{u}_j$;
    - if $\neg y_j \in f_r$, add $\overline{u}_j \succ e_r, e'_r$ and $e_r, e'_r \succ u_j$;
    - if $y_j$ does not occur in $f_r$, add $e_r \succ u_j$ and $e'_r \succ \overline{u}_j$ *(repaired non-occurrence gadget)*.

Clearly $G$ is irreflexive, asymmetric (all edges between distinct components go either from $C_{x_i}$ or $\{a_1\}$ to $\{e_r, e'_r\}$, or between $\{u_j, \overline{u}_j\}$ and $\{e_r, e'_r\}$ with opposite literals because no clause is tautological, or from $C_{y_1}$ to $\{w_1, w_2\}$ to $d$), has $|A| = 6 + 4n + 4k + 2\ell$ vertices, and is constructible in polynomial time.

For any assignment $\alpha \in \{0,1\}^n$ to $x$, define
$$M_\alpha^{\mathrm{var}} := \{a_1, a_2, a_3\} \cup \bigcup_{i=1}^n \begin{cases} \{x_i, x'_i\} & \text{if } \alpha(x_i) = 1, \\ \{\overline{x}_i, \overline{x}'_i\} & \text{if } \alpha(x_i) = 0, \end{cases}$$
and define $E_{\alpha} := \{e_r, e'_r : \alpha \not\models f_r\}$ (clauses not already satisfied by $\alpha$) and
$$M_\alpha := M_\alpha^{\mathrm{var}} \cup \bigcup_{j=1}^k C_{y_j} \cup E_\alpha \cup \{w_1, w_2, d\}.$$

We first establish two structural observations valid for *every* UCS $M$ of $G$:
1. **Forced anchors and twins:** Since $\{a_1, a_2, a_3\}$ is an undominated 3-cycle, $\{a_1, a_2, a_3\} \subseteq M$. For every $r$, $e_r$ and $e'_r$ have identical in-neighborhoods in $A$ and are non-adjacent, so $x C_u^{M \cup \{e_r\}} e_r \iff x C_u^{M \cup \{e'_r\}} e'_r$ for all $x \in M$. Thus $e_r \in M \iff e'_r \in M$. Moreover, every $e_r \in M$ is dominated by $a_1 \in M$, and $a_1$ dominates no vertex of any $C_{y_j}$ or $C_{x_i}$ or $\{w_1, w_2, d\}$; hence no $e_r, e'_r$ ever upward covers any vertex of $A$. By Lemma A, $M \cap C_{x_i} \in \{\{x_i, x'_i\}, \{\overline{x}_i, \overline{x}'_i\}, C_{x_i}\}$ for every $i$, and $M \cap C_{y_j} \in \{\{u_j, u'_j\}, \{\overline{u}_j, \overline{u}'_j\}, C_{y_j}\}$ for every $j$.
2. **Claim (Forcing lemma):** If $M$ contains $e_r, e'_r$ for some $r$, then $C_{y_j} \subseteq M$ for every $j \in \{1, \dots, k\}$, and $\{w_1, w_2, d\} \subseteq M$.
   *Proof of Claim.* Fix $j \in \{1, \dots, k\}$. By Lemma A, $M \cap C_{y_j}$ contains either $\{u_j, u'_j\}$ or $\{\overline{u}_j, \overline{u}'_j\}$ (or all of $C_{y_j}$). Since $a_1$ blocks every $e_s, e'_s$, no vertex outside $C_{y_j}$ can upward cover any vertex of $C_{y_j}$.
   - *Case $y_j \in f_r$:* Then $u_j \succ e_r, e'_r$ and $e_r, e'_r \succ \overline{u}_j$.
     - If $\{u_j, u'_j\} \subseteq M$: by internal stability $u_j$ cannot upward cover $e_r \in M$, so some dominator $z \in M$ of $u_j$ with $z \not\succ e_r$ exists. The dominators of $u_j$ are $\overline{u}'_j$, $\{e_s, e'_s : \neg y_j \in f_s\}$, and $\{e_s : y_j \notin f_s\}$. If $\overline{u}'_j \in M$, then $\overline{u}'_j$ blocks $u_j \succ \overline{u}_j$ (as $\overline{u}'_j \not\succ \overline{u}_j$), forcing $\overline{u}_j \in M$. If some $e_s \in M$ (or $e'_s \in M$) with $e_s \succ u_j$, then $e_s$ blocks $u_j \succ \overline{u}_j$ directly (as $e_s \not\succ \overline{u}_j$ and $e_s \not\succ e_r$), forcing $\overline{u}_j \in M$; then $\overline{u}_j$ blocks $u'_j \succ \overline{u}'_j$, forcing $\overline{u}'_j \in M$. In all subcases $C_{y_j} \subseteq M$.
     - If $\{\overline{u}_j, \overline{u}'_j\} \subseteq M$: then $e_r \in M$ blocks $\overline{u}_j \succ u'_j$ (as $e_r \succ \overline{u}_j$ and $e_r \not\succ u'_j$), forcing $u'_j \in M$; then $u'_j$ blocks $\overline{u}'_j \succ u_j$, forcing $u_j \in M$. So $C_{y_j} \subseteq M$.
   - *Case $\neg y_j \in f_r$:* Symmetric to $y_j \in f_r$ (swap $u_j \leftrightarrow \overline{u}_j$ and $u'_j \leftrightarrow \overline{u}'_j$ — checking explicitly: if $\{\overline{u}_j, \overline{u}'_j\} \subseteq M$, then $\overline{u}_j \succ e_r$ must be blocked by either $u_j \in M$, which blocks $\overline{u}_j \succ u'_j$ forcing $u'_j \in M$, or some $e_s$ or $e'_s \in M$ with $e_s \succ \overline{u}_j$ (or $e'_s \succ \overline{u}_j$, from $y_j \in f_s$ or $y_j \notin f_s$) and $e_s, e'_s \not\succ u'_j, e_r$, which blocks $\overline{u}_j \succ u'_j$ forcing $u'_j \in M$, which in turn blocks $\overline{u}'_j \succ u_j$ forcing $u_j \in M$; if $\{u_j, u'_j\} \subseteq M$, then $e_r \succ u_j$ blocks $u_j \succ \overline{u}_j$ forcing $\overline{u}_j \in M$, which blocks $u'_j \succ \overline{u}'_j$ forcing $\overline{u}'_j \in M$).
   - *Case $y_j$ does not occur in $f_r$:* Then $e_r \succ u_j$ and $e'_r \succ \overline{u}_j$. If $\{u_j, u'_j\} \subseteq M$, then $e_r$ blocks $u_j \succ \overline{u}_j$ forcing $\overline{u}_j \in M$, which blocks $u'_j \succ \overline{u}'_j$ forcing $\overline{u}'_j \in M$. If $\{\overline{u}_j, \overline{u}'_j\} \subseteq M$, then $e'_r$ blocks $\overline{u}_j \succ u'_j$ forcing $u'_j \in M$, which blocks $\overline{u}'_j \succ u_j$ forcing $u_j \in M$.
   Thus $C_{y_j} \subseteq M$ for all $j$. In particular $C_{y_1} \subseteq M$, so $\overline{u}'_1 \in M$ blocks $u_1 \succ w_1$ (forcing $w_1 \in M$), $u_1 \in M$ blocks $\overline{u}_1 \succ w_2$ (forcing $w_2 \in M$), and $u_1, \overline{u}_1 \in M$ block $w_1 \succ d$ and $w_2 \succ d$ (forcing $d \in M$). $\square$

**($\Rightarrow$) Suppose $\Psi$ is true.** Choose $\alpha \in \{0,1\}^n$ such that $\varphi(\alpha, y)$ is false for all $y \in \{0,1\}^k$. We show that $M_\alpha$ is a minimal UCS containing $d$.
- *$M_\alpha$ is a UCS:*
  - *Internal stability:* Edges within $\{a_1, a_2, a_3\}$ and within each $C_{y_j}$ are blocked by predecessors in those cycles. No edge connects two distinct vertices of $M_\alpha^{\mathrm{var}} \setminus \{a_1, a_2, a_3\}$, and no edge connects $M_\alpha^{\mathrm{var}}$ to any $e_r \in E_\alpha$ (since $\alpha \not\models f_r$). Every edge $a_1 \succ e_r$ ($e_r \in E_\alpha$) is blocked by $a_3 \in M_\alpha$; every edge $e_r \succ v$ ($e_r \in E_\alpha$, $v \in C_{y_j}$) is blocked by $a_1 \in M_\alpha$; every edge $v \succ e_r$ ($v \in \{u_j, \overline{u}_j\}$, $e_r \in E_\alpha$) is blocked by the predecessor of $v$ in $C_{y_j} \subseteq M_\alpha$. Finally, $u_1 \succ w_1$, $\overline{u}_1 \succ w_2$, $w_1 \succ d$, $w_2 \succ d$ are blocked by $\overline{u}'_1, u_1, u_1, \overline{u}_1 \in M_\alpha$, respectively.
  - *External stability:* Every vertex in $C_{x_i} \setminus M_\alpha^{\mathrm{var}}$ is upward covered by its undominated predecessor in $M_\alpha^{\mathrm{var}} \cap C_{x_i}$. Every $e_r, e'_r \notin E_\alpha$ satisfies $\alpha \models f_r$, so some literal vertex $\ell \in M_\alpha^{\mathrm{var}}$ dominates $e_r, e'_r$; since $\ell$ is undominated in $M_\alpha$, $\ell$ upward covers $e_r, e'_r$. No other vertices lie in $A \setminus M_\alpha$.
- *$M_\alpha$ is minimal:* Suppose for contradiction that $M' \subsetneq M_\alpha$ is a UCS. By Observation 1 and $M' \subseteq M_\alpha$, we have $M_\alpha^{\mathrm{var}} \subseteq M'$.
  - If $M'$ contains any $e_r \in E_\alpha$, then by Observation 1, $e'_r \in M'$, and by the Forcing Claim, $\bigcup_{j=1}^k C_{y_j} \cup \{w_1, w_2, d\} \subseteq M'$. Then for every $s$ with $e_s, e'_s \in E_\alpha$, no vertex of $M_\alpha^{\mathrm{var}}$ dominates $e_s, e'_s$, while $a_1$ is blocked by $a_3$ and every $u_j / \overline{u}_j$ dominating $e_s, e'_s$ is blocked by its predecessor in $C_{y_j} \subseteq M'$. Hence $E_\alpha \subseteq M'$, giving $M' = M_\alpha$, contradiction.
  - Thus $M' \cap E_\alpha = \emptyset$ (so $M'$ contains no $e_r, e'_r$ at all). Define $\beta \in \{0,1\}^k$ by setting $\beta(y_j) = 1$ if $M' \cap C_{y_j} = \{u_j, u'_j\}$, and $\beta(y_j) = 0$ otherwise. For every clause $f_r$ with $\alpha \not\models f_r$, we have $e_r \in E_\alpha \subseteq A \setminus M'$, so $e_r$ must be upward covered in $M' \cup \{e_r\}$ by some $x \in M'$. Neither $a_1$ (blocked by $a_3$) nor any vertex of $M_\alpha^{\mathrm{var}}$ (none dominate $e_r$) can upward cover $e_r$. Hence some $u_j$ (with $y_j \in f_r$) or $\overline{u}_j$ (with $\neg y_j \in f_r$) lies in $M'$ and is undominated in $M'$. Because $M'$ contains no $e_s, e'_s$, a vertex in $C_{y_j}$ is undominated in $M'$ only if $M' \cap C_{y_j} \neq C_{y_j}$, so $M' \cap C_{y_j} = \{u_j, u'_j\}$ (in which case $\beta(y_j) = 1$ and $y_j \in f_r$) or $M' \cap C_{y_j} = \{\overline{u}_j, \overline{u}'_j\}$ (in which case $\beta(y_j) = 0$ and $\neg y_j \in f_r$). In either case $\beta \models f_r$. Thus $\varphi(\alpha, \beta)$ is true, contradicting the choice of $\alpha$.

Hence $M_\alpha$ is a minimal UCS containing $d$.

**($\Leftarrow$) Suppose $M$ is a minimal UCS containing $d$.**
1. First we show $M \cap C_{x_i} \neq C_{x_i}$ for every $i \in \{1, \dots, n\}$. Suppose for contradiction that $C_{x_i} \subseteq M$. Consider
   $$M' := M \setminus \big(\{\overline{x}_i, \overline{x}'_i\} \cup \{e_r, e'_r : x_i \in f_r\}\big) \subsetneq M.$$
   We check that $M'$ is a UCS:
   - *External stability:* $\overline{x}_i$ and every deleted $e_r, e'_r$ are upward covered by $x_i$ (undominated in $M'$ since $\overline{x}'_i \notin M'$); $\overline{x}'_i$ is upward covered by $x'_i$ (undominated in $M'$ since $\overline{x}_i \notin M'$). For any $y \in A \setminus M$, its upward coverer $z \in M$ cannot be $\overline{x}_i$ (blocked by $x_i \in M$, and since no clause is tautological, $x_i$ and $\overline{x}_i$ share no out-neighbor in $\{e_s, e'_s\}$), cannot be $\overline{x}'_i$ (whose only out-neighbor is $x_i \in M$), and cannot be any $e_r, e'_r$ (blocked by $a_1 \in M$); hence $z \in M'$, and deleting vertices from $M$ only preserves $z C_u^{M' \cup \{y\}} y$.
   - *Internal stability:* No edge goes from $\{x_i, x'_i\}$ to any remaining vertex of $M'$. Any edge inside $\{a_1, a_2, a_3\}$ is blocked internally; any edge from $C_{x_{i'}}$ ($i' \neq i$) is blocked inside $C_{x_{i'}}$ (which is untouched); any edge $a_1 \succ e_s$ is blocked by $a_3$; any edge $e_s \succ v$ is blocked by $a_1$; any edge $w_1 \succ d$ or $w_2 \succ d$ in $M'$ is blocked by $u_1$ or $\overline{u}_1$ (which blocked it in $M$ and remain in $M'$ untouched); any edge $u_1 \succ w_1$ (resp. $\overline{u}_1 \succ w_2$) in $M'$ was blocked in $M$ either by $\overline{u}'_1$ (resp. $u_1$) in the untouched set $C_{y_1} \subseteq M'$, or by some $e_s$ or $e'_s \in M$, in which case the Forcing Claim gives $C_{y_1} \subseteq M$ and hence $\overline{u}'_1$ (resp. $u_1$) lies in $M'$ and blocks it. Finally, consider any edge $v \succ e_s$ or $v \succ e'_s$ ($v \in \{u_j, \overline{u}_j\}$) or any edge $v \succ v'$ inside $C_{y_j}$ with both endpoints in $M'$: in the former case, $e_s$ (or $e'_s$) $\in M' \subseteq M$ gives $C_{y_j} \subseteq M$ by the Forcing Claim (and Observation 1); in the latter case, by Lemma A on $M$, $M \cap C_{y_j}$ contains an internal edge only if $M \cap C_{y_j} = C_{y_j}$ (since $\{u_j, u'_j\}$ and $\{\overline{u}_j, \overline{u}'_j\}$ are independent sets). Since $C_{y_j}$ is untouched, $C_{y_j} \subseteq M'$ in both cases, so every such edge is blocked by the predecessor of $v$ in $C_{y_j} \subseteq M'$.
   This contradicts minimality of $M$. Thus for every $i$, $M \cap C_{x_i}$ is either $\{x_i, x'_i\}$ or $\{\overline{x}_i, \overline{x}'_i\}$. Define $\alpha \in \{0,1\}^n$ by $\alpha(x_i) = 1$ iff $x_i \in M$. Note that $M_\alpha^{\mathrm{var}} \subseteq M$ and every vertex of $M_\alpha^{\mathrm{var}} \setminus \{a_1, a_2, a_3\}$ is undominated in $M$, so by internal stability $M$ contains no $e_r, e'_r$ with $\alpha \models f_r$.
2. Next we show $M$ contains at least one $e_r, e'_r$. Suppose for contradiction that $M$ contains no $e_r, e'_r$ at all. Then $C_{y_1}$ has no incoming edges from $M \setminus C_{y_1}$, so by Lemma A, $M \cap C_{y_1} \in \{\{u_1, u'_1\}, \{\overline{u}_1, \overline{u}'_1\}, C_{y_1}\}$.
   - If $M \cap C_{y_1} = \{u_1, u'_1\}$, then $u_1$ is undominated in $M$ and upward covers $w_1$, so $w_1 \notin M$; $w_2$'s only dominator $\overline{u}_1$ is not in $M$, so $w_2 \in M$ is undominated and upward covers $d$, forcing $d \notin M$, contradiction.
   - If $M \cap C_{y_1} = \{\overline{u}_1, \overline{u}'_1\}$, symmetrically $w_2 \notin M$, $w_1 \in M$ upward covers $d$, forcing $d \notin M$, contradiction.
   - If $M \cap C_{y_1} = C_{y_1}$, then $M' := M \setminus \{\overline{u}_1, \overline{u}'_1, w_1, d\} \subsetneq M$ is a UCS: $\overline{u}_1, \overline{u}'_1, w_1$ are upward covered by $u_1, u'_1, u_1$, and $d$ is upward covered by $w_2 \in M'$ (present in $M$ since $u_1$ blocks $\overline{u}_1 \succ w_2$, and undominated in $M'$ since $\overline{u}_1 \notin M'$); no $e_s$ is in $M$, and none of $\overline{u}_1, \overline{u}'_1, w_1, d$ upward covered any $y \in A \setminus M$ (since $u_1 \in M$ blocks $\overline{u}_1$ on every out-neighbor of $\overline{u}_1$, while $\overline{u}'_1, w_1, d$ have no out-neighbors outside $M$). For internal stability, $M'$ contains no $e_s, e'_s$, no edges incident to $\{u_1, u'_1, w_2\}$ remain inside $M'$, and all remaining edges inside $M'$ lie within $\{a_1, a_2, a_3\}$, $C_{x_i}$, or $C_{y_j}$ ($j \ge 2$), all of which are untouched and blocked inside their own cycles (none of the deleted vertices $\overline{u}_1, \overline{u}'_1, w_1, d$ dominates any vertex of those sets). This contradicts minimality of $M$.
3. Thus $M$ contains some $e_r, e'_r$. By the Forcing Claim, $\bigcup_{j=1}^k C_{y_j} \cup \{w_1, w_2, d\} \subseteq M$. Hence $M \subseteq M_\alpha$, and in fact $M = M_\alpha$ (for every $s$ with $\alpha \not\models f_s$, every dominator of $e_s, e'_s$ in $M$ lies in $\{a_1\} \cup \bigcup_j C_{y_j}$ and is blocked inside $M$, forcing $e_s, e'_s \in M$).
4. Finally, suppose for contradiction that there exists $\beta \in \{0,1\}^k$ such that $\varphi(\alpha, \beta)$ is true. Define
   $$M' := M_\alpha^{\mathrm{var}} \cup \bigcup_{j=1}^k \begin{cases} \{u_j, u'_j\} & \text{if } \beta(y_j) = 1, \\ \{\overline{u}_j, \overline{u}'_j\} & \text{if } \beta(y_j) = 0 \end{cases} \cup \begin{cases} \{w_2\} & \text{if } \beta(y_1) = 1, \\ \{w_1\} & \text{if } \beta(y_1) = 0. \end{cases}$$
   Clearly $M' \subsetneq M_\alpha = M$ (since $d, e_r \in M \setminus M'$). $M'$ is internally stable (no edge connects any two distinct vertices of $M'$ outside $\{a_1, a_2, a_3\}$, and $\{a_1, a_2, a_3\}$ is internally stable) and externally stable (every omitted vertex of $C_{x_i}$ or $C_{y_j}$ is upward covered by its undominated predecessor in $M'$; if $\beta(y_1)=1$, $u_1$ covers $w_1$ and $w_2$ covers $d$; if $\beta(y_1)=0$, $\overline{u}_1$ covers $w_2$ and $w_1$ covers $d$; and for every clause $f_s$, since $(\alpha, \beta) \models f_s$, some literal vertex in $M'$ is undominated and upward covers $e_s, e'_s$). This contradicts minimality of $M$.

Therefore $\forall y \in \{0,1\}^k,\ \neg\varphi(\alpha, y)$, so $\Psi$ is true. $\square$

---

## 4. Theorem 2: $\mathrm{MCd\text{-}MEMBER}$ is $\Sigma_2^p$-Complete

**Theorem 2.** $\mathrm{MCd\text{-}MEMBER}$ is $\Sigma_2^p$-complete.

*Proof.* Membership in $\Sigma_2^p$ was already proved in `0901.3692v3` Theorem 5.11.

For $\Sigma_2^p$-hardness, take a preprocessed instance $\Psi = \exists x_1 \cdots \exists x_n \forall y_1 \cdots \forall y_k\ \neg\varphi(x, y)$ as in Theorem 1 ($\varphi = f_1 \wedge \cdots \wedge f_\ell$, $n, k, \ell \ge 1$, no empty, tautological, or duplicate-literal clauses). Construct $G = (A, \succ)$ with distinguished vertex $d$ as follows:

- **$\exists$-variable gadgets:** for each $i \in \{1, \dots, n\}$, a 6-cycle-with-nested-3-cycles $D_i = \{p_i, \overline{p}_i, p'_i, \overline{p}'_i, p''_i, \overline{p}''_i\}$ exactly as in Lemma B.
- **Repaired Construction 4.12 on $y_1, \dots, y_k$ and $f_1, \dots, f_\ell$:**
  - $A_1 = \bigcup_{j=1}^k (C_{u_j} \cup \{z_j, z'_j, z''_j\})$, where $C_{u_j} = \{u_j, \overline{u}_j, u'_j, \overline{u}'_j, u''_j, \overline{u}''_j\}$ has the same 12-edge pattern as $D_i$, and we add $z'_j \succ z_j$, $z''_j \succ z_j$, $z_j \succ u_j$, $z_j \succ \overline{u}_j$, $z'_j \succ u_j$, $z''_j \succ \overline{u}_j$, and $d \succ z_j$.
  - $A_2 = \{y_1, \dots, y_\ell\}$, with $d \succ y_r$ for all $r$; if $y_j \in f_r$, add $u_j \succ y_r$; if $\neg y_j \in f_r$, add $\overline{u}_j \succ y_r$.
  - Auxiliary vertices $\widehat{A} = \{\widehat{a} : a \in A_1 \cup A_2\}$, plus $b, c, d$: for every $a \in A_1 \cup A_2$, add $b \succ \widehat{a}$, $a \succ \widehat{a}$, and $\widehat{a} \succ d$ *(matching `0901.3692v3` `coveringnocom.tex:2296`, with no $b \succ a$ edge)*; add $c \succ d$.
- **$\exists$-clause bridge vertices:** for each $r \in \{1, \dots, \ell\}$, add a vertex $w_r$ with $b \succ w_r$, $w_r \succ y_r$, and for each $i \in \{1, \dots, n\}$: if $x_i \in f_r$, add $w_r \succ p_i$; if $\neg x_i \in f_r$, add $w_r \succ \overline{p}_i$.

Clearly $G$ is irreflexive and asymmetric (each $D_i$ and $C_{u_j}$ is asymmetric, and no two-cycles exist between distinct blocks, as all cross-block edges are oriented $b \to W_{\mathrm{all}} \cup \widehat{A}$, $c \to d$, $W_{\mathrm{all}} \to D_i \cup A_2$, $\{z'_j, z''_j\} \to \{z_j\} \cup C_{u_j}$, $z_j \to C_{u_j}$, $C_{u_j} \to A_2$, $d \to \{z_j\} \cup A_2$, and $A_1 \cup A_2 \to \widehat{A} \to d$, where $W_{\mathrm{all}} = \{w_1, \dots, w_\ell\}$), has $|A| = 3 + 6n + 18k + 3\ell$ vertices, and is constructible in polynomial time.

For any $\alpha \in \{0,1\}^n$, define
$$M_\alpha^{\mathrm{var}} := \{b, c\} \cup \{z'_j, z''_j : 1 \le j \le k\} \cup \bigcup_{i=1}^n \begin{cases} \{p_i, p'_i, p''_i\} & \text{if } \alpha(x_i) = 1, \\ \{\overline{p}_i, \overline{p}'_i, \overline{p}''_i\} & \text{if } \alpha(x_i) = 0, \end{cases}$$
$W_\alpha := \{w_r : \alpha \models f_r\}$, $W_{\mathrm{all}} := \{w_1, \dots, w_\ell\}$, and
$$M_\alpha := M_\alpha^{\mathrm{var}} \cup \{d\} \cup A_1 \cup A_2 \cup \widehat{A} \cup W_{\mathrm{all}}.$$

Notice that every $D_i$ satisfies hypotheses (1)–(3) of Lemma B for *every* DCS $M$ of $G$ (indeed, across all of $A \setminus D_i$: $D_i$ has no outgoing edges to $A \setminus D_i$, and its only external dominators are vertices $w_r$ dominating either $p_i$ or $\overline{p}_i$ — never both, since no clause is tautological — and no other vertex of $D_i$). Also $b, c$, and all $z'_j, z''_j$ are undominated in $G$, so they lie in *every* DCS of $G$.

**Claim (Forcing lemma for DCS).** If $M$ is any DCS of $G$ with $d \in M$, then $A_1 \cup A_2 \cup \widehat{A} \cup W_{\mathrm{all}} \subseteq M$.

*Proof of Claim.* For every $a \in A_1 \cup A_2$, the only dominators of $\widehat{a}$ are $b$ and $a$; since $\widehat{a} \succ d \in M$ and neither $b$ nor $a$ dominates $d$, neither can downward cover $\widehat{a}$, so $\widehat{a} \in M$. Next, for every $a \in A_1 \cup A_2$, we have $a \succ \widehat{a} \in M$, and since $b \not\succ a$ (repaired Construction 4.12), no dominator of $a$ in $G$ dominates $\widehat{a}$; hence $a \in M$. Finally, for every $r \in \{1, \dots, \ell\}$, the only dominator of $w_r$ is $b$, and $w_r \succ y_r \in M$ while $b \not\succ y_r$; hence $w_r \in M$. $\square$

**($\Rightarrow$) Suppose $\Psi$ is true.** Choose $\alpha \in \{0,1\}^n$ such that $\varphi(\alpha, y)$ is false for all $y \in \{0,1\}^k$.
- *$M_\alpha$ is a DCS:*
  - *Internal stability:* Edges inside $D_i \cap M_\alpha$ are blocked internally (Lemma B). Every edge $c \succ d$ is blocked by $d \succ z_1 \in M_\alpha$ ($c \not\succ z_1$). Every edge $b \succ \widehat{a}$ and $a \succ \widehat{a}$ is blocked by $\widehat{a} \succ d \in M_\alpha$. Every edge $\widehat{a} \succ d$ is blocked by $d \succ z_1 \in M_\alpha$ ($\widehat{a} \not\succ z_1$). Every edge $x \succ a$ ($x \in A_1 \cup A_2 \cup \{d\} \cup W_{\mathrm{all}}$, $a \in A_1 \cup A_2$) is blocked by $a \succ \widehat{a} \in M_\alpha$ ($x \not\succ \widehat{a}$). Every edge $b \succ w_r$ is blocked by $w_r \succ y_r \in M_\alpha$ ($b \not\succ y_r$). Every edge $w_r \succ v$ ($v \in D_i \cap M_\alpha$) is blocked by $v$'s out-neighbor in $D_i \cap M_\alpha$ (which $w_r$ does not dominate).
  - *External stability:* The only vertices in $A \setminus M_\alpha$ lie in $\bigcup_{i=1}^n (D_i \setminus M_\alpha^{\mathrm{var}})$, and each is downward covered by its predecessor in $D_i \cap M_\alpha^{\mathrm{var}}$ (since $D_i$ has no outgoing edges outside $D_i$).
- *$M_\alpha$ is minimal:* Suppose for contradiction that $M' \subsetneq M_\alpha$ is a DCS. By Lemma B and $M' \cap D_i \subseteq M_\alpha^{\mathrm{var}} \cap D_i$, we have $M_\alpha^{\mathrm{var}} \subseteq M'$. If $d \in M'$, then by the Forcing Claim $A_1 \cup A_2 \cup \widehat{A} \cup W_{\mathrm{all}} \subseteq M'$, so $M' = M_\alpha$, contradiction. Thus $d \notin M'$.
  - Since $d \notin M'$, every $\widehat{a} \in \widehat{A}$ has only $d$ as an out-neighbor, so $b \in M'$ downward covers $\widehat{a}$ in $M' \cup \{\widehat{a}\}$; by internal stability $\widehat{a} \notin M'$ for all $a \in A_1 \cup A_2$.
  - Therefore $d \notin M'$ can only be downward covered in $M' \cup \{d\}$ by its sole remaining dominator $c \in M'$. Since $c$ dominates no vertex of $A_1 \cup A_2$, external stability for $d$ forces $z_j \notin M'$ for all $j \in \{1, \dots, k\}$ and $y_r \notin M'$ for all $r \in \{1, \dots, \ell\}$.
  - For each $j \in \{1, \dots, k\}$, $z_j \notin M'$ must be downward covered by $z'_j$ or $z''_j$ (its only dominators besides $d \notin M'$). Since $z_j \succ u_j, \overline{u}_j$ while $z'_j \not\succ \overline{u}_j$ and $z''_j \not\succ u_j$, at most one of $u_j, \overline{u}_j$ can lie in $M'$. Now check hypotheses (1)–(3) of Lemma B for $C_{u_j}$ with respect to $M' \setminus C_{u_j}$: (1) all outgoing edges from $C_{u_j}$ to $A \setminus C_{u_j}$ go to $A_2 = \{y_1, \dots, y_\ell\}$ or $\widehat{A}$, and $y_r \notin M'$ for all $r$ while $\widehat{A} \cap M' = \emptyset$ (in particular all six $\widehat{a}$ for $a \in C_{u_j}$ lie outside $M'$); (2) $u'_j, u''_j, \overline{u}'_j, \overline{u}''_j$ have no incoming edges from $A \setminus C_{u_j}$; (3) the only dominators of $\{u_j, \overline{u}_j\}$ in $A \setminus C_{u_j}$ are $z_j, z'_j, z''_j$, and since $z_j \notin M'$, the only incoming edges from $M' \setminus C_{u_j}$ to $C_{u_j}$ are $z'_j \succ u_j$ and $z''_j \succ \overline{u}_j$, neither of which hits any other vertex of $C_{u_j}$. Thus Lemma B gives $M' \cap C_{u_j} \in \{\{u_j, u'_j, u''_j\}, \{\overline{u}_j, \overline{u}'_j, \overline{u}''_j\}\}$ (since $M' \cap C_{u_j} \neq C_{u_j}$). Define $\beta \in \{0,1\}^k$ by $\beta(y_j) = 1$ iff $u_j \in M'$.
  - Finally, consider any clause $f_r$ with $\alpha \not\models f_r$. Since $y_r \notin M'$ and $y_r$ has no out-neighbors in $M'$ (as $\widehat{y}_r \notin M'$), $y_r$ must be downward covered by some dominator in $M'$ — either $w_r$ or a vertex $u_j$ ($y_j \in f_r$) or $\overline{u}_j$ ($\neg y_j \in f_r$). However, $w_r$ cannot belong to $M'$: its sole dominator is $b \in M'$, and since $y_r \notin M'$ and $\alpha \not\models f_r$, $w_r$ has *no* out-neighbors in $M'$ at all, so $b$ would downward cover $w_r$, violating internal stability. Therefore some $u_j \in M'$ (with $y_j \in f_r$) or $\overline{u}_j \in M'$ (with $\neg y_j \in f_r$) exists, which means $\beta \models f_r$.
  - Hence $\varphi(\alpha, \beta)$ is true, contradicting the choice of $\alpha$.

Thus $M_\alpha$ is a minimal DCS containing $d$.

**($\Leftarrow$) Suppose $M$ is a minimal DCS containing $d$.**
1. By the Forcing Claim, $A_1 \cup A_2 \cup \widehat{A} \cup W_{\mathrm{all}} \subseteq M$, and $b, c, z'_j, z''_j \in M$.
2. By Lemma B, for each $i \in \{1, \dots, n\}$, $M \cap D_i \in \{\{p_i, p'_i, p''_i\}, \{\overline{p}_i, \overline{p}'_i, \overline{p}''_i\}, D_i\}$. If $M \cap D_i = D_i$ for some $i$, set $M' := M \setminus \{\overline{p}_i, \overline{p}'_i, \overline{p}''_i\} \subsetneq M$. Then $M'$ is still a DCS: the removed vertices are downward covered by $p_i, p'_i, p''_i$; internal stability within $D_i \cap M'$ holds (Lemma B); every $w_r \in M'$ still has $w_r \succ y_r \in M'$ blocking $b \succ w_r$, and $y_r \succ \widehat{y}_r \in M'$ still blocks $w_r \succ y_r$; every remaining edge $w_r \succ p_i$ is blocked by $p_i \succ p'_i \in M'$ ($w_r \not\succ p'_i$); and no other vertices have edges to or from $D_i$. This contradicts minimality of $M$.
3. Hence $M = M_\alpha$ for a unique $\alpha \in \{0,1\}^n$ defined by $\alpha(x_i) = 1$ iff $p_i \in M$.
4. Suppose for contradiction that $\varphi(\alpha, \beta)$ is true for some $\beta \in \{0,1\}^k$. Define
   $$M' := M_\alpha^{\mathrm{var}} \cup W_\alpha \cup \bigcup_{j=1}^k \begin{cases} \{u_j, u'_j, u''_j\} & \text{if } \beta(y_j) = 1, \\ \{\overline{u}_j, \overline{u}'_j, \overline{u}''_j\} & \text{if } \beta(y_j) = 0. \end{cases}$$
   Clearly $M' \subsetneq M_\alpha = M$ (since $d \in M \setminus M'$). Check $M'$ is a DCS:
   - *Internal stability:* Edges inside $D_i \cap M'$ and $C_{u_j} \cap M'$ are blocked internally. Every $w_r \in W_\alpha$ has an out-neighbor $v \in D_i \cap M'$ (since $\alpha \models f_r$) with $b \not\succ v$, blocking $b \succ w_r$. Every edge $w_r \succ v$ with $w_r \in W_\alpha$ and $v \in D_i \cap M'$ ($v \in \{p_i, \overline{p}_i\}$) is blocked by $v$'s 3-cycle successor $p'_i$ (resp. $\overline{p}'_i$) in $D_i \cap M'$, since $w_r$ dominates no other vertex of $D_i$. For each $j$, the edge $z'_j \succ u_j$ (when $\beta(y_j) = 1$) is blocked by $u_j \succ u'_j \in M'$ (as $z'_j \not\succ u'_j$), and the edge $z''_j \succ \overline{u}_j$ (when $\beta(y_j) = 0$) is blocked by $\overline{u}_j \succ \overline{u}'_j \in M'$ (as $z''_j \not\succ \overline{u}'_j$). Since $d, z_j, y_r, \widehat{a} \notin M'$ (all $j, r, a$), no other edges have both endpoints in $M'$.
   - *External stability:* $D_i \setminus M'$ and $C_{u_j} \setminus M'$ are covered internally (note $A_2 \cap M' = \widehat{A} \cap M' = \emptyset$, so $C_{u_j}$ has no out-neighbors in $M'$). Every $\widehat{a} \in \widehat{A}$ has no out-neighbor in $M'$ ($d \notin M'$), so $b$ covers $\widehat{a}$. $d$ has no out-neighbor in $M'$, so $c$ covers $d$. Each $z_j$ has only one literal out-neighbor in $M'$ ($u_j$ if $\beta(y_j)=1$, $\overline{u}_j$ if $\beta(y_j)=0$), so $z'_j$ (resp. $z''_j$) covers $z_j$. Each $w_r \notin W_\alpha$ has no out-neighbor in $M'$ (as $\alpha \not\models f_r$ and $y_r \notin M'$), so $b$ covers $w_r$. Each $y_r$ has no out-neighbor in $M'$ ($\widehat{y}_r \notin M'$), and since $(\alpha, \beta) \models f_r$, either $w_r \in W_\alpha \subseteq M'$ or some literal vertex $u_j / \overline{u}_j \in M'$ dominates and therefore downward covers $y_r$.
   This contradicts minimality of $M$.

Therefore $\forall y \in \{0,1\}^k,\ \neg\varphi(\alpha, y)$, so $\Psi$ is true. $\square$

---

## 5. Theorem 3: $\mathrm{MCu\text{-}UNIQUE}$ and $\mathrm{MCd\text{-}UNIQUE}$ are in $\Theta_2^p$

**Lemma C (Intersection characterization).** Let $G = (A, \succ)$ be a finite dominance graph, let $t \in \{u, d\}$, and suppose $G$ admits at least one $t$-CS. Define
$$U_t(G) := \bigcap \{B \subseteq A : B \text{ is a } t\text{-CS for } G\}.$$
Then $G$ has a unique minimal $t$-CS if and only if $U_t(G)$ is itself a $t$-CS for $G$.

*Proof.* ($\Rightarrow$) Suppose $M$ is the unique minimal $t$-CS for $G$. Because $A$ is finite, every $t$-CS $B$ contains at least one minimal $t$-CS, which must be $M$; hence $M \subseteq B$ for every $t$-CS $B$, giving $M \subseteq U_t(G)$. Conversely, $M$ is itself a $t$-CS, so $U_t(G) \subseteq M$. Thus $U_t(G) = M$, which is a $t$-CS.

($\Leftarrow$) Suppose $U_t(G)$ is a $t$-CS for $G$. For every minimal $t$-CS $M$, we have $U_t(G) \subseteq M$ by definition of $U_t(G)$; by minimality of $M$, we conclude $M = U_t(G)$. Hence $U_t(G)$ is the unique minimal $t$-CS. $\square$

**Theorem 3.** Both $\mathrm{MCu\text{-}UNIQUE}$ and $\mathrm{MCd\text{-}UNIQUE}$ belong to $\Theta_2^p = P^{\mathrm{NP}}_{\parallel}$.

*Proof.* Checking whether a given subset $B \subseteq A$ is a $t$-CS ($t \in \{u, d\}$) takes deterministic polynomial time $O(|A|^3)$. Hence the following problems are in $\mathrm{NP}$:
- $Q_t(G, x)$: "Does there exist a $t$-CS $B \subseteq A$ with $x \notin B$?"
- $E_d(G)$: "Does there exist a DCS $B \subseteq A$?"

Given $G = (A, \succ)$:
- For $\mathrm{MCu\text{-}UNIQUE}$ and $\mathrm{MCd\text{-}UNIQUE}$, note that $A$ itself need not be a UCS (for example, in the 2-vertex graph $x \succ y$, the unique minimal UCS is $\{x\}$, not $\{x, y\}$); rather than invoking an external existence theorem for UCS, we simply include the single parallel $\mathrm{NP}$ query $E_t(G)$ ("Does there exist a $t$-CS $B \subseteq A$?") for both $t = u$ and $t = d$.
- In parallel, ask the $|A| + 1$ queries $E_t(G)$ and $\{Q_t(G, x) : x \in A\}$ to the $\mathrm{NP}$ oracle.
- Form $U := \{x \in A : Q_t(G, x) \text{ answered NO}\}$. Clearly $U = U_t(G)$ whenever $E_t(G)$ answers YES.
- Accept iff $E_t(G)$ answered YES **and** $U$ is a $t$-CS for $G$ (verified in $O(|A|^3)$ deterministic time).

By Lemma C, this algorithm is exact for both $t = u$ and $t = d$, makes $|A| + 1$ nonadaptive (parallel) queries to $\mathrm{NP}$, and runs in polynomial time. Therefore $\mathrm{MCu\text{-}UNIQUE}, \mathrm{MCd\text{-}UNIQUE} \in \Theta_2^p$. $\square$

*(Remark: Catching that $A$ itself need not be a UCS — e.g., in the 2-vertex graph $x \succ y$, the unique minimal UCS is $\{x\}$, not $A$ — makes the parallel query $E_u(G)$ cleanly self-contained without invoking external existence results. Of course, by Brandt–Fischer 2008, $E_u(G)$ always answers YES for every finite dominance graph, while $E_d(G)$ can answer NO.)*

---

## 6. Updated Table 1 Rows (`arXiv:0901.3692v3`, p. 5; *ToCS* 2013, Tables 1–2 p. 8)

| Problem | Previous (`0901.3692v3` / *ToCS* 2013) | New (this proof) |
|---|---|---|
| `MCu-MEMBER` | $\Theta_2^p$-hard and in $\Sigma_2^p$ | **$\Sigma_2^p$-complete** (Theorem 1) |
| `MCd-MEMBER` | $\Theta_2^p$-hard and in $\Sigma_2^p$ | **$\Sigma_2^p$-complete** (Theorem 2) |
| `MCu-UNIQUE` | $\mathrm{coNP}$-hard and in $\Sigma_2^p$ | $\mathrm{coNP}$-hard and **in $\Theta_2^p$** (Theorem 3) |
| `MCd-UNIQUE` | $\mathrm{coNP}$-hard and in $\Sigma_2^p$ | $\mathrm{coNP}$-hard and **in $\Theta_2^p$** (Theorem 3) |

*(Note: `MSCu-UNIQUE`, `MSCd-MEMBER`, `MSCd-MEMBER-ALL`, and `MSCd-UNIQUE` remain $\mathrm{coNP}$-hard and in $\Theta_2^p$; `MCu-UNIQUE` and `MCd-UNIQUE` now match them.)*

## 7. Verification Summary

`verify.py` is pure-integer, zero-float, zero-division, zero-mod, zero-bitwise, imports only `{'ast', 'sys'}`, and performs:
1. Self-AST audit (`AST_AUDIT_OK`).
2. Exhaustive verification of Lemma A ($2^4 = 16$ subsets of $C_4$) and Lemma B ($2^6 = 64$ subsets of $D_6$ across all $4$ external-covering subsets of $\{p, \overline{p}\}$).
3. Verification of Construction 4.12 (`b \succ \widehat{a}, a \succ \widehat{a}, \widehat{a} \succ d` yields internal stability of $A$, whereas hypothetically adding $b \succ a$ breaks it).
4. Verification of Theorem 1 (`MCu-MEMBER`) and Theorem 2 (`MCd-MEMBER`) across `12` distinct $\Sigma_2$-QBF instances (covering $n \in \{1, 2\}$, $k \in \{1, 2\}$, $\ell \in \{2, \dots, 5\}$, both TRUE and FALSE, absent $y$-variable, all clauses satisfied by $x$ in `T2_x0_or_both`, pure-$y$ unit clause, contradictory $y$-clauses, and $e_s \succ u_j$ blocker cases), including component-level brute-force minimal-UCS / minimal-DCS checking on small instances (fixing the proved structural reductions from Lemmas A–B, $\{a_1, a_2, a_3\}$, the $\{e_r, e'_r\}$ twin property, and the DCS Forcing Claim).
5. Exhaustive verification of Lemma C / Theorem 3 (`MCu-UNIQUE` and `MCd-UNIQUE`) on all $27$ dominance graphs on $3$ vertices, $200$ deterministic pseudo-random dominance graphs on $4$ and $5$ vertices, and $5$ explicit multi-minimal graphs ($C_4$, $D_6$, $C_4$ + isolated, $C_4$ + edge, $D_6$ + isolated), covering unique, multiple-minimal, zero-DCS, and $A$-not-UCS graphs.

## 8. Scope and Non-Claims

- **Upper bounds only for `MCu-UNIQUE` and `MCd-UNIQUE`:** Theorem 3 lowers both upper bounds from $\Sigma_2^p$ to $\Theta_2^p$; exact completeness (between $\mathrm{coNP}$-hard and $\Theta_2^p$) is **not** claimed.
- **Other Table 1 and search problems:** `MSCu-UNIQUE`, `MSCd-MEMBER`, `MSCd-MEMBER-ALL`, and `MSCd-UNIQUE` remain $\mathrm{coNP}$-hard and in $\Theta_2^p$; the search problems (`FIND`) remain unresolved beyond not belonging to $\mathrm{P}$ unless $\mathrm{P} = \mathrm{NP}$. None of these are claimed here.
- **Primary-source caveat:** Both `arXiv:0901.3692v3` and the author-hosted *Theory of Computing Systems* (2013) journal manuscript (`parallelcovering_journal.pdf`, where Tables 1–2 p. 8 retain the same bounds and Section 6 p. 31 explicitly leaves these complexity gaps open) were checked; the Springer-typeset paywalled PDF (`doi:10.1007/s00224-012-9437-9`) was not separately downloaded.
- **Formalization and peer review:** This is a written mathematical proof supported by finite-instance sanity checks, not a proof-assistant mechanization (e.g., Lean) and not external peer review.
