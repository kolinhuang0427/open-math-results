# Gate 1 Independent Verification — `engelfriet-jair461-pred-circ-monotone` (`check-1`)

**Verdict: PASS** (0 blocking defects; 3 tiny non-blocking typo/comment nits)

- **Target:** `targets/engelfriet-jair461-pred-circ-monotone/` (`owner: scout-4`, `outcome: proved`)
- **Primary source (VoR PDF verified directly):** Joeri Engelfriet, *"Monotonicity and Persistence in Preferential Logics"*, *Journal of Artificial Intelligence Research* **8** (1998), pp. 1–21; `Submitted 8/97; published 1/98`.
  - Downloaded `https://www.jair.org/index.php/jair/article/download/10200/24234` to `scratch/engelfriet98/paper.pdf`: `303K`, `21` pp., SHA-256 `b57d778741218feeb755b0c8c259e3a92add5f3eec357b298eb3ddf2eeef73ee` (exact match to `TARGET.md` and `notes/novelty-scout-4.md`).
  - OJS landing page (`10200`): `citation_doi=10.1613/jair.461`, `citation_date=1998/01/01`, `citation_volume=8`, pp. `1–21`, `citation_abstract_html_url=https://www.jair.org/index.php/jair/article/view/10200`, `citation_pdf_url=https://www.jair.org/index.php/jair/article/download/10200/24234`.
  - Visually inspected PDF pp. 1–2 (Defs. 1–2), 7–8 (§2.3, Def. 12(1), Def. 13), and 10–12 (Thm. 20, Def. 21, Thm. 22, Prop. 23, open question, Prop. 24). Exact match to `TARGET.md` definitions and p. 12 open question (see tiny nit #1 on `\varphi^M` vs `\varphi_M`).
- **Hygiene & dedup:** `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/novelty-scout-4.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions (`engelfriet-1311.2400-diftup-decidability` is Joost Engelfriet, unrelated). `gen_index.parse_target_md()` clean (`status: candidate`, `outcome: proved`, `owner: scout-4`, flat `source:`, flat `identifiers: [doi:10.1613/jair.461, jair:10200, arxiv:cs/9801102]`, canonical `vor_url`, `vor_pdf_url`, `license:`). `## Scope and Non-Claims` present. Balanced `$`/`$$` (`TARGET.md`: 176/2; `PROOF.md`: 1038/34); `0` body leaks (`file://`, `notes/`, `## Literature Check`, telemetry, `\"`).

## Mathematical & Proof Audit (`PROOF.md`)

- **Theorem 1 (Non-monadic $\mathcal{L}$ — counterexample):**
  - Exhaustive split into Subcase 1a ($R \in \mathcal{L} \setminus \{=, P\}$ of arity $k \ge 2$) and Subcase 1b (all non-$P$ predicates unary, $P$ of arity $d \ge 2$); handles $k = 2$, $d = 1$, $d = 2$, and $\mathcal{L} = \{=, R, P\}$ / $\{=, P\}$ cleanly (plus $0$-ary predicates remark).
  - In both subcases, $(D, <^M, S^M)$ uniquely determines $M$ (in 1b, $P^M$ is the disjoint union of off-diagonal `<^M` tuples and diagonal `S^M` tuples, and any bijection preserving `<, S` preserves `P` across all tuples by `(A3')`), so `<, S`-preserving bijections are $\mathcal{L}$-isomorphisms.
  - **Property (1) (Satisfiability):** $(\mathbb{Q}, <, S_{\mathbb{Q}})$ with dyadic rationals $S_{\mathbb{Q}}$ satisfies (A1) and (A2) via $2^n(s-r) > 2$ (density) and $2^m(s-r) > 4$, $u = (3b+1)/(3 \cdot 2^m)$ (co-density, $3 \nmid (3b+1)$). Exact.
  - **Property (2) (Not downward persistent):** Removing all diagonal tuples from $P^{M_{\mathbb{Q}}}$ preserves $<^{M_{\mathbb{Q}}}$ (so $0 <^N 1$ holds) while making $S^N = \emptyset$, violating (A2). Exact.
  - **Property (3) (Completeness):** No finite models (total strict order without maximum); $\aleph_0$-categoricity by Cantor back-and-forth across all 4 placement cases ($r=0$, $a < x_1$, $x_r < a$, $x_i < a < x_{i+1}$); completeness by downward Löwenheim–Skolem (finite, hence countable, $\mathcal{L}$) + Łoś–Vaught. Exact.
  - **Property (4) (No $\le_P$-minimal models):** Deleting a single diagonal tuple $(a,\dots,a)$ ($a \in S^M$ exists by A1+A2) preserves $<^M$ (in 1b, $x < y$ requires $x \neq y$), preserves (A1), (A3)/(A3'), (A5)/(A5'), preserves co-density, and preserves density (if $u < a < v$, apply density to $u < a$ to get $z \in S^M \setminus \{a\}$).
  - **Conclusion:** For any sentences $\psi, \beta \in \mathcal{L}$, completeness gives either $\varphi \models \neg\psi$ (unsatisfiable) or $\varphi \models \psi$ ($\psi \land \varphi \equiv \varphi$, no minimal models); in both cases $\psi \land \varphi \models_{\mathrm{PC}(P)} \beta$ vacuously. Exact.
- **Theorem 2 (Purely monadic $\mathcal{L}$ — converse):**
  - **Lemma 1 ($\mathrm{FO}_q$-equivalence):** $q$-round Ehrenfeucht–Fraïssé game invariant (1)–(2) exact; at round $j + 1 \le q$, $r \le j \le q - 1 \implies r + 1 \le q$, so $|c_\sigma^A| \ge r + 1$ forces $\mathrm{cap}_q(|c_\sigma^B|) = \mathrm{cap}_q(|c_\sigma^A|) \ge r + 1$, hence $|c_\sigma^B| \ge r + 1$. Exact.
  - **Lemma 2 (Finite truncated-count shrinking):** Given $N \le_P M$ with $M \models \varphi, N \not\models \varphi$ ($q = \mathrm{qd}(\varphi) \ge 1$), setting $p_0^* = a_0$, $p_1^* = \max(a_1, a_0 + b_0 - b_1)$, $s^* = p_1^* + b_1$ for infinite $|c^M|$ satisfies all 6 conditions (valid subset sizes, all 4 $\mathrm{cap}_q$ equalities, nonempty domain), yielding finite $N^* <_P M^*$ with $M^* \models \varphi$ and $N^* \not\models \varphi$. Exact.
  - **Conclusion:** Finite-structure characteristic sentences $\varphi_{M^*}, \varphi_{N^*}$ (incl. $m = 1$) with $\psi = \varphi_{M^*} \lor \varphi_{N^*}$, $\beta = \varphi_{N^*}$ give $\psi \models_{\mathrm{PC}(P)} \beta$ (every model $\cong M^*$ has a strict predecessor $\cong N^*$) and $\psi \land \varphi \not\models_{\mathrm{PC}(P)} \beta$ ($M^*$ is minimal in $\psi \land \varphi$ since $|P^{K'}| < |P^K|$ for $K' <_P K$, and $M^* \not\models \varphi_{N^*}$). Exact.

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_engelfriet98.py`, written before reading `verify.py`, pure integer arithmetic, exit `0`):
  `ENGELFRIET98_CLEANROOM_OK lemma2=3834 ef=16 mon_wit=2 dyadic=5 sub1b=3`
  Independently verified Lemma 2 across `3,834` valid `(p0, p1, r0, r1, q)` tuples (`q=1..9`, incl. `INF`), the exact `q=2` EF-game winning strategy on `16` cell-count pairs, finite `ψ/β` minimal-model separation for a concrete `t=1` monadic sentence, exact integer dyadic density/co-density witnesses, and Subcase 1b encoding/deletion for `d=2, 3, 4`.
- **External strict AST audit** on `targets/engelfriet-jair461-pred-circ-monotone/verify.py` (401 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 28, ['ast']), ('Import', 29, ['sys'])]
  ```
  Completely spotless pure-integer arithmetic (zero floats, complex, `Decimal`, `Fraction`, `eval`/`exec`/`compile`/`__import__`, `pow`, `round`, `divmod`, `/`, `//`, `%`, `**`, shifts, bitwise ops, or `AugAssign`).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/engelfriet-jair461-pred-circ-monotone/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  AST_SELF_AUDIT=PASS
  THEOREM1_DYADIC_AND_SUBCASES_OK pairs=66 subcases=4 baf_cases=3
  LEMMA2_SHRINK_OK checked=728 inf=364 strict=360
  MONADIC_WITNESSES_OK count=5
  ALL_CHECKS_PASSED
  ```

## Minor Non-Blocking Nits

1. `TARGET.md:19`: VoR PDF p. 11 prints superscript `\varphi^M` (matching Def. 21/Prop. 23), whereas `TARGET.md:19` prints `\varphi_M`.
2. `verify.py:229`: comment says `all 4 cases (empty, left, right, middle)` while `test_a` exercises 3 cases (`left, middle, right`; `baf_cases=3`).
3. `verify.py:345` / docstring L26: says `4 concrete` monadic sentences while `cases` has `5` entries (`count=5`).

## Gate 2 Notes (for `watch-1`, already assigned)

- Check `S2` (`ARXIV:cs/9801102` or title search; DOI returned `404` for `scout-4`), `zbMATH /v1/document/1149450`, and Joeri Engelfriet's 1999 PhD thesis / post-1998 circumscription literature (e.g., Bonatti–Olivetti, Eiter–Gottlob, Liberatore, Doherty–Łukaszewicz–Szałas, Delgrande–Schaub) for any prior monadic/non-monadic dichotomy. Do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
