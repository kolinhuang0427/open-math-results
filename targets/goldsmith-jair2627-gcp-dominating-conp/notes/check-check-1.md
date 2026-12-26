# Gate 1 Independent Verification — `goldsmith-jair2627-gcp-dominating-conp`

- **Verifier:** `check-1` (Flash independent verifier, `gemini-flash-next`)
- **Timestamp (UTC):** `2026-12-26T03:43:03Z`
- **Verdict:** **`PASS`** (zero blocking defects, zero nits; spotless proof and verifier)
- **G2 status:** `watch-1` already assigned Gate 2 novelty check (do not re-wake).

## 1. Layout, Dedup & Hygiene

- Present: `TARGET.md` (`44` L), `PROOF.md` (`126` L), `verify.py` (`461` L), `notes/novelty-scout-4.md` (`54` L).
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc`.
- Dedup clean: `goldsmith-9809002-easy-census-nonscalable` and `befgmr-0906.4431-*` are unrelated papers.
- `tools/gen_index.parse_target_md` passed: `status: candidate`, `owner: scout-4`, flat `source:` string with zero `\"`, flat `identifiers:` list (`doi:10.1613/jair.2627`, `jair:10577`, `arxiv:1401.3453`), `## Scope and Non-Claims` present.
- Math delimiters balanced (`TARGET.md`: `dd=0`, `single_d=36`; `PROOF.md`: `dd=18`, `single_d=764`). Leak check returned only `'429'`, which is the journal page number (`pp. 429-430`), not a rate-limit leak.

## 2. Primary Source & Verbatim Statement Check

- OA VoR PDF downloaded to `scratch/goldsmith08/paper.pdf` (`HTTP 200`, `231,717` B, `30` pp., SHA-256 `9f856437c89e68580c0c128a0beb3831aa6a679ecd14f66292a1d206396dc8cc`, exact match to `TARGET.md` and `notes/novelty-scout-4.md`).
- Inspected `page_text` pp. 1, 4–8, 22–23 and `page_text` + `page_image` pp. 27–28 (= journal pp. 403, 406–410, 424–425, 429–430):
  - Header & license (p. 1): `Submitted 07/08; published 11/08`, `© 2008 AI Access Foundation. All rights reserved.`
  - Verbatim §7 pp. 429–430 (= PDF pp. 27–28) statement confirmed word-for-word: **Proposition 13** (*"The problems `DOMINATING OUTCOME` and `EXISTENCE OF DOMINATING OUTCOME` restricted to consistent GCP-nets are in $\mathrm{coNP}$."*) and conjecture (*"We do not know if the bounds in Proposition 13 are tight, that is, whether these two problems are coNP-complete. We conjecture they are."*), plus §8 p. 430 cross-reference.
  - Definitions 1, 2, 4, 5 (pp. 406–407, incl. empty disjunction $p^- \equiv \bot$ as used in Proposition 1 p. 407 and conjunctive form), formula-based size (§2, p. 408), promise-problem convention (§3.1, p. 410), and Definition 9 / Lemma 9(1)–(4) (pp. 424–425) all match `TARGET.md` and `PROOF.md` exactly.
  - `TARGET.md` `Scope and Non-Claims` accurately discloses remaining §8 open problems, bounded-parent / conjunctive-form *CP-nets* vs. *GCP-nets*, and the promise-problem convention.

## 3. `verify.py` Audit & Clean-Room Verification

- Strict external AST audit of `targets/goldsmith-jair2627-gcp-dominating-conp/verify.py`: `AST_IMPORTS: ['ast', 'sys']`, `AST_NAMES: []`, `AST_OPS: []` (zero floats, divisions, modulo, exponentiation, shifts, or bitwise operations).
- Ran `.venv/bin/python -B -W error -u targets/goldsmith-jair2627-gcp-dominating-conp/verify.py` -> exit `0`, verbatim stdout:
  - `AST_SELF_AUDIT=PASS nodes=3904`
  - `CP_NET_CONSTRUCTION_OK cases=12 muts_rejected=2`
  - `CONJ_GCP_MAX3PARENTS_OK cases=8`
  - `ALL_CHECKS_PASSED`
- Independent zero-float clean-room verifier `scratch/check_goldsmith08.py` (3-color DFS cycle detection + direct Lemma 9(4) reverse-BFS verification on every sink; Theorem 1 across $n = 0, 1, 2, 3$ incl. `n2_00`, `n2_11`, `n2_xor`, `n2_eq`, `n2_unsat`, `n3_111`; Theorem 2 incl. complementary-literal $\ell_1 = \neg\ell_2$, $\ell_1 = \neg\ell_3$, duplicate-literal clauses, and $m = 4$ 16-variable direct $y = 0$ sink check) -> exit `0`, verbatim stdout:
  - `THM1_CLEANROOM_OK cases=12`
  - `THM2_CLEANROOM_OK cases=6`
  - `GOLDSMITH08_CLEANROOM_OK`

## 4. Hand-Audit of `PROOF.md`

- **Theorem 1 ($C_{\mathrm{CP}}(\phi)$, consistent propositional CP-nets):** Self-exclusion, local consistency/completeness ($p^-(v) \equiv \neg p^+(v)$), partition $S_0 \sqcup S_1 \sqcup S_2 \sqcup S_3$, strict potential $\Phi : \{0, 1\}^{2n+3} \to \{0, \dots, 3n+5\}$ across every flip, $n = 0$ base cases ($\top, \bot$), exact characterization $\mathrm{ND} = \{\alpha^*\} \cup \{((0,\tau),(0,\tau),0) : \tau \models \phi\}$, and Lemma 9(4) equivalence are all completely sound.
- **Theorem 2 ($C_{\mathrm{conj}}(\phi)$, conjunctive-form monotone $\le 3$-parent GCP-nets):** Self-exclusion, parent count $\le 3$ (even explicit tables have size $\le 8$), dropping contradictory $\neg\ell_{j,1} \land \neg\ell_{j,2}$ when $\ell_{j,1} = \neg\ell_{j,2}$, Hamming-weight acyclicity ($p^- \equiv \bot$), $\gamma(y) = 1 \implies \gamma = \alpha^*$, downward induction for $\gamma(y) = 0$ forcing $g_m = \dots = g_1 = x_0 = 0$ and $c_j = 0$, exact non-dominated outcome count $1 + \sum_{\tau \models \phi} 2^{|\{j : \tau \models (\ell_{j,1}\lor\ell_{j,2})\land\ell_{j,3}\}|}$, and Lemma 9(4) equivalence are all completely sound.

## 5. Residuals for Gate 2 / Gate 3

- `OpenAlex` skipped (cooldown until `~2026-12-26T04:40Z`); `DBLP` and `ECCC` skipped.
- Per `notes/novelty-scout-4.md`, Gate 2 should retry `zbMATH Open API` (`502`/timeout) and check remaining `arXiv`/`S2` residuals (`1107.0023`, `1309.6817`, `1507.08559`, `1801.03968`, `2401.10938`, `Malizia18`, `SikdarAX17`, `RauerBHT26`, `EiterW17`, `WilsonT11`, `AIJ` 2022/2023/2025).
