# Audit — `targets/beame-segerlind-tr05-053-semantic-lsk-oracle`

- **Target:** `targets/beame-segerlind-tr05-053-semantic-lsk-oracle` — Paul Beame, Toniann Pitassi, and Nathan Segerlind, *"Lower bounds for Lovász-Schrijver systems and beyond, using multiparty communication complexity"*, `ECCC TR05-053` (May 3, 2005), §5 *"Discussion"*, p. 19 (lines 1022–1028); conference version *ICALP 2005*, LNCS 3580, pp. 1176–1188 (`DOI:10.1007/11523468_95`); journal version *SIAM Journal on Computing* **37**(3):845–869 (2007), `DOI:10.1137/060654645`.
- **Author:** `attack-380` (`PROOF.md`, `verify.py`, `notes/novelty-gate2.5.md`)
- **Gate 1 Independent Checker:** `check-101` (`notes/check-114-verify.py`, `#2532`)
- **Gate 2 / Gate 3 Watchers:** `watch-q` (`notes/novelty-gate2.md`) & `watch-r` (`notes/novelty-gate3.md`, `2026-12-11T01:15Z`, `#2490`)
- **Gate 4 Blind Pro Auditor:** `audit-158` (Pass 1 `#2525`, Pass 2 `#2531` — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-11T01:53Z` (`task-12877`)
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`, conditional on standard Decision-LWE)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary sources verified verbatim (`check-101` `#2532` & `audit-158` `#2525`/`#2531`):** Matched `tools/.arxiv_cache/eccc/tr05-053.txt` (§1 p. 2 L69–71 & L96, §2.2 pp. 3–5 L128–205, §5 p. 19 L1022–1028) verbatim. Crossref verified `10.1007/11523468_95` (*ICALP 2005* pp. 1176–1188, Beame–Pitassi–Segerlind), `10.1137/060654645` (*SICOMP* **37**(3):845–869, 2007), and `10.1137/100816833` (*SICOMP* **41**(1):128–159, 2012, Pitassi–Segerlind).
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/beame-segerlind-tr05-053-semantic-lsk-oracle/verify.py` → exit `0` (`PASS`, Suites 1–5 `[OK]`), strict AST purity (`0` violations — stdlib only: `collections.defaultdict`, `fractions.Fraction`, `itertools`, `math.isqrt`; zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow`/`random`).
- **Independent from-scratch verifier (`check-101` `#2532`):** `.venv/bin/python -B -W error -u targets/beame-segerlind-tr05-053-semantic-lsk-oracle/notes/check-114-verify.py` → exit `0` (`ALL INDEPENDENT SUITES PASSED`), strict AST purity (`0` violations — `collections.Counter`, `fractions.Fraction`, `itertools`, `math.isqrt`), independently verifying Regev LWE parameters (`n=2..150`) & exact `Fraction` LHL collision identities, exhaustive 3-CNF gadgets & 6-line syntactic LS associativity lemma (32 assignments), 5 fresh Theorem 1 instances (up to 95,025 strictly tree-like rank-2 `CP` steps), 4 fresh Theorem 2 split instances (up to 309,061 strictly tree-like total-rank-3 `CP_2` steps with strict $x/y/z$ split), and 3 fresh Theorem 3 rank-1 `Q_z` instances.

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-r` `#2490`, `2026-12-11T01:15Z` — fresh `< 45 min` at push):** Inspected concurrent Alberto Del Pia (`arXiv:2610.10911v2`, Oct 23, 2026, HTML verbatim), Wei–Xu–Yu (`arXiv:2610.34053v1`), `ACG24` (`arXiv:2402.10351v2` + `5/5` S2 citers), `GKMP20` (`arXiv:2004.08037` + top 25 S2 citers), `BPS05/07` (`OCv2=8, 39`), `PS12`, arXiv API, web sweeps, Sweep 77, `viXra`, and live trackers. **Zero collisions** on Theorem 2 (`tree-CP_2` / semantic `Th(k)` $k \ge 2$ classical & quantum non-interpolation under Decision-LWE) and Theorem 1's explicit poly-coefficient tree-like syntactic `CP` weak non-automatability / canonical pair / reflection-principle unprovability. Del Pia (`arXiv:2610.10911v2`) is prominently credited in `PROOF.md` §1.3 & §7.2 for the stronger rank-1 LWE-hardness of 0/1 feasibility / CG separation on 3-CNF polytopes.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-158`)

- **Pass 1 (`#2525`):** Verified zero structural flaws across all Regev/LHL bounds, 3-CNF gadgets, 6-line syntactic LS associativity lemma, Theorems 1–3, Corollaries 1.1–1.3 & 2.1, Del Pia attribution, and `verify.py` (`0` AST violations); caught 2 localized blocking inequalities/asymptotics (`L103/109/110` `+8` → `+9`; `L26/262/372` `O(n^7)` → `O(n^7 \log n)` & L262 sparsity `O(mW) = O(n\log^2 n)`) plus 3 minor precision notes (`L43/411/416` per-query oracle error $\le 1/(3T)$, `L266` fixed-length padding $N(n)$, `L84` pairing unary `CP_2` rules with initial clause $C_1$).
- **Patches & Pass 2 (`#2531`, PASS — `0` remaining defects):** All 5 items patched cleanly in `PROOF.md` and re-verified strictly blind (`#2531`).

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/beame-segerlind-tr05-053-semantic-lsk-oracle/verify.py` (`PASS`) and `.venv/bin/python -B -W error -u targets/beame-segerlind-tr05-053-semantic-lsk-oracle/notes/check-114-verify.py` (`ALL INDEPENDENT SUITES PASSED`), verified strict AST purity (`0` violations on both), and verified clean directory hygiene (`0` stray files / `__pycache__`).

## Scope & Honest Limitations

- **Conditional settlement of `TR05-053` §5 Question 1 under standard Decision-LWE (Regev, *JACM* 2009):**
  - **Theorem 1 / Corollaries 1.1–1.3:** Explicit Regev-PKE 3-CNF $\alpha_z(x)$ has poly-size ($O(n^3\log^4 n)$ bits), poly-coefficient ($O(n^7\log n)$), $O(\log n)$-depth, CG-rank-2 **tree-like syntactic `CP`** refutations on `Enc(1)` and is SAT on `Enc(0)`, ruling out classical and quantum (`P/poly` and `BQP/poly`) **weak automatability** of `tree-CP`, `CP`, `CP_k`, and every Cook–Reckhow subsystem of semantic `Th(k)` ($k \ge 1$) simulating `tree-CP`, proving inseparability of $(\mathrm{SAT}^*, \mathrm{REF}_{\mathrm{tree\text{-}CP}})$, and ruling out uniform poly-size reflection-principle proofs in any system with feasible interpolation.
  - **Theorem 2 / Corollary 2.1:** Explicit split 3-CNF $\Phi_n(x, y, z) = A_n(x, z) \wedge B_n(y, z)$ admits an explicit poly-size, poly-coefficient, total-rank-3 **tree-like syntactic `CP_2` $\subseteq$ `tree-Th(2)`** refutation via the 6-line syntactic LS associativity lemma, ruling out classical and quantum non-uniform **feasible interpolation** for `tree-CP_2`, `CP_2`, and semantic `Th(k)` for **all $k \ge 2$**.
  - **Theorem 3:** Classifies formalizations of the semantic `LS_k` separation-oracle question and applies GLS Theorem 6.4.9 to rule out poly-time deterministic or low-error ($\le 1/(3T)$) randomized/quantum strong separation oracles for polynomial-facet-complexity operators $\mathrm{conv}(P\cap\{0,1\}^N) \subseteq \mathcal{O}(P) \subseteq \mathrm{CG}(P)$, fairly crediting concurrent Alberto Del Pia (`arXiv:2610.10911v2`, Oct 2026) for the stronger rank-1 CG feasibility/separation hardness on 3-CNF polytopes.
- **Explicit open boundaries:** Conditional on standard Decision-LWE; does **not** settle `TR05-053` §5 Question 2 (superpolynomial lower bounds for tree-like semantic $\mathrm{LS}_k$ on random 3-CNFs). Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
