# Blind Adversarial Audit — `gregoriades-1108.0843-lightface-cont-graph`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the compiled *LMCS* VoR PDF)
- **Target:** `targets/gregoriades-1108.0843-lightface-cont-graph/`
- **Primary Source Verified:** Vassilios Gregoriades, *The Descriptive Set-Theoretic Complexity of the Set of Points of Continuity of a Multi-Valued Function*, *Logical Methods in Computer Science* **7**(4:02):1–22 (2011; published Nov. 2, 2011; note PDF p. 1 header misprints `pp. 1–42`, actual document is 22 pages), `doi:10.2168/LMCS-7(4:2)2011` / `10.2168/LMCS-7(4:02)2011`, `https://lmcs.episciences.org/887/pdf` (`CC-BY-ND 2.0` verified p. 22; SHA-256 `55b2dbe00713428958db1b13c771b815ab3e788988294bc8d28ab6ea5cb1b930` byte-for-byte identical to `arXiv:1108.0843`; extended journal version of *CCA 2010* / *EPTCS* **24**:13, no subsequent paywalled extension).
- **Verdict:** **`PASS` (clean first-pass PASS — zero blocking defects)**

---

## 1. Primary-Source Verification

1. **Verbatim open problem match (VoR Section 3, p. 21 — visually verified on page image):**
   - **Proposition 3.6 (p. 21):** Matches `TARGET.md` word-for-word.
   - **Question 2 (p. 21):**
     > *"In case we take $\Gamma$ to be the lightface $\Delta^0_n$ class for some small $n \in \omega$, it would be interesting to see whether one can construct a function $f$ which satisfies the first conclusion of the previous proposition and has the additional property that the graph of $f$ belongs to $\Gamma$."*
     Matches `TARGET.md` word-for-word.
2. **Conventions match (VoR Remark 3.5, pp. 20–21 & ref. `[5]` p. 21):**
   - Gregoriades explicitly adopts Moschovakis (*Descriptive Set Theory*, 1980, ref. `[5]`) lightface Borel classes on recursive Polish spaces ($\mathbb{R}$ with dense sequence $\mathbb{Q}$, basic open balls $N(X, s)$, semirecursive sets as recursive unions of $N(X, s)$, lightface $\Sigma^0_n, \Pi^0_n, \Delta^0_n$ for $n \ge 1$ per p. 3 and Remark 3.5 pp. 20–21), and notes $\omega$ includes $0$ (p. 2), so $1 = \frac{1}{0+1} \in \{\frac{1}{m+1} \mid m \in \omega\} \cup \{0\}$.
3. **Clean formatting check:** Zero raw `\ref{...}`, `\label{...}`, `\cite{...}`, or `.tex` filenames across `TARGET.md`, `PROOF.md`, and `verify.py`. Bare `status: candidate` preserved. (Non-blocking note for publication: record `CC-BY-ND 2.0` from VoR p. 22 and the harmless p. 1 header typo `pp. 1–42` vs. actual 22 pp.)

---

## 2. Adversarial Mathematical Audit (`PROOF.md`)

1. **Part 1 ($n = 1$ impossibility):**
   - Every total $f : \mathbb{R} \to [0, 1]$ with $\operatorname{graph}(f) \in \Delta^0_1(\mathbb{R}^2)$ has $\Pi^0_1$ (hence closed) graph in $\mathbb{R}^2$. Sequential compactness of $[0, 1]$ forces $f$ continuous everywhere on $\mathbb{R}$, so $\operatorname{Cont}(f) = \mathbb{R} \in \Delta^0_1(\mathbb{R})$.
   - Note: The same closed-graph + compactness argument works verbatim even if $\operatorname{graph}(f)$ is viewed inside $\mathbb{R} \times Y$ where $Y = \{\frac{1}{m+1} \mid m \in \omega\} \cup \{0\}$ (compact subspace of $[0, 1]$) and even under the weaker hypothesis $\operatorname{graph}(f) \in \Pi^0_1$. Airtight.
2. **Part 2 ($n \ge 2$ construction):**
   - **Hierarchy witness & relations:** $A \in \Sigma^0_n(\omega) \setminus \Pi^0_n(\omega)$ (Moschovakis 1980, 1G.1; concrete $n = 2$ witness $\mathrm{FIN}$ verified exact), $e \in A \iff \exists k \in \omega\; R(e, k)$ with $R \in \Pi^0_{n-1}(\omega^2)$, and $\neg R(e, k) \iff \exists m \in \omega\; Q(e, k, m)$ with $Q \in \Pi^0_{n-2}(\omega^3) \subseteq \Pi^0_{n-1}(\omega^3)$ (including $n = 2$ where $Q \in \Delta^0_1(\omega^3) \subseteq \Pi^0_1(\omega^3)$). Airtight.
   - **Geometry & injectivity:** Cantor pairing $\langle k, s \rangle = \frac{(k+s)(k+s+1)}{2} + s : \omega^2 \to \omega$ is bijective; $x_{e, k, s} = e + \frac{1}{\langle k, s \rangle + 2} \in (e, e + \frac{1}{2}] \cap \mathbb{Q}$ is injective ($e = \lfloor x_{e, k, s} \rfloor$ and $\langle k, s \rangle + 2 = (x_{e, k, s} - e)^{-1}$). $f = \mathbf{1}_T$ takes values in $\{0, 1\} \subseteq \{\frac{1}{m+1} \mid m \in \omega\} \cup \{0\}$. Airtight.
   - **$\Pi^0_1$ building blocks:** Both $\{(x, u) : x = q_u\} \in \Pi^0_1(\mathbb{R} \times \omega)$ (complement is a recursive union of rational open intervals $(a, b)$ separated from $q_u$) and $\{(x, q, e, k, s) : |x - x_{e, k, s}| \ge \frac{1}{q+1}\} \in \Pi^0_1(\mathbb{R} \times \omega^4)$ (complement is a uniform basic open ball) are exact. Airtight.
   - **Step 1 ($T \in \Delta^0_n(\mathbb{R})$, $\operatorname{graph}(f) \in \Delta^0_n(\mathbb{R}^2)$):**
     - $T \in \Sigma^0_n(\mathbb{R})$ via $\exists e, k, s\; (R(e, k) \land x = x_{e, k, s})$ (matrix in $\Pi^0_{n-1}$ since $n - 1 \ge 1$).
     - $\mathbb{R} \setminus X = \omega \cup \{x : \exists q \forall e, k, s\; |x - x_{e, k, s}| \ge \frac{1}{q+1}\} \in \Sigma^0_2(\mathbb{R}) \subseteq \Sigma^0_n(\mathbb{R})$: checked both directions for all $x \in \mathbb{R}$ including $x < 0$ (where $\delta_1 = -x > 0$ and $F_x = \emptyset$), $x = 0$, $x \in \omega$, and non-integers; derived set of $X$ is exactly $\omega$.
     - $\mathbb{R} \setminus T = (\mathbb{R} \setminus X) \cup \{x : \exists e, k, s, m\; (Q(e, k, m) \land x = x_{e, k, s})\} \in \Sigma^0_n(\mathbb{R})$ (injectivity of $(e, k, s) \mapsto x_{e, k, s}$ ensures exact equivalence), giving $T \in \Pi^0_n(\mathbb{R})$, hence $T \in \Delta^0_n(\mathbb{R})$.
     - $\operatorname{graph}(f) = (T \times \{1\}) \cup ((\mathbb{R} \setminus T) \times \{0\}) \in \Delta^0_n(\mathbb{R}^2)$ because $\{0\}, \{1\} \in \Pi^0_1(\mathbb{R}) \subseteq \Delta^0_n(\mathbb{R})$ for $n \ge 2$ (and likewise $\in \Delta^0_n(\mathbb{R} \times Y)$ in the subspace topology on $Y$). Airtight.
   - **Step 2 ($\operatorname{Cont}(f) = \mathbb{R} \setminus (T \cup A) \in \Pi^0_n(\mathbb{R}) \setminus \Sigma^0_n(\mathbb{R})$):**
     - All four cases ($T$, $A$, $\omega \setminus A$ incl. $e = 0$, and $\mathbb{R} \setminus (\omega \cup T)$ split into $\notin X$ and $X \setminus T$) partition $\mathbb{R}$ and establish $\operatorname{Cont}(f) = \mathbb{R} \setminus (T \cup A)$ exactly.
     - Recursive inclusion $\iota : \omega \to \mathbb{R}$ satisfies $\iota^{-1}(\operatorname{Cont}(f)) = \omega \setminus A$ (since $T \cap \omega = \emptyset$), ruling out $\operatorname{Cont}(f) \in \Sigma^0_n(\mathbb{R})$ and hence $\operatorname{Cont}(f) \in \Delta^0_n(\mathbb{R})$; meanwhile $A \in \Sigma^0_n(\mathbb{R})$ gives $\operatorname{Cont}(f) \in \Pi^0_n(\mathbb{R})$.
     - Classical boldface $G_\delta$ ($\mathbf{\Pi}^0_2$) compatibility remark is exact ($\mathbb{R} \setminus A$ open, $\mathbb{R} \setminus T$ countable intersection of co-singletons). Airtight.

---

## 3. Verification Runs

- **Target verifier:** `.venv/bin/python -B -W error -u targets/gregoriades-1108.0843-lightface-cont-graph/verify.py` -> exit `0` (verbatim stdout):
  ```
  [PASS] Cantor pairing is bijective on initial segment
  [PASS] Verified 150 points x_{e,k,s}: strict (e, e+1/2], injective, >=1/2 from e'!=e
  [PASS] Verified positive isolation distance delta2 > 0 for all sample non-integers (in and out of X)
  [PASS] Continuity mockup matches Case 2 (A -> discontinuous) and Case 3 (N\A -> continuous)
  [PASS] Quantifier-level audit passed for all n = 2..12: graph(f) in Delta^0_n, Cont(f) in Pi^0_n \ Sigma^0_n
  ALL CHECKS PASSED
  ```
- **AST audit (`verify.py`):** 216 lines, 0 `float`, 0 `complex`, 0 `ast.Div`, 0 `ast.FloorDiv`.
- **Independent zero-shared-code verifier (`/tmp/audit4_gregoriades_independent.py`):** exit `0` (`INDEPENDENT_GREGORIADES_AUDIT_PASSED`) — exact `fractions.Fraction` geometry/isolation/4-case continuity check (including negative rationals, boundary $e + \frac{1}{2}$, near-integer points, and wider grid $m < 200$) plus an independent Moschovakis-3E formula-AST rank evaluator verifying all formulas in `PROOF.md` for $n = 2..14$ and the $n = 1$ obstruction.
