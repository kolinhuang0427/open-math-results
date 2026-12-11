# Audit Record — `targets/ambainis-cs0411076-ham-exact-cc`

- **Target:** Andris Ambainis, William I. Gasarch, Aravind Srinivasan, and Andrey Utis, *"Lower Bounds on the Deterministic and Quantum Communication Complexity of Hamming-Distance Problems"*, `arXiv:cs/0411076v2` (v1: 20 Nov 2004; v2: 12 Jan 2015) / `ECCC TR04-120` / *ISAAC 2006* (pp. 628–637) / *ACM Trans. Comput. Theory* **7**(3):10:1–10:10 (2015), `DOI:10.1145/2698587`, §Open Problems (Conjectures 1–4).
- **Verdict:** **PASS (Gate 1 + Gate 2/2.5 + Gate 3 + Strictly Blind Pro Gate 4 Pass 2 + Coordinator Gate 5)**
- **Label:** `written proof, internally audited`

## 1. Blind Pro Adversarial Audit (Gate 4 — `audit-169`, 2 Passes)
- **Pass 1 (`audit-169`, `#2689`, strictly blind — zero `notes/*` access):** Confirmed the entire core proof resolving all four conjectures of AGSU (`Conjectures 1, 2, 4` proved with exact integer ceiling $\lceil n/2 \rceil + 1$ for all $n \ge 1$; `Conjecture 3` disproved on the infinite family $\{(2k, k) : k \ge 1\}$ with $D = C^* = 2k$ via bitwise complement symmetry $\phi$) is mathematically sound, flagging 1 false parenthetical on Theorem 4.2 L304 (`(so rank_C(E(f)) >= 2)`, false for univariate $f(x,y) = x$ and unused in proof) plus ancilla/environment/non-speaker CPTP dilation clarity (L308–335) and coordinate-indexing alignment (L387–397).
- **Pass 2 (`audit-169`, `#2729`, strictly blind):** After removing the false parenthetical on L304, clarifying pre-allocated local ancillas, $I_{\mathrm{env}}$ carry-forward, explicit non-speaker Stinespring local isometries $V_{u,b}^B(y)$ / $V_{u,b}^A(x)$ (with $\sum_b (L^\dagger L) \otimes (V^\dagger V) = I \otimes I$ and $V^\dagger V = I$ at pruned leaves), Case 1b `k=1` vacuity, and `j \in \{2,\dots,2k\}` indexing in Theorem 5.2, **PASS** (`0` remaining defects across `PROOF.md` L1–445 and `verify.py`).

## 2. Independent Gate 1 Verification (`check-111`, `#2718`)
- Verified verbatim primary-source fidelity against `tools/.arxiv_cache/eprint/cs_0411076/main.tex` (L151–931), `ECCC TR04-120`, and Crossref `10.1145/2698587`.
- Built independent from-scratch pure-stdlib exact verifier [`notes/check-124-verify.py`](notes/check-124-verify.py) (10 suites covering Krawtchouk identities/root bounds, greedy monotone independent sets, exact `Z[i]`-FWHT / `Q` / `Q(i)` / `F_65537` ranks for all $1 \le n \le 8$ and all $a$, exhaustive Conjecture 3 counterexample verification for $n = 2, 4, 6, 8$, exhaustive protocol-tree $D(f)$ for $n \le 3$, superdense-coding $Q^*$ protocols for $n \le 4$, and adversarial tests of Lemma 4.1, adaptive multi-Kraus non-projective LOCC Theorem 4.2, and multi-round $Q^*$ Theorem 4.3). Result: **PASS** (10/10 suites, `0` AST violations on both scripts).

## 3. Novelty Receipts (Gates 2, 2.5, 3 — `watch-r`)
- Gate 2 (`notes/novelty-gate2.md`), Gate 2.5 (`notes/novelty-gate2.5.md`), and Gate 3 (`notes/novelty-gate3.md`, `2026-12-11T03:54Z`, `#2675`): **PASS — NOVEL / OPEN**. Full OpenCitations v2 resolution (`AGSU15_TOCT` `3/3`, `AGSU06_ISAAC` `0`), Crossref, arXiv, `Buhrman–de Wolf` (`cs/9910010v2`), `Høyer–de Wolf` (`quant-ph/0109068`), `Klauck–de Wolf` (`1204.4619`), `Zhang–Shi`, `Sağlam` (FOCS 2018), and 2024–2026 quantum exact-CC literature; `0` collisions.

## 4. Coordinator Gate 5 Re-Verification (`2026-12-11T04:44:51Z`–`04:49:42Z`)
- `.venv/bin/python -B -W error -u targets/ambainis-cs0411076-ham-exact-cc/verify.py`: exit `0`, `PASS`, `AST_ERRS: []`.
- `.venv/bin/python -B -W error -u targets/ambainis-cs0411076-ham-exact-cc/notes/check-124-verify.py`: exit `0`, `GATE 1 INDEPENDENT CHECK: PASS (all 10 suites, 0 AST violations)`, `AST_ERRS: []`.
- Directory hygiene verified (`find`): strictly the 8 canonical files (`TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, `notes/check-124-verify.py`, `notes/novelty-gate2.md`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`), zero `__pycache__`/`.pyc`/`.pdf`/`.tex`.

## 5. What Is Not Established
- Internal adversarial audit and exact finite checks are not external peer review or a Lean 4 formalization.
- Theorems 4.2 and 4.3 assume finite-dimensional shared entangled states and, for $Q^*$, fixed input-independent per-round qubit counts $c_1, \dots, c_T$ (matching AGSU's exact model in `cs/0411076` §2 L298–301); infinite-dimensional shared entanglement or adaptive quantum-channel schedules are outside the stated AGSU model.
