# Blind Adversarial Audit Report (`audit3-1`)

- **Target:** `targets/margulies-1311.4066-q1-gate-cogate/`
- **Primary Source Checked:** `tools/.arxiv_cache/eprint/1311.4066/tcn_jsc.tex` (Margulies & Morton, *Polynomial-time Solvable #CSP Problems via Algebraic Models and Pfaffian Circuits*, `arXiv:1311.4066v1`, Nov 2013; J. Symbolic Comput. 74:152–180, 2016), plus direct inspection of `tools/.arxiv_cache/eprint/1510.01541v2/`, `tools/.arxiv_cache/eprint/1101.0129/`, and `arXiv:0904.0471v1`
- **Inputs Inspected (Strict Blindness):** Primary-source TeX, `TARGET.md`, `PROOF.md`, `notes/check3-2-report.md` (zero author/scout scratch notes read)
- **Auditor:** `audit3-1` (Pro lane)
- **Date:** `2026-12-18` (UTC)
- **Verdict:** **PASS** (Mathematically airtight, primary-source and contragradient conventions verified verbatim, and genuinely unsettled in `1510.01541v2` and prior literature under `CHARTER.md` L15; ready for Gate 3 freshness check. Two minor non-blocking editorial notes logged in §4.)

---

## 1. Primary-Source Statement & Contragradient Convention Audit (`tcn_jsc.tex`)

1. **Verbatim statement (`tcn_jsc.tex` L2730–2732, Conclusion Open Question 1):**
   > *"1. If a given $n$-arity gate is Pfaffian, is the corresponding $n$-arity cogate also Pfaffian (under some heterogeneous change of basis), regardless whether $n$ is even or odd?"*
   Matches `TARGET.md` L15–16 verbatim.
2. **"Corresponding cogate" convention (`tcn_jsc.tex` L238–244, L1563):**
   Confirmed verbatim: replacing $|I\rangle \mapsto \langle I|$ with identical coefficients $G_I$ (e.g., `OR` as ket $|10\rangle+|01\rangle+|11\rangle$ vs. bra $\langle 10|+\langle 01|+\langle 11|$; L1563 gate $|010\rangle+|001\rangle+|110\rangle+|101\rangle+|011\rangle+|111\rangle$ vs. corresponding cogate).
3. **SubPfaffian definitions (`def_sPf`, `tcn_jsc.tex` L310–316):**
   Confirmed verbatim: $\mathrm{sPf}(\Xi) = \sum_{I \subseteq [n]} \mathrm{Pf}(\Xi|_I)|I\rangle$ and $\mathrm{sPf}^*(\Xi) = \sum_{J \subseteq [n]} \mathrm{Pf}(\Xi|_{J^c})\langle J|$, with $\mathrm{Pf}(\emptyset) = 1$ and $\mathrm{Pf}(\Xi|_S) = 0$ for $|S|$ odd. Notice that for odd $n$, $\mathrm{sPf}(\Xi)$ has *even* Hamming weight support while $\mathrm{sPf}^*(\Xi)$ has *odd* Hamming weight support.
4. **Contragradient change-of-basis convention (`tcn_jsc.tex` L347, L362–381, `def_pfaff_gcg` L409–420, `thm_pfaffian_gates_cob` L756, L803–809, L867):**
   - On kets: $A|0\rangle = a_{00}|0\rangle + a_{10}|1\rangle$, $A|1\rangle = a_{01}|0\rangle + a_{11}|1\rangle$, so on coordinate vectors $G \mapsto A G$ (index formula $G'_{I'} = \sum_I G_I \prod_k A_k[I'_k, I_k]$, matching Eq. `eq_g_cob` L756).
   - On bras: $B^{-1}\langle 0| = \det(B)^{-1}(b_{11}\langle 0| - b_{01}\langle 1|)$, $B^{-1}\langle 1| = \det(B)^{-1}(-b_{10}\langle 0| + b_{00}\langle 1|)$. Applying this to $c_0\langle 0| + c_1\langle 1|$ gives $\det(B)^{-1}((b_{11}c_0 - b_{10}c_1)\langle 0| + (-b_{01}c_0 + b_{00}c_1)\langle 1|)$, which is literally multiplication on coordinate vectors by $(B^{-1})^T = \det(B)^{-1}\begin{pmatrix} b_{11} & -b_{10} \\ -b_{01} & b_{00} \end{pmatrix}$. Matches `PROOF.md` L19–21 and `tcn_jsc.tex` L880–883 exactly.
   - Invertibility ($A_k, B_k \in \mathrm{GL}(2,\mathbb{C})$): enforced by `tcn_jsc.tex` L347 ($\times_i \mathrm{GL}\,V_i$), L374–380 ($\det(A)^{-1}$), `def_pfaff_gcg` L417 ($A_k^{-1}$), and `eq_ainv` L804 ($\det(A_i)(\det(A_i))^{-1} - 1 = 0$).
   - Scalar $\alpha$: Theorem 1 preserves $\beta = \alpha$ identically, so the equivalence holds under both `def_pfaff_gcg` ($\alpha \in \mathbb{C}$) and `eq_eminv` ($\alpha \in \mathbb{C}^\times$).
   - Readings of "is Pfaffian" in Open Question 1: Theorem 1 answers **YES** simultaneously whether the hypothesis "gate is Pfaffian" means no change of basis ($A_k = I_2$), homogeneous ($A_1=\cdots=A_n$), or heterogeneous ($A_k \in \mathrm{GL}(2,\mathbb{C})$), and in fact preserves homogeneity and $\mathrm{SL}(2,\mathbb{C})$ (via $T$).

---

## 2. Step-by-Step Mathematical Verification (`PROOF.md`)

- **Lemma 1 (L35–40):** For every $n \ge 1$ (even or odd) and every $n\times n$ skew-symmetric $\Xi$:
  - $X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ gives $X^{\otimes n}|I\rangle = |I^c\rangle$, so $X^{\otimes n}\mathrm{sPf}(\Xi) = \sum_{J \subseteq [n]} \mathrm{Pf}(\Xi|_{J^c})|J\rangle$.
  - $T = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} \in \mathrm{SL}(2,\mathbb{C})$ gives $T|0\rangle = |1\rangle, T|1\rangle = -|0\rangle$, so $T^{\otimes n}|I\rangle = (-1)^{|I|}|I^c\rangle$. Because $\mathrm{Pf}(\Xi|_I) = 0$ for odd $|I|$, every nonzero term has $|I|$ even, hence $(-1)^{|I|} = +1$ regardless of the parity of $n$. Verified explicitly at $n = 1$ ($\mathrm{sPf}([0]) = |0\rangle \mapsto |1\rangle$) and $n = 3$ (even weight $\{0,2\} \mapsto$ odd weight $\{1,3\}$). **Airtight.**
- **Theorem 1(1) (Gate $\implies$ Cogate, L49–59):**
  - For $P \in \{X, T\}$, both satisfy $P^T = P^{-1}$. Setting $B_k := P(A_k^{-1})^T \in \mathrm{GL}(2,\mathbb{C})$ gives $(B_k^{-1})^T = (A_k^T P^{-1})^T = (P^{-1})^T A_k = P A_k$.
  - Hence the $\langle J|$-coefficient of $(B_1^{-1}\otimes\cdots\otimes B_n^{-1})C$ is $((P A_1\otimes\cdots\otimes P A_n)G)_J = (P^{\otimes n}(A_1\otimes\cdots\otimes A_n)G)_J = \alpha (P^{\otimes n}\mathrm{sPf}(\Xi))_J = \alpha\,\mathrm{Pf}(\Xi|_{J^c})$ by Lemma 1.
  - $\det B_k = (\det P)/\det(A_k) = 1/\det(A_k)$ for $P = T$, preserving $\mathrm{SL}(2,\mathbb{C})$; $A_1=\cdots=A_n \implies B_1=\cdots=B_n$, preserving homogeneity. **Airtight.**
- **Theorem 1(2) (Cogate $\implies$ Gate, L52–53, L61–63):**
  - Setting $A_k := P^{-1}(B_k^{-1})^T$ ($P \in \{X, T\}$, where $X^{-1} = X$, $T^{-1} = -T = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$) gives $P A_k = (B_k^{-1})^T$, so $P^{\otimes n}(A_1\otimes\cdots\otimes A_n)G = \sum_{I \subseteq [n]} \beta\,\mathrm{Pf}(\Theta|_{I^c})|I\rangle$.
  - Applying $(P^{-1})^{\otimes n}$: for $P = X$, $X^{\otimes n}|I\rangle = |I^c\rangle$; for $P = T$, $T^{-1}|0\rangle = -|1\rangle$ and $T^{-1}|1\rangle = |0\rangle$, so $(T^{-1})^{\otimes n}|I\rangle = (-1)^{|I^c|}|I^c\rangle$. Since $\mathrm{Pf}(\Theta|_{I^c}) \ne 0 \implies |I^c|$ is even $\implies (-1)^{|I^c|} = +1$ (for ALL $n \ge 1$, even and odd, explicitly verified at $n=1, 3$), this yields $(A_1\otimes\cdots\otimes A_n)G = \beta\,\mathrm{sPf}(\Theta)$. **Airtight** (modulo the minor parenthetical index-swap typo in L63 noted in §4).
- **Section 4 (§3.2 / `thm_bt_pair_hom` & `thm_bt_pair_het` asymmetry explanation, L69–72):**
  - Independently verified by hand: for $A = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ and $B = \begin{pmatrix} 1 & -1 \\ 1/2 & 1/2 \end{pmatrix}$, $(B^{-1})^T = \begin{pmatrix} 1/2 & -1/2 \\ 1 & 1 \end{pmatrix} = \mathrm{diag}(1/2, 1)\,XA$ and $(A^{-1})^T = \begin{pmatrix} 1/2 & 1/2 \\ 1/2 & -1/2 \end{pmatrix} = \mathrm{diag}(1, 1/2)\,XB$.
  - Independently verified that invertible diagonal matrices $\mathrm{diag}(d_0, d_1)$ preserve $\mathbb{C}^\times \cdot \mathrm{sPf}^*(\Theta)$ (pulling out $d_1$ and scaling row/column $k$ of $\Theta$ by $d_0/d_1$).
  - Explains cleanly why pinning wires $(1,2)$ to $(A,B)$ vs. $(A^{-1}, B^{-1})$ in `thm_bt_pair_het` swapped wires $1 \leftrightarrow 2$, producing $|010\rangle \leftrightarrow \langle 100|$ in `tcn_jsc.tex` L1563. **Airtight.**
- **Independent checker (`check3-2`, `notes/check3-2-report.md`):** Confirmed clean-room and target exact-arithmetic verifiers both pass with AST `(0, 0, 0)` across $n = 1..6$ (even and odd, $\mathrm{GL}_2$ and $\mathrm{SL}_2$, and Gröbner-basis check on $G_{\mathrm{asym}}$).

---

## 3. Novelty & Prior-Art Audit (`CHARTER.md` L15)

Direct inspection of the closest prior works confirms that `arXiv:1311.4066v1` Conclusion Open Question 1 has **not** been previously settled:
1. **Gesmundo–Landsberg–Morton (`arXiv:1510.01541v2`, Oct 2015, lines 359–378, Prop. 3.2 `prop:oneinvring`):**
   - Constructs $\phi: (\mathbb{C}^2)^{\otimes 4} \to ((\mathbb{C}^2)^*)^{\otimes 4}$, $v \mapsto (T^{\otimes 4} v)^T$, and $\Psi = X^{\otimes 4}: \mathcal{P}_4 \to (\mathcal{P}_4^\vee)^T$ **only for $n = 4$**, solely to prove the $\mathrm{SL}(2,\mathbb{C})^4$-invariant ring isomorphism $\mathbb{C}[\mathcal{P}_4]^{\mathrm{SL}_2^4} \cong \mathbb{C}[\mathcal{P}_4^\vee]^{\mathrm{SL}_2^4}$.
   - Their argument explicitly invokes *"both $\mathcal{P}_4$ and $(\mathcal{P}_4^\vee)^T$ lie in the subspace $V$ of vectors $\sum_{I\subseteq[4]} \alpha_I |I\rangle$ where $\alpha_I = 0$ if $|I|$ is odd"* (line 368), which holds **only for even $n$** (for odd $n$, $(\mathcal{P}_n^\vee)^T$ has odd Hamming weight). They never state or prove gate–cogate equivalence ($G \leftrightarrow G^T$) for general $n$ or odd $n$, and never address Margulies–Morton Conclusion Open Question 1 or the `thm_bt_pair_het` asymmetry.
2. **Landsberg–Morton–Norine (`arXiv:0904.0471v1`, §7 Appendix) & Morton (`arXiv:1101.0129`):** Only note spinor-space duality ($\mathcal{S}_+, \mathcal{S}_-$ dual for odd $n$, self-dual for even $n$) and contragradient pairing invariance; predated `1311.4066v1` and did not address gate–cogate equivalence under change of basis.
3. **Valiant (2008) / Cai–Lu–Xia matchgate literature:** Standard matchgate generators and recognizers share the same $\mathrm{PerfMatch}(G-Z)$ signature definition (not complementary `sPf` vs. `sPf*`), and predated `1311.4066v1`.
4. **Web/arXiv search for `1311.4066` & `10.1016/j.jsc.2015.06.008`:** Zero prior resolutions of Conclusion Open Question 1 found. (Paywalled JSC 2016 full text remains properly declared as uncovered scope in `TARGET.md` L52.)

---

## 4. Minor Non-Blocking Editorial Notes (Optional Polish Before Final Report)

1. **`PROOF.md` L63 parenthetical typo:** Writes `P^{-1}|I^c\rangle = |I\rangle` and `(T^{-1})^{\otimes n}|I^c\rangle = (-1)^{|I^c|}|I\rangle`; the map $(P^{-1})^{\otimes n}$ is actually applied to $\sum_I \beta\,\mathrm{Pf}(\Theta|_{I^c})|I\rangle$ from L62, where $(T^{-1})^{\otimes n}|I\rangle = (-1)^{|I^c|}|I^c\rangle$ (whereas $(T^{-1})^{\otimes n}|I^c\rangle = (-1)^{|I|}|I\rangle$, which has opposite sign when $n$ is odd and $|I^c|$ is even). Fix the parenthetical to `P^{-1}|I\rangle = |I^c\rangle` and `(T^{-1})^{\otimes n}|I\rangle = (-1)^{|I^c|}|I^c\rangle`.
2. **Section numbering in `tcn_jsc.tex`:** In `tcn_jsc.tex`, `\section{Introduction}` is §1, so `Constructing Pfaffian Circuits` (`thm_pfaffian_gates_cob`) is §3, `Boolean Variables` (`thm_bt_pair_hom`, `thm_bt_pair_het`) is §4, and `Conclusion` (Open Question 1) is §7 (rather than §2, §3, §6). All LaTeX labels and line numbers cited in `TARGET.md` and `PROOF.md` are exact.
3. **Related-work citation:** Worth adding a one-sentence citation in `PROOF.md` noting that Gesmundo–Landsberg–Morton (`arXiv:1510.01541v2`, Prop. 3.2) previously used $X^{\otimes 4}$ and $T^{\otimes 4}$ for $n = 4$ invariant-ring isomorphism without treating general/odd $n$ or $G \leftrightarrow G^T$.
