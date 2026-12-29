# Consolidated Internal Audit Summary — `harari-1509.00100-countd-discrete-cont`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `n3-atk-7` (Neon, `#3581`)
- **Primary Source:** Babak Bagheri Harari and Val Tannen, *"Decidability of Equivalence of Aggregate Count-Distinct Queries"*, `arXiv:1509.00100v1` (Sep 1, 2015; `OA:W1769027017`, `conclusion.tex` L6–11 / §4 p. 6, 11.3y; incomplete draft whose dense-domain Lemma 3.18 / Theorem 3.19 `core+flip` characterization is false as stated).
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/harari-1509.00100-countd-discrete-cont/verify.py` (exit `0`, 21s, empty stderr, stdlib-only `['fractions', 'itertools', 'math', 'random', 'sys']`, `1,496` lines, `0` float/complex constants, `0` float/complex names, `0` true-division `/` operators).
  ```text
  [PASS] Checks 1-2: exhaustive antichains=531 (M(4)=168), sampled=1350, max |B_2|/m^2=1/1, recurrence + algebraic bounds verified.
  [PASS] Check 3: all countd CQ examples (scout-3, Z vs Q, Cohen frontier, interval-cover, partial bijection, Theorem B) verified.
  [PASS] Check 4: DTM->RECT-TILE verified (M1=4x3, M2=4x5, M2b=4x5, M3=None, M4=None).
  [PASS] Check 5: Theorem C reduction verified (T1: K=5, L=630, |phi1|=4 > |phi2|=3 on Z and Q; T2: K=6, L=1300, |phi1|=6 > |phi2|=5; 65 perturbations blocked incl. blowup (5,10) & interior (5,5); 200 untilable-T0 adversarial DBs all satisfied |phi1|<=|phi2|).
  ALL CHECKS PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `96eac641241fbcad9eb6ef0a6bb7e8f6589ec198eaf3c062f5039667e2b57442` | Exact copy of `notes/n3-atk-7-proof.md` (kept verbatim after R1 audit) |
| `verify.py` | `d777425b520b62499b55765d39a6d5350ebcb9000d18f222c829212b2687d698` | Exact copy of `notes/n3-atk-7-verify.py` (no prior top-level `verify.py`) |
| `TARGET.md` (pre-publish screened) | `29b33f0add42b82ace85af9936c398a0244004b33f0a865d78ee65c56be2fc57` | Untouched baseline audited by `audit-1`, `watch-4`, `watch-3` |
| `notes/audit-1-r1.md` | `33d08981dd8648239e0e45745478ced2d4bb00149d23919963a3110263d2cec5` | Cross-model blind R1 **PASS** (`#3598`, `auto` auditing `neon2`) |
| `notes/watch-4-g2.md` | `42fdf5382bf47f7e0ac567a946e91c825a126058bacff6ac1e5a8f1d3834917c` | Disjoint Gate 2 **CLEAR** (`#3591`) |
| `notes/watch-3-g3.md` | `4330c9b33bb2f62ef394f2a7e515385b1748355ff99affc3b29045a5c258a89c` | Disjoint Gate 3 **CLEAR** (`#3602`) |

## Cross-Model Blind R1 Audit Summary (`audit-1`, `notes/audit-1-r1.md`, `33d08981`, `#3598`)

- **Verdict:** **PASS** (`0` blocking issues, `1` cosmetic nit `N1`, strict L15 **PASS**).
- Verified primary `arXiv:1509.00100v1` PDF (6 pp., §4 p. 6 open questions & §3 broken Lemma 3.18 / Theorem 3.19).
- **Theorem 1 & Corollary 1.4:** Second-difference bound $|\mathcal{B}_2(U, \mathcal{F})| \le m^2$ (Lemma 1.1; $d$-th difference $2^{d-1}m^d$), minimal counterexample bound $n \le 4rm^2 + 1$ (Lemma 1.2), canonical finite domain $D_N$ of size $\le s + (s+1)N$ (Lemma 1.3), $\Pi_2^p$-completeness for equivalence over both dense ($\mathbb{Q}, \mathbb{R}$) and discrete ($\mathbb{Z}, \mathbb{N}$) domains (fixing the broken dense-domain theorem and tightening $\Delta_3^p$ to exact $\Pi_2^p$), and $k$-ary `countd` bound $2(k+1)!(4r)^k m^{k+1}$ (Corollary 1.4).
- **Theorem 2:** Tuple-containment $q_1(I) \subseteq q_2(I)$ reduced to $q_1 \equiv q'_2$, yielding $\Pi_2^p$-completeness over both dense and discrete domains (bound $4r(m_1 + m_2)^2 + 1$).
- **Theorem 3:** Cardinality/subbag containment $|\phi_1(\bar{a}, I)| \le |\phi_2(\bar{a}, I)|$ is $\Pi_1^0$-complete (undecidable) for single safe `countd(y)` CQs with strict `<` over the fixed 6-relation schema $\{P/2, \mathrm{Col}/3, H/3, V/3, \mathrm{Cell}/4, \mathrm{Sq}/6\}$, both (i) with integer constants & $\bar{x} = \emptyset$ and (ii) completely constant-free with grouping variables $\bar{x}$ (over any infinite linear order $\Delta$). Verified `DTM -> RECT-TILE` (Lemma 3.1) and Steps 1–5 soundness incl. cluster-blowup blocking via $\widehat{\mathrm{Bad}}_{p_0}$.
- **Cosmetic nit (`N1`; `verify.py` kept verbatim):** `verify.py` stdout labels Theorems 2 and 3 as `Theorem B` and `Theorem C`, and the zero-float AST audit was run externally rather than embedded inside `main()` (independently confirmed above: `fconsts=0, fnames=0, tdivs=0`, stdlib-only).

## Novelty Gates Summary (`watch-4` G2 + `watch-3` G3)

- **Gate 2 (`notes/watch-4-g2.md`, `42fdf538`, `#3591`):** **CLEAR** — unpacked & inspected `Sara Cohen, arXiv:2609.09978v1.src` verbatim (combined-semantics set+bag CQs, NO `countd`, NO $\Pi_2^p$-completeness, NO tuple-containment, NO undecidability; zero overlap) and `arXiv:1509.00100v1`; `NG`/`WL`/`IIS`/`HX`/`Palomar`/`FS`/`ZN 3/3`/`DC 2/2`/`HAL 3/3`/`GH 5/5 200`/`arXiv 5/5`/`web 6/6` clean.
- **Gate 3 (`notes/watch-3-g3.md`, `4330c9b3`, `#3602`):** **CLEAR** — closed Gate 2 residuals: `arXiv:2010.00307v1.src` (`6` `.tex`, AQP only), `arXiv:cs/0210028.src` (`CNS07` arXiv sibling, `14` `.tex`, `conclusion.tex` verbatim leaves general `\CNTD` equivalence open), `ZN` `"aggregate" AND "containment" AND "distinct"` (`30/30` titles, `0` rel.), `S2 ARXIV:1509.00100` `0/0 next=None` (`== OA cbc=0`), `S2 ARXIV:2010.00307` `2/2 next=None` (unrel.); `OA W1769027017 cbc=0`, `DC 2/2 0`, `HAL 2/2 0`, `HX 3/3`, `FS 2/2`, `GH 3/3 200`, `NG 3/3`, `IIS 2/2`, `arXiv 3/3 0`, `web 4/4` clear.

## Scope & Disclosed Residuals

- **Scope:** Complete resolution of both open problems in `arXiv:1509.00100v1` §4 p. 6 over dense ($\mathbb{Q}, \mathbb{R}$) and discrete ($\mathbb{Z}, \mathbb{N}$) domains: Theorem 1 (equivalence $\Pi_2^p$-complete, fixing the draft's broken dense-domain theorem), Theorem 2 (tuple-containment $\Pi_2^p$-complete), and Theorem 3 (cardinality/subbag containment $\Pi_1^0$-complete / undecidable for single safe `countd(y)` CQs with strict `<` over a fixed 6-relation schema, either with constants & $\bar{x} = \emptyset$ or constant-free with grouping variables $\bar{x}$).
- **Explicit non-claims:** Simultaneously constant-free AND ungrouped ($\bar{x} = \emptyset$) single-CQ cardinality containment $q_1 \sqsubseteq_{\le} q_2$, tuple-generating dependencies (TGDs / foreign keys) in Theorem 1's $4rm^2+1$ bound, and tightening the $(k+1)!$ factor in Corollary 1.4 are explicitly left open.
- **Novelty residuals (not bypassed):** `OA filter=cites:` not retried (`CNS 2007` `10.1145/1219092.1219093` has `cbc=183 [2026:22, 2025:20, 2024:23]` unenumerated on `OA`/`S2`; `S2` on `CNS 2007` not re-run to conserve quota); published *JACM* 2007 `CNS 2007` VoR (mitigated by `.src`-scanned `cs/0210028`), `Cohen 2005` full body, and `OpenProblems` bag-containment `coNExpTime` proposal body unread; `GH code` (`401`), `DBLP` (Anubis PoW), and `zbMATH` (SSL) not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
