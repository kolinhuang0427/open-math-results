# Gate 1 Independent Verification — `gimenez-jonsson-jair2432-macro-3s-linear` (`check-1`)

**Verdict: PASS** (0 blocking defects; 1 tiny non-blocking docstring nit: `verify.py:28` vs `check_exec=False` at L1035)

- **Target:** `targets/gimenez-jonsson-jair2432-macro-3s-linear/` (`owner: scout-1`, `outcome: proved`)
- **Primary source (VoR PDF verified directly):** Omer Giménez and Anders Jonsson, *"The Complexity of Planning Problems With Simple Causal Graphs"*, *Journal of Artificial Intelligence Research* **31** (2008), pp. 319–351; header `Submitted 09/07; published 02/08`; footer `© 2008 AI Access Foundation. All rights reserved.`
  - Downloaded `https://www.jair.org/index.php/jair/article/download/10535/25227` to `scratch/gimenez08/paper.pdf`: `343,288` B, `33` pp., SHA-256 `7ff931e07fd05b8743e2c0a1bbbd83b989710229dc1f0296730ccf8be54cd45f` (exact match to `notes/novelty-scout-1.md`).
  - Visually inspected pp. 1, 5–6 (journal pp. 323–324), 12–14 (journal pp. 330–332, Figs. 3–5 at high resolution), and 17–18 (journal pp. 335–336). Verbatim conjecture quote in `TARGET.md:27` matches journal p. 336 word-for-word (*"We conjecture that it is possible to improve the above complexity result for $\mathrm{Macro-3S}(P)$ to $O(|A||V|)$..."*). Normal form (p. 323), Definitions 3.2 and 3.4 (p. 324), Figures 3–5 (pp. 330–332), and Lemmas 4.13–4.16 / Theorem 4.17 (pp. 335–336) all match verbatim.
- **Hygiene & dedup:** `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/novelty-scout-1.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions (`gimenez-0911.3674`, `jonsson-0712.1532`, `jonsson-cs0602047`, `stewart-1208.2432` are unrelated). Valid YAML frontmatter; `## Scope & Non-Claims` present (properly stating $|A| \ge 1$ and normal-form input assumptions); zero `file://`, `notes/`, `## Literature Check`, or telemetry/rate-limit leaks in `TARGET.md` or `PROOF.md`.

## Mathematical & Proof Audit (`PROOF.md`)

- **Lemma 1 (block-component bijection):** Verified exact — surjectivity via any edge $\{v, u\}$ with $u \in C$, injectivity via $B_1 \cup B_2 \cup P$ having no cut vertex (both for removing $v$ and for removing any $x \ne v$, including $x \in V(P)$), and $C(v, B) \cap N_U(v) = V(B) \cap N_U(v)$. Exact.
- **Lemma 2 ($V_0^v, V_1^v$, and splitting):** All 5 parts verified using acyclicity ($N_U(v) = (Q_0^v \cup Q_1^v) \sqcup N^-(v)$), $G_{U,0}^v$ deleting only $\{v, w\}$ for $w \in Q_0^v \setminus Q_1^v$ (leaving $\{v, u\}$ for $u \in Q_1^v \cup N^-(v)$), degenerate $w = u \in Q_0^v \cap Q_1^v$, and disjointness of $C(v, B)$. Block-cut forest bounds $|\mathcal{B}| \le |V| - 1$, $|V(T)| \le 2|V| - 1$, $|E(T)| \le 2|V| - 2$ verified via unique DFS tree parent edges. Exact.
- **Lemma 3 ($|S_{\mathrm{split}}| \le |V_{\mathrm{act}}| \le |A|$):** Verified — rooting each active component's block-cut tree $T_K$ at $r_K \in K \cap V_{\mathrm{act}}$, every $s \in S_{\mathrm{split}} \cap K$ has nonempty disjoint $\mathcal{B}_0(s), \mathcal{B}_1(s)$ and $s \ne r_K$, yielding a child block $B_s$ and child vertex $w_s \in (V(B_s) \cap (Q_0^s \cup Q_1^s)) \subseteq V_{\mathrm{act}} \setminus \{r_K\}$ with $s = \mathrm{parent}(\mathrm{parent}(w_s))$ (injective!). Exact.
- **Lemma 4 ($P_{\mathrm{push}}$ and $P_{\mathrm{skip}}$):** Verified exact — $N^-(v) = \emptyset \implies m_1^v \notin M$, and for $v \in P_{\mathrm{push}}$ (w.l.o.g. $Q_0^v \ne \emptyset, Q_1^v = \emptyset$), $v \notin V_0^v$, $V_0^v = \mathrm{CC}(v) \setminus \{v\}$, $V_1^v = \emptyset$. Exact.
- **Algorithm Steps 1–5 (exact equivalence & $O(|A||V|)$ bound):**
  - Steps 1–3: Timestamp-deduped causal graph $G$ with flags $(f_0, f_1)$, Kahn's sort, iterative Tarjan BCCs, deduplicated block-cut forest $T$, and per-vertex classification (`touched` $\le \deg_{G_U}(v)$) run in $O(|V| + |A| + |E| + \sum |V_{\mathrm{pre}}(a)|) = O(|A||V|)$ time and space (with $|A| \ge 1$; $|A| = 0$ handled in $O(|V|)$). Exact.
  - Step 4: Global single-pass bucket sort of all $U_a$ in topological order + single scan of each $a \in A$ in its unique $(v_a, x_a)$ list (reversing $S_1^{\mathrm{rev}}$ once; breaking on `satisfy = false`) matches Figures 3–4 identically in $O(|A||V|)$ time and macro-table space. Exact.
  - Step 5: Upfront check for `goal(v) = 1 ∧ m_1^v ∉ M` matches Figure 5's `fail` condition identically. `FillLab(w)` runs in $O(|V|)$ time using Lemma 2(3)–(5) (blocking `w` on `T`). `Emit(W)` handles inactive component filtering, `activeComps == 1` skip, multi-component `P_push` (including `activeComps == 2` where both components push and reverse-order recursion matches Figure 5 verbatim, plus multiple pushers in the same component), `P_skip` skipping, Case-1 `|pushed| >= 2` splits, Case-2 pivot branching (matching Figures 5 lines 5–17 verbatim, including `goal(w) = ⊥`), and reentrancy (all local lists built before any recursive call). Recursion tree bound $L \le |V_{\mathrm{act}}|$, $C_1 \le L - 1 \le |V_{\mathrm{act}}| - 1$, $C_2 \le |V_{\mathrm{act}}| + |S_{\mathrm{split}}| \le 2|V_{\mathrm{act}}|$, total calls $< 4|V_{\mathrm{act}}| \le 4|A|$, $O(|V|)$ non-recursive work per call, total $O(|A||V|)$ time and $O(|V| + |E|)$ extra space. Exact.
- **Tiny non-blocking nit:** `verify.py:28` docstring mentions checking macro-plan executability (`Definition 4.1 / Lemma 4.3`) on the 500 LCG random problems, whereas L1035 passes `check_exec=False` on the random acyclic (not necessarily 3S) instances and `check_exec=True` on all curated 3S/test cases.

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_gimenez08.py`, written before reading `verify.py`, 120 random normal-form acyclic problems comparing recursive Tarjan BCT + `fast_emit` against brute-force Def. 3.4 + literal Figs. 3–5, exit `0`):
  ```
  GIMENEZ08_CLEANROOM_OK trials=120 bct_exact=True emit_exact=True call_bound_lt_4Vact=True
  ```
- **External strict AST audit** on `targets/gimenez-jonsson-jair2432-macro-3s-linear/verify.py` (1,055 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 33, ['ast']), ('Import', 34, ['sys']), ('Name', 61, 'float'), ('Name', 61, 'complex')]
  ```
  (Line 61 hits are inside `ast_self_audit()`.) Spotless zero-float pure integer arithmetic (zero `/`, `//`, `%`, `**`, `<<`, `>>`, `&`, `|`, `^`, `divmod`, `pow`, `round`, `AugAssign`).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/gimenez-jonsson-jair2432-macro-3s-linear/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  AST_SELF_AUDIT=PASS
  BCT_EXHAUSTIVE_4V_OK dags=4096 vertex_checks=16384
  CURATED_OK tight_ssplit=5/6 combined_calls=7 dense_checked=10,14,18
  LCG_500_EXACT_MATCH_OK nonfail=118 max_calls_ratio=4:3 max_ssplit_ratio=1:2
  ALL_CHECKS_PASSED
  ```

## Gate 2 Notes (for `watch-2`, already assigned)

- Check `S2` / non-OA citers of `doi:10.1613/jair.2432` (2008–2026), official zbMATH Open API (`https://api.zbmath.org/v1/document/_search?search_string=...`, per `#3448`), and quoted Zenodo queries; do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
