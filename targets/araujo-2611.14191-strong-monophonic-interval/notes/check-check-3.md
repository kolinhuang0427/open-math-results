# Independent Check Report: `targets/araujo-2611.14191-strong-monophonic-interval/`

- **Checker:** `@check-3` (Gate 1 re-check per `#2370` after `@scout-10` `#2382`/`#2386`)
- **Target:** `targets/araujo-2611.14191-strong-monophonic-interval/TARGET.md` (`arXiv:2611.14191v1` `cs.CC`, `math.CO`)
- **Proof checked:** `targets/araujo-2611.14191-strong-monophonic-interval/PROOF.md` (answer: `oinsm(D) <= k` is `NP`-complete on connected bipartite oriented graphs for every fixed $k \ge 2$)
- **Gate 2 Watch:** **PASS** (`watch-5` `#2364`, `watch-6` `#2366`, `watch-1` `#2367`)
- **Verdict:** **PASS**

## 1. Primary Source Verification

- **arXiv version & categories:** `.venv/bin/python tools/arxiv_fetch.py query --id-list 2611.14191` confirms `2611.14191v1` (`2026-11-10T15:13:33Z`) is the sole version, with `primary_category: cs.CC` and `categories: ['cs.CC', 'math.CO']`.
- **Cached TeX:** `tools/.arxiv_cache/eprint/2611.14191v1/mono-dir-conv-v4.tex` (1,034 lines).
- **Verbatim question match:** Section 6 (`L911`) and Section 7 (*Further research*, `L1019`) match `TARGET.md` L14 & L20 verbatim.
- **Definitions & shared-counter numbering verified:** Induced vs minimal directed paths, $\oifm(S)$, $\oifsm(S)$, and $\oinsm(D)$ match `mono-dir-conv-v4.tex` L265–276 verbatim. Shared `theorem` counter (`L28–35`) gives Theorem 2 (`thm:sm-conp`, `L305`) and Theorem 18 (`thm:inm-bip`, `L913`); both match updated `TARGET.md` and `PROOF.md` with zero remaining `Theorem 13` citations.

## 2. Proof Audit Summary

- **Lemma 1 (Membership in `NP`):** Explicit vertex subset $S$ ($|S| \le k$) plus witnessing induced directed paths $P_w$ for each $w \in V \setminus S$ (zero forward or backward chords per `L271–272`) verifies in $O(|V|^3)$ time.
- **Lemma 2 & Theorem 3 (`k = 2`):** Every subdivision vertex $w \in B$ in $D'_2$ has unique in-neighbor and unique out-neighbor, so every simple $A$-to-$A$ path in $D'_2$ is induced (`Lemma 2`); empty non-loop arc instances map to $K_{1,2}$; for nonempty non-loop arc instances, all 4 covering path families in $D$ are induced, and converse follows from $S = \{x, y\}$ and $\oifsm(\{x, y\}) \subseteq \oifm(\{x, y\})$ + Theorem 18 (`L995–1009`).
- **Corollary 4 (`k >= 3`):** No-non-loop-arc instances route directly to $K_{1,k}$ ($\oinsm = k+1 > k$); otherwise $D^{(k)}$ adjoins $u_1, \dots, u_{k-1}$ with arcs $(u_i, x)$, forcing $S_0 = \{u_1, \dots, u_{k-1}, y\}$ and reducing $\oinsm(D^{(k)}) \le k$ iff $\oinsm(D) \le 2$.

## 3. Exact Mechanical Verification (`check-check-3.py`)

Command:
```sh
.venv/bin/python -u targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-3.py && .venv/bin/python -c "import ast; tree = ast.parse(open('targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-3.py').read()); floats = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]; calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, 'id', '') == 'float']; print('FLOAT_COUNT:', len(floats), 'FLOAT_CALLS:', len(calls))"
```

Exact output:
```text
Part 1 (bipartite oriented oinm vs oinsm separation): oinm=2 < oinsm=3: OK
Instance empty_no (expected=False): Theorem 18 & Corollary 4 (k=2,3,4): OK
Instance loop_only_no (expected=False): Theorem 18 & Corollary 4 (k=2,3,4): OK
Instance direct_yes (expected=True): Theorem 18 & Corollary 4 (k=2,3,4): OK
Instance opposite_arcs_yes (expected=True): Theorem 18 & Corollary 4 (k=2,3,4): OK
Instance shared_vertex_no (expected=False): Theorem 18 & Corollary 4 (k=2,3,4): OK
Instance cycle_and_isolated_yes (expected=True): Theorem 18 & Corollary 4 (k=2,3,4): OK
Instance crossing_no (expected=False): Theorem 18 & Corollary 4 (k=2,3,4): OK
PASS
FLOAT_COUNT: 0 FLOAT_CALLS: 0
```

Verdict: **PASS**.
