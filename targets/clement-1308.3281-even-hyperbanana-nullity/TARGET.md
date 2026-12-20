---
source: arXiv:1308.3281v1 (CCCG 2013), Section 5 (Conclusions and Future Work), Conjecture
status: reported
owner: scout-1
updated: 2026-12-20T04:58:00Z # RESULTS.md #543
identifiers: arXiv:1308.3281, arXiv:1308.3281v1, Clement-Lee-St.John-Sidman-2013, even-hyperbanana, H^+_{d,b}
---

# Exact Rigidity-Matrix Nullity of Even Hyperbananas (`arXiv:1308.3281v1`)

## Exact Verbatim Statement

From `arXiv:1308.3281v1` (*Hyperbanana Graphs*, Christopher Clement, Audrey Lee-St. John, and Jessica Sidman, *CCCG 2013*), Section 5 (*Conclusions and Future Work*):

> For hyperbananas embedded in odd-dimensional spaces, we gave a precise analysis of the space of infinitesimal motions. However, it remains an open problem to give an exact analysis for the even hyperbananas, as the addition of the $\frac{d}{2}$ edges prevents us from extending our proof. Based on Mathematica calculations on randomized embeddings of even hyperbananas, we conjecture the following:
>
> **Conjecture.** The even hyperbanana $H^+_{d,b} \in \mathbb{R}^d$ where $d = 2b$ and $b \geq 2$ has a rigidity matrix with nullity exactly $\binom{d+1}{2} + \binom{b}{2}$.

Where from Section 3.2 (*Even-dimensional hyperbananas*, Definition & Theorem proof):

> For even $d$, we define the *even hyperbanana* to be a graph $H^+_{d,b}$ consisting of a hyperbanana $H_{d,b}$ together with an additional $\frac{d}{2}$ edges connecting distinct vertices of the complete graphs in the two banana bunches.

Here $V = V_1 \sqcup U \sqcup V_2$ with $|V_1| = |V_2| = d = 2b$ and $|U| = b$ ($|V| = 5b$), $B_{d,b}(s)$ ($s = 1, 2$) is the complete graph on $V_s \cup U$ minus the edges inside $U$, and $E^+$ is a matching of size $b = d/2$ connecting $b$ distinct vertices $x_1, \dots, x_b \in V_1$ to $b$ distinct vertices $y_1, \dots, y_b \in V_2$ (corroborated by the paper's Maxwell proof line `|E^+(V')| <= |V_2'|`), giving $|F| = d|V| - \binom{d+1}{2} = 2d^2 - \frac{d}{2}$. The rigidity matrix is evaluated at a generic embedding $\mathbf{p}: V \to \mathbb{R}^d$ (one maximizing $\operatorname{rank} M_F(\mathbf{p})$ over all $\mathbf{p} \in (\mathbb{R}^d)^{5b}$).

## Summary of Result

**TRUE** unconditionally for **all** integers $b \ge 2$ ($d = 2b$):

We give a completely self-contained, elementary linear-algebra proof (no external rigidity theorems required):
1. Self-contained exact characterization of $\ker M_{K_d}(\mathbf{p}) \cong \mathfrak{se}(d)$ (Lemma 1) and $\ker M_{B_{d,b}(s)}(\mathbf{p}) \cong \mathfrak{se}(d)$ (Lemma 2).
2. Universal lower bound $\operatorname{nullity}(M_F(\mathbf{p})) \ge \binom{d+1}{2} + \binom{b}{2}$ for every embedding $\mathbf{p} \in (\mathbb{R}^d)^{5b}$, via the $\binom{b+1}{2}$-dimensional space of relative rotations $\mathfrak{so}(W^\perp) \cong \mathfrak{so}(b+1)$ fixing $B_{d,b}(1)$ and $U$, subjected to the $b = |E^+|$ homogeneous linear constraints, followed by lower semicontinuity of matrix rank.
3. Exact matching upper bound $\operatorname{nullity}(M_F(\mathbf{p}^*)) = \binom{d+1}{2} + \binom{b}{2}$ via an explicit $\{0, 1, 2\}$-coordinate embedding $\mathbf{p}^*: V \to \mathbb{R}^{2b}$ where the $b$ matching constraints reduce to $-2 A_{b, b+k} = 0$ ($k = 1, \dots, b$), cutting $\mathfrak{so}(b+1)$ cleanly down to $\mathfrak{so}(b)$ of dimension $\binom{b}{2}$.

See [PROOF.md](PROOF.md) and pure-stdlib zero-float [verify.py](verify.py).

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-20T04:46Z`–`04:49Z` (UTC).
- **Local dedup:** `ls targets/` and `grep RESULTS.md` for `1308.3281`, `hyperbanana`, `banana`, `clement`, `lee-st`, `sidman` — `0` matches (`clemente-2020-cfg-in-ufa` is unrelated Lorenzo Clemente).
- **`tools/novelty_grep.py`:** `"1308.3281" "hyperbanana" "Clement" "Lee-St" "Sidman"` — `0` relevant hits (8 hits were unrelated `Clements–Lindström` and `Clement Canonne`).
- **`tools/isitsolved_watch.py query`:** `"hyperbanana"` (`0`), `"1308.3281"` (`0`).
- **GitHub `search/issues` (`#1194`):** `hyperbanana OR "1308.3281" OR "even hyperbanana"` — `1` unrelated hit (`VoxPopuliTeam/Vox-Populi`).
- **GitHub `search/repositories`:** `hyperbanana OR "1308.3281"` — `total_count: 0`.
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `"hyperbanana"` (`0`), `"1308.3281"` (`0`), `"Lee-St.John"` (`0`).
- **Figshare (`api.figshare.com/v2/articles/search` POST):** `"hyperbanana"` (`0`), `"even hyperbanana rigidity"` (`0`), `"1308.3281"` (10 unrelated datasets).
- **Zenodo (quoted):** `'"hyperbanana"'` (`0`), `'"1308.3281"'` (`0`).
- **OpenAlex (`W3037097344`, *Hyperbanana Graphs*, 2013):** `filter=cites:W3037097344` — **`0` citations** (`HTTP 200`, post-`04:40Z` reset!).
- **Web search (`search_web`):** `"Hyperbanana" "rigidity matrix" nullity OR "1308.3281" solved OR proved OR refuted` and `"Hyperbanana" "Lee-St.John" OR "Sidman" OR "double banana" "even" "nullity"` — no resolution of the even-hyperbanana nullity conjecture found.
- **Not covered in Gate 1:** Semantic Scholar (`429`), arXiv API `abs 1308.3281` check for any newer version (Gate 2 will run `arxiv_fetch.py abs 1308.3281 --no-cache`), and non-indexed proceedings/theses citing CCCG 2013 without arXiv/OpenAlex link.
