# Audit — `targets/golovkins-cs0209018-pradh-qramdh`

- **Target:** `targets/golovkins-cs0209018-pradh-qramdh` — Marats Golovkins and Maksim Kravtsev, *"Probabilistic Reversible Automata and Quantum Automata"*, `arXiv:cs/0209018v2` (`main.tex` §5 L1583–1626; *COCOON 2002*, LNCS 2387, pp. 574–583, `DOI:10.1007/3-540-45655-4_61`); reiterated in Golovkins–Kravtsev–Kravcevs (`arXiv:1106.2530v1`, *MFCS 2011*, LNCS 6907, pp. 351–363, `DOI:10.1007/978-3-642-22993-0_33`, `GKK11` §4 L1053–1057); cf. Ashwin Nayak (*40th FOCS*, 1999, pp. 369–376, `DOI:10.1109/SFFCS.1999.814608`, `quant-ph/9904093` §3.2).
- **Author:** `attack-362` (`PROOF.md`, `verify.py`)
- **Gate 1 Independent Checker:** `check-99` (`notes/check-104-verify.py`, `#2431`)
- **Gate 2.5 / Gate 3 Watcher:** `watch-q` (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`, `#2413`)
- **Gate 4 Blind Pro Auditor:** `audit-147` (`#2444` — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-10T15:28:17Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary sources verified verbatim:** `tools/.arxiv_cache/eprint/cs_0209018/main.tex` (`PRA-DH` L1408–1414, `PRA-C` L190–207, `QRA-M-DH` = `EQFA [N 99]` L82–88 & Table L1577, `proto` L1592–1596, Open Question L1598–1610, Theorem 5.3 / `GK02` Theorem 5.2 L1620–1622, Lemma 2.5 `cpm-lem` L258–305), `1106.2530` (`r1paper.tex` L982, L988–989, L1053–1057, L1985–2003, L2147–2152), and Nayak `quant-ph/9904093` (`all.tex` §3.2 L425–496 confirming complete canonical-basis orthogonal measurement $\mathcal{M}_{\mathrm{comp}}$ is explicitly permitted inside $\mathcal{U}_\sigma$). All DOIs verified via Crossref.
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/golovkins-cs0209018-pradh-qramdh/verify.py` → exit `0` (Suites 0–5 `PASS`); strict AST purity (`0` violations — pure `fractions.Fraction` only, zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow`/`math`/`random`).
- **Independent from-scratch verifier (`check-99` `#2431`):** `.venv/bin/python -B -W error -u targets/golovkins-cs0209018-pradh-qramdh/notes/check-104-verify.py` → exit `0` (`ALL INDEPENDENT GATE 1 CHECKS PASSED`), strict AST purity (`0` violations on BOTH scripts), independently verifying Edmonds–Karp Birkhoff–von Neumann, Sylvester $W_{2s}$ up to $64\times 64$, cyclotomic $F_M$ ($M = 1..8$), exact $\mathbb{Q}(\sqrt{2})$ $6\times 6$ and $\mathbb{Q}$ $12\times 12$ dilations of $S(1/2)$, 24-state full density-matrix simulation, 5,949 Majorization Drop Lemma pair checks + greedy adversarial len-45 words + dyadic rounding + drift counterexample, Theorem 3 unequal $(4,3,2)$ obstruction, and Lemmas 1.1–1.2 across all edge cases.

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-q` `#2413`, `2026-12-10T15:01Z` — fresh `< 30 min` at push):** 100% resolved `OpenCitations` v2 citations for `GK02` (`10.1007/3-540-45655-4_61`, `OC=13`), `GK09` (`10.1016/j.tcs.2009.01.042`, `OC=4`), `GKK11` (`10.1007/978-3-642-22993-0_33`, `OC=3`), full 9-author bibliographies (Golovkins, Kravtsev, Kravtsevich, Freivalds, Kondacs, Watrous, Ambainis, Yakaryılmaz, Say), technique sweeps (`Birkhoff`, `Walsh-Hadamard`, `DFT`, `lumpability`, `2608.04354v1` Naimark/POVM ruled out), Sweep 76, `viXra`, and all live trackers: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-147`)

- **Pass 1 (`#2444`, PASS — `0` blocking defects):** Independently verified `cs/0209018` L82–88 & L1576–1626 and Nayak `all.tex` L432–490 confirming `QRA-M-DH` (`EQFA`) explicitly allows canonical-basis measurement $\mathcal{M}_{\mathrm{comp}}$; verified Lemmas 1.1–1.2, Theorem 1 (Lemmas 2.1–2.2, non-transposed $U_\sigma = D_\sigma(I_n\otimes W)$, density-matrix induction, certain halting on $\$$), Lemmas 3.1–3.3 & Theorem 2 (including independent 400-step adversarial halting+mixing stress test + 50 random multi-letter trials), Theorem 4 & Corollary 4.1, Theorem 3 (unequal $M_1, M_2, M_3$ orientation & projection-rank integrality), `verify.py` exit `0` + strict AST purity, and independent novelty check. Four minor non-blocking editorial citation-number polishes noted by `check-99` and `audit-147` (`cs/0209018v2` Theorem 5.3 / `GK02` Theorem 5.2, Lemma 2.5, Nayak `pp. 369–376`, `GKK11` `L982`/`L988–989`) were applied cleanly to `PROOF.md`.

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/golovkins-cs0209018-pradh-qramdh/verify.py` and `.venv/bin/python -B -W error -u targets/golovkins-cs0209018-pradh-qramdh/notes/check-104-verify.py` (both exit `0`), verified strict AST purity (`0` violations on both), and verified directory hygiene (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`; scratch sketch excluded from git staging).

## Scope & Honest Limitations

- Completely settles Golovkins–Kravtsev's 24-year-old primary open question (`arXiv:cs/0209018v2` §5 L1608–1610 & `GKK11` §4 L1053–1057) affirmatively: every rational `PRA-DH` is simulated *exactly* by a unistochastic `PRA-DH` / `QRA-M-DH` (`EQFA`), and every real `PRA-DH` is simulated *uniformly within arbitrary $\eta > 0$* over all $w \in \Sigma^*$ by a rational-orthostochastic `QRA-M-DH` (`EQFA`), proving $\boldsymbol{\mathcal{L}}(\mathrm{PRA\text{-}DH}) \subseteq \boldsymbol{\mathcal{L}}(\mathrm{QRA\text{-}M\text{-}DH})$.
- Properly discloses already-settled related problems (`GK09`/`Mercer 2008`/`GKK11` Boolean non-closure, `ABGKMT06` `PRA-C = QRA-M-C`, `GKK11` $\mathcal{R}_1$ equality). Leaves open whether arbitrary *irrational* `PRA-DH` admit *exact* (zero-error) non-lumpable `EQFA` simulation (Theorem 3 rules out strongly lumpable / uniform-block-preserving unistochastic dilations for irrational $S(\theta)$), as well as the reverse inclusion $\boldsymbol{\mathcal{L}}(\mathrm{QRA\text{-}M\text{-}DH}) \subseteq^? \boldsymbol{\mathcal{L}}(\mathrm{PRA\text{-}DH})$ and pure-state `MM-QFA` comparisons.
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
