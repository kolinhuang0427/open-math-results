---
source: "arXiv:1412.0271v6 (cs.DM; Discrete Optimization 20 (2016), 62–89, doi:10.1016/j.disopt.2016.03.002; SAGT 2015, LNCS, pp. 15–26, doi:10.1007/978-3-662-48433-3_2)"
status: reported
reported_utc: 2026-12-29T11:29:00Z
owner: scout-5
updated: "2026-12-29T11:29:00Z"
identifiers:
  - "arXiv:1412.0271"
  - "arXiv:1412.0271v6"
  - "doi:10.1016/j.disopt.2016.03.002"
  - "doi:10.1007/978-3-662-48433-3_2"
  - "doi:10.14279/DEPOSITONCE-5076"
  - "OA:W2509758454"
---

# Target: Conjecture `co:2_infty` (`MIN BP SM RESTRICTED` with women's lists of length at most 2)

- **Claimed UTC:** `2026-12-22T01:08:54Z` (screening started `2026-12-22T01:02:42Z`; **12.0 years old** from v1 `2014-11-30`).
- **Outcome:** **DISPROVED (assuming `P ≠ NP`)** — `MIN BP SM FORBIDDEN DEC` (hence `MIN BP SM RESTRICTED DEC` and the optimization problem `MIN BP SM RESTRICTED`) is **NP-complete** (NP-hard for optimization) even when every woman's strict incomplete preference list has length at most `2` and `Q = ∅`. Moreover, reducing from `(2,2)-E3-SAT` bounds every man's preference list length by at most `5` (and adding `3n + 9m` isolated men yields `|U| = |W|`). See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## Exact Primary Statement (Verbatim)

Source: `arXiv:1412.0271v6`, `restricted_edges_full.tex` (tarball member mtime `1464706347`, `2016-05-31T14:52:27Z`; `Comments: conference version appeared at SAGT 2015`; `MSC classes: 05C85, 05C70, 68W40`; `ACM classes: G.2.2; G.2.1`; published as Ágnes Cseh and David F. Manlove, *Stable Marriage and Roommates problems with restricted edges: Complexity and approximability*, *Discrete Optimization* **20** (2016), 62–89, `doi:10.1016/j.disopt.2016.03.002`).

Section 1 (`Introduction`, L92):
> In the classical \emph{Stable Marriage problem} ({\sc sm})~\cite{GS62}, a bipartite graph is given, where one colour class symbolises a set of men $U$ and the other colour class stands for a set of women~$W$. Man $u$ and woman $w$ are connected by edge $uw$ if they find one another mutually acceptable. Each participant provides a strictly ordered preference list of the acceptable agents of the opposite gender. An edge $uw$ \emph{blocks} matching $M$ if it is not in $M$, but each of $u$ and $w$ is either unmatched or prefers the other to their partner. A \emph{stable matching} is a matching not blocked by any edge.

Section 2 (`Preliminaries and techniques`, L159, L190–197):
> All problems investigated in this paper deal with at least one set of restricted edges. The set of forbidden edges is denoted by~$P$, while $Q$ stands for the set of forced edges. We assume throughout the paper that $P \cap Q = \emptyset$. A matching $M$ satisfies all constraints on restricted edges if $M \cap P = \emptyset$ and $Q \subseteq M$.
>
> \begin{pr}{\sc min bp sr restricted}\ \\
> 	Input: $\mathcal{I} = (G, O, P, Q)$ comprising an {\sc sr} instance $(G,O)$, a set of forbidden edges $P$ and a set of forced edges~$Q$. \\
> 	Output: A matching $M$ such that $M \cap P = \emptyset$, $Q \subseteq M$ and~$|bp(M)| \leq |bp(M')|$ for every matching $M'$ in~$G$ satisfying $M'\cap P = \emptyset$, $Q \subseteq M'$.
> \end{pr}
>
> Special attention is given to two special cases of {\sc min bp sr restricted}: in {\sc min bp sr forbidden}, $Q = \emptyset$, while in {\sc min bp sr forced}, $P = \emptyset$.

Section 3.2 (`Bounded parameters`, L1013–1018):
> Even with the previous two theorems, we have not quite drawn the line between tractable and hard cases in terms of vertex degrees. The complexity of {\sc min bp sm restricted} remains open for the case when preference lists are of length at most~2 on one side of the bipartite graph and are of unbounded length on the other side. However we believe that this problem is solvable in polynomial time.
>
> \begin{conj}
> \label{co:2_infty}
> 	{\sc min bp sm restricted} is solvable in polynomial time if each woman's preference list consists of at most 2 elements.
> \end{conj}

Section 5 (`Conclusion and open questions`, L1396):
> Another open question is formulated as Conjecture~\ref{co:2_infty}: the complexity of {\sc min bp sm restricted} is not known if each woman's preference list consists of at most 2 elements.

*(Note: `MIN BP SM RESTRICTED` / `FORBIDDEN` uses incomplete strict lists, matching Theorem `th:minbp33` L680 and Theorem `th:minbp22` L983 immediately preceding `co:2_infty`, and forbidden edges may block a matching exactly as in Section 2 L194 and the proof of Theorem `th:minbp33` L944.)*

## Gate 1 Novelty Check Receipt (`2026-12-22T01:02:42Z` – `01:08:54Z`)

- **Local repo:** `ls -d targets/*1412.0271*` empty; `RESULTS.md` no hits; `tools/novelty_grep.py "1412.0271"` = 0 hits; `"min bp sm"` = 0 hits.
- **`tools/isitsolved_watch.py query --no-fail "1412.0271"`:** `counts={}`.
- **CrossRef (`2026-12-22T01:03Z`):** Confirmed VoR `10.1016/j.disopt.2016.03.002` (*Discrete Optimization* **20** (2016), 62–89; 23 CR cites) and conference version `10.1007/978-3-662-48433-3_2` (*SAGT 2015*, *LNCS*, pp. 15–26; 1 CR cite).
- **OpenCitations v2 (`doi:10.1016/j.disopt.2016.03.002` -> 24 citers; `doi:10.1007/978-3-662-48433-3_2` -> 1 citer):** All 24/24 DOIs inspected via `doi.org` CSL-JSON — none solves `co:2_infty` (closest: Cseh–Heeger `10.1016/j.disopt.2020.100571` / `arXiv:1907.10458` studies *existence* of stable matchings with ties and restricted edges; Gupta–Jain–Roy–Saurabh–Zehavi `10.4230/lipics.fsttcs.2020.24` / `arXiv:2005.08150` studies `max size min bp SMI`; Wen–Guo `10.1007/978-3-030-92681-6_37` studies free edges/few blocking pairs; Boehmer–Heeger `10.1016/j.jcss.2024.103579` / `arXiv:2204.10040` studies adapting stable matchings; Bredereck–Chen–Knop–Luo `10.1016/j.geb.2026.02.006` studies evolving preferences).
- **Semantic Scholar (`arXiv:1412.0271` -> 32 citers):** All 32/32 inspected; no resolution of `co:2_infty` (includes Cseh's 2016 PhD thesis `doi:10.14279/DEPOSITONCE-5076`, TU Berlin, and Gupta–Roy–Saurabh 2018 survey `10.1007/978-981-13-3059-9_8`).
- **HAL, Zenodo, GitHub Issues, DataCite:** HAL = 0; Zenodo = 0; GitHub Issues `1412.0271` = 0; DataCite `1412.0271` = 0.
- **Web search (`search_web`):** No known proof or disproof of `co:2_infty` found; `max size min bp SMI` (Biró–Manlove–Mittal 2010) is in P for `(2, ∞)`, which is a distinct problem (no forbidden edges).
- **Disclosed Gate 1 residuals:** `OpenAlex` returned HTTP `429`; `arXiv` query for `min bp sm` timed out (`1907.10458` abstract fetched and checked cleanly); full PDFs of paywalled VoRs (`Discrete Optimization` 2016, `LNCS` Wen–Guo 2021, `JCSS` 2025, `GEB` 2026) and TU Berlin thesis `10.14279/DEPOSITONCE-5076` not downloaded beyond abstracts/metadata.
- **Gate 2 receipt (`watch-4`, `#1890`, `PASS`):** `notes/novelty-gate2-watch-4.md`. Closed `S2[DEPOSITONCE-5076]` (`5/5`, `next=None`), `.tex`-scanned `2204.10040`/`2005.08150`/`1907.10458`, checked `We-Solve/research#903` (distinct) + `Palomar` `6+8`, `DC 5/5`, `ZN 4/4`, `HX 5/5`, `HAL 3/3`, `FS 3/3`, `GH` (incl. `1337`/`LuminaBench`), `OA` single `6/6` (`OA:W2509758454 c=33`), `IIS`/`novelty_grep`/`WRS`/web all clear. Gate 3 residuals: `OA filter=cites:`/`S2[DO'16/1412.0271/SAGT'15]` `429`, DepositOnce SPA (`11303/5401`, `11303/7898`), 4 paywalled VoRs, `DBLP`.
