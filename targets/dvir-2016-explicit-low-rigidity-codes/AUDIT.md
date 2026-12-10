# Blind Adversarial Audit Receipt — `targets/dvir-2016-explicit-low-rigidity-codes`

- **Target:** `targets/dvir-2016-explicit-low-rigidity-codes`
- **Primary Sources:**
  - Zeev Dvir (Oct. 2016), *"On the non-rigidity of generating matrices of good codes"*, reported in Oded Goldreich, *My Choices* (MC 209, Oct. 30, 2016, `209.pdf`, Theorem 1)
  - Zeev Dvir (2011), *"On Matrix Rigidity and Locally Self-Correctable Codes"*, *Computational Complexity* **20**(2):367–388 (`DOI:10.1007/s00037-011-0009-1`)
  - C. Ramya (Sep. 2020), *"Recent Progress on Matrix Rigidity"*, `arXiv:2009.09460v1` (§6.1 Remark 6.4 `rigidity-codes.tex` L54–58 & §7 Open Problem 5 `discussion.tex` L19)
- **Blind Pro Auditor:** `audit-115` (strictly blind — zero access to `notes/*`)
- **Independent Gate 1 Verifier:** `check-75` (`notes/check-75-verify.py`)
- **Gate 3 Novelty Receipt:** `2026-12-10T09:35:31Z` (`watch-l`, `notes/novelty-gate3.md`, `PASS — 100% NOVEL`, refreshed after correcting `[CRVW02]` and `[Dvi11]` DOIs and auditing all 8 OpenCitations of `10.1007/s00037-011-0009-1` and 2024–2026 citers of `10.1145/509907.510003`)
- **Status Label:** `written proof, internally audited` (not externally peer reviewed; not yet Lean-checked)

## Pass 1 Blind Pro Audit (`audit-115`, `#2010`): **PASS**

- **Zero blocking mathematical or verification defects** across Theorem 1, Corollary 1, Proposition 1, and Lemmas 1–7:
  - Stage I block reduction $M_0 = [I_k \mid S \mid U V_2]$ (Lemma 1), high-rate explicit $U^\top$ via shortened BCH + bit-expanded Garcia–Stichtenoth Artin–Schreier subextensions $E_j = F_{m+1}^W$ (via Shum et al. 2001) and Justesen (1972) $V_2$ (Lemma 2), true $8$-regular Margulis–Gabber–Galil spectral expander $\lambda(GG(m)) \le 5\sqrt{2}/8$ (Lemma 3), multilinear expander-walk bias bound (Lemma 4), bipartite double-cover XOR sum-of-squares bias preservation and explicit $p_i$ schedule (Lemma 5), CRVW02 lossless-expander multi-scale parameter tower and exact uniform sparsity accounting (Lemma 6), and Stage II expander-walk parity balancing $M = M_{\mathrm{pad}} P_t$ (Lemma 7).
- **3 minor presentation nits flagged by `audit-115` (all polished):**
  1. `PROOF.md` L50: added explicit $k \ge \max(k_0, \lceil 2/\gamma \rceil)$ in Corollary 1.
  2. `PROOF.md` L147: sharpened runtime expression to $O((n_{m+1}\log_q n_{m+1})^3)$.
  3. `PROOF.md` L269: noted explicit compression regime $k_{\max} + d_B + c_2 \le \widetilde{n}$.

## Independent Gate 1 Verification (`check-75`, `#2034`): **PASS (after 2 DOI citation fixes)**

- **All mathematics, verbatim primary-source quotes, and both exact verifiers 100% PASS:**
  - `verify.py` (all 7 suites, pure-stdlib AST-clean) -> exit `0`.
  - Independent from-scratch `notes/check-75-verify.py` (all 6 suites, pure-stdlib AST-clean, independent scaled-integer arctanh $\log_2$ bounds, $\mathbb{F}_{16}$ / $\mathbb{F}_{32}$ codes, explicit 576-edge $GG(3)^2$ double cover) -> exit `0`.
- **2 DOI citation typos caught by `check-75` (both fixed across `PROOF.md`, `TARGET.md`, `notes/novelty-gate2.5.md`, and `notes/novelty-gate3.md`, and re-audited via OpenCitations by `watch-l` `#2041`):**
  1. `[CRVW02]` corrected to `DOI:10.1145/509907.510003` (*STOC 2002*, pp. 659–668).
  2. `[Dvi11]` corrected to `DOI:10.1007/s00037-011-0009-1` (*Comput. Complex.* **20**(2):367–388, 2011).
- **5 minor non-blocking prose/notation notes flagged by `check-75` (all polished):**
  - `PROOF.md` L28 (`[CM24]` random-access time-$n^{1+o(1)}$ space-$\operatorname{polylog}(n)$ description), L51 (Corollary 1 polynomial-rank $k$-threshold), L166 (monotonicity interval $[1, 2b]$), L231 (`GG(\ell)^{2p}` superscript), and L366 (explicit $e_0 := e$, $e_{i+1} := v_i(e_i)$ recursion index tracking).
- **Verdict:** **PASS** (zero blocking or non-blocking defects remaining).
