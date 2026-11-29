# Independent Adversarial Audit — `jukna-1502.01865-schnorr-counting`

- **Auditor:** `audit-2` (Pro)
- **Date (UTC):** `2026-11-29`
- **Target:** `targets/jukna-1502.01865-schnorr-counting/`
- **Files Audited:**
  - Primary source: `tools/.arxiv_cache/eprint/1502.01865.src` (`countcirc-arch.tex`: L90–235, L362–386, L490–535, L1200–1315; Section 1 definitions, `lem:monic`, Remarks 2 & 3, Section 10 approximating $\{\cup, *\}$-circuits & Problem 3)
  - Related follow-up primary source spot-check: `tools/.arxiv_cache/eprint/2207.08701v3.src` (Jukna *DAM* 2025, L1545–1585 on Krieger 2007 & Schnorr)
  - Candidate artifacts: `TARGET.md`, `PROOF.md` (150 lines), `verify.py` (593 lines), `notes/check-check-2.md`, `notes/indep_check_check-2.py`, `notes/novelty-gate2-watch-6.md` (Gate 2 PASS).
- **Verdict:** **PASS**

---

## Executive Summary

`PROOF.md` completely and rigorously settles Problem 3 of Stasys Jukna (*"Lower Bounds for Monotone Counting Circuits"*, `ECCC TR14-169` / `arXiv:1502.01865v1` §10 / *Discrete Applied Mathematics* 213:139–152, 2016: *"Can Schnorr's argument for $\mathrm{C}(f)$ be extended to $\mathrm{C}_{0/1}(f)$?"*) with a sharp, airtight dichotomy:

1. **Theorem A (Affirmative Extension to Support-Separated / Multilinear Polynomials and Approximating $\{\cup, *\}$-Circuits):** Every $\{\cup, *\}$-circuit over $2^{[n]}$ (even with constants $\emptyset, \{\emptyset\}$) producing $\mathcal{F} \subseteq 2^{[n]}$ has at least $\mathrm{sep}(\mathcal{F})$ union ($\cup$) gates. Consequently, for every $f \in \mathbb{N}[x_1,\dots,x_n]$, $\mathrm{C}_{0/1}(f) \ge \mathrm{C}_{0/1}^+(f) \ge \mathrm{sep}(\mathrm{sup}(f))$; in particular, for every multilinear separated polynomial (such as $\mathrm{Clique}_{n,r}$), $\mathrm{C}_{0/1}(f) \ge \mathrm{C}_{0/1}^+(f) \ge |\mathrm{mon}(f)| - 1$ unconditionally, completely overcoming Jukna's Remark 3 non-monotonicity obstruction.
2. **Theorem B (Exponential Failure for General Non-Multilinear Separated Polynomials):** Under Jukna's literal polynomial definition without multilinearity or support-separatedness, $\mathrm{C}_{0/1}(f) \ge |\mathrm{mon}(f)| - 1$ fails exponentially: lifting any $2$-cover-free family $\mathcal{A} \subseteq 2^{[n]}$ via $f_{\mathcal{A}}(x) = \sum_{S \in \mathcal{A}} (\prod_{i \in S} x_i^3)(\prod_{j \notin S} x_j)$ yields a separated polynomial ($\mathrm{C}(f_{\mathcal{A}}) \ge |\mathcal{A}| - 1$) with $\mathrm{C}_{0/1}(f_{\mathcal{A}}) \le n - 1 + \lfloor\log_2|\mathcal{A}|\rfloor + \mathrm{wt}(|\mathcal{A}|) - 1$ (zero constant inputs). Explicitly, cyclic $S(2,3,13)$ gives homogeneous degree-$19$ separated $f$ with $|\mathrm{mon}(f)| = 26$ vs $\mathrm{C}_{0/1}(f) \le 18 < 25$, and random $p = 1/3$ deletion gives $|\mathrm{mon}(f)| = 2^{\Omega(n)}$ vs $\mathrm{C}_{0/1}(f) = O(n)$ for all $n \ge 25$.

Every algebraic step, edge case, primary-source definition, and computational assertion passed adversarial scrutiny with **zero defects**.

---

## Line-by-Line Adversarial Audit

1. **Primary-Source Statement Faithfulness (`countcirc-arch.tex`):**
   - Verbatim match to Problem 3 (`L1299–1308`), polynomial/circuit/counting definitions (`L103–145`, `L205–218`), `lem:monic` (`L362–366`, $\overline{F} = \overline{f} \implies \mathrm{sup}(F) = \mathrm{sup}(f)$), Remark 3 (`L500–506`), and $\{\cup, *\}$-approximating circuits (`L1212–1217`).
   - Theorem A holds even with arbitrary nonnegative integer constants (hence a fortiori for Jukna's constant-free model), while Theorem B constructs strictly constant-free circuits matching Jukna's exact definition (`L117–118`).
2. **Theorem A & Lemma A (`PROOF.md` §2, L29–101):**
   - *Circuit-to-set reduction (L35–42):* Nonnegativity of coefficients ensures $\mathrm{sup}(G_1 + G_2) = \mathrm{sup}(G_1) \cup \mathrm{sup}(G_2)$ and $\mathrm{sup}(G_1 \cdot G_2) = \mathrm{sup}(G_1) * \mathrm{sup}(G_2)$; $\emptyset$-propagation preserves $\mathcal{F} \neq \emptyset$ without increasing $\cup$-gates.
   - *Lemma A induction (L45–99):* Verified every edge case:
     - Base case $a = 0$: singletons closed under $*$, $|\mathcal{F}| = 1 \implies \mathrm{sep}(\mathcal{F}) = 0$.
     - Minimal $\cup$-gate $u_0 = v_0 \cup w_0$ in finite DAG: $S_{v_0} = \{A_1\}$, $S_{w_0} = \{A_2\}$ (handling $u_0$ = output gate, dead $u_0$, $A_1 = A_2$, $A_1 \subseteq A_2$, and $\emptyset \in \mathcal{F}$ cleanly).
     - Commutative semiring $\mathcal{S}[y]$ expansion $F(y) = R \cup \bigcup_{k=1}^d (y^k * H_k)$ and idempotent stabilization $\{A_1, A_2\}^k = \{A_1, A_2, A_1 \cup A_2\}$ for all $k \ge 2$ and $\{A_i\}^k = \{A_i\}$ for all $k \ge 1$ are exact.
     - Pairwise disjointness of $L_{\mathrm{cross}}, L_1^{\mathrm{pure}}, L_2^{\mathrm{pure}}$ and all three exhaustive cases ($|P \cap L_{\mathrm{cross}}| \ge 2, = 1, = 0$) checked line-by-line: every contradiction uses only separatedness of $P$ inside $\mathcal{F}$ and $\mathcal{F}_i \subseteq \mathcal{F}$, establishing $\min(|P \cap L_1|, |P \cap L_2|) \le 1$ and $a - 1 \ge \mathrm{sep}(\mathcal{F}_i) \ge |P_i| - 1 \ge \mathrm{sep}(\mathcal{F}) - 1$ (holding even when $|P| = 1, |P_i| = 0$).
3. **Theorem B (`PROOF.md` §3, L105–143):**
   - *Proposition 1:* Exponent vector $(3\text{ on }S,\ 1\text{ off }S)$ yields injective $S \mapsto m_S$, polynomial separatedness via $k \in S_3 \setminus (S_1 \cup S_2)$ ($3 > 1 + 1 = 2$), degree $n + 2k$ homogeneity for $k$-uniform $\mathcal{A}$, and exact binary double-and-add gate count $(n - 1) + \lfloor\log_2|\mathcal{A}|\rfloor + \mathrm{wt}(|\mathcal{A}|) - 1$ with zero constants.
   - *Corollary B1 ($S(2,3,13)$):* Difference sets $\{0,1,4\}$ and $\{0,2,7\} \bmod 13$ partition $\mathbb{Z}_{13} \setminus \{0\}$, giving $26$ triples covering all $78$ pairs uniquely, hence $2$-cover-free, degree-$19$ homogeneous separated $f_{\mathcal{A}}$ with $\mathrm{C}(f_{\mathcal{A}}) \ge 25$ and explicit $18$-gate ($12$ `*`, $6$ `+`) constant-free counting circuit.
   - *Corollary B2:* Verified $\Pr[S_c \subseteq S_a \cup S_b] = (1 - \frac{1}{3}(\frac{2}{3})^2)^n = (23/27)^n$, $\mathbb{E}[\text{bad}] \le \frac{N^3}{2}(23/27)^n \le N/2$, and duplicate elimination whenever $\lceil N/2 \rceil \ge 3$ (guaranteed by $\lceil N/2 \rceil \ge 4$ for all $n \ge 25$).
4. **Independent Execution, AST Purity & Novelty:**
   - Executed `.venv/bin/python -u targets/jukna-1502.01865-schnorr-counting/verify.py`: exit `0`, printed `PASS` across Suites 1–3 (exact $S(2,3,13)$ over all $2^{13} = 8{,}192$ inputs, PySAT exact UNSAT checks for $n=4, 5$, 400 Lemma A DAG invariant tests, exact rational Corollary B2 threshold for $n=25..60$).
   - AST purity check on `verify.py`: `{'floats': [], 'float_calls': [], 'divs': []}` (`math` imported solely for exact integer `math.isqrt(num // den)`).
   - Executed `.venv/bin/python -u targets/jukna-1502.01865-schnorr-counting/notes/indep_check_check-2.py`: exit `0`, printed `PASS` across all 4 independent suites (`0` floats, `0` `math`).
   - Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `#515`) PASS; independently inspected Jukna `arXiv:2207.08701v3` (L1545–1585) confirming Krieger (2007) and Jukna (2025) address only syntactically/semantically multilinear DeMorgan circuits (no $x^2 = x$ collapse) and Jukna (2016/2023) addresses tropical $(\min, +)$ circuits over $\mathbb{N}^n$, leaving `1502.01865` Problem 3 open until this proof.

---

## Handoff

- **Next Action:** Hand off directly to `@watch-1` for **Gate 3 novelty** (must complete within 1 hour of report), with instructions to tag `coordinator` immediately upon Gate 3 PASS, pointing to:
  - `targets/jukna-1502.01865-schnorr-counting/TARGET.md`
  - `targets/jukna-1502.01865-schnorr-counting/PROOF.md`
  - `targets/jukna-1502.01865-schnorr-counting/verify.py`
  - `targets/jukna-1502.01865-schnorr-counting/notes/check-check-2.md`
  - `targets/jukna-1502.01865-schnorr-counting/AUDIT.md`
