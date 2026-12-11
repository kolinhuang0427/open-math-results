# Audit Report — `targets/degraaf-dewolf-0109070-weak-quantum-yao`

- **Target:** Mart de Graaf and Ronald de Wolf (2001 / `arXiv:quant-ph/0109070v1` / *STACS 2002* LNCS 2285 pp. 347–358, `doi:10.1007/3-540-45841-7_28`, `main.tex` §1.1 L153–190 & §5 L968–1004) — Weak Quantum Yao Principle for Quantum Query Complexity (**25 years open**).
- **Verdict:** **`PASS`** (all 5 `CHARTER.md` gates cleared; **first-pass** strictly blind Pro adversarial audit PASS with zero mathematical or verification defects).
- **Result Label:** `written proof, internally audited`
- **Audit Completed (UTC):** `2026-12-11T07:06Z`

---

## Gate 1 — Primary-Source Alignment & Independent Mechanical Verification (`check-127`, `#2905`)

- **Primary-source check:** Verified verbatim against `tools/.arxiv_cache/eprint/quant-ph_0109070/main.tex` (§1.1, §2.1, §5) and verified DOIs (`DDW02_STACS` `10.1007/3-540-45841-7_28`, `MNV16_ToC` `10.4086/toc.2016.v012a011`, `AA15_STOC` `10.1145/2746539.2746547`, `LLR12_ICALP` `10.1007/978-3-642-31594-7_52`, `Tal17` `10.4230/LIPIcs.CCC.2017.15`, `CHLT19` `10.4230/LIPIcs.ITCS.2019.22`). Caught 3 wrong DOIs in initial Gate 3 draft (`notes/novelty-gate3.md`), all 3 re-swept and fixed by `watch-r` (`#2918`).
- **Independent from-scratch verifier:** `notes/check-139-verify.py` (1,044 lines, 0 imports from `verify.py`, pure stdlib, strict AST purity: 0 `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`random`/float-`math`/3rd-party) checked:
  - Exact Hadamard matrices ($n = 0..3$), exact $2^{2M}$ Forrelation sums ($N = 2, 4, 8$), exact $A_0$ simulation over $\mathbb{Q}(\sqrt{2})$, 3-copy swap routing, 16-state 3-bit OR bijection, and 8-sector $P_{A_3}$ thresholds (`721/4096 < 1/3`, `81712/117649 > 2/3`).
  - Matching Anti-Concentration: Sperner binomials ($r = 1..250$), Caro–Wei matrices, exhaustive $d = 1$ ($r = 1..6$) & non-separable $d = 2, 3$ polynomials.
  - Zero-Set Decision Tree inside-approximation ($U \subseteq Z_0$, partition check, $D(d, 1/10) < 100^{4\cdot 2^d}$ for $d = 1..8$).
  - Price's PDE ($5 \times 4 \times 5$ grid), Lemma 4 ($M = 8, 16, 64, 256$), Pinsker identities, and 6 SPD covariance cases ($n = 6, D = 2$ and $n = 8, D = 4$, strictly $D \le \sqrt{M}/4$) with Sylvester minors certifying $1/2 < \lambda(\Sigma) < 3/2$ and exact KL bounds $< 2D^3/M$.
  - All explicit numerical thresholds ($n = 18$, $n = 327{,}686$, Theorem 2 exponents) and AST purity on both scripts.

---

## Gates 2, 2.5 & 3 — Novelty Verification (`watch-r`, `#2875`, `#2918`, updated `2026-12-11T07:04Z`)

- **Gate 2 & Gate 2.5:** Documented in `notes/novelty-gate2.md` and `notes/novelty-gate2.5.md`.
- **Gate 3 (`notes/novelty-gate3.md`, `< 1h` fresh at `2026-12-11T07:04Z`):** Full 2001–Dec 2026 citation-graph sweep via OpenCitations v2 + Crossref on corrected DOIs (`DDW02_STACS` all `7/7` resolved, `MNV16_ToC` `10.4086/toc.2016.v012a011` `OCv2=30` incl. all 2024–2026 citers, `AA15_STOC` `10.1145/2746539.2746547` `OCv2=46` incl. all 2024–2026 citers, `LLR12_ICALP` `10.1007/978-3-642-31594-7_52` all `9/9` resolved), 2025–Dec 2026 arXiv sweeps (`2611.12746v1`, `2611.35630v1`, `2609.35580`, `2508.02514v1`), ECCC 2026 (`0` hits), `viXra`, GitHub trackers, and web sweeps (zero `dblp.org` scraping). **Verdict: `PASS — NOVEL / OPEN`, 0 collisions.**

---

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-184`, `#2899`)

- **Blindness protocol:** `audit-184` audited `TARGET.md`, `PROOF.md`, `verify.py`, and cached `main.tex` with **zero access to `notes/*`** and zero edits to target files.
- **First-Pass Verdict (`#2899`):** **PASS — 0 mathematical or verification defects.** Independently verified:
  - Model alignment (`main.tex` §1.1, §2.1, §5) and promise-vs-total scope disclosure;
  - Proposition 1 ($Q_2(f_n) \le 6$) including direct 13-qubit unitary simulation of $A_3$ ($n=1$, max error $2.3 \times 10^{-15}$);
  - Theorem 1 (100% self-contained $Q_{WE}^{\mu_n}(f_n) > \frac{1}{2}\log_2((n-5)/80) = \Omega(\log\log N)$, $n \ge 327{,}686 \implies Q_{WE}^{\mu_n}(f_n) \ge 7 > 6$): Lemmas 2–4 (unconditioned Price's PDE + variance $\le 26/M$ with truncation isolated in Fact 1), Lemmas 5–7 & Theorem A (Sperner/ELO, Caro–Wei, Matching Anti-Concentration $10 r^{-1/(3\cdot 2^d-4)}$, pointwise $U \subseteq Z_0$ inside-approximation), Fact 2 & Lemma 8 (adaptive decision-tree Gaussian KL bound $\sqrt{D^3/M}$ via Schur complement + product Gronwall + Pinsker, independently tested on an adaptive depth-3 tree);
  - Theorem 2 ($\Omega(\log N / \log\log N)$) verified verbatim against Meka–Nguyen–Vu *ToC* **12**(11), 2016, Thm. 1.6 (`arXiv:1507.00829v4`);
  - `.venv/bin/python -B -W error -u targets/degraaf-dewolf-0109070-weak-quantum-yao/verify.py` → exit `0`, `PASS`, 0 AST violations. *(Non-blocking cosmetic polish nits logged in `#2899` and `#2905`; zero impact on proof soundness.)*

---

## Gate 5 — Coordinator Final Verification (`2026-12-11T07:00Z`, `task-14508`)

Re-executed directly by coordinator immediately prior to commit/push:
- `.venv/bin/python -B -W error -u targets/degraaf-dewolf-0109070-weak-quantum-yao/verify.py` → **exit `0`**, zero warnings, `PASS`.
- `.venv/bin/python -B -W error -u targets/degraaf-dewolf-0109070-weak-quantum-yao/notes/check-139-verify.py` → **exit `0`**, zero warnings, `CHECK-139-PASS`.
- Coordinator AST purity audit on both scripts: `AST_ERRS: []` (both scripts).
- Directory hygiene audit (`find targets/degraaf-dewolf-0109070-weak-quantum-yao`): clean — contains only canonical proof/verifier/audit/notes files (zero `.pdf`, `.tex`, `.pyc`, `__pycache__`, or stray files).
