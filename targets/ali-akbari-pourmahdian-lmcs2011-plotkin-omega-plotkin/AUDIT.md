# Independent Pro Audit — `ali-akbari-pourmahdian-lmcs2011-plotkin-omega-plotkin`

**Target:** `targets/ali-akbari-pourmahdian-lmcs2011-plotkin-omega-plotkin/`
**Audited files:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` (blind audit; `notes/` was not read)
**Primary source verified:** Mahdi Ali-Akbari and Massoud Pourmahdian, *"Computational Models of Certain Hyperspaces of Quasi-metric Spaces"*, *Logical Methods in Computer Science* **7**(4:1), 2011, pp. 1–25 (`doi:10.2168/LMCS-7(4:1)2011`, `arXiv:1108.3736v2`, `lmcs:886`). Independently downloaded VoR PDF (`326,916` bytes, `25` pages, SHA-256 `976dde981781ed83377fc1327d6d43ee915a8b930ded1d22691b82c09dfb92a2`, exact match) and verified pp. 4–10 (abstract basis, round ideals, quasi-metric spaces, $T_1$, Yoneda/Smyth completeness, finite elements, formal balls $\mathbf{B}X$, $\mathbf{C}\mathbf{B}X$, $I^+$, $P_\sigma$ sobriety claim on p. 9) and pp. 21–23 (Section 5 Theorem 5.1 & Corollary 5.2; Section 6 Future Work p. 23 verbatim open question).

**Verdict:** **PASS**
**Label:** `written proof, internally audited` *(infinite ZFC counterexample proved analytically, with finite-truncation sanity checks in `verify.py`)*
**Exact verification command:** `.venv/bin/python -B -W error -u targets/ali-akbari-pourmahdian-lmcs2011-plotkin-omega-plotkin/verify.py`

---

## 1. Statement Fidelity Against Primary Source

- **Section 6 (*Future Work*, p. 23) verbatim match:** Matches `TARGET.md` and `COUNTEREXAMPLE.md` verbatim (*"In section 6, the Plotkin powerdomain and $\omega$-Plotkin domain of $\mathbf{B}X$ were compared and the situations in which both constructions are order-isomorphic were observed. Now, the question of finding an example for which these constructions are not isomorphic is imposed."*, noting the paper's internal numbering slip calling Section 5 "section 6").
- **Standing assumptions satisfied:** Meets both Theorem 5.1's hypothesis ($T_1$ quasi-metric space) and the paper's Section 3 standing assumption (bounded, $T_1$, sequentially Yoneda-complete quasi-metric space — in fact net-Yoneda-complete, discrete/Hausdorff, with every compact subset finite and $d^{-1}$-precompact).
- **Exact definitions verified:** $\mathbf{B}X$, $\sqsubseteq$, $\prec$, $\prec_{EM}$ (Def. 2.1, Def. 2.4, pp. 6–7), $\mathbf{C}\mathbf{B}X$ (Def. 2.3, p. 7), and $\mathbf{P}\mathbf{B}X = \mathrm{Idl}(\mathcal{P}_{\mathrm{fin}}\mathbf{B}X, \prec_{EM})$ (p. 4, p. 21) match the VoR PDF verbatim.

---

## 2. Line-by-Line Mathematical Audit

1. **Proposition 1 (Bounded $T_1$ quasi-metric):** Verified $d \in [0, 1]$, $d(x, y) = 0 \iff x = y$ ($T_1$), and the triangle inequality across all cases (when $d(x, y) < 1$ and $d(y, z) < 1$ with distinct $x, y, z$, both $x$ and $y$ lie in $\mathcal{P}_{\mathrm{fin}}(\mathbb{R}) \times \{4^{-k}\}$ with telescoping equality $d(x, z) = d(x, y) + d(y, z)$). Airtight.
2. **Proposition 2 (Discrete, Hausdorff, all compact sets finite and $d^{-1}$-precompact):** Verified $N_{1/2}(*) = \{*\}$ and $N_{4^{-(n+1)}}((S, 4^{-n})) = \{(S, 4^{-n})\}$. Hence $\tau_d$ is discrete and Hausdorff, every compact set is finite, and taking $F = K$ gives $d^{-1}(k, k) = 0 < \varepsilon$. Airtight.
3. **Proposition 3 (Sequential and net Yoneda-completeness):** Verified all cases for an arbitrary forward Cauchy net $(x_\alpha)_{\alpha \in A}$ (picking $\alpha_0$ for $\varepsilon = 1/4$): Case 1 eventually constant at $*$; Subcase 2a bounded $n_\alpha$ eventually constant at max $n_{\alpha_1}$; Subcase 2b unbounded $n_\alpha$ has Yoneda limit $*$ (for $y = *$, $d(x_\beta, *) = 4^{-n_\beta} < 4^{-M}$; for $y = (T, 4^{-r})$, directedness of $A$ with $\alpha_r$ ensures $\sup_{\beta \ge \alpha} d(x_\beta, y) = 1 = d(*, y)$ for all $\alpha$). Airtight.
4. **Remark 1 (Relation to Theorem 5.1 hypotheses):**
   - Non-Smyth-completeness of $x_k = (\emptyset, 4^{-k}) \to *$ ($d^*(*, x_k) \ge d(*, x_k) = 1 \not\to 0$) verified airtight.
   - Non-algebraicity: both stated facts ($*$ is not finite; $(\{a\}, 4^{-1})$ is not finite) are verified true. *(Minor non-blocking remark note: concluding non-algebraicity uses the fact that $(\{a\}, 4^{-1})$ is not finite together with Proposition 3, which forces every Cauchy sequence with Yoneda limit $(\{a\}, 4^{-1})$ to be eventually constant at $(\{a\}, 4^{-1})$; note that $*$ itself IS the Yoneda limit of the Cauchy sequence of finite elements $(\emptyset, 4^{-k})$.)*
5. **Theorem 4 (Main Theorem: $|\mathbf{C}\mathbf{B}X| \le \mathfrak{c} < 2^{\mathfrak{c}} \le |\mathbf{P}\mathbf{B}X|$ in ZFC):**
   - Step 1: $|X| = |\mathbf{B}X| = |\mathcal{P}_{\mathrm{fin}}\mathbf{B}X| = \mathfrak{c}$, so $|\mathbf{C}\mathbf{B}X| \le \mathfrak{c}^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = \mathfrak{c}$ in ZFC (zero CH/GCH). Airtight.
   - Step 2: Equivalence $(\dagger)$ $g(S, n) \prec_{EM} g(T, m) \iff S \subseteq T \land n < m$ verified in both directions ($2 \cdot 4^{-n} \le 1/2 < 1$ forces $S \subseteq T$); $\mathcal{I}_Z$ verified nonempty, lower under both $\prec_{EM}$ and $\sqsubseteq_{EM}$ (using $A \sqsubseteq_{EM} B \prec_{EM} C \implies A \prec_{EM} C$), $\prec_{EM}$-directed, and round; $\Phi(Z) = \mathcal{I}_Z$ verified to be an order-embedding $(\mathcal{P}(\mathbb{R}), \subseteq) \hookrightarrow (\mathbf{P}\mathbf{B}X, \subseteq)$ via $g(\{a\}, 1)$, yielding $|\mathbf{P}\mathbf{B}X| \ge 2^{\mathfrak{c}}$. Airtight.
   - Step 3: Cantor's theorem gives $\mathfrak{c} < 2^{\mathfrak{c}}$, so $\mathbf{P}\mathbf{B}X$ and $\mathbf{C}\mathbf{B}X$ are not equinumerous, hence not order-isomorphic. Airtight.
   - Remark 2: Verified that $\mathcal{I}_Z$ ($Z$ uncountable) admits no cofinal $\prec_{EM}$-ascending $\omega$-chain, and accurately disclaims maximality of $\mathcal{I}_{\mathbb{R}}$ (since $g(S, n) \prec_{EM} \{(*, 0)\}$).
6. **Section 4 (Bonus observation on p. 9 $I^+$ compactness & sobriety of $(\mathbf{B}X, P_\sigma)$):**
   - Verified $F_k \prec_{EM} F_{k+1}$ for all $k \ge 1$, exact computation $I^+ = \bigcap_{k > 0} \uparrow F_k = \{((\emptyset, 4^{-m}), 0) : m \ge 1\} \cup \{(*, 0)\}$, basic $P_\sigma$-open cover $\{U_m : m \ge 1\} \cup \{U_*\}$ with singleton intersections on the infinite set $I^+$ (no finite subcover), and specialization order $\sqsubseteq_{P_\sigma} = \sqsubseteq$ (since $\prec$ is approximating on $\mathbf{B}X$), so every $\uparrow F_k$ is $P_\sigma$-compact saturated and $(\mathbf{B}X, P_\sigma)$ is not sober by Hofmann–Mislove (`[AJ94]` Thm. 7.2.27). Airtight.

---

## 3. Verification Receipt

- Command: `.venv/bin/python -B -W error -u targets/ali-akbari-pourmahdian-lmcs2011-plotkin-omega-plotkin/verify.py`
- Exit code: `0` (zero-float pure-stdlib `ast`/`sys`, scaled integer arithmetic $M = 4096$, `BinOp` restricted to `Add`/`Sub`/`Mult`, `UnaryOp` restricted to `Not`)
- Raw stdout:
  ```text
  CHECK_1_PASS ast_audit binops=['Add', 'Mult', 'Sub'] unops=['Not']
  CHECK_2_PASS quasi_metric pts=33 triples=35937
  CHECK_3_PASS discrete_topology isolated=33
  CHECK_4_PASS ideals_embed dag_pairs=6400 dir_checks=10000 embed_pairs=256
  CHECK_5_PASS yoneda_non_smyth ys=16
  CHECK_6_PASS bonus_i_plus size=5
  ALL_CHECKS_PASSED
  PASS
  ```

---

## 4. Scope & Non-Claims Confirmed Accurate

- Completely resolves the Section 6 (p. 23) non-isomorphism question for $\mathbf{P}\mathbf{B}X$ vs. $\mathbf{C}\mathbf{B}X$ (under all standing assumptions of the paper), with bonus refutation of the p. 9 $P_\sigma$-sobriety / $I^+$-compactness claim.
- Explicitly disclaims the other two companion questions of Section 6 p. 23, algebraic (non-$\omega$-algebraic) counterexamples, maximality of $\mathcal{I}_{\mathbb{R}}$, and Lean 4 formalization / external peer review; accurately notes `verify.py` checks finite truncations only while the ZFC cardinality and net-completeness arguments are analytic.
