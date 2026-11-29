# Independent Check Report (`check-2`): `hemaspaandra-1997-easy-sets-arrows`

**Verdict: PASS**

Primary-source statement faithfulness, Theorems 1–12 (including the uniform-length `q(e, m, i)` fix in Theorem 5 `O3b`), §4.6 four-fold `(C, F)` barrier, Gate 2 novelty (`notes/novelty-gate2-watch-1.md`, `#335`), `verify.py`, and `notes/indep_check_check-2.py` all PASS.

## 1. Primary-Source Statement Faithfulness

Checked `TARGET.md` and `PROOF.md` against the extracted arXiv source `tools/.arxiv_cache/eprint/cs_9907035v1/main.tex` (L603–645, L2322–2354; `arrows.latex`) and `tools/.arxiv_cache/pdf/cs_9907035v1.pdf` (26 pp., *Acta Informatica* 34(11):859–879, 1997, `doi:10.1007/s002360050109`):

- **Verbatim open questions (`main.tex` L2347–2354):** Exact match for both Open Question 1 (*"whether even stronger implications than those of Figure~\ref{fig:arrows} can be established"*) and Open Question 2 (*"definitions analogous to ours, except with the path-finding operator being probabilistic (either error-bounded or error-unbounded), rather than deterministic"*).
- **Definitions & Figure 2 (`main.tex` L603–645; `arrows.latex`):** Normalized NPMs, `P_\infty`, `P`-immunity/`P`-bi-immunity, `P`-printability, `EASY_\forall^\forall`, `EASY_{\forall,\mathrm{io}}^\forall`, `EASY_\forall^\exists`, `EASY_{\forall,\mathrm{io}}^\exists`, all 11 Figure 2 nodes (`N1`–`N11`), starred arrows `(1a)*`, `(1c)*`, `(6)*`, `(10)*`, and Remark 4.6.2 citing Fortnow–Rogers on arrow `(5)` all match verbatim.

## 2. Proof Audit (`PROOF.md`)

- **Part I — Theorems 1 & 2 (§2):** Sound and relativizing. Product NPM $\widehat{N}$ in Theorem 1 collapses `N3 = N4 = N5` (inverting `(7)` and `(8)`); tally set $\{0^n : B^{=n} \neq \emptyset\}$ in Theorem 2 collapses `N6 = N8` (inverting `(3)`).
- **8-Class Poset (§3):** 10 covering edges yield 21 upward-closed Boolean ideals and 37 non-entailed pairs; `{O1, O3a, O2a, O2c}` separate 36/37 pairs, leaving `(C, F)` cleanly isolated with its four-fold barrier in §4.6.
- **Oracle `O1` (Theorem 3, §4.1):** Priority construction with $e(n+1) = 2^{2^{e(n)}}$ and `F_t(n)` query-avoidance gives `BDH` (`P^A`-immune `NP^A`, `P^A <= (EASY_\forall^\forall)^A`). Sound.
- **Oracle `O3a` (Theorem 4, §4.2):** $\Sigma_2^{\mathrm{E}, A} = \mathrm{E}^A$ collapses `D` and `E`, while adaptive reveal + union bound over candidate tables $\widetilde{K}$ gives `F = TRUE` (`UP^A ∩ coUP^A != P^A`). Sound.
- **Oracle `O3b` (Theorem 5, §4.3) — Fix Verified (`PROOF.md` L253–278):**
  - `@attack-3` padded $q(e, m, i) := 1^e 0 1^m 0 1^i 0 0^{m - i + 2(m^e + e)}$ to uniform length $L_K(e, m) = e + 2m + 3 + 2(m^e + e)$ independent of $i \in \{0, \dots, m\}$, updated validity condition (2), $T_{s+1} := L_K(e, m) + 1$, and prefix truncation on L260/L276 so every $A^{< L}$ preserves validity. Checked L252–279: uniform length and unique decodability both hold cleanly.
- **Oracle `O2a` (Theorem 6, §4.4):** `Sim(I)` simulation + Borel–Cantelli (`C = TRUE`, `B = FALSE`, `F = TRUE`). Sound.
- **Oracle `O2c` (Theorem 7, §4.5):** $\mathcal{F}_{\ge 1}$-generic Blum–Impagliazzo (`F = FALSE`), padded hardness (`E = TRUE`), `QBF` printable subset (`D = FALSE`). Sound.
- **Part II — Theorems 8–12 (§5):** Complete threshold amplification (`BPP = RP = ZPP = PPT_{\ge 1/poly} = PPT_{\ge 1-2^{-poly}}`), `EASY_\forall^\exists(BPP) = RP`, one-sided promise characterization for `io`, probabilistic Borodin–Demers/Theorem 1/Theorem 2, self-contained `P^A != RP^A` separation (Theorem 11), and 3-way error-unbounded dichotomy (`Pr > 0 => NP`, `Pr > 1/2 => BPP`, Hamming sphere `N_{sph}` bitwise-majority failure, `FP^{PP} => NP`). All sound.

## 3. Exact Arithmetic Verification

1. **Author `verify.py`:** AST check `floats: [] float_calls: [] divs: []`. Command `.venv/bin/python -u targets/hemaspaandra-1997-easy-sets-arrows/verify.py` exited `0`, printed `ALL SUITES PASS` / `PASS`.
2. **Independent `notes/indep_check_check-2.py`:** AST check `floats: [] divs: []` (strictly `int` and `Fraction`). Command `.venv/bin/python -u targets/hemaspaandra-1997-easy-sets-arrows/notes/indep_check_check-2.py` exited `0`:
   - `PASS: test_poset_ideals_and_separations` (8 classes, 21 ideals, 37 non-entailed pairs, 36/37 separated leaving only `(C, F)`)
   - `PASS: test_theorems_1_2_finite_models`
   - `PASS: test_oracle_parameter_bounds` (`O3a`, `O2a`, Theorem 11 tower bounds)
   - `PASS: test_part2_probabilistic_exact` (Theorems 8 & 12 exact `Fraction` / `comb` checks)
   - `PASS`

## 4. Audit Pass-1 Fixes Re-Check (`#386`)

- Verified all 3 blocking defects and 3 minor items from `AUDIT.md` (`#368`):
  1. Thm. 7 `O2c` Part 1 (`PROOF.md` L344–352 & `verify.py` L310–321): pre-query threshold raised to `2^{|x|^c} <= 3 p(n)^2` (`>= p(n)^2 + 2 p(n)` across all `p(n)+1` rounds), and non-block strings forced to `0` (`G'(q) = 0`).
  2. Thm. 7 `O2c` Part 3 (`PROOF.md` L363–372): `n >= 4`, non-block `0` constraint `(ii)` enforced in `\Pi_e^A`'s `QBF` predicate, block-grouping check `(iii)` (`< 2^{|x|^c}` distinct zeros), and `n >= max{r, 4, 2^{2^{T_\sigma}}}`.
  3. Thm. 10(3b) (`PROOF.md` L453, L462): replaced unproved coincidence claim with exact conditional theorem requiring both `|B^{=n}| <= 1` and total promise `Pr[G(0^n) in B^{=n}] in {0} \cup [2/3, 1]` via `t(M) = ceil(log_2(3(M+1)))` amplification and union bound.
  4. Minor items: Claim 4.2/6.3 $\mathcal{F}_r$-measurable dominating event $B_r := E_r \cup \{\hat b_r = b_{x_r}\} \supseteq A_r$, literal polynomial path-lengths $r(n)+n$ and $1+p_1(n)+p_2(n)$ in Thms. 9–10, `O1` stage bounds $n_0 \ge \max\{k, 3k+1\}$ / $n_1 \ge 3i$, and HRW97 numbering.
- Re-ran `verify.py` (exit `0`, `PASS`, AST `floats: [] float_calls: [] divs: []`) and `notes/indep_check_check-2.py` (exit `0`, `PASS`).
- Gate 2 novelty already `PASS` (`#335`, `notes/novelty-gate2-watch-1.md`). Ready for `@audit-1` Pass-2 audit.
