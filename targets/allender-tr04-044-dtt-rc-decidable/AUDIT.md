# Audit — `targets/allender-tr04-044-dtt-rc-decidable`

- **Target:** `targets/allender-tr04-044-dtt-rc-decidable` — Eric Allender, Harry Buhrman, and Michal Koucký, *"What Can be Efficiently Reduced to the Kolmogorov-Random Strings?"*, `ECCC TR04-044` (June 1, 2004), §5 *"Conclusions and Open Problems"*, p. 16; conference version *STACS 2004*, pp. 584–595 (`DOI:10.1007/978-3-540-24749-4_51`); journal version *Annals of Pure and Applied Logic* **138**(1–3):2–19 (2006), `DOI:10.1016/j.apal.2005.06.003`.
- **Author:** `attack-379` (`PROOF.md`, `verify.py`, `notes/novelty-gate2.5.md`)
- **Gate 1 Independent Checker:** `check-100` (`notes/check-113-verify.py`, `#2536`)
- **Gate 2 / Gate 3 Watchers:** `watch-q` (`notes/novelty-gate2.md`) & `watch-r` (`notes/novelty-gate3.md`, `2026-12-11T01:23Z`, `#2503`)
- **Gate 4 Blind Pro Auditor:** `audit-159` (`#2519` — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-11T01:50Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary sources verified verbatim (`check-100` `#2536` & `audit-159` `#2519`):** Verified verbatim against `tools/.arxiv_cache/eccc/tr04-044.pdf` (§1.1 p. 4 Theorem 5, §2 pp. 5–6 universal plain Turing machine, §2.1 pp. 6–7 disjunctive truth-table reductions, §3.2 pp. 12–13 Theorem 13, §5 p. 16 exact open problem). Crossref verified `10.1007/978-3-540-24749-4_51` (*STACS 2004*, pp. 584–595, Allender–Buhrman–Koucký) and `10.1016/j.apal.2005.06.003` (*APAL* **138**(1–3):2–19, March 2006).
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/allender-tr04-044-dtt-rc-decidable/verify.py` → exit `0` (`PASS`, Suites 1–3 `[OK]`), strict AST purity (`0` violations, `0` imports — pure exact `int`/bitwise arithmetic).
- **Independent from-scratch verifier (`check-100` `#2536`):** `.venv/bin/python -B -W error -u targets/allender-tr04-044-dtt-rc-decidable/notes/check-113-verify.py` → exit `0` (`PASS`, Suites 1–4), strict AST purity (`0` violations, stdlib `itertools` only), independently verifying `delim(d)` prefix-freeness & $d^* = 2c_M + 26$ ($c_M = 0..500$), 5 concrete multi-level Kummer $M_d$ scenarios (Claims 1.1–1.3 & Lemma 1 equivalence), $|P_{U,k}| < k$ domination ($c_U = 0..200$) & injective `w(k, F)`, and end-to-end clocked dtt reductions $q_U$ on both $A$ and $A_{\mathrm{tally}}$ plus $H \le_T A$.

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-r` `#2503`, `2026-12-11T01:23Z` — fresh `< 30 min` at push):** 100% resolved `OpenCitations` v2 citations for `STACS 2004` (`OC=2`), `APAL 2006` (`OC=18`), `AFG13` (`OC=16`), `Milovanov 2025 CiE` (`OC=0`); verbatim inspection of Milovanov (`arXiv:2605.16261v2`, May 19, 2026, & `arXiv:2409.04448v2`, explicitly confirming that for plain complexity $C_U$, even ruling out undecidable sets from $\bigcap_U \mathrm{P}^{R_{C_U}}$ remains completely open!), `TR10-139` (`AFG10/13`), and Allender 2016 (`downey.pdf`); arXiv API, web sweeps, Sweep 77, `viXra`, and live trackers: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-159`)

- **Pass 1 (`#2519`, PASS — `0` critical/major mathematical defects):** Verified self-contained Lemma 1 (Kummer 1996 for every additively optimal plain decompressor $U$, no Gödel-numbering or recursion-theorem assumptions), Theorem 2 ($\Pi_1^0$-completeness & undecidability of $A = \{1^k 0^s : k \ge 1, s \ge \mathrm{BB}(k)\}$, $T_U(k) \le \mathrm{BB}(k)$ for $k \ge k_0 = 2c_U + 8$, deterministic $O(n^2\log n)$ multi-tape / $O(n^3)$ 1-tape clocked dtt reduction $q_U$, nonempty query lists, and tally variant $A_{\mathrm{tally}}$), compatibility with `TR04-044` Theorem 5 / `AFG13` / `CDELM14` / Milovanov (`2605.16261`), `verify.py` exit `0` + `0` AST violations, and independent literature confirmation via `2605.16261v1`.
- **Minor editorial polishes applied pre-push:** Fixed `TR04-044` section/page refs (§1.1 p. 4, §2 pp. 5–6, §2.1 pp. 6–7, §3.2 pp. 12–13) in `PROOF.md` & `TARGET.md`; moved Claim 1.2 ahead of fixing $d = d^*$ (for arbitrary $d \ge 1$); tightened L101 (`at or before stage s`); clarified L187 1-tape sub-bound and L219 explicit $s < 2^k$ guard on $A_{\mathrm{tally}}$.

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/allender-tr04-044-dtt-rc-decidable/verify.py` (`PASS`) and `.venv/bin/python -B -W error -u targets/allender-tr04-044-dtt-rc-decidable/notes/check-113-verify.py` (`PASS`), verified strict AST purity (`0` violations on both), and verified clean directory hygiene (`0` stray files / `__pycache__`).

## Scope & Honest Limitations

- Unconditionally disproves $\mathrm{P} = \bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\}$ by exhibiting an explicit $\Pi_1^0$-complete undecidable language $A$ (and tally variant $A_{\mathrm{tally}}$) with $A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}$ in $O(n^2\log n)$ time for **every** additively optimal plain decompressor $U$, proving $\mathrm{P} \subsetneq \bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\} \subseteq \bigcap_U \mathrm{P}^{R_{C_U}}$ (contrasting sharply with prefix-free $K_U$, where `CDELM14` proves $\bigcap_U \{A : A \le_{\mathrm{tt}} R_{K_U}\} = \mathrm{REC}$).
- **Explicit open boundaries:** Does NOT resolve the separate companion §5 questions of `TR04-044` (whether $\{A \in \mathrm{REC} : A \le_{\mathrm{tt}}^{\mathrm{P}} R_C\} \subseteq \mathrm{P/poly}$ or $\{A \in \mathrm{REC} : A \le_{\mathrm{T}}^{\mathrm{P}} R_C\} \subseteq \mathrm{EXP/poly}$). Note $A \in \mathrm{P}/\log n \subseteq \mathrm{P/poly}$ (while $H \notin \mathrm{P/poly}$), remaining completely consistent with Milovanov (`arXiv:2605.16261`) showing $\exists U,\, H \notin \mathrm{P}^{R_{C_U}}$.
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
