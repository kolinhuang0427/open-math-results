# Gate 1 Independent Verification — `kash-jair3213-ladder-learning-poly` (`check-1`)

**Verdict: PASS** (0 blocking defects; 1 tiny non-blocking citation-section nit: `Section 5` -> `Section 4.5` in `TARGET.md:3,25,35`)

- **Target:** `targets/kash-jair3213-ladder-learning-poly/` (`owner: scout-1`, `outcome: disproved`)
- **Primary source (VoR PDF verified directly):** Ian A. Kash, Eric J. Friedman, and Joseph Y. Halpern, *"Multiagent Learning in Large Anonymous Games"*, *Journal of Artificial Intelligence Research* **40** (2011), pp. 571–598; header `Submitted 11/10; published 03/11`; footer `© 2011 AI Access Foundation. All rights reserved.`
  - Downloaded `https://www.jair.org/index.php/jair/article/download/10696/25559` to `scratch/kash11/paper.pdf`: `308,620` B, `28` pp., SHA-256 `5a2352cda20bb3304bad0622c79b827e0486b7efb4e915d46042b936495d4eec` (exact match to `notes/novelty-scout-1.md`).
  - Visually inspected pp. 1, 7–8 (journal pp. 577–578, §3.3), and 18–20 (journal pp. 588–590, §4.5) (`page_image` + `page_text` on pp. 1, 8, 18–20; `page_text` on p. 7). Verbatim quote in `TARGET.md:27` matches journal pp. 588–589 word-for-word, and the payoff table matches p. 589 (with implicit `0` payoff for `(x, 1, 0)` when `x >= 2`, matching the text's unique best reply `1`). Notice also the table header on p. 589 writes "rounds to reach `k`" while the surrounding prose confirms it counts *stages*.
- **Hygiene & dedup:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and `notes/novelty-scout-1.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions (`klappenecker-sarvepalli-0703213` is unrelated). Valid YAML frontmatter; `## Scope & Non-Claims` present (properly excluding the discontinuous 2-action game on p. 590 and tight constants); zero `file://`, `notes/`, `## Literature Check`, or rate-limit/telemetry leaks in `TARGET.md` or `COUNTEREXAMPLE.md` (`34295` in `COUNTEREXAMPLE.md:127` was a numeric substring, not `HTTP 429`).

## Mathematical & Proof Audit (`COUNTEREXAMPLE.md`)

- **Model & elementary bound:** Exact match to §3.3 (p. 578) and §4.5 (pp. 588–589). $(1 - 1/x)^x \ge 1/4$ for all real $x \ge 2$ verified via $g'(x) = \frac{1}{x-1} - \ln(1 + \frac{1}{x-1}) > 0$ and $g(2) = \ln(1/4)$.
- **Lemma 1 (Claim 1a + Claim 1b):**
  - Claim 1a: All 10 symmetry-class cases cover $A^3 \setminus \{(k,k,k)\}$ exhaustively, reaching $(1,1,1)$ in $\le 4$ steps under $t(s)$. Exact.
  - Claim 1b: Forbidden sets $B_i$, $D_i$ ($|D_i| \le 6$, $a_i \notin D_i$), rogue-zero property ($b \in \{2,\dots,k-1\}$, $b-1 \notin \{a_j, a_l\}$, $u(b, v_j, v_l) = 1 \iff v_j = v_l = b - 1$), reset round $r_1$ ($|A_2 \setminus \{x\}| \ge k - 4 \ge k/5$ for $k \ge 5$, $u(0,z,x)=1$, $u(z,0,x)=u(x,0,z)=0$), pairwise disjointness of $F_{\mathbf{r}}$ ($r_i$ is the unique round where agent $i \in I$ plays $t_i$), product conditioning across $R_{\mathrm{rest}}$ ($p_i \ge 19/20$, $q_i \le 1/(18k)$), and every rational inequality ($w_1 \ge 19/2000$, $3(\tau-1) \le 360k = 108x$, $2^{-216}$, $\Pr[\mathrm{Bad}_1 \mid F_{\mathbf{r}}] \le 1/81 < 1/80$, $\Pr[\mathrm{Bad}_2 \mid F_{\mathbf{r}}] \le 3/5^{597} < 1/200$, $\Pr[G_{\mathbf{r}} \mid F_{\mathbf{r}}] \ge 393/400 > 19/20$, final $(361/8000)2^{-216} > 2^{-221}$) all verified exact. Unique maximizer $\{t_i\}$ rules out any tie-breaking rule (even history-dependent/adversarial).
- **Lemma 2 (Claim 2, direct jump $(1,1,1) \to (k,k,k)$):** Disjoint events $F_r$, $\tau(\epsilon/k)^3 \ge 1/(80k^2)$, $3(\tau-1) \le 360k = 54x$ ($x = 20k/3$), $q \le 1/(19k)$, $\Pr[\mathrm{Bad}_1 \mid F_r] < 360/34295 < 1/90$, $\Pr[\mathrm{Bad}_2 \mid F_r] \le 3/5^{599} < 1/200$, final $(19/1600)2^{-108}/k^2 > 2^{-115}/k^2$. Exact.
- **Main Theorem & Corollary ($\tau = 400$):** $4 \cdot 221 + 115 = 999$; geometric block dominance $\Pr[T > 5m] \le (1 - p)^m$ gives $\mathbb{E}[T] \le 5/p = 5 \cdot 2^{999} k^2$ for all $k \ge 5$, all $s_0 \in A^3$, and all tie-breaking rules (and $T = 0$ if $s_0 = (k,k,k)$). Fixed $\tau = \lceil 1/\epsilon^2 \rceil = 400$ gives $\Omega(k^{-3})$ per step and $\mathbb{E}[T] \le C k^{15} = O(k^{15})$. Exact.
- **Tiny non-blocking nit:** `TARGET.md:3,25,35` cite **`Section 5 (pp. 588–589)`**, whereas the actual section heading on journal p. 588 (PDF p. 18) is **`Section 4.5 (Learning Counterexamples)`**.

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_kash11.py`, written before reading `verify.py`, pure integer arithmetic, exit `0`):
  ```
  KASH11_CLEANROOM_OK k=5..12 inequalities=ALL_EXACT
  ```
  Exhaustively verified payoff table, unique BR, unique NE $(k,k,k)$, rogue-zero property, Claim 1a ($\le 4$ steps), reset sets $A_2 \setminus \{x\}$, and every rational inequality across $k = 5..12$.
- **External strict AST audit** on `targets/kash-jair3213-ladder-learning-poly/verify.py` (300 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 29, ['ast']), ('Import', 30, ['sys'])]
  ```
  Spotless zero-float pure integer arithmetic (zero `/`, `//`, `%`, `**`, `<<`, `>>`, `divmod`, `pow`, `round`, `AugAssign`).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/kash-jair3213-ladder-learning-poly/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  AST_SELF_AUDIT=PASS
  GRAPH_OK k=5 states=216 max_dist=4
  GRAPH_OK k=6 states=343 max_dist=4
  GRAPH_OK k=7 states=512 max_dist=4
  GRAPH_OK k=8 states=729 max_dist=4
  GRAPH_OK k=9 states=1000 max_dist=4
  GRAPH_OK k=10 states=1331 max_dist=4
  STRUCTURE_OK k=5
  STRUCTURE_OK k=6
  STRUCTURE_OK k=7
  STRUCTURE_OK k=8
  EXACT_INEQUALITIES_OK
  ALL_CHECKS_PASSED
  ```

## Gate 2 Notes (for `watch-2`, already assigned)

- Check `jair.org/index.php/jair/article/view/10696` (if reachable without bursting), `10.1007/s10009-023-00724-z`, `S2` / non-OA citers of `doi:10.1613/jair.3213` (2011–2026), and quoted Zenodo queries; do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
