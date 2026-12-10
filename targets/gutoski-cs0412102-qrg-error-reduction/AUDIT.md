# Blind Pro Gate 4 Audit — `targets/gutoski-cs0412102-qrg-error-reduction`

- **Target:** `targets/gutoski-cs0412102-qrg-error-reduction` (Gus Gutoski and John Watrous, *"Quantum Interactive Proofs with Competing Provers"*, `arXiv:cs/0412102v1` / *STACS 2005* LNCS 3404 pp. 605–616, `DOI:10.1007/978-3-540-31856-9_50`, `main.tex` §6 L846–851; restated verbatim in Gutoski MSc `cs/0511017v1` §5.2 and Gutoski–Wu `arXiv:1011.2787v3` / *Comput. Complexity* **22**(2):385–428, 2013, `DOI:10.1007/s00037-013-0065-9`, §6.2 L1584–1585).
- **Auditor:** `audit-131` (strictly blind Pro adversarial audit — zero access to `notes/*` during both passes).
- **Gate 1 Independent Check:** `check-89` (`#2228`, PASS — verbatim primary-source match against `cs_0412102/main.tex` §6 L846–851, `1011.2787` `dqip-14-arxiv-clean.tex` L1584–1585, and `cs_0511017` `end.tex` L95–99; exact from-scratch pure-stdlib zero-float verifier `notes/check-91-verify.py`: `CHECK-91 (TASK A: GUTOSKI-WATROUS CS/0412102) PASSED: PASS`).
- **Gate 2.5 & Gate 3 Novelty:** `watch-l` (`2026-12-10T11:45:28Z`, `#2195`): **`PASS — 100% NOVEL`** (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`; verified Hornby 2018 MSc, Molina `2008.07445v1` single-prover `QIP` only, `OC` citers of `GW05`/`GW07`/`Gutoski–Wu`, `Watrous TQI`, `arXiv`, Sweep 72–73, and all live trackers; `0` collisions).
- **Final Verdict:** **`PASS`** (Pass 2, `#2241`, `2026-12-10T12:22:14Z`; **0 blocking defects**, **0 non-blocking defects**).

---

## Pass 1 Findings (`audit-131`, `#2235`) & Verified Resolutions

The entire core proof (Proposition 1.4, Lemmas 2.1–2.4, Theorem 3.1, Lemma 3.2, Theorem 3.3, Corollary 3.4, Theorem 4.1 Steps 1–4, Proposition 5.1, and `verify.py`) was verified 100% airtight on Pass 1. Two blocking misstatements and three precision/citation items were identified and patched before Pass 2:

1. **Blocking #1 — Unqualified equality in Corollary 4.2(1) (`PROOF.md` L389): RESOLVED.**
   - *Pass 1 finding:* Stated $\mathsf{QRG}(k; c, s) = \mathsf{QRG}(k; 2^{-p}, 2^{-p})$ for all $p \in \mathit{poly}$ and $(c, s)$ satisfying $(\star)$, which fails at $p \equiv 1$ ($\mathsf{QRG}(k; 1/2, 1/2) = \mathsf{ALL}$) and for perfect completeness $c = 0$ (unproved reverse inclusion).
   - *Patch verified in Pass 2:* Replaced `=` with `⊆` universally, and stated exact qualified equality whenever $p(n) \ge 2$ and $c(n), s(n) \ge 2^{-r(n)}$ ($r \in \mathit{poly}$), proved via Theorem 4.1 applied to $(2^{-p}, 2^{-p})$ with $(\tau \equiv 1/2, q \equiv 4)$.
2. **Blocking #2 — Private-memory rank bound in §1.2 (`PROOF.md` L55): RESOLVED.**
   - *Pass 1 finding:* Stated private memory dimension $\le \operatorname{rank}(A)$, whereas round-$k$ memory requires $\dim(\mathcal{W}_k) = \operatorname{rank}(A_k)$ (e.g. a 2-round identity wire has $\operatorname{rank}(A) = 1 < \dim(\mathcal{W}_1) = 2$).
   - *Patch verified in Pass 2:* Corrected to $\dim(\mathcal{W}_k) = \operatorname{rank}(A_k)$ for each round $k = 1, \dots, r$ (max $\le \max_{1\le k\le r}\operatorname{rank}(A_k)$; `quant-ph/0611234`, proof of Theorem 6).
3. **Precision / Non-Blocking Items #3–#5: ALL RESOLVED.**
   - Specified polynomial-time computable polynomially bounded $q, p$ in Theorem 4.1 (L341, L345) with upper-bound remark.
   - Updated Step 5 Solovay–Kitaev (L384) to retain the exact same $m(n) = \lceil \frac{1}{2} p(n) q(n)^2 \rceil$ via $2^{-p} - e^{-p} > 2^{-(p+2)}$ ($e > 8/3$) and $\|\widetilde{C} - C\|_\infty \le 2^{-(p+3)}$ (noting inverse-closed / inverse-free Bouland–Giurgica-Tiron 2021 universal gate sets).
   - Fixed citations: `quant-ph/0611234` Theorems 5–6 (L54), `SQG_*` (`cs/0511017`, L70), and Le Cam Hellinger-affinity / Bretagnolle–Huber (L392).

---

## Pass 2 Verification & Gate 5 Sign-Off

- **Pass 2 Blind Re-Audit (`audit-131`, `#2241`):** Verified all 5 fixes cleanly with `0` blocking and `0` non-blocking defects.
- **Exact Verification Commands (Coordinator Gate 5, `-B -W error -u`):**
  - `.venv/bin/python -B -W error -u targets/gutoski-cs0412102-qrg-error-reduction/verify.py` → `EXIT=0`, `ALL 5 VERIFICATION SUITES PASSED: PASS` (pure stdlib exact `int`/`Fraction`, zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`math`/`random`).
  - `.venv/bin/python -B -W error -u targets/gutoski-cs0412102-qrg-error-reduction/notes/check-91-verify.py` → `EXIT=0`, `CHECK-91 (TASK A: GUTOSKI-WATROUS CS/0412102) PASSED: PASS` (pure stdlib exact `int`/`Fraction`, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`).
- **Note:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
