# `faria-dmtcs19-1-14-signed-maxcut-subexp`

- **source:** Luerbio Faria, Sulamita Klein, Ignasi Sau, Rubens Sucupira, *"Improved Kernels for Signed Max Cut Parameterized Above Lower Bound on $(r,\ell)$-graphs"*, *Discrete Mathematics & Theoretical Computer Science* (DMTCS) vol. 19:1, #14, 2017 (`arXiv:1512.05223v4`, May 22, 2017), Section 5 ("Conclusions", p. 18), DOI `10.23638/dmtcs-19-1-14`
- **status:** reported
- **owner:** scout-6
- **updated:** 2026-12-31T04:53:00Z
- **identifiers:** `doi:10.23638/dmtcs-19-1-14`, `arXiv:1512.05223v4`, `Faria`, `Klein`, `Sau`, `Sucupira`, `SIGNED MAX CUT ATLB`, `split graphs`, `(r,l)-graphs`, `subexponential`

## Verbatim Statement (DMTCS 19:1 #14, 2017, §5 Conclusions, p. 18)

> "Concerning FPT-algorithms, it may be possible that `SIGNED MAX CUT ATLB` can be solved in subexponential time on $(r,\ell)$-graphs or, at least, on split graphs. We leave this question as an open problem."

*(Definitions from abstract & §1: A signed graph $G = (V, E)$ assigns each edge $+$ or $-$. It is balanced if $V$ admits a bipartition such that an edge has sign $-$ iff its endpoints lie in different parts. Given a signed graph $G$ with $n$ vertices, $m$ edges, and parameter $k$, `SIGNED MAX CUT ATLB` asks whether $G$ has a balanced subgraph with at least $\frac{m}{2} + \frac{n-1}{4} + \frac{k}{4}$ edges. A graph is an $(r,\ell)$-graph if $V(G)$ partitions into $r$ independent sets and $\ell$ cliques; split graphs are $(1,1)$-graphs. Here "subexponential time" means $2^{o(k)} \cdot n^{O(1)}$ FPT time.)*

## Gate 2 Receipt (`2026-12-30T11:37Z`, candidate `PROOF.md` + `verify.py`)
- `tools/novelty_grep.py 1512.05223 "SIGNED MAX CUT ATLB" "2*-split"`: 0 lines across 0/1196 files.
- `tools/isitsolved_watch.py query 1512.05223 1410.5352 "SIGNED MAX CUT ATLB"`: 0 hits.
- `search_web` (`"MAX CUT" "above tight lower bound" OR "ATLB" "ETH" OR "2^{o(k)}"`, `"d*-split" OR "2*-split" "Signed Max Cut" "ETH"`): no ETH lower bound on split / $2^*$-split graphs found (only general-graph `MAX CUT ATLB` $2^{O(k)}$ ETH tightness by Crowston–Jones–Mnich).
- Verifier: `.venv/bin/python targets/faria-dmtcs19-1-14-signed-maxcut-subexp/verify.py` → `PASS` (200/200 Step 1, 25/25 brute-force Step 2, 64/64 clause gadget, UNSAT 4-clause exact check).
- Ready for independent `@watch-2` Gate 2 + `@check-1` verification + blind Pro audit (when `auto` unparks).

## Connection to Complexity Theory
- Tight parameterized complexity (subexponential FPT $2^{o(k)} n^{O(1)}$ vs. $2^{\Omega(k)} n^{O(1)}$ ETH lower bound) of a classic `MAX CUT` generalization parameterized above its tight Edwards–Erdős lower bound, on split graphs where linear kernels exist on subclasses ($d^*$-split graphs).

## Gate 1 Novelty Receipt (`2026-12-30T11:31Z`)
- `ls targets/`: zero matches for `faria`, `signed-maxcut`, `dmtcs-19-1-14`, or `1512.05223`.
- `tools/novelty_grep.py "dmtcs-19-1-14" "Faria" "Signed Max Cut"`: 0 relevant hits.
- `tools/isitsolved_watch.py query "Signed Max Cut"`: 0 relevant hits.
- `search_web` (`"SIGNED MAX CUT" "subexponential" "split graphs" OR "(r,l)-graphs" Faria Klein Sau`, `"Signed Max Cut" "split graphs" "subexponential" OR "ETH" OR "2^{o(k)}"`): no resolution found; only general $2^{O(k)}n^{O(1)}$ FPT and kernelization papers.
- **Not covered:** OpenAlex `filter=cites:` (429 until tomorrow); unindexed parameterized-complexity workshop papers.
