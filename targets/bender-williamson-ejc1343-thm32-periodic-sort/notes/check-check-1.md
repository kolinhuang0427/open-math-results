# Gate 1 Independent Verification — `bender-williamson-ejc1343-thm32-periodic-sort` (`check-1`)

**Verdict: PASS** (0 blocking defects; 0 non-blocking defects)

- **Target:** `targets/bender-williamson-ejc1343-thm32-periodic-sort/` (`owner: scout-2`, `outcome: disproved`)
- **Primary source (VoR PDF verified directly):** Edward A. Bender and S. Gill Williamson, *"Periodic Sorting Using Minimum Delay, Recursively Constructed Merging Networks"*, *The Electronic Journal of Combinatorics* **5** (1998), `#R5`, 21 pp.; `Submitted: December 6, 1996; Submitted in revised form August 25, 1997; Accepted: December 9, 1997`.
  - Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v5i1r5/pdf` to `scratch/bender98/paper.pdf`: `161,685` B, `21` pp., SHA-256 `f12b4bc7cde7281785cd118babe286b5d14530af72c01f62c058fc040c7f9bd1` (exact match to `notes/novelty-scout-2.md`).
  - OJS landing page (`v5i1r5`): `citation_doi=10.37236/1343`, `citation_date=1998`, `DC.Date.created=1997-12-09`, `DC.Date.issued=1998-01-01`; no erratum/corrigendum/retraction links found.
  - Visually inspected PDF pp. 1, 3–10, and 12 (`page_image` + `page_text`; high resolution on pp. 5–9). Confirmed:
    - Input-at-top / output-at-bottom convention (p. 3 eq. (1), p. 5 DPRS & CW $n=16$ diagrams, p. 6 Cor. 3.1.1(b), p. 12 Proof of Thm. 3.2), verified by reproducing CW$_4$ and DPRS$_4$ and checking all $65{,}536$ binary inputs sort in 4 passes.
    - Verbatim Theorem 3.2 (p. 8) and p. 9 conjecture quotes in `TARGET.md:20,24` match the VoR PDF word-for-word (*"We conjecture the nets in Theorem 3.2 are $k$-pass periodic sorters whenever $\sigma \vdash \{\alpha, \beta\}$ is alternating. This has been verified up to $|\sigma| = 16$ by computer."*).
    - Theorem 3.2 counting formula on p. 8 and proof on p. 12 confirm $l \in \lambda_j$, $r \in \rho_j$ ($l < r$) at layer $j$ from input ($j_{\mathrm{up}} = k+1-j$ up from output), with $t = 2^{5-1} = 16$ and $i = 1$ at layer $2$ ($j_{\mathrm{up}} = 5$).
    - Section 5 (p. 10) confirms the paper's $n=16$ bold-comparator example adds $c_{1:6}$ (where $6 \notin \rho_2$), not a Theorem 3.2 comparator.
- **Hygiene & dedup:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and `notes/novelty-scout-2.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions. `gen_index.parse_target_md()` clean (`status: candidate`, `outcome: disproved`, `owner: scout-2`, flat `source:`, `doi: 10.37236/1343`, canonical `vor_url`, `license:`, `identifiers: [doi:10.37236/1343]`). `## Scope and Non-Claims` present (does not contradict Thm. 4.1 or $|\sigma| \le 16$; does not claim minimality of $|\sigma|=64$). Balanced `$`/`$$` (`TARGET.md`: 166/2; `COUNTEREXAMPLE.md`: 292/16); `0` body leaks (`file://`, `notes/`, `## Literature Check`, telemetry, `\"`).

## Mathematical & Counterexample Audit (`COUNTEREXAMPLE.md`)

- **Section 1 ($\mathrm{CW}_6$ construction):** All-label-1 recursion on alternating $\alpha = \{1,3,\dots,63\}, \beta = \{2,4,\dots,64\}$ with no optional comparators yields layers $1$–$6$ matching the closed-form wire sets $W_{j,s}$ and comparator counts $32 + 16 + 24 + 28 + 30 + 31 = 161 = (6-1)2^5 + 1$. Missing optional right endpoint formula $2s + 2 + (2^{j-1}-1)2^{7-j} = 66 - 2^{7-j} + 2s$ exact. Delay is $6$ (every layer pairwise disjoint).
- **Section 2 ($N^* = \mathrm{CW}_6 \cup \{c_{29:36}\}$ in layer $2$):** Layer 2 has $16$ subnets $W_{2,s} = \{2s+1, 2s+2, 2s+33, 2s+34\}$; $\lambda_2 = \{1,3,\dots,31\}$, $\rho_2 = \{34,36,\dots,64\}$. Clearly $29 \in \lambda_2$ ($s=14$, missing $c_{29:62}$), $36 \in \rho_2$ ($s=1$, missing $c_{3:36}$), $29 < 36$, and neither touches layer-2 base comparators ($17$ disjoint comparators in layer 2, $162$ total, delay $6$). Direct merging check exact: after layer 1 ($c_{2i-1:2i}$), $u'_{29} = \min(u_{29},u_{30}) \le u_{29} \le u_{35} \le \max(u_{35},u_{36}) = u'_{36}$ for all sorted $(\alpha,\beta)$ inputs since $29,35 \in \alpha$. Also exhaustively verified on all $33 \times 33 = 1089$ sorted binary $(\alpha,\beta)$ pairs (0 swaps at $c_{29:36}$).
- **Section 3 (6-pass failure on $w$):** Weight-21 64-bit string $w$ matches the listed 1-indexed support $\{7,13,14,15,16,17,18,21,22,23,29,30,32,36,42,45,46,48,50,53,61\}$. All 6 intermediate pass outputs match `COUNTEREXAMPLE.md` character-for-character, preserving 21 ones and 43 zeros, terminating at $0^{42}101^{20}$ with inversion $(y_{43}, y_{44}) = (1, 0)$. Base $\mathrm{CW}_6$ sorts $w$ to $0^{43}1^{21}$ in 6 passes; first divergence occurs in pass 3, layer 2, where $c_{29:36}$ swaps $(1, 0)$.

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_bender98.py`, written before reading `verify.py`, pure integer/list arithmetic, exit `0`):
  `BENDER98_CLEANROOM_OK comps=162 merge_pairs=1089 first_div=(3, 2, 1, 0)`
  Independently built $\mathrm{CW}_k$ ($k=1..6$) from the recursive definition, cross-checked against closed-form $W_{j,s}$ and missing optionals, checked disjointness and comparator count, exhaustively verified merging and zero swaps of $c_{29:36}$ on all $1089$ sorted binary $(\alpha,\beta)$ pairs, matched all 6 pass traces of $N^*$, verified inversion `(43,44)`, and confirmed base $\mathrm{CW}_6$ sorts `w` with first divergence `(pass=3, layer=2, x_29=1, x_36=0)`.
- **External strict AST audit** on `targets/bender-williamson-ejc1343-thm32-periodic-sort/verify.py` (294 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 15, ['ast']), ('Import', 16, ['sys']), ('ImportFrom', 17, 'pathlib', ['Path'])]
  ```
  Spotless pure-integer arithmetic (zero floats, complex, `Decimal`, `Fraction`, `eval`/`exec`/`compile`/`__import__`, `pow`, `round`, `divmod`, `/`, `//`, `%`, `**`, `<<`, `>>`, or `AugAssign`; uses bitwise `& 1` on L92, L99, L118, L229).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/bender-williamson-ejc1343-thm32-periodic-sort/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  AST_SELF_AUDIT=PASS
  CW6_RECURSIVE_EQ_CLOSED=PASS (161 base comparators, delay 6)
  THM32_MEMBERSHIP_AND_DELAY6=PASS (162 comparators, c_{29:36} in layer 2)
  MERGE_NOOP_DIRECT_CHECK=PASS
  EXT_6PASS_WITNESS=FAILS_TO_SORT (output 0^42 1 0 1^20, inv at (43,44))
  BASE_CW6_6PASS_ON_WITNESS=SORTED (first_diff_pass=3)
  ALL_CHECKS_PASS
  ```

## Gate 2 Notes (for `watch-4`, already assigned)

- Check `zbMATH Open API` (`an:0884.68041` timed out for `scout-2`; retry politely) and `tools/novelty_grep.py`, plus `10.1016/j.tcs.2008.12.021` (optimal conclusive sets) / `10.1016/j.tcs.2016.05.038` / Kutyłowski–Loryś–Oesterdiekhoff / Gebala / Karpiński / Iwama / Chung–Ravikumar literature for any Theorem 3.2 discussion. Do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
