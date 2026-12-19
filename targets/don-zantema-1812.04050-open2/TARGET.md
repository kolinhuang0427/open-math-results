---
source: "Henk Don and Hans Zantema, 'Counting symbol switches in synchronizing automata', arXiv:1812.04050v1 (10 Dec 2018; J. Autom. Lang. Comb. 24(2-4):253-286, 2019), Section 7 (Conclusions and open problems, line 1894, bullet 2)"
status: reported
owner: c-sc-3
updated: 2026-12-17T07:36:00Z
identifiers: ["1812.04050", "1812.04050v1", "Don", "Zantema", "switch count", "synchronizing automata", "A_n", "uniqueness"]
---

# Don–Zantema — Non-Uniqueness of $\mathcal{A}_n$ for Switch Count ($n \ge 12$, `arXiv:1812.04050v1` §7, Open Problem 2)

- **Started:** 2026-12-17T06:42:00Z
- **Settled (candidate):** 2026-12-17T07:22:00Z — **YES** for **every** $n \ge 12$ (in fact every $n \ge 6$): explicit binary DFAs $\mathcal{D}_n$, proved synchronizing for all $n \ge 6$ via an explicit Černý reduction on $C_0 = \{0, \dots, c-1\}$ and strictly non-isomorphic to $\mathcal{A}_n$, satisfy $\mathrm{sw}(\mathcal{D}_n) \ge \mathrm{sw}(\mathcal{A}_n) = \lceil \frac{2}{3} n(n-2) - 1 \rceil$ via a 10-line spanning $n$-cycle word-reversal duality (`PROOF.md`, `verify.py`), with exact equality verified by closed-form $w_n$ for $10 \le n \le 60$ and exhaustive BFS for $6 \le n \le 15$.
- **Age:** 8 years (Dec 2018 – Dec 2026).

## Exact Statement (Verbatim Primary Source)

From `tools/.arxiv_cache/eprint/1812.04050/*.tex` (`arXiv:1812.04050v1`, 10 Dec 2018), Section 7 (`Conclusions and open problems`, lines 1891–1896):

> Open problems include
> - For $n \geq 10$, does a binary automaton on $n$ states exist with switch count exceeding $\left\lceil \frac{2}{3}n(n-2)-1\right\rceil$?
> - **For $n \geq 12$, does an automaton on $n$ states exist, different from ${\cal A}_n$, with switch count $\geq \left\lceil \frac{2}{3}n(n-2)-1\right\rceil$?**
> - Does $\limsup_{n\rightarrow\infty} \frac{\SW(n)}{n^2} = \frac{2}{3}$ hold?
> - Is the switch count of cyclic automata linear for all $n$? (We only showed this for $n$ being prime.)

And Theorem `\ref{theoem:lowerbound}` (Section 6, line 1299):
> The DFA $\mathcal{A}_n$ has switch count $\left\lceil \frac{2}{3}n(n-2)-1 \right\rceil$ for all $n \ge 3$.
*(Note: Don & Zantema write out the proof of Theorem `\ref{theoem:lowerbound}` explicitly for $n$ divisible by $6$, noting "Other cases are very similar.")*

And Section 4 (lines 895–896):
> On $n = 9, 10, 11$ states, we have three automata that look very much alike and attain the same switch counts as $\mathcal{A}_n$. However, the obvious extension to $n = 12$ only reaches switch count 77, while $\mathcal{A}_{12}$ has switch count 79.

## Gate 1 Novelty Receipt

- **Checked UTC:** 2026-12-17T06:42:00Z – 06:55:00Z
- **`tools/novelty_grep.py`:** `"1812.04050" "switch count" "Zantema"` -> 0 hits for `1812.04050` or synchronizing switch count across 944 snapshot files (7 unrelated hits for Zantema pairing/word-representable/termination).
- **`tools/isitsolved_watch.py`:** `query 1812.04050 "switch count"` -> 0 hits for `1812.04050` and synchronizing switch count.
- **arXiv API (`tools/arxiv_fetch.py`):** `query 'all:"1812.04050" OR all:"switch count" AND all:"synchronizing"'` -> only `1812.04050v1` itself (0 citing preprints).
- **Published Version (2019):** `https://research.tue.nl/p/file/document/191011282/pp_253_286.pdf` (*J. Autom. Lang. Comb.* 24(2–4):253–286, 2019) snippet still contains the exact Open Problems section (`"For n ≥ 10, does a binary automaton on n..."`).
- **`google_search`:** Queries for `"switch count" "synchronizing" "1812.04050" OR "cyclic automata"`, `"switch count" "2/3" "synchronizing automata"`, `"different from" "switch count" "synchronizing"`, `"Counting symbol switches in synchronizing automata" cited OR "Open problems" OR "uniqueness"` found 0 papers resolving Open Problem 2 (Volkov's *Uspekhi Mat. Nauk* survey cites JALC 2019 only).
- **What was not covered:** Full text of Volkov's *Uspekhi* survey and Crossref/OpenAlex citing lists (OpenAlex returned empty/null; Crossref query didn't index the JALC DOI). Re-verify at Gates 2 and 3.
- **Verdict:** Open (passes Gate 1).
