# Audit Record — `targets/thathachar-tr98-002-read-k-bp-error-bound`

- **Target:** Jayram S. Thathachar, *"On Separating the Read-k-Times Branching Program Hierarchy"*, `ECCC TR98-002` (8 January 1998), §2 pp. 3–4, §4 Theorem 16 p. 15, §6 p. 17; *STOC 1998*, pp. 653–662 (`DOI:10.1145/276698.276881`).
- **Verdict:** **PASS (Gate 1 + Gate 2/2.5 + Gate 3 + Strictly Blind Pro Gate 4 Pass 2 + Coordinator Gate 5)**
- **Label:** `written proof, internally audited`

## 1. Blind Pro Adversarial Audit (Gate 4 — `audit-174`, 2 Passes)
- **Pass 1 (`audit-174`, `#2767`, strictly blind — zero `notes/*` access):** Verified verbatim problem match against `ECCC TR98-002` (§2 pp. 3–4, §3 p. 5, Thm. 16 p. 15, §6 p. 17) and confirmed all core mathematics and `verify.py` are 100% sound (Lemmas 1–8 including 10-line bilinear character-sum bound for all odd $q \ge 3$ including composite odd $q$, multiset-uniformization & disjoint $(k, p)$-rectangle partition, single-axis Fourier cancellation canceling $q^k$ identically, Theorem A $\mathrm{HSP}_q^{k+1}$ sharp threshold $\varepsilon^* = 1/2$, Theorem B Part 1 $\mathrm{CHSP}_q^{k+1}$ exponential lower bound below $\varepsilon_1 + (k+1)\varepsilon_0 = 1$, and Theorem B Part 2 matching linear-size syntactic read-$k$-times upper bound on $\varepsilon_1 + (k+1)\varepsilon_0 = 1$ with leveled $(k+1)r$-node dyadic selector DAG), flagging 2 precision wording fixes:
  1. Drop the inaccurate `"oblivious"` label on $B_{d^*}$ at `PROOF.md` L371 & L426 (since merging the $k$ blocks' $0$-sinks creates non-leveled early rejection) and state explicitly that $B_{d^*}$ chains $k$ leveled oblivious read-once blocks $P_d$ with early rejection to the merged $0$-sink;
  2. Qualify Theorem A Part 3 (`PROOF.md` L294) to distinguish the distributional model (size $1$) from the unbiased-coin model (size $3$ at $\varepsilon = 1/2$, and error pair $(\varepsilon_1, \varepsilon_0 + 2^{-r})$ in size $r+2$ for arbitrary $(\varepsilon_1, \varepsilon_0)$ on $\varepsilon_1 + \varepsilon_0 = 1$).
- **Pass 2 (`audit-174`, `#2817`, strictly blind):** Verified both fixes cleanly applied in `PROOF.md`, confirmed *STOC 1998* DOI `10.1145/276698.276881` in `TARGET.md`, confirmed zero regressions, and re-ran `.venv/bin/python -B -W error -u targets/thathachar-tr98-002-read-k-bp-error-bound/verify.py` -> exit `0`, `PASS`. Verdict: **PASS** (`0` remaining defects).

## 2. Independent Gate 1 Verification (`check-117`, `#2805`)
- Verified verbatim primary-source matches against `ECCC TR98-002` (pp. 3–8, 15, 17–18) and `ECCC TR97-019` (Def. 2, p. 4) plus Crossref DOIs (`10.1145/276698.276881` for Thathachar *STOC 1998*, `10.1007/bf01200404` for `[BRS93]`, `10.1007/bfb0028553` for Sauerhoff *STACS 1998*).
- Built independent from-scratch pure-stdlib exact verifier [`notes/check-129-verify.py`](notes/check-129-verify.py) (1,938 exact Machin/Taylor & cyclotomic $\mathbb{Z}[\omega_q]/(\Phi_q)$ Lemma 1–2 checks including odd-$q$ necessity and composite odd $q=9$, 12 adversarial Lemma 3 BP uniformization/rectangle-partition tests, 473 exhaustive single-axis Fourier & dual-matched measure checks, 135,426 exhaustive Theorem B Part 2 DAG-DP read-$k$/read-once evaluations, and 0 AST violations). Result: **PASS**.

## 3. Novelty Receipts (Gates 2, 2.5, 3 — `watch-r` & `watch-u`)
- Gate 2 (`notes/novelty-gate2.md`), Gate 2.5 (`notes/novelty-gate2.5.md`), dual independent Gate 3 checks (`notes/novelty-gate3.md`, `watch-r` `#2743` & `watch-u` `#2755`), and pre-push freshness refresh (`2026-12-11T05:49Z`, `watch-r` `#2815`): **PASS — NOVEL / OPEN**. All `20/20` OpenCitations v2 forward citers of `10.1145/276698.276881` resolved (plus 2-hop citers of Sauerhoff/Khadiev/Nagao), arXiv, ECCC 2026 (`0` hits), `viXra`, and modern synonym sweeps clear; `0` collisions.

## 4. Coordinator Gate 5 Re-Verification (`2026-12-11T05:51Z`–`05:56Z`)
- `.venv/bin/python -B -W error -u targets/thathachar-tr98-002-read-k-bp-error-bound/verify.py`: exit `0`, `PASS`, `AST_ERRS: []`.
- `.venv/bin/python -B -W error -u targets/thathachar-tr98-002-read-k-bp-error-bound/notes/check-129-verify.py`: exit `0`, `PASS (ast_audited=2, lem2_checks=1938, lem3_bps=12, fourier_checks=473, thmB2_evals=135426)`, `AST_ERRS: []`.
- Directory hygiene verified (`find`): strictly the 8 canonical files (`TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, `notes/check-129-verify.py`, `notes/novelty-gate2.md`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`), zero `__pycache__`/`.pyc`/`.pdf`/`.tex`.

## 5. What Is Not Established
- Internal adversarial audit and finite exact verification are not external peer review or a Lean 4 formalization.
- **Model & parity scope:** Both Theorems A and B hold for **syntactic** randomized read-$k$-times branching programs (matching Thathachar `TR98-002` verbatim) and all odd integers $q \ge 3$ (the bilinear character-sum lemma relies on odd $q$); semantic read-$k$-times branching programs and even moduli $q$ are outside the stated scope (and Theorem B Part 1 invokes Thathachar's geometric extraction `TR98-002` Lemmas 4–5 / Theorem 6(ii), which is stated and checked on finite cases without re-proving its combinatorial extraction from scratch).
