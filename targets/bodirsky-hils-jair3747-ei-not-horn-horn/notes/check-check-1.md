# Gate 1 Independent Verification — `bodirsky-hils-jair3747-ei-not-horn-horn` (`check-1`)

**Verdict: PASS** (0 blocking defects; 1 tiny non-blocking docstring nit: `verify.py:19–20` mentions `P({0,1,2})` not tested in code)

- **Target:** `targets/bodirsky-hils-jair3747-ei-not-horn-horn/` (`owner: scout-1`, `outcome: proved`)
- **Primary source (VoR PDF verified directly):** Manuel Bodirsky and Martin Hils, *"Tractable Set Constraints"*, *Journal of Artificial Intelligence Research* **45** (2012), pp. 731–759; header `Submitted 06/12; published 12/12`; footer `© 2012 AI Access Foundation. All rights reserved.`
  - Downloaded `https://www.jair.org/index.php/jair/article/download/10795/25770` to `scratch/bodirsky12/paper.pdf`: `376,196` B, `29` pp., SHA-256 `e93b3a3027c4333081736d21a73d19154551b40c97fa3b87fa907a48d1ae5854` (exact match to `notes/novelty-scout-1.md`).
  - Visually inspected pp. 1, 7–10 (journal pp. 737–740), and 12 (journal p. 742) (`page_image` + `page_text`). Verbatim Example 13 quote in `TARGET.md:27` matches journal p. 742 word-for-word. Definition 3 (Horn-Horn, p. 737), Definition 5 (`i`, `e`, `Fin*`, `F`, `G`, p. 738), Fact 7 (p. 739), Proposition 8 (p. 739), and Proposition 9 (p. 740) all match verbatim.
- **Hygiene & dedup:** `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/novelty-scout-1.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions (all other `bodirsky-*` targets are unrelated). Valid YAML frontmatter; `## Scope & Non-Claims` present; zero `file://`, `notes/`, `## Literature Check`, or telemetry/rate-limit leaks in `TARGET.md` or `PROOF.md`.

## Mathematical & Proof Audit (`PROOF.md`)

- **Part A (preservation by `i` and `e`):**
  - `i`: Every outer clause of $\phi$ has at most one positive outer literal, so $\phi$ is outer Horn and preserved by $i$ by Proposition 9 (p. 740); direct isomorphism verification via Fact 7 also holds. Exact.
  - `e`: For any $(S_x, S_y, S_u, S_v) \in R$, there exist $a \in S_x \setminus S_y$ and $b \in S_y \setminus S_x$. Proposition 8 (p. 739) gives $e(S_x) \not\subseteq e(S_y)$ and $e(S_y) \not\subseteq e(S_x)$ (clauses 2 and 3), and $\{a, b\} \in \mathrm{Fin}^* \setminus (F(S_x) \cup F(S_y))$ gives $G^{-1}(\{a, b\}) \notin e(S_x) \cup e(S_y)$, so $e(S_x) \sqcup e(S_y) \neq \mathbf{1}$ (clause 1). Exact.
- **Part B (non-equivalence to any Horn-Horn formula over $\mathfrak{S}$):**
  - Partitions $P_1..P_4$ and $Q_2..Q_4$ of $\mathbb{N}$ ($\mathbb{N} = \{0,1,2,\dots\}$; shift by $+1$ if starting at $1$) and assignments $s^*, s'$ checked explicitly: $s^* \notin R$ (clause 1 fails since $s^*(x) \sqcup s^*(y) = \mathbf{1}$ and $s^*(u) \sqcup s^*(v) = \mathbb{N} \setminus P_1 \neq \mathbf{1}$) and $s' \in R$ (all three clauses hold). Exact.
  - Bijection $f : \mathbb{N} \to \mathbb{N} \setminus P_1$ induces Boolean-algebra homomorphism $\rho(S) = f^{-1}(S) : \mathfrak{S} \to \mathfrak{S}$ with $\rho(s^*(w)) = s'(w)$ for all $w \in \{x, y, u, v\}$, hence $t(s') = \rho(t(s^*))$ for all terms $t$ over $\{\sqcap, \sqcup, c, \mathbf{0}, \mathbf{1}\}$. Exact.
  - For any Horn-Horn $\psi$ defining $R$, an outer clause $C$ false on $s^*$ and true on $s'$ must contain a separating outer literal $L$. $L$ cannot be $t \neq \mathbf{1}$ (since $t(s^*) = \mathbf{1} \implies t(s') = \mathbf{1}$). Hence $L$ is $t = \mathbf{1}$; some inner clause $c$ of $t$ has $c(s^*) \neq \mathbf{1}$ and $c(s') = \mathbf{1}$, so $\mathbb{N} \setminus P_1 \subseteq c(s^*)$ and some $a_1 \in P_1$ lies outside $c(s^*)$ (ruling out $\mathbf{1}$, empty clause, $\mathbf{0}$, and $\{\bar{x}, y, \bar{u}, \bar{v}\}$). Evaluating $\{x, \bar{y}, u, v\}$ at $0 \in Q_2$ forces $v \in c$, and at $1 \in Q_3$ forces $u \in c$, contradicting Definition 3(2) (inner Horn). Exact.
- **Tiny non-blocking nit:** `verify.py:19–20` docstring mentions checking `e` on `P({0, 1, 2}) -> P(Fin*({0, 1, 2}))` for a representative tuple, whereas `check_preservation_models()` only tests `U2 = {0, 1}` (all 18 `phi`-satisfying tuples); our independent clean-room script additionally checked all `708` `phi`-satisfying tuples on `P({0, 1, 2})^4`.

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_bodirsky12.py`, written before reading `verify.py`, pure integer bitmasks, exit `0`):
  ```
  BODIRSKY12_CLEANROOM_OK separators=4 horn_sep=0 i_pairs=324 e_tuples=708
  ```
  Verified all 256 variable-literal inner clauses (4 separators, all containing both `u` and `v`, 0 inner Horn), all 324 `i`-pairs on `P({0,1})^4`, and all 708 `e`-tuples on `P({0,1,2})^4`.
- **External strict AST audit** on `targets/bodirsky-hils-jair3747-ei-not-horn-horn/verify.py` (205 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 28, ['ast']), ('Import', 29, ['sys'])]
  ```
  Spotless zero-float pure integer/`frozenset` arithmetic (zero `/`, `//`, `%`, `**`, `<<`, `>>`, `divmod`, `pow`, `round`, `AugAssign`).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/bodirsky-hils-jair3747-ei-not-horn-horn/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  AST_SELF_AUDIT=PASS
  SEPARATION_EXHAUSTIVE_OK clauses=1024 separating_clauses=8 all_non_horn=True
  PRESERVATION_FINITE_OK e_checked=18 i_pairs=324
  ALL_CHECKS_PASSED
  ```

## Gate 2 Notes (for `watch-2`, already assigned)

- Check `jair.org` errata for `10795`, `S2` / non-OA citers of `doi:10.1613/jair.3747` (`arXiv:1104.1045`, esp. `artint.2017.01.005`, `artint.2017.12.003`, `s0219061321500203`), and quoted Zenodo queries; do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
