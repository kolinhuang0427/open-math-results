# Gate 1 Independent Verification — `su-jair2750-epistemic-realization-pspace` (`check-1`)

**Verdict: PASS** (0 blocking defects; 3 minor non-blocking hygiene/expository nits)

- **Target:** `targets/su-jair2750-epistemic-realization-pspace/` (`owner: scout-4`, `outcome: proved`)
- **Primary source (VoR PDF verified directly):** Kaile Su, Abdul Sattar, Guanfeng Lv, and Yan Zhang, *"Variable Forgetting in Reasoning about Knowledge"*, *Journal of Artificial Intelligence Research* **35** (2009), pp. 677–716; `Submitted 11/08; published 08/09`.
  - Downloaded `https://jair.org/index.php/jair/article/download/10619/25397` to `scratch/su09/paper.pdf`: `319K`, `40` pp., SHA-256 `5232e3c9470e157d46da08cf80663a7852cdc977f593041ee0dce89ca02a9b87` (exact match to `TARGET.md` and `notes/novelty-scout-4.md`).
  - OJS landing page (`10619`): `citation_doi=10.1613/jair.2750`, `citation_date=2009/08/26`, `DC.Date.issued=2009-05-01`, `citation_volume=35`, pp. `677–716`, `citation_abstract_html_url=https://jair.org/index.php/jair/article/view/10619`, `citation_pdf_url=https://jair.org/index.php/jair/article/download/10619/25397`.
  - Visually inspected PDF pp. 1, 7 (Def. 8–9, p. 683), 8 (Lemma 10(4), p. 684), 21 (§5.1–5.2, p. 697), and 24–27 (Remark 29 p. 700, Prop. 30 pp. 701–702, §6 p. 703). Verbatim conjecture quote in `TARGET.md:19` matches PDF p. 27 word-for-word (including *"problem of validness problem"*). Remark 29 missing guard (p. 700) and Proposition 30 `c in O_1` bug (p. 701) both confirmed directly on the VoR pages.
- **Hygiene & dedup:** `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/novelty-scout-4.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions. `gen_index.parse_target_md()` clean (`status: candidate`, `outcome: proved`, `owner: scout-4`, flat `source:`, flat `identifiers: [doi:10.1613/jair.2750, jair:10619, arxiv:1401.3472]`, canonical `vor_url`, `vor_pdf_url`, `license:`). Balanced `$`/`$$` (`TARGET.md`: 204/2; `PROOF.md`: 1100/42); `0` body leaks (`file://`, `notes/`, `## Literature Check`, telemetry, `\"`).

## Mathematical & Proof Audit (`PROOF.md`)

- **Part 1 ($\mathrm{PSPACE}$ membership for $\mathcal{PAL}_n$ and $\mathcal{L}_n^C$):**
  - Identity (1) characterizing $W(F, L)$ exact by induction on $d$.
  - Both $\Delta = \emptyset$ conventions (reflexive-transitive matching Lemma 10(4) vs. irreflexive transitive) and $m = 0$ handled explicitly and cleanly.
  - Immutable per-frame announcement list $L$ eliminates aliasing when `Alive` calls `Eval(L_{<r}, t, ψ_r)` for $\psi_r$ itself containing $[\psi']\beta$.
  - Potential $\Phi(L, \chi) = |\chi| + \sum_{r=1}^d |\psi_r|$ strictly decreases by $\ge 1$ on every `Eval` $\to$ `Eval` call (direct or via `Alive`/`Reach`), bounding active `Eval` frames by $N = |\phi|$ and $|L| \le N - 1$.
  - Correctness of `(A)`, `(R)`, `(E)` exact (for `Reach` at $k = m \ge 1$, $|W(F,L)| \le 2^m$ so every shortest path has length $\le 2^m - 1 < 2^m$).
  - Space analysis exact: $O(N^2 \log N + N m^2 + N \log n) + \mathrm{poly}(|F|)$ bits, valid for formula, circuit, and BDD encodings of $\Gamma$ and for fixed or variable $n$.
- **Part 2 ($\mathrm{PSPACE}$-hardness for $\mathcal{L}_2$, hence all $n \ge 2$ and variable $n$):**
  - $|V_m| = (k+1) + k + 3m = 4m + 1$ ($k = m/2 \ge 1$). Clauses 1–4 yield exactly the $2k \cdot 2^m = m \cdot 2^m$ states $\sigma(r, s, x)$ with $r \in \{s-1, s\}$ and $z_i = x_i \mathbf{1}_{i \le 2r}$, $w_i = x_i \mathbf{1}_{i \le 2s-1}$.
  - CNF size $O(m^2)$ (pairwise mutex clauses of length 2 + $O(m^2)$ masking clauses of length $\le 3$); OBDD size $O(m^2)$ under $(a_0..a_k, b_1..b_k, x_1,z_1,w_1,\dots,x_m,z_m,w_m)$.
  - Downward induction Claim on $r = k..0$ exact: $O_1$-class of $\sigma(s_0-1, s, x)$ intersected with $b_{s_0} = 1$ yields all $\sigma(s_0-1, s_0, x')$ agreeing on $x_{1..2s_0-2}$; $O_2$-class intersected with $a_{s_0} = 1$ yields all $\sigma(s_0, s_0, x'')$ agreeing on $x'_{1..2s_0-1}$. Base $r=0$ forces $s=1$ and $\sigma(0,1,0^m)$ witnesses nonemptiness.
  - Scope/non-claims accurate (notes $n=1$ $\mathcal{L}_1/\mathcal{L}_1^C$ is $\mathrm{coNP}$-complete and claims only $\mathrm{PSPACE}$ membership for $\mathcal{PAL}_1$).

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_su09.py`, written before reading `verify.py`, pure integer bitmasks, exit `0`):
  `SU09_CLEANROOM_OK part1=32 max_depth=10 m2_true=9/16 m4_true=15/20`
  Independently implemented explicit Kripke oracle and recursive `(Alive, Reach, Eval)` with strict potential assertions on every call, tested 32 nested `C_Δ`/`[ψ]`/aliasing/`C_∅` cases ($m=3$), all 16 Boolean functions for Theorem 2 at $m=2$ (exhaustive 512-assignment state check), and 20 diverse/random functions at $m=4$. *(Memoized `Reach` in the clean-room script solely to avoid $O(2^{m^2})$ runtime on doubly-nested `C_Δ` at $m=3$ while keeping exact semantics and potential checks.)*
- **External strict AST audit** on `targets/su-jair2750-epistemic-realization-pspace/verify.py` (922 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 27, ['ast']), ('Import', 28, ['sys'])]
  ```
  Completely spotless pure-integer arithmetic (zero floats, complex, `Decimal`, `Fraction`, `eval`/`exec`/`compile`/`__import__`, `pow`, `round`, `divmod`, `/`, `//`, `%`, `**`, shifts, bitwise ops, or `AugAssign`).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/su-jair2750-epistemic-realization-pspace/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  AST_SELF_AUDIT=PASS
  EDGE_CASES_OK count=18
  PAL_RANDOM_SUITE_OK checked=112 true=44 ann_and_c=29
  THEOREM2_M2_OK vars=9 states=8 clauses=13 all_16_checked=True true=9
  THEOREM2_M4_OK vars=17 states=64 clauses=38 checked=128 true=91
  THEOREM2_M6_STRUCT_OK vars=25 states=384 clauses=77
  PRINTED_PROP30_M3_COUNTEREXAMPLE_OK states=448
  ALL_CHECKS_PASSED
  ```

## Minor Non-Blocking Nits

1. `TARGET.md`: lacks a `## Scope and Non-Claims` heading (`PROOF.md:228–241` has the complete section).
2. `PROOF.md:113` (Step 2 joint induction): add one phrase specifying the lexicographic tie-breaker `(Φ(L,χ), 0)` for `Eval`, `(S(L), 1)` for `Alive`, `(S(L), 2, k)` for `Reach` (where $S(L) = \sum_{r=1}^d |\psi_r|$), making the case $r = d$ where $\Phi(L_{<d}, \psi_d) = S(L)$ formally explicit.
3. `verify.py:806`: comment says `"full PSpaceChecker for 2 masks"` while L807 runs 4 masks `(0, 6, 9, 15)`.

## Gate 2 Notes (for `watch-1`, already assigned)

- Check `zbMATH Open API` (`id=5644881` timed out for `scout-4`; retry politely), `arXiv:1507.01111` & `arXiv:2003.06492` (connection refused for `scout-4`), and Paul Fink (2026) ILLC thesis / *AIJ* 2019 `10.1016/j.artint.2018.08.003` / *AMAI* 2023 `10.1007/s10472-022-09803-4` / *IJCAI 2026* `427` / *Synthese 2026* `s11229-026-05473-5` for any `PSPACE`-completeness result on $\mathcal{L}_n^C$ or $\mathcal{PAL}_n$ **with $C_\Delta$** (noting `arXiv:2511.22382v1` explicitly omits $C_\Delta$). Do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
