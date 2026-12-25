# Gate 1 Independent Check — `lutz-cs0605064-rcc8-fin-conv-non-re` (`check-1`)

**Verdict: PASS** (zero blocking defects; 3 tiny non-blocking label/docstring nits listed below)

## 1. Hygiene & Primary Source Alignment
- Present: `TARGET.md`, `PROOF.md`, `verify.py`.
- Absent: `CONTESTED.md`. Distinct from `targets/lutz-cs0605064-rcc5-non-re/` (`RCC5` open problem at `lmcs.tex:300–303, 3240–3242, 3297–3301`).
- Extracted `tools/.arxiv_cache/eprint/cs_0605064.src` to scratch (`lmcs.tex`, 4370 lines) without modifying the cache.
- Verbatim open problem (`lmcs.tex:2721–2723`), $\mathbb{R}^n_{\mathrm{conv}}$ and RCC8 definitions (`lmcs.tex:445–505`), general region structures (`lmcs.tex:543–565`), `Lemma~\ref{corrfin}` (`lmcs.tex:2669–2684`, explicitly for all $n \ge 1$), and `Theorem~\ref{trangleundec}` (`lmcs.tex:4210–4222`) match `TARGET.md` and `PROOF.md`.
- Note on `n = 1`: $\mathbb{R}^1_{\mathrm{conv}} = \mathbb{R}^1_{\mathrm{rect}}$ (already non-r.e. by Corollary at `lmcs.tex:2700+`), and the proof holds uniformly for every $n \ge 1$ (covering all $n \ge 2$ asked in `lmcs.tex:2721–2723`).

## 2. Proof Audit (`PROOF.md`)
- **Step 1 (Facts 1–4):** All sound.
  - Fact 1 (closed convex + nonempty interior $\implies$ regular closed) and Fact 2 (convexity of interior) are exact.
  - Fact 3 ($\Delta(v, U) = \{v \pm \varepsilon e_d\}$, $2n$ vertices, closed $\ell_1$-ball inside open $U$): explicit convex combination identity checked algebraically (coefficients $\ge 0$, sum to $1$, reconstruct $y$; $\mathrm{sgn}(0)$ immaterial since coefficient is $0$).
  - Fact 4 (nonempty interior & $\mathbb{I}(R) \setminus R' \ne \emptyset$ when $R \not\subseteq R'$): exact.
- **Step 2 (Lemma 1 — Compact Convex Polytope Realization):** Sound for arbitrary (including unbounded and non-polyhedral / asymptotically approaching) regions in $\mathbb{R}^n_{\mathrm{conv}}$ for all $n \ge 1$.
  - `tpp` $\cup$ `ntpp` is strictly acyclic (strict set inclusion).
  - Phase 1 seed witnesses exist for every `eq`, `ec`, `po`, `tpp`, `ntpp` pair; Phase 2 upward topological propagation places `S_i \subseteq S_j` for `tpp` and $\Delta(v, \mathbb{I}(R_j)) \subseteq S_j$ for all $v \in S_i$ for `ntpp`.
  - Checked all 8 RCC8 cases for $P_i = \mathrm{conv}(S_i) \subseteq R_i$: full-dimensionality via $\Delta(a_i, \mathbb{I}(R_i))$, `po` interior overlap via $\Delta(u_{ij}, \mathbb{I}(R_i) \cap \mathbb{I}(R_j))$, `tpp` boundary witness $b_{ij} \notin \mathbb{I}(R_j) \supseteq \mathbb{I}(P_j)$, `ntpp` via Fact 2 (convexity of $\mathbb{I}(P_j)$), and distinctness via `eq` exclusivity.
- **Step 3 (Lemma 2 — $\mathcal{L}_{\mathrm{or}}$-Definability):** Sound.
  - `Mem_K`, `Int_K`, `NonEmptyInt_K`, and all 8 `Phi_r` formulas define exact convex-hull membership, Euclidean interior, non-empty interior (hence $\in \mathbb{R}^n_{\mathrm{conv}}$ by Fact 1), and exact pairwise RCC8 relations in $\mathrm{Th}(\mathbb{R}, +, \cdot, <, 0, 1)$. Padding $S_i$ to $K = \max_i |S_i|$ preserves $\mathrm{conv}(S_i)$.
- **Step 4 ($\Pi_1^0$-Completeness & Non-r.e.):** Sound.
  - Complement (finite convex satisfiability of $\neg\varphi$) is $\Sigma_1^0$ by enumerating $(m, K, \mathfrak{R}, V, s)$ and deciding $\Psi_{\mathfrak{R}, K}$ via Tarski–Seidenberg (1951).
  - $\Pi_1^0$-hardness follows from `Theorem~\ref{trangleundec}` (many-one reduction from TM halting on empty tape) + `Lemma~\ref{corrfin}` + $\mathbb{R}^n_{\mathrm{rect}} \subseteq \mathbb{R}^n_{\mathrm{conv}} \subseteq \mathbb{R}^n_{\mathrm{reg}}$. By Post's Theorem, $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ is $\Pi_1^0$-complete and not r.e.

## 3. Clean-Room Verification & Finder `verify.py` Audit
- **Clean-room verifier** (written prior to reading finder's `verify.py`): `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_lutz_conv.py` (exact `fractions.Fraction`, zero floats). Ran `.venv/bin/python -B -W error -u ...` — exit `0`:
  - Fact 3 exact convex-combination identity for $n = 1, 2, 3, 4$ (center, interior, boundary).
  - Lemma 1 exact 2D (`6` regions: disks, unbounded hyperbola $xy \ge 1$, halfplanes; all `36/36` exact RCC8 pairs via exact Sutherland–Hodgman clipping & shoelace area).
  - 3D cross-polytope 5-region exact check (`25/25`) + degenerate collinear non-interior check.
- **Finder `verify.py` AST audit:** `lines=746`, `imports=['ast', 'from fractions', 'from typing', 'pathlib']`, `floats=[]`, `divs=[]`.
- **Finder `verify.py` execution:** `.venv/bin/python -B -W error -u targets/lutz-cs0605064-rcc8-fin-conv-non-re/verify.py` — exit `0` (`Checks 1–5 PASS`: Fact 3 81-point grid, 6 curved disks `36/36`, 5 unbounded/asymptotic `25/25`, 10-region chain `100/100`, 3D 5-region Lemma 1, `L_or` 8-relation partition sanity, AST purity).

## 4. Non-Blocking Nits
1. `TARGET.md` L32 & `PROOF.md` L150/152: `lmcs.tex:2607–2614` is the **Corollary** immediately following `Theorem~\ref{theo:undecfin}` (`lmcs.tex:2599–2603`), which explicitly lists $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$.
2. `verify.py`: docstring mentions a standalone Fact 1 & Fact 2 check (covered implicitly inside Lemma 1), and `add`/`scale`/`find_eps_inside` (L51, L55, L203) are unused helpers/stub (harmless).
3. `PROOF.md` L152 notes `lmcs.tex:2721–2723` asks for $n \ge 2$ while the theorem also covers $n = 1$ (already known via $\mathbb{R}^1_{\mathrm{conv}} = \mathbb{R}^1_{\mathrm{rect}}$).

## 5. Residuals
- Gate 2 novelty check (`@watch-1`) pending (note: `Lemma 1` + Tarski–Seidenberg is a very natural argument, so Gate 2 should check post-2006 RCC8 convex realizability papers such as Schockaert–Li 2015, Li–Wang 2022, Kontchakov–Pratt-Hartmann–Wolter–Zakharyaschev 2010, and any survey citing `cs/0605064` for prior proof of $\Sigma_1^0$-ness / non-r.e. of $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$).
