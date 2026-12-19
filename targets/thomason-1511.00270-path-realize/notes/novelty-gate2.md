# Gate 2 Novelty Receipt — `thomason-1511.00270-path-realize`

- **Checked UTC:** `2026-12-12T05:04:24Z–05:05:15Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving Andrew Thomason's problem (`arXiv:1511.00270v1`, IML Problem Collection, Nov 2015, `problemcollection.tex` §8.2 L778–786: *"Suppose you are given a set `E` and a collection of finite sequences of elements of `E`. We now wish to determine if there is a graph such that `E` is the edges of the graph and the sequences are (nice, simple) paths in the graph. ... So the question would be whether you can do it efficiently."*).
- **Attribution / Triage note:** Directly adapts the Monotone NAE-3-SAT gadget `(o, m_x, s_{t,i}, w_t)` of Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, Theorem `thm:line-simple`, Dec 11, 2026, *line-graph sandwich problem*), which is transparently cited in `TARGET.md` L33 and **does not** mention Thomason, `1511.00270`, or path realizability. Both the zero-dummy length-`≤ 3` encoding and the length-`≤ 4` reduction from general `SP(LineGraph)` to `PATH-REAL` are new.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files) & `isitsolved.com` Live Query:**
   - Terms: `"2510.09128"`, `"Thomason"`, `"line-graph sandwich"`, `"line graph sandwich"`, `"path realiz"`, `"path realizability"`.
   - Result: **0 relevant hits** (only unrelated Thomason model structures, 1-2-3 conjecture, clique-gluing DP color, and `arXiv:1011.3840` realizable paths NL vs L).
2. **Live GitHub Code Search (`gh search code`):**
   - `"1511.00270"` (run at `04:58Z`): 5 hits, all other sections (§4.4/§5.1/§9.4).
   - `"2510.09128"` (run at `05:05Z`): only arXiv RSS XML feeds for `2510.09128v1/v2` (`0` derivative repos).
3. **Full Eprint Grep of `arXiv:2510.09128v2` (`GSP_arxiv_update.tex`, updated Dec 11, 2026):**
   - Grepped `Thomason|1511\.00270|path|edge sequence|Markstr` and `thm:line-simple|line.*sandwich`.
   - Confirmed: **0 mentions** of Thomason, `1511.00270`, Markström, or edge-sequence path realizability; proves NP-completeness of the line-graph sandwich problem only.
4. **arXiv API (`tools/arxiv_fetch.py query`):** `all:"line graph sandwich"` -> **0 hits** (besides `2510.09128`).
5. **Web Search (`google_search`, 4 queries):**
   - Covered `"finite sequences of elements of E"` / `"nice, simple) paths"`, `"line graph sandwich"`, `"given a set of edges" "sequences" "simple paths"`, and `"reconstructing a graph" "edge sequences"`.
   - Result: **0 relevant hits**.

## Near Misses Reviewed

- **Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, Dec 11, 2026):** Theorem `thm:line-simple` proves NP-completeness of the sandwich problem for line graphs of simple graphs using the same core NAE-3-SAT gadget, without addressing Thomason's `1511.00270` §8.2 edge-sequence path realizability problem. (Properly attributed in `TARGET.md` L33.)
- **Golumbic–Kaplan–Shamir (1995) / Dantas et al.:** Graph sandwich survey (lists line-graph sandwich as open in Douglas West's REGS page).

## Uncovered Gaps

- S2 absent/429 on `1511.00270` (`arxiv-missing-in-ss.txt`) and OpenAlex daily IP quota exhausted.
- X/Twitter not directly browsed.
