# Independent Check Report — `check-3` (`beyersdorff-1310.7627-relssts`)

- **Checked (UTC):** `2026-12-20T21:54Z` (approximate; see board timestamp)
- **Author:** `attack-1`
- **Verdict:** **PASS** (primary-source verbatim match, proof soundness, clean-room exact verification, and author `verify.py` all pass; see 3 minor non-blocking nits and the Gate 2 / ABRW02 L2269 scope flag below).

## 1. Primary-Source Statement Match & Numbering (`arXiv:1310.7627v2`)

- Independently verified metadata via `.venv/bin/python -B tools/arxiv_fetch.py query --id-list 1310.7627 --max-results 5`: `1310.7627v2`, *Hardness measures and resolution lower bounds*, Olaf Beyersdorff and Oliver Kullmann, updated `2014-02-17`.
- Read cached `tools/.arxiv_cache/eprint/1310.7627/main.tex`:
  - Shared-counter preamble (`L1697–1712`): `\newtheorem{defi}{Definition}[section]`, all other environments (`lem`, `thm`, `corol`, `conj`, `examp`, `quest`) share counter `defi`.
  - Exact Section 3 numbering confirmed: `Definition 3.1` (`def:spaceres`, L2081–2095), `Example 3.2` (`exp:semspaceeqwhard`, L2102–2121), `Definition 3.10` (`def:spaceresprop`, L2201–2212), `Definition 3.12` (`def:treeres`, L2219–2221), `Conjecture 3.15` (`con:ss3`, L2239–2247), `Lemma 3.16` (`lem:spacetres`, L2250–2252), `Corollary 3.18` (`cor:spacetres2`, L2260–2262), `Theorem 3.20` (`thm:relssts`, L2270–2281), `Question 3.21` (`que:relssts`, L2283–2289).
  - Verbatim quotes in `TARGET.md` L25–34 and `PROOF.md` L7–13 match `main.tex` L2270–2272 and L2283–2289 word-for-word.
  - `main.tex` L2207 minor typo (`$F_i$` for `$F_{i-1}$`), `main.tex` L2249 minor typo (`\hts(T) = \peb(T) + 1` inverted from `\ts = \hd + 1`), and `main.tex` L1990 loose parenthetical (`min-leaf-dist(v) <= k` strictly weaker than Horton–Strahler) are all handled accurately by `PROOF.md`.
- **`CHARTER.md` L15 & ABRW02 flag (for Gate 2 `watch-1` / Audit):**
  - The proof settles the **full** headline question *"Is the factor $3$ in Theorem 3.20 (`thm:relssts`) optimal?"* for all $F \in \mathcal{CLS}$ (not a partial case or numerical record), while explicitly disclosing Item 1 ($\forall F \in \mathcal{USAT}: \mathrm{rs}(F) = \mathrm{ss}(F)$?) and $k=4$ counterexample existence as open.
  - Note: `main.tex` L2269 states *"the two measures are the same up to the factor $2$, as shown by \cite{AlekhnovichBRW02}... Our factor is $3$, due to the integration of clause-removal and inference."* `PROOF.md` does not discuss L2269 directly (it cites "without Tarsi's lemma"). Gate 2 (`watch-1`) must verify whether ABRW02's factor-2 bound already holds verbatim under BK's integrated-erasure `semspace`/`resspace` definitions (`CHARTER.md` L15).

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Lemma 1** (read-once tree for $(1,1)$-bounded UNSAT CNFs, $\mathrm{hd}(H) \le \lfloor \log_2 c(H) \rfloor$): Sound. Pure-literal, tautological-resolvent, and non-tautological DP elimination cases all preserve literal uniqueness and read-once leaf replacement; $2^{\mathrm{hts}(T)} \le |\mathrm{lvs}(T)| \le c(H)$.
- **Lemma 2 & Corollaries 2.1–2.2** (tree lifting, branching combination, implicate lifting): Sound. Monotonicity of $\oplus$, non-clashing check with $L_\varphi$, and primality forcing $D' = D$ are complete.
- **Lemma 3** (in-memory tree pebbling, simultaneous $\le h$ and separate $\le h+1$ extra slots): Sound. Ordering $h_1 \ge h_2$ ensures $h_1 \le h, h_2 \le h - 1$; $R \notin S_{q-1}$ holds since $x \in R_1 \setminus R$, $\bar{x} \in R_2 \setminus R$, and $R \notin M \cup P$.
- **Theorem 1** ($\mathrm{hd}(F) \le \lfloor c(F)/2 \rfloor$, $\mathrm{ts}(F) \le \lfloor c(F)/2 \rfloor + 1$): Sound. Base cases $k = 1, 2, 3$ (incl. $3 \cdot 2^{|V|-2} < 2^{|V|}$ unit-clause argument), Case 1 ($\deg(v) \ge 3$ split, even/odd parity check), Case 2 ($(1,1)$-bounded via Lemma 1 + $k < 2^{\lfloor k/2 \rfloor + 1}$ for $k \ge 4$), and `sec:extmeasures` extension all hold.
- **Lemma 4 & Theorem 2** ($\mathrm{rs}(F) \le \max(1, \lfloor \frac{5}{2} \mathrm{ss}(F) \rfloor - 2)$; $\mathrm{rs}_{\mathrm{sep}}(F) \le \lfloor \frac{5}{2} \mathrm{ss}(F) \rfloor - 1$): Sound. Truncation + no-op removal + inference merging yield $c(F_{i+1}) \le k - 1$ after every inference; subsumption invariant implies $M_i \models F_i$; peak $k + (k-2) + \lfloor k/2 \rfloor = \lfloor \frac{5}{2} k \rfloor - 2 < 3k - 2$ for all $k \ge 2$.
- **Lemma 5** (unique full-support prime implicate $D = \mathrm{pure}(M)$): Sound, including $D = \bot$ and $c(M) = 4$ specialization.
- **Lemma 6** (unit clause for $\mathrm{hd}=1$ w/o $\bot$; $(1,1)$-variable DP reduction for 4-clause $\mathrm{hd}=1$ MUS): Sound. Both Case I and Case II (`U'`, `U''` MUS preservation via non-subsumption) hold.
- **Theorem 3** ($\mathrm{ss}(F) \le 4 \implies \mathrm{rs}(F) \le 6$): Sound. Case A ($c(M_i) \le 3$, peak $3+2+1=6$) and Case B ($c(M_i) = 4$, deduplicated prime implicates, at most one $\mathrm{hd}=2$ placed first by Lemma 5, Subcase 3a dropping to $M'_i$ of size $\le 3$, Subcase 3b applying Lemma 6(2) with both $R \notin M_i \cup P_2$ and $R \in M_i \cup P_2$ valid single `def:spaceresprop` steps, peak $5+1=6$) cover all cases (including if $M_i$ becomes UNSAT so $\widehat{D}_1 = \bot, m'=1$).

## 3. Clean-Room & Author Mechanical Verification (Zero Float)

- **Clean-room script** (`scratch/clean_check_relssts.py`, written before reading author's `verify.py`, run via `.venv/bin/python -B -W error -u`): exit `0`, printed:
  `CLEAN-ROOM RELSSTS CHECK: ALL PASSED (n<=2=162, lem5=2678 [hd2=16], ro=84, mus=56 [lem6_rand=9], exp32_pk=5/sep=6/thm3=5, 3b_pk=5/3b_in_pk=5, k5_pk=7)`.
  Also verified: exact integer identities for $k \in [2, 2000]$ and $k < 2^{\lfloor k/2 \rfloor + 1}$ for $k \in [4, 2000]$; L1990 counterexample tree with $\mathrm{hts}(T) = 3$ and $\max_v \min_{\ell} d(v, \ell) = 2$.
  *(Note: in our clean-room test fixture `sem_3b`, `D3_3b` was not forced into slot 3, so `Subcase 3b` was checked via author's `verify.py` L1445–1466 and hand-verified line-by-line.)*
- **Author `verify.py`** (`.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-relssts/verify.py`): exit `0`, printed `PASS`.
  - Audited all 1,494 lines: AST self-audit enforces 0 float literals, 0 `/`, 0 `math`/`float` imports/calls; `verify_res_tree`, `verify_semantic_seq`, and `verify_res_seq` independently check every step with no tautologies or cheating. `exact_r_k_unsat` matches Kullmann's `r_k`.
  - Confirmed `Subcase3b_CaseI_and_RinP2`, `Subcase3b_CaseI_RnotinP2`, and `Subcase3b_CaseII_fork` order `d3` third (lengths `3, 4, 4`) and satisfy `|U| = 4`.

## 4. Minor Non-Blocking Nits

1. `PROOF.md` L254 (Lemma 6 Case II): writes `"Take v := b and (E_3, E_4)"`; strictly `v := \mathrm{var}(b)` (orienting `E_3, E_4` so `v` is positive in the first and negative in the second, matching Case I).
2. `PROOF.md` L23 / L217 (separate-erasure remark): $\lfloor \frac{5}{2} k \rfloor - 1$ equals $3k - 2$ at $k = 2$ ($4 = 4$) and is strictly smaller for all $k \ge 3$ (still unconditionally improving factor $3$ to $5/2$).
3. `PROOF.md` L294 vs `verify.py` L1038: says `"all n <= 2 UNSAT CNFs"`, whereas `range(1, 5)` tests `c <= 4` (omitting supersets of size `5..9`).
4. `PROOF.md` macro nit: writes `\mathrm{hts}` whereas `main.tex` L1200 declares `\DMO{\hts}{hs}`.
