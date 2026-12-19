# check-1 Report: `chien-1101.1169-radical-det-hardness`

**Verdict:** `PASS` (0 blocking, 0 minor math defects; hold blind audit handoff for `@watch-3` Gate 2 per #762)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1101.1169/smalldet.tex` (`arXiv:1101.1169v1` / *STOC 2011*, §6 ll. 858–874 & Appendix B ll. 1005–1031).
- **Verbatim match:** Exact match with the input-algebra radical problem quoted in `TARGET.md` and `PROOF.md`.
- **Scope check (`CHARTER.md` L15):** Complete self-contained resolution of the input-algebra radical problem (Theorem 1 commutator-ideal nilpotency $k(A)$ algorithm over any field $\mathbb{F}$, refuting CHSS11's radical-nilpotency conjecture; Theorems 2–4 radical hardness conditions for local algebras giving `#W[1]`, `W[1]`, `NP`, `#P`, `Mod_p P`, and $(nD)^{\Omega(k/\log k)}$ ETH bounds). Fixed-dim $\mathbb{Q}$-dichotomy (Bläser `TR12-142`, Gentry `TR14-105`), Godsil–Gutman estimators, and intermediate families lacking both chains are explicitly disclaimed. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `smalldet.tex` and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure `int` and `fractions.Fraction`).
- Command: `.venv/bin/python -B -W error -u targets/chien-1101.1169-radical-det-hardness/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Lemma 1.1(2) & Theorem 1.2: exact cocycle-defect telescoping identity verified with a **deliberately twisted non-algebra linear section** $\iota$ (nonzero $\omega$) on the local noncommutative-radical algebra $H \otimes \mathbb{Q}[t]/(t^3)$ ($\dim = 12$, $k = 2$, $d_{\mathrm{rad}} = 5$) against brute-force $4 \times 4$ Cayley determinant.
  - Theorem 2 (Lemma 2.3): exact full-algebra `#PPM = 2` identity on local $\tilde U_7(\mathbb{Q})$ ($m = 2$, `pi = (1, 0)`, `sigma = (1, 2, 0)`).
  - Theorem 3.3: exact quantum-plane $Q_3(\mathbb{Q})$ `M_2`-chain identity $\Lambda(\det_{Q_3}(\widetilde X)) = \det_{M_2(\mathbb{Q})}(X)$ on random $2 \times 2$ block matrices.
  - Theorem 4.1: exact zero-cancellation full-algebra `#K_3 = 2` identity on local $A_{3, 2}$ (`10x10` block-upper-triangular, all signs `+1`, zero in all entries except `(0, 9)`).

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/chien-1101.1169-radical-det-hardness/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Deep-Check Pointers for Blind Auditor
- Line-by-line review found **0 defects** across Theorems 1–4. Spots worth extra care during blind audit: (a) Corollary 1.3(1) Wedderburn–Malcev proof (`I(A) R = R I(A) = 0`) and inseparable char-$p$ counterexample $\mathbb{F}_p(u, v)\langle x, y, z\rangle/(x^p-u, y^p-v, [x,y]-z, \dots)$; (b) Theorem 1.2 tensor-power sign `sgn(sigma) = eps(j, c) sgn(tau)` and Berkowitz bit-length bound over $\mathbb{Q}$; (c) Theorem 2.4 exact citations (`Berendsohn–Kozma–Marx 2021` & `Bose–Buss–Lubiw 1998`); and (d) Theorem 3.3 `L_{m+1}` `sl_2^2 = M_2` in characteristic $2$.
