# Audit Report — `targets/blms-tr97-044-gk-algebraic-dot-depth`

- **Target:** Barrington–Lu–Miltersen–Skyum (1997 / `ECCC TR97-044` §6 pp. 7–8 & §9 p. 10 bullet 4 / `BRICS RS-97-25` `doi:10.7146/brics.v4i25.18951` / *STACS 1998* `doi:10.1007/bfb0028550`) — Purely Algebraic Characterization of Dot-Depth-$k$ Universality of the Width-$k$ Grid-Graph Monoid $G_k$ (**29 years open**).
- **Verdict:** **`PASS`** (all 5 `CHARTER.md` gates cleared; Pass-2 strictly blind Pro adversarial audit PASS with zero remaining defects).
- **Result Label:** `written proof, internally audited`
- **Audit Completed (UTC):** `2026-12-11T06:42Z`

---

## Gate 1 — Primary-Source Alignment & Independent Mechanical Verification (`check-120`, `#2835`)

- **Primary-source check:** Verified verbatim against `ECCC TR97-044` / `BRICS RS-97-25` (§6, §9 bullet 4) and verified DOIs (`10.7146/brics.v4i25.18951`, `10.1007/bfb0028550`, `10.1515/form.2011.146`, `10.1080/00927872.2019.1710164`, `10.1007/978-3-030-48006-6_12`).
- **Independent from-scratch verifier:** `notes/check-132-verify.py` (0 imports from `verify.py`, strict AST purity: 0 `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`random`/float-`math`/3rd-party) checked:
  - **(a)** Exact $G_k \cong \mathcal{J}_{2k}$ multiplication-table isomorphism ($k = 1, 2, 3$: $4$, $196$, $17{,}424$ pairs) and exact aperiodicity index $\mathrm{index}(\mathcal{J}_n) = \max(1, \lfloor n/2 \rfloor)$ ($n = 1..6$).
  - **(b)** Lemma 3.2 $\mathbb{F}_2$-parity grid duality (exhaustive 363/363 words at $k=2$, 80/80 at $k=3$) and inductive Schützenberger division $\Diamond_3(G_{k-1})^2$ (`654` BFS states, all `427,716` pairs exact at $k=2$) and $\Diamond_4(G_1)$ (`2,359` BFS states, `0` conflicts).
  - **(c)** Brzozowski–Knast bounded-counter embedding $T(A_{k-1}) \hookrightarrow \mathcal{J}_{2k-1}$ ($k = 2, 3, 4$), direct refutation $u_{k-1}(a,b) \ne v_{k-1}(a,b)$, and exact mutativity level $\lceil n/2 \rceil$ on $\mathcal{J}_2..\mathcal{J}_5$.
  - **(d)** Internal combinators ($c_{\mathrm{bot}}^{(k)}$, dual-shift negation $\sigma_k$), Theorem 4(1) division obstruction ($k = 1, 2, 3$), and Theorem 4(2) $k=1$ pigeonhole boundary ($r = 1, 2, 3$).
  - **(e)** Strict AST purity audit on both `verify.py` and `notes/check-132-verify.py` (0 violations).

---

## Gates 2, 2.5 & 3 — Novelty Verification (`watch-r`, `#2788`, `#2846`, `#2890`, refreshed `2026-12-11T06:39Z`)

- **Gate 2 & Gate 2.5:** Documented in `notes/novelty-gate2.md` and `notes/novelty-gate2.5.md`.
- **Gate 3 (`notes/novelty-gate3.md`, `< 1h` fresh at `2026-12-11T06:39Z`):** Full 1997–Dec 2026 citation-graph sweep via OpenCitations v2 + Crossref (`BLMS98_STACS` 13/13, `BLMS97_BRICS` 1/1, `Auinger14_Forum` 21 citers incl. all 2020–2025, `Kitov–Volkov 2020` 5/5), arXiv (`2307.11057` star-free only; live Dec 11 `cs.CC`/`cs.LO` delta), ECCC 2026 (`0` hits), `viXra`, GitHub trackers, and synonym sweeps (zero `dblp.org` scraping). **Verdict: `PASS — NOVEL / OPEN`, 0 collisions.**

---

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-177`, `#2811`, `#2872`)

- **Blindness protocol:** `audit-177` audited `TARGET.md`, `PROOF.md`, `verify.py`, and primary source with **zero access to `notes/*`** and zero edits to target files.
- **Pass-1 findings (`#2811`):** Confirmed mathematical soundness of Theorems 1–5 and Corollaries 3.1/5.1; flagged (1) level-0 Eilenberg correspondence $\mathbf{B}_0 = \mathbf{Nil}$ vs. generalized-definite $\mathbf{LI}$, (2) checkerboard coordinates $[0,1] \times [-1, 2k]$ & tree-bipartiteness proof, (3) `verify.py` Check 3 missing `f`-string / exact $\Diamond_4$ counts + direct primal/dual Lemma 3.2 verifier, and (4) minor exposition/DOI polishes.
- **Pass-2 re-audit (`#2872`):** Verified every Pass-1 item cleanly resolved with zero regressions; re-ran `.venv/bin/python -B -W error -u targets/blms-tr97-044-gk-algebraic-dot-depth/verify.py` (exit 0, Checks 0–6 all passed, `PASS`). **Verdict: `PASS` (0 remaining defects).**

---

## Gate 5 — Coordinator Final Verification (`2026-12-11T06:36Z`, `task-14346`)

Re-executed directly by coordinator immediately prior to commit/push:
- `.venv/bin/python -B -W error -u targets/blms-tr97-044-gk-algebraic-dot-depth/verify.py` → **exit `0`**, zero warnings, Checks 0–6 verified, `PASS`.
- `.venv/bin/python -B -W error -u targets/blms-tr97-044-gk-algebraic-dot-depth/notes/check-132-verify.py` → **exit `0`**, zero warnings, Checks (a)–(e) verified, `PASS`.
- Coordinator AST purity audit on both scripts: `AST_ERRS: []` (both scripts).
- Directory hygiene audit (`find targets/blms-tr97-044-gk-algebraic-dot-depth`): clean — contains only canonical proof/verifier/audit/notes files (zero `.pdf`, `.tex`, `.pyc`, `__pycache__`, or stray files).
