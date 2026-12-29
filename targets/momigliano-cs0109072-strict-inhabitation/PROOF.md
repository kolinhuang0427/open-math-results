# Proof: Inhabitation in the Strict $\lambda$-Calculus Is Decidable

**Target:** `momigliano-cs0109072-strict-inhabitation`  
**Source problem:** Alberto Momigliano and Frank Pfenning, *Higher-Order Pattern Complement and the Strict $\lambda$-Calculus*, *ACM Transactions on Computational Logic* **4**(4), October 2003, pp. 493–529 (`doi:10.1145/937555.937559`; `arXiv:cs/0109072v1`, Sep 2001, Section 9, `tocl.tex` L2587–2594).  
**Answer:** **Decidable.** We give a complete, self-contained proof via canonical forms (Momigliano & Pfenning Theorem 4.9 / `thm:canonical` and Lemma 4.1 / `le:conversound`), a **size-preserving Strict Contraction Lemma** ($C^{11}, C^{1u}, C^u, C^0$), a finite-branching **Spine Rule**, and **Dickson's Lemma + König's Lemma** (generalizing Kripke's 1959 decision procedure for implicational relevance logic $\mathbf{R}_\to$ to the 3-zone strict/irrelevant/unrestricted calculus with arbitrary finite signature $\Sigma$).

---

## 1. The Strict $\lambda$-Calculus (Canonical Forms)

Fix a finite signature $\Sigma$ of typed constants $c : A \in \Sigma$ (alongside the base-type declarations $a : \mathtt{type}$ of `tocl.tex` L323–324), with constant names disjoint from the countably infinite supply of variable names. Types are generated from base types $a$ by three arrows (written right-associatively):
$$k \in \{1, 0, u\}, \qquad A ::= a \mid A_1 \to^k A_2.$$
Contexts $\Gamma$ (unrestricted), $\Omega$ (irrelevant), and $\Delta$ (strict) are pairwise disjoint finite maps from variable names to types (treated as sets of declarations up to exchange). By Momigliano & Pfenning's **Canonical Forms Theorem** (Theorem 4.9, `thm:canonical`, `tocl.tex` L1242, giving typed $\Rightarrow$ canonical) together with **Soundness of Canonical Terms** (Lemma 4.1, `le:conversound`, `tocl.tex` L954–957, giving canonical $\Rightarrow$ typed), for any $\Gamma, \Omega, \Delta$ and type $A$, there exists a term $M$ with $\Gamma; \Omega; \Delta \vdash M : A$ if and only if there exists a canonical term $N$ with $\Gamma; \Omega; \Delta \vdash N \Uparrow A$, defined by the ten rules of Figure `fig:canon`:

- $(\mathtt{cIdc})\;$ $\Gamma; \Omega; \cdot \vdash c \Downarrow A$ (if $c : A \in \Sigma$),
- $(\mathtt{cId}^u)\;$ $(\Gamma, x:A); \Omega; \cdot \vdash x \Downarrow A$,
- $(\mathtt{cId}^1)\;$ $\Gamma; \Omega; x:A \vdash x \Downarrow A$, (no $\mathtt{cId}^0$ rule),
- $(\mathtt{cAt})\;$ $\Gamma; \Omega; \Delta \vdash M \Uparrow a$ from $\Gamma; \Omega; \Delta \vdash M \Downarrow a$,
- $(\mathtt{c}{\to^u}I)\;$ $\Gamma; \Omega; \Delta \vdash \lambda x^u:A.\, M \Uparrow A \to^u B$ from $(\Gamma, x:A); \Omega; \Delta \vdash M \Uparrow B$,
- $(\mathtt{c}{\to^0}I)\;$ $\Gamma; \Omega; \Delta \vdash \lambda x^0:A.\, M \Uparrow A \to^0 B$ from $\Gamma; (\Omega, x:A); \Delta \vdash M \Uparrow B$,
- $(\mathtt{c}{\to^1}I)\;$ $\Gamma; \Omega; \Delta \vdash \lambda x^1:A.\, M \Uparrow A \to^1 B$ from $\Gamma; \Omega; (\Delta, x:A) \vdash M \Uparrow B$,
- $(\mathtt{c}{\to^u}E)\;$ $\Gamma; \Omega; \Delta \vdash M\, N^u \Downarrow B$ from $\Gamma; \Omega; \Delta \vdash M \Downarrow A \to^u B$ and $(\Gamma, \Delta); \Omega; \cdot \vdash N \Uparrow A$,
- $(\mathtt{c}{\to^0}E)\;$ $\Gamma; \Omega; \Delta \vdash M\, N^0 \Downarrow B$ from $\Gamma; \Omega; \Delta \vdash M \Downarrow A \to^0 B$ and $(\Gamma, \Omega, \Delta); \cdot; \cdot \vdash N \Uparrow A$,
- $(\mathtt{c}{\to^1}E)\;$ $\Gamma; \Omega; (\Delta_M, \Delta_N) \vdash M\, N^1 \Downarrow B$ from $(\Gamma, \Delta_N); \Omega; \Delta_M \vdash M \Downarrow A \to^1 B$ and $(\Gamma, \Delta_M); \Omega; \Delta_N \vdash N \Uparrow A$.

*(In $(\mathtt{c}{\to^k}I)$, $x$ is chosen fresh.)* We define the **size** $|\mathcal{D}|$ of a canonical derivation $\mathcal{D}$ to be the number of inference-rule applications in $\mathcal{D}$. Notice that canonical derivations are manifestly preserved by injective variable renaming (preserving exact size).

**Input to the inhabitation problem:** A finite signature $\Sigma$, finite contexts $\Gamma_0, \Omega_0, \Delta_0$ (pairwise disjoint), and a target type $A_0$. Question: does there exist $M$ such that $\Gamma_0; \Omega_0; \Delta_0 \vdash M : A_0$? (Equivalently, a canonical derivation of $\Gamma_0; \Omega_0; \Delta_0 \vdash N \Uparrow A_0$.)

*(Remark on the $\mathbf{R}_\to$ connection.)* Restricting to pure $\to^1$-types with $\Sigma = \Gamma_0 = \Omega_0 = \Delta_0 = \emptyset$ coincides with theoremhood in implicational relevance logic $\mathbf{R}_\to$ (which is `2EXPTIME`-complete by Schmitz 2016, making full strict inhabitation `2EXPTIME`-hard as well; we prove exact decidability self-containedly below).

---

## 2. Size-Preserving Structural and Contraction Lemmas

Write $\mathcal{D} :: J$ when $\mathcal{D}$ derives judgment $J$, and $\Downarrow/\Uparrow$ for either canonical judgment form.

**Lemma 1 (Size-preserving weakening and loosening).**
1. *(Weakening$^u$, $^0$)* If $\Gamma; \Omega; \Delta \vdash M \Downarrow/\Uparrow A$ with size $s$, and $x$ is fresh ($x \notin \mathrm{dom}(\Gamma) \cup \mathrm{dom}(\Omega) \cup \mathrm{dom}(\Delta)$), then $(\Gamma, x:T); \Omega; \Delta \vdash M \Downarrow/\Uparrow A$ and $\Gamma; (\Omega, x:T); \Delta \vdash M \Downarrow/\Uparrow A$ both have derivations of size $s$.
2. *(Loosening$^0$)* If $\Gamma; (\Omega, x:T); \Delta \vdash M \Downarrow/\Uparrow A$ with size $s$, then $(\Gamma, x:T); \Omega; \Delta \vdash M \Downarrow/\Uparrow A$ has a derivation of size $s$.
3. *(Loosening$^1$)* If $\Gamma; \Omega; (\Delta, x:T) \vdash M \Downarrow/\Uparrow A$ with size $s$, then $(\Gamma, x:T); \Omega; \Delta \vdash M \Downarrow/\Uparrow A$ has a derivation of size $s$.

*Proof.* Simultaneous induction on the derivation **size** $s$ (so $\alpha$-renaming a bound variable to stay disjoint from $x$ preserves the induction measure). In part (1), `Weakening^0` on $(\mathtt{c}{\to^0}E)$ invokes `Weakening^u` on the right premise, so `Weakening^u` and `Weakening^0` are proved together. Every rule maps to the same rule, except $(\mathtt{cId}^1)$ on $x$ maps to $(\mathtt{cId}^u)$ on $x$ in part (3), still with size $1$. In $(\mathtt{c}{\to^0}E)$ and $(\mathtt{c}{\to^u}E)$, moving $x$ from $\Omega$ or $\Delta$ to $\Gamma$ leaves the union $\Gamma \cup \Delta$ or $\Gamma \cup \Omega \cup \Delta$ unchanged. In $(\mathtt{c}{\to^1}E)$ for part (3), if $x \in \Delta_M$, apply IH (3) to the left premise (moving $x$ into $\Gamma$) and note the right premise's unrestricted context $(\Gamma, \Delta_M) = ((\Gamma, x), \Delta_M \setminus \{x\})$ is unchanged; symmetrically if $x \in \Delta_N$. $\square$

**Lemma 2 (Size-preserving contraction: $C^u, C^0, C^{1u}, C^{11}$).** *Assume $x_1 \neq x_2$ both have type $T$ (and avoid bound variables of $M$, via $\alpha$-renaming). Write $M' := [x_1 / x_2]M$. Every rule below preserves exact derivation size $s$:*
- $(C^u)$ If $(\Gamma, x_1:T, x_2:T); \Omega; \Delta \vdash M \Downarrow/\Uparrow A$, then $(\Gamma, x_1:T); \Omega; \Delta \vdash M' \Downarrow/\Uparrow A$.
- $(C^0)$ If $\Gamma; (\Omega, x_1:T, x_2:T); \Delta \vdash M \Downarrow/\Uparrow A$, then $\Gamma; (\Omega, x_1:T); \Delta \vdash M' \Downarrow/\Uparrow A$.
- $(C^{1u})$ If $(\Gamma, x_2:T); \Omega; (\Delta, x_1:T) \vdash M \Downarrow/\Uparrow A$, then $\Gamma; \Omega; (\Delta, x_1:T) \vdash M' \Downarrow/\Uparrow A$.
- $(C^{11})$ If $\Gamma; \Omega; (\Delta, x_1:T, x_2:T) \vdash M \Downarrow/\Uparrow A$, then $\Gamma; \Omega; (\Delta, x_1:T) \vdash M' \Downarrow/\Uparrow A$.

*Proof.* By mutual induction on the derivation size $s$ across all four statements simultaneously.
- *Leaves $(\mathtt{cIdc})$:* $\Delta = \emptyset$, so $C^{1u}, C^{11}$ are vacuous; $C^u, C^0$ leave $c$ unchanged (size $1$).
- *Leaf $(\mathtt{cId}^u)$:* $\Delta = \emptyset$, so $C^{1u}, C^{11}$ are vacuous; in $C^u$, $[x_1/x_2]x_i = x_1$ and $x_1:T$ remains in $(\Gamma, x_1:T)$ (size $1$); in $C^0$, unchanged.
- *Leaf $(\mathtt{cId}^1)$:* $|\Delta| = 1$, so $C^{11}$ is vacuous; in $C^{1u}$, $\Delta = \{x_1:T\}$, $M = x_1 = M'$, and $x_1:T$ remains in $\Delta$ (size $1$); in $C^u, C^0$, unchanged.
- *Unary rules $(\mathtt{cAt}, \mathtt{c}{\to^u}I, \mathtt{c}{\to^0}I, \mathtt{c}{\to^1}I)$:* Immediate from IH (choosing fresh bound variable $y \notin \{x_1, x_2\}$).
- *Rule $(\mathtt{c}{\to^u}E)$:* Premise 1 preserves its zone separation, so apply the corresponding IH ($C^u, C^0, C^{1u}, C^{11}$). In premise 2, the context is $(\Gamma_{\mathrm{in}}, \Delta_{\mathrm{in}}); \Omega_{\mathrm{in}}; \cdot$, so both $x_1, x_2$ appear in the unrestricted zone (for $C^u, C^{1u}, C^{11}$) or in the irrelevant zone (for $C^0$); apply IH $(C^u)$ or $(C^0)$ respectively.
- *Rule $(\mathtt{c}{\to^0}E)$:* Identical: in premise 2, the context is $(\Gamma_{\mathrm{in}}, \Omega_{\mathrm{in}}, \Delta_{\mathrm{in}}); \cdot; \cdot$, so both $x_1, x_2$ appear in the unrestricted zone in all four cases; apply IH $(C^u)$.
- *Rule $(\mathtt{c}{\to^1}E)$:* We have $M = P\, Q^1$ with premises
  $$\mathcal{D}_1 :: (\Gamma_{\mathrm{in}}, \Delta_Q); \Omega_{\mathrm{in}}; \Delta_P \vdash P \Downarrow A_1 \to^1 B, \qquad \mathcal{D}_2 :: (\Gamma_{\mathrm{in}}, \Delta_P); \Omega_{\mathrm{in}}; \Delta_Q \vdash Q \Uparrow A_1,$$
  of sizes $s_1, s_2$ with $s = 1 + s_1 + s_2$.
  - *For $C^u$ and $C^0$:* Apply IH $(C^u)$ (resp. $(C^0)$) to both $\mathcal{D}_1$ and $\mathcal{D}_2$, then reapply $(\mathtt{c}{\to^1}E)$.
  - *For $C^{1u}$ ($x_2 \in \Gamma_{\mathrm{in}}, x_1 \in \Delta_P \cup \Delta_Q$):* If $x_1 \in \Delta_P$, apply IH $(C^{1u})$ to $\mathcal{D}_1$ (yielding $(\Gamma, \Delta_Q); \Omega; \Delta_P \vdash P' \Downarrow A_1 \to^1 B$, size $s_1$) and IH $(C^u)$ to $\mathcal{D}_2$ (since both $x_1, x_2 \in \Gamma_{\mathrm{in}} \cup \Delta_P$, yielding $(\Gamma, \Delta_P); \Omega; \Delta_Q \vdash Q' \Uparrow A_1$, size $s_2$), then reapply $(\mathtt{c}{\to^1}E)$. The case $x_1 \in \Delta_Q$ is symmetric.
  - *For $C^{11}$ ($x_1, x_2 \in \Delta_P \cup \Delta_Q$):*
    - If $x_1, x_2 \in \Delta_P$: apply IH $(C^{11})$ to $\mathcal{D}_1$ and IH $(C^u)$ to $\mathcal{D}_2$, then reapply $(\mathtt{c}{\to^1}E)$.
    - If $x_1, x_2 \in \Delta_Q$: symmetric.
    - If $x_1 \in \Delta_P$ and $x_2 \in \Delta_Q$: write $\Delta'_Q := \Delta_Q \setminus \{x_2\}$. In $\mathcal{D}_1$, $x_2$ is unrestricted and $x_1$ is strict, so IH $(C^{1u})$ yields $(\Gamma, \Delta'_Q); \Omega; \Delta_P \vdash P' \Downarrow A_1 \to^1 B$ (size $s_1$). In $\mathcal{D}_2$, $x_1$ is unrestricted and $x_2$ is strict; applying IH $(C^{1u})$ (with roles of $x_1, x_2$ swapped, substituting $x_2$ for $x_1$) gives $(\Gamma, \Delta_P \setminus \{x_1\}); \Omega; (\Delta'_Q, x_2) \vdash [x_2/x_1]Q \Uparrow A_1$ (size $s_2$), renaming $x_2 \mapsto x_1$ gives $(\Gamma, \Delta_P \setminus \{x_1\}); \Omega; (\Delta'_Q, x_1) \vdash Q' \Uparrow A_1$ (size $s_2$), and **Loosening$^1$** (Lemma 1(3)) on $x_1$ yields $(\Gamma, \Delta_P); \Omega; \Delta'_Q \vdash Q' \Uparrow A_1$ (size $s_2$). Reapplying $(\mathtt{c}{\to^1}E)$ yields $\Gamma; \Omega; (\Delta_P, \Delta'_Q) \vdash P'\, Q'^1 \Downarrow B$ of exact size $1 + s_1 + s_2 = s$.
    - If $x_2 \in \Delta_P$ and $x_1 \in \Delta_Q$: symmetric. $\square$

---

## 3. Spine Rule, Subformula Property, and Abstract Sequents

Write applications left-associatively, $h\, N_1^{k_1} \cdots N_r^{k_r} := (\cdots(h\, N_1^{k_1})\cdots)\, N_r^{k_r}$ (where $h$ is a constant or variable), and arrows right-associatively, $A_1 \to^{k_1} \dots \to^{k_r} B := A_1 \to^{k_1} (\cdots (A_r \to^{k_r} B)\cdots)$. (Recall that constant and variable namespaces are disjoint.) We state Lemma 3 for an arbitrary target type $B$; in Section 4 we specialize to $B = a$ (a base type) via $(\mathtt{cAt})$.

**Lemma 3 (Spine Rule equivalence).** *For any type $B$, any finite pairwise disjoint contexts $\Gamma, \Omega, \Delta$, and any $s \in \mathbb{N}$, a judgment $\Gamma; \Omega; \Delta \vdash M \Downarrow B$ has a canonical derivation of size $s$ if and only if $M = h\, N_1^{k_1} \cdots N_r^{k_r}$ for some $r \ge 0$ where:*
1. *$h : H$ with $H = A_1 \to^{k_1} \dots \to^{k_r} B$ belongs to $\Sigma \cup \Gamma \cup \Delta$;*
2. *setting $\Delta_h := \{h : H\}$ if $h \in \mathrm{dom}(\Delta)$ and $\Delta_h := \emptyset$ otherwise, the remaining strict context $\Delta \setminus \Delta_h$ is partitioned into pairwise disjoint subsets $\Delta_i$ indexed by $I_1 := \{i \in \{1,\dots,r\} \mid k_i = 1\}$ (so $\Delta \setminus \Delta_h = \bigsqcup_{i \in I_1} \Delta_i$; in particular, if $I_1 = \emptyset$ then $\Delta = \Delta_h$);*
3. *for each $i \in \{1,\dots,r\}$, there is a canonical derivation of size $s_i$ for:*
   - *$(\Gamma \cup \Delta); \Omega; \cdot \vdash N_i \Uparrow A_i$ if $k_i = u$,*
   - *$(\Gamma \cup \Omega \cup \Delta); \cdot; \cdot \vdash N_i \Uparrow A_i$ if $k_i = 0$,*
   - *$(\Gamma \cup (\Delta \setminus \Delta_i)); \Omega; \Delta_i \vdash N_i \Uparrow A_i$ if $k_i = 1$,*
   *with $s = r + 1 + \sum_{i=1}^r s_i$.*

*Proof.*
- **($\Rightarrow$)** First we show by induction on the derivation size $s$ (over all types $B$ and pairwise disjoint contexts $\Gamma, \Omega, \Delta$) that any canonical derivation $\mathcal{D} :: \Gamma; \Omega; \Delta \vdash M \Downarrow B$ of size $s$ unwinds to $M = h\, N_1^{k_1} \cdots N_r^{k_r}$ ($r \ge 0$), a disjoint partition $\Delta = \Delta_0^{\mathrm{raw}} \sqcup \bigsqcup_{i \in I_1} \Delta_i^{\mathrm{raw}}$ (where $I_1 = \{i \in \{1,\dots,r\} \mid k_i = 1\}$), a single leaf rule deriving $(\Gamma \cup (\Delta \setminus \Delta_0^{\mathrm{raw}})); \Omega; \Delta_0^{\mathrm{raw}} \vdash h \Downarrow H$ of size $1$ with $H = A_1 \to^{k_1} \dots \to^{k_r} B$, and for each $i \in \{1,\dots,r\}$ a size-$s_i$ derivation of $(\Gamma \cup \Delta); \Omega; \cdot \vdash N_i \Uparrow A_i$ (if $k_i = u$), $(\Gamma \cup \Omega \cup \Delta); \cdot; \cdot \vdash N_i \Uparrow A_i$ (if $k_i = 0$), or $(\Gamma \cup (\Delta \setminus \Delta_i^{\mathrm{raw}})); \Omega; \Delta_i^{\mathrm{raw}} \vdash N_i \Uparrow A_i$ (if $k_i = 1$), with $s = r + 1 + \sum_{i=1}^r s_i$:
  - If $\mathcal{D}$ is a leaf $(\mathtt{cIdc})$, $(\mathtt{cId}^u)$, or $(\mathtt{cId}^1)$, take $r = 0$, $I_1 = \emptyset$, $\Delta_0^{\mathrm{raw}} = \Delta$, and $H = B$ ($s = 1$).
  - If $\mathcal{D}$ ends in $(\mathtt{c}{\to^u}E)$ (resp. $(\mathtt{c}{\to^0}E)$) with $M = P\, N^k$ and premises $\mathcal{D}_1 :: \Gamma; \Omega; \Delta \vdash P \Downarrow A \to^k B$ (size $s_P$) and $\mathcal{D}_2$ (size $s_N$), applying IH to $\mathcal{D}_1$ (at target type $A \to^k B$) and setting $k_r := k$, $A_r := A$, $N_r := N$, $s_r := s_N$ gives the claim immediately, with $s = 1 + s_P + s_N = r + 1 + \sum_{i=1}^r s_i$.
  - If $\mathcal{D}$ ends in $(\mathtt{c}{\to^1}E)$ with $M = P\, N^1$, $\Delta = \Delta_P \sqcup \Delta_N$, and premises $\mathcal{D}_1 :: (\Gamma \cup \Delta_N); \Omega; \Delta_P \vdash P \Downarrow A \to^1 B$ (size $s_P$) and $\mathcal{D}_2 :: (\Gamma \cup \Delta_P); \Omega; \Delta_N \vdash N \Uparrow A$ (size $s_N$), apply IH to $\mathcal{D}_1$ with $\Gamma' := \Gamma \cup \Delta_N$, $\Delta' := \Delta_P$, and target type $A \to^1 B$, yielding a partition $\Delta_P = \Delta_0^{\mathrm{raw}} \sqcup \bigsqcup_{i \in I_1'} \Delta_i^{\mathrm{raw}}$ and $r - 1$ argument derivations. Set $k_r := 1$, $A_r := A$, $N_r := N$, $s_r := s_N$, $\Delta_r^{\mathrm{raw}} := \Delta_N$, and $I_1 := I_1' \cup \{r\}$. Because $\Delta_P \cap \Delta_N = \emptyset$, we have $\Delta = \Delta_0^{\mathrm{raw}} \sqcup \bigsqcup_{i \in I_1} \Delta_i^{\mathrm{raw}}$, $\Gamma' \cup \Delta' = \Gamma \cup \Delta$, and for every subset $X \subseteq \Delta_P$ (in particular $X = \Delta_0^{\mathrm{raw}}$ and $X = \Delta_i^{\mathrm{raw}}$ for $i \in I_1'$), $\Gamma' \cup (\Delta' \setminus X) = \Gamma \cup \Delta_N \cup (\Delta_P \setminus X) = \Gamma \cup (\Delta \setminus X)$, while $\mathcal{D}_2$ already derives $(\Gamma \cup (\Delta \setminus \Delta_r^{\mathrm{raw}})); \Omega; \Delta_r^{\mathrm{raw}} \vdash N_r \Uparrow A_r$ of size $s_r$. Thus $s = 1 + s_P + s_N = r + 1 + \sum_{i=1}^r s_i$.

  Now inspect the resulting leaf $(\Gamma \cup (\Delta \setminus \Delta_0^{\mathrm{raw}})); \Omega; \Delta_0^{\mathrm{raw}} \vdash h \Downarrow H$:
  - If the leaf is $(\mathtt{cIdc})$, then $\Delta_0^{\mathrm{raw}} = \emptyset$ and $h \in \mathrm{dom}(\Sigma)$ (so $h \notin \mathrm{dom}(\Delta)$ by disjoint namespaces, $\Delta_h = \emptyset$); setting $\Delta_i := \Delta_i^{\mathrm{raw}}$ gives (1)–(3).
  - If the leaf is $(\mathtt{cId}^1)$, then $\Delta_0^{\mathrm{raw}} = \{h : H\} \subseteq \Delta$, so $h : H \in \Delta$ and $\Delta_h = \{h : H\}$; setting $\Delta_i := \Delta_i^{\mathrm{raw}}$ gives (1)–(3).
  - If the leaf is $(\mathtt{cId}^u)$, then $\Delta_0^{\mathrm{raw}} = \emptyset$, $\Delta = \bigsqcup_{i \in I_1} \Delta_i^{\mathrm{raw}}$, and $h : H \in \Gamma \cup \Delta$. If $h \in \mathrm{dom}(\Gamma)$, then $h \notin \mathrm{dom}(\Delta)$ ($\Delta_h = \emptyset$) and $\Delta_i := \Delta_i^{\mathrm{raw}}$ gives (1)–(3). Otherwise $h : H \in \Delta$ (so $\Delta_h = \{h : H\}$), and since $\Delta = \bigsqcup_{i \in I_1} \Delta_i^{\mathrm{raw}}$, there is a **unique** $j_0 \in I_1$ with $h : H \in \Delta_{j_0}^{\mathrm{raw}}$. Set $\Delta_{j_0} := \Delta_{j_0}^{\mathrm{raw}} \setminus \{h : H\}$ and $\Delta_i := \Delta_i^{\mathrm{raw}}$ for all $i \in I_1 \setminus \{j_0\}$. Then $\Delta \setminus \Delta_h = \bigsqcup_{i \in I_1} \Delta_i$ (giving (2)). For every $i \neq j_0$, the size-$s_i$ derivation of $N_i$ is unchanged. For $i = j_0$, we have a size-$s_{j_0}$ derivation of $(\Gamma \cup (\Delta \setminus \Delta_{j_0}^{\mathrm{raw}})); \Omega; (\Delta_{j_0}, h : H) \vdash N_{j_0} \Uparrow A_{j_0}$; applying **Loosening$^1$** (Lemma 1(3)) to $h : H$ gives a size-$s_{j_0}$ derivation of $(\Gamma \cup (\Delta \setminus \Delta_{j_0})); \Omega; \Delta_{j_0} \vdash N_{j_0} \Uparrow A_{j_0}$ (since $(\Delta \setminus \Delta_{j_0}^{\mathrm{raw}}) \cup \{h : H\} = \Delta \setminus \Delta_{j_0}$), leaving $N_{j_0}$ and $s = r + 1 + \sum_{i=1}^r s_i$ unchanged.

- **($\Leftarrow$)** By induction on $r$ (over all types $B$ and pairwise disjoint $\Gamma, \Omega, \Delta$). For $r = 0$, we have $M = h$, $H = B$, $I_1 = \emptyset$, and $\Delta = \Delta_h$, so $(\mathtt{cIdc})$ (if $h \in \mathrm{dom}(\Sigma)$), $(\mathtt{cId}^u)$ (if $h \in \mathrm{dom}(\Gamma)$), or $(\mathtt{cId}^1)$ (if $h \in \mathrm{dom}(\Delta)$) yields a derivation of size $1$. For $r \ge 1$, write $P := h\, N_1^{k_1} \cdots N_{r-1}^{k_{r-1}}$ and $B' := A_r \to^{k_r} B$, so $M = P\, N_r^{k_r}$:
  - If $k_r \in \{u, 0\}$, then (1)–(3) hold for $(\Gamma, \Omega, \Delta, P, B')$ with $r - 1$ arguments; applying IH to obtain a derivation of $\Gamma; \Omega; \Delta \vdash P \Downarrow A_r \to^{k_r} B$ of size $r + \sum_{i=1}^{r-1} s_i$ and combining with the given size-$s_r$ derivation of $N_r$ via $(\mathtt{c}{\to^{k_r}}E)$ yields size $r + 1 + \sum_{i=1}^r s_i$.
  - If $k_r = 1$, set $\Delta_P := \Delta \setminus \Delta_r$ and $\Gamma_P := \Gamma \cup \Delta_r$ (pairwise disjoint with $\Omega$). Since $\Delta_r \subseteq \Delta \setminus \Delta_h$, we have $\Delta_h \subseteq \Delta_P$ and $\Delta_P \setminus \Delta_h = \bigsqcup_{i \in I_1 \setminus \{r\}} \Delta_i$, with $\Gamma_P \cup \Delta_P = \Gamma \cup \Delta$ and $\Gamma_P \cup (\Delta_P \setminus \Delta_i) = \Gamma \cup (\Delta \setminus \Delta_i)$ for all $i \in I_1 \setminus \{r\}$. Thus IH gives a derivation of $(\Gamma \cup \Delta_r); \Omega; \Delta_P \vdash P \Downarrow A_r \to^1 B$ of size $r + \sum_{i=1}^{r-1} s_i$, and combining with the given size-$s_r$ derivation of $(\Gamma \cup \Delta_P); \Omega; \Delta_r \vdash N_r \Uparrow A_r$ via $(\mathtt{c}{\to^1}E)$ yields $\Gamma; \Omega; \Delta \vdash M \Downarrow B$ of size $r + 1 + \sum_{i=1}^r s_i$. $\square$

Let $\mathcal{T}$ be the **finite** set of all subformula types of all types appearing in $\Sigma \cup \Gamma_0 \cup \Omega_0 \cup \Delta_0 \cup \{A_0\}$ ($|\mathcal{T}| < \infty$; unused base-type declarations in $\Sigma$ do not appear). Every canonical derivation of a judgment $\Gamma; \Omega; \Delta \vdash N \Uparrow A$ with all context and target types in $\mathcal{T}$ (and every derived type along its spines) contains only types in $\mathcal{T}$, by induction on derivation size: $(\mathtt{c}{\to^k}I)$ decomposes $A_1 \to^k A_2 \in \mathcal{T}$ into $A_1, A_2 \in \mathcal{T}$, while $(\mathtt{cAt})$ together with the unwinding in Lemma 3($\Rightarrow$) starts from a head $h : A_1 \to^{k_1} \dots \to^{k_r} a \in \Sigma \cup \Gamma \cup \Delta$ whose type lies in $\mathcal{T}$, so all argument types $A_i$ and intermediate arrow suffixes lie in $\mathcal{T}$.

### Abstract Sequents and the Dickson Order

For any concrete context $(\Gamma, \Omega, \Delta)$ with all types in $\mathcal{T}$, define its **abstraction**
$$\alpha(\Gamma, \Omega, \Delta, A) := \bigl(\mathrm{types}(\Gamma),\; \mathrm{types}(\Omega),\; \mathrm{mul}(\Delta),\; A\bigr) \in 2^{\mathcal{T}} \times 2^{\mathcal{T}} \times \mathbb{N}^{\mathcal{T}} \times \mathcal{T},$$
where $\mathrm{types}(X) \subseteq \mathcal{T}$ is the *set* of types occurring in $X$, and $\mathrm{mul}(\Delta)(T) := |\{x \in \mathrm{dom}(\Delta) \mid \Delta(x) = T\}| \in \mathbb{N}$ is the *multiset* of types in $\Delta$.

By Lemma 1(1) ($W^u, W^0$) and Lemma 2 ($C^u, C^0$), whether $(\Gamma; \Omega; \Delta \vdash ? \Uparrow A)$ has a canonical derivation of size $s$ depends **only** on its abstraction $S = (G, O, m, A)$: given two concrete states $(\Gamma, \Omega, \Delta, A)$ and $(\Gamma', \Omega', \Delta', A)$ with the same abstraction, first collapse duplicate types in $\Gamma, \Omega$ to single representatives $\Gamma_{\min}, \Omega_{\min}$ via $C^u, C^0$, then (after $\alpha$-renaming colliding bound variables) apply a simultaneous type-preserving bijection sending $\Gamma_{\min}, \Omega_{\min}, \Delta$ onto chosen single representatives $\Gamma'_{\min} \subseteq \Gamma'$, $\Omega'_{\min} \subseteq \Omega'$, and all of $\Delta'$, and finally restore the remaining duplicate declarations of $\Gamma' \setminus \Gamma'_{\min}$ and $\Omega' \setminus \Omega'_{\min}$ via $W^u, W^0$; every step preserves exact size $s$. (Because the variable supply is countably infinite, every tuple in $2^{\mathcal{T}} \times 2^{\mathcal{T}} \times \mathbb{N}^{\mathcal{T}} \times \mathcal{T}$ is realized by at least one concrete sequent.) Let $\mathrm{size}(S) \in \mathbb{N} \cup \{\infty\}$ denote the minimum derivation size of any concrete sequent with abstraction $S$ (under the canonical rules of Fig. `fig:canon`, where each Spine Rule contributes $r + 1 + \sum s_i$ and each $(\mathtt{c}{\to^k}I)$ or $(\mathtt{cAt})$ contributes $1 + s'$).

Define the partial order $\sqsubseteq$ on abstract sequents by:
$$(G_1, O_1, m_1, A_1) \sqsubseteq (G_2, O_2, m_2, A_2) \iff \begin{cases} G_1 = G_2,\; O_1 = O_2,\; A_1 = A_2, \\ \mathrm{supp}(m_1) = \mathrm{supp}(m_2), \\ m_1(T) \le m_2(T) \quad \forall T \in \mathcal{T}, \end{cases}$$
where $\mathrm{supp}(m) := \{T \in \mathcal{T} \mid m(T) > 0\}$.

**Lemma 4 (Strict Monotonicity).** *If $S_1 \sqsubseteq S_2$, then $\mathrm{size}(S_1) \le \mathrm{size}(S_2)$.*

*Proof.* If $\mathrm{size}(S_2) = \infty$, trivial. Otherwise choose a concrete sequent $(\Gamma; \Omega; \Delta_2 \vdash M \Uparrow A_2)$ abstracting to $S_2$ with minimum derivation size $s = \mathrm{size}(S_2)$. For each $T \in \mathrm{supp}(m_2) = \mathrm{supp}(m_1)$, we have $1 \le m_1(T) \le m_2(T)$, so pick $m_1(T)$ variables of type $T$ in $\Delta_2$ to keep (calling the kept submap $\Delta_1$), and repeatedly apply **Strict Contraction** $C^{11}$ (Lemma 2) to contract each remaining variable $y \in \Delta_2 \setminus \Delta_1$ of type $T$ onto a kept variable $x_T \in \Delta_1$ of type $T$. Each step preserves exact derivation size $s$, and at termination we obtain a size-$s$ derivation of $\Gamma; \Omega; \Delta_1 \vdash M' \Uparrow A_1$, whose abstraction is $S_1$. Thus $\mathrm{size}(S_1) \le s = \mathrm{size}(S_2)$. $\square$

---

## 4. Main Theorem: Decidability via Dickson's Lemma and König's Lemma

**Theorem (Decidability of inhabitation in the strict $\lambda$-calculus).** *Given a finite signature $\Sigma$, finite pairwise disjoint contexts $\Gamma_0, \Omega_0, \Delta_0$, and a type $A_0$, it is decidable whether there exists a term $M$ such that $\Gamma_0; \Omega_0; \Delta_0 \vdash M : A_0$.*

*Proof.* Define the **pruned backward OR-AND search tree** $\mathbb{T}$ rooted at the OR-node $S_0 := \alpha(\Gamma_0, \Omega_0, \Delta_0, A_0)$ as follows. At an OR-node $S = (G, O, m, A)$:

- **Pruning rule:** If there exists a proper ancestor OR-node $S'$ on the path from $S_0$ to $S$ such that $S' \sqsubseteq S$, mark $S$ as a **pruned leaf** (value `FALSE`) and do not expand it.
- **Arrow expansion ($A = A_1 \to^k A_2$):** Create a single AND-child with one OR-child:
  - $(G \cup \{A_1\}, O, m, A_2)$ if $k = u$,
  - $(G, O \cup \{A_1\}, m, A_2)$ if $k = 0$,
  - $(G, O, m + \mathbf{e}_{A_1}, A_2)$ if $k = 1$.
  *(Here $\mathbf{e}_T \in \mathbb{N}^{\mathcal{T}}$ is the unit vector at coordinate $T$.)*
- **Atomic expansion ($A = a$):** By $(\mathtt{cAt})$ and Lemma 3, create one AND-child for each valid choice of $(H, m_{\mathrm{rem}}, (m_i)_{i \in I_1})$ where:
  - either $H = A_1 \to^{k_1} \dots \to^{k_r} a \in \mathrm{types}(\Sigma) \cup G$ and $m_{\mathrm{rem}} = m$,
  - or $H = A_1 \to^{k_1} \dots \to^{k_r} a \in \mathrm{supp}(m)$ and $m_{\mathrm{rem}} = m - \mathbf{e}_H$;
  - and $(m_i)_{i \in I_1}$ is a tuple of vectors in $\mathbb{N}^{\mathcal{T}}$ with $\sum_{i \in I_1} m_i = m_{\mathrm{rem}}$ (if $I_1 = \emptyset$, require $m_{\mathrm{rem}} = \mathbf{0}$).
  If $r = 0$, this AND-child has $0$ OR-children (value `TRUE`). Otherwise, its OR-children are, for $i = 1, \dots, r$:
  - $(G \cup \mathrm{supp}(m), O, \mathbf{0}, A_i)$ if $k_i = u$,
  - $(G \cup O \cup \mathrm{supp}(m), \emptyset, \mathbf{0}, A_i)$ if $k_i = 0$,
  - $(G \cup \mathrm{supp}(m - m_i), O, m_i, A_i)$ if $k_i = 1$.
  *(If no valid choice exists, the OR-node has $0$ AND-children, value `FALSE`.)*

Evaluate $\mathbb{T}$ recursively: an OR-node is `TRUE` iff at least one AND-child is `TRUE`; an AND-node is `TRUE` iff all its OR-children are `TRUE`.

1. **Finite branching:** Every type in $\mathcal{T}$ has finite arity, $\mathrm{types}(\Sigma) \cup G \cup \mathrm{supp}(m) \subseteq \mathcal{T}$ is finite, and for any finite vector $m_{\mathrm{rem}} \in \mathbb{N}^{\mathcal{T}}$ and finite $I_1$, there are only finitely many decompositions $\sum_{i \in I_1} m_i = m_{\mathrm{rem}}$ (at most $\prod_{T \in \mathcal{T}} \binom{m_{\mathrm{rem}}(T) + |I_1| - 1}{|I_1| - 1}$ when $|I_1| \ge 1$). Thus every node of $\mathbb{T}$ has finitely many children.

2. **Termination ($\mathbb{T}$ is finite):** Suppose for contradiction that $\mathbb{T}$ is infinite. By König's Lemma, $\mathbb{T}$ contains an infinite branch, yielding an infinite sequence of OR-nodes $S_0, S_1, S_2, \dots$ such that for all $i < j$, $S_i$ is a proper ancestor of $S_j$ and $S_j$ was *not* pruned (hence $S_i \not\sqsubseteq S_j$). Since the tuple $(G, O, \mathrm{supp}(m), A)$ ranges over the finite set $2^{\mathcal{T}} \times 2^{\mathcal{T}} \times 2^{\mathcal{T}} \times \mathcal{T}$ (of size at most $|\mathcal{T}| \cdot 8^{|\mathcal{T}|}$), by the pigeonhole principle some tuple occurs infinitely often along the branch: say at indices $i_0 < i_1 < i_2 < \dots$. Applying **Dickson's Lemma** to the infinite sequence of vectors $(m_{i_t})_{t \ge 0}$ in $\mathbb{N}^{|\mathcal{T}|}$ (finite dimension $|\mathcal{T}|$), there exist $p < q$ such that $m_{i_p}(T) \le m_{i_q}(T)$ for every $T \in \mathcal{T}$. Since $(G_{i_p}, O_{i_p}, \mathrm{supp}(m_{i_p}), A_{i_p}) = (G_{i_q}, O_{i_q}, \mathrm{supp}(m_{i_q}), A_{i_q})$, this means $S_{i_p} \sqsubseteq S_{i_q}$ with $S_{i_p}$ a proper ancestor of $S_{i_q}$, contradicting that $S_{i_q}$ was not pruned. Hence $\mathbb{T}$ is finite, and computing its Boolean value always terminates.

3. **Soundness:** If $\mathbb{T}$ evaluates to `TRUE`, induction on the finite winning subtree immediately constructs a canonical derivation for every concrete sequent realizing a `TRUE` OR-node (using $(\mathtt{c}{\to^k}I)$ at arrow nodes and $(\mathtt{cAt})$ + Lemma 3($\Leftarrow$) at atomic nodes; note that in a `TRUE` atomic node with $H \in \mathrm{supp}(m)$ and $m_{\mathrm{rem}} = m - \mathbf{e}_H$, pick a concrete variable $x_h : H$ in $\Delta$ and pass $\{x_h : H\}$ to $\Delta_h$, while partitioning the remaining concrete variables of $\Delta \setminus \{x_h : H\}$ according to $(m_i)_{i \in I_1}$). Hence $S_0$ has a canonical derivation, so $\Gamma_0; \Omega_0; \Delta_0 \vdash M : A_0$ is inhabited by Momigliano & Pfenning's Lemma 4.1 (`le:conversound`).

4. **Completeness:** Suppose $\Gamma_0; \Omega_0; \Delta_0 \vdash M : A_0$ is inhabited. By Momigliano & Pfenning's Canonical Forms Theorem (`thm:canonical`), $\mathrm{size}(S_0) < \infty$. We prove by **strong induction on $s = \mathrm{size}(S)$** that for every OR-node (tree node) in $\mathbb{T}$ labeled $S$ with $\mathrm{size}(S) = s < \infty$, if **no proper ancestor OR-node labeled $S'$ satisfies $\mathrm{size}(S') \le s$**, then that node evaluates to `TRUE`:
   - *Not pruned:* Suppose a proper ancestor $S'$ of $S$ satisfied $S' \sqsubseteq S$. By Lemma 4, $\mathrm{size}(S') \le \mathrm{size}(S) = s$, contradicting the ancestor condition! Hence $S$ is not pruned.
   - *Expansion:* Let $\mathcal{D}$ be a minimum-size canonical derivation realizing $S$ (size $s$). Applying the matching rule ($(\mathtt{c}{\to^k}I)$, or $(\mathtt{cAt})$ + Lemma 3) selects an AND-child of $S$ whose OR-children $S_1, \dots, S_q$ ($q = 1$ or $q = r$) each satisfy $\mathrm{size}(S_i) \le s_i < s$ (since $s \ge 1 + \sum_i s_i$). Moreover, for every proper ancestor $S''$ of $S_i$: either $S''$ is a proper ancestor of $S$ (so $\mathrm{size}(S'') > s > \mathrm{size}(S_i)$), or $S'' = S$ (so $\mathrm{size}(S'') = s > \mathrm{size}(S_i)$). Thus the strong induction hypothesis applies to every $S_i$, so every $S_i$ evaluates to `TRUE`, hence this AND-child is `TRUE`, hence $S$ is `TRUE`.

   At the root $S_0$ there are no proper ancestors, so the ancestor condition holds vacuously; therefore $S_0$ evaluates to `TRUE`. $\square$

*(Remark on §5/§7–8 patterns.)* Our theorem settles the exact conjecture stated in `tocl.tex` L2592–2593 (*"decidability of inhabitation in the underlying calculus ... We conjecture this question to be decidable for the strict $\lambda$-calculus"*). We do **not** claim or prove as a formal corollary here the decidability of emptiness or extensional equality of finite sets of linear simple patterns in §7–8 (note that in §5 simple-term constants receive types $A^+$ that are strict in top-level/positive argument positions while negative higher-order positions carry $\to^u$, and pattern-set emptiness is left outside the proved statement).

---

## 5. Verification Receipt

The pure-integer, AST-audited script [`verify.py`](verify.py) (imports only `ast` and `sys`; zero floats, complex numbers, true division `/`, or exponentiation `**`) implements:
- Full canonical type checker `check_canon_up` / `check_canon_at` matching all ten rules of Momigliano & Pfenning Figure `fig:canon` (asserting pairwise-disjoint context domains);
- Direct size-preservation verification of all eight structural operations $C^{11}$ (including cross-branch $(\mathtt{c}{\to^1}E)$), $C^{1u}$ (with the contracted unrestricted variable genuinely dropped from $\Gamma$), $C^u$, $C^0$, $L^0$, $L^1$, $W^u$, and $W^0$, plus the Lemma 3($\Rightarrow$) `h ∈ Δ` raw-in-argument + `Loosening^1` case, across concrete multi-branch canonical derivations (with negative checks);
- End-to-end Dickson-pruned backward proof search `strict_inhabit` verified on `34` test cases plus `3` dedicated pumping checks (`37` `strict_inhabit` calls total, including `I, B, C, W, S`, non-theorems `K-strict`, `Peirce`, multiplicity-blocking, irrelevant-zone isolation & $\to^0 E$ release, undetermined $\to^u$ restrictions, higher-order $\Sigma$ loops, and genuine strict-variable pumping triggering Dickson pruning), with **every** inhabited witness independently type-checked by `check_canon_up`;
- A bounded-depth unpruned search cross-check (`unpruned_inhabit`, disabling Dickson pruning and abstraction up to a depth/node bound) confirming agreement on every small suite sequent resolved without cutoff.

---

## 6. References

- A. Momigliano and F. Pfenning (2001/2003), *Higher-order pattern complement and the strict $\lambda$-calculus*, `arXiv:cs/0109072`; *ACM Transactions on Computational Logic* **4**(4), 493–529 (`doi:10.1145/937555.937559`).
- S. Kripke (1959), *The problem of entailment*, *J. Symbolic Logic* **24**(4), 324 (abstract).
- S. Schmitz (2016), *Implicational relevance logic is 2-ExpTime-complete*, *J. Symbolic Logic* **81**(2), 641–661 (`doi:10.1017/jsl.2015.7`; `arXiv:1402.0705`).
