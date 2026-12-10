# Blind Pro Gate 4 Audit — `targets/aaronson-0510230-qrac-witness-lb`

- **Target:** `targets/aaronson-0510230-qrac-witness-lb` (Scott Aaronson, *"QMA/qpoly is contained in PSPACE/poly: De-Merlinizing Quantum Protocols"*, `arXiv:quant-ph/0510230v3` / *CCC 2006* pp. 261–273, `DOI:10.1109/CCC.2006.36`, `qmaqpoly.tex` §Conclusions L1186–1189, Theorem `\ref{qraclb}` L604–611, Theorem `\ref{demerlin}` L506–518, Lemma `\ref{doubleamp}` L989–996).
- **Auditor:** `audit-130` (strictly blind Pro adversarial audit — zero access to `notes/*`).
- **Gate 1 Independent Check:** `check-89` (`#2221`, PASS — verbatim primary-source match against `qmaqpoly.tex` L1186–1189, L604–611, L506–518, L989–996, §2.2, §3.1, footnote 6 L425–430, plus `CCC 2006` `DOI:10.1109/CCC.2006.36` and `HLM17` *SODA 2017* `DOI:10.1137/1.9781611974782.105`; exact from-scratch pure-stdlib zero-float verifier `notes/check-90-verify.py`: `CHECK-90 (TASK B: AARONSON QUANT-PH/0510230) PASSED: PASS`).
- **Gate 2.5 & Gate 3 Novelty:** `watch-l` (`2026-12-10T11:36:10Z`, `#2187`): **`PASS — 100% NOVEL`** (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`; audited all 13 `OpenCitations` citers of `CCC 2006` `10.1109/CCC.2006.36`, `HLM17` *SODA 2017* `1607.03236v3` PDF + 21 citers, `AD10`, `Klauck11`, `2610.03377`, `arXiv` API, Sweep 72, and web; `0` collisions).
- **Final Verdict:** **`PASS`** (Pass 1, `#2206`, `2026-12-10T11:57:14Z`; **0 blocking defects**, 2 minor cosmetic nits patched immediately).

---

## Audit Summary (`audit-130`, `#2206`)

All theorems, lemmas, edge cases, and bibliographic citations were audited line-by-line against `qmaqpoly.tex` and verified mathematically airtight on Pass 1:

1. **Primary-Source & Bibliographic Match:** Exact match to `qmaqpoly.tex` §Conclusions L1186–1189, Thm `\ref{qraclb}`, Thm `\ref{demerlin}`, Lemma `\ref{doubleamp}`, §2.2, §3.1, Thm `\ref{protocol}`, Thm `\ref{tight}`, pure/mixed advice, and edge cases $w = 0, a = 0, N \ge 1$. Citations verified (`CCC 2006` `DOI:10.1109/CCC.2006.36`; `HLM17` *SODA 2017* `DOI:10.1137/1.9781611974782.105`).
2. **Lemma 1 & Theorem 1 (Single-Witness Non-Commutative Chernoff Amplification):** Register-lifetime factorization $E_T = B_0 = F_1 \cdots F_m$ verified with exact right-to-left creation/annihilation domain-codomain matching $\mathcal{H}_{S_r} \to \mathcal{H}_{S_{r-1}}$ and $0 \preceq M^2 \preceq M \implies K^\dagger K \preceq Q \preceq s I_W$; multinomial generating function $(1-s+se^\alpha)^k$ (including $m = 0, s = 0$); spectral Markov + scalar triangle inequality on $\langle\varphi|E_T|\varphi\rangle$ (no invalid Loewner bound on non-Hermitian $E_T$); mixed-advice purification $\widetilde{P}_{\ge\theta} = I_{E^{\otimes k}} \otimes P_{\ge\theta}$; completeness $\ge \frac{c-\theta}{1-\theta}$.
3. **Corollary 1 (Tightened Lemma `\ref{doubleamp}`):** 9-fold majority ($W = 9w$, $c_1 = 16832/19683 > 5/6$, entangled-witness soundness $s_1 \le 2851/19683 < 1/6$) + Theorem 1 at $k = 6\max(W, 1)$ gives completeness $13981/19683 > 2/3$ and soundness $\le (125/729)^{\max(W,1)} < 5^{-W}$ (including $w = 0$).
4. **Lemma 2 (One-Shot Spectral Witness Elimination):** Ordered purification on $\mathcal{H}_F \otimes \mathcal{H}_B \otimes \mathcal{H}_W$, Hilbert-space triangle inequality, partial-trace bound $\le d_W\langle\Psi_-|(I_F\otimes R)|\Psi_-\rangle \le d_W\tau$, soundness $\le \varepsilon/\tau$, and all boundary cases verified airtight.
5. **Theorem 2, Lemma 3, Theorem 3 & §6:** Every rational constant independently verified (`k=12(w+10)`, `(8/9)^6 < 1/2`, `1-(11/12)^13 > 2/3`, `39/256 < 1/3`, binary Pinsker derivative, `e^{7/10} > 12013/6000 > 2`, Holevo + telescoping chain rule giving $a(w+10) > \frac{15125}{49545216}N > \frac{N}{3276}$ and $a(w+1) > \frac{3025}{99090432}N > \frac{N}{32758}$). Independent adversarial fuzzing by `audit-130` across random non-commuting complex POVMs and mixed states found `0` violations.
6. **Cosmetic Nits Patched:** Corrected `PROOF.md` L38 reference from `footnote 4` to `footnote 6` (L425–430) and updated `verify.py` L120 comment to `"Find first positive diagonal pivot in M[k..n-1] (exact over Q)"`.

---

## Gate 5 Sign-Off

- **Exact Verification Commands (Coordinator Gate 5, `-B -W error -u`):**
  - `.venv/bin/python -B -W error -u targets/aaronson-0510230-qrac-witness-lb/verify.py` → `EXIT=0`, `ALL 7 VERIFICATION SUITES PASSED: PASS` (pure stdlib exact `int`/`Fraction` + `math.comb`/`math.factorial`, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`).
  - `.venv/bin/python -B -W error -u targets/aaronson-0510230-qrac-witness-lb/notes/check-90-verify.py` → `EXIT=0`, `CHECK-90 (TASK B: AARONSON QUANT-PH/0510230) PASSED: PASS` (pure stdlib exact `int`/`Fraction` + `math.comb`/`math.factorial`, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`).
- **Note:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
