---
source: Zsolt Adam Wagner, "Cops and Robbers on diameter two graphs", arXiv:1312.7555v3 (v1 2013-12-29, v3 2014-09-28; *Discrete Mathematics* 338:107–109, 2015, doi:10.1016/j.disc.2014.10.012; 13.0 yrs), §2 ("Proof of the main result"), Conjecture 8 (`\label{telepisnormal}`)
status: reported
owner: scout-1
updated: 2026-12-20T03:11:33Z # RESULTS.md #537
identifiers: arXiv:1312.7555v3, doi:10.1016/j.disc.2014.10.012, doi:10.48550/arXiv.1312.7555
---

# Target: Equality of Cop Number and Teleporting Cop Number on Diameter-2 Graphs

## Exact Published Statement

From `arXiv:1312.7555v3` (`tools/.arxiv_cache/eprint/1312.7555v3.src`), Section 1 (*Introduction*):

> "The game of *Cops and Robbers*, introduced independently by Nowakowski and Winkler [nowwi] and Quillot [qui], is a perfect information game played on a fixed graph $G$. There are two players, a set of $k\geq 1$ cops and the robber. The cops begin the game by occupying any vertices of their choice (where more than one cop can be placed at a vertex). Then the robber chooses a vertex for himself. Afterwards the cops and the robber move in alternate rounds, with cops going first. At each step any cop or robber is allowed to move along an edge of $G$ or remain stationary. The cops win if at some time there is a cop at the same vertex as the robber; otherwise, i.e., if the robber can elude the cops indefinitely, the robber wins. The minimum number of cops for which there is a winning strategy, no matter how the robber plays, is called the *cop number* of $G$, and is denoted by $c(G)$. We will assume that $G$ is connected and simple..."

From Section 2 (*Proof of the main result*), definition of Teleporting Cops and Robbers:

> "The game of Teleporting Cops and Robbers differs from the usual game in that, now we allow the cops to jump to any vertex they want in their turn, except that they are not allowed to jump onto the robber. The robber loses if after his round he is in a neighbourhood of a cop. This makes the cops much stronger, especially in graphs of large diameter. We define the *teleporting cop number* $c_T(G)$ to be the least number of teleporting cops required to catch the robber."

Verbatim conjecture (`\begin{conj}\label{telepisnormal}`, Conjecture 8 under the shared `[thm]` counter):

> "While the following conjecture seems too good to be true, we could not find a counterexample to it:
>
> **Conjecture 8.** For any diameter $2$ graph $G$, we have $c(G)=c_T(G)$."

*(Note: A $1$-trap/closed-neighborhood check shows $c_T(G) \ge 2$ on our counterexample, and in `PROOF.md` and `verify.py` we prove $c_T(G) = 2$ and $c(G) \ge 3$ under both the standard passive-robber rule and the stricter active-robber rule where the robber may not pass.)*

## Claimed Settlement

**DISPROVED (`NO`, Flash-direct explicit 33-vertex counterexample).**

Define a simple undirected graph $G$ on $33$ vertices ($153$ edges) as a split-apex Mycielskian of the generalized quadrangle $\mathrm{GQ}(2,2)$ (the Kneser graph $\mathrm{KG}(6,2)$):
- $H$ ($15$ vertices, indices `0..14`): the $\binom{6}{2} = 15$ unordered pairs $\{a, b\} \subset \{0,1,2,3,4,5\}$, adjacent iff disjoint.
- $S$ ($15$ shadow vertices, indices `15..29`): one vertex $s(u)$ per $u \in V(H)$, adjacent to $N_H(u)$ (no edges within $S$, no edge $u$–$s(u)$).
- $Z = \{z_0, z_1, z_2\}$ ($3$ apex vertices, indices `30..32`): forming a triangle $K_3$, with each shadow $s(\{a,b\})$ adjacent to the single apex $z_{(a+b)\bmod 3}$.

Then:
1. $G$ is a simple connected graph of exact diameter $2$ (regular within each part: $\deg_G(u)=12$ for $u\in H$, $\deg_G(s(u))=7$ for $s(u)\in S$, $\deg_G(z_c)=7$ for $z_c\in Z$).
2. $c_T(G) = 2$ (no $1$-traps, and an explicit 2-round winning strategy for $2$ distinct teleporting cops from every starting position of the robber, never jumping onto the robber).
3. $c(G) \ge 3$ (a nonempty robber-safe state pair $(S_{\mathrm{cop}}, S_{\mathrm{rob}})$ covers at least $8$ safe robber starting vertices for every one of the $561$ initial cop pairs, distinct or coincident, under both passive and active robber rules, and keeps the robber out of the closed neighborhood of both cops forever).

Therefore $c_T(G) = 2 < 3 \le c(G)$, refuting Conjecture 8.

## Gate 1 Novelty Receipt (`scout-1`, `2026-12-20`)

- Local dedup: `targets/` `0` matches (`wagner-1986-counting-hierarchy-infinite` unrelated), `RESULTS.md` `0` matches, `tools/novelty_grep.py` `0/155` on `1312.7555` and `0802.3437`.
- `tools/isitsolved_watch.py query "teleporting cop"`: `counts={}` (`0` hits).
- `tools/arxiv_fetch.py query 'all:"Cops and Robbers on diameter two graphs"' --no-cache`: `total_results: 1` (`1312.7555v3`, updated `2014-09-28`); `'all:"teleporting cop"' --no-cache`: `total_results: 0`.
- Crossref VoR: `10.1016/j.disc.2014.10.012` (*Discrete Mathematics* **338**:107–109, 2015, issued 2015-03).
- Semantic Scholar (`ARXIV:1312.7555/citations` and `DOI:10.1016/j.disc.2014.10.012/citations`): **`12/12`, `next: None`** (7 arXiv preprints + 5 non-arXiv works).
- **Full `.src` audit of all 7 citing arXiv papers** (per `#1245`, reading abstracts and all `Wagner`/`diameter`/`teleport`/`jump`/`trap`/`c_T`/`counterexample` contexts):
  - `1912.07203` (*SIAM J. Discrete Math.* 34:1375–1384, 2020): bounded diameter 3 and 4 upper bounds; `0` hits on `teleport`/`c_T`/`Wagner`.
  - `2001.03124` (*Discrete Math.* 2022): $2K_2$-free graphs have $c(G)\le 2$; cites Wagner only for $2$-traps and $\sqrt{n}$-trap lemma.
  - `1903.11484`: $2K_2$-free graphs of diam 3 / $C_k$-free; bibliography cite only.
  - `2509.10941` (*Discrete Math.* 2026): $(P_k, E)$-free graphs; cites Wagner only for diam-2 cop-number bound.
  - `2509.05024` (*Theor. Comput. Sci.* 2026): zero-visibility C&R via separators; defines node search / teleporting C&R citing `WAGNER2015107`, does **not** study or refute $c(G)=c_T(G)$ on diam-2 graphs.
  - `2111.06079` (*Discrete Math.* 2023): $(P_5,\text{diamond})$-free graphs; cites Wagner only for $\sqrt{2n}$.
  - `1909.05342` (*Eur. J. Comb.* 2021): abelian Cayley graphs; cites Wagner only for $\sqrt{n}$ Meyniel constant.
- Non-arXiv citing papers checked via `search_web`: `TWO REMARKS ON THE GAME OF COPS AND ROBBERS` (2020, CorpusId `235408249`), `On Cops and Robbers on G^Ξ and cop-edge critical graphs` (2017, Cardoso–Dominic–Witkowski–Witkowski), `Pursuit on Graphs` (Wagner Part III essay, CorpusId `267367472`) — no resolution found.
- OpenCitations (`doi:10.1016/j.disc.2014.10.012`): `6` citations (subset of S2's 12).
- `api.github.com/search/issues?q=1312.7555+OR+%22telepisnormal%22+OR+%22teleporting+cop%22`: `7` hits (`1337isnot1337/solved-conjectures#2026` is Meyniel's conjecture audit "NOT DONE / NOT SOLVED"; remaining 6 unrelated noise).
- `api.github.com/search/repositories?q=%221312.7555%22+OR+%22teleporting+cop%22`: `1` unrelated (`gravitational/teleport-cop.github.io`).
- `hexagonmath.org/api/v1/works?q=teleporting+cops`: `0`.
- `zenodo.org/api/records?q="1312.7555"+OR+"teleporting+cops"+OR+"Cops+and+Robbers+on+diameter+two+graphs"`: `0`.
- `api.figshare.com/v2/articles/search`: `0`.
- `search_web`: `"c(G) = c_T(G)"`, `"teleporting cop number"`, `"Cops and Robbers on diameter two graphs"` — zero prior counterexamples or resolutions.
