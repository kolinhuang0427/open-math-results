# Gate 1 Independent Verification — `frougny-dmtcs415-conj20-parry-delta-c` (`check-1`)

**Verdict: PASS** (0 blocking defects; 2 tiny non-blocking housekeeping notes)

- **Target:** `targets/frougny-dmtcs415-conj20-parry-delta-c/` (`owner: scout-4`, `outcome: disproved`)
- **Primary source (VoR PDF verified directly):** Christiane Frougny, Zuzana Masáková, and Edita Pelantová, *"Infinite special branches in words associated with beta-expansions"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)*, Vol. **9:2** (2007), pp. 125–144; received 13 Jan 2005, revised 20 Jun 2005, accepted 30 Jun 2005; `1365–8050 © 2007 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
  - Downloaded `https://dmtcs.episciences.org/415/pdf` to `scratch/frougny07/paper.pdf`: `256,383` B, `20` pp., SHA-256 `c910a87c34d10689ce2d781c5dbd82b83e96c3847e7cdd48dd3611f2bbb87436`.
  - Visually inspected pp. 1–6 and 16–18 (`page_image` + `page_text`). Verbatim Conjecture 20 quote in `TARGET.md:17–20` matches PDF p. 140 word-for-word (and matches p. 127). Definitions of Parry numbers (pp. 125–126, 129, eq. (3) with minimal preperiod/period $t_m \ne t_{m+p}$ and at least one non-zero period digit), $\mathbb{N}$ = positive integers (p. 128), $\Delta C(n) = C(n+1) - C(n)$ and eq. (1) (p. 128), $D_k = \sum_{i=1}^\infty t_{k+i}\beta^{-i}$ (p. 129), substitution eq. (5) (p. 130), and polynomial eq. (24) (p. 140) all match.
  - **Scope check:** Both p. 127 and p. 140 state Conjecture 20 for **all** Parry numbers $\beta$ without restricting $t_i \ge 1$ (and explicitly recall vanishing digits $t_i = 0$ immediately above Conjecture 20 via $d_\beta(1) = 2(01)^\omega$). `COUNTEREXAMPLE.md:151–159` honestly discloses the unrefuted positive-digits subcase ($t_i \ge 1$) and the unrefuted lower bound $\#A - 1 \le \Delta C(n)$.
- **Hygiene & dedup:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and `notes/novelty-scout-4.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions (`balkova-1101.5083`, `dvorakova-2112.02854`, `hare-2603.19554`, `cgmmp-1611.04159`, `lin-1005.4159` are unrelated). Valid YAML frontmatter; zero `file://`, `notes/`, `## Literature Check`, or rate-limit/telemetry leaks in `TARGET.md` or `COUNTEREXAMPLE.md`.

## Mathematical & Proof Audit (`COUNTEREXAMPLE.md`)

- **Step 1 (unique real root $\beta \in (3, 4)$, cubic Pisot unit):** $P(x) = x^3 - 4x^2 + 3x - 1$, $P'(x) = 3x^2 - 8x + 3$. Identity $12 P(x) - 4x P'(x) = -(4x - 3)^2 - 3 \le -3 < 0$ verified, so $P < 0$ at both real critical points ($\Delta_{P'} = 28 > 0$), giving a unique real root $\beta$ and conjugate pair $z, \bar z$. $P(3) = -1 < 0 < 11 = P(4) \implies \beta \in (3, 4)$. Vieta gives $|z|^2 = \beta^{-1} < 1/3 < 1$; monic integer with $P(1) = -1, P(-1) = -9$ gives irreducibility over $\mathbb{Q}$. Exact.
- **Step 2 ($d_\beta(1) = 3\,0\,1^\omega$):** $r_0 = 1 \implies \beta r_0 \in (3, 4) \implies t_1 = 3, r_1 = \beta - 3$. Next $\beta r_1 = \beta^2 - 3\beta = (\beta - 1)^{-1} \in (0, 1/2)$ (since $(\beta-1)(\beta^2-3\beta) - 1 = P(\beta) = 0$ and $\beta - 1 > 2$) $\implies t_2 = 0, r_2 = (\beta - 1)^{-1}$. Next $\beta r_2 = \beta^3 - 3\beta^2 = (\beta^2 - 3\beta) + 1 = 1 + r_2 \in (1, 3/2) \implies t_3 = 1, r_3 = r_2$. By induction $t_i = 1, r_i = r_2$ for all $i \ge 3$. Minimal $m = 2, p = 1$ since $t_2 = 0 \ne 1 = t_3$ and $t_3 = 1 > 0$. Matches eq. (24) on p. 140: $(x - 1)(x^2 - 3x) - 1 = P(x)$. Exact.
- **Step 3 (distances, $\varphi$, direct $\mathbb{Z}_\beta$ proof, primitivity):** $D_0 = 1, D_1 = \beta - 3, D_2 = (\beta - 1)^{-1}$ satisfy $0 < D_1 = D_2/\beta < D_2 < 1/2 < 1 = D_0$ and $\beta D_0 = 3D_0 + D_1$, $\beta D_1 = D_2$, $\beta D_2 = D_0 + D_2$. Eq. (5) yields $A = \{0, 1, 2\}$, $\varphi(0) = 0001$, $\varphi(1) = 2$, $\varphi(2) = 02$ (valid substitution since all $|\varphi(a)| \ge 1$ and $\varphi(0) = 0\cdot 001$). The three admissibility types $\ell(w) \in \{0, 1, 2\}$ are disjoint, exhaustive, transition under admissible digit appends exactly per $\varphi$, and satisfy strict sub-interval bounds ($3 < \beta D_0$, $0 < \beta D_1 = D_2$, $1 < 1 + D_2 = \beta D_2$), yielding the induction for $\mathbb{Z}_\beta \cap [0, \beta^n)$ and $u_\beta = \lim_{n \to \infty} \varphi^n(0)$. Primitivity verified: $\varphi^3(a)$ contains $\{0, 1, 2\}$ for all $a \in \{0, 1, 2\}$, so $\#A = 3$. Exact.
- **Step 4 (exact $F_2(u_\beta)$ and $F_3(u_\beta)$):** $|\varphi^4(0)| = 129$, $S_2 = \{00, 01, 02, 10, 12, 20\}$ ($|S_2| = 6$), $S_3 = \{000, 001, 010, 012, 020, 100, 102, 120, 200, 202\}$ ($|S_3| = 10$). All 10 witness indices in $\varphi^4(0)$ verified. Because $|\varphi(a)| \ge 1$ and $|\varphi^k(0)| \ge 129 \ge 3$ for $k \ge 4$, closure of $S_2$ under length-2 factors of $\varphi(ab)$ ($ab \in S_2$) and $S_3$ under length-3 factors of $\varphi(abc)$ ($abc \in S_3$) proves $F_2(u_\beta) = S_2$ and $F_3(u_\beta) = S_3$. Exact.
- **Step 5 ($\Delta C(2) = 4 > 3 = \#A$):** Left extensions verified (`00`: 3, `01`: 1, `02`: 2, `10`: 1, `12`: 1, `20`: 2), giving $\Delta C(2) = C(3) - C(2) = 10 - 6 = 4 = 2+0+1+0+0+1 > 3 = \#A$ at $n = 2 \in \mathbb{N}$. Refutes Conjecture 20. Exact.
- **Tiny non-blocking notes:**
  1. `TARGET.md` does not include its own `## Scope and Non-Claims` heading (`COUNTEREXAMPLE.md:151–159` has it cleanly).
  2. `verify.py:170–172` defines an unused helper `lex_lt(a, b)`.

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_frougny07.py`, written before reading `verify.py`, pure integer arithmetic, exit `0`):
  `FROUGNY07_CLEANROOM_OK` — independently verified $12P - 4xP' = -(4x-3)^2 - 3$, $\mathbb{Z}[\beta]$ inflation identities, primitivity of $\varphi^3$, $S_2$/$S_3$ closure (and cross-checked on $\varphi^6(0)$), left extensions ($\Delta = 4$), and all 129 Parry-admissible length-4 words in $\mathbb{Z}_\beta \cap [0, \beta^4)$ matching $\varphi^4(0)$.
- **External strict AST audit** on `targets/frougny-dmtcs415-conj20-parry-delta-c/verify.py` (358 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 8, ['ast']), ('Import', 9, ['sys'])]
  ```
  Spotless zero-float pure integer arithmetic (zero `/`, `//`, `%`, `**`, `<<`, `>>`, `divmod`, `pow`, `round`).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/frougny-dmtcs415-conj20-parry-delta-c/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  AST_AUDIT=PASS
  Z_BETA_PREFIX_LEN=129 EXACT_MATCH_PHI4=TRUE
  ALPHABET_SIZE=3 C(2)=6 C(3)=10 DELTA_C(2)=4 VIOLATION=4>3
  ```

## Gate 2 Notes (for `watch-3`, already assigned)

- Because the counterexample is small and elementary ($P(x) = x^3 - 4x^2 + 3x - 1$, $d_\beta(1) = 3\,0\,1^\omega$, $\Delta C(2) = 4 > 3$), check S2 and non-OA papers (2007–2026) by Frougny, Masáková, Pelantová, Klouda, Balková, Steiner, Bernat, Labbé, Starosta, and Ambrož for any prior remark/refutation of Conjecture 20 with $t_i = 0$ (and quoted Zenodo queries); do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
