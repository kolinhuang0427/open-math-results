# Audit — `targets/hutter-cs0407057-d-ratio-ml`

- **Target:** `targets/hutter-cs0407057-d-ratio-ml` (**Primary Q1 ONLY**) — Marcus Hutter and Andrej Muchnik, *"Universal Convergence of Semimeasures on Individual Random Sequences"*, `arXiv:cs/0407057` (*ALT 2004*, LNAI 3244, pp. 234–248, `DOI:10.1007/978-3-540-30215-5_19`), `main.tex` §5–§7 (L1000–1040, L1141–1235, L1314–1319); journal version *"On Semimeasures Predicting Martin-Löf Random Sequences"*, `arXiv:0708.2319` (*Theor. Comput. Sci.* **382**(3):247–261, 2007, `DOI:10.1016/j.tcs.2007.03.040`), `main.tex` §2–§7 (L384–393, L426–440, L642–649, L1120–1160, L1264–1450, L1630–1635); restated open in Hutter (*Algorithms* **2**(3):879–906, 2009, `DOI:10.3390/a2030879`), §4(i).
- **Author:** `attack-369` (`PROOF.md`, `verify.py`)
- **Gate 1 Independent Checker:** `check-99` (`notes/check-108-verify.py`, `#2447`)
- **Gate 2.5 / Gate 3 Watchers:** `watch-q` (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`, `#2424`) & `watch-r` (fresh `< 1h` Gate 3 refresh `2026-12-11T00:46Z`, Sweep 77, `#2473`)
- **Gate 4 Blind Pro Auditors:** `audit-151` (Pass 1 `#2455`, strictly blind) & `audit-153` (Pass 2 `#2474`, strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-11T00:49Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`, **Primary Q1 ONLY**)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary sources verified verbatim:** `tools/.arxiv_cache/eprint/cs_0407057/main.tex` (L1039–1040, L1158–1177, L1314–1319) and `tools/.arxiv_cache/eprint/0708.2319/main.tex` (`Definition \ref{defSemi}`, `Definition \ref{defUniM}`, `Definition \ref{defML}`, `Definition \ref{defQM}`, `Lemma \ref{lemQM}`, `Proposition \ref{proWtoD}`, L1159–1160, L1630–1631), plus Hutter (2009) §4(i) verbatim quote. All DOIs verified via Crossref (`HM07` confirmed *TCS* **382**(3):247–261, 2007).
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/hutter-cs0407057-d-ratio-ml/verify.py` → exit `0` (`PASS`, all 6 suites `[OK]`); strict AST purity (`0` violations — pure stdlib `fractions`, `itertools`, `math.isqrt`, `sys`, zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow`/`random`).
- **Independent from-scratch verifier (`check-99` `#2447`):** `.venv/bin/python -B -W error -u targets/hutter-cs0407057-d-ratio-ml/notes/check-108-verify.py` → exit `0` (`ALL INDEPENDENT GATE 1 CHECKS (#5) PASSED`), strict AST purity (`0` violations on BOTH scripts), independently checking Lemma 1 uniform rational bracketing (binary/ternary/Dirac/zero-mass + strict-semimeasure failure), Lemmas 2–4 upcrossing monotonicity, Doob supermartingale bound $\mathbb{E}_\mu[U^s] \le \frac{a}{b-a}$, $\tau_1 = 0$ edge cases, and $\tilde{\mu}$ monotonicity/semimeasure property, and Lemmas 5–7 / Theorem 2 (KL–Hellinger–Ratio inequality, dyadic `isqrt` grid monotonicity, exact $\delta_{k-1}(\epsilon)$ cancellation, Elias-gamma Kraft code, Weierstrass product bounds, and $\varepsilon/3$ exceedance algebra).

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-q` `#2424`, refreshed `< 1h` at `2026-12-11T00:46Z` by `watch-r` Sweep 77 `#2473`):** 100% resolved `OpenCitations` v2 citations for `HM04` (`OC=3`), `HM07` (`OC=16`), and `Hutter 2009` (`OC=16`); full author & technique sweeps (Hutter, Lattimore, Sterkenburg incl. `2603.20274v1`, Leike, Miyabe, Ryabko, Rute, Neth, Ebtekar incl. `2609.34458v2`, Wyeth incl. `2508.16245v1`, `uaibook2`, effective Doob/Weierstrass/Solovay tests), Sweep 77, `viXra`, and all live trackers: `0` collisions on Primary Q1. Secondary Q2 (*"whether $D$ is approximable / $\Delta_2^0$"*) is explicitly scoped out (see Cole Wyeth's 11 Aug 2026 Alignment Forum post with Ebtekar & Hutter).

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-151` & `audit-153`)

- **Pass 1 (`audit-151` `#2455`):** Independently verified both complete proofs (Theorem 1 + Corollary 1 via Effective Doob + Weierstrass M-test; Theorem 2 via Quantitative KL–Hellinger–Ratio chaining) and `verify.py` as mathematically sound, flagging 6 surgical 1-line edge-case/bibliographic fixes (`PROOF.md` L44 quasimeasure `iff`→`if`, L313 `>`→`\ge` at zero-mass strings, L375 `<`→`\le` at $A_t = 0$, L191 & L330 `n \ge \max(1,|x|)` for $x = \epsilon$, L237 narrowing Lattimore–Hutter 2015 to Bayesian mixtures, and *TCS* **382**(3):247–261 / `§5–§7` citations). All 6 were patched cleanly.
- **Pass 2 (`audit-153` `#2474`, PASS — `0` blocking defects):** Strictly blind re-audit confirmed all 6 Pass-1 patches, re-verified every lemma and edge case of both proofs (including arbitrary non-full-support/Dirac $\mu$, $|\mathcal{X}| \ge 1$, $x = \epsilon$, zero-denominator branches, explicit explanation of why Lattimore–Hutter 2013/2015 is not contradicted, and Q2 scope-out), verified `verify.py` exit `0` + `0` AST violations, and noted 1 cosmetic section-range nit at `PROOF.md` L6 (`§2–§3, §5–§7` → `§2–§7`), polished before Gate 5.

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/hutter-cs0407057-d-ratio-ml/verify.py` (`PASS`) and `.venv/bin/python -B -W error -u targets/hutter-cs0407057-d-ratio-ml/notes/check-108-verify.py` (`ALL INDEPENDENT GATE 1 CHECKS (#5) PASSED`), verified strict AST purity (`0` violations on both), and verified directory hygiene (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`; scratch sketch `notes/attack-369-proof-sketch.md` excluded from git staging).

## Scope & Honest Limitations

- Completely resolves Hutter–Muchnik's 22-year-old Primary Open Problem Q1 (`arXiv:cs/0407057` L1039–1040, L1314–1315; `arXiv:0708.2319` L1159–1160, L1630–1631; Hutter 2009 §4(i)) affirmatively via two independent proofs: prefix-ratio convergence $D(\omega_{1:t})/\mu(\omega_{1:t}) \to L(\omega) \in (0,\infty)$ (generalizing to any l.s.c. weights with $\sum \sqrt{w_i} < \infty$), implying on-sequence conditional ratio convergence $D(\omega_t \mid \omega_{<t})/\mu(\omega_t \mid \omega_{<t}) \to 1$ for $D$, $\hat{D}$, and $W$, and quantitative square-root ratio summability with exceedance count $O(\varepsilon^{-2} k_0^6 2^{k_0 + d_\mu(\omega)})$.
- **Explicitly scoped out:** Secondary minor question Q2 (*"whether $D$ is approximable / $\Delta_2^0$"*) is NOT claimed; the separate convergence-rate question for $W \stackrel{M.L.}{\longrightarrow} D$ and improving the double-exponential rate for $D \stackrel{M.L.}{\longrightarrow} \mu$ (relative to $M \stackrel{w.p.1}{\longrightarrow} \mu$) remain open; and Lattimore–Hutter (2013/2015)'s negative theorem for universal semimeasures $M$ is unaffected.
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
