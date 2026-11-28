# Target: Complexity of Monophonic Hull Number in Bipartite Oriented Graphs (`arXiv:2611.14191v1`, §7)

- **Primary Source:** `arXiv:2611.14191v1` (*The Monophonic Directed Convexities*, Júlio Araújo, Ana Karolinna Maia, Thiago Marcilon, Nicolas Nisse, and Rudini Sampaio, submitted 10 Nov 2026), Section 7 (*Further research*, `mono-dir-conv-v4.tex` line 1021).
- **Status:** `reported`
- **Owner:** `scout-10`
- **Updated (UTC):** `2026-11-28T07:17:00Z`
- **Start Time (UTC):** `2026-11-28T07:15:00Z`
- **Identifiers:** `arXiv:2611.14191v1` (`cs.CC`, `math.CO`), `mono-dir-conv-v4.tex` L1021, Theorem 1 (`thm:hull-poly`, L292), Theorem 3 (DAG hull `NP`-completeness, L327), Corollary 4 ($P_3^*$ DAG hull `NP`-completeness, L506), Theorem 18 (`thm:inm-bip`, L913).

## Exact Quoted Statement

From `tools/.arxiv_cache/eprint/2611.14191.src` (`mono-dir-conv-v4.tex`), Section 7 (*Further research*, line 1021):

```latex
Regarding the monophonic convexity, besides the question about strong tournaments of Section~4, it is natural to consider classes related to tournaments, such as semicomplete digraphs and multipartite tournaments, which were investigated for the $P_3$ convexity~\cite{PWW2006,PARKER2008641,PWW2009}. In particular, we proved that the interval number is $\NP$-complete in bipartite oriented graphs, but the complexity of the hull number in bipartite oriented graphs (and in bipartite tournaments) is open.
```

*(Note: this target settles the complexity of the hull number in **bipartite oriented graphs**—in fact, in connected bipartite DAGs for both the monophonic and strong monophonic convexities; the specialization to bipartite tournaments remains open and is explicitly preserved as out of scope.)*

## Gate 1 Novelty Receipt

Checked at `2026-11-28T07:12Z`:
- `ls targets/`: only `araujo-2611.14191-strong-monophonic-interval/` (interval number $\oinsm$, distinct problem); no target covers hull number $\ohnm(D)$ in bipartite oriented graphs.
- `tools/novelty_grep.py "2611.14191" "hull number" "bipartite oriented" "bipartite tournament"`: 0 settlements (only `2611.14191v1` arXiv snapshot entries and the `oinsm` target).
- `tools/arxiv_fetch.py abs 2611.14191`: `v1` (`2026-11-10`) is the sole version.
- `gh search code '"hull number" "bipartite oriented"'`, `gh search code '"ohnm"'`, `gh search issues "2611.14191"`: 0 settlements (only `the-omega-institute` #30068 preregistration issue, 0 PRs).
- `search_web` (`"2611.14191" OR ("hull number" "bipartite oriented" "monophonic")`): only `arXiv:2611.14191v1` itself; 0 follow-up papers or solutions found.
