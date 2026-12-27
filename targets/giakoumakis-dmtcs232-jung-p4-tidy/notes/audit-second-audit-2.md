# Blind Independent Second Audit — `giakoumakis-dmtcs232-jung-p4-tidy`

- **Auditor:** `audit-2` (strictly blind second audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and freshly downloaded canonical VoR PDF & landing page for `doi:10.46298/dmtcs.232`; did not read `AUDIT.md`, any existing file in `notes/`, or any post after `#6032`)
- **Timestamp (UTC):** `2026-12-27T07:55:47Z`
- **Verdict:** **`PASS`** (0 blocking issues; 4 minor non-blocking editorial nits)

---

## 1. Primary Source & VoR Provenance Check

- **Canonical VoR PDF downloaded fresh** (`https://dmtcs.episciences.org/232/pdf`):
  - Exact size: `150,118` bytes (matches `TARGET.md`).
  - Exact SHA-256: `eaf54809a89ccf0b3cb5f7433cf2e72012410162ea957c1f663525244a972bce` (exact 64-hex match to `TARGET.md`).
  - Page count: `25` pages, visually verified published pages `17–41` (PDF p. 1 = p. 17; PDF p. 25 = p. 41).
  - Masthead (PDF p. 1 visual): *Discrete Mathematics and Theoretical Computer Science* **1**, (1997), 17–41; *"On $P_4$-tidy graphs"*; V. Giakoumakis, F. Roussel, H. Thuillier.
  - Copyright / License reconciliation: Landing page HTML (`https://dmtcs.episciences.org/232`) records `license: https://about.hal.science/hal-authorisation-v1`, `10.46298/dmtcs.232`, `hal-00955688v1`, while PDF p. 1 footer visually prints `1365–8050 © 1997 Chapman & Hall`. Both are accurately documented in `TARGET.md`.
- **Verbatim Open Problem (PDF p. 23 = published p. 39, visually verified):**
  > *"Problem. Characterize the family of Jung $P_4$-tidy graphs (determine more precisely $B$ such that $G$ is a Jung graph if and only if $B(G) = \mathrm{TRUE}$)."*
  Matches `TARGET.md` verbatim.
- **All 5 §3.4 Errata/Omissions Visually Confirmed in VoR PDF (pp. 34–39 / PDF pp. 18–23):**
  1. **p. 34 (PDF p. 18):** Case 1 (Parallel) prints Lemma 2.2(2)/3.6(2) Series formulas, and Case 2 (Series) prints Lemma 2.2(1)/3.6(1) Parallel formulas (and prints $\sum s(G[M(r_i)])$ without $\max(1, \cdot)$); all fixed in `PROOF.md` §3.
  2. **p. 34 (PDF p. 18):** Case 3.1 prints $s(\overline{P_5}) = 2$ and $s(C_5) = 2$; both are Hamiltonian non-complete graphs with $s = 0$, fixed in `PROOF.md` §4.
  3. **pp. 34–39 (PDF pp. 18–23):** Lemma 3.2 (p. 26) allows replacing a vertex in $K \cup S$ by $K_2$ or $S_2$, but Cases 3.2.1.4 and 3.2.2.4 omit the $k_0 \to S_2$ subcases (`3.2.1.5` and `3.2.2.5`, where $\rho_2(\mathrm{urchin}(l=2, \text{sub } 5)) = 3 \neq 2$), and p. 36 Case 3.2.1.4 prints "$s(H_2) = 1$" instead of "$s(H_2) \le 1$". All resolved in `PROOF.md` §4.
  4. **p. 37 (PDF p. 21):** Case 3.2.2.2 prints "$s(H) = \rho(H_2) = \rho(H)$" (missing $+1$ on $\rho(H_2)$); fixed in `PROOF.md` §4.3.
  5. **pp. 38–39 (PDF pp. 22–23):** Claim 3.2(c.1) assumes $y \in K \implies \{a, b\} \subseteq S$ for an arbitrary Hamiltonian cycle $D$ without strict alternation, and Claim 3.2(c.2) for $y \in \{s_3, \dots, s_l\}$ uses the non-edge $s_2 y$ in $[a, k_1', s_2, y]$. Both fixed in `PROOF.md` §4.3 via the explicit strictly alternating cycle $D_l$ without using edge $k_0 k_0'$ (covering both Sub 4 and Sub 5).

---

## 2. Adversarial Mathematical Verification of `PROOF.md`

Every definition, lemma, recurrence, induction, and complexity bound was audited line by line:
- **Section 1 (7-tuple $\tau$ & Jung `IFF`):** Verified $\rho_2(G) = 1 \iff \mathrm{hc}(G)$ for all $n \ge 2$ (a $1$-path cover with distinct forced endpoints $x \neq y$ is precisely a Hamiltonian $x$-$y$ path) and $K_1, K_2$ match `dmtcs.232` Theorem 2.1 / Proposition 2.1. No $2$-vertex graph has $s = 0$, so $s(G) = 0 \implies n \ge 3$ automatically.
- **Section 2 (Lemmas A, B, C):**
  - Lemma A(1)–(3) valid; A(3) cleanly handles separation of $x, y$ on distinct paths when $\rho_2(H, x, y) = \rho_1(H, x) + 1$.
  - Lemma B(1)–(2) valid (forest component-count accounting on $O = V \setminus U$, and endpoint-sum $2k = \sum_v (2 - \deg_{\mathcal{P}}(v))$ with twin-$K_2$ triangle exclusion $\deg_{\mathcal{P}}(s) + \deg_{\mathcal{P}}(s') \le 3$).
  - Lemma C(1)–(2) strong induction checked across every slack branch ($i = a, i = x, i \notin \{a, x\}$, $x = y$ vs $x \neq y$, and absent endpoints via dummy color $\bot$ with $c_\bot = 0$).
- **Section 3 (Leaf, Parallel Case 1, Series Case 2):**
  - Parallel $\rho_1, \rho_2$ exact, including $n_i = 1$ boundary (where $r_{2, i} - r_i = 0 \le d_{1, a} + d_{1, b}$).
  - Series increment-loop feasibility, safety inequalities (all checked at $t = 1$ boundary: $-t \le t - 2$ holds with equality at $t = 1$!), Subcase 4b separation ($p_a^0 \in [2, \min(n_a, t + o_a)]$, handling $\rho_2(G_a, x, y) = n_a$ where $x, y$ are already singletons on distinct paths), and Lemma C(1)/(2) reduction (including $M = 2, N \ge 3$ in $\mathrm{ham}$ and $M' = 0$ in 4a) are all airtight.
- **Section 4 (Case 3.1 & All 10 Case 3.2 Weak-Marked Spider Subcases):**
  - Wildcard reduction and dominance inequalities ($g_0(0)+1 \le g_2(1)$, $g_0(q-1)+1 \le j_2(q)$ / $g_2(p)$, monotonicity, and $h_1(p_1) \le g_1(p), h_2(p_1) \le g_2(p), j_2(p_2) \le g_2(p)$ via Lemma A(2)) checked across all 10 subcases, confirming dependence on $H_2 \neq \emptyset$ solely through $(n_2, s_2, p)$.
  - Scattering number proofs for omitted Subcases 3.2.1.5 and 3.2.2.5 checked ($H_{\text{sub } 5} = H_{\text{sub } 4} \setminus \{k_0 k_0'\}$; separating $k_0, k_0'$ forces $A \supseteq N(k_0)$, bounding the score $\le 1 - n_2 \le s(H_{\text{sub } 4})$ for urchin and $\le 5 - 2l - n_2 \le -1 \le s(H_{\text{sub } 4})$ for starfish $l \ge 3$).
  - Fixed Claim 3.2(c) (`c.1`, all 4 subcases of `c.2`, `c.3`), Auxiliary Lemma ($H_1 \setminus \{k\}$ Hamiltonian for $l \ge 4$, exact count $(2l - 2) - 4 = 2l - 6 \ge 2$ valid edges on $D'$), $g_1(1) = 1$, and $g_2(1) = 2$ (clockwise-successor argument for $x, y \in S$ ensuring $u \neq w$) all verified edge-by-edge without using $k_0 k_0'$.
- **Section 5 (Complexity & Witnesses):** $O(n)$ postorder evaluation given $T(G)$ (unit-cost integer arithmetic on $[-n, n]$) and $O(n + m)$ from adjacency lists are sound and properly scoped.

---

## 3. `verify.py` Execution & Independent AST Audit

- **Execution:** `.venv/bin/python -B -W error targets/giakoumakis-dmtcs232-jung-p4-tidy/verify.py` exited with code **`0`** and exact stdout matching `TARGET.md` and `PROOF.md` verbatim:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Sub'] unops=['Not', 'USub'] open_calls=1 nodes=6263
CLEAN_GIAKOUMAKIS97_JUNG_P4TIDY_OK base=17 u2=76 s2=76 u3=24 s3=24 c32=91 nested=4
ALL_CHECKS_PASSED
```
- **Independent AST Audit:** `lines=724`, `nodes=6263`, `imports=['ast', 'sys']`, `importfroms=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=['Add', 'Sub']`, `unops=['Not', 'USub']`, `fconsts=[]` (`0` float/complex literals, `0` divisions/mods/powers/shifts/bitwise ops, `0` `Decimal`/`Fraction`/`random`, `0` banned builtin calls, `1` `open` call strictly inside `ast_self_audit` at L15). Banned-substring scan confirmed every match lies inside docstring/self-audit/print strings or harmless helper identifiers (`open_calls`, `eval_leaf`, `eval_parallel`, `eval_series`, `eval_case32`).

---

## 4. Independent Clean-Room Verification (`/tmp/aud2_gia/clean_audit2.py`, deleted after run)

Wrote a zero-shared-code script using bitmask Held-Karp DP for exact $(n, s, \rho, \rho_1, \rho_2, \mathrm{ham}, \mathrm{hc})$, direct Rusu partner-count $P_4$-tidiness testing, and a clean-room modular decomposition evaluator:
- Verified **all `15,267` labeled $P_4$-tidy graphs on $n = 1, 2, 3, 4, 5, 6$ vertices** (`15,147` Jung, `120` non-Jung): `0` mismatches on the full 7-tuple $\tau$ and Jung predicate $J(\tau)$.
- Verified **all `548` unordered pairs** of `PROOF.md`'s fixed Claim 3.2(c) across Starfish Sub 4 and Sub 5 for $l \in \{4, 5, 6, 7\}$ (all valid Hamiltonian paths avoiding $k_0 k_0'$).
- Verified **`262`** Lemma C(1) constructive instances against exact backtracking (`0` mismatches).
- Verified **`151`** weak-marked spiders up to $n = 10$ across all 10 subcases (Urchin $l \in \{2,3,4\}$, Starfish $l \in \{3,4\}$, $11$ choices of $H_2$) and **`300`** random multi-child ($k \in \{2,3,4\}$) Parallel/Series compositions up to $n = 10$ (`0` mismatches), plus the $n = 11$ non-Jung-child witnesses `urchin(l=2, sub=4/5) °2 3-sun`.

**Exact verbatim clean-room stdout (exit `0`):**
```text
CLEAN_ROOM_AUD2_OK lemma_c=262 claim32c_pairs=548 exhaustive_n_le_6_p4tidy=15267 (jung=15147) spiders_n_le_10=151 random_series_parallel=300 witnesses_n11_ok=2
```

---

## 5. Markdown, Delimiter, Leak & Disclaimer Audit

- **`TARGET.md`:** `backticks=158` (even), `$$=0` (even), `single-$=100` (even, raw & backtick-stripped), `0` disallowed leaks (only YAML frontmatter `owner: scout-4`), accurate disclaimers ("not externally peer reviewed and not formalized in Lean 4").
- **`PROOF.md`:** `backticks=224` (even), `$$=14` (even), `single-$=2576` (even, raw & backtick-stripped), `0` leaks, `0` references to `notes/` or board `#seq`s, accurate scope/non-claims and disclaimers.

---

## 6. Blocking Issues vs. Non-Blocking Minor Nits

- **Blocking issues:** **None (`0`).**
- **Non-blocking minor nits (`4`):**
  1. `PROOF.md` Lemma A(1) says "path of length $\ge 2$" to mean $\ge 2$ vertices ($\ge 1$ edge), matching $|Q_x| \ge 2$ in Lemma A(3).
  2. `TARGET.md` / `PROOF.md` phrasing "cutset, including $S = \emptyset$" relies on the standard cutset requirement $c(G \setminus S) \ge 2$ (so $\emptyset$ applies only to disconnected graphs, as in `verify.py` L224).
  3. `PROOF.md` §4.2 Urchin Sub 4/5 $g_2(0) \ge 3$ at $l = 3$ is stronger than Lemma B(2) alone ($2k \ge 4 \implies k \ge 2$) and follows immediately because $k = 2$ forces endpoints $\{s_1, s_2, k_1, k_2\}$, isolating $[s_1, k_1]$ and $[s_2, k_2]$ and leaving $\{k_0, s_0, k_0'\}$ uncovered.
  4. `TARGET.md` L52 / `PROOF.md` L255 cite "`float`/`pow` in L1 docstring" (specifically L7 of the L1–L8 module docstring); user helper names `eval_*` contain substring `eval` without invoking builtin `eval`.
