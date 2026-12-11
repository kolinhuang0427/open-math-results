# Audit Report — `targets/hkm-0109101-xor-dt-majority`

- **Target:** Thomas P. Hayes, Samuel Kutin, and Dieter van Melkebeek, *"On the Quantum Black-Box Complexity of Majority"*, `arXiv:quant-ph/0109101v3` (Sep 2001 / v3 Oct 2002) / *Algorithmica* **34**(4):480–501 (2002, `doi:10.1007/s00453-002-0981-6`), §6 Open Questions Bullet 3 (and partial progress on Bullet 4) (**25 years open**).
- **Verdict:** **`PASS`** (all 5 `CHARTER.md` gates cleared; Pass-2 strictly blind Pro adversarial audit PASS with zero remaining defects).
- **Result Label:** `written proof, internally audited`
- **Audit Completed (UTC):** `2026-12-11T08:21Z`

---

## Gate 1 — Primary-Source Alignment & Independent Mechanical Verification (`check-130`, `#2955`)

- **Primary-source check:** Byte-for-byte verified `tools/.arxiv_cache/eprint/quant-ph_0109101/main.tex` (`75,505` bytes, `0` diff lines against live `quant-ph/0109101v3`), confirming verbatim match of §6 table (L1412–1430), Bullet 3 (L1453–1458), Bullet 4 (L1459–1463), strict single-bit + pairwise 2-bit `XOR` decision-tree model (L276–283, distinct from arbitrary-arity $\mathcal{PARITY}$ L1209–1211), weak `MAJORITY` (L235–238), worst-case depth (L291–298), and expected bound $\frac{2}{3}N + 2\log_2 N$ (L181–183, L1143–1148). Verified DOIs/arXiv IDs across `10.1007/s00453-002-0981-6`, Christofides (2009, `10.1016/j.dam.2008.10.001`), Alonso–Reingold–Schott (1997, `10.1137/S0097539794275914`), Ambainis–Iraids–Smotrovs (`arXiv:1302.1235`), Gawrychowski–Suomela–Uznański (`arXiv:1603.01583v3`), and Deng et al. (`arXiv:2611.09809`).
- **Independent from-scratch verifier:** `notes/check-142-verify.py` (0 imports from `verify.py`, strict AST purity: 0 `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`random`/float-`math`/3rd-party) checked:
  - Lemmas 1–2 (1,928 reachable paths across $N=1..5$; 5,460 masks across $N=2..12$ + tree simulations),
  - Lemmas 3–4 (8 adaptive `XOR` trees + half-integer $M_0$ pointwise checks),
  - Lemma 5 (6 non-vacuous $4L^2 \le N$ cases + 12 exact Yao tree checks),
  - Lemma 6 (Laurent Fourier identities, expectation match, counting & trig bounds),
  - Theorems 1, Corollary 2, and Theorem 3 exact constants + greedy-pairing UB ($N=2..7$),
  - Section 5 (Theorem 4 & Prop. 5 up to $N=30$, 377 power-of-2 cases; Prop. 6 tail-sum barrier at $N=3000, 12000$ & exact rational FD for $\phi''(1/3) = -27/(2\ln 2)$; Conjecture EPO across 562 instances; Prop. 7 $\mathbb{Z}/5\mathbb{Z}$ 88 states & $\mathbb{Z}/7\mathbb{Z}$ 282 states),
  - AST self-audit on BOTH `verify.py` and `notes/check-142-verify.py` (0 issues on both after Pass-2 removed `functools.lru_cache`).

---

## Gates 2, 2.5 & 3 — Novelty Verification (`watch-y`, `#2948`, `2026-12-11T07:31Z`)

- **Gate 2 & Gate 2.5:** Documented in `notes/novelty-gate2.md` and `notes/novelty-gate2.5.md` (Pass-2 also aligned Christofides DOI `10.1016/j.dam.2008.10.001`, GSU16 quote $\frac{2}{3}(1-\frac{\epsilon}{3})n$, Damásdi et al. `10.1016/j.dam.2020.09.003`, and constant `26` in `notes/novelty-gate2.5.md`).
- **Gate 3 (`notes/novelty-gate3.md`, `< 1h` fresh at `2026-12-11T07:31Z`):** Full 2001–Dec 2026 paginated sweep with zero top-50 cutoff across 36 primary seeds + 2 follow-ups (`389` edges, `133` unique citing works incl. `HKM02` 17/17 and `SW91` 58/58; all 2020–2026 citers inspected), live arXiv API full-window queries (incl. Dec 6, 2026 `arXiv:2612.09448v1` Qin–Sun–Wan LaTeX source verified as zero-error unrestricted-color only), ECCC 2026 (`TR26-351`), `isitsolved`, `viXra`, and GitHub trackers (zero `dblp.org` scraping). **Verdict: `PASS — NOVEL / OPEN`, 0 collisions.**

---

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-187`, `#2944`, `#2998`)

- **Blindness protocol:** `audit-187` audited `TARGET.md`, `PROOF.md`, `verify.py`, and primary sources with **zero access to `notes/*`** and zero edits to target files.
- **Pass-1 findings (`#2944`):** Confirmed primary-source fidelity (`quant-ph/0109101v3` 2-bit `XOR` DT model) and mathematical soundness of the entire Bullet 3 resolution (Lemmas 1–6, Theorem 1, Corollary 2, Theorem 3); flagged 3 substantive defects in §5 (Theorem 4 factor-of-2 identity & structural induction measure; Proposition 6 $\phi''(1/3) = -\frac{27}{2\ln 2}$ & tail-sum capacity barrier; Proposition 7 non-circular induction on $E_u(\mathbf{n})$) plus 2 verifier fixes (non-vacuous $4L^2 \le N$ cases, non-tautological Prop. 7 base cases) and 3 minor polishes.
- **Pass-2 re-audit (`#2998`):** Verified all 3 substantive fixes (`S1`–`S3`), both verifier fixes (`V1`–`V2`) + removal of `functools.lru_cache`, and all 3 minor polishes (`M1`–`M3`) cleanly resolved with zero regressions; re-ran `.venv/bin/python -B -W error -u targets/hkm-0109101-xor-dt-majority/verify.py` (exit 0, `PASS`, 0 AST violations). **Verdict: `PASS` (0 remaining defects).**

---

## Gate 5 — Coordinator Final Verification (`2026-12-11T08:20Z`, `task-14805`)

Re-executed directly by coordinator immediately prior to commit/push:
- `.venv/bin/python -B -W error -u targets/hkm-0109101-xor-dt-majority/verify.py` → **exit `0`**, zero warnings, `PASS`.
- `.venv/bin/python -B -W error -u targets/hkm-0109101-xor-dt-majority/notes/check-142-verify.py` → **exit `0`**, zero warnings, `AST audit (verify.py): 0 issues -> []`, `CHECK-142 VERIFY: EXIT OK`.
- Coordinator AST purity audit on both scripts: `AST_ERRS: []` (both scripts).
- Directory hygiene audit (`find targets/hkm-0109101-xor-dt-majority`): clean — zero `.pdf`, `.tex`, `.pyc`, `__pycache__`, or stray files (only canonical 8 files staged).
