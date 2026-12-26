# Gate 1 Independent Verification — `li-wu-dmtcs2082-conj86-g2-ham-thickness` (`check-1`)

**Verdict: PASS** (0 blocking defects; 1 tiny non-blocking remark nit)

- **Target:** `targets/li-wu-dmtcs2082-conj86-g2-ham-thickness/` (`owner: scout-3`, `outcome: disproved`)
- **Primary source (VoR PDF verified directly):** Peng Li and Yaokun Wu, *"Spanning connectedness and Hamiltonian thickness of graphs and interval graphs"*, *Discrete Mathematics & Theoretical Computer Science (DMTCS)*, Vol. **16:2** (2015), pp. 125–210; received 28th Nov. 2013, revised 15th Jan. 2015, accepted 9th Nov. 2015; `1365–8050 © 2015 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
  - Downloaded `https://dmtcs.episciences.org/2082/pdf` to `scratch/liwu15/paper.pdf`: `764,032` B, `86` pp., SHA-256 `ef735032574fcd8950c1da624c51cf9d86fb4be02adababb81d46cefbb712921` (exact match to `notes/novelty-scout-3.md`).
  - Visually inspected pp. 1, 6–7 (pp. 125, 130–131), 29 (p. 153), and 31–33 (pp. 155–157) (`page_image` on pp. 1, 6–7, 31–33; `page_text` on p. 29). Verbatim Conjecture 86 quote in `TARGET.md:20` matches PDF p. 156 word-for-word (*"Conjecture 86 Let $G$ be a connected graph such that $G^2$ is Hamiltonian. Then it holds $G^2 \in \mathcal{F}^2$."*), with no standing $2$-connectedness hypothesis (unlike Question 92 on p. 157). Definitions of $k$-thick Hamiltonian vertex ordering, forward degree $d_{H,\pi}(i)$, $\mathcal{F}^k$, $\mathcal{H}(H)$, and $G^k$ match pp. 130–131 and p. 152 exactly.
- **Hygiene & dedup:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and `notes/novelty-scout-3.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions. Valid YAML frontmatter (`status: candidate`, `owner: scout-3`, `outcome: disproved`, flat `source:`, `doi: "10.46298/dmtcs.2082"`, canonical `vor_url`, `license:`, `identifiers:` list); `## Scope and Non-Claims` present (properly excluding $2$-connected $G$ and non-Hamiltonian $2$-thick orderings); zero `file://`, `notes/`, `## Literature Check`, or telemetry/rate-limit leaks in `TARGET.md` or `COUNTEREXAMPLE.md`.

## Mathematical & Proof Audit (`COUNTEREXAMPLE.md`)

- **Theorem 1 ($G_n$ for every $n \ge 9$, smallest $G_9$):**
  1. $G_n$ is finite, simple, and connected on $n$ vertices (triangle $x_1 x_2 x_3$, tails $x_i - s_i - t_i$ for $i = 1, 2, 3$, and $n - 9$ leaves $\ell_j$ attached to $x_1$). Exact.
  2. Cyclic ordering $C = (t_1, s_1, \ell_1, \dots, \ell_{n-9}, x_2, t_2, s_2, x_3, t_3, s_3, x_1)$ visits all $n$ vertices and every consecutive pair has distance $\le 2$ in $G_n$ ($t_i s_i$ dist $1$; $x_i t_i$ dist $2$ via $s_i$; $s_2 x_3, s_3 x_1$ dist $2$ via $x_2, x_3$; $s_1 x_2$ dist $2$ via $x_1$ for $n = 9$; $s_1 \ell_1, \ell_j \ell_{j+1}, \ell_{n-9} x_2$ dist $2$ via $x_1$ for $n \ge 10$). Hence $G_n^2$ is Hamiltonian (and in $\mathcal{F}^1$). Exact.
  3. For each $i \in \{1, 2, 3\}$, $N_{G_n^2}(t_i) = \{s_i, x_i\}$ ($\deg_{G_n^2}(t_i) = 2$; adding leaves to $x_1$ puts them at distance $3$ from $t_1$ and $4$ from $t_2, t_3$). For $i \ne j$, $d_{G_n}(t_i, t_j) = 5 > 2$, so $\{t_1, t_2, t_3\}$ is an independent set in $G_n^2$. In any $2$-thick Hamiltonian ordering $\pi = (\pi_1, \dots, \pi_n)$ of $G_n^2$, every $r \in \{2, \dots, n - 3\}$ has backward neighbor $\pi_{r-1}$ and $\ge 2$ forward neighbors, forcing $\deg_{G_n^2}(\pi_r) \ge 3$. Thus $\{t_1, t_2, t_3\} \subseteq \{\pi_1, \pi_{n-2}, \pi_{n-1}, \pi_n\}$; by pigeonhole, at least two $t_i, t_j$ fall in the final triple $\{\pi_{n-2}, \pi_{n-1}, \pi_n\}$, which must induce $K_3$ in $G_n^2$, contradicting $d_{G_n}(t_i, t_j) = 5 > 2$. Hence $G_n^2 \notin \mathcal{F}^2$ and $\mathcal{H}(G_n^2) = 1$. Exact.
- **Remark ($S_m$, $m \ge 3$):** $C_m$ with $P_2$-tails gives $3m$ vertices, Hamiltonian cycle $(t_1, s_1, x_2, t_2, s_2, \dots, x_m, t_m, s_m, x_1)$ in $S_m^2$, and independent set $\{t_1, \dots, t_m\}$ of $m \ge 3$ degree-$2$ vertices ($d_{S_m}(t_i, t_j) \ge 5$). Exact.
- **Tiny non-blocking nit:** `COUNTEREXAMPLE.md:64` remarks that *"the exact same proof also explains the failure on non-$G^2$-Hamiltonian trees such as $S(K_{1,m})$ in Example 65"*; in Example 65 (p. 153), $S(K_{1,m})$ ($m \ge 5$) fails $G^2 \in \mathcal{F}^1$ (not just $\mathcal{F}^2$), which follows from $G^2 - x$ having $m$ components rather than the degree-$2$ $\mathcal{F}^2$ pigeonhole obstruction itself (the Theorem 1 / Remark proofs are unaffected).

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_liwu15.py`, written before reading `verify.py`, pure integer/bitmask DP, exit `0`):
  ```
  LIWU15_CLEANROOM_OK Gn=9..16 DP=9..12 Sm=3..6
  ```
  Verified connectedness, exact $G^2$, Hamiltonian cycles, degree-$2$ independent sets for $G_n$ ($n = 9..16$) and $S_m$ ($m = 3..6$), and exact bitmask DP confirming $G_n^2 \in \mathcal{F}^1 \setminus \mathcal{F}^2$ ($n = 9..12$) and $S_3^2 \notin \mathcal{F}^2$.
- **External strict AST audit** on `targets/li-wu-dmtcs2082-conj86-g2-ham-thickness/verify.py` (234 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 19, ['ast']), ('Import', 20, ['pathlib'])]
  ```
  Spotless zero-float pure integer arithmetic (zero `/`, `//`, `%`, `**`, `divmod`, `pow`, `round`).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/li-wu-dmtcs2082-conj86-g2-ham-thickness/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  AST_SELF_AUDIT=PASS
  GN_FAMILY=PASS n=9..16 dp_exact_n=9..12
  SM_FAMILY=PASS m=3..6 dp_exact_m=3..4
  EXTRA_10V_EXAMPLES=PASS count=3
  ALL_CHECKS=PASS
  ```

## Gate 2 Notes (for `watch-1`, already assigned)

- Check `S2`/`CR` once clear, Peng Li & Yaokun Wu follow-ups (2015–2026), any erratum/retraction mentioning Conjecture 86 or `thick ordering` / `Hamiltonian thickness` of $G^2$, and quoted Zenodo queries; do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
