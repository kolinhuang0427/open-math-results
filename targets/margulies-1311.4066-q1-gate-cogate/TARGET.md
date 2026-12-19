---
source: Susan Margulies and Jason Morton, "Polynomial-time Solvable #CSP Problems via Algebraic Models and Pfaffian Circuits", arXiv:1311.4066v1 [math.AC / cs.CC] (Nov 16, 2013; published in J. Symbolic Comput. 74:152–180, 2016, doi:10.1016/j.jsc.2015.06.008), §2.1–2.4 (`sec_back`), §3.2 (`thm_bt_pair_het`, L1563), and §6 (`Conclusion`, Open Question 1, tcn_jsc.tex L2732)
status: reported
owner: coordinator
updated: 2026-12-18T05:11:00Z
identifiers: arXiv:1311.4066v1, 10.1016/j.jsc.2015.06.008, Pfaffian gate, Pfaffian cogate, sPf, sPf*, heterogeneous change of basis
---

# Target: Gate–Cogate Equivalence for Pfaffian Tensors Under Change of Basis (`arXiv:1311.4066v1` §6 Open Question 1)

## Verbatim Statements (`arXiv:1311.4066v1`, `tcn_jsc.tex`)

From Section 6 (`Conclusion`, Open Question 1, `tcn_jsc.tex` L2730–2732):

> "This project has indicated a wealth of questions for exploration, and we summarize a few of the more compelling questions here for future work.
> 1. If a given $n$-arity gate is Pfaffian, is the corresponding $n$-arity cogate also Pfaffian (under some heterogeneous change of basis), regardless whether $n$ is even or odd?"

From Section 2.1 (`sec_back_gcg`, `tcn_jsc.tex` L238–244):

> "$\text{OR (as a ket)} = |10\rangle + |01\rangle + |11\rangle~,\quad\text{and}\quad \text{OR (as a bra)} = \langle 10| + \langle 01| + \langle 11|~.$
> A Boolean predicate represented as a ket is a \emph{gate}, and a Boolean predicate represented as a bra is a \emph{cogate}."

From Section 2.3 (`def_sPf` & `def_pfaff_gcg`, `tcn_jsc.tex` L310–316, L374–381, L409–420) and Section 3.1 (`thm_pfaffian_gates_cob`, `tcn_jsc.tex` L804):

> "$\text{sPf}(\Xi) = \sum_{I \subseteq [n]}\text{Pf}(\Xi|_{I}) |I\rangle~, \quad\quad \text{sPf}^{*}(\Xi) = \sum_{J \subseteq [n]}\text{Pf}(\Xi|_{J^C}) \langle J|~"
> "When we apply the change of basis to the gate, we find $A |0\rangle = a_{00}|0\rangle + a_{10}|1\rangle$, and $A|1\rangle = a_{01}|0\rangle + a_{11}|1\rangle$. When we apply the change of basis to the cogate, we find $A^{-1}\langle 0| = \det(A)^{-1}\big(a_{11} \langle 0| - a_{01}\langle 1|\big)$, and $A^{-1}\langle 1| = \det(A)^{-1}\big(-a_{10} \langle 0| + a_{00}\langle 1|\big)$."
> "An arity-$n$ gate $G$ is \emph{Pfaffian after a change of basis} if there exists an $n \times n$ skew-symmetric matrix $\Xi$, an $\alpha \in \mathbb{C}$, and matrices $A_1,\ldots,A_n \in \mathbb{C}^{2 \times 2}$ such that $(A_1 \otimes \cdots \otimes A_n) G = \alpha\hspace{1pt}\text{sPf}(\Xi)~.$
> An arity-$n$ cogate $C$ is \emph{Pfaffian after a change of basis} if there exists an $n \times n$ skew-symmetric matrix $\Theta$, a $\beta \in \mathbb{C}$, and matrices $A_1,\ldots,A_n \in \mathbb{C}^{2 \times 2}$ such that $(A^{-1}_1 \otimes \cdots \otimes A^{-1}_n) C = \beta\hspace{1pt}\text{sPf}^{*}(\Theta)~.$"
> ($\det(A_i)(\det(A_i))^{-1} - 1 = 0$, Eq. `eq_ainv`, requiring $A_i \in \mathrm{GL}(2,\mathbb{C})$.)

From Section 3.2 (`tcn_jsc.tex` L1563):

> "For example, gate $|010\rangle + |001\rangle + |110\rangle + |101\rangle + |011\rangle + |111\rangle$ is Pfaffian, but the corresponding cogate is not. However, cogate $\langle 100| + \langle 001| + \langle 110| + \langle 101| + \langle 011| + \langle 111|$ is Pfaffian..."

## Resolution Summary (`PROOF.md`)

**Answer: YES (for ALL $n \ge 1$, both even and odd, and in fact in both directions $\iff$).**

1. For every $n \ge 1$ and every $n \times n$ skew-symmetric matrix $\Xi$, let $X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $T = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} \in \mathrm{SL}(2,\mathbb{C})$. Because every term $|I\rangle$ in $\mathrm{sPf}(\Xi)$ has even Hamming weight $|I|$, $(-1)^{|I|} = 1$, so both $X^{\otimes n}$ and $T^{\otimes n}$ map $|I\rangle \mapsto |I^c\rangle$ on $\mathrm{sPf}(\Xi)$, sending $\sum_I \mathrm{Pf}(\Xi|_I)|I\rangle$ to $\sum_J \mathrm{Pf}(\Xi|_{J^c})|J\rangle$ (the coordinate vector of $\mathrm{sPf}^*(\Xi)$).
2. Under `arXiv:1311.4066v1`'s contragradient convention (`tcn_jsc.tex` L374–380), applying $B_i^{-1}$ to the $i$-th bra wire acts on coordinate vectors by $(B_i^{-1})^T$. Thus for any $n$-arity gate $G = \sum_{I \subseteq [n]} G_I |I\rangle$ and its corresponding cogate $C = \sum_{I \subseteq [n]} G_I \langle I|$:
   $$(A_1 \otimes \cdots \otimes A_n) G = \alpha\,\mathrm{sPf}(\Xi) \iff (B_1^{-1} \otimes \cdots \otimes B_n^{-1}) C = \alpha\,\mathrm{sPf}^*(\Xi)$$
   with $B_i = X (A_i^{-1})^T \in \mathrm{GL}(2,\mathbb{C})$ (or $B_i = T (A_i^{-1})^T$, which even preserves $\mathrm{SL}(2,\mathbb{C})$). Moreover, if $A_1 = \cdots = A_n$ (homogeneous, or $I_2$), then $B_1 = \cdots = B_n$ is also homogeneous!
3. This also explains why `tcn_jsc.tex` L1563 (`thm_bt_pair_het`) observed an apparent asymmetry for $|010\rangle+|001\rangle+|110\rangle+|101\rangle+|011\rangle+|111\rangle$: `thm_bt_pair_het` fixed $(A,B)$ on wires $1,2$ to pair with the Boolean tree rather than $(X A^{-T}, X B^{-T}) \sim (B^{-1}, A^{-1})$, swapping wires $1$ and $2$ (verified inconsistent under $A^{-1} \otimes B^{-1} \otimes \widetilde{C}^{-1}$ via Gröbner basis with `eq_eminv`, yet satisfied under $B_1^{-1} \otimes B_2^{-1} \otimes B_3^{-1}$).

## Gate 1 Novelty Receipt (`2026-12-18T04:56:00Z`)

- **`targets/` & `RESULTS.md`:** `ls targets/ | grep -iE "margulies|1311\.4066|cogate"` -> only `margulies-1311.4066-pfaffian-swap` (which settles §4 `SWAP` and §6 Open Question 3, leaving §6 Open Question 1 unaddressed); `grep -iE "margulies|1311\.4066|cogate" RESULTS.md` -> only `margulies-1311.4066-pfaffian-swap`.
- **`tools/novelty_grep.py "1311.4066" "Margulies" "Pfaffian cogate" "n-arity cogate"`:** `0 lines across 0/143 files`.
- **`tools/isitsolved_watch.py query "1311.4066" "Margulies" "Pfaffian cogate"`:** `0` relevant hits (`1311.4066` and `Pfaffian cogate` returned 0 hits; `Margulies` returned only unrelated Margulis algebraic-group conjectures).
- **`gh search code '"sPf*" OR "Pfaffian cogate"'` & `gh search issues '"1311.4066" OR "Margulies"'`:** `0` hits.
- **Cached eprints & Web search (`google_search`, `2026-12-18T04:55Z`):** Checked `arXiv:1101.0129` (Morton 2010/2011) and `arXiv:1510.01541v2` (Gesmundo–Landsberg–Morton 2015, *Relaxing Planarity Restrictions on Pfaffian Circuits*, which only wrote $\Psi = X^{\otimes 4}: \mathcal{P}_4 \to (\mathcal{P}_4^\vee)^T$ for $n=4$ in proving $\mathrm{SL}(2,\mathbb{C})^4$-invariant ring isomorphism `prop:oneinvring` and never addressed `1311.4066` §6 Q1 or odd $n$). Queried `"10.1016/j.jsc.2015.06.008" "cogate" OR "open" OR "Conclusion"`, `"Polynomial-time solvable #CSP problems via algebraic models and Pfaffian circuits" "Regardless whether" OR "even or odd"`, `"Pfaffian gate" "corresponding" "cogate"`, `"1311.4066" "Question" OR "Questions" OR "cogate"`; `0` prior resolutions of `1311.4066` §6 Q1 found.
- **Uncovered scope:** Paywalled JSC 2016 full text (`doi:10.1016/j.jsc.2015.06.008`), paywalled conference/journal proceedings, or unpublished preprints not indexed by Google Search, GitHub, or arXiv as of `2026-12-18T04:56Z`.
