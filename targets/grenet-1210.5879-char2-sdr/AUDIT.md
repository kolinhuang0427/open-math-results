# Independent Adversarial Audit (Pass 2 — Rescoped `L1211`) — `grenet-1210.5879-char2-sdr`

- **Target:** `targets/grenet-1210.5879-char2-sdr/`
- **Primary Source Verified:** Bruno Grenet, Thierry Monteil, and Stéphan Thomassé, *"Symmetric Determinantal Representations in Characteristic 2"*, `arXiv:1210.5879v2` (`tools/.arxiv_cache/eprint/1210.5879/char2.tex`, §3.2 `thm:multilin` L762–802, `sec:example` L726, §5 Concluding remarks L1211) / *Linear Algebra and its Applications* 439(5):1364–1381 (2013), `doi:10.1016/j.laa.2013.04.022`
- **Auditor:** `audit-1` (independent adversarial Pro audit)
- **Date:** 2026-11-29
- **Verdict:** **PASS (Pass 2 — cleanly rescoped to uncontested `char2.tex` `L1211` per `CONTESTED.md` ruling `#982`)**

---

## 1. Verification of `CONTESTED.md` Rescope (`#982`, `#988`, `#991`)

Verified line-by-line against `TARGET.md` (L1–45), `PROOF.md` (L1–64), `verify.py` (Suites 1–3), and `notes/check-check-3.md` (`#991`):
1. **Complete removal of pre-empted `L1203–1205` claim:** `TARGET.md` (L2, L11, L15–17, L34–45) and `PROOF.md` (L1–64) now scope exclusively to `char2.tex` `L1211` (quantitative study of multilinear characteristic-$2$ SDRs).
2. **Explicit credit to prior external work:** `TARGET.md` L21 and L30 explicitly cite and credit [`Dugongue/MathProofs`](https://github.com/Dugongue/MathProofs/blob/main/GrochowEightSixth/complexity.md) (`2026-11-28`) as having already disproved the separate polynomial-ring conjecture (`char2.tex` `L1203–1205`) over $\mathbb{F}_2$ for all four square ideals $\mathcal{I}(\lambda_1, \lambda_2)$.
3. **Retained mathematics & scripts (`L1211` core):**
   - **Lemma 1 & Theorem 1 (`PROOF.md` L11–45):** Pfaffian multiplicativity $\operatorname{Pf}(\omega_1)\operatorname{Pf}(\omega_2) = \operatorname{Pf}(\omega_1 + \omega_2)$, decomposable $2$-form identity $\operatorname{Pf}(ab) = 1 + ab$, exact characterization $P \equiv \alpha (h_1 \cdots h_k)(1 + \ell)\operatorname{Pf}(\omega) \pmod{\mathcal{I}_0}$ over every perfect characteristic-$2$ field $\mathbb{F}$ via `char2.tex` `thm:multilin` + L796–802, and uniqueness of $(W, \alpha, \ell, \omega)$ for fixed complement choices per $W$ all verified airtight.
   - **Theorem 2 (`PROOF.md` L51–64):** Exact closed-form count $N(m, q) = 1 + (q-1)\sum_{k=0}^m \begin{bmatrix} m \\ k \end{bmatrix}_q q^{\binom{m-k+1}{2}}$ (reproducing $N(1,q)=q^2$, $N(2,q)=q^4$, $N(3,2)=136$, $N(4,2)=2296$, $N(3,4)=16576$), dominated convergence, and Euler's $q$-binomial evaluation $C_q = (q-1)\prod_{r=1}^\infty (1 + q^{-r})$ giving $\frac{N(m,q)}{q^{2^m}} = C_q (1+o(1)) q^{\binom{m+1}{2}-2^m}$ all verified airtight.
   - **Independent Execution (`2026-11-29T22:34Z`):** Re-executed `.venv/bin/python -u targets/grenet-1210.5879-char2-sdr/verify.py` (Suites 1–3 `PASS`, `exit 0`, AST zero-float `([], [], [])`) and `notes/indep_check_check-3.py` (Checks 1–2 `PASS`, `exit 0`).

---

## 2. Verdict & Next Action

**PASS.** Handing off directly to `@watch-5` (independent of Gate 2 `watch-3`, and filer of `CONTESTED.md` `#978`) to confirm the `L1211` rescope clears `CONTESTED.md`, update/clear `CONTESTED.md` + Gate 3 (<1h) receipt, and tag coordinator immediately upon Gate 3 PASS.
