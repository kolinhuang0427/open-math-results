# Proof: Non-Oracle $\mathsf{\forall Red + Res}$ Does Not Simulate Non-Oracle $\mathsf{CAQE}^{\mathsf{Core}}$

## Target Statement and Resolution

- **Source paper:** Benjamin Böhm and Olaf Beyersdorff, *"Towards Understanding the Complexity of CAQE: A Proof-Theoretic Analysis of its Core Procedure"*, `arXiv:2611.19613v1` [`cs.LO`/`cs.CC`], 14 November 2026 (preliminary conference version: SAT 2026, `LIPIcs.SAT.2026.7`).
- **Exact open problem** (`caqe-core-arxiv.tex`, Section 4, lines 713–716, immediately after Theorem 16 `thm:farpr-caqe`):
  > *"Whether the simulation of $\mathsf{CAQE}^{\mathsf{Core}}$ by $\mathsf{\forall Red + Res}$ also holds without NP oracles remains open. Note that such a simulation would not directly imply Theorem 16, since a $\mathsf{CAQE}^{\mathsf{Core}}$ refutation of small oracle size may contain large Resolution refutations $\rho$."*
- **Answer:** **NO (Exponential Separation — and Exponential Incomparability).** We construct an explicit family of false $\Sigma_3^b$ (3-block) QCNFs $\Phi_n = \exists \widetilde{X}_n\,\forall U_n\,\exists T_n \cdot \varphi_n$ (for all integers $n \ge 6$) of total literal length $N_n := |\Phi_n| = \Theta(n^6)$ such that:
  1. $\Phi_n$ admits a **tree-like** $\mathsf{CAQE}^{\mathsf{Core}}$ refutation $\kappa_n$ of oracle size $|\kappa_n| = \Theta(n^6) = O(N_n)$, **non-oracle line size** $O(n^{12}) = O(N_n^2)$, and total bit/symbol size $\mathrm{poly}(N_n)$. By Theorem 11 (`thm:caqe-alg-ps`) of `arXiv:2611.19613v1`, $\kappa_n$ also corresponds to a polynomial-size run of the basic algorithmic CAQE `solve` procedure (Rabe and Tentrup, 2015) without failed assumptions.
  2. Every **non-oracle** $\mathsf{\forall Red + Res}$ refutation $\nu$ of $\Phi_n$ has size (already counting only the number of clauses in its top-level $\mathsf{Res}$ refutation) at least
     $$|\nu| \;\ge\; \left(\frac{4}{3}\right)^{n/24} \;=\; 2^{\Omega(n)} \;=\; 2^{\Omega(N_n^{1/6})}.$$
  Consequently, non-oracle $\mathsf{\forall Red + Res}$ (and equivalently $\mathsf{level\text{-}ordered\ Q\text{-}Res}$; Tentrup, 2017) does **not** simulate non-oracle $\mathsf{CAQE}^{\mathsf{Core}}$ even on $\Sigma_3^b$ QCNFs. Combined with Theorem 34 (`Thm:SeparationCAQEfarpr`) of `arXiv:2611.19613v1` (which gives $O(1)$-size non-oracle $\mathsf{\forall Red + Res}$ refutations and $2^n$-size $\mathsf{CAQE}^{\mathsf{Core}}$ lower bounds for the $\Sigma_3^b$ family $\mathtt{Copy}_n$), non-oracle $\mathsf{CAQE}^{\mathsf{Core}}$ and non-oracle $\mathsf{\forall Red + Res}$ are **exponentially incomparable** on $\Sigma_3^b$ QCNFs.

---

## Proof Overview

In Theorem 16 (`thm:farpr-caqe`) of `arXiv:2611.19613v1`, the NP-oracle simulation of $\mathsf{CAQE}^{\mathsf{Core}}$ by $(\mathsf{\forall Red + Res})^{\mathsf{NP}}$ translates an existential refutation slice—which proves unsatisfiability of $\Phi_{\exists V} \wedge \bigwedge_{h=1}^{g} G^{\exists}_{\beta_h}$ by a propositional Resolution refutation $\rho$ that **uses the auxiliary $B$-variables**—into a $\mathsf{\forall Red + Res}$ resolution step requiring a propositional Resolution refutation $\pi$ of the **$B$-eliminated** CNF $\bigwedge_{h=1}^{g} \bigvee_{r \in \mathcal{P}_h} C_r|_V$. As Böhm and Beyersdorff observe (lines 713–716), eliminating the auxiliary $B$-variables might incur an exponential blow-up.

We prove that this blow-up is **unavoidably exponential**, in three modular stages:
1. **Theorem 1 (Selector-Guard Canonicalization):** Given any *disjoint-block Level-1 pair* $(\mathcal{A}, \{B_1, \dots, B_g\})$ over $X$ where $\mathcal{F}_B := \bigwedge_{r=1}^k (A_r \vee b_r) \wedge \bigwedge_{h=1}^g \bigvee_{r \in B_h} \bar{b}_r$ has a short Resolution refutation $\rho$ while $\mathcal{F}_{\mathrm{no}\text{-}B} := \bigwedge_{h=1}^g \bigvee_{r \in B_h} A_r$ requires large Resolution refutations, we add $g$ existential selector variables $S = \{s_1, \dots, s_g\}$ to form a **canonical** CNF $\widetilde{\mathcal{A}}$ over $\widetilde{X} = X \cup S$ whose exact family of minimal correction subsets (MCSes) $\{\widetilde{B}_1, \dots, \widetilde{B}_{\tilde{g}}\}$ is completely characterized, preserves $\widetilde{\mathcal{F}}_{\mathrm{no}\text{-}B}|_{S = \mathbf{0}} = \mathcal{F}_{\mathrm{no}\text{-}B}$ identically, and retains an explicit polynomial-size Resolution refutation $\tilde{\rho}$ of $\widetilde{\mathcal{F}}_B$.
2. **Theorem 2 (3-Block QCNF Lift):** Any canonical pair $(\widetilde{\mathcal{A}}, \{\widetilde{B}_1, \dots, \widetilde{B}_{\tilde{g}}\})$ lifts directly to a false $\Sigma_3^b$ QCNF $\Phi = \exists \widetilde{X}\,\forall U\,\exists T \cdot \varphi$ that admits an explicit tree-like non-oracle $\mathsf{CAQE}^{\mathsf{Core}}$ refutation of size $O(|\tilde{\rho}| + \tilde{g}^2 + \tilde{g}\tilde{k})$, while every non-oracle $\mathsf{\forall Red + Res}$ refutation of $\Phi$ has size at least $\mathsf{Res}(\mathcal{F}_{\mathrm{no}\text{-}B})$.
3. **Instantiation via $GOP^{\oplus 2}(G_n)$ (Lemmas A–D):** Following Segerlind, Buss, and Impagliazzo (2004, *SIAM J. Comput.* 33(5):1171–1200, Sections 8–9), we instantiate Theorem 1 + Theorem 2 with the $2$-parity graph ordering principle $GOP^{\oplus 2}(G_n)$ on a connected $(1/6)$-neighborly bounded-degree graph $G_n$ ($\Delta(G_n) \le 86$). By keeping each wide no-local-minimum clause as a singleton block ($|B_{u,f}| = 1$) while sharing only width-2 parity clauses across antisymmetry ($|B|=2$) and transitivity ($|B|=3$), every MCS of $\widetilde{\mathcal{A}}$ has size at most $3$ and $\tilde{g} = \Theta(n^6)$. For completeness and total self-containment, we include a complete elementary proof of the existence of $G_n$ for all $n \ge 6$ (Lemma A, fixing a minor degree/connectivity oversight in SBI04's proof of Theorem 9.9), the $n/12$ Resolution width lower bound for $GOP(G_n)$ (Lemma B, after SBI04 Lemma 8.17), the $(4/3)^{n/24}$ Resolution size lower bound for $GOP^{\oplus 2}(G_n)$ (Lemma C, specializing SBI04 Theorem 9.9 to $k = 1$), and the explicit weakening-free $O(n^3)$ Level-1 Resolution refutation $\rho$ of $\mathcal{F}_B$ (Lemma D).

---

## Section 1: Preliminaries and Proof Systems

All notation follows Sections 2 and 4 of `arXiv:2611.19613v1` (compiled numbering verified directly against `caqe-core-arxiv.tex` and `jsat-arxiv.cls`).

- **Literals, clauses, and assignments:** A *clause* is a finite set (viewed as a disjunction) of literals over Boolean variables; $(\bot)$ denotes the empty clause. A clause is *tautological* if it contains both $x$ and $\bar{x}$ for some variable $x$. For a variable set $V$, $\langle V \rangle$ denotes the set of total assignments $\alpha : V \to \{0, 1\}$. For a partial assignment $\sigma$ and a clause $C$, $C|_\sigma = 1$ (deleted) if $\sigma$ satisfies at least one literal of $C$, and otherwise $C|_\sigma = \{\ell \in C : \var(\ell) \notin \mathrm{dom}(\sigma)\}$. For a variable set $V$, $C|_V := \{\ell \in C : \var(\ell) \in V\}$.
- **Resolution ($\mathsf{Res}$):** A $\mathsf{Res}$ refutation of a CNF $\varphi$ is a sequence of non-tautological clauses $\pi = (C_1, \dots, C_L)$ with $C_L = (\bot)$ where each $C_i$ is either an axiom $C_i \in \varphi$ or derived by binary resolution $C_i = (C_a \setminus \{x\}) \cup (C_b \setminus \{\bar{x}\})$ with $x \in C_a$, $\bar{x} \in C_b$, and $a, b < i$. Its size is $|\pi| := L$, and its width is $w(\pi) := \max_{1 \le i \le L} |C_i|$. Let $\mathsf{Res}(\varphi)$ denote the minimum size of a $\mathsf{Res}$ refutation of $\varphi$, and $w_{\mathsf{Res}}(\varphi)$ the minimum width. (Note: `caqe-core-arxiv.tex`, line 286, writes $(C_a \vee C_b)\setminus\{x, \bar{x}\}$ for the resolution rule on non-tautological clauses; under the sound form $(C_a \setminus \{x\}) \cup (C_b \setminus \{\bar{x}\})$, any tautological derived clause can be eliminated without increasing size or width, as any resolvent with a tautological parent containing both $x$ and $\bar{x}$ is subsumed by the other parent.)

We record the standard restriction and subsumption lemma for $\mathsf{Res}$ (needed in both Lemma C and Theorem 2):

> **Lemma 1.1 (Restriction and Subsumption for $\mathsf{Res}$).**
> 1. *Restriction:* Let $\pi = (C_1, \dots, C_L)$ be a $\mathsf{Res}$ refutation of a CNF $\varphi$ and let $\sigma$ be a partial assignment. Then $\varphi|_\sigma$ has a $\mathsf{Res}$ refutation $\pi'$ of size $|\pi'| \le L$ in which every clause $C'_j$ is a subclause of $C_i|_\sigma$ for some $C_i \in \pi$ with $C_i|_\sigma \neq 1$. In particular, $w(\pi') \le \max\{|C_i|_\sigma| : C_i \in \pi,\, C_i|_\sigma \neq 1\}$.
> 2. *Subsumption:* Let $\varphi$ and $\psi$ be CNFs such that every clause $W \in \varphi$ contains some clause $D_W \in \psi$ ($D_W \subseteq W$). Then every $\mathsf{Res}$ refutation $\pi$ of $\varphi$ yields a $\mathsf{Res}$ refutation $\pi'$ of $\psi$ with $|\pi'| \le |\pi|$ and $w(\pi') \le w(\pi)$.

*Proof.*
(1) By induction on $i = 1, \dots, L$, for every $C_i$ with $C_i|_\sigma \neq 1$ we assign a derived non-tautological clause $C'_i \subseteq C_i|_\sigma$ using at most one new line for index $i$. If $C_i \in \varphi$ and $C_i|_\sigma \neq 1$, set $C'_i := C_i|_\sigma \in \varphi|_\sigma$. If $C_i = (C_a \setminus \{x\}) \cup (C_b \setminus \{\bar{x}\})$ with $C_i|_\sigma \neq 1$:
- If $\sigma(x) = 1$, then $C_b|_\sigma \subseteq C_i|_\sigma \neq 1$, so we set $C'_i := C'_b \subseteq C_b|_\sigma \subseteq C_i|_\sigma$ (0 new lines).
- If $\sigma(x) = 0$, symmetrically set $C'_i := C'_a \subseteq C_a|_\sigma \subseteq C_i|_\sigma$ (0 new lines).
- If $x \notin \mathrm{dom}(\sigma)$, then neither $C_a|_\sigma = 1$ nor $C_b|_\sigma = 1$ (any literal satisfied by $\sigma$ in $C_a \setminus \{x\}$ or $C_b \setminus \{\bar{x}\}$ would lie in $C_i$). By IH we have $C'_a \subseteq C_a|_\sigma$ and $C'_b \subseteq C_b|_\sigma$. If $x \notin C'_a$, set $C'_i := C'_a$; else if $\bar{x} \notin C'_b$, set $C'_i := C'_b$; else resolve $C'_a$ and $C'_b$ on $x$ to get $C'_i = (C'_a \setminus \{x\}) \cup (C'_b \setminus \{\bar{x}\}) \subseteq C_i|_\sigma$ (1 new line, non-tautological since $C_i|_\sigma$ is non-tautological).
Since $(\bot)|_\sigma = (\bot) \neq 1$, $C'_L = (\bot)$, and collecting the distinct lines created gives a valid $\mathsf{Res}$ refutation $\pi'$ with $|\pi'| \le L$.

(2) Identical induction on $i = 1, \dots, L$: maintain $C'_i \subseteq C_i$. For an axiom $W \in \varphi$, set $C'_i := D_W \in \psi$. For a resolution $C_i = (C_a \setminus \{x\}) \cup (C_b \setminus \{\bar{x}\})$, if $x \notin C'_a$ set $C'_i := C'_a$; if $\bar{x} \notin C'_b$ set $C'_i := C'_b$; otherwise resolve $C'_a$ and $C'_b$ on $x$ to obtain $C'_i \subseteq C_i$. Again $C'_L = (\bot)$, $|\pi'| \le |\pi|$, and $w(\pi') \le w(\pi)$. $\square$

- **$\mathsf{CAQE}^{\mathsf{Core}}$ (Definitions 3, 4, 9, 10 of `arXiv:2611.19613v1`):**
  Let $\Phi = Q_1 V_1 \dots Q_d V_d \cdot C_1 \wedge \dots \wedge C_K$ be a QCNF with pairwise disjoint non-empty quantifier blocks, $Q_i \neq Q_{i+1}$, and $Q_d = \exists$. Introduce auxiliary variables $B = \{b_1, \dots, b_K\}$ disjoint from $\var(\Phi)$.
  - *Splitting (Definition 3):* If $Q_1 = \exists$, $C_{r,1} := C_r|_{V_1} \vee b_r$ and $C_{r,>1} := C_r|_{\var(\Phi)\setminus V_1} \vee \bar{b}_r$; set $\Phi_{\exists V_1} := \bigwedge_{r=1}^K C_{r,1}$. If $Q_1 = \forall$, $C_{r,1} := \bigwedge_{\ell \in C_r|_{V_1}} (\bar{\ell} \vee \bar{b}_r)$ and $C_{r,>1} := C_r|_{\var(\Phi)\setminus V_1} \vee \bar{b}_r$; set $\Phi_{\forall V_1} := \bigwedge_{r=1}^K C_{r,1}$. For $\beta \in \langle B \rangle$, $\Phi_{>1}|_\beta := Q_2 V_2 \dots Q_d V_d \cdot \bigwedge_{r : \beta(b_r)=1} C_r|_{\var(\Phi)\setminus V_1}$, retaining original clause indices $J = \{r : \beta(b_r) = 1\}$ (for a restricted formula with clause index set $J$, its auxiliary variables are $\{b_r : r \in J\}$).
  - *Canonical assignment (Definition 4):* For $\alpha \in \langle V_1 \rangle$, $\beta \in \langle B_J \rangle$ is *canonical for $\alpha$* if $\beta(b_r) = 0 \iff \alpha \models C_r$ for all $r \in J$. By Lemma 5 (`Lemma:alphaBetaSatisfies`), $\alpha \cup \beta \models \Phi_{Q_1 V_1}$, and by Lemmas 13–14, $\Phi_{>1}|_\beta = \Phi|_\alpha$.
  - *Refinement clauses:* $G^{\exists}_\beta := \bigvee_{b \in \beta^{-1}(1)} \bar{b}$ and $G^{\forall}_\beta := \bigvee_{b \in \beta^{-1}(0)} b$.
  - *Slices and $\mathsf{CAQE}^{\mathsf{Core}}$ refutations (Definitions 9–10):*
    1. A *propositional refutation slice* for a propositional formula $\Psi$ (single existential block) is $\mathcal{S} = (\Psi, \pi)$ where $\pi$ is a $\mathsf{Res}$ refutation of $\Psi$; its oracle size is $|\mathcal{S}| := 1$.
    2. A *non-propositional refutation slice* for $\Psi$ with first block $Q_1 V_1$ is $\mathcal{S} = (\Psi, (\alpha_1, \dots, \alpha_g), (\beta_1, \dots, \beta_g), (\mathcal{S}_1, \dots, \mathcal{S}_g), \rho)$ with $g \ge 1$, $\alpha_j \in \langle V_1 \rangle$, $\beta_j \in \langle B_J \rangle$, each $\mathcal{S}_j$ a slice for $\Psi_{>1}|_{\beta_j}$:
       - if $Q_1 = \exists$: $\alpha_j \cup \beta_j \models \Psi_{\exists V_1} \wedge \bigwedge_{a=1}^{j-1} G^{\exists}_{\beta_a}$ for $j = 1, \dots, g$, every $\mathcal{S}_j$ is a refutation slice, and $\rho$ is a $\mathsf{Res}$ refutation of $\Psi_{\exists V_1} \wedge \bigwedge_{a=1}^{g} G^{\exists}_{\beta_a}$;
       - if $Q_1 = \forall$: each $\beta_j$ is canonical for $\alpha_j$, $\alpha_j \cup \beta_j \models \Psi_{\forall V_1} \wedge \bigwedge_{a=1}^{j-1} G^{\forall}_{\beta_a}$ for $j = 1, \dots, g$, $\mathcal{S}_1, \dots, \mathcal{S}_{g-1}$ are verification slices, $\mathcal{S}_g$ is a refutation slice, and $\rho$ is a placeholder.
       Its oracle size is $|\mathcal{S}| := g$.
    3. A *$\mathsf{CAQE}^{\mathsf{Core}}$ refutation* of $\Phi$ is a sequence of slices $\kappa = (\mathcal{S}_1, \dots, \mathcal{S}_e)$ where $\mathcal{S}_e$ is a refutation slice for $\Phi$ and each slice refers only to earlier slices. Its *oracle size* is $|\kappa| := \sum_{i=1}^e |\mathcal{S}_i|$, and its *non-oracle size* (lines 485 and 713–716) counts both the slices and all propositional $\mathsf{Res}$ refutations embedded in $\kappa$:
       $$|\kappa|_{\text{non-oracle}} := |\kappa| + \sum_{\mathcal{S} = (\Psi, \pi) \in \kappa} |\pi| + \sum_{\substack{\mathcal{S} \in \kappa \text{ non-prop.,}\\ \rho \text{ is a }\mathsf{Res}\text{ ref.}}} |\rho|.$$
       We also note the total bit/symbol length $\|\kappa\|$, obtained by multiplying clause counts by maximum literal width and $O(\log |\var(\Phi)|)$. A $\mathsf{CAQE}^{\mathsf{Core}}$ proof is *tree-like* if every slice is referred to by at most one other slice (Theorem 11: tree-like $\mathsf{CAQE}^{\mathsf{Core}}$ proofs correspond efficiently to runs of basic algorithmic CAQE without failed assumptions).

- **$\mathsf{\forall Red + Res}$ (Definition 15 of `arXiv:2611.19613v1`; Tentrup, 2017):**
  For a QCNF $\Phi = Q_1 V_1 \dots Q_d V_d \cdot C_1 \wedge \dots \wedge C_K$, a $\mathsf{\forall Red + Res}$ proof is a sequence of lines $\mathcal{P}^a$ with $\mathcal{P} \subseteq \{1, \dots, K\}$ and $a \in \{0, 1, \dots, d\}$ derived by:
  - *Axiom rule:* $\dfrac{}{\{q\}^d}$ for $q \in \{1, \dots, K\}$;
  - *Resolution rule* ($Q_a = \exists$): $\dfrac{\mathcal{P}_1^a \;\dots\; \mathcal{P}_m^a \qquad \pi}{(\mathcal{P}_1 \cup \dots \cup \mathcal{P}_m)^{a-1}}$ where $\pi$ is a $\mathsf{Res}$ refutation of $\bigwedge_{i=1}^m \bigvee_{q \in \mathcal{P}_i} C_q|_{V_a}$;
  - *Reduction rule* ($Q_a = \forall$): $\dfrac{\mathcal{P}^a}{\mathcal{P}^{a-1}}$ provided there is no $u \in V_a$ with both $u$ and $\bar{u}$ in $\bigvee_{q \in \mathcal{P}} C_q|_{V_a}$.
  A $\mathsf{\forall Red + Res}$ *refutation* derives $\mathcal{P}^0$ for some $\mathcal{P} \subseteq \{1, \dots, K\}$. Its **non-oracle size** $|\nu|$ is the number of lines $\mathcal{P}^a$ plus the sum of the sizes $|\pi|$ of all $\mathsf{Res}$ refutations $\pi$ used in the proof. (By Tentrup 2017, $\mathsf{\forall Red + Res} \equiv_p \mathsf{level\text{-}ordered\ Q\text{-}Res}$.)

---

## Section 2: Theorem 1 — Selector-Guard Canonicalization

For any CNF $\mathcal{A} = \{A_1, \dots, A_k\}$ over a variable set $X$ and any assignment $\alpha \in \langle X \rangle$, define the set of indices of clauses falsified by $\alpha$:
$$F_{\mathcal{A}}(\alpha) := \{ r \in [k] : \alpha \not\models A_r \}.$$
A *minimal correction subset (MCS)* of an unsatisfiable CNF $\mathcal{A}$ is an inclusion-minimal element of $\{F_{\mathcal{A}}(\alpha) : \alpha \in \langle X \rangle\}$. Given a family $\mathcal{B} = \{B_1, \dots, B_g\}$ of non-empty subsets of $[k]$, define the two associated CNFs:
- the **$B$-free CNF** over $X$: $\mathcal{F}_{\mathrm{no}\text{-}B}(\mathcal{A}, \mathcal{B}) := \bigwedge_{h=1}^{g} D_h$, where $D_h := \bigvee_{r \in B_h} A_r$;
- the **one-sided $B$-variable CNF** over $X \cup \{b_1, \dots, b_k\}$:
  $$\mathcal{F}_B(\mathcal{A}, \mathcal{B}) := \left(\bigwedge_{r=1}^{k} (A_r \vee b_r)\right) \wedge \left(\bigwedge_{h=1}^{g} \bigvee_{r \in B_h} \bar{b}_r\right).$$
We say that $(\mathcal{A}, \mathcal{B})$ is **canonical** if $\mathcal{B}$ equals the exact set of all MCSes of $\mathcal{A}$ (equivalently: $\mathcal{B}$ is an antichain of non-empty sets, every $B_h \in \mathcal{B}$ equals $F_{\mathcal{A}}(\alpha_h)$ for some $\alpha_h \in \langle X \rangle$, and every $\alpha \in \langle X \rangle$ satisfies $B_h \subseteq F_{\mathcal{A}}(\alpha)$ for some $h \in [g]$).

We say that $(\mathcal{A}, \mathcal{B})$ is a **disjoint-block Level-1 pair** if:
1. $g = |\mathcal{B}| \ge 2$, and $\mathcal{A} = \{A_1, \dots, A_k\}$ consists of pairwise distinct, non-empty, non-tautological clauses over $X$;
2. $\mathcal{B} = \{B_1, \dots, B_g\}$ is a strict antichain of non-empty subsets of $[k]$ ($B_i \not\subseteq B_j$ for all $i \neq j$);
3. for each $h \in [g]$, the clauses $\{A_r : r \in B_h\}$ are pairwise variable-disjoint (hence each $D_h = \bigvee_{r \in B_h} A_r$ is non-tautological);
4. $\mathcal{F}_{\mathrm{no}\text{-}B}(\mathcal{A}, \mathcal{B}) = \bigwedge_{h=1}^{g} D_h$ is unsatisfiable.

> **Theorem 1 (Selector-Guard Canonicalization).**
> Let $(\mathcal{A}, \mathcal{B})$ be a disjoint-block Level-1 pair over $X$ with $|\mathcal{A}| = k$ and $|\mathcal{B}| = g$. Introduce $g$ fresh selector variables $S = \{s_1, \dots, s_g\}$ disjoint from $X$, set $\widetilde{X} := X \cup S$, and define the CNF $\widetilde{\mathcal{A}}$ over $\widetilde{X}$ consisting of the following $\tilde{k}$ pairwise distinct, non-empty, non-tautological clauses:
> 1. *Guarded clauses* ($r \in [k]$):
>    $$\widetilde{A}_r := A_r \vee \bigvee_{\substack{h \in [g] \\ r \notin B_h}} s_h.$$
> 2. *At-most-one selector clauses* ($1 \le h_1 < h_2 \le g$):
>    $$M_{h_1, h_2} := (\bar{s}_{h_1} \vee \bar{s}_{h_2}).$$
> 3. *Locking clauses* ($h \in [g]$, $\ell \in D_h$):
>    $$L_{h, \ell} := \bar{s}_h \vee \bar{\ell} \vee \bigvee_{h' \in [g] \setminus \{h\}} s_{h'}.$$
>
> Then $\widetilde{\mathcal{A}}$ is unsatisfiable with $\tilde{k} = k + \binom{g}{2} + \sum_{h=1}^{g} |D_h|$ clauses, and its exact set $\widetilde{\mathcal{B}} = \{\widetilde{B}_1, \dots, \widetilde{B}_{\tilde{g}}\}$ of all MCSes satisfies:
> 1. **(Exact Canonical MCS Characterization)** Writing $B_h = \{r_{h,1}, \dots, r_{h,m_h}\}$ for each $h \in [g]$, we have $\widetilde{\mathcal{B}} = \mathcal{M}_{\mathrm{amo}} \cup \bigcup_{h=1}^{g} \mathcal{M}_h$ (disjoint union), where:
>    - $\mathcal{M}_{\mathrm{amo}} := \bigl\{ \{M_{h_1, h_2}\} : 1 \le h_1 < h_2 \le g \bigr\}$ (size $\binom{g}{2}$),
>    - $\mathcal{M}_h := \bigl\{ \{c_1, \dots, c_{m_h}\} : c_p \in \{r_{h,p}\} \cup \{L_{h,\ell} : \ell \in A_{r_{h,p}}\} \text{ for } p = 1, \dots, m_h \bigr\}$ (size $\prod_{p=1}^{m_h} (|A_{r_{h,p}}| + 1)$).
>    In particular, $\tilde{g} = \binom{g}{2} + \sum_{h=1}^{g} \prod_{r \in B_h} (|A_r| + 1)$, $\max_{h'} |\widetilde{B}_{h'}| = \max_{h} |B_h|$, and every $B_h \in \mathcal{B}$ appears in $\mathcal{M}_h \subseteq \widetilde{\mathcal{B}}$.
> 2. **(Exact $S = \mathbf{0}$ Restriction Preservation)** Under $\sigma_S := \{s_1 \mapsto 0, \dots, s_g \mapsto 0\}$, every clause $\widetilde{D} := \bigvee_{q \in \widetilde{B}} \widetilde{A}_q$ ($\widetilde{B} \in \widetilde{\mathcal{B}}$) satisfies:
>    - $\widetilde{D}|_{\sigma_S} = 1$ if $\widetilde{B} \in \mathcal{M}_{\mathrm{amo}}$ or $\widetilde{B} \in \mathcal{M}_h \setminus \{B_h\}$,
>    - $\widetilde{D}|_{\sigma_S} = D_h$ if $\widetilde{B} = B_h$ ($h \in [g]$).
>    Hence $\mathcal{F}_{\mathrm{no}\text{-}B}(\widetilde{\mathcal{A}}, \widetilde{\mathcal{B}})|_{\sigma_S} = \mathcal{F}_{\mathrm{no}\text{-}B}(\mathcal{A}, \mathcal{B})$, and every superclause $W \supseteq \widetilde{D}$ (for any $\widetilde{B} \in \widetilde{\mathcal{B}}$) restricts under $\sigma_S$ either to $1$ or to a superclause of some $D_h \in \mathcal{F}_{\mathrm{no}\text{-}B}(\mathcal{A}, \mathcal{B})$.
> 3. **(Polynomial-Overhead Resolution Simulation)** From any $\mathsf{Res}$ refutation $\rho$ of $\mathcal{F}_B(\mathcal{A}, \mathcal{B})$, one can construct a $\mathsf{Res}$ refutation $\tilde{\rho}$ of $\mathcal{F}_B(\widetilde{\mathcal{A}}, \widetilde{\mathcal{B}})$ of size
>    $$|\tilde{\rho}| \;\le\; |\rho| + \tilde{k} + \tilde{g} + \binom{g}{2} + g \sum_{h=1}^{g} (|B_h| + |D_h|) + \sum_{h=1}^{g} \sum_{p=1}^{m_h} \bigl(2|A_{r_{h,p}}| + 1\bigr) \prod_{q=1}^{p-1} \bigl(|A_{r_{h,q}}| + 1\bigr) + k g.$$

*Proof.*
First check distinctness and non-tautology of $\widetilde{\mathcal{A}}$. Each $\widetilde{A}_r$ contains only positive selector literals and non-tautological $A_r$; since the $A_r$ are pairwise distinct over $X$, the $\widetilde{A}_r$ are pairwise distinct. Each $M_{h_1, h_2}$ contains two negative selector literals and no $X$-literals. Each $L_{h, \ell}$ contains exactly one negative selector literal $\bar{s}_h$, exactly one $X$-literal $\bar{\ell}$, and $g - 1 \ge 1$ positive selector literals $s_{h'}$ ($h' \neq h$). Hence the three clause families are pairwise disjoint, every clause is non-empty and non-tautological, and $|\widetilde{\mathcal{A}}| = k + \binom{g}{2} + \sum_{h=1}^g |D_h|$.

**Proof of (1).** Set $\mathcal{M}_{\mathrm{all}} := \mathcal{M}_{\mathrm{amo}} \cup \bigcup_{h=1}^g \mathcal{M}_h$. We prove three claims: (a) every $C \in \mathcal{M}_{\mathrm{all}}$ equals $F_{\widetilde{\mathcal{A}}}(\tilde{\alpha})$ for an explicit $\tilde{\alpha} \in \langle \widetilde{X} \rangle$, (b) every $\alpha \in \langle \widetilde{X} \rangle$ has $C \subseteq F_{\widetilde{\mathcal{A}}}(\alpha)$ for some $C \in \mathcal{M}_{\mathrm{all}}$, and (c) $\mathcal{M}_{\mathrm{all}}$ is a strict antichain. Together (a)–(c) imply that $\mathcal{M}_{\mathrm{all}}$ is the exact set of all MCSes of $\widetilde{\mathcal{A}}$ (and $\widetilde{\mathcal{A}}$ is unsatisfiable since every $C \in \mathcal{M}_{\mathrm{all}}$ is non-empty).

- *(a) Realizability of every $C \in \mathcal{M}_{\mathrm{all}}$:*
  - **Case 1 ($C = \{M_{h_1, h_2}\} \in \mathcal{M}_{\mathrm{amo}}$):** Define $\tilde{\alpha} \in \langle \widetilde{X} \rangle$ by $\tilde{\alpha}(s_{h_1}) = \tilde{\alpha}(s_{h_2}) = 1$, $\tilde{\alpha}(s_{h'}) = 0$ for $h' \notin \{h_1, h_2\}$, and setting every literal $\ell \in D_{h_1}$ to $1$ (simultaneously possible because $D_{h_1}$ is non-tautological; assign any remaining $X$-variables arbitrarily to $0$). Then:
    - $\tilde{\alpha}$ falsifies $M_{h_1, h_2}$, and satisfies every other $M_{h'_1, h'_2}$ since at least one of $h'_1, h'_2$ is outside $\{h_1, h_2\}$.
    - For every $h \in [g]$ and $\ell \in D_h$, at least one of $h_1, h_2$ differs from $h$, so $+s_{h_1}$ or $+s_{h_2}$ appears in $L_{h, \ell}$ and satisfies it.
    - For every $r \in [k]$: if $r \notin B_{h_1}$ then $+s_{h_1} \in \widetilde{A}_r$ satisfies $\widetilde{A}_r$; if $r \in B_{h_1}$, then $A_r$ is non-empty with $A_r \subseteq D_{h_1}$, so $\tilde{\alpha}$ satisfies every literal of $A_r$ and hence satisfies $\widetilde{A}_r$.
    Thus $F_{\widetilde{\mathcal{A}}}(\tilde{\alpha}) = \{M_{h_1, h_2}\}$ exactly.
  - **Case 2 ($C = \{c_1, \dots, c_{m_h}\} \in \mathcal{M}_h$):** Define $\tilde{\alpha} \in \langle \widetilde{X} \rangle$ by $\tilde{\alpha}(s_h) = 1$, $\tilde{\alpha}(s_{h'}) = 0$ for all $h' \neq h$, and on each variable block $\var(A_{r_{h,p}})$ ($p = 1, \dots, m_h$, pairwise disjoint!):
    - if $c_p = r_{h,p}$, set every literal of $A_{r_{h,p}}$ to $0$ (possible since $A_{r_{h,p}}$ is non-tautological);
    - if $c_p = L_{h, \ell^*}$ for some $\ell^* \in A_{r_{h,p}}$, set $\tilde{\alpha}(\ell^*) = 1$ and set every other literal $\ell \in A_{r_{h,p}} \setminus \{\ell^*\}$ to $0$ (possible since $A_{r_{h,p}}$ is non-tautological, so distinct literals of $A_{r_{h,p}}$ have distinct variables).
    Assign remaining $X$-variables arbitrarily to $0$. Then:
    - Every $M_{h_1, h_2}$ is satisfied (only one selector is $1$).
    - Every $\widetilde{A}_r$ with $r \notin B_h$ contains $+s_h$ and is satisfied; every $L_{h', \ell}$ with $h' \neq h$ contains $+s_h$ and is satisfied.
    - For each $p \in [m_h]$: if $c_p = r_{h,p}$, then $\tilde{\alpha}$ falsifies $\widetilde{A}_{r_{h,p}}$ and satisfies every $L_{h, \ell}$ ($\ell \in A_{r_{h,p}}$) via $\bar{\ell}$; if $c_p = L_{h, \ell^*}$, then $\tilde{\alpha}$ satisfies $\widetilde{A}_{r_{h,p}}$ via $\ell^*$, falsifies $L_{h, \ell^*}$ (since $s_h = 1$, $\ell^* = 1$, and all $s_{h'} = 0$), and satisfies every $L_{h, \ell}$ ($\ell \in A_{r_{h,p}} \setminus \{\ell^*\}$) via $\bar{\ell}$.
    Thus $F_{\widetilde{\mathcal{A}}}(\tilde{\alpha}) = \{c_1, \dots, c_{m_h}\} = C$ exactly.

- *(b) Coverage of every $\alpha \in \langle \widetilde{X} \rangle$:* Let $W(\alpha) := \{h \in [g] : \alpha(s_h) = 1\}$.
  - If $|W(\alpha)| \ge 2$: choose $h_1 < h_2$ in $W(\alpha)$; then $M_{h_1, h_2} \in F_{\widetilde{\mathcal{A}}}(\alpha)$, so $\{M_{h_1, h_2}\} \subseteq F_{\widetilde{\mathcal{A}}}(\alpha)$.
  - If $W(\alpha) = \{h\}$: for each $p \in [m_h]$, either $\alpha \not\models A_{r_{h,p}}$ (in which case $\alpha \not\models \widetilde{A}_{r_{h,p}}$, so pick $c_p := r_{h,p} \in F_{\widetilde{\mathcal{A}}}(\alpha)$), or $\alpha \models \ell^*$ for some $\ell^* \in A_{r_{h,p}}$ (in which case $\alpha$ falsifies $\bar{s}_h$, $\bar{\ell}^*$, and all $s_{h'}$ for $h' \neq h$, so pick $c_p := L_{h, \ell^*} \in F_{\widetilde{\mathcal{A}}}(\alpha)$). Then $\{c_1, \dots, c_{m_h}\} \in \mathcal{M}_h$ satisfies $\{c_1, \dots, c_{m_h}\} \subseteq F_{\widetilde{\mathcal{A}}}(\alpha)$.
  - If $W(\alpha) = \emptyset$ ($\alpha|_S = \mathbf{0}$): since $\bigwedge_{h=1}^g D_h$ is unsatisfiable, there exists $h \in [g]$ such that $\alpha|_X \not\models D_h = \bigvee_{r \in B_h} A_r$. Since all selector literals are $0$, $\alpha \not\models \widetilde{A}_r$ for every $r \in B_h$. Thus $B_h \subseteq F_{\widetilde{\mathcal{A}}}(\alpha)$, where $B_h \in \mathcal{M}_h \subseteq \mathcal{M}_{\mathrm{all}}$.

- *(c) Strict antichain property:* Suppose $C, C' \in \mathcal{M}_{\mathrm{all}}$ satisfy $C \subseteq C'$.
  - If $C = \{M_{h_1, h_2}\} \in \mathcal{M}_{\mathrm{amo}}$, since $M_{h_1, h_2}$ occurs in no other member of $\mathcal{M}_{\mathrm{all}}$, we must have $C' = C$.
  - Otherwise $C \in \mathcal{M}_h$ for some $h \in [g]$, and since $C'$ contains elements of $C$, $C' \notin \mathcal{M}_{\mathrm{amo}}$, so $C' \in \mathcal{M}_{h'}$ for some $h' \in [g]$.
    - If $h' = h$, then $|C| = |C'| = m_h$ (the choices $c_1, \dots, c_{m_h}$ are pairwise distinct because the sets $\{r_{h,p}\} \cup \{L_{h,\ell} : \ell \in A_{r_{h,p}}\}$ are pairwise disjoint across $p$ by pairwise variable-disjointness of $A_{r_{h,p}}$), so $C \subseteq C'$ implies $C = C'$.
    - If $h' \neq h$: if $C$ contains any locking clause $L_{h, \ell}$, then $L_{h, \ell} \notin C'$ (as $\mathcal{M}_{h'}$ only uses guarded clauses from $B_{h'}$ and locking clauses indexed by $h'$), impossible. Hence $C$ contains no locking clauses, meaning $C = B_h$. Then $B_h = C \subseteq C' \cap [k] \subseteq B_{h'}$, contradicting the strict antichain assumption on $\mathcal{B}$!

**Proof of (2).** For $\widetilde{B} = \{M_{h_1, h_2}\} \in \mathcal{M}_{\mathrm{amo}}$, $\widetilde{D} = (\bar{s}_{h_1} \vee \bar{s}_{h_2})$ contains $\bar{s}_{h_1}$, so $\widetilde{D}|_{\sigma_S} = 1$. For $\widetilde{B} \in \mathcal{M}_h \setminus \{B_h\}$, $\widetilde{B}$ contains at least one locking clause $L_{h, \ell}$, so $\widetilde{D}$ contains $\bar{s}_h$ and $\widetilde{D}|_{\sigma_S} = 1$. For $\widetilde{B} = B_h$, every guarded clause $\widetilde{A}_r$ ($r \in B_h$) restricts under $\sigma_S$ to $A_r$, so $\widetilde{D}|_{\sigma_S} = \bigvee_{r \in B_h} A_r = D_h$. For any superclause $W \supseteq \widetilde{D}$, either $\sigma_S$ satisfies $W$ ($W|_{\sigma_S} = 1$, which is forced whenever $\widetilde{D}|_{\sigma_S} = 1$) or $W|_{\sigma_S} \supseteq \widetilde{D}|_{\sigma_S} = D_h \in \mathcal{F}_{\mathrm{no}\text{-}B}(\mathcal{A}, \mathcal{B})$.

**Proof of (3).** Denote the auxiliary $B$-variables of $\widetilde{\mathcal{A}}$ by $b_r$ ($r \in [k]$), $b_{M_{h_1, h_2}}$ ($1 \le h_1 < h_2 \le g$), and $b_{L_{h,\ell}}$ ($h \in [g], \ell \in D_h$). We construct a valid non-tautological $\mathsf{Res}$ refutation $\tilde{\rho}$ of $\mathcal{F}_B(\widetilde{\mathcal{A}}, \widetilde{\mathcal{B}})$ in five stages:

- *Stage 1 (Derive pairwise at-most-one clauses):* For each $1 \le h_1 < h_2 \le g$, resolve $(\bar{s}_{h_1} \vee \bar{s}_{h_2} \vee b_{M_{h_1, h_2}})$ with the Case-1 unit refinement clause $(\bar{b}_{M_{h_1, h_2}})$ on $b_{M_{h_1, h_2}}$ to derive $(\bar{s}_{h_1} \vee \bar{s}_{h_2})$ ($\binom{g}{2}$ steps).
- *Stage 2 (Isolate selector $s_h$ for each $h \in [g]$):* Fix $h \in [g]$. For each $r \in B_h$, $\widetilde{A}_r \vee b_r = A_r \vee b_r \vee \bigvee_{h' \neq h,\, r \notin B_{h'}} s_{h'}$ does not contain $s_h$; resolving sequentially against $(\bar{s}_h \vee \bar{s}_{h'})$ for each $h' \neq h$ with $r \notin B_{h'}$ derives a subclause $A^*_{h, r} \subseteq (\bar{s}_h \vee A_r \vee b_r)$ (specifically $A^*_{h, r} = (\bar{s}_h \vee A_r \vee b_r)$ if some $h' \neq h$ has $r \notin B_{h'}$, and $A^*_{h, r} = (A_r \vee b_r)$ otherwise; at most $g - 1$ steps per $r$). Similarly, for each $\ell \in D_h$, resolving $(L_{h, \ell} \vee b_{L_{h, \ell}}) = (\bar{s}_h \vee \bar{\ell} \vee b_{L_{h, \ell}} \vee \bigvee_{h' \neq h} s_{h'})$ against $(\bar{s}_h \vee \bar{s}_{h'})$ for every $h' \neq h$ derives $L^*_{h, \ell} := (\bar{s}_h \vee \bar{\ell} \vee b_{L_{h, \ell}})$ ($g - 1$ steps per $\ell$). Notice no step produces a tautology because $\bar{s}_h$ never meets $+s_h$ and each $s_{h'}$ is resolved once. Total steps across all $h$: at most $g \sum_{h=1}^g (|B_h| + |D_h|)$.
- *Stage 3 ($m_h$-fold collapse deriving unit $(\bar{s}_h)$ for each $h \in [g]$):* Fix $h \in [g]$ with $B_h = \{r_{h,1}, \dots, r_{h,m_h}\}$. For each $p \in \{1, \dots, m_h\}$, set $\Omega_{h,p} := \{r_{h,p}\} \cup \{L_{h, \ell} : \ell \in A_{r_{h,p}}\}$. The Case-2 refinement clauses in $\mathcal{M}_h$ are precisely
  $$R(c_1, \dots, c_{m_h}) := \bigvee_{q=1}^{m_h} \bar{b}_{c_q} \qquad \bigl((c_1, \dots, c_{m_h}) \in \Omega_{h,1} \times \dots \times \Omega_{h,m_h}\bigr).$$
  By downward induction on $p = m_h, m_h - 1, \dots, 0$, we derive for every prefix $(c_1, \dots, c_p) \in \Omega_{h,1} \times \dots \times \Omega_{h,p}$ a non-tautological clause
  $$Q_p(c_1, \dots, c_p) \;\subseteq\; \{\bar{s}_h\} \cup \{\bar{b}_{c_1}, \dots, \bar{b}_{c_p}\}.$$
  Base case $p = m_h$: $Q_{m_h}(c_1, \dots, c_{m_h}) := R(c_1, \dots, c_{m_h})$ is an axiom.
  Inductive step ($p \to p - 1$, $p \ge 1$): Fix $(c_1, \dots, c_{p-1})$ and write $\Gamma := \{\bar{b}_{c_1}, \dots, \bar{b}_{c_{p-1}}\}$ and $A_{r_{h,p}} = \{\ell_1, \dots, \ell_w\}$ ($w = |A_{r_{h,p}}| \ge 1$). Note that the variables of $A_{r_{h,p}}$, $\{b_c : c \in \Omega_{h,p}\}$, $\Gamma$, and $\{s_h\}$ are pairwise disjoint!
  - Start from $Q_p(c_1, \dots, c_{p-1}, r_{h,p}) \subseteq \{\bar{s}_h\} \cup \Gamma \cup \{\bar{b}_{r_{h,p}}\}$. If $\bar{b}_{r_{h,p}}$ is absent, this clause already lies in $\{\bar{s}_h\} \cup \Gamma$ and we set $Q_{p-1}(c_1, \dots, c_{p-1})$ to it; otherwise resolve it with $A^*_{h, r_{h,p}} \subseteq (\bar{s}_h \vee \ell_1 \vee \dots \vee \ell_w \vee b_{r_{h,p}})$ on $b_{r_{h,p}}$ to obtain $C^{(0)} \subseteq \{\bar{s}_h\} \cup \Gamma \cup \{\ell_1, \dots, \ell_w\}$ (1 step).
  - For $j = 1, \dots, w$: if $\ell_j \notin C^{(j-1)}$, set $C^{(j)} := C^{(j-1)}$. Otherwise look at $Q_p(c_1, \dots, c_{p-1}, L_{h, \ell_j}) \subseteq \{\bar{s}_h\} \cup \Gamma \cup \{\bar{b}_{L_{h, \ell_j}}\}$: if $\bar{b}_{L_{h, \ell_j}}$ is absent, we already have a subclause of $\{\bar{s}_h\} \cup \Gamma$ and stop; otherwise resolve it with $L^*_{h, \ell_j} = (\bar{s}_h \vee \bar{\ell}_j \vee b_{L_{h, \ell_j}})$ on $b_{L_{h, \ell_j}}$ to obtain $N_j \subseteq \{\bar{s}_h\} \cup \Gamma \cup \{\bar{\ell}_j\}$, and resolve $C^{(j-1)}$ with $N_j$ on $\var(\ell_j)$ to obtain $C^{(j)} \subseteq \{\bar{s}_h\} \cup \Gamma \cup \{\ell_{j+1}, \dots, \ell_w\}$ (2 steps; non-tautological because $A_{r_{h,p}}$ is non-tautological so $\ell_1, \dots, \ell_w$ lie on distinct variables disjoint from $\Gamma \cup \{s_h\}$).
  - After $j = w$, $C^{(w)} \subseteq \{\bar{s}_h\} \cup \Gamma$, giving $Q_{p-1}(c_1, \dots, c_{p-1})$ in at most $2w + 1$ steps!
  At $p = 0$, $Q_0() \subseteq \{\bar{s}_h\}$. If $Q_0() = (\bot)$ we have already refuted $\mathcal{F}_B(\widetilde{\mathcal{A}}, \widetilde{\mathcal{B}})$; otherwise $Q_0() = (\bar{s}_h)$ is the unit clause $(\bar{s}_h)$! Total resolution steps in Stage 3: at most $\sum_{h=1}^{g} \sum_{p=1}^{m_h} (2|A_{r_{h,p}}| + 1) \prod_{q=1}^{p-1} (|A_{r_{h,q}}| + 1)$.
- *Stage 4 (Recover exact Level-1 clauses):* For each $r \in [k]$, resolve $(\widetilde{A}_r \vee b_r) = (A_r \vee b_r \vee \bigvee_{h : r \notin B_h} s_h)$ sequentially with the unit clauses $(\bar{s}_h)$ ($h \in [g], r \notin B_h$) to obtain $(A_r \vee b_r)$ exactly (at most $kg$ steps).
- *Stage 5 (Run $\rho$):* Together with the all-clause Case-2 refinement axioms $\bigvee_{r \in B_h} \bar{b}_r$ ($h \in [g]$, corresponding to $B_h \in \mathcal{M}_h \subseteq \widetilde{\mathcal{B}}$), we have every clause of $\mathcal{F}_B(\mathcal{A}, \mathcal{B})$. Appending the resolution steps of $\rho$ derives $(\bot)$ within the claimed size bound (adding at most $\tilde{k} + \tilde{g}$ for axioms of $\mathcal{F}_B(\widetilde{\mathcal{A}}, \widetilde{\mathcal{B}})$). $\square$

---

## Section 3: Theorem 2 — Lifting Canonical Level-2 Pairs to $\Sigma_3^b$ QCNFs

> **Theorem 2 (3-Block QCNF Lift).**
> Let $(\widetilde{\mathcal{A}}, \widetilde{\mathcal{B}})$ be a canonical pair over $\widetilde{X}$ with $\widetilde{\mathcal{A}} = \{\widetilde{A}_1, \dots, \widetilde{A}_{\tilde{k}}\}$ (pairwise distinct, non-empty, non-tautological clauses) and exact MCS set $\widetilde{\mathcal{B}} = \{\widetilde{B}_1, \dots, \widetilde{B}_{\tilde{g}}\}$. Introduce disjoint variable blocks $U = \{u_1, \dots, u_{\tilde{g}}\}$ and $T = \{t_1, \dots, t_{\tilde{k}}\}$, and define the $\Sigma_3^b$ QCNF $\Phi := \exists \widetilde{X}\,\forall U\,\exists T \cdot C_1 \wedge \dots \wedge C_K$ ($K := \tilde{k} + \tilde{g}$) with clauses:
> $$C_r := \widetilde{A}_r \vee t_r \quad (r \in [\tilde{k}]), \qquad C_{\tilde{k}+h} := u_h \vee \bigvee_{r \in \widetilde{B}_h} \bar{t}_r \quad (h \in [\tilde{g}]).$$
> Then $\Phi$ is false and:
> 1. **($\mathsf{CAQE}^{\mathsf{Core}}$ Upper Bound)** If $\mathcal{F}_B(\widetilde{\mathcal{A}}, \widetilde{\mathcal{B}})$ has a $\mathsf{Res}$ refutation $\tilde{\rho}$, then $\Phi$ has a **tree-like** $\mathsf{CAQE}^{\mathsf{Core}}$ refutation $\kappa$ of oracle size $|\kappa| = 3\tilde{g}$ and non-oracle size
>    $$|\kappa|_{\text{non-oracle}} \;\le\; 3\tilde{g} + |\tilde{\rho}| + \tilde{g}^2 + 2\tilde{g} + \sum_{h=1}^{\tilde{g}} \bigl(2|\widetilde{B}_h| + 1\bigr).$$
> 2. **($\mathsf{\forall Red + Res}$ Lower Bound)** Every non-oracle $\mathsf{\forall Red + Res}$ refutation $\nu$ of $\Phi$ contains a top-level $\mathsf{Res}$ refutation $\pi_{\mathrm{top}}$ of a CNF $\chi$ whose every clause is a superclause of $\widetilde{D}_h := \bigvee_{r \in \widetilde{B}_h} \widetilde{A}_r$ for some $h \in [\tilde{g}]$. Consequently,
>    $$|\nu| \;\ge\; |\pi_{\mathrm{top}}| \;\ge\; \mathsf{Res}\bigl(\mathcal{F}_{\mathrm{no}\text{-}B}(\widetilde{\mathcal{A}}, \widetilde{\mathcal{B}})\bigr).$$
>    In particular, if $(\widetilde{\mathcal{A}}, \widetilde{\mathcal{B}})$ is produced by Theorem 1 from a disjoint-block Level-1 pair $(\mathcal{A}, \mathcal{B})$, then $|\nu| \ge \mathsf{Res}(\mathcal{F}_{\mathrm{no}\text{-}B}(\mathcal{A}, \mathcal{B}))$.

*Proof.*
All $K = \tilde{k} + \tilde{g}$ clauses of $\Phi$ are pairwise distinct and non-tautological, and $\widetilde{X}, U, T$ are non-empty and pairwise disjoint.

**Proof of (1) (Explicit Tree-Like Non-Oracle $\mathsf{CAQE}^{\mathsf{Core}}$ Refutation $\kappa$).**
Denote the auxiliary variables of $\Phi$ (Definition 3) by $B = \{b_1, \dots, b_{\tilde{k}}, e_1, \dots, e_{\tilde{g}}\}$, where $e_h := b_{\tilde{k}+h}$ corresponds to clause $C_{\tilde{k}+h}$.
At the first block $\exists \widetilde{X}$, Definition 3 yields:
$$\Phi_{\exists \widetilde{X}} = \left(\bigwedge_{r=1}^{\tilde{k}} (\widetilde{A}_r \vee b_r)\right) \wedge \left(\bigwedge_{h=1}^{\tilde{g}} (e_h)\right),$$
since $C_{\tilde{k}+h}|_{\widetilde{X}} = (\bot)$ (cf. Example 6 of `arXiv:2611.19613v1`).

Since $(\widetilde{\mathcal{A}}, \widetilde{\mathcal{B}})$ is canonical, for each $h \in [\tilde{g}]$ there exists $\tilde{\alpha}_h \in \langle \widetilde{X} \rangle$ with $F_{\widetilde{\mathcal{A}}}(\tilde{\alpha}_h) = \widetilde{B}_h$. Let $\tilde{\beta}_h \in \langle B \rangle$ be the canonical assignment for $\tilde{\alpha}_h$ (Definition 4):
$$\tilde{\beta}_h(b_r) = \begin{cases} 1 & \text{if } r \in \widetilde{B}_h, \\ 0 & \text{if } r \notin \widetilde{B}_h, \end{cases} \qquad \tilde{\beta}_h(e_{h'}) = 1 \quad \forall h' \in [\tilde{g}].$$
For every $h \in [\tilde{g}]$, we construct a propositional leaf slice $\mathcal{S}_{\mathrm{leaf}, h}$ and a universal slice $\mathcal{S}_{\forall, h}$ as follows:

- *Restricted formula $\Psi^{(h)} := \Phi_{>1}|_{\tilde{\beta}_h}$:* Its prefix is $\forall U\,\exists T$ and its indexed clause set is $J_h = \widetilde{B}_h \cup \{\tilde{k}+1, \dots, \tilde{k}+\tilde{g}\}$:
  $$\Psi^{(h)} = \forall U\,\exists T \cdot \left(\bigwedge_{r \in \widetilde{B}_h} (t_r)\right) \wedge \left(\bigwedge_{h'=1}^{\tilde{g}} \left(u_{h'} \vee \bigvee_{r \in \widetilde{B}_{h'}} \bar{t}_r\right)\right).$$
- *Universal slice $\mathcal{S}_{\forall, h}$ (Definition 9, item 3(b), $g = 1$):* Define $\mu_h \in \langle U \rangle$ by $\mu_h(u_h) = 0$ and $\mu_h(u_{h'}) = 1$ for all $h' \in [\tilde{g}] \setminus \{h\}$. Let $\gamma_h \in \langle B_{J_h} \rangle$ be canonical for $\mu_h$ on $\Psi^{(h)}$: $\gamma_h(b_r) = 1$ for all $r \in \widetilde{B}_h$, $\gamma_h(e_h) = 1$, and $\gamma_h(e_{h'}) = 0$ for all $h' \neq h$. By Lemma 5 (`Lemma:alphaBetaSatisfies`), $\mu_h \cup \gamma_h \models \Psi^{(h)}_{\forall U}$ (and there are no prior refinement clauses for $j = 1$). By Lemma 13 (`Lemma:PhiBetaContainedInPhiAlpha`), the child formula $\Theta^{(h)} := (\Psi^{(h)})_{>1}|_{\gamma_h} = \Psi^{(h)}|_{\mu_h}$ has prefix $\exists T$ (propositional) and matrix:
  $$\Theta^{(h)} = \left(\bigwedge_{r \in \widetilde{B}_h} (t_r)\right) \wedge \left(\bigvee_{r \in \widetilde{B}_h} \bar{t}_r\right).$$
- *Propositional leaf slice $\mathcal{S}_{\mathrm{leaf}, h} := (\Theta^{(h)}, \pi_h)$ (Definition 9, item 1):* Starting from the axiom $\bigvee_{r \in \widetilde{B}_h} \bar{t}_r$ and resolving sequentially with the $|\widetilde{B}_h|$ unit axioms $(t_r)$ ($r \in \widetilde{B}_h$) yields a valid $\mathsf{Res}$ refutation $\pi_h$ of $\Theta^{(h)}$ of size $|\pi_h| = 2|\widetilde{B}_h| + 1$. Thus $\mathcal{S}_{\mathrm{leaf}, h}$ is a refutation slice of oracle size $1$, and $\mathcal{S}_{\forall, h} := (\Psi^{(h)}, (\mu_h), (\gamma_h), (\mathcal{S}_{\mathrm{leaf}, h}), \text{--})$ is a valid refutation slice of oracle size $1$.
- *Top existential slice $\mathcal{S}_{\exists} := (\Phi, (\tilde{\alpha}_1, \dots, \tilde{\alpha}_{\tilde{g}}), (\tilde{\beta}_1, \dots, \tilde{\beta}_{\tilde{g}}), (\mathcal{S}_{\forall, 1}, \dots, \mathcal{S}_{\forall, \tilde{g}}), \rho_{\mathrm{top}})$ (Definition 9, item 3(a)):*
  - For every $j \in [\tilde{g}]$, $\tilde{\alpha}_j \cup \tilde{\beta}_j \models \Phi_{\exists \widetilde{X}}$ by Lemma 5. Moreover, for every $a < j$, since $\widetilde{\mathcal{B}}$ is an antichain, $\widetilde{B}_a \not\subseteq \widetilde{B}_j$; choosing $r \in \widetilde{B}_a \setminus \widetilde{B}_j$ gives $\tilde{\beta}_a(b_r) = 1$ and $\tilde{\beta}_j(b_r) = 0$, so $\tilde{\beta}_j \models G^{\exists}_{\tilde{\beta}_a} = \bigvee_{r \in \widetilde{B}_a} \bar{b}_r \vee \bigvee_{h'=1}^{\tilde{g}} \bar{e}_{h'}$.
  - It remains to construct the $\mathsf{Res}$ refutation $\rho_{\mathrm{top}}$ of
    $$\Phi_{\exists \widetilde{X}} \wedge \bigwedge_{h=1}^{\tilde{g}} G^{\exists}_{\tilde{\beta}_h} = \left(\bigwedge_{r=1}^{\tilde{k}} (\widetilde{A}_r \vee b_r)\right) \wedge \left(\bigwedge_{h'=1}^{\tilde{g}} (e_{h'})\right) \wedge \left(\bigwedge_{h=1}^{\tilde{g}} \left(\bigvee_{r \in \widetilde{B}_h} \bar{b}_r \vee \bigvee_{h'=1}^{\tilde{g}} \bar{e}_{h'}\right)\right).$$
    Take the $\tilde{g}$ unit axioms $(e_1), \dots, (e_{\tilde{g}})$ and the $\tilde{g}$ refinement axioms $G^{\exists}_{\tilde{\beta}_h}$. For each $h \in [\tilde{g}]$, resolve $G^{\exists}_{\tilde{\beta}_h}$ sequentially against $(e_1), \dots, (e_{\tilde{g}})$ ($\tilde{g}$ steps per $h$, total $\tilde{g}^2$ steps) to derive $\bigvee_{r \in \widetilde{B}_h} \bar{b}_r$. Together with $(\widetilde{A}_r \vee b_r)$ ($r \in [\tilde{k}]$), we have all axioms of $\mathcal{F}_B(\widetilde{\mathcal{A}}, \widetilde{\mathcal{B}})$; appending $\tilde{\rho}$ derives $(\bot)$ with total size $|\rho_{\mathrm{top}}| \le |\tilde{\rho}| + \tilde{g}^2 + 2\tilde{g}$.

Listing $\kappa := (\mathcal{S}_{\mathrm{leaf}, 1}, \mathcal{S}_{\forall, 1}, \dots, \mathcal{S}_{\mathrm{leaf}, \tilde{g}}, \mathcal{S}_{\forall, \tilde{g}}, \mathcal{S}_{\exists})$ gives a valid **tree-like** $\mathsf{CAQE}^{\mathsf{Core}}$ refutation of $\Phi$ (every non-root slice is referred to exactly once) of oracle size $|\kappa| = \tilde{g} + \tilde{g} + \tilde{g} = 3\tilde{g}$ and non-oracle size at most $3\tilde{g} + |\tilde{\rho}| + \tilde{g}^2 + 2\tilde{g} + \sum_{h=1}^{\tilde{g}} (2|\widetilde{B}_h| + 1)$. (Soundness of $\mathsf{CAQE}^{\mathsf{Core}}$, Corollary 20 of `arXiv:2611.19613v1`, also confirms $\Phi$ is false.)

**Proof of (2) (Lower Bound for Non-Oracle $\mathsf{\forall Red + Res}$).**
Let $\nu$ be any $\mathsf{\forall Red + Res}$ refutation of $\Phi$ (prefix length $d = 3$: $V_1 = \widetilde{X}$, $V_2 = U$, $V_3 = T$). Inspect the superscript $a \in \{0, 1, 2, 3\}$ of lines in $\nu$ according to Definition 15:
- *Superscript $a = 3$:* Neither the resolution rule (outputs $a - 1 \le 2$) nor the reduction rule (outputs $2 - 1 = 1$) can produce superscript $3$. Hence every line of superscript $3$ in $\nu$ is an axiom $\{q\}^3$ ($q \in [K]$).
- *Superscript $a = 2$:* The only rule producing superscript $2$ is the resolution rule at $a = 3$ ($Q_3 = \exists$, $V_3 = T$), applied to singletons $\{q_1\}^3, \dots, \{q_m\}^3$ with a $\mathsf{Res}$ refutation $\pi$ of
  $$\psi_{\mathcal{P}} := \bigwedge_{q \in \mathcal{P}} C_q|_T = \left(\bigwedge_{r \in \mathcal{P} \cap [\tilde{k}]} (t_r)\right) \wedge \left(\bigwedge_{\tilde{k}+h \in \mathcal{P}} \bigvee_{r \in \widetilde{B}_h} \bar{t}_r\right),$$
  where $\mathcal{P} := \{q_1, \dots, q_m\} \subseteq [K]$. We claim that unsatisfiability of $\psi_{\mathcal{P}}$ forces the existence of some $h \in [\tilde{g}]$ with $\tilde{k} + h \in \mathcal{P}$ and $\widetilde{B}_h \subseteq \mathcal{P}$. Indeed, consider the assignment $\tau \in \langle T \rangle$ defined by $\tau(t_r) := 1$ if $r \in \mathcal{P} \cap [\tilde{k}]$ and $\tau(t_r) := 0$ otherwise. Then $\tau$ satisfies every unit clause $(t_r)$ with $r \in \mathcal{P} \cap [\tilde{k}]$. Since $\psi_{\mathcal{P}}$ is unsatisfiable, $\tau$ must falsify some clause $\bigvee_{r \in \widetilde{B}_h} \bar{t}_r$ with $\tilde{k} + h \in \mathcal{P}$, which forces $\tau(t_r) = 1$ for every $r \in \widetilde{B}_h$, i.e., $\widetilde{B}_h \subseteq \mathcal{P}$.
- *Superscript $a = 1$:* The only rule producing superscript $1$ is the reduction rule at $a = 2$ ($Q_2 = \forall$, $V_2 = U$), which maps $\mathcal{P}^2$ to $\mathcal{P}^1$ with the same set $\mathcal{P}$. Hence every line $\mathcal{P}^1$ in $\nu$ satisfies $\widetilde{B}_h \subseteq \mathcal{P}$ for some $h \in [\tilde{g}]$.
- *Superscript $a = 0$:* Since $\nu$ is a refutation, it derives some line $\mathcal{P}^0$, necessarily via the resolution rule at $a = 1$ ($Q_1 = \exists$, $V_1 = \widetilde{X}$) from premises $\mathcal{P}_1^1, \dots, \mathcal{P}_m^1$ and a $\mathsf{Res}$ refutation $\pi_{\mathrm{top}}$ of
  $$\chi := \bigwedge_{i=1}^{m} W_i, \qquad W_i := \bigvee_{q \in \mathcal{P}_i} C_q|_{\widetilde{X}}.$$
  For each $i \in [m]$, choose $h_i \in [\tilde{g}]$ with $\widetilde{B}_{h_i} \subseteq \mathcal{P}_i$. Since $C_r|_{\widetilde{X}} = \widetilde{A}_r$ for $r \in [\tilde{k}]$ and $C_{\tilde{k}+h}|_{\widetilde{X}} = (\bot)$, we have $W_i \supseteq \bigvee_{r \in \widetilde{B}_{h_i}} \widetilde{A}_r = \widetilde{D}_{h_i}$.

By Lemma 1.1(2) (Subsumption), $\pi_{\mathrm{top}}$ yields a $\mathsf{Res}$ refutation of $\mathcal{F}_{\mathrm{no}\text{-}B}(\widetilde{\mathcal{A}}, \widetilde{\mathcal{B}})$ of size at most $|\pi_{\mathrm{top}}| \le |\nu|$. Furthermore, if $(\widetilde{\mathcal{A}}, \widetilde{\mathcal{B}})$ comes from Theorem 1 applied to $(\mathcal{A}, \mathcal{B})$, then by Theorem 1(2) every clause of $\chi|_{\sigma_S}$ contains some $D_h \in \mathcal{F}_{\mathrm{no}\text{-}B}(\mathcal{A}, \mathcal{B})$ as a subclause; applying Lemma 1.1(1) (with $\sigma_S$) followed by Lemma 1.1(2) gives a $\mathsf{Res}$ refutation of $\mathcal{F}_{\mathrm{no}\text{-}B}(\mathcal{A}, \mathcal{B})$ of size at most $|\pi_{\mathrm{top}}| \le |\nu|$. $\square$

---

## Section 4: Instantiation with $GOP^{\oplus 2}(G_n)$ and Proof of the Main Theorem

We now instantiate Theorems 1 and 2 with the $2$-parity graph ordering principle $GOP^{\oplus 2}(G_n)$ of Segerlind, Buss, and Impagliazzo (2004, *SIAM J. Comput.* 33(5):1171–1200, Definitions 8.1 and 9.1). To make the proof completely self-contained—and to resolve a minor technical oversight in SBI04's proof of Theorem 9.9 (where $G(n, p)$ with $p = 15\ln 6 / n$ does not actually achieve constant maximum degree or connectedness with positive probability)—we prove all four ingredients (Lemmas A–D) explicitly.

### Lemma A: Connected $(1/6)$-Neighborly Graphs of Bounded Degree

Recall (SBI04, Definition 8.16): an undirected graph $G = (V, E)$ on $n$ vertices is *$\epsilon$-neighborly* if for every pair of disjoint vertex sets $A, B \subseteq V$ with $|A|, |B| \ge \epsilon n$, there is at least one edge $\{u, v\} \in E$ with $u \in A$ and $v \in B$.

> **Lemma A.** For every integer $n \ge 6$, there exists a simple undirected graph $G_n = (V_n, E_n)$ on $n$ vertices such that:
> 1. $G_n$ is connected and every vertex $u \in V_n$ has degree $2 \le |N(u)| \le 86$;
> 2. $G_n$ is $(1/6)$-neighborly.

*Proof.* Set $V_n := \{1, \dots, n\}$. Start with the spanning cycle $C_n$ on $V_n$ (edges $\{i, (i \bmod n) + 1\}$ for $i \in [n]$), which deterministically guarantees connectedness and $|N(u)| \ge 2$ for every $u \in V_n$ (as $n \ge 6$). Sample $t := 42$ independent uniformly random permutations $\pi_1, \dots, \pi_{42} \in S_n$ and form $G_n$ by adding all undirected edges $\{v, \pi_r(v)\}$ with $\pi_r(v) \neq v$ (suppressing parallel edges). Every vertex $v$ gains at most $2$ neighbors from each $\pi_r$ (namely $\pi_r(v)$ and $\pi_r^{-1}(v)$), so deterministically $\Delta(G_n) \le 2 + 2 \cdot 42 = 86$.

To check $(1/6)$-neighborliness, it suffices to consider disjoint subsets $A, B \subseteq V_n$ of exact size $s := \lceil n/6 \rceil$. Note that for all $n \ge 6$, $2s \le 2(n/6 + 5/6) = n/3 + 5/3 < n$, so disjoint $s$-element subsets exist and $\binom{n-s}{s} \ge 1$. For any fixed disjoint $A, B$ with $|A| = |B| = s$ and a single uniform permutation $\pi \in S_n$, $\pi(A)$ is a uniformly random $s$-element subset of $V_n$, so
$$\Pr\bigl[\pi(A) \cap B = \emptyset\bigr] = \frac{\binom{n-s}{s}}{\binom{n}{s}} = \prod_{j=0}^{s-1} \frac{n - s - j}{n - j} = \prod_{j=0}^{s-1} \left(1 - \frac{s}{n - j}\right) \le \left(1 - \frac{s}{n}\right)^s \le \left(\frac{5}{6}\right)^{n/6}.$$
Whenever $\pi_r(v) \in B$ for some $v \in A$, disjointness $A \cap B = \emptyset$ ensures $\pi_r(v) \neq v$, creating an edge between $A$ and $B$ in $G_n$. By independence of $\pi_1, \dots, \pi_{42}$, the probability that $G_n$ has no edge between $A$ and $B$ is at most $(5/6)^{42 \cdot n/6} = (5/6)^{7n}$. The number of ordered pairs of disjoint subsets $(A, B)$ of $V_n$ is at most $3^n$ (each vertex lies in $A$, $B$, or neither). By a union bound,
$$\Pr\bigl[G_n \text{ is not } (1/6)\text{-neighborly}\bigr] \;\le\; 3^n \left(\frac{5}{6}\right)^{7n} \;=\; \left(\frac{3 \cdot 5^7}{6^7}\right)^n \;=\; \left(\frac{234{,}375}{279{,}936}\right)^n \;<\; 1.$$
Hence at least one outcome $G_n$ satisfies both (1) and (2). $\square$

### Lemma B: Resolution Width Lower Bound for $GOP(G)$

Following SBI04 Definition 8.1, for an undirected graph $G = (V, E)$ on $n$ vertices, $GOP(G)$ has propositional variables $X_{u,v}$ for all ordered pairs $(u, v) \in V^2$ with $u \neq v$, and clauses:
1. *Antisymmetry* ($u < v$): $\bar{X}_{u,v} \vee \bar{X}_{v,u}$;
2. *Transitivity* (pairwise distinct $u, v, w \in V$): $\bar{X}_{u,v} \vee \bar{X}_{v,w} \vee X_{u,w}$;
3. *No local minimum* ($u \in V$): $C_u := \bigvee_{v \in N(u)} X_{v,u}$.

A *sign-flipping* $\tau$ of $GOP(G)$ replaces each $X_{u,v}$ by either $X_{u,v}$ or $\bar{X}_{u,v}$ (consistently across all clauses).

> **Lemma B (after SBI04, Lemma 8.17).** If $G$ is a connected $(1/6)$-neighborly graph on $n \ge 6$ vertices and $\tau$ is any sign-flipping, then $w_{\mathsf{Res}}(\tau(GOP(G))) \ge n/12$.

*Proof.* Since $\tau$ induces a width-preserving literal bijection on $\mathsf{Res}$ refutations, it suffices to bound $w_{\mathsf{Res}}(GOP(G))$. Call an assignment $\alpha$ to $\{X_{u,v}\}_{u \neq v}$ a *critical truth assignment (cta)* if it is induced by a strict total order $\prec_\alpha$ on $V$ via $\alpha(X_{u,v}) = 1 \iff u \prec_\alpha v$. Every cta satisfies all antisymmetry and transitivity clauses. For $I \subseteq V$, set $C_I := \bigwedge_{v \in I} C_v$. For any clause $C$, define its measure
$$\mu(C) := \min \bigl\{ |I| : I \subseteq V,\; \forall \text{ cta } \alpha,\; (\alpha \models C_I \implies \alpha \models C) \bigr\}.$$
This is well-defined with $0 \le \mu(C) \le n$ because every total order has a minimum element $v_0$, which falsifies $C_{v_0}$, so no cta satisfies $C_V$.
- Every antisymmetry or transitivity axiom has $\mu = 0$ ($I = \emptyset$), and every $C_u$ has $\mu(C_u) \le 1$ ($I = \{u\}$).
- $\mu(\bot) = n$: for any $I \subsetneq V$, pick $v_0 \in V \setminus I$ and let $\prec_\alpha$ be a breadth-first (or depth-first) traversal order of the connected graph $G$ starting at $v_0$. Every $v \neq v_0$ has its tree-parent $p(v) \in N(v)$ preceding it ($p(v) \prec_\alpha v$), so $\alpha(X_{p(v), v}) = 1$ and $\alpha \models C_v$. Thus $\alpha \models C_I$ while $\alpha \not\models (\bot)$.
- *Subadditivity:* If $C = (A \setminus \{x\}) \cup (B \setminus \{\bar{x}\})$ is resolved from $A$ and $B$ with witnesses $I_1, I_2$, then every cta $\alpha \models C_{I_1 \cup I_2}$ satisfies $A$ and $B$, hence $C$; thus $\mu(C) \le |I_1 \cup I_2| \le \mu(A) + \mu(B)$.

Let $\pi$ be any $\mathsf{Res}$ refutation of $GOP(G)$. Since $\mu(\bot) = n > 2n/3$ and every axiom has $\mu \le 1 < 2n/3$ (as $n \ge 6$), walking backward from $(\bot)$ to whichever parent has larger $\mu$ reaches a first clause $C \in \pi$ with $\mu(C) \le 2n/3$. Its child $C'$ has $\mu(C') > 2n/3$, and by subadditivity $\mu(C') \le 2\mu(C)$, so $n/3 < \mu(C) \le 2n/3$.

Suppose for contradiction that $|C| < n/12$. Let $I \subseteq V$ achieve $|I| = \mu(C)$, set $J := V \setminus I$ ($|I| > n/3$, $|J| \ge n/3$), and let $S \subseteq V$ be the set of vertices appearing in variable indices of $C$. Each literal mentions $2$ vertices, so $|S| \le 2|C| < n/6$. Hence $|I \setminus S| > n/6$ and $|J \setminus S| > n/6$. By $(1/6)$-neighborliness of $G$, there is an edge $\{u, v\} \in E$ with $u \in I \setminus S$ and $v \in J \setminus S$. By minimality of $I$, there is a cta $\alpha$ with $\alpha \models C_{I \setminus \{u\}}$ and $\alpha \not\models C$. Let $\beta$ be the cta obtained from $\prec_\alpha$ by moving $v$ to the very first position (preserving the relative order of $V \setminus \{v\}$). Then:
1. For every $w \in I \setminus \{u\}$: $w \neq v$ (since $v \notin I$), and the neighbor $z \in N(w)$ witnessing $z \prec_\alpha w$ still satisfies $z \prec_\beta w$ (whether $z = v$ or $z \neq v$), so $\beta \models C_w$.
2. For $u$: since $v \in N(u)$ is first in $\prec_\beta$, $v \prec_\beta u$, so $\beta(X_{v, u}) = 1$ and $\beta \models C_u$.
3. Since $v \notin S$, no variable of $C$ mentions $v$, and $\prec_\beta$ agrees with $\prec_\alpha$ on all pairs in $V \setminus \{v\}$, so $\beta \not\models C$.
Thus $\beta \models C_I$ and $\beta \not\models C$, contradicting the definition of $I$. Therefore $|C| \ge n/12$. $\square$

### Lemma C: Exponential $\mathsf{Res}$ Size Lower Bound for $GOP^{\oplus 2}(G_n)$

Following SBI04 Definition 9.1, for each ordered pair $(u, v) \in V^2$ with $u \neq v$, introduce two variables $X^1_{u,v}, X^2_{u,v}$ and define the four width-$2$ parity clauses:
$$A^{(00)}_{u,v} := (X^1_{u,v} \vee X^2_{u,v}), \quad A^{(11)}_{u,v} := (\bar{X}^1_{u,v} \vee \bar{X}^2_{u,v}), \quad A^{(01)}_{u,v} := (X^1_{u,v} \vee \bar{X}^2_{u,v}), \quad A^{(10)}_{u,v} := (\bar{X}^1_{u,v} \vee X^2_{u,v}),$$
so that $\mathrm{Odd}(X^1_{u,v}, X^2_{u,v}) \equiv A^{(00)}_{u,v} \wedge A^{(11)}_{u,v}$ and $\mathrm{Even}(X^1_{u,v}, X^2_{u,v}) \equiv A^{(01)}_{u,v} \wedge A^{(10)}_{u,v}$. Substituting $X_{u,v} \leftarrow \mathrm{Odd}(X^1_{u,v}, X^2_{u,v})$ and $\bar{X}_{u,v} \leftarrow \mathrm{Even}(X^1_{u,v}, X^2_{u,v})$ into $GOP(G)$ and distributing into CNF yields the $2$-parity graph ordering principle $GOP^{\oplus 2}(G)$ over $N_X := 2n(n-1)$ variables, with clauses:
1. *Antisymmetry* ($u < v$, $a, b \in \{01, 10\}$): $S^{(a,b)}_{u,v} := A^{(a)}_{u,v} \vee A^{(b)}_{v,u}$ ($4\binom{n}{2}$ clauses, width $4$);
2. *Transitivity* (pairwise distinct $u, v, w$, $a, b \in \{01, 10\}$, $c \in \{00, 11\}$): $T^{(a,b,c)}_{u,v,w} := A^{(a)}_{u,v} \vee A^{(b)}_{v,w} \vee A^{(c)}_{u,w}$ ($8n(n-1)(n-2)$ clauses, width $6$);
3. *No local minimum* ($u \in V$, $f : N(u) \to \{00, 11\}$): $M_{u, f} := \bigvee_{v \in N(u)} A^{(f(v))}_{v, u}$ ($\sum_{u \in V} 2^{|N(u)|}$ clauses, width $2|N(u)|$).

> **Lemma C (after SBI04, Theorem 9.9 for $k = 1$).** If $G$ is a connected $(1/6)$-neighborly graph on $n \ge 6$ vertices, then every $\mathsf{Res}$ refutation of $GOP^{\oplus 2}(G)$ has size at least $(4/3)^{n/24}$.

*Proof.* Let $\pi$ be any $\mathsf{Res}$ refutation of $GOP^{\oplus 2}(G)$ of size $L = |\pi|$. Sample a random partial assignment $\rho$ to the $2n(n-1)$ variables as follows: independently for each ordered pair $(u, v)$ ($u \neq v$), choose $i_{u,v} \in \{1, 2\}$ and $c_{u,v} \in \{0, 1\}$ uniformly at random, and set $X^{3 - i_{u,v}}_{u,v} := c_{u,v}$ (leaving $X^{i_{u,v}}_{u,v}$ unassigned).

First, observe that for **every** $\rho$ in the support, $GOP^{\oplus 2}(G)|_\rho$ is identical (up to renaming the surviving variable $X^{i_{u,v}}_{u,v}$ to $X_{u,v}$) to a sign-flipping $\tau_\rho(GOP(G))$. Indeed, on each pair $(u, v)$:
- if $c_{u,v} = 0$, one of $\{A^{(00)}_{u,v}, A^{(11)}_{u,v}\}$ is satisfied and the other restricts to $(X^{i_{u,v}}_{u,v})$, while one of $\{A^{(01)}_{u,v}, A^{(10)}_{u,v}\}$ is satisfied and the other restricts to $(\bar{X}^{i_{u,v}}_{u,v})$;
- if $c_{u,v} = 1$, the surviving literals swap signs: $\mathrm{Odd}$ yields $(\bar{X}^{i_{u,v}}_{u,v})$ and $\mathrm{Even}$ yields $(X^{i_{u,v}}_{u,v})$.
Because a disjunction $\bigvee_j F_j$ distributed into CNF restricts under $\rho$ to the CNF of $\bigvee_j (F_j|_\rho)$, every distributed clause group of $GOP^{\oplus 2}(G)$ restricts to the single corresponding clause of $\tau_\rho(GOP(G))$.

Second, consider any non-tautological clause $C \in \pi$ of width $|C| \ge w_0 := \lceil n/12 \rceil$. Since each ordered pair $(u, v)$ has only $2$ variables, $C$ mentions at least $m := \lceil |C|/2 \rceil \ge \lceil w_0 / 2 \rceil \ge n/24$ distinct ordered pairs $(u_1, v_1), \dots, (u_m, v_m)$. Picking one literal $\ell_j \in C$ from each pair $(u_j, v_j)$, we have $\Pr_\rho[\rho \models \ell_j] = \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$ (the variable of $\ell_j$ is chosen to be fixed with probability $1/2$, and receives the satisfying bit with probability $1/2$), independently across $j = 1, \dots, m$. Therefore
$$\Pr_\rho\bigl[C|_\rho \neq 1\bigr] \;\le\; \left(\frac{3}{4}\right)^m \;\le\; \left(\frac{3}{4}\right)^{n/24}.$$

Suppose for contradiction that $L < (4/3)^{n/24}$. By a union bound over all at most $L$ clauses of $\pi$ having width $\ge w_0$, the probability that at least one such clause survives $\rho$ is strictly less than $L \cdot (3/4)^{n/24} < 1$. Hence there exists $\rho$ in the support such that $C|_\rho = 1$ for every $C \in \pi$ with $|C| \ge w_0$. By Lemma 1.1(1), $\pi$ restricts to a $\mathsf{Res}$ refutation $\pi'$ of $GOP^{\oplus 2}(G)|_\rho \cong \tau_\rho(GOP(G))$ of width $w(\pi') < w_0 = \lceil n/12 \rceil$, i.e., $w(\pi') < n/12$, contradicting Lemma B. Thus $L \ge (4/3)^{n/24}$. $\square$

### Lemma D: Disjoint-Block Level-1 Decomposition and $O(n^3)$ $\mathsf{Res}$ Refutation $\rho$ of $\mathcal{F}_B$

> **Lemma D.** Let $G = (V, E)$ be any undirected graph on $n \ge 3$ vertices with minimum degree $\delta(G) \ge 2$ and maximum degree $\Delta := \Delta(G)$. Define $\mathcal{A}(G)$ to consist of:
> - all $2n(n-1)$ Even clauses $A^{(a)}_{u,v}$ ($u \neq v$, $a \in \{01, 10\}$),
> - all $2n(n-1)$ Odd clauses $A^{(c)}_{u,v}$ ($u \neq v$, $c \in \{00, 11\}$),
> - all $\sum_{u \in V} 2^{|N(u)|}$ no-local-minimum clauses $M_{u, f}$ ($u \in V$, $f : N(u) \to \{00, 11\}$),
>
> and define $\mathcal{B}(G)$ to consist of:
> - *Antisymmetry blocks* ($|B| = 2$): $\{A^{(a)}_{u,v}, A^{(b)}_{v,u}\}$ for $u < v$, $a, b \in \{01, 10\}$;
> - *Transitivity blocks* ($|B| = 3$): $\{A^{(a)}_{u,v}, A^{(b)}_{v,w}, A^{(c)}_{u,w}\}$ for pairwise distinct $u, v, w$, $a, b \in \{01, 10\}$, $c \in \{00, 11\}$;
> - *No-local-minimum blocks* ($|B| = 1$): $\{M_{u, f}\}$ for $u \in V$, $f : N(u) \to \{00, 11\}$.
>
> Then $(\mathcal{A}(G), \mathcal{B}(G))$ is a disjoint-block Level-1 pair with $\mathcal{F}_{\mathrm{no}\text{-}B}(\mathcal{A}(G), \mathcal{B}(G)) = GOP^{\oplus 2}(G)$, $k = 4n(n-1) + \sum_{u \in V} 2^{|N(u)|}$, $g = 4\binom{n}{2} + 8n(n-1)(n-2) + \sum_{u \in V} 2^{|N(u)|}$, and $\mathcal{F}_B(\mathcal{A}(G), \mathcal{B}(G))$ has a $\mathsf{Res}$ refutation $\rho$ of size
> $$|\rho| \;=\; O\bigl(n^3 + n \cdot 2^\Delta\bigr).$$

*Proof.*
First verify the four Level-1 conditions:
1. Every $A^{(s)}_{u,v}$ has width $2$, while every $M_{u, f}$ has width $2|N(u)| \ge 4$ (as $\delta(G) \ge 2$). Distinct $(u, f) \neq (u', f')$ yield distinct clauses (different target $u$ uses disjoint variable sets $\{X_{*, u}\}$; same $u$ with $f \neq f'$ differs on some neighbor $v \in N(u)$). All clauses of $\mathcal{A}(G)$ are pairwise distinct, non-empty, and non-tautological, and $g \ge 2$.
2. $\mathcal{B}(G)$ is a strict antichain: singleton blocks $\{M_{u,f}\}$ use clause indices that never appear in antisymmetry or transitivity blocks; antisymmetry blocks contain two Even clauses on opposite pairs $(u, v)$ and $(v, u)$; transitivity blocks contain two Even clauses on $(u, v), (v, w)$ with $u \neq w$ plus one Odd clause on $(u, w)$, so no antisymmetry block is contained in any transitivity block.
3. Within every block $B_h \in \mathcal{B}(G)$, the constituent clauses lie on distinct ordered vertex pairs (or $|B_h| = 1$), so they are pairwise variable-disjoint.
4. Clearly $\mathcal{F}_{\mathrm{no}\text{-}B}(\mathcal{A}(G), \mathcal{B}(G)) = GOP^{\oplus 2}(G)$, which is unsatisfiable (its refutation below also shows $\mathcal{F}_B$, hence $\mathcal{F}_{\mathrm{no}\text{-}B}$, is unsatisfiable).

Now construct the explicit $\mathsf{Res}$ refutation $\rho$ of $\mathcal{F}_B(\mathcal{A}(G), \mathcal{B}(G))$ (zero weakening, zero tautologies). Denote the $B$-variables of $A^{(s)}_{u,v}$ and $M_{u,f}$ by $b^{(s)}_{u,v}$ and $b_{M_{u,f}}$, and abbreviate $E_{p,q} := (b^{(01)}_{p,q} \vee b^{(10)}_{p,q})$.

- **Odd-to-Even Conversion Gadget (3 steps):** Let $(p, q)$ be an ordered pair with $p \neq q$, and let $\Gamma$ be any non-tautological clause containing neither $X^1_{p,q}, X^2_{p,q}$ nor $\bar{b}^{(01)}_{p,q}, \bar{b}^{(10)}_{p,q}$. Given $(\Gamma \vee A^{(00)}_{p,q}) = (\Gamma \vee X^1_{p,q} \vee X^2_{p,q})$ and $(\Gamma \vee A^{(11)}_{p,q}) = (\Gamma \vee \bar{X}^1_{p,q} \vee \bar{X}^2_{p,q})$:
  1. Resolve $(\Gamma \vee X^1_{p,q} \vee X^2_{p,q})$ with $(A^{(10)}_{p,q} \vee b^{(10)}_{p,q}) = (\bar{X}^1_{p,q} \vee X^2_{p,q} \vee b^{(10)}_{p,q})$ on $X^1_{p,q}$ to get $(\Gamma \vee X^2_{p,q} \vee b^{(10)}_{p,q})$.
  2. Resolve $(A^{(01)}_{p,q} \vee b^{(01)}_{p,q}) = (X^1_{p,q} \vee \bar{X}^2_{p,q} \vee b^{(01)}_{p,q})$ with $(\Gamma \vee \bar{X}^1_{p,q} \vee \bar{X}^2_{p,q})$ on $X^1_{p,q}$ to get $(\Gamma \vee \bar{X}^2_{p,q} \vee b^{(01)}_{p,q})$.
  3. Resolve these two clauses on $X^2_{p,q}$ to derive $(\Gamma \vee b^{(01)}_{p,q} \vee b^{(10)}_{p,q}) = (\Gamma \vee E_{p,q})$.

- **Step 1 (Transitivity in $E$-form, $O(n^3)$ steps):** For each triple of pairwise distinct $u, v, w \in V$ and $a, b \in \{01, 10\}$, resolve the transitivity refinement clauses $(\bar{b}^{(a)}_{u,v} \vee \bar{b}^{(b)}_{v,w} \vee \bar{b}^{(00)}_{u,w})$ and $(\bar{b}^{(a)}_{u,v} \vee \bar{b}^{(b)}_{v,w} \vee \bar{b}^{(11)}_{u,w})$ with $(A^{(00)}_{u,w} \vee b^{(00)}_{u,w})$ and $(A^{(11)}_{u,w} \vee b^{(11)}_{u,w})$ respectively, then apply the 3-step Odd-to-Even gadget on $(u, w)$ (valid since $(u, v), (v, w), (u, w)$ are pairwise distinct) to derive
  $$T'_{u,v,w; a,b} := \bigl(\bar{b}^{(a)}_{u,v} \vee \bar{b}^{(b)}_{v,w} \vee E_{u,w}\bigr) \qquad (5\text{ steps per tuple; } 20n(n-1)(n-2)\text{ steps total}).$$

- **Step 2 (No-local-minimum in $E$-form, $O(n \cdot 2^\Delta)$ steps):** Fix $u \in V$ and list $N(u) = \{v_1, \dots, v_d\}$ ($d = |N(u)| \le \Delta$). For each $f : N(u) \to \{00, 11\}$, resolve the unit refinement clause $(\bar{b}_{M_{u,f}})$ with $(M_{u,f} \vee b_{M_{u,f}})$ to obtain $M_{u,f} = \bigvee_{i=1}^d A^{(f(v_i))}_{v_i, u}$ ($2^d$ steps). Then for $j = 1, \dots, d$, for each partial map $g : \{v_{j+1}, \dots, v_d\} \to \{00, 11\}$, apply the 3-step Odd-to-Even gadget on $(v_j, u)$ to the already derived pair $\Gamma_g \vee A^{(00)}_{v_j, u}$ and $\Gamma_g \vee A^{(11)}_{v_j, u}$ (where $\Gamma_g := \bigvee_{i=1}^{j-1} E_{v_i, u} \vee \bigvee_{i=j+1}^d A^{(g(v_i))}_{v_i, u}$, disjoint from $(v_j, u)$) to derive $\Gamma_g \vee E_{v_j, u}$. After $j = d$, we obtain
  $$M'_u := \bigvee_{v \in N(u)} E_{v, u} \qquad (4 \cdot 2^d - 3 \text{ steps per } u).$$

- **Step 3 (Weakening-free vertex elimination, $O(n^3)$ steps, adapting SBI04 Lemma 8.3):** Number $V = \{1, \dots, n\}$. By induction on $\ell = 1, \dots, n$, we derive for every $j \in \{\ell, \dots, n\}$ a subclause
  $$C_{\ell, j} \;\subseteq\; \bigvee_{\substack{i \in [\ell, n] \\ i \neq j}} E_{i, j}.$$
  - *Base case ($\ell = 1$):* Set $C_{1, j} := M'_j$ for all $j \in [1, n]$.
  - *Inductive step ($\ell \to \ell + 1$, for $\ell \in [1, n-1]$):* Fix $j \in [\ell + 1, n]$. Let $P_{\ell, j} := \{b \in \{01, 10\} : b^{(b)}_{\ell, j} \in C_{\ell, j}\}$. If $P_{\ell, j} = \emptyset$, set $C_{\ell+1, j} := C_{\ell, j}$ ($0$ steps). Otherwise, for each $b \in P_{\ell, j}$, start with $D := C_{\ell, \ell} \subseteq \bigvee_{i \in [\ell+1, n]} E_{i, \ell}$:
    1. For each $i \in [\ell + 1, n] \setminus \{j\}$ and each $a \in \{01, 10\}$ such that $b^{(a)}_{i, \ell} \in D$, resolve $D$ with $T'_{i, \ell, j; a, b} = (\bar{b}^{(a)}_{i, \ell} \vee \bar{b}^{(b)}_{\ell, j} \vee E_{i, j})$ on $b^{(a)}_{i, \ell}$.
    2. For each $a \in \{01, 10\}$ such that $b^{(a)}_{j, \ell} \in D$, resolve $D$ with the antisymmetry refinement axiom $(\bar{b}^{(b)}_{\ell, j} \vee \bar{b}^{(a)}_{j, \ell})$ on $b^{(a)}_{j, \ell}$.
    In both loops, $b^{(b)}_{\ell, j}$ never occurs positively in $D$, and eliminated variables are never reintroduced, so no tautology occurs; at termination we obtain $H_{\ell, j; b} \subseteq \{\bar{b}^{(b)}_{\ell, j}\} \cup \bigvee_{i \in [\ell+1, n], i \neq j} E_{i, j}$ in at most $2(n - \ell)$ steps. If for some $b \in P_{\ell, j}$ we have $\bar{b}^{(b)}_{\ell, j} \notin H_{\ell, j; b}$, set $C_{\ell+1, j} := H_{\ell, j; b}$ directly; otherwise $\bar{b}^{(b)}_{\ell, j} \in H_{\ell, j; b}$ for every $b \in P_{\ell, j}$, and resolving $C_{\ell, j}$ sequentially with $H_{\ell, j; b}$ on $b^{(b)}_{\ell, j}$ (at most $2$ steps) yields $C_{\ell+1, j} \subseteq \bigvee_{i \in [\ell+1, n], i \neq j} E_{i, j}$.
  - *Termination ($\ell = n, j = n$):* $C_{n, n} \subseteq \bigvee_{i \in [n, n], i \neq n} E_{i, n} = (\bot)$, so $C_{n, n} = (\bot)$!

Counting axioms and steps across Steps 1–3 gives $|\rho| = O(n^3 + n \cdot 2^\Delta)$. $\square$

### Main Theorem and Corollary 1

> **Theorem 3 (Main Theorem — Exponential Separation without NP Oracles).**
> For every integer $n \ge 6$, let $G_n$ be a connected $(1/6)$-neighborly graph on $n$ vertices with $2 \le |N(u)| \le 86$ for all $u \in V_n$ (Lemma A). Apply Theorem 1 to the disjoint-block Level-1 pair $(\mathcal{A}(G_n), \mathcal{B}(G_n))$ of Lemma D to obtain the canonical pair $(\widetilde{\mathcal{A}}_n, \widetilde{\mathcal{B}}_n)$, and apply Theorem 2 to obtain the false $\Sigma_3^b$ QCNF $\Phi_n = \exists \widetilde{X}_n\,\forall U_n\,\exists T_n \cdot \varphi_n$. Then, writing $N_n := |\Phi_n|$ for the total number of literal occurrences in $\Phi_n$:
> 1. $N_n = \Theta(n^6)$ (with $|\var(\Phi_n)| = \Theta(n^6)$ variables and $K_n = \Theta(n^6)$ clauses).
> 2. $\Phi_n$ admits a **tree-like** $\mathsf{CAQE}^{\mathsf{Core}}$ refutation $\kappa_n$ of oracle size $|\kappa_n| = \Theta(n^6) = O(N_n)$, **non-oracle size** $|\kappa_n|_{\text{non-oracle}} = O(n^{12}) = O(N_n^2)$, and total bit/symbol length $\|\kappa_n\| = O(n^{18} \log n) = O(N_n^3 \log N_n) = \mathrm{poly}(N_n)$.
> 3. Every non-oracle $\mathsf{\forall Red + Res}$ refutation $\nu$ of $\Phi_n$ satisfies
>    $$|\nu| \;\ge\; \left(\frac{4}{3}\right)^{n/24} \;=\; 2^{\Omega(n)} \;=\; 2^{\Omega(N_n^{1/6})}.$$
> Consequently, non-oracle $\mathsf{\forall Red + Res}$ (equivalently $\mathsf{level\text{-}ordered\ Q\text{-}Res}$) does not simulate non-oracle $\mathsf{CAQE}^{\mathsf{Core}}$, even on $\Sigma_3^b$ QCNFs and even restricting $\mathsf{CAQE}^{\mathsf{Core}}$ to tree-like refutations (runs of the basic CAQE algorithm without failed assumptions).

*Proof.*
Since $\Delta(G_n) \le 86 = O(1)$, Lemma D gives:
- $|X_n| = 2n(n-1) = \Theta(n^2)$,
- $k_n = 4n(n-1) + \sum_{u=1}^n 2^{|N(u)|} = \Theta(n^2)$ (as $4 \le 2^{|N(u)|} \le 2^{86}$),
- $g_n = 4\binom{n}{2} + 8n(n-1)(n-2) + \sum_{u=1}^n 2^{|N(u)|} = \Theta(n^3)$,
- $|D_h| \le \max(6, 2\Delta(G_n)) \le 172 = O(1)$ for every $h \in [g_n]$,
- $|\rho_n| = O(n^3)$.

Now apply Theorem 1 to $(\mathcal{A}(G_n), \mathcal{B}(G_n))$:
- $\tilde{k}_n = k_n + \binom{g_n}{2} + \sum_{h=1}^{g_n} |D_h| = \Theta(g_n^2) = \Theta(n^6)$.
- For every block $B_h \in \mathcal{B}(G_n)$:
  - antisymmetry blocks ($|B_h| = 2$, two width-$2$ clauses) produce $(2 + 1)^2 = 9$ MCSes;
  - transitivity blocks ($|B_h| = 3$, three width-$2$ clauses) produce $(2 + 1)^3 = 27$ MCSes;
  - no-local-minimum blocks ($|B_h| = 1$, width $2|N(u)| \le 172$) produce $2|N(u)| + 1 \le 173$ MCSes.
  Thus $\tilde{g}_n = \binom{g_n}{2} + 9 \cdot 4\binom{n}{2} + 27 \cdot 8n(n-1)(n-2) + \sum_{u=1}^n 2^{|N(u)|}(2|N(u)| + 1) = \Theta(g_n^2) = \Theta(n^6)$, and every MCS $\widetilde{B} \in \widetilde{\mathcal{B}}_n$ has size $|\widetilde{B}| \le 3$.
- By Theorem 1(3), the $\mathsf{Res}$ refutation $\tilde{\rho}_n$ of $\mathcal{F}_B(\widetilde{\mathcal{A}}_n, \widetilde{\mathcal{B}}_n)$ has size
  $$|\tilde{\rho}_n| \le |\rho_n| + \tilde{k}_n + \tilde{g}_n + \binom{g_n}{2} + O(g_n^2) + O(g_n) + k_n g_n = O(n^6).$$

Now apply Theorem 2 to $(\widetilde{\mathcal{A}}_n, \widetilde{\mathcal{B}}_n)$ to obtain $\Phi_n$:
1. **Formula size:** $|\var(\Phi_n)| = (|X_n| + g_n) + \tilde{g}_n + \tilde{k}_n = \Theta(n^6)$ and $K_n = \tilde{k}_n + \tilde{g}_n = \Theta(n^6)$. For total literal occurrences $N_n$:
   - the $k_n = \Theta(n^2)$ clauses $(\widetilde{A}_r \vee t_r)$ have width $\le 172 + g_n + 1 = O(n^3)$, contributing $O(n^5)$ literals;
   - the $\binom{g_n}{2} = \Theta(n^6)$ clauses $(M_{h_1,h_2} \vee t_M)$ have width $3$, contributing $\Theta(n^6)$ literals;
   - the $\sum_{h=1}^{g_n} |D_h| = \Theta(n^3)$ clauses $(L_{h,\ell} \vee t_L)$ have width $g_n + 2 = \Theta(n^3)$, contributing $\Theta(n^6)$ literals;
   - the $\tilde{g}_n = \Theta(n^6)$ clauses $C_{\tilde{k}_n + h} = (u_h \vee \bigvee_{r \in \widetilde{B}_h} \bar{t}_r)$ have width $1 + |\widetilde{B}_h| \le 4$, contributing $\Theta(n^6)$ literals.
   Summing gives $N_n = \Theta(n^6)$.
2. **Tree-like non-oracle $\mathsf{CAQE}^{\mathsf{Core}}$ upper bound:** By Theorem 2(1), $\Phi_n$ has a tree-like $\mathsf{CAQE}^{\mathsf{Core}}$ refutation $\kappa_n$ of oracle size $|\kappa_n| = 3\tilde{g}_n = \Theta(n^6) = O(N_n)$ and non-oracle size
   $$|\kappa_n|_{\text{non-oracle}} \le 3\tilde{g}_n + |\tilde{\rho}_n| + \tilde{g}_n^2 + 2\tilde{g}_n + 7\tilde{g}_n = \Theta(n^{12}) = O(N_n^2).$$
   During the $e$-stripping stage of $\rho_{\mathrm{top}}$, each of the $\tilde{g}_n^2$ clauses has width at most $\tilde{g}_n + 3 = O(n^6)$ (contributing $O(\tilde{g}_n^3) = O(n^{18})$ literal occurrences), while every clause in $\tilde{\rho}_n$ has width at most $g_n + O(1) = O(n^3)$ (contributing $O(n^9)$ literal occurrences) and every leaf proof $\pi_h$ has $O(1)$ literals. Hence the total bit/symbol length is $\|\kappa_n\| = O(n^{18} \log n) = O(N_n^3 \log N_n) = \mathrm{poly}(N_n)$.
3. **Non-oracle $\mathsf{\forall Red + Res}$ lower bound:** By Theorem 2(2) and Lemma C, every non-oracle $\mathsf{\forall Red + Res}$ refutation $\nu$ of $\Phi_n$ satisfies
   $$|\nu| \;\ge\; \mathsf{Res}\bigl(\mathcal{F}_{\mathrm{no}\text{-}B}(\mathcal{A}(G_n), \mathcal{B}(G_n))\bigr) \;=\; \mathsf{Res}\bigl(GOP^{\oplus 2}(G_n)\bigr) \;\ge\; \left(\frac{4}{3}\right)^{n/24} \;=\; 2^{\Omega(N_n^{1/6})}. \qquad \square$$

> **Corollary 1 (Exponential Incomparability without NP Oracles).**
> On $\Sigma_3^b$ false QCNFs, non-oracle $\mathsf{CAQE}^{\mathsf{Core}}$ (even restricted to tree-like proofs) and non-oracle $\mathsf{\forall Red + Res}$ (equivalently $\mathsf{level\text{-}ordered\ Q\text{-}Res}$) are exponentially incomparable.

*Proof.* Theorem 3 gives $\Sigma_3^b$ QCNFs $\Phi_n$ with $\mathrm{poly}(|\Phi_n|)$-size tree-like non-oracle $\mathsf{CAQE}^{\mathsf{Core}}$ refutations and $2^{\Omega(|\Phi_n|^{1/6})}$ non-oracle $\mathsf{\forall Red + Res}$ lower bounds. Conversely, Theorem 34 (`Thm:SeparationCAQEfarpr`) of `arXiv:2611.19613v1` proves that the $\Sigma_3^b$ QCNFs $\mathtt{Copy}_n$ have constant-size non-oracle $\mathsf{\forall Red + Res}$ refutations (8 lines with constant-size $\mathsf{Res}$ refutations) while requiring $\mathsf{CAQE}^{\mathsf{Core}}$ refutations of size at least $2^n$. $\square$

---

## Section 5: Structural Sharpness Remarks

We record three brief structural observations showing why each feature of the construction is sharp.

1. **Contrast with Unrestricted $\mathsf{Q\text{-}Res}$ and with $(\mathsf{\forall Red + Res})^{\mathsf{NP}}$:**
   - *Unrestricted $\mathsf{Q\text{-}Res}$ (without level-ordering)* refutes $\Phi_n$ in $|\tilde{\rho}_n| + 1 = O(n^6)$ steps! Indeed, replacing each $b_r$ by $t_r$ in $\tilde{\rho}_n$ turns every axiom $(\widetilde{A}_r \vee b_r)$ into $C_r = (\widetilde{A}_r \vee t_r)$ and every refinement axiom $\bigvee_{r \in \widetilde{B}_h} \bar{b}_r$ into $C_{\tilde{k}+h} = (u_h \vee \bigvee_{r \in \widetilde{B}_h} \bar{t}_r)$. Because every pivot of $\tilde{\rho}_n$ is existential ($\in \widetilde{X}_n \cup T_n$) and every universal variable $u_h \in U_n$ occurs only positively in $\Phi_n$, mimicking $\tilde{\rho}_n$ line-by-line in $\mathsf{Q\text{-}Res}$ creates no tautologies and derives a pure positive universal clause $\bigvee_{h \in H} u_h$ in $|\tilde{\rho}_n|$ steps; a single universal reduction step then derives $(\bot)$. Thus $\Phi_n$ exploits precisely the level-ordering barrier of $\mathsf{\forall Red + Res} \equiv_p \mathsf{level\text{-}ordered\ Q\text{-}Res}$: $\mathsf{CAQE}^{\mathsf{Core}}$ can resolve on auxiliary $B$-variables interleaved with $\widetilde{X}_n$-variables inside $\rho_{\mathrm{top}}$, whereas $\mathsf{\forall Red + Res}$ must eliminate $T_n$ completely before resolving on $\widetilde{X}_n$.
   - *Oracle simulation (Theorem 16 of `arXiv:2611.19613v1`):* By Theorem 16, $(\mathsf{\forall Red + Res})^{\mathsf{NP}}$ refutes $\Phi_n$ in oracle size $\le 2|\kappa_n| + K_n = O(n^6)$ precisely because its top-level NP-oracle step hides the $2^{\Omega(n)}$-size Resolution refutation $\pi_{\mathrm{top}}$ of $\chi$.

2. **Necessity of DAG Reuse in $\rho$ (Tree-Like Collapse):**
   For *any* pair $(\mathcal{A}, \mathcal{B})$ with non-tautological $D_h$, if $\mathcal{F}_B(\mathcal{A}, \mathcal{B})$ has a **tree-like** $\mathsf{Res}$ refutation $T$, then $\mathcal{F}_{\mathrm{no}\text{-}B}(\mathcal{A}, \mathcal{B})$ has a DAG-like $\mathsf{Res}$ refutation of size at most $|T|$.
   *Proof sketch:* By induction on subtrees $T'$ of $T$, given an already-derived non-tautological clause $G_r \subseteq (\Delta_r \vee A_r)$ from $\mathcal{F}_{\mathrm{no}\text{-}B}$ (or the marker $\top$ if $\Delta_r \vee A_r$ is tautological) for each positive $b_r$ in the root clause $E \vee \bigvee_{r \in P} b_r \vee \bigvee_{r \in N} \bar{b}_r$ of $T'$, set $C^{\mathrm{target}}(T') := E \vee \bigvee_{r \in N} A_r \vee \bigvee_{r \in P} \Delta_r$. In at most $|T'|$ new DAG steps, we either note that $C^{\mathrm{target}}(T')$ is tautological (returning $\top$) or derive a non-tautological subclause of $C^{\mathrm{target}}(T')$: at an axiom $(A_r \vee b_r)$ return $G_r$; at a refinement axiom $\bigvee_{r \in B_h} \bar{b}_r$ use the axiom $D_h$; at a $b_r$-resolution between left subtree $L$ ($+b_r$) and right subtree $R$ ($\bar{b}_r$), first extract $R$'s clause (which replaces $\bar{b}_r$ by $A_r$) and pass it as $G_r$ into $L$; at an $X$-resolution on $x$ between $L$ ($+x$) and $R$ ($\bar{x}$) with non-tautological $C^{\mathrm{target}}(T')$, if $C^{\mathrm{target}}(L)$ is tautological then necessarily $\bar{x} \in C^{\mathrm{target}}(L) \setminus \{x\} \subseteq C^{\mathrm{target}}(T')$, so $C^{\mathrm{target}}(R) \subseteq C^{\mathrm{target}}(T')$ is non-tautological and $R$'s derived clause already suffices (symmetrically if $C^{\mathrm{target}}(R)$ is tautological), while if neither is tautological we resolve their derived clauses on $x$ if present. Since $T$ is a tree, $L$ and $R$ are vertex-disjoint, so every node of $T$ contributes at most $1$ step to the output DAG, and at the root $C^{\mathrm{target}}(T) = (\bot)$ is non-tautological. Thus the DAG reuse of $E_{i, j}$-clauses in Lemma D is structurally essential for any exponential separation.

3. **Bit-Length Tightness Note:**
   In Theorem 3(2), the $\tilde{g}_n^2$ $e$-stripping steps in $\rho_{\mathrm{top}}$ arise because every clause $C_{\tilde{k}+h} = (u_h \vee \bigvee_{r \in \widetilde{B}_h} \bar{t}_r)$ has empty $\widetilde{X}_n$-part, forcing $\tilde{\beta}_h(e_{h'}) = 1$ for all $h' \in [\tilde{g}_n]$. Both the line count $O(N_n^2)$ and total bit length $O(N_n^3 \log N_n)$ remain low-degree polynomials in $N_n$, whereas the $\mathsf{\forall Red + Res}$ lower bound $2^{\Omega(N_n^{1/6})}$ is exponential.

---

## Verification

The companion exact-arithmetic script [verify.py](file:///Users/kolinhuang/Documents/open-math/targets/bohm-2611.19613-caqe-farpr-oracle/verify.py) (stdlib-only, zero floats, zero `/` operators, zero `float()` calls) independently verifies:
1. **Suite 1:** Lemma A's exact integer bound $3 \cdot 5^7 = 234{,}375 < 279{,}936 = 6^7$, $2\lceil n/6\rceil \le n$ for $n \in [6, 500]$, and exhaustive $(1/6)$-neighborliness of concrete connected graphs ($K_3, K_4, K_5, K_{2,2,2,2}$, $\mathrm{Circ}(12; 1,2,3,4,5)$).
2. **Suite 2:** Exact Lemma D construction and step-by-step independent $\mathsf{Res}$ verification of $\rho \vdash (\bot)$ (zero weakening, zero tautologies) for $GOP^{\oplus 2}(G)$ on $K_2, K_3, C_4, K_4, C_5$, plus exhaustive $2^{12}$ UNSAT check and exhaustive $4^6 = 4096$ Lemma C restriction check on $GOP^{\oplus 2}(K_3)$.
3. **Suite 3:** Theorem 1 canonicalization with exhaustive $2^{|X|+g}$ brute-force MCS equality verification on a mixed-arity overlapping Level-1 instance ($|X|+g = 11$, $\tilde{g} = 43$) and on $GOP^{\oplus 2}(K_2)$ ($|X|+g = 12$, $\tilde{g} = 76$), plus exact MCS witness, antichain, $S = \mathbf{0}$ restriction equality, and full step-by-step $\tilde{\rho} \vdash (\bot)$ verification on $GOP^2(K_3)$ and $GOP^{\oplus 2}(K_3)$ ($\tilde{g} = 4020$, $|\tilde{\rho}| = 54{,}437$).
4. **Suite 4:** Standalone syntactic `Def 3 / Def 4 / Def 9 / Def 10 / Thm 11` $\mathsf{CAQE}^{\mathsf{Core}}$ verifier checking complete tree-like non-oracle refutations $\kappa$ (every slice, every canonical universal assignment, every refinement satisfaction, every leaf $\pi_h$, and every line of $\rho_{\mathrm{top}} \vdash (\bot)$) on the overlapping mixed-arity toy instance ($|B_h| \in \{1, 2, 3\}$, oracle size $129$, non-oracle size $2{,}527$) and $GOP^{\oplus 2}(K_2)$ (oracle size $228$, non-oracle size $6{,}956$), plus every existential/universal canonical slice and independently verified leaf $\pi_h$ across all $630$ slices of $GOP^2(K_3)$ and all $4{,}020$ slices of $GOP^{\oplus 2}(K_3)$.
5. **Suite 5:** Exhaustive $2^{10} = 1024$ subset verification of Theorem 2(2)'s bottom-level $T$-UNSAT hitting invariant, $S = \mathbf{0}$ subsumption check across all $4020$ MCSes of $\Phi(GOP^{\oplus 2}(K_3))$, and full step-by-step unrestricted $\mathsf{Q\text{-}Res}$ refutation verification of $\Phi(GOP^{\oplus 2}(K_3))$ ($54{,}438$ steps).
6. **Suite 6:** Concrete verification of the Tree-Like Collapse algorithm ($|T| = 19 \to 7 \le 19$ DAG steps) and exact integer crossover verification $(4/3)^{1200} > 4 \tilde{g}^2$ at $n = 28{,}800$.
