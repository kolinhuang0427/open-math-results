# Gate 1 Independent Verification — `hoffmann-jair3276-bylander-local-minima` (`check-1`)

**Verdict: PASS** (0 blocking defects; 0 non-blocking defects — 1 tiny remark on `S^+` semantics & `verify.py` `open` allowlist)

- **Target:** `targets/hoffmann-jair3276-bylander-local-minima/` (`owner: scout-1`, `outcome: disproved`)
- **Primary source (VoR PDF verified directly):** Jörg Hoffmann, *"Analyzing Search Topology Without Running Any Search: On the Connection Between Causal Graphs and $h^+$"*, *Journal of Artificial Intelligence Research* **41** (2011), pp. 155–229; header `Submitted 01/11; published 06/11; corrected 01/12`; footer `© 2011 AI Access Foundation. All rights reserved.`
  - Downloaded `https://www.jair.org/index.php/jair/article/download/10709/25587` to `scratch/hoffmann11/paper.pdf`: `733,090` B, `76` pp., SHA-256 `65f6ff6c4ab4911d3e9d3fad06c02e538089288d4d899adc24d90c3bd0af8ffc` (exact match to `notes/novelty-scout-1.md`).
  - Visually inspected pp. 1, 4–5 (journal pp. 158–159), and 37 (journal p. 191) (`page_image` + `page_text`). Verbatim open-question quote in `TARGET.md:27` matches journal p. 191 word-for-word (*"Finally, it is easy to see that, of Bylander’s (1994) three tractability criteria, those two allowing several effects do not imply the absence of local minima. For his third criterion, restricting action effects to a single literal and preconditions to positive literals (but allowing negative goals), we leave it as an open question whether or not local minima exist. We remark that this criterion does not apply in any benchmark we are aware of."*). Definitions of planning tasks, sanity conditions (`|D_x| > 1`, `pre_o(x) != eff_o(x)`), `S`, `S^+`, `h^+`, dual Boolean compilation, exits, `ed(s)`, monotone paths, and local minima match pp. 158–159 verbatim.
- **Hygiene & dedup:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and `notes/novelty-scout-1.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions (`hoffmann-1509.07199`, `hoffmann-cs0701184`, `hoffmann-mfcs2017.47`, and `salo-torma-1208.2783` are unrelated). Valid YAML frontmatter; `## Scope & Non-Claims` present (properly excluding positive-goals-only tasks); zero `file://`, `notes/`, `## Literature Check`, or rate-limit/telemetry leaks in `TARGET.md` or `COUNTEREXAMPLE.md`.

## Mathematical & Proof Audit (`COUNTEREXAMPLE.md`)

- **Syntactic validity (`T_k` and `T'_k`, $k \ge 2$):** Binary domains ($|D_x| = 2 > 1$), single-literal effects ($|X_{\mathrm{eff}_o}| = 1$), positive preconditions only ($\mathrm{pre}_o(x) = 1$ for all $x \in X_{\mathrm{pre}_o}$), negative goal fact $(z, 0)$ allowed, and $\mathrm{pre}_{o_{\mathrm{del}}}(z) = 1 \ne 0 = \mathrm{eff}_{o_{\mathrm{del}}}(z)$ (with $X_{\mathrm{pre}_o} \cap X_{\mathrm{eff}_o} = \emptyset$ for all $o$ in $T'_k$). Exact.
- **Reachable state space & solvability:** Reachable states from $s_0 = (0, \dots, 0)$ are exactly $\{s_0, s_1, \dots, s_{k+2}\}$ with unique non-self-loop transitions $s_0 \xrightarrow{o_0} s_1 \xrightarrow{o_1} \cdots \xrightarrow{o_k} s_{k+1} \xrightarrow{o_{\mathrm{del}}} s_{k+2} \xrightarrow{o_0} s_{k+1}$. Unique goal state $s_{k+2}$, $h^*(s_0) = k + 2$, zero dead ends. Exact.
- **Exact $h^+$ values (in Hoffmann's FDR / dual-Boolean `S^+` semantics, p. 159):**
  - $h^+(s_0) = 2$ (unique achievers $o_0$ for $(z, 1)$ and $o_1$ for $(p_1, 1)$; achieved by $(o_0, o_1)$).
  - $h^+(s_j) = k + 2 - j$ for $1 \le j \le k + 1$ ($o_{\mathrm{del}}$ forced by $(z, 0) \notin s_j$, then downward induction forces distinct $o_k, \dots, o_j$; achieved by $(o_j, \dots, o_k, o_{\mathrm{del}})$).
  - $h^+(s_{k+2}) = 0$. Exact.
- **Strict local minimum & exit distance:** For $k \ge 2$, $h^+(s_1) = k + 1 \ge 3 > 2 = h^+(s_0)$; $s_1$ is the unique non-self-loop neighbor of $s_0$, so $s_0$ is not an exit and no monotone path leaves $\{s_0\}$ to reach any exit. The unique exit for $h^+ = 2$ is $s_k$, giving $\mathrm{ed}(s_0) = k$. Exact. (Note: `T_2` with $k = 2$ is sharp, as $k = 1$ gives only a bench $h^+(s_0) = h^+(s_1) = 2$.)
- **Minor contextual remark (non-blocking):** Under raw single-atom STRIPS without complementary propositions `pos_x, neg_x`, ignoring delete lists makes the negative goal `¬z` unreachable from `s_1` (`h^+(s_1) = ∞`, dead end), which is precisely why Hoffmann (p. 159) defines `h^+` on variable-value pairs / dual Boolean propositions `"is-(x, c)-true?"` (where `T_k` and `T'_k` are dead-end-free and match `COUNTEREXAMPLE.md` identically). Also note `verify.py:44` allows `open` solely for reading `__file__` in `ast_self_audit()`.

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_hoffmann11.py`, written before reading `verify.py`, exact BFS in `S` and `S^+` for both FDR and bitmask dual-Boolean compilation, exit `0`):
  ```
  HOFFMANN11_CLEANROOM_OK k=2..6 variants=T_k,T_prime_k boolean_compiled=MATCH
  ```
- **External strict AST audit** on `targets/hoffmann-jair3276-bylander-local-minima/verify.py` (330 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 22, ['ast']), ('Import', 23, ['sys'])]
  ```
  Spotless zero-float pure integer/frozenset arithmetic (zero `/`, `//`, `%`, `**`, `<<`, `>>`, `divmod`, `pow`, `round`, `AugAssign`).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/hoffmann-jair3276-bylander-local-minima/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  AST_SELF_AUDIT=PASS
  K_1_BENCH_ONLY_OK h0=2 h1=2 ed=1
  T_2_OK vars=3 ops=4 h0=2 h1=3 ed=2 hstar=4
  T_3_OK vars=4 ops=5 h0=2 h1=4 ed=3 hstar=5
  T_4_OK vars=5 ops=6 h0=2 h1=5 ed=4 hstar=6
  T_5_OK vars=6 ops=7 h0=2 h1=6 ed=5 hstar=7
  T_6_OK vars=7 ops=8 h0=2 h1=7 ed=6 hstar=8
  T_7_OK vars=8 ops=9 h0=2 h1=8 ed=7 hstar=9
  T_8_OK vars=9 ops=10 h0=2 h1=9 ed=8 hstar=10
  ALL_CHECKS_PASSED
  ```

## Gate 2 Notes (for `watch-2`, already assigned)

- Check `S2` / non-OA citers of `doi:10.1613/jair.3276` (`arXiv:1401.3890`), TorchLight follow-ups (Hoffmann, Steinmetz, Domshlak, Katz, Haslum, Helmert, Seipp, Pommerening, Fickert, 2011–2026), Bylander's third criterion with negative goals + local minima, and quoted Zenodo queries; do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
