# Adversarial Audit Report: `ganty-fsttcs2018.32-wcfg-parikh-undec`

**Auditor:** `audit-3` (blind Pro audit)  
**Target:** `targets/ganty-fsttcs2018.32-wcfg-parikh-undec/`  
**Primary Source Checked:** Pierre Ganty and Elena Gutiérrez, *"The Parikh Property for Weighted Context-Free Grammars"*, *38th IARCS Annual Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2018)*, *LIPIcs* Vol. **122**, Article 32, pp. 32:1–32:20, `doi:10.4230/LIPIcs.FSTTCS.2018.32` (all 20 pages of the published LIPIcs PDF downloaded from Dagstuhl DROPS and read directly).

## Verdict: `PASS`

The proof in `PROOF.md` is **completely rigorous, elementary, and self-contained**. It matches both open problems and all formal definitions of Ganty and Gutiérrez (*FSTTCS 2018*, §§2–3 & §6, pp. 32:3–32:5, 32:15) verbatim, settles both undecidability questions negatively even in the unary case over a single fixed computable (and naturally partially ordered, zero-sum-free) commutative semiring $A$, accurately states its scope (not addressing fixed classical semirings such as $(\mathbb{N}, +, \cdot, 0, 1)$), and passes both `verify.py` and an independent zero-shared-code verification suite.

---

## 1. Primary-Source Statement, Definitions & Hypotheses (`PASS`)

Verified verbatim against `/tmp/ganty_fsttcs2018.pdf` (*LIPIcs* **122**:32:1–32:20):
- **Open Problem 1 (§6, p. 32:15):** *"Note that from the theoretical point of view, our decision procedure can be applied to WCFGs over any arbitrary field. For arbitrary semirings, the decidability of the Parikh property remains open. It would be interesting to tackle the question first in the unary case."* — verbatim match.
- **Open Problem 2 (§6, p. 32:15):** *"Finally, Theorem 3 shows an equivalent characterization of the Parikh property. Namely, the Parikh property holds for a WCFG $(G,W)$ iff there exists a Parikh-equivalent nonexpansive WCFG, i.e., iff $(G,W)$ is not inherently expansive. It is known that inherent expansiveness is undecidable in the noncommutative and unweighted case [10], but the question remains unsolved in the commutative case when weights are considered."* — verbatim match.
- **Semiring & WCFG definitions (§2, pp. 32:3–32:5):**
  - Arbitrary commutative semiring $(A, +, \cdot, 0_A, 1_A)$ (no completeness/$\omega$-continuity is assumed because all CFGs are cycle-free, ensuring finite parse-tree sums; moreover, the constructed semiring $A$ is also naturally partially ordered and zero-sum-free, satisfying Section 4's partial-order assumption as well).
  - Cycle-free CFG (no derivation $X \Rightarrow^+ X$); right-regular convention ($\gamma \in \Sigma^+(\varepsilon \cup V)$) satisfied strictly by the halting witnesses in §3; general cycle-free regular/linear unary grammars (including $\varepsilon$-rules and unit rules $X_i \to X_j$) ruled out in the non-halting case by Lemma 5.
  - Theorem 3 (p. 32:5 & Appendix A pp. 32:16–32:20) holds over every commutative semiring $A$ and directly yields the equivalence between the Parikh property and non-inherent-expansiveness stated on p. 32:15.
- **Scope honesty:** `TARGET.md` explicitly notes that the result settles the verbatim open questions for arbitrary (and even a single fixed computable) commutative semirings, and does not claim to decide the Parikh property over fixed classical semirings such as $(\mathbb{N}, +, \cdot, 0, 1)$.

---

## 2. Line-by-Line Mathematical Audit (`PASS`)

- **Section 1 — Fixed computable commutative semiring $A$ (Lemmas 1–3, `PASS`):**
  - Primitive-recursive predicate $\mathrm{Halt}_{\le}(x, t)$ ($t \ge 1$) is monotone in $t$ and satisfies $x \in H \iff \exists t \ge 1,\, \mathrm{Halt}_{\le}(x, t)$ (handling step-0 halting cleanly via $t = 1$).
  - Lemma 1 (ideal closure of $\mathrm{Kill} = \mathcal{M} \setminus \mathrm{Surv}$ and $\mathbf{0} \in \mathrm{Surv}$): airtight.
  - Lemma 2 (commutative semiring axioms, non-idempotence, canonical primitive-recursive representation): associativity of $\otimes$ holds cleanly via Lemma 1(2) reducing nested sums over $\mathrm{Surv}$ to the symmetric triple sum over $\alpha + \beta + \varepsilon = \delta \in \mathrm{Surv}$; equality, $\oplus$, and $\otimes$ are total primitive-recursive operations.
  - Power formula $w_x^m = 0_A$ iff $\mathrm{Halt}_{\le}(x, m)$ (else $e^{m \mathbf{1}_x}$) for all $m \ge 1$: verified by exact induction.
  - Lemma 3 (evaluation homomorphism $\varphi_x : A \to \mathbb{N}$ for $x \notin H$): since $\alpha, \beta \ge 0$ coordinatewise, $\alpha + \beta = m\mathbf{1}_x \iff \exists j+k=m,\, \alpha = j\mathbf{1}_x \land \beta = k\mathbf{1}_x$, and all $j\mathbf{1}_x \in \mathrm{Surv}$ when $x \notin H$. Thus $\varphi_x$ is an exact semiring homomorphism with $\varphi_x(w_x) = 1$.
- **Section 2 — Lemmas 4–5 (`PASS`):**
  - Lemma 4: $z F(z)^2 - F(z) + z = 0$ in $\mathbb{Q}[[z]]$ for $F(z) = \sum_{n \ge 0} C_n z^{2n+1}$ follows immediately from the Catalan recurrence. Reducing $D F = P$ to $\gcd(P, D) = 1$ gives $z P^2 - P D + z D^2 = 0 \implies D \mid z$, ruling out $D = z$ (as $z^2 \mid zF = P$) and $D = 1$ (degree comparison $2d + 1 > \max(d, 1)$ for $d \ge 1$, and $(c^2+1)z - c = 0$ for $d = 0$). Completely airtight.
  - Lemma 5: For any cycle-free regular/linear unary WCFG over $\mathbb{N}$, $(I - Q(z))\vec{g}(z) = \vec{p}(z)$ holds in $\mathbb{Q}[[z]]^r$; acyclicity of unit rules makes $Q(0)$ strictly upper triangular after permutation conjugation, so $D(z) := \det(I - Q(z)) \in \mathbb{Q}[z]$ satisfies $D(0) = 1$, and multiplying by $\mathrm{adj}(I - Q(z))$ yields $D(z) g(z) = P(z)$ with $P \in \mathbb{Q}[z]$.
  - *(Minor non-blocking wording note: L94–96 reorders $V$ topologically to see $D(0) = 1$ and then writes "Taking the first coordinate"; because $\det(I - Q(0)) = 1$ is invariant under permutation similarity, one keeps $X_1$ in the first coordinate—or takes the start-variable coordinate after reordering. Completely harmless.)*
- **Section 3 — Reduction & Theorem 1 (`PASS`):**
  - $G_{\mathrm{cat}} = (\{X\}, \{a\}, X, \{X \to aXX,\, X \to a\})$ is cycle-free; structural induction gives $Y(\tau) = a^{2n+1}$ and $W_x(\tau) = w_x^{2n+1}$ on all $C_n$ parse trees of length $2n+1$ (and $0$ trees of even length).
  - ($\Leftarrow$) $x \in H$: $\exists T \ge 1$ with $\mathrm{Halt}_{\le}(x, T)$. For $T = 1$, $S \to a$ with weight $0_A$; for $T \ge 2$, $K = \lfloor T/2 \rfloor \ge 1$ satisfies $2n+1 < T \iff 0 \le n < K$ (both even and odd $T$), and $G_\ell$ with rules $S \to a^{2n+1}$ ($0 \le n < K$, weight $C_n \cdot w_x^{2n+1}$) is strictly cycle-free and right-regular ($\gamma \in \Sigma^+$) and Parikh-equivalent to $(G_{\mathrm{cat}}, W_x)$.
  - ($\Rightarrow$) $x \notin H$: pushing any Parikh-equivalent cycle-free regular WCFG $(G_\ell, W_\ell)$ through $\varphi_x$ commutes with finite parse-tree sums/products and yields a cycle-free regular unary WCFG over $\mathbb{N}$ with generating series $F(z)$, contradicting Lemmas 4(2) and 5.
  - Conclusion: $\Sigma^0_1$-hardness (and $\Sigma^0_1$-completeness for $\{(G_{\mathrm{cat}}, W_x)\}_{x \in \mathbb{N}}$) of the Parikh property, and $\Pi^0_1$-hardness of inherent expansiveness via Theorem 3 (p. 32:5 & p. 32:15).

---

## 3. Computational Verification Summary

1. **Target script:**
   `.venv/bin/python -B -W error -u targets/ganty-fsttcs2018.32-wcfg-parikh-undec/verify.py` -> **exit `0`**: `ALL CHECKS PASSED`.
2. **Independent zero-shared-code audit (`/tmp/independent_ganty_audit.py`):**
   `.venv/bin/python -B -W error -u /tmp/independent_ganty_audit.py` -> **exit `0`**:
   - `TARGET_VERIFY_AST_CLEAN` (zero floats, zero `complex`, zero `ast.Div`, zero `ast.FloorDiv`)
   - `SEMIRING_AND_HOM_OK pool_size=11` (all semiring axioms, zero-sum-freeness, power formula, and Lemma 3 homomorphism $\varphi_x$ verified across halting times $\{0,1,2,3,4,7,8\}$ and non-halting $\{10, 11\}$)
   - `GCAT_AND_WITNESSES_OK max_len=15 C7=429 halting_cases=7` (exact parse-tree weights up to length 15 matching halting right-regular witnesses and non-halting Catalan series, plus $K = \lfloor T/2 \rfloor$ boundary check for $T = 2..100$)
   - `LEMMA5_3VAR_NONTOPO_OK D(0)=1 deg(D)=5 deg(P)=4 matched_up_to_z^15` (exact polynomial matrix $\det$/$\mathrm{adj}$ verification of Lemma 5 on a 3-variable non-topologically-ordered cycle-free linear WCFG with unit rules and $\varepsilon$-rule).
