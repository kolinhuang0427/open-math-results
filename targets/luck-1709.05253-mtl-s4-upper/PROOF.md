# Tight Complexity Upper Bounds for Lax Modal Team Logic on Restricted Frame Classes (`K, D, T, K4, D4, S4` and Beyond)

**Target:** Open question in Martin Lück, *"Canonical Models and the Complexity of Modal Team Logic"*, `arXiv:1709.05253v5` / *Logical Methods in Computer Science* **15**(2:2), 2019 (`doi:10.23638/LMCS-15(2:2)2019`, `thm:complexity-s4`, `main.tex` L2648–2650, `Conclusion` L2742–2744), and restated open in Lück's PhD dissertation (*"Team Logic: Axioms, Expressiveness, Complexity"*, `doi:10.15488/9376`, 2020, Theorem 4.35, pp. 120–121):
> Other obvious open questions are the upper bounds for Theorem~\ref{thm:complexity-strict} and~\ref{thm:complexity-s4}...

*(Companion result `luck-1709.05253-mtl-strict-undec` resolved `thm:complexity-strict` [strict semantics] by showing undecidability already at `k = 1`; this document resolves `thm:complexity-s4` [standard **lax** semantics on restricted frame classes].)*

**Main Theorem.** Under standard (lax) team semantics:
1. *(Exact completeness on all 6 classes of Lück 2019 §6.2)* For every frame class $\mathcal{C} \in \{\mathsf{K}, \mathsf{D}, \mathsf{T}, \mathsf{K4}, \mathsf{D4}, \mathsf{S4}\}$:
   - $\mathrm{SAT}(\mathrm{MTL}, \mathcal{C})$ and $\mathrm{VAL}(\mathrm{MTL}, \mathcal{C})$ are **$\mathrm{TOWER}(\mathrm{poly})$-complete**;
   - for every fixed $k \ge 0$, $\mathrm{SAT}(\mathrm{MTL}_k, \mathcal{C})$ and $\mathrm{VAL}(\mathrm{MTL}_k, \mathcal{C})$ are **$\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$-complete** (under logspace reductions).
2. *(Upper bounds on symmetric and Euclidean classes)* For every $\mathcal{C} \in \{\mathsf{KB}, \mathsf{B}, \mathsf{K45}, \mathsf{KD45}, \mathsf{S5}\}$:
   - $\mathrm{SAT}(\mathrm{MTL}, \mathcal{C}), \mathrm{VAL}(\mathrm{MTL}, \mathcal{C}) \in \mathrm{TOWER}(\mathrm{poly})$;
   - for every fixed $k \ge 0$, $\mathrm{SAT}(\mathrm{MTL}_k, \mathcal{C}), \mathrm{VAL}(\mathrm{MTL}_k, \mathcal{C}) \in \mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$.
3. *(Finite model property)* For every $\mathcal{C}$ among all 11 classes above, every satisfiable $\varphi \in \mathrm{MTL}_k^\Phi$ over $\mathcal{C}$ has a model in $\mathcal{C}$ with at most $|\mathbb{T}_k(\Phi)| \le \exp_{k+1}(\max(1, |\Phi|) + k)$ worlds, so $\mathrm{SAT}(\mathrm{MTL}_k, \mathcal{C}) = \mathrm{FinSAT}(\mathrm{MTL}_k, \mathcal{C})$ and $\mathrm{SAT}(\mathrm{MTL}, \mathcal{C}) = \mathrm{FinSAT}(\mathrm{MTL}, \mathcal{C})$.

---

## 1. Preliminaries

Following Lück (`arXiv:1709.05253v5`, Sections 2–4, `main.tex` L338–364, L424–478, L586–609, L2635–2650):

- **Syntax and lax semantics:** $\mathrm{MTL}^\Phi_k$ consists of modal team logic formulas over finite variable set $\Phi$ with modal depth $\le k$, using classical $\mathrm{ML}$ atoms, team negation $\sim$, conjunction $\land$, **lax** splitting disjunction $\lor$, lax diamond $\Diamond$, and box $\Box$.
- **Frame classes** for a frame $F = (W, R)$:
  - $\mathsf{K}$: all frames;
  - $\mathsf{D}$ (serial): $\forall w\,\exists v\,((w, v) \in R)$;
  - $\mathsf{T}$ (reflexive): $\forall w\,((w, w) \in R)$;
  - $\mathsf{K4}$ (transitive): $\forall u, v, w\,((u, v) \in R \land (v, w) \in R \implies (u, w) \in R)$;
  - $\mathsf{D4} = \mathsf{D} \cap \mathsf{K4}$; $\quad \mathsf{S4} = \mathsf{T} \cap \mathsf{K4}$;
  - $\mathsf{KB}$ (symmetric): $\forall u, v\,((u, v) \in R \implies (v, u) \in R)$; $\quad \mathsf{B} = \mathsf{T} \cap \mathsf{KB}$;
  - $\mathsf{K45}$ (transitive and Euclidean, where Euclidean is $\forall u, v, w\,((u, v) \in R \land (u, w) \in R \implies (v, w) \in R)$); $\quad \mathsf{KD45} = \mathsf{D} \cap \mathsf{K45}$; $\quad \mathsf{S5} = \mathsf{T} \cap \mathsf{KB} \cap \mathsf{K4}$ (equivalence relations).
- **Complexity classes:** $\exp_0(n) := n$ and $\exp_{k+1}(n) := 2^{\exp_k(n)}$. $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_k)$ is the class of problems decided by an alternating Turing machine in runtime $\exp_k(p(n))$ with $p(n)$ alternations for a polynomial $p$. $\mathrm{TOWER}(\mathrm{poly})$ is the class of problems decided by a deterministic Turing machine in time (or space) $\exp_{p(n)}(1)$ for a polynomial $p$.
- **Bisimulation invariance (Lück 2019, `prop:mtl-bisim-types`, `main.tex` L586–609):** For finite $\Phi$ and $k \ge 0$, write $(\mathcal{K}_1, w_1) \bis_k^\Phi (\mathcal{K}_2, w_2)$ for standard $k$-bisimulation and $(\mathcal{K}_1, T_1) \bis_k^\Phi (\mathcal{K}_2, T_2)$ if $\forall w_1 \in T_1\,\exists w_2 \in T_2\,(w_1 \bis_k^\Phi w_2)$ and vice versa (with $\emptyset \bis_k^\Phi \emptyset$). Then $(\mathcal{K}_1, T_1) \bis_k^\Phi (\mathcal{K}_2, T_2)$ implies $(\mathcal{K}_1, T_1) \models \varphi \iff (\mathcal{K}_2, T_2) \models \varphi$ for all $\varphi \in \mathrm{MTL}_k^\Phi$ (under lax semantics).

---

## 2. Finite $(\Phi, k)$-Types and Type-Space Cardinality

Fix a finite set $\Phi$ and put $m := \max(1, |\Phi|)$. Define the finite sets $\mathbb{T}_j(\Phi)$ ($j \ge 0$) inductively:
$$\mathbb{T}_0(\Phi) := \mathcal{P}(\Phi), \qquad \mathbb{T}_j(\Phi) := \mathcal{P}(\Phi) \times \mathcal{P}(\mathbb{T}_{j-1}(\Phi)) \;\;(j \ge 1).$$
Define the root label $\mathrm{lab}(t) \in \mathcal{P}(\Phi)$ by $\mathrm{lab}(t) := t$ for $t \in \mathbb{T}_0(\Phi)$ and $\mathrm{lab}((\ell, S)) := \ell$ for $(\ell, S) \in \mathbb{T}_j(\Phi)$ ($j \ge 1$). For $j \ge 1$, write $\mathrm{succ}((\ell, S)) := S \subseteq \mathbb{T}_{j-1}(\Phi)$, and define the projection $\mathrm{drop} : \mathbb{T}_j(\Phi) \to \mathbb{T}_{j-1}(\Phi)$ inductively by:
$$\mathrm{drop}((\ell, S)) := \ell \;\;(j = 1), \qquad \mathrm{drop}((\ell, S)) := \bigl(\ell,\, \{\mathrm{drop}(s) \mid s \in S\}\bigr) \;\;(j \ge 2).$$
For any Kripke $\Phi$-structure $\mathcal{K} = (W, R, V)$ and $w \in W$, define the $j$-type $\mathrm{tp}_j^{\mathcal{K}}(w) \in \mathbb{T}_j(\Phi)$ inductively:
$$\mathrm{tp}_0^{\mathcal{K}}(w) := V^{-1}(w) = \{p \in \Phi \mid w \in V(p)\}, \qquad \mathrm{tp}_j^{\mathcal{K}}(w) := \bigl(\mathrm{tp}_0^{\mathcal{K}}(w),\, \{\mathrm{tp}_{j-1}^{\mathcal{K}}(v) \mid v \in Rw\}\bigr) \;\;(j \ge 1).$$

**Lemma 1 (Basic properties of `tp` and `drop`).**
1. For every $j \ge 1$ and $w \in W$, $\mathrm{drop}(\mathrm{tp}_j^{\mathcal{K}}(w)) = \mathrm{tp}_{j-1}^{\mathcal{K}}(w)$.
2. For all $j \ge 0$ and worlds $u, v$ in $\mathcal{K}$, $\mathrm{tp}_j^{\mathcal{K}}(u) = \mathrm{tp}_j^{\mathcal{K}}(v) \iff (\mathcal{K}, u) \bis_j^\Phi (\mathcal{K}, v)$.
3. For all $0 \le r \le j$, $\mathrm{tp}_j^{\mathcal{K}}(u) = \mathrm{tp}_j^{\mathcal{K}}(v) \implies \mathrm{tp}_r^{\mathcal{K}}(u) = \mathrm{tp}_r^{\mathcal{K}}(v)$.
4. For all $k \ge 0$, $|\mathbb{T}_k(\Phi)| \le \exp_{k+1}(m + k)$.

*Proof.*
1. For $j = 1$, $\mathrm{drop}(\mathrm{tp}_1(w)) = \mathrm{tp}_0(w)$ by definition. For $j \ge 2$, $\mathrm{drop}(\mathrm{tp}_j(w)) = (\mathrm{tp}_0(w), \{\mathrm{drop}(\mathrm{tp}_{j-1}(v)) \mid v \in Rw\}) = (\mathrm{tp}_0(w), \{\mathrm{tp}_{j-2}(v) \mid v \in Rw\}) = \mathrm{tp}_{j-1}(w)$ by IH.
2. Immediate induction on $j$: atoms agree iff $\mathrm{tp}_0(u) = \mathrm{tp}_0(v)$, and forth/back at depth $j$ hold iff $\{\mathrm{tp}_{j-1}(x) \mid x \in Ru\} = \{\mathrm{tp}_{j-1}(y) \mid y \in Rv\}$.
3. Iterate part (1) $j - r$ times.
4. First verify two elementary inequalities:
   - *(a)* For all $k \ge 1$ and $a \ge 1$: $2 \cdot \exp_k(a) \le \exp_k(a + 1)$.
     *Proof:* For $k = 1$, $2 \cdot 2^a = 2^{a+1}$. For $k \ge 2$, $2 \cdot \exp_k(a) = 2^{1 + \exp_{k-1}(a)} \le 2^{2 \cdot \exp_{k-1}(a)} \le 2^{\exp_{k-1}(a+1)} = \exp_k(a+1)$ (since $\exp_{k-1}(a) \ge 1$ and by IH).
   - *(b)* For all $r \ge 1$ and $x \ge 0$: $x \le \exp_r(x)$.
     *Proof:* $x \le 2^x = \exp_1(x)$ for all $x \ge 0$; iterate.
   Now induct on $k \ge 0$: for $k = 0$, $|\mathbb{T}_0(\Phi)| = 2^{|\Phi|} \le 2^m = \exp_1(m)$. For $k \ge 1$, since $m \le \exp_k(m) \le \exp_k(m + k - 1)$ (by (b) and monotonicity of $\exp_k$) and $|\mathbb{T}_{k-1}(\Phi)| \le \exp_k(m + k - 1)$ (by IH),
   $$|\mathbb{T}_k(\Phi)| = 2^{|\Phi| + |\mathbb{T}_{k-1}(\Phi)|} \le 2^{m + \exp_k(m + k - 1)} \le 2^{2 \cdot \exp_k(m + k - 1)} \le 2^{\exp_k(m + k)} = \exp_{k+1}(m + k),$$
   applying (a) in the penultimate inequality. $\square$

---

## 3. The Bounded-Size Frame-Preserving $k$-Type Quotient Model

Notice that we do **not** construct the entire universal canonical model; rather, given **any** structure $(\mathcal{K}, T)$ in frame class $\mathcal{C}$, we collapse it directly onto the set of $k$-types realized inside $\mathcal{K}$! This avoids any need to characterize $\mathcal{C}$-realizability syntactically, while preserving both the frame class $\mathcal{C}$ and $k$-team-bisimulation!

### Theorem 1 (Frame-Preserving Small Model Theorem for Lax $\mathrm{MTL}_k$)

Let $\mathcal{C} \in \{\mathsf{K}, \mathsf{D}, \mathsf{T}, \mathsf{K4}, \mathsf{D4}, \mathsf{S4}, \mathsf{KB}, \mathsf{B}, \mathsf{K45}, \mathsf{KD45}, \mathsf{S5}\}$, let $\Phi \subseteq \mathcal{P}$ be finite, and let $k \ge 0$. Suppose $(\mathcal{K}, T)$ is a structure with team over $\Phi$ whose frame $(W, R)$ lies in $\mathcal{C}$. Then there exists a finite structure $(\mathcal{K}', T')$ over $\Phi$ such that:
1. $(W', R') \in \mathcal{C}$;
2. $1 \le |W'| \le |\mathbb{T}_k(\Phi)| \le \exp_{k+1}(\max(1, |\Phi|) + k)$;
3. $(\mathcal{K}', T') \bis_k^\Phi (\mathcal{K}, T)$, and hence for every $\varphi \in \mathrm{MTL}_k^\Phi$, $(\mathcal{K}', T') \models \varphi \iff (\mathcal{K}, T) \models \varphi$.

*Proof.* If $W = \emptyset$ (so $T = \emptyset$), let $\mathcal{K}'$ be a 1-world structure with the unique reflexive self-loop and arbitrary valuation, and set $T' := \emptyset$; then $(W', R') \in \mathcal{C}$ for all 11 classes, $|W'| = 1 \le |\mathbb{T}_k(\Phi)|$, and $(\mathcal{K}', \emptyset) \bis_k^\Phi (\mathcal{K}, \emptyset)$.

Now assume $W \neq \emptyset$. Set
$$W' := \{\mathrm{tp}_k^{\mathcal{K}}(w) \mid w \in W\} \subseteq \mathbb{T}_k(\Phi), \qquad T' := \{\mathrm{tp}_k^{\mathcal{K}}(w) \mid w \in T\} \subseteq W',$$
and define $V'(p) := \{t \in W' \mid p \in \mathrm{lab}(t)\}$ for every $p \in \Phi$. Clearly $1 \le |W'| \le |\mathbb{T}_k(\Phi)| \le \exp_{k+1}(\max(1, |\Phi|) + k)$ by Lemma 1(4).

**Case $k = 0$:** Put $R' := W' \times W'$ (the total relation on $W'$). It is reflexive, serial, transitive, symmetric, and Euclidean, hence belongs to all 11 classes. Moreover, for every $w \in W$, $(V')^{-1}(\mathrm{tp}_0^{\mathcal{K}}(w)) = \mathrm{tp}_0^{\mathcal{K}}(w) = V^{-1}(w)$, so $(\mathcal{K}', \mathrm{tp}_0^{\mathcal{K}}(w)) \bis_0^\Phi (\mathcal{K}, w)$ and hence $(\mathcal{K}', T') \bis_0^\Phi (\mathcal{K}, T)$.

**Case $k \ge 1$:** Define the quotient relation $R' \subseteq W' \times W'$ according to $\mathcal{C}$:
- **Group I ($\mathsf{K}, \mathsf{D}, \mathsf{T}$):** $\;(t_1, t_2) \in R' \iff \mathrm{drop}(t_2) \in \mathrm{succ}(t_1)$.
- **Group II ($\mathsf{K4}, \mathsf{D4}, \mathsf{S4}$):** $\;(t_1, t_2) \in R' \iff \mathrm{drop}(t_2) \in \mathrm{succ}(t_1) \;\land\; \mathrm{succ}(t_2) \subseteq \mathrm{succ}(t_1)$.
- **Group III ($\mathsf{KB}, \mathsf{B}$):** $\;(t_1, t_2) \in R' \iff \mathrm{drop}(t_2) \in \mathrm{succ}(t_1) \;\land\; \mathrm{drop}(t_1) \in \mathrm{succ}(t_2)$.
- **Group IV ($\mathsf{K45}, \mathsf{KD45}$):** $\;(t_1, t_2) \in R' \iff \mathrm{drop}(t_2) \in \mathrm{succ}(t_1) \;\land\; \mathrm{succ}(t_2) = \mathrm{succ}(t_1)$.
- **Group V ($\mathsf{S5}$):** $\;(t_1, t_2) \in R' \iff \mathrm{succ}(t_1) = \mathrm{succ}(t_2)$.

**Claim A (Homomorphism property — `R` pushes forward to `R'`):**
For every $(w, v) \in R$, we have $(\mathrm{tp}_k^{\mathcal{K}}(w),\, \mathrm{tp}_k^{\mathcal{K}}(v)) \in R'$.

*Proof of Claim A.* Write $t_1 := \mathrm{tp}_k^{\mathcal{K}}(w)$ and $t_2 := \mathrm{tp}_k^{\mathcal{K}}(v)$. By Lemma 1(1), $\mathrm{drop}(t_2) = \mathrm{tp}_{k-1}^{\mathcal{K}}(v) \in \mathrm{succ}(t_1)$ unconditionally (covering Group I).
- *Group II:* If $s \in \mathrm{succ}(t_2)$, then $s = \mathrm{tp}_{k-1}^{\mathcal{K}}(z)$ for some $z \in Rv$. By transitivity of $R$, $z \in Rw$, so $s \in \mathrm{succ}(t_1)$. Hence $\mathrm{succ}(t_2) \subseteq \mathrm{succ}(t_1)$.
- *Group III:* By symmetry of $R$, $w \in Rv$, so by Lemma 1(1), $\mathrm{drop}(t_1) = \mathrm{tp}_{k-1}^{\mathcal{K}}(w) \in \mathrm{succ}(t_2)$.
- *Group IV:* $\mathrm{succ}(t_2) \subseteq \mathrm{succ}(t_1)$ holds by transitivity as in Group II. Conversely, if $s \in \mathrm{succ}(t_1)$, then $s = \mathrm{tp}_{k-1}^{\mathcal{K}}(z)$ for some $z \in Rw$. Since $v, z \in Rw$, the Euclidean property of $R$ yields $z \in Rv$, so $s \in \mathrm{succ}(t_2)$. Hence $\mathrm{succ}(t_2) = \mathrm{succ}(t_1)$.
- *Group V:* Since $R$ is transitive and symmetric (hence Euclidean), $\mathrm{succ}(t_2) = \mathrm{succ}(t_1)$ as in Group IV. $\square$

**Claim B (Frame preservation: $(W', R') \in \mathcal{C}$):**
- *$\mathsf{K}$:* vacuous.
- *Serial ($\mathsf{D}, \mathsf{D4}, \mathsf{KD45}$):* Given $t_1 = \mathrm{tp}_k^{\mathcal{K}}(w) \in W'$, seriality of $R$ yields $v \in Rw$, and Claim A yields $(t_1, \mathrm{tp}_k^{\mathcal{K}}(v)) \in R'$.
- *Reflexive ($\mathsf{T}, \mathsf{S4}, \mathsf{B}, \mathsf{S5}$):* Given $t_1 = \mathrm{tp}_k^{\mathcal{K}}(w) \in W'$, $(w, w) \in R$ and Claim A yield $(t_1, t_1) \in R'$.
- *Transitive ($\mathsf{K4}, \mathsf{D4}, \mathsf{S4}$):* If $(t_1, t_2), (t_2, t_3) \in R'$, then $\mathrm{succ}(t_3) \subseteq \mathrm{succ}(t_2) \subseteq \mathrm{succ}(t_1)$ and $\mathrm{drop}(t_3) \in \mathrm{succ}(t_2) \subseteq \mathrm{succ}(t_1)$, so $(t_1, t_3) \in R'$.
- *Symmetric ($\mathsf{KB}, \mathsf{B}$):* The defining condition of Group III is symmetric in $(t_1, t_2)$.
- *Transitive & Euclidean ($\mathsf{K45}, \mathsf{KD45}$):* Transitivity holds identically to Group II (with equality in place of $\subseteq$). For Euclidean, if $(t_1, t_2), (t_1, t_3) \in R'$, then $\mathrm{succ}(t_2) = \mathrm{succ}(t_1) = \mathrm{succ}(t_3)$ and $\mathrm{drop}(t_3) \in \mathrm{succ}(t_1) = \mathrm{succ}(t_2)$, so $(t_2, t_3) \in R'$.
- *$\mathsf{S5}$:* $\mathrm{succ}(t_1) = \mathrm{succ}(t_2)$ is an equivalence relation (reflexive, symmetric, transitive). $\square$

**Claim C (Preservation of $k$-bisimulation):**
For every $j \in \{0, 1, \dots, k\}$ and every $w \in W$, $(\mathcal{K}', \mathrm{tp}_k^{\mathcal{K}}(w)) \bis_j^\Phi (\mathcal{K}, w)$.

*Proof of Claim C.* By induction on $j$. For $j = 0$, $(V')^{-1}(\mathrm{tp}_k^{\mathcal{K}}(w)) = \mathrm{lab}(\mathrm{tp}_k^{\mathcal{K}}(w)) = \mathrm{tp}_0^{\mathcal{K}}(w) = V^{-1}(w)$.

For $1 \le j \le k$, assume the claim holds for $j - 1$ (for all worlds in $W$). Fix $w \in W$ and write $t_1 := \mathrm{tp}_k^{\mathcal{K}}(w)$. Atoms match as above.
- *Forth ($\mathcal{K}' \to \mathcal{K}$):* Let $t_2 \in R' t_1$. Since $t_2 \in W'$, write $t_2 = \mathrm{tp}_k^{\mathcal{K}}(u)$ for some $u \in W$. In Groups I–IV, $(t_1, t_2) \in R'$ directly gives $\mathrm{drop}(t_2) \in \mathrm{succ}(t_1)$. In Group V ($\mathsf{S5}$), reflexivity of $R$ gives $u \in Ru$, so $\mathrm{drop}(t_2) = \mathrm{tp}_{k-1}^{\mathcal{K}}(u) \in \mathrm{succ}(t_2) = \mathrm{succ}(t_1)$. Thus in **all** 11 classes, by Lemma 1(1),
  $$\mathrm{tp}_{k-1}^{\mathcal{K}}(u) = \mathrm{drop}(t_2) \in \mathrm{succ}(t_1) = \{\mathrm{tp}_{k-1}^{\mathcal{K}}(v) \mid v \in Rw\}.$$
  Choose $v \in Rw$ with $\mathrm{tp}_{k-1}^{\mathcal{K}}(v) = \mathrm{tp}_{k-1}^{\mathcal{K}}(u)$. Since $j - 1 \le k - 1$, Lemma 1(2)–(3) yields $(\mathcal{K}, u) \bis_{j-1}^\Phi (\mathcal{K}, v)$. By IH applied to $u$, $(\mathcal{K}', t_2) \bis_{j-1}^\Phi (\mathcal{K}, u)$. By transitivity of $\bis_{j-1}^\Phi$, $(\mathcal{K}', t_2) \bis_{j-1}^\Phi (\mathcal{K}, v)$.
- *Back ($\mathcal{K} \to \mathcal{K}'$):* Let $v \in Rw$. Put $t_2 := \mathrm{tp}_k^{\mathcal{K}}(v) \in W'$. By Claim A, $t_2 \in R' t_1$. By IH applied to $v$, $(\mathcal{K}', t_2) \bis_{j-1}^\Phi (\mathcal{K}, v)$. $\square$

Taking $j = k$ in Claim C gives $(\mathcal{K}', \mathrm{tp}_k^{\mathcal{K}}(w)) \bis_k^\Phi (\mathcal{K}, w)$ for all $w \in W$, hence $(\mathcal{K}', T') \bis_k^\Phi (\mathcal{K}, T)$. By Lück 2019 `prop:mtl-bisim-types`, $(\mathcal{K}', T') \models \varphi \iff (\mathcal{K}, T) \models \varphi$ for all $\varphi \in \mathrm{MTL}_k^\Phi$. This establishes Theorem 1 (and immediately gives the finite model property, item 3 of the Main Theorem). $\square$

*(Remark: Notice that in Group II, `drop(t_2) ∈ succ(t_1)` alone is **not** transitive; the extra condition `succ(t_2) ⊆ succ(t_1)` restores transitivity cleanly while still holding for all actual $R$-edges via Claim A. Similarly, in Group IV, `succ(t_2) = succ(t_1)` enforces both transitivity and the Euclidean condition. Notice also that for $\mathsf{K}$, our quotient avoids the $k$-layer blowup and keeps $|W'| \le |\mathbb{T}_k(\Phi)|$.)*

---

## 4. Complexity Analysis (Proof of the Main Theorem)

### Alternating Algorithm for $\mathrm{SAT}(\mathrm{MTL}_k, \mathcal{C})$

Given $\varphi \in \mathrm{MTL}_k$ (with $n := |\varphi| \ge 1$, $\Phi := \mathrm{Prop}(\varphi)$, $m := \max(1, |\Phi|) \le n$), let $N := \exp_{k+1}(m + k)$:
1. **Existentially guess** an integer $1 \le M \le N$, a directed graph $(W', R')$ on $W' = \{1, \dots, M\}$ (as an $M \times M$ adjacency matrix), a valuation $V' : \Phi \to \mathcal{P}(W')$ (an $M \times |\Phi|$ bit matrix), and a team $T' \subseteq W'$ (an $M$-bit vector). Total bits guessed: $M^2 + M|\Phi| + M \le 3 N^2$ (for $m \le N$).
2. **Deterministically verify** $(W', R') \in \mathcal{C}$:
   - $\mathsf{K}$: immediate; $\mathsf{D}$: check $\forall u\,\exists v\,R'(u, v)$ in $O(M^2)$; $\mathsf{T}$: check $\forall u\,R'(u, u)$ in $O(M)$;
   - $\mathsf{K4}$: check $\forall u, v, w\,(R'(u, v) \land R'(v, w) \implies R'(u, w))$ in $O(M^3)$;
   - $\mathsf{KB}$: check $\forall u, v\,(R'(u, v) \implies R'(v, u))$ in $O(M^2)$;
   - Euclidean: check $\forall u, v, w\,(R'(u, v) \land R'(u, w) \implies R'(v, w))$ in $O(M^3)$.
   Each of the 11 classes takes time $O(M^3)$ (writing coordinates in binary adds a factor $O(\log M)$ on a single-tape Turing machine, absorbed in $O(M^4)$).
3. **Model-check** $((W', R', V'), T') \models \varphi$ via the standard alternating procedure for lax $\mathrm{MTL}$ (Müller 2014; Lück 2019 `thm:k-membership`, `main.tex` L809–814):
   - Track the current subformula occurrence $\psi$ and current team $S \subseteq W'$ (as an $M$-bit vector).
   - *Classical $\alpha \in \mathrm{ML}$:* deterministically compute $\{w \in W' \mid w \models_{\mathrm{ML}} \alpha\}$ bottom-up as $M$-bit vectors in time $O(|\alpha| \cdot M^3)$ (for $\Box \beta$ / $\Diamond \beta$, scan $R'$ in $O(M^3)$) and accept iff $S$ is a subset.
   - *$\sim \psi_1$:* toggle existential/universal mode (swap accept/reject) and recurse on $\psi_1, S$.
   - *$\psi_1 \land \psi_2$:* universally branch to $(\psi_1, S)$ and $(\psi_2, S)$.
   - *$\psi_1 \lor \psi_2$:* existentially guess $S_1, S_2 \subseteq W'$ ($2M$ bits), deterministically verify $S_1 \cup S_2 = S$ ($O(M)$), then universally branch to $(\psi_1, S_1)$ and $(\psi_2, S_2)$.
   - *$\Diamond \psi_1$:* existentially guess $S' \subseteq W'$ ($M$ bits), deterministically verify $S [R'] S'$ ($O(M^3)$), and recurse on $(\psi_1, S')$.
   - *$\Box \psi_1$:* deterministically compute $S' := R'[S]$ ($O(M^3)$) and recurse on $(\psi_1, S')$.

*Correctness:* Immediate from Theorem 1 (if $\varphi \in \mathrm{SAT}(\mathrm{MTL}_k, \mathcal{C})$, a witnessing model with $1 \le M \le N$ exists and causes step 3 to accept; conversely, any accepting guess directly witnesses $\varphi \in \mathrm{SAT}(\mathrm{MTL}_k, \mathcal{C})$).

*Alternations:* At most $1$ initial existential phase (steps 1–2) plus at most $2$ alternations per AST node of $\varphi$ in step 3, hence at most $2n + 2 = O(n)$ alternations (polynomial in $n$).

*Runtime:* There is a fixed constant $c \ge 1$ such that the total runtime (even on a single-tape alternating Turing machine, accounting for $O(\log M)$-bit indexing) is at most $c \cdot n^2 \cdot N^4$ (for $n \ge 1$, $N \ge 2$). Let $c_0 := \lceil \log_2 c \rceil + 1$. Then:
$$c \cdot n^2 \cdot N^4 = 2^{\log_2 c + 2\log_2 n + 4\exp_k(m + k)} \le 2^{c_0 + 2n + 4\exp_k(n + k)}.$$
- **Fixed $k = 0$:** Since $\exp_0(n) = n$ and $m \le n$, $c_0 + 2n + 4n = 6n + c_0$, so runtime is at most $\exp_1(6n + c_0)$.
- **Fixed $k \ge 1$:** Since $\exp_k(n + k) \ge 1$ and $a \le 2^{a-1}$ for all integers $a \ge 2$,
  $$c_0 + 2n + 4\exp_k(n + k) \le (c_0 + 2n + 4)\exp_k(n + k) \le 2^{c_0 + 2n + 3}\exp_k(n + k).$$
  Note that $2^A \cdot \exp_k(B) \le \exp_k(A + B)$ for all $k \ge 1$, $A \ge 0$, $B \ge 1$ (for $k = 1$, $2^A \cdot 2^B = 2^{A+B}$; for $k \ge 2$, $2^A \cdot \exp_k(B) = 2^{A + \exp_{k-1}(B)} \le 2^{2^A \cdot \exp_{k-1}(B)} \le 2^{\exp_{k-1}(A+B)} = \exp_k(A+B)$ using $A + x \le 2^A x$ for $A \ge 0, x \ge 1$). Therefore,
  $$c \cdot n^2 \cdot N^4 \le 2^{\exp_k(3n + k + c_0 + 3)} = \exp_{k+1}(3n + k + c_0 + 3).$$
Thus for every fixed $k \ge 0$, $\mathrm{SAT}(\mathrm{MTL}_k, \mathcal{C}) \in \mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$ (with a linear polynomial in $n$!).

### Validity and Unbounded $\mathrm{MTL}$

- **$\mathrm{VAL}(\mathrm{MTL}_k, \mathcal{C}) \in \mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$:** Because $\varphi \in \mathrm{VAL}(\mathrm{MTL}_k, \mathcal{C}) \iff \sim \varphi \notin \mathrm{SAT}(\mathrm{MTL}_k, \mathcal{C})$, $|\sim\varphi| = n + 1$, $\mathrm{md}(\sim\varphi) = \mathrm{md}(\varphi)$, and $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$ is closed under complement (swap existential/universal and accept/reject states).
- **$\mathrm{SAT}(\mathrm{MTL}, \mathcal{C}), \mathrm{VAL}(\mathrm{MTL}, \mathcal{C}) \in \mathrm{TOWER}(\mathrm{poly})$:** Given $\varphi \in \mathrm{MTL}$ of size $n \ge 1$, set $k := \mathrm{md}(\varphi) \le n$. By the bound above (which holds uniformly for all $k \ge 0$), the alternating algorithm decides $\mathrm{SAT}(\mathrm{MTL}, \mathcal{C})$ in time $T(n) \le \exp_{n+1}(6n + c_0 + 3)$ with $\le 2n + 2$ alternations. Using $r \le \exp_r(1)$ for all $r \ge 1$ (induction: $1 \le 2$; if $r \le \exp_r(1)$ then $r + 1 \le 2^r \le 2^{\exp_r(1)} = \exp_{r+1}(1)$), we have $6n + c_0 + 3 \le \exp_{6n + c_0 + 3}(1)$, so $T(n) \le \exp_{7n + c_0 + 4}(1)$. Depth-first evaluation of an alternating Turing machine running in time $T(n)$ uses space $O(T(n))$ (hence deterministic time $2^{O(T(n))} \le \exp_{7n + c_0 + 6}(1)$ for sufficiently large $n$, or $\exp_{p(n)}(1)$ for a linear polynomial $p(n) = 7n + c_1$). Since $\mathrm{TOWER}(\mathrm{poly})$ is closed under complement, $\mathrm{VAL}(\mathrm{MTL}, \mathcal{C}) \in \mathrm{TOWER}(\mathrm{poly})$ as well.
- **Matching lower bounds for $\mathcal{C} \in \{\mathsf{K}, \mathsf{D}, \mathsf{T}, \mathsf{K4}, \mathsf{D4}, \mathsf{S4}\}$:** By Lück 2019, `Theorem \ref{thm:complexity-s4}` (`main.tex` L2648–2650), $\mathrm{SAT}$ and $\mathrm{VAL}$ are $\mathrm{TOWER}(\mathrm{poly})$-hard for $\mathrm{MTL}$ and $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$-hard for $\mathrm{MTL}_k$ ($k \ge 0$) on every frame class $\mathsf{S4} \subseteq \mathcal{C} \subseteq \mathsf{K}$ (which includes all 6 classes $\mathsf{K}, \mathsf{D}, \mathsf{T}, \mathsf{K4}, \mathsf{D4}, \mathsf{S4}$).

*(Minor remark on `k = 0`: note that `thm:complexity-s4` covers $k \ge 0$, and for $k = 0$ all 11 classes collapse trivially to $\mathrm{PTL}$ since no modalities appear.)*

This completes the proof of the Main Theorem. ∎

---

## 5. Scope Boundaries (What Is NOT Claimed)

- **Strict semantics is excluded:** Under strict semantics ($\lor_s, \Diamond_s$), `prop:mtl-bisim-types` fails and Theorem 1 fails; companion target `luck-1709.05253-mtl-strict-undec` shows strict $\mathrm{MTL}_1(\lor_s, \Box)$ is already undecidable on $\mathsf{S4}$–$\mathsf{K}$.
- **Arbitrary intermediate classes $\mathsf{S4} \subseteq \mathcal{C} \subseteq \mathsf{K}$:** Theorem 1 applies to the 11 named frame classes (complete on $\mathsf{K}, \mathsf{D}, \mathsf{T}, \mathsf{K4}, \mathsf{D4}, \mathsf{S4}$; upper bound only on $\mathsf{KB}, \mathsf{B}, \mathsf{K45}, \mathsf{KD45}, \mathsf{S5}$). It does **not** apply to arbitrary (e.g., undecidable or non-quotient-closed) frame classes lying between $\mathsf{S4}$ and $\mathsf{K}$.
- **Lower bounds on $\mathsf{KB}, \mathsf{B}, \mathsf{K45}, \mathsf{KD45}, \mathsf{S5}$:** Not claimed here (only the upper bounds and finite model property are proved).
- **Tighter constant in $\mathrm{TOWER}(\mathrm{poly})$ or $\mathrm{FO}^2_k(\sim)$:** Not addressed here.
- **Verification status:** Written mathematical proof (not formally checked in Lean/Coq); [verify.py](verify.py) exhaustively checks Theorem 1 (Claims A, B, C, frame preservation, exact $k$-bisimulation preservation, and lax $\mathrm{MTL}_k$ satisfaction equivalence) across all 11 frame classes, plus the exact $\exp_{k+1}$ cardinality and runtime inequalities in pure-stdlib zero-float arithmetic.
