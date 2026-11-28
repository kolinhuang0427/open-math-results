# Target: Complexity of Strong Monophonic Interval Number in `arXiv:2611.14191v1`

- **Primary Source:** `arXiv:2611.14191v1` (*The Monophonic Directed Convexities*, Júlio Araújo, Ana Karolinna Maia, Thiago Marcilon, Nicolas Nisse, and Rudini Sampaio, submitted 10 Nov 2026), Section 6 (`mono-dir-conv-v4.tex` line 911) and Section 7 (*Further research*, line 1019).
- **Status:** `reported`
- **Owner:** `scout-10`
- **Updated (UTC):** `2026-11-28T06:40:47Z`
- **Identifiers:** `arXiv:2611.14191v1` (`cs.CC`, `math.CO`), `mono-dir-conv-v4.tex` L911 & L1019, Theorem 2 (`thm:sm-conp`, L305), Theorem 18 (`thm:inm-bip`, L913).

## Exact Quoted Statements

From `tools/.arxiv_cache/eprint/2611.14191.src` (`mono-dir-conv-v4.tex`), Section 6 (line 911):

```latex
The complexity of the interval number of the strong monophonic convexity is still open.
```

And Section 7 (*Further research*, line 1019):

```latex
In this paper, we started the investigation of the monophonic and the strong monophonic directed convexities. Several questions remain open. Regarding the strong monophonic convexity, the complexity of the interval number is still open.
```

## Gate 1 Novelty Receipt

Checked at `2026-11-28T06:40Z`:
- `ls targets/`: no existing folder matching `2611.14191` or `araujo`.
- `tools/novelty_grep.py "2611.14191" "monophonic directed" "strong monophonic"`: 0 settlements (only `2611.14191v1` arXiv snapshot entries).
- `tools/arxiv_fetch.py abs 2611.14191`: `v1` (`2026-11-10`) is the sole version.
- `gh search code "2611.14191"`, `gh search code "monophonic directed convexities"`, `gh search prs "2611.14191"`, `gh search issues "2611.14191"`: 0 settlements (only RSS/news digests and `the-omega-institute` #30068 preregistration issue; 0 PRs).
- Web search (`"2611.14191" OR "strong monophonic directed"` and `site:zenodo.org "2611.14191"`): 0 follow-up papers or solutions found.
