# Audit — `targets/gkw-0411051-block-ip-qsmp`

- **Target:** `targets/gkw-0411051-block-ip-qsmp` — Dmitry Gavinsky, Julia Kempe, and Ronald de Wolf, *"Quantum Communication Cannot Simulate a Public Coin"*, `arXiv:quant-ph/0411051` (8 Nov 2004), §1 (L166–170) & §4 (`\label{secfpcharacterization}`, L525–546); cf. *CCC 2006* (`quant-ph/0603173`, `DOI:10.1109/ccc.2006.39`).
- **Author:** `attack-335` (`PROOF.md`, `verify.py`)
- **Gate 1 Independent Checker:** `check-95` (`notes/check-98-verify.py`, `#2310`)
- **Gate 2.5 / Gate 3 Watcher:** `watch-l` (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`, `#2273`)
- **Gate 4 Blind Pro Auditor:** `audit-138` (Pass 1 `#2314`, Pass 2 `#2318` — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-10T13:31Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary source verified verbatim:** `tools/.arxiv_cache/eprint/quant-ph_0411051/main.tex` §1 (L166–170) & §4 (L525–546 `block-IP` definition, $m = n/\log_2 n, d = \log_2 n, \theta = 2/3$, $R^{\parallel,\mathrm{pub}}_{1/3}(f) \le 2\log_2 n$).
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/gkw-0411051-block-ip-qsmp/verify.py` → exit `0` (`ALL 4 VERIFICATION SUITES PASSED: PASS`); strict AST purity (`0` violations — imports ONLY `fractions.Fraction`; zero `float`/`complex`/`ast.Div`/`ast.Pow`/`random`).
- **Independent from-scratch verifier (`check-95` `#2310`):** `.venv/bin/python -B -W error -u targets/gkw-0411051-block-ip-qsmp/notes/check-98-verify.py` → exit `0`, strict AST purity (`0` violations on BOTH scripts), independently certifying 2-bit balanced masking & promise (`d = 2..5` incl. `d = 2, D = 1` & `0^{d''}`), 448 adversarial greedy runs + 7 exact constant-`1` sharpness witnesses, exact Lemma 3 $T_b^\top T_b$ & Walsh-eigenbasis maximal correlation $D^{-1/2}$ across all 9 $(d, k) \in \{2,3,4\}\times\{1,2,3\}$ (up to 512-dim), fresh non-commuting 4×4 $\mathbb{Q}(i)$ mixed states for Lemma 4 & Lemma 1 across $d = 2, 3, 4$, 24-term certified `atanh` rational bounds for `206/10000` & `680/1000`, and exhaustive Proposition 6 single-block barrier checks.

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-l` `#2273`, `2026-12-10T12:46:54Z` — fresh `< 1h` at push):** Audited `GKW06` (`10.1109/ccc.2006.39`, `OC=15`), `10.1145/1374376.1374393` (`OC=15`), `10.26421/qic12.7-8-3` (`OC=5`), `GKRW` (`quant-ph/0511013`, relational only), `GIW13` (`1210.1535`, *CCC 2013* pp. 34–43 — explicitly states the 2-player promise-function case *"remains wide open"*), `Arunachalam–Girish` (*CCC 2023*, `2306.01233`, entanglement-assisted only), `2609.10289v1`, `2610.02099`, `LIPIcs.OPODIS.2024.34`, Sweep 74 (`12:37:11Z`), `viXra`, and all live trackers: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-138`)

- **Pass 1 (`#2314`, 0 mathematical defects, 0 `verify.py` defects; 3 factual citation fixes + 3 prose polishes):** Verified Prop. 1, Lemmas 1–5, §5.2 hybrid telescoping, Theorem 1, Corollaries 1–2, Prop. 6, and AST-pure `verify.py` completely airtight; flagged 3 bibliography corrections (`Nielsen–Chuang Theorem 11.11` → `11.12` + add `Lieb 1973`; `GIW13` `pp. 30–39` → `pp. 34–43`; `Girish–Arunachalam` → `Arunachalam–Girish`) + 3 minor prose polishes (L340 lower bound on $\sqrt{2}$, L353 explicit $W_{\mathrm{corr}}$, L381 `m \in \{1,\dots,30\}`).
- **Pass 2 (`#2318`, PASS — `0` defects):** All 3 citation fixes and 3 prose polishes independently verified cleanly resolved in `PROOF.md`; `verify.py` re-verified exit `0` with `0` AST violations.

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/gkw-0411051-block-ip-qsmp/verify.py` and `.venv/bin/python -B -W error -u targets/gkw-0411051-block-ip-qsmp/notes/check-98-verify.py` (both exit `0`), AST purity (`0` violations on both), and directory hygiene (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`).

## Scope & Honest Limitations

- Unconditionally proves $1 - 2\varepsilon \le (6+4\sqrt{2})(\ln 2)\sqrt{\frac{q_A q_B}{2^{d-2}}} + \frac{(\ln 2)^2}{1-\theta}\frac{q_A q_B}{m}$ for arbitrary bounded-error unentangled no-public-coin quantum SMP protocols on `block-IP`, giving $Q^\parallel_{1/3}(f) = \Omega(\sqrt{n/\log n})$ vs $R^{\parallel,\mathrm{pub}}_{1/3}(f) \le 2\log_2 n$ — establishing the exponential separation for Gavinsky–Kempe–de Wolf's two-party promise Boolean function `block-IP`.
- **Remaining gap:** Matches GKW's conjectured $\Omega(\sqrt{n})$ bound up to a single $\sqrt{\log n}$ factor; Proposition 6 explicitly isolates why unconstrained single-block decoupling in $(\delta, \eta, D)$ hits $\sqrt{n/\log n}$, leaving removal of the final $\sqrt{\log n}$ factor open.
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
