# Blind Audit Report: `csanyi-hajnal-nagy-ejc5697-gyarfas-staircases` (Pass 2 — Final)

- **Target directory:** `targets/csanyi-hajnal-nagy-ejc5697-gyarfas-staircases/`
- **Audited files:** [TARGET.md](TARGET.md), [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), [verify.py](verify.py) (confirmed no `PROOF.md` present)
- **Primary published source verified:** János Csányi, Péter Hajnal, and Gábor V. Nagy, *"On the staircases of Gyárfás"*, *The Electronic Journal of Combinatorics* **23(2)** (2016), #P2.17 (`doi:10.37236/5697`; published `2016-04-15`; compiled VoR PDF `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i2p17/pdf`, 10 pp., `318,293` bytes, SHA-256 `28f7a62a6976185655aeff00c5b41310424a34062cabbecac1eed282e4547885`).
- **Pass-1 Verdict:** `NEEDS_REVISION` (`2` blockers, `3` nits).
- **Pass-2 Verdict:** **`PASS`** (`0` blockers, `0` nits).

---

## Pass-2 Summary

Both **Pass-1 blockers** and all **three Pass-1 nits** have been cleanly and completely resolved with **zero regressions**:

- **Mathematics:** The explicit $10 \times 13$ binary matrix $M \in \{0, 1\}^{10 \times 13}$ in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) satisfies $10 < 13 < \lfloor \frac{5}{2} \cdot 10 \rfloor - 1 = 24$ and $\operatorname{st}_0(M) = \operatorname{st}_1(M) = 10 < 11 = \lceil (2 \cdot 10 + 13 - 2)/3 \rceil = \operatorname{st}(R^{(10, 13)})$, providing an elementary, solver-free refutation of Csányi, Hajnal, and Nagy's conjecture in *E-JC* **23(2)** #P2.17 (Section 1, p. 3; Section 3, Construction 9, Claim 10, Corollary 11, p. 6).
- **Primary-source alignment & hygiene:** All raw TeX source filename, tarball, and line-number references are completely gone across [TARGET.md](TARGET.md), [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), and [verify.py](verify.py); the compiled *E-JC* **23(2)** #P2.17 VoR PDF (`318,293` B, 10 pp., SHA-256 `28f7a62a...`, no CC BY badge) is cited directly with exact VoR environment numbering throughout.
- **Mechanized verification:** Updated [verify.py](verify.py) (`sha8=7d8aa241`, `429` lines, `14,264` bytes, `3,329` AST nodes) passes dual-seed execution (`PYTHONHASHSEED=1,2`) with `RC=[0, 0]`, `0`-byte stderr, byte-identical stdout (`DET=True`), hardened `ast_self_audit()`, `7` exact integer floor/ceiling `//` operations (zero silent truncation bugs), and `0` bytecode cache directories.

---

## Pass-1 Resolution Verification

| Item | Pass-1 Finding | Pass-2 Verification | Status |
| :--- | :--- | :--- | :--- |
| **Blocker 1** | `20` raw TeX source filename/line-number references across [TARGET.md](TARGET.md), [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), and [verify.py](verify.py). | Automated scan confirms `0` raw TeX source filename, tarball, or TeX line-number references and `0` pipeline leaks across [TARGET.md](TARGET.md) (outside exempt YAML `status:`/`owner:`), [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), and [verify.py](verify.py). | **RESOLVED** |
| **Blocker 2** | Published *E-JC* VoR PDF not cited/diffed ([COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) L10 disclaimer) and `arXiv v1` Theorem 2 collided with VoR Theorem 2 ($\frac{5}{6} n - \frac{7}{12}$, p. 3). | [TARGET.md](TARGET.md) L10–12 & L26 and [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) L4 & L10 now cite the compiled *E-JC* **23(2)** #P2.17 VoR PDF (`318,293` B, 10 pp., SHA-256 `28f7a62a6976185655aeff00c5b41310424a34062cabbecac1eed282e4547885`, no CC BY badge) directly; obsolete unverified disclaimer removed; all environment numbers match the VoR (Conjecture 1 p. 2, Theorem 2 p. 3, Theorem 5 p. 4, Construction 6 / Claim 7 / Theorem 8 pp. 4–6, Construction 9 / Claim 10 / Corollary 11 p. 6) across [TARGET.md](TARGET.md), [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), and [verify.py](verify.py) (L9, L10, L329). | **RESOLVED** |
| **Nit 1** | Harden `ast_self_audit()` in [verify.py](verify.py) (`"pow"`, `alias.asname`, `open(__file__)`). | [verify.py](verify.py) L32–80 now forbids `"pow"` and `"random"` (plus `"bytes"`, `"bytearray"`, `"chr"`, `"ord"`, `"argv"`), asserts `alias.asname is None`, and asserts `open()` is called exactly once with first argument `__file__`. | **RESOLVED** |
| **Nit 2** | Escaped `\"near-square\"` markdown artifact in [TARGET.md](TARGET.md) and [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md). | Replaced with exact VoR typographic quotes `“near-square”` in both [TARGET.md](TARGET.md) L28 and [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) L24. | **RESOLVED** |
| **Nit 3** | Clarify strict bound `L = 10` in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) Section 4 SAT remark. | [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) L96 now explicitly states: *"(where $L = 10$ encodes the strict upper bound $\operatorname{st}(M) < 10$, i.e., no $10 \times 13$ binary matrix with $\operatorname{st}(M) \le 9$)"*. | **RESOLVED** |

---

## Full Verification Checklist (Pass 2)

### 1. Primary-Source Alignment (*E-JC* **23(2)** #P2.17 VoR PDF)

- **Compiled VoR PDF verified (pp. 1–10):** `ejc_v23i2p17.pdf` (`318,293` bytes, SHA-256 `28f7a62a6976185655aeff00c5b41310424a34062cabbecac1eed282e4547885`).
- **Bibliographic metadata:** *On the staircases of Gyárfás*, János Csányi, Péter Hajnal, and Gábor V. Nagy, *The Electronic Journal of Combinatorics* **23(2)** (2016), #P2.17, `doi:10.37236/5697`, published `2016-04-15`, MSC 05D10 — exact match with VoR p. 1.
- **License:** Visually verified VoR p. 1 (`page_image`) and p. 10: no CC BY footer appears on the VoR PDF; [TARGET.md](TARGET.md) L12 accurately states *"E-JC Diamond Open Access (author-retained copyright, pre-2018 policy; no CC BY badge printed on VoR PDF)"*.
- **Verbatim quotes & environment numbers:** Section 1 definitions (p. 2), Conjecture 1 (p. 2), Section 1 conjecture paragraph (p. 3), Theorem 2 (p. 3), Theorem 5 (p. 4), Section 3 small-dimension validation remark (p. 4), Construction 6 / Claim 7 / Theorem 8 (pp. 4–6), Construction 9 / Claim 10 / Corollary 11 (p. 6) — all verified exact.

### 2. Counterexample & Proof Audit ([COUNTEREXAMPLE.md](COUNTEREXAMPLE.md))

- **Hypotheses & target bound:** $(n, N) = (10, 13)$ satisfies $10 < 13 < \lfloor \frac{5}{2} \cdot 10 \rfloor - 1 = 24$, with conjectured bound $\lceil (2 \cdot 10 + 13 - 2)/3 \rceil = 11 = \operatorname{st}(R^{(10, 13)})$ (VoR Construction 9 / Claim 10 / Corollary 11, p. 6).
- **Exact matrix, DP tables, and witnesses:** Byte-for-byte match verified between all three printed tables (`M`, `d_0`, `d_1`) in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and `RAW_M`, `RAW_D0`, `RAW_D1` in [verify.py](verify.py). Independent bottom-up DP, memoized DAG DFS, and topological DAG checks all confirm $\operatorname{st}_0(M) = \operatorname{st}_1(M) = 10 < 11$, all `260` DP cells exact, both length-$10$ witnesses (`1`-indexed and `0`-indexed) valid, Theorem 5 consistency ($20 \ge 17$), all `4` symmetries `(10, 10)`, adjacent-only `(9, 9)`, turn-bounded `[(0, 9, 9), (1, 10, 10), (2, 10, 10), (3, 10, 10), (4, 10, 10)]`, and `130/130` single-cell flips raising $\operatorname{st}$ to $\ge 11$.
- **Prior art:** OpenCitations v2 = `0` citations, Crossref = `0` citations, web literature checks (2016–2026) confirm no prior published refutation (`0` OpenAlex credits).

### 3. Mechanized Verification, Exact Integer Division Audit & Hygiene ([verify.py](verify.py))

- **File identity & receipt alignment:**
  - `targets/csanyi-hajnal-nagy-ejc5697-gyarfas-staircases/verify.py`: SHA-256 `7d8aa24167c077a3b6caa56db2f382dac9ffb7cfc42304ff9ff52457a3f7ff8e` (`sha8=7d8aa241`), `429` lines, `14,264` bytes, `3,329` AST nodes.
  - Matches receipts in both [TARGET.md](TARGET.md) L51 (`7d8aa241`, `3329` AST nodes, `429` lines) and [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) L5 (`7d8aa24167c077a3b6caa56db2f382dac9ffb7cfc42304ff9ff52457a3f7ff8e`, `3329` AST nodes, `429` lines).
- **Independent dual-seed execution** (`.venv/bin/python -u -B -W error` with `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`):
  - `RC=[0, 0]`, `0`-byte stderr, byte-identical stdout (`DET=True`):
    - `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=3329`
    - `SUITE_CSANYI_COUNTEREX=PASS st=(10,10)<11 cells=260 witnesses=2 syms=4 adj=(9,9) turns=[(0, 9, 9), (1, 10, 10), (2, 10, 10), (3, 10, 10), (4, 10, 10)] flips_to_11=130/130`
    - `ALL_CHECKS_PASSED`
- **AST & purity audit:** Imports strictly `ast`, `signal`, `sys` (zero aliases); zero `ImportFrom`; zero `/`, `**`, `pow`, `float`, `complex`, `random`, `eval`, `exec`, `compile`, `input`, `sys.argv`; exactly `1` `open(__file__)` call (L28); `signal.alarm(30)` active (L24); hardened `ast_self_audit()` present; `0` bytecode cache directories created; no tautological stubs.
- **Line-by-line audit of all `7` integer floor-division (`//`) operators (all exact, zero truncation bugs):**
  1. **L317:** `assert R < C < ((5 * R) // 2) - 1` — exact mathematical floor $\lfloor 5R/2 \rfloor - 1 = 24$ for $R = 10$.
  2. **L318:** `assert ((5 * R) // 2) - 1 == 24` — exact mathematical floor $\lfloor 5 \cdot 10/2 \rfloor - 1 = 24$.
  3. **L319:** `conj_bound = (2 * R + C - 2 + 2) // 3` — exact ceiling identity $\lceil (2R + C - 2)/3 \rceil = \lfloor (2R + C)/3 \rfloor = 11$.
  4. **L330:** `ceil_half = (R + 1) // 2` — exact ceiling identity $\lceil R/2 \rceil = \lfloor (R + 1)/2 \rfloor = 5$.
  5. **L331:** `a_r = (C - R + 2) // 3` — exact floor $\lfloor (C - R + 2)/3 \rfloor = 1$ (VoR Construction 9, p. 6).
  6. **L332:** `b_r = (C - R - 1 + 2) // 3` — exact ceiling $\lceil (C - R - 1)/3 \rceil = \lfloor (C - R + 1)/3 \rfloor = 1$ (VoR Construction 9, p. 6).
  7. **L354:** `assert st0_dp + st1_dp == 20 >= ((R + 1) // 2) + C - 1` — exact ceiling $\lceil R/2 \rceil + C - 1 = 17$ (VoR Theorem 5, p. 4).
- **Document hygiene:** Balanced LaTeX math delimiters in [TARGET.md](TARGET.md) (`2` display, `90` inline) and [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) (`8` display, `242` inline); zero raw TeX source references, zero absolute user paths, zero URI-scheme links, zero stray mention handles, and zero pipeline leaks across all audited files.
