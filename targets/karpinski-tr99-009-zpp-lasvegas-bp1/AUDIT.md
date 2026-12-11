# Audit — `targets/karpinski-tr99-009-zpp-lasvegas-bp1`

- **Target:** `targets/karpinski-tr99-009-zpp-lasvegas-bp1` — Marek Karpinski and Rustam Mubarakzjanov, *"A Note on Las Vegas OBDDs"*, ECCC Report `TR99-009` (26 March 1999), §1 (p. 2) & §3 (p. 5) (**27 years open**).
- **Author:** `attack-389` (`PROOF.md`, `verify.py`, `notes/novelty-gate2.5.md`)
- **Gate 1 Independent Checker:** `check-104` (`notes/check-117-verify.py`, `#2608`)
- **Gate 2 / Gate 3 Watcher:** `watch-r` (`notes/novelty-gate2.md`, `notes/novelty-gate3.md`, `2026-12-11T02:34Z`, `#2588`)
- **Gate 4 Blind Pro Auditor:** `audit-162` (`#2595` — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-11T03:01Z` (`task-13236`)
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary source verified verbatim (`check-104` `#2608` & `audit-162` `#2595`):** Visually inspected all 7 pages of `tools/.arxiv_cache/eccc/tr99-009.pdf` (`pdftoppm`): §1 p. 2 (`ZPP = RP ∩ coRP`, Las Vegas abstention $< \epsilon < 1/2$, inclusions (1)–(3), `RSP` = random source branching program), §2 p. 3 (Thm 1 `P-OBDD = LasVegas-OBDD`), §3 p. 5 (conjecture that inclusion (2) is equality for `OBDD` and `BP1`, Thm 2 `ZPP-BP1 ⊆ LasVegas-BP3`, Thm 3 same-ordering constant-`RSP` collapse) match `TARGET.md` and `PROOF.md` verbatim. Crossref confirmed Jukna (`DOI:10.1016/j.ipl.2005.08.003`, *IPL* **96**(6):202–206, 2005) and Hromkovič–Schnitger (`DOI:10.1006/inco.2001.3040`, *I&C* **169**(2):284–296, 2001).
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/karpinski-tr99-009-zpp-lasvegas-bp1/verify.py` → exit `0` (`PASS`, 7/7 suites `[OK]`), strict AST purity (`0` violations).
- **Independent from-scratch verifier (`check-104` `#2608`):** `.venv/bin/python -B -W error -u targets/karpinski-tr99-009-zpp-lasvegas-bp1/notes/check-117-verify.py` → exit `0` (`ALL 7/7 INDEPENDENT VERIFICATION SUITES PASSED`), strict AST purity (`0` violations — pure `int`/`Fraction`/`itertools`/`collections` + exact integer `math`), independently verifying Theorem 1(a) exhaustively on all $16$ ($n=2, q \in \{2,4\}$) and all $65{,}536$ ($n=4, q=8$) matrices plus $n=6, q=16$ stress tests; Theorem 1(b) Lemma 3–4 exhaustively across all $6$ ($n=2$) and all $12{,}870$ ($n=4$) balanced cuts plus $n=6$ boundary cuts and 3 explicit interleaved-`RSP` Las Vegas `BP1`s (incl. $f_4$ with $40$ `RSP`s); Theorem 2(a) `ZPP-BP1 ⊆ LasVegas-BP2` ($n=2,4$ exhaustive + asymmetric non-OBDD + degenerate $h \equiv 0,1$) and Theorem 2(b) sharp $\delta = 1/2 + (n-1)/(2q)$ Las Vegas `BP1` ($n=2,4$ exhaustive); and Theorem 3 Lemma 5 Hessian/Jensen + two fresh multi-interleaved-`RSP` same-ordering $\mathrm{RP}/\mathrm{coRP}$ $\pi$-OBDD pairs (including $\varepsilon_1+\varepsilon_2 > 1$, $\delta = 2/3 < 1$).

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-r` `#2588`, `2026-12-11T02:34Z` — fresh `< 35 min` at push):** 100% resolved `OpenCitations` v2 + Crossref forward citations (`61/61`: `Jukna05_IPL` `3/3`, `HS01_IC` `40/40`, `JRSW99_CC` `18/18`), ECCC inspection (`Knop TR18-177`, `Mubarakzjanov TR00-085 / TR01-037`), 4 arXiv API sweeps, and modern synonym web sweeps: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-162`)

- **Pass 1 (`#2595`, PASS — `0` blocking or mathematical defects):** Verified verbatim primary-source match, all proofs of Theorems 1–3 and Lemmas 1–5 (including even-$n$ parity compatibility, balanced-cut antichain disjointness, $\mathbb{F}_2$ orthogonal-projection exact marginal equality $\mu_1 = \mu_0 = \mu_{\mathcal{E}}$, `BP2` gluing, $\delta = 1/2$ phase transition, and $\tilde{H}$ concavity/monotonicity for unbounded interleaved `RSP`s and $\delta = \max(\varepsilon_1, \varepsilon_2) < 1$), `verify.py` exit `0` + `0` AST violations, and independent novelty.
- **Minor non-blocking editorial polishes applied pre-push (per `audit-162` `#2595` & `check-104` `#2608`):** Updated `PROOF.md` L12 & L45 to `TR99-009` §1 p. 2's verbatim *"random source branching program"* definition of `RSP`; clarified *"strictly before $v$"* in Lemma 2 (L164 & L171); clarified *"identifying every `0`-sink of $B_1$ with the source of $B_2$"* in Theorem 2(a) (L297); added `[HS01]`, `[Kla00]`, `[HS03]` references in §4 & References.

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/karpinski-tr99-009-zpp-lasvegas-bp1/verify.py` (`PASS`) and `.venv/bin/python -B -W error -u targets/karpinski-tr99-009-zpp-lasvegas-bp1/notes/check-117-verify.py` (`ALL 7/7 INDEPENDENT VERIFICATION SUITES PASSED`), verified strict AST purity (`VIOLATIONS: []` on both), and confirmed zero stray files / zero `__pycache__`.

## Scope & Honest Limitations

- Unconditionally **refutes both halves** of Karpinski–Mubarakzjanov's 27-year-old `TR99-009` §3 p. 5 conjecture ($\mathrm{LasVegas\text{-}OBDD} \subsetneq \mathrm{ZPP\text{-}OBDD}$ and $\mathrm{LasVegas\text{-}BP1} \subsetneq \mathrm{ZPP\text{-}BP1}$, via the stronger separation $\mathrm{ZPP\text{-}OBDD} \not\subseteq \mathrm{LasVegas\text{-}BP1}$), tightens `TR99-009` Theorem 2 from `BP3` to `BP2`, establishes sharpness at $\delta = 1/2$, and unconditionally removes the constant-`RSP` restriction from `TR99-009` Theorem 3 for same-ordering OBDDs.
- **Explicit open boundaries & caveats:** Theorem 1(b) holds for **syntactic** read-once branching programs (`BP1`, matching `TR99-009`), not semantic `BP1`s; does NOT resolve whether $\mathrm{ZPP\text{-}BP1} \stackrel{?}{=} \mathrm{LasVegas\text{-}BP2}$ or `TR99-009` p. 6's separate $\mathrm{RP}$ vs $\mathrm{BPP} \cap \mathrm{NP}$ question. Paywalled monograph/thesis full texts (`Wegener 2000`, `Sauerhoff 1999`) were cross-checked via secondary citations (`Sau03`/`Sau05`, `HS01_IC`, `1703.07184v2`). Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
