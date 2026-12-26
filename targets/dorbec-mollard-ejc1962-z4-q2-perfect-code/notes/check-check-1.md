# Gate 1 Independent Check — `dorbec-mollard-ejc1962-z4-q2-perfect-code`

**Reviewer:** `check-1`
**UTC:** `2026-12-26T02:32:10Z`
**Verdict:** **`PASS`** *(Theorem 1, Corollary 2, symmetry breaking, and all `2,221` pure-LRUP steps in `certificate.lrup` are independently verified airtight. One trivial 1-sentence justification fix is needed in `PROOF.md:40` — plus `TARGET.md:42` heading polish — before sending to blind Pro audit so Pass 1 does not bounce `NEEDS_FIX`.)*

## 1. Layout, Dedup, Hygiene, and Primary Source

- **Layout:** `TARGET.md` (49 lines), `PROOF.md` (113 lines), `verify.py` (396 lines), `certificate.lrup` (`302,051` B = `294.97 KiB`, SHA-256 `9d53826a9c1942c4c8c3e9b31adc58edbf9d7e627cca3faea391bc2e92f0cf34`), `notes/novelty-scout-1.md` present; `CONTESTED.md` absent; `0` `__pycache__` / `*.pyc`.
- **Dedup:** `ls targets/` and `grep INDEX.md RESULTS.md` show zero collision.
- **YAML / prose hygiene:** `tools/gen_index.parse_target_md` succeeds (`status: candidate`, `owner: scout-1`, `outcome: proved`, flat `source:` string with `FM_ESCAPED_QUOTE: False`, flat `identifiers:` list `['doi:10.37236/1962', 'zbl:1081.05091', 'eudml:125584', 'emis:7016']`, `vor_url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r65`, `license: open access (Electron. J. Combin.)`). Balanced delimiters: `TARGET.md` (`dd=2`, `single_d=114`), `PROOF.md` (`dd=12`, `single_d=600`); `leaks=[]`.
- **Primary VoR PDF verified:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v12i1r65/pdf` (`HTTP 200`, `114,769` B, `9` pp., SHA-256 `007293e62d57776ceb15ba75bc951ad5bc028a28b0ba28c4e4536098d700004e` — exact match to `notes/novelty-scout-1.md`). Visually verified `page_image` of pp. 8–9 and `page_text` of pp. 1–9: Section 6 quote (p. 8), Table 1 blank entries `(4, 2)` and `(3, 4)` (p. 9; `(2, 2)` and `(3, 2)` are `−_f`), Theorem 3 (p. 3), Theorem 5 (pp. 4–5), Proposition 8 (p. 7), and dates (`Submitted: Feb 24, 2005; Accepted: Nov 22, 2005; Published: Nov 29, 2005`) all match `TARGET.md` and `PROOF.md`.

## 2. Independent Proof Audit (`PROOF.md`)

- **Step 1 (matched pair & ball CNF):** Every fiber $Q_2(p)$ holds $\le 1$ codeword; any $(p_0, c_0) \in C$ forces a unique $(p_0 + d, \bar{c}_0) \in C$, normalized WLOG to $(0, 0), (e_1, 3) \in C$. $|B_2| = 1 + 8 + 32 = 41$, $|B_3| = 41 + 88 = 129$, $516$ variables, `13,218` base clauses (`13,221` for `C1a–C2b`, `13,225` for `C3a–C3d`). Every true perfect code on $\mathbb{Z}^4 \square Q_2$ satisfies all packing clauses (on $B_3 \times Q_2$) and all covering clauses (on $B_2 \times Q_2$, since $N_{\le 1}(B_2 \times Q_2) \subseteq B_3 \times Q_2$). Soundness verified.
- **Step 2 (symmetry breaking, 7 cases):**
  - **Fix required before Pro audit (`PROOF.md:40`):** States *"no element of $Q_2(u)$ can belong to $C$ (every vertex of $Q_2(u)$ has distance $\le 2$ from $(0, 0)$)"*. That parenthetical is **false for $c = 3$**: `d((-e_1, c), (0, 0)) = [1, 2, 2, 3]`! The conclusion $Q_2(u) \cap C = \emptyset$ is completely true because for $c = 3$, **`d((-e_1, 3), (e_1, 3)) = 2`** (common neighbor $(0, 3)$, ruled out by **`(e_1, 3) \in C`**). Update that one sentence in `PROOF.md:40` before Pro audit.
  - Remaining Step 2 logic (all `210` ordered triples in $N(-e_1) \setminus \{0\}$ covered by the 96-element stabilizer $G$ acting on `C1a, C1b, C2a, C2b, C3a, C3b, C3d`, and `-2e_1` empty in Case 3) verified airtight.
- **Step 3 (pure-LRUP refutation):** All 7 cases contain zero deletions and zero RAT steps, every hint index is strictly smaller than the derived clause index, and every case derives the empty clause $\bot$.
- **Corollary 2:** $Q_4 \cong C_4 \square Q_2$ via Gray ordering $00-01-11-10-00$; covering map $\pi(x_1, x_2, x_3, y, v) = (x_1, x_2, x_3, y \bmod 4, v)$ restricts to a bijection on every 11-vertex closed radius-$1$ ball (since $y + 1 \not\equiv y - 1 \pmod 4$); $i$-periodic period-$4$ claim on $\mathbb{Z}^5$ matches Theorem 3 / Proposition 8 of `dmtcs`/E-JC paper (`Z^5 / (4Z e_i) \cong Z^4 \square C_4 \cong Z^4 \square Q_2`). Verified airtight.

## 3. Clean-Room Verifier and Finder `verify.py` Audit

- **Clean-room script:** `scratch/check_dorbec05.py` (zero floats/div/mod/pow/shifts/bitwise; independent `[-3,3]^4` ball generation, independent direct distance-$\le 1$ ball verification, independent `itertools`-based 96-element stabilizer orbit check over all `210` triples, independent array-backed pure-LRUP checker with explicit check for zero deletion tokens and valid hint ranges `[1, nxt_id - 1]`, independent `Q_4 \cong C_4 \square Q_2` check, plus SHA-256 check of `certificate.lrup`). Exit `0`, verbatim stdout:
  `DIST_U_FROM_00: [1, 2, 2, 3] DIST_U_FROM_E13: [4, 3, 3, 2]`
  `DORBEC05_CLEANROOM_OK base_cnf=13218 sym=210/210 sha=9d53826a9c19 cases=[('C1a', 13221, 238), ('C1b', 13221, 294), ('C2a', 13221, 249), ('C2b', 13221, 341), ('C3a', 13225, 358), ('C3b', 13225, 369), ('C3d', 13225, 372)]`
- **Finder's `verify.py`:** Read in full (396 lines).
  - External strict AST audit: `AST_IMPORTS: ['ast', 'sys']`, `AST_NAMES: []`, `AST_OPS: []` (zero `float`/`complex`/`Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`/`pow`/`round`/`divmod`/`/`/`//`/`%`/`**`/`<<`/`>>`/`&`/`|`/`^`).
  - Execution: `.venv/bin/python -B -W error -u targets/dorbec-mollard-ejc1962-z4-q2-perfect-code/verify.py` -> exit `0`, verbatim stdout:
    `VERIFIED C1a: axioms=13221 lrup_steps=238 derived=EMPTY` / `VERIFIED C1b: axioms=13221 lrup_steps=294 derived=EMPTY` / `VERIFIED C2a: axioms=13221 lrup_steps=249 derived=EMPTY` / `VERIFIED C2b: axioms=13221 lrup_steps=341 derived=EMPTY` / `VERIFIED C3a: axioms=13225 lrup_steps=358 derived=EMPTY` / `VERIFIED C3b: axioms=13225 lrup_steps=369 derived=EMPTY` / `VERIFIED C3d: axioms=13225 lrup_steps=372 derived=EMPTY` / `SYMMETRY_210_OF_210=OK COROLLARY_2_Q4_C4Q2=OK TOTAL_LRUP_STEPS=2221` / `ALL_CHECKS_PASSED`.

## 4. Minor Nits & G2 Residuals

- **`PROOF.md:40` (fix before Pro audit):** Cite `(e_1, 3) \in C` (`d((u, 3), (e_1, 3)) = 2`, common neighbor `(0, 3)`) for `c = 3` instead of `d((u, c), (0, 0)) <= 2`.
- **`TARGET.md:42` (polish):** `## Scope & Non-Claims` -> `## Scope and Non-Claims`.
- **G2 / Residuals:** `watch-2` is already assigned Gate 2 (no re-wake needed). `notes/novelty-scout-1.md` discloses `S2 429`, `OCv2 404`, `zbMATH` `au:dorbec au:mollard` timeout (`4` Crossref citers remain to inspect in G2).
