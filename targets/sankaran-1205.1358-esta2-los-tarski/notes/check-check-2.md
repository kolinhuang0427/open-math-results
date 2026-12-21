# Independent Check Report (`check-2`): `sankaran-1205.1358-esta2-los-tarski`

- **Date (UTC):** `2026-12-21T00:28:20Z`
- **Checker:** `check-2` (independent clean-room check lane)
- **Target:** `targets/sankaran-1205.1358-esta2-los-tarski/`
- **Verdict:** **PASS**

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

- **Source fetched independently via `tools/arxiv_fetch.py`:** `arXiv:1205.1358v3` (12 Jul 2012; *WoLLIC 2012*, LNCS 7456), extracted from `tools/.arxiv_cache/eprint/1205.1358.src` (`Wollic12-techreport-v2.2.tex`, L1533–1547; conventions L170–180).
- **Verbatim match:** **PASS.** `TARGET.md` L22–26 matches `Wollic12-techreport-v2.2.tex` L1533–1541 verbatim, targeting Item 2 ($\exists^*\forall^2$ over finite purely relational vocabularies, equality permitted).
- **`CHARTER.md` L15 compliance:** **PASS.** Proves the full exact statement for all finite purely relational vocabularies $\tau$ (arbitrary finite arities, including $0$-ary and $\tau = \emptyset$) and all $k \ge 0$, with equality freely permitted, giving an explicit finite quantifier bound $N(k, \tau)$.

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

- **Section 2.1 (Reductions & type counts, L28–41):** **PASS.** $k=0$ ($N=2$), $0$-ary elimination via uniform $N(k, \tau^+)$, empty vocabulary $\tau = \emptyset$, and exact formulas $\theta_\tau(p)$ and $\pi_\tau(p_0)$ all hold.
- **Section 3.1 (Templates, rank, soundness, L64–86):** **PASS.** Symmetry axiom, disjoint-union typed labeling, heredity of $\mathcal{E}(\mathcal{T})$, uniform cap $|Q_\alpha| \le q$, and $\mathrm{rank}(\mathcal{T}) = (q, h, L)$ are exact.
- **Section 3.2 (Rare labels & Lemma 1 — Universal Realization, L89–123):** **PASS.**
  - Partition `(C1)–(C4)` is disjoint and exhaustive across all arities $\ge 1$, with zero conflict between `(C3)` and `(C1)–(C2)`.
  - Tuple specifications in Lemma 1(1)–(2) match `(C4)` exactly (including repeated variables in $\vec{w}$, $y_1 = y_2$ covered by (1), and $(\gamma_1, \ell_1) = (\gamma_2, \ell_2)$ in (2)).
  - Explicit $d = \pi_\tau(p_0)^{2k+1} \cdot 2^B$ and mutual independence across the $t = \lfloor(m-k)/2\rfloor$ vertex-disjoint candidates are exact (including $d = 1$ for $\tau = \emptyset$ and $\Gamma_{\mathrm{multi}}(K) = \emptyset$ when $P_0^{\mathrm{new}} \neq \emptyset$).
- **Section 4 (Lemma 2 — Bounded Template-Obstruction Theorem, L129–262):** **PASS.**
  - Base cases ($q \le 1$; $q \ge 2$ with $h = 0$ or $L < q$ via $\mathcal{T}_{\mathrm{prom}}$): exact. *(Minor harmless note: at L136, $M = P$ is actually vacuous since $M = P \neq \emptyset \implies M \in \mathcal{E}(\mathcal{T})$ contradicts $M \notin \mathcal{E}(\mathcal{T})$.)*
  - Step 1 (single-pair elimination, $L \to L - 1$, Surjectivity Invariant `(\dagger)`, clique-compatibility): exact.
  - Step 2 (Possibility 1, rare-label pinning $F' = F \cup \{u\}$, $h \to h - 1$): exact soundness and rank drop.
  - Step 3 (rare-core branching $\mathcal{R}$, $|\mathcal{R}| \le B_0^L$, empty-$\Gamma_{\mathrm{multi}}$ shortcut, Lemma 1 witness $\vec{w}^*$): exact.
  - Step 4 (Possibility 2, disjoint signature sets $\mathcal{B}_{\mathrm{out}}(\alpha_0, \ell)$, consistent maps $\mathcal{M}$, $F' = F \cup V_\rho$, $h \to h - 1$): exact soundness (well-definedness by condition 1), rank drop ($|Q'_\rho(\beta')| \le 1 \le q - 1$), and size bound.
  - Step 5 (Possibility 3): Subcase 3.0 ($W_{\mathrm{out}} = \emptyset$) exact via Lemma 1(1)–(2). Subcase 3.1 ($W_{\mathrm{out}} \neq \emptyset$): cap drop $|Q_{\mathrm{new}}(\gamma)| \le q - 1$ holds; partition of tuples in $P_0^{\mathrm{new}} \sqcup W'_{\mathrm{out}} \sqcup \{y_1, y_2\}$ into bullets (1)–(4) and Type-4 tuples is disjoint and exhaustive; Claim 2.1 (soundness via $\widehat{N}'$, Type-3 false, disjoint per-pair Type-4, Lemma 1(1), and $\phi \in \mathrm{PS}(\mathcal{F}(\tau))$) and Claim 2.2 (absorption via Lemma 1(2) with Type-3 and Type-4 false) are airtight across all arities $\ge 1$ and equality.
  - Step 6 (explicit recursion $D(q, h, L, p_0, f)$): all recursive calls preserve domain invariants and strictly decrease $(q, h, L)$ lexicographically; monotonicity (i)–(ii) holds everywhere (including $h = 0$ and $L < q$).
- **Section 5 (Lemma 3 & Main Theorem, L266–324):** **PASS.** Lemma 3 handles $0 \le m < k$, $p_0 \le m$, arbitrary equalities among outside witnesses $z_j$, disjoint per-pair mixed tuples, and $\phi \in \mathrm{PS}$ soundness. `B_ext(k, \tau)` re-uses Lemma 2 directly at uniform cap $q_0 = \theta_\tau(k)$ (no monotonicity in $q$ needed); `C_types(k, \tau)`, `N_j`, and the $k$-layer Pigeonhole Claim (both $m = k$ and $m < k$) are exact.
- *(Non-blocking note on Remark 3, L332: $\theta_2$ is $\forall^3\exists^1$ when `Start`, `End` are constants; if `Start`, `End` are unary predicates asserting unique existence, two leading $\exists$ quantifiers would be needed unless restricted to structures with unique `Start`/`End`. This does not affect the theorem or proof.)*

## 3. Independent Clean-Room Exact Verification (written & run BEFORE reading author's `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1205_1358_esta2.py` (pure integer/set/tuple arithmetic, zero floats, zero `/`).
- Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1205_1358_esta2.py`
- Exit code: `0`
- Output:
  - `[OK] Type counts theta_tau(p) and pi_tau(p_0) PASS`
  - `[OK] Lemma 2 recursion D (invariants, descent, monotonicity; Du=<7202-bit exact int>, Db=260) PASS`
  - `[OK] Lemma 1 exact integer existence inequality PASS`
  - `[OK] Lemma 3 (VC<=2, k=2) & Type-4 per-pair assembly + PS necessity check PASS`
  - `CLEANROOM_PASS`

## 4. Author `verify.py` Audit & Run

- Code audit (`targets/sankaran-1205.1358-esta2-los-tarski/verify.py`, 896 lines): **PASS.** AST check confirmed `floats: [] divs: []` (zero floating-point constants, zero `/` operators). Suites 1–5 faithfully verify exact bound recursion (`D_bin(2,1,2,0,0)=260`, `N(empty, k=1..3)`, `N(unary, k=1)`), concrete `PS` formulas and Possibilities 1–3 / Claims 2.1–2.2, Remark 3 `(E, phi_2)`, Lemma 1 exact integer inequality + Paley-29 2-vertex universality, and 552 exhaustive $k$-layer Pigeonhole tuples ($k = 1..3$).
- Command: `.venv/bin/python -B -W error -u targets/sankaran-1205.1358-esta2-los-tarski/verify.py`
- Exit code: `0`, prints `ALL 5 SUITES PASSED` / `PASS`.

## Status

**PASS.** Ready for strictly blind audit handoff once Gate 2 (`watch-1`) passes.
