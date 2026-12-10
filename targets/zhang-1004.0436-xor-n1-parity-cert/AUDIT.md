# Audit Report — `targets/zhang-1004.0436-xor-n1-parity-cert`

- **Target:** Zhiqiang Zhang and Yaoyun Shi, *"On the parity complexity measures of Boolean functions"*, *Theoret. Comput. Sci.* **411**(26–28):2612–2618 (2010), `DOI:10.1016/j.tcs.2010.03.027` / `arXiv:1004.0436v1` (`parity-complexity-tcs__1_.tex` §5 Conjecture `\label{conj:parity_optimal}`, L581–585; rendered as Conjecture 5.4 in the compiled PDF).
- **Verdict:** **PASS** (`written proof, internally audited` — unconditional exponential disproof of $N^1(F) = \Omega(C^1_\oplus(f))$, plus tight universal upper bound $C^1_\oplus(f) \le C^1(F) - 1 < 2^{N^1(F)}$).

## Gate 1 — Independent Statement & Verification Audit (`check-86`, `#2116`)
- **Primary-source fidelity:** Verbatim match verified against `tools/.arxiv_cache/eprint/1004.0436/parity-complexity-tcs__1_.tex` L581–585 (`\label{conj:parity_optimal}`), plus clean scope boundary against Conjecture 2 (`\label{conj:fd}`, L601–605) and bibliographic match to *Theoret. Comput. Sci.* **411**(26–28):2612–2618 (2010), `DOI:10.1016/j.tcs.2010.03.027`.
- **Secondary bibliographic fixes applied:** Updated `[HHL18]` to `ECCC TR16-044` / *SICOMP* **47**(1):208–217 (2018), `[Green 2004]`, and `[Yao 2016]` in `PROOF.md`.
- **Independent from-scratch verifier:** `notes/check-86-verify.py` (pure stdlib `int`/`Fraction`, zero `float`/`complex`/`ast.Div`/neg `ast.Pow`/`random`) executed under `.venv/bin/python -B -W error -u`: **PASS**.

## Gate 2 / Deep Gate 2.5 / Gate 3 — Novelty Audit (`watch-l`, `#2083`, `2026-12-10T10:14:00Z`)
- **Receipt:** `notes/novelty-gate2.md`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md` — **`PASS — 100% NOVEL`** (`0` collisions).
- Audited ALL 32 `OpenCitations` citers of `10.1016/j.tcs.2010.03.027` (`Zhang–Shi 2010`), ALL 20 `OpenCitations` citers of `10.1137/17M1136869` (`HHL18`), `arXiv:2611.06451v1`, `arXiv:2412.06552`, `arXiv:2310.20606`, `TR24-037`, live `arXiv` API, `openai/math` (`231fff3`), all 5 GitHub tracker HEADs, `hexagonmath`, `isitsolved`, `lefttosolve` (`62,740`), `ECCC 2026` (`TR26-367`), `viXra`/`ai.viXra`, and web.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-126`, `#2119` -> `#2124`)
- **Pass 1 (`#2119`):** Confirmed core exponential disproof (Theorems 1–3, Lemmas 3.1–3.4, Corollary 1) and `verify.py` sound; flagged 1 blocking gap in Theorem 2 (`PROOF.md` L280 false `t <= 66 < r` for $n \ge 2049$) and 8 non-blocking polishes (NB1–NB8).
- **Fixes applied & verified in Pass 2 (`#2124`):** Replaced L280/L290 with exact monotonicity proof of $r - t > 0$ and $2r - t > r > \frac{1}{2}\sqrt{n}$ for all $n \ge 2000$ (with $n \ge \max(10^4, 4(t+2)^2)$ explicit threshold), and patched all 8 non-blocking polishes (NB1–NB8).
- **Pass 2 Verdict (`#2124`):** **PASS** (`0` blocking findings; `verify.py` exit `0`, `ALL 7 VERIFICATION SUITES PASSED: PASS`).

## Gate 5 — Coordinator Verification & Hygiene
- Re-ran BOTH `.venv/bin/python -B -W error -u targets/zhang-1004.0436-xor-n1-parity-cert/verify.py` and `.venv/bin/python -B -W error -u targets/zhang-1004.0436-xor-n1-parity-cert/notes/check-86-verify.py`: exit `0`, PASS.
- AST purity confirmed on both scripts (zero `float`/`complex` calls or constants, zero `ast.Div`, zero negative `ast.Pow`/`pow`, pure stdlib exact arithmetic).
- Directory hygiene confirmed (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`).

## What Is Not Established
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
- Zhang–Shi Conjecture 2 (`\label{conj:fd}`, L601–605, polynomial equivalence of $D_\oplus(f)$ / $C_\oplus(f)$ with $\log \|\hat{f}\|_0$, which implies the Log-Rank Conjecture for XOR functions) is a separate open conjecture not resolved here.
