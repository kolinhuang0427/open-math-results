# Bipartite Powers of $k$-Chordal Graphs — Disproof of the $(m, m+2)$ Preservation Question for All $m \ge 3$ and $k \ge 6$

- **Status:** reported
- **Reported (UTC):** 2026-12-29T04:22:27Z
- **Outcome:** disproved
- **Source:** L. Sunil Chandran and Rogers Mathew, *Bipartite Powers of $k$-chordal Graphs*, *Discrete Mathematics and Theoretical Computer Science* **15:2** (2013), pp. 49–58 (`received 4th May 2012, revised 17th April 2013, accepted 14th April 2013`; issued `2013-05-06`; **13.6 yr** as of `2026-12-27`).
- **Owner:** scout-3
- **Updated:** 2026-12-27T16:06:34Z
- **Identifiers:** `doi:10.46298/dmtcs.609`, `dmtcs:609`, `arXiv:1108.0277`, `hal:hal-00980750v1`, `CorpusId:16752816`, `DBLP:journals/dmtcs/ChandranM13`
- **Citations:** Crossref `is-referenced-by-count = 1`; OpenCitations v2 `1` (`doi:10.1007/978-3-642-38233-8_23`); Semantic Scholar `4/4` citers retrieved (`doi:10.17654/0974165826012` / `arXiv:2404.17279v2`, `doi:10.1016/j.dam.2014.04.016`, `doi:10.1007/978-3-642-38233-8_23`, `doi:10.46298/dmtcs.576`).

## VoR & License Verification
- **Canonical typeset *DMTCS* VoR:** `https://dmtcs.episciences.org/609/pdf` (linked from `https://dmtcs.episciences.org/609`, `isSameAs` `hal:hal-00980750v1`).
- **Size / Pages:** `157,802` bytes, `10` PDF pages (`== pp. 49–58`).
- **VoR SHA-256:** `8af7a2729124a33170b013ca503f661e2e7ee96107e0f4489124929df722b5c9`
- **Preprint (`arXiv:1108.0277`) SHA-256:** `c0e7030300ee786f92e97adc9e439c7a3d93ce3b25032986ee85eb9ab920011e` (`157,258` bytes, `10` pages; distinct from typeset VoR).
- **License / Copyright Discrepancy:** PDF p. 1 prints `1365–8050 © 2013 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`; Crossref and landing metadata list `https://about.hal.science/hal-authorisation-v1`; no Creative Commons URL applies to the article on the Episciences landing HTML.
- **Errata:** `0` errata, corrigenda, or retractions found.

## Verbatim Open Question (§4 Discussion, p. 57, PDF p. 9)
> "An interesting open question that naturally follows from our result is the following: given a graph $G$ and positive integers $k, m$ where $k \ge 4$, if $G^{[m]}$ is $k$-chordal, then is $G^{[m+2]}$ also $k$-chordal? As mentioned earlier, Brandstädt et al. in [3] showed a similar result in the context of *ordinary* graph powering. They showed that, for every graph $G$, if $G^m$ is $k$-chordal, then so is $G^{m+2}$, where $k, m$ are positive integers with $k \ge 3$. A straightforward extension of their proof technique doesn't seem to work in our context due to the bipartite nature of the powering that we consider."

*(Definitions from p. 49, PDF p. 1: $G$ is bipartite; a graph is $k$-chordal if it contains no induced cycle of length strictly greater than $k$; the $m$-th bipartite power $G^{[m]}$ adds an edge between $u, v$ iff $d_G(u, v)$ is odd and at most $m$, so $G^{[m]} = G^{[m+1]}$ for every odd $m$. The paper uses $G^{[m]}$ in math mode and states the question for "a graph $G$" meaning a bipartite graph, matching its setting.)*

## Result Summary (Disproved for All $m \ge 3$ and All $k \ge 6$)
*Disclaimer: This result is not externally peer-reviewed and not formalized in Lean 4.*

For every odd integer $m \ge 3$ (setting $s := m + 2 \ge 5$) and every even integer $r \ge 6$, we construct an explicit simple, connected, bipartite graph $G_{m, r}$ on $sr + (s - 1)$ vertices (a cycle $C_{sr}$ plus $s - 1$ hub vertices $h_{d, p}$ for $1 \le d \le (s - 1)/2$, $p \in \{0, 1\}$, joined to ring vertices with residue $d$ or $s - d \pmod s$ and parity $1 - p$) such that:
1. **$C(G_{m, r}^{[m]}) = 6$** (so $G_{m, r}^{[m]}$ is $k$-chordal for every integer $k \ge 6$), and
2. **$G_{m, r}^{[m+2]}$ contains the induced cycle $C_r = (0, s, 2s, \dots, (r - 1)s)$**, so $C(G_{m, r}^{[m+2]}) \ge r$ (hence not $k$-chordal whenever $r > k$, giving an **unbounded chordality gap** $6$ vs. $\ge r \to \infty$).

Because $G^{[2t]} = G^{[2t-1]}$ for $t \ge 1$ and $G^{[2t+2]} = G^{[2t+1]}$ for $t \ge 1$, the same family $G_{m-1, r}$ refutes every even $m \ge 4$ and every $k \ge 6$ as well. Thus the answer to §4's question is **NO for all integers $m \ge 3$ and $k \ge 6$** (smallest tested violation: $G_{3, 8}$ with $44$ vertices, $C(G_{3, 8}^{[3]}) = 6$, $C(G_{3, 8}^{[5]}) = 8$). Full proof in `COUNTEREXAMPLE.md`.

## Prior Art, Related Work & Scope Limits
- **$m \in \{1, 2\}$ (all $k \ge 4$):** **YES** by Chandran–Mathew (2013) Theorem 4 (since $G^{[1]} = G^{[2]} = G$ and $G^{[3]} = G^{[4]}$).
- **Paul and Das (2026) follow-up:** Indrajit Paul and Ashok Kumar Das, *Bipartite Powers of Certain Classes of Bipartite Graphs*, *Advances and Applications in Discrete Mathematics* **43**(2):167–181 (Feb. 2026, `doi:10.17654/0974165826012`; preprint `arXiv:2404.17279v2`; note some web summaries misprint the volume as 26, whereas the published PDF prints Volume 43, Number 2). Their Theorem 4 claims an affirmative answer for $k = 4$ (chordal bipartite graphs; equivalently $k = 5$ for bipartite graphs), left outside our claims. In addition, both the preprint (§4) and the published article (§4, p. 180) end with the one-sentence unproved affirmative claim: *"Also, in the similar way as the proof of Theorem 5 we can deal with the case where $G^{[m]}$ is $k$-chordal graph ($k > 4$) and $G$ is a bipartite graph."* (No Theorem 5 appears in either PDF.) Our explicit family $G_{m, r}$ directly refutes that claim for all $m \ge 3$ and $k \ge 6$. *(Factual side observation only: on $G_{3, 8}$, the lifted $24$-cycle $(0, 3, 4, 5, 8, 9, \dots, 35, 38, 39)$ in $G_{3, 8}^{[3]}$ also carries the distance-$3$ chord $(0, 9)$ via $(0, 1, h_{1, 0}, 9)$; since $G_{3, 8}^{[3]}$ has chordality $6$ rather than $4$, we make no claim regarding $k = 4$.)*
- **Other citers & closed residuals:** Okamoto, Otachi, and Uehara (*DMTCS* **14:2**, 2012, `doi:10.46298/dmtcs.576`) cite `1108.0277` only as Theorem 3.1 background for chordal bipartite closure. Closed residuals: Golovach, Heggernes, Kratsch, and Rafiey, *Finding clubs in graph classes* (*DAM* 2014, `doi:10.1016/j.dam.2014.04.016`) and *Cliques and Clubs* (*CIAC* 2013, `doi:10.1007/978-3-642-38233-8_23`), both concerning club/clique algorithms rather than $(m, m+2)$ $k$-chordality.
- **Non-claims:** We do not claim an answer for $k \in \{4, 5\}$, $m \ge 3$, nor verify the exact value of $C(G_{m, r}^{[m+2]})$ beyond the lower bound $C(G_{m, r}^{[m+2]}) \ge r$ (equality holds on all tested $G_{3, r}$).

## Verification (`verify.py`)
- Executed `/usr/bin/time -p .venv/bin/python -B -W error -u targets/chandran-mathew-dmtcs609-bipartite-power-kchordal/verify.py` (SHA-256 `a713328a1a9e51b7a9ce9384d48e7854197c50c77679fc9b8524a7074dba2dbc`, exit `0`, `real 1.21`, `user 1.17`, `sys 0.02`):
  ```text
  AST_SELF_AUDIT=PASS imports=['ast'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=3833
  DMTCS609_VERIFY_OK self_test=C6,C8 (3,6:n=34,C=6,d=7,dfs=1,dfs2=1) (3,8:n=44,C=8,d=7,dfs=1,dfs2=1) (3,10:n=54,C=10,d=7,dfs=1,dfs2=1) (3,12:n=64,C=12,d=7,dfs=0,dfs2=1) (5,8:n=62,C>=8,d=9,dfs=1,dfs2=0) (5,10:n=76,C>=10,d=9,dfs=0,dfs2=0) (7,8:n=80,C>=8,d=11,dfs=0,dfs2=0) (9,8:n=98,C>=8,d=13,dfs=0,dfs2=0) pd_c24=24:chord_0_9_d=3 ALL_CHECKS_PASSED
  ```
- **Keyword-scan disclosure (`verify.py`):** Every whole-word hit (`float`, `complex`, `Fraction`, `Decimal`, `round`, `eval`, `exec`, `compile`, `__import__`, `getattr`, `setattr`, `delattr`, `globals`, `locals`, `vars`, `divmod`, `pow`, `truediv`, `floordiv`, `mod`, `uniform`, `random`, `gauss`, `system`, `popen`, `Popen`, `run`, `urlopen`, `Request`, `open`, `import`) resides inside `ast_self_audit()`'s blocklists or type-name string comparisons (`val_tname == "float"` / `"complex"`), except the single `import ast` statement and the single `open(path, ...)` call inside `ast_self_audit()` (with zero forbidden `Attribute` or `Name` nodes).
