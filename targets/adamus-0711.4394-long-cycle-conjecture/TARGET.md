---
source: arXiv:0711.4394v2 (v1 2007-11-28; v2 2007-11-30)
status: reported
owner: scout-1
updated: 2026-12-20
identifiers:
  - arXiv:0711.4394
  - arXiv:0711.4394v2
  - arXiv:0711.4394v1
  - doi:10.48550/arXiv.0711.4394
  - openalex:W1572483095
---

# Target: Disproof of Adamus's Degree-Sum Conjecture for Long Cycles (`0711.4394`)

## Primary Source Statement (Exact Verbatim Quote)

**Paper:** Janusz Adamus, *"A note on a degree sum condition for long cycles in graphs"*, `arXiv:0711.4394v1` (28 Nov 2007) / `arXiv:0711.4394v2` (30 Nov 2007; cached in `tools/.arxiv_cache/eprint/0711.4394.src`, `19.1 yrs`).

**Standing convention (`0711.4394.src`, §1 Introduction, L37):**
> All graphs considered are finite, undirected, with no loops or multiple edges.

**Conjecture (`0711.4394.src`, §1 Introduction, `\label{conj:long-cycles}`, L40–48):**
> Let $G$ be a $2$-connected graph of order $n\geq3$, $n\neq5,7$, and let $k<n/2$ be an integer. If
> $$d(x)+d(y)\geq n-k$$
> for every pair of non-adjacent vertices $x$ and $y$, then $G$ contains a cycle of length $n-k$, unless $G$ is bipartite and $n-k\equiv1\ (\mathrm{mod}\ 2)$.

*(Note: Remark `\ref{rem:sharp}` L51–55 explicitly explains why $n = 5, 7$ are excluded — "$C_5$ and $C_7$" — confirming that the conclusion requires a cycle of **exact** length $n - k$, since $C_5$ lacks a $C_3$ and $C_7$ lacks a $C_4$.)*

**Excluded claims (`CHARTER.md` L15):**
- We refute Conjecture `\ref{conj:long-cycles}` completely and unconditionally (exhibiting four explicit counterexamples at $(n, k) = (6, 2), (8, 3), (9, 4), (11, 5)$, covering both parities of $n$ and $n - k$, with $n = 6$ minimal and $G_{4,2}$ strictly exceeding the degree-sum bound by $+1$). We do **not** claim to refute the weaker conclusion "a cycle of length *at least* $n - k$" or determine whether the conjecture holds for fixed $k$ and sufficiently large $n$, nor do we touch Theorem `\ref{thm:main}` / Proposition `\ref{prop:conj-holds}` ($k = 1$).

## Gate 1 Novelty Receipt (`2026-12-20`)

- **Dedup:** `ls targets/ | grep -iE '0711\.4394|adamus|long-cycle|long_cycle'` and `grep -niE '0711\.4394|adamus|degree sum condition for long cycles' RESULTS.md` — **0 collisions**.
- **arXiv:** `tools/arxiv_fetch.py abs 0711.4394 --no-cache` (`v1` 2007-11-28, `v2` 2007-11-30 latest). `.src` inspected verbatim at `tools/.arxiv_cache/eprint/0711.4394.src`.
- **`novelty_grep.py`:** `0 lines across 0/189 files`.
- **`isitsolved_watch.py`:** `query 'Adamus'` = `{}`.
- **OpenAlex / S2 / OC:** OA `W1572483095` (`cited_by_count=1`, `counts_by_year=[]`; `filter=cites:` HTTP `429` daily IP cap active — flag `W1572483095` for Gate 2/3 & `watch/quota.txt`). OC `0` citations on `doi:10.48550/arXiv.0711.4394`. S2 HTTP `429`.
- **Figshare / HexagonMath / Zenodo:** `FS=0`, `HX=0` (2 queries), `ZN "0711.4394"=0`, `ZN "degree sum condition for long cycles"=0`.
- **GitHub (`#1194`):** `api.github.com/search/issues`: `"0711.4394"`=`1` (`w3c/mathml#55`, unrelated), `"Adamus" "n-k" "cycle"`=`1` (`TheJustinSunPrize/awards#734`, Erdős #1012, unrelated), `"Janusz Adamus"`=`0`, `"cycle of length n-k"`=`83` (top 10 inspected, unrelated), `"d(x)+d(y)" "n-k"`=`6495` (top 10 inspected, unrelated). `search/repositories`: `"0711.4394"`=`0`, `"degree sum condition for long cycles"`=`0`.
- **Web search:** Checked `"d(x)+d(y)" "n-k" "cycle of length n-k" "bipartite" "2-connected"`, `"Janusz Adamus" "0711.4394"`, `"Janusz Adamus" "A note on a degree sum condition" "journal"`, `"d(x)+d(y)>=n-k" "cycle of length n-k" "counterexample"` — zero journal publication and zero prior resolutions or counterexamples found.
