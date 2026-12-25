# Gate 1 Verification Report (`check-1`): `klein-1504.02627-delay-iouniform-conj`

**Verdict:** **PASS**

## Files & Status Checked
- `TARGET.md`: present (60 lines).
- `PROOF.md`: present (136 lines).
- `verify.py`: present (348 lines).
- `CONTESTED.md`: absent.
- Local duplicates (`targets/*1504.02627*`, `INDEX.md`, `RESULTS.md`): only this directory.

## Primary-Source Verification (`tools/.arxiv_cache/eprint/1504.02627/`)
- `charac.tex` L3–19: verbatim `\approx_\stratI`, i.o.-uniform definition, `Lemma \ref{lem_uniform_iotrack}`, and `Conjecture \ref{conj}` (*"If Player `I` wins `\Gamma(\mathrm{skip}(L))`, then she has an i.o.-uniform winning strategy for `\Gamma(\mathrm{skip}(L))`."*). Matches `TARGET.md` and `PROOF.md` verbatim.
- `results_skip.tex` L39–51: Player `I` moves first (`x' = \square^{n_0-1} x(0) \cdots \square^{n_{i-1}-1} x(i-1)` and `\stratI'(x'), \stratI'(x'\square), \dots`); `Theorem \ref{thm_universal_I}` and open question on `i.o.t.` match `TARGET.md` verbatim.
- `stratI.tex` L5–11: definitions of `o.t.`, `l.c.`, `i.o.t.`, and `h.t.` strategies (including the minor swapped argument-order typo on L9 already noted in `PROOF.md` L127).
- `decidability.tex` L5–44: `Theorem \ref{thm_dec_parity}` item `(1)` (`thm_dec_parity_I`: `\exptime`-complete) and `Theorem \ref{thm_dec_detpd}` item `(1)` (`thm_dec_detpd_I`: undecidable) match Corollary 2 verbatim.
- `conc.tex` L1 & L5: verbatim open questions match `TARGET.md`; `TARGET.md` honestly excludes `o.t.`/`l.c.` decidability, Player `O` `i.t.`, and finite representability.

## Proof Audit Line-by-Line
- **Theorem 1 (Conjecture `\ref{conj}` for arbitrary `L`, no Borel/regularity/Choice assumption):**
  - `S(u, v) = \{y \in (\Sigma_O^\square)^{|u|} : h(y) = v \land \forall k < |u|,\, \tau(y[0..k-1]) = u(k)\}` is finite; `y \mapsto P(y)` is injective on `S(u, v)` (since `(n, h(y), P(y))` uniquely determines `y`); `\le_{\mathrm{lex}}` is a total order on `\mathbb{N}^{|v|}`, so `y^*(u, v)` is uniquely defined whenever `S(u, v) \neq \emptyset`. Exact.
  - **Claim 1 (`\sigma` is i.o.-uniform):** `x_0 \approx_\sigma x_1 \implies (u_{x_0}, v_{x_0}) = (u_{x_1}, v_{x_1}) \implies \sigma(x_0) = \sigma(x_1)`. Exact.
  - **Claim 2 (non-emptiness & one-step persistence):** induction on `|x|`; `x = \varepsilon` has `\varepsilon \in S(\varepsilon, \varepsilon)`; for `y^* = y^*(u_x, v_x)` and `c \in \Sigma_O^\square`, `y^* \cdot c` preserves `h(y^* \cdot c) = v_{xc}` and matches `\tau` at all `0 \le k < n` and at `k = n` (`\tau(y^*) = \sigma(x) = u_{xc}(n)`). Exact.
  - **Claim 3 (`\sigma` wins `\Gamma(\mathrm{skip}(L))`):**
    - Finite `h(\beta')` wins immediately.
    - Infinite `\beta = h(\beta')`: Claim 2 yields `P(y_{n+1}) \le_{\mathrm{lex}} P(y_n \cdot \beta'(n))`, where `p_r(y_n \cdot \beta'(n)) = p_r(y_n)` for all `r < m_n`.
    - Subclaim (coordinatewise stabilization): induction on `j`; once all `r < j` have stabilized (`n \ge M_j = \max(\{N_r : r < j\} \cup \{t_j\})`), `p_r(y_{n+1}) = p_r(y_n) = p_r(y_n \cdot \beta'(n))` for all `r < j`, so lex-inequality gives `p_j(y_{n+1}) \le p_j(y_n)` (weakly decreasing in `\mathbb{N}`), hence stabilizes to `P_j` for `n \ge N_j`, with `P_j > P_{j-1}` (evaluating at `n = N_j \ge N_{j-1}`). Exact.
    - Limiting word `y_\infty` has `h(y_\infty) = \beta = h(\beta')` and `P_r \ge r`. For any `k \in \mathbb{N}`, taking `N = \max(\{N_r : r < k\} \cup \{k + 1\})` ensures `y_N[0..k-1] = y_\infty[0..k-1]` (since all `r \ge k` have `p_r(y_N), P_r \ge k > i`), giving `\tau(y_\infty[0..k-1]) = \tau(y_N[0..k-1]) = u_N(k) = \alpha(k)`. Hence `(\alpha, y_\infty)` is consistent with `\tau`, so `(\alpha, h(\beta')) = (\alpha, h(y_\infty)) \notin L`, so `(\alpha, \beta') \notin \mathrm{skip}(L)`. Exact.
- **Corollary 1 (collapse of `i.o.t.` = `h.t.` = winning `\Gamma(\mathrm{skip}(L))`):** `(1) \Rightarrow (2) \Rightarrow (3) \Rightarrow (4) \Rightarrow (1)` checked completely, including exact Player-`I`-first indexing in `(2) \Rightarrow (3)` and `(4) \Rightarrow (1)`. Exact.
- **Corollary 2 (`\mathsf{EXPTIME}`-completeness for DPAs; undecidability for det. `\omega`-PDAs):** immediate from Corollary 1 + `thm_dec_parity`(1) and `thm_dec_detpd`(1). Exact.
- No quantifier or hypothesis drift.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_klein15.py` (written before reading `verify.py`; zero floats).
Command: `.venv/bin/python -B -W error -u .../scratch/check_klein15.py` — **exit 0**:
- `PASS Theorem 1 Claims 1-3 (non-uniform tau, max_len=5 exhaustive, ...)` (explicitly verified `\tau` is not i.o.-uniform, verified `S(u_x, v_x) \neq \emptyset`, Claim 2 persistence, and `\sigma` i.o.-uniformity across all words up to length `5`).
- `PASS Corollary 1 round-trip on L_2 across 4 delay functions x 2 plays` (`[1,1,1,1,1,1]`, `[2,1,1,1,1,1,1]`, `[1,2,1,1,1,1,1]`, `[3,1,1,1,1,1,1]` `\times` `bcbccbcc, cbbcbccb`, verifying exact `a^{n_0} \beta(0) a^{n_1} \beta(1)` with `n_1 > n_0`).

## Finder `verify.py` Audit & Run
- AST check: `lines=348 imports=['ast', 'itertools'] floats=[] divs=[]`.
- Command: `.venv/bin/python -B -W error -u targets/klein-1504.02627-delay-iouniform-conj/verify.py` — **exit 0**:
  `PASS: klein-1504.02627-delay-iouniform-conj (Claims 1-3 exhaustive depth<=5, p_0-drop witness, Cor 1 L_2 + h.t.->skip, AST clean)`.

## Non-Blocking Nits
- None. (Clean-room `check_klein15.py` did not independently trigger a `p_0`-drop with `p_1`-increase in its 5 random plays, though the finder's `verify.py` reports a `p_0-drop witness` and the Subclaim proof handles it rigorously by waiting until `n \ge M_j`.)

## Residuals
- Gate 2 novelty check pending with `@watch-2` (important to check `LIPIcs.CSL.2015.519` VoR and Zimmermann's later delay-games papers/surveys/habilitation, since `conc.tex` L1 notes they were actively working on Conjecture `\ref{conj}` in 2015).
