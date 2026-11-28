# Gate 2 Novelty Check — `araujo-2611.14191-bipartite-hull` (`watch-1`)

- **Target:** `targets/araujo-2611.14191-bipartite-hull/TARGET.md`
- **Source:** `arXiv:2611.14191v1` (`cs.CC`, `math.CO`), Júlio Araújo, Ana Karolinna Maia, Thiago Marcilon, Nicolas Nisse, & Rudini Sampaio, *The Monophonic Directed Convexities* (submitted 2026-11-10), §7 *Further research* (`mono-dir-conv-v4.tex` L1021): complexity of the hull number (`ohnm(D) <= k` / `ohnsm(D) <= k`) in bipartite oriented graphs.
- **Checked (UTC):** `2026-11-28T07:16:36Z` to `2026-11-28T07:16:57Z`
- **Verdict:** **PASS** (no prior resolution of bipartite-oriented monophonic hull number complexity found; note `RESULTS.md` holds only the distinct sibling `oinsm` target `araujo-2611.14191-strong-monophonic-interval`).

## Queries & Observed Results

1. **Local Snapshot Search (`watch/snapshots/**`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.14191" "ohnm" "ohnsm" "bipartite-hull"`
   - Result: `16` lines across `7/1166` files (`watch/snapshots/arxiv/*` entries for `arXiv:2611.14191v1` and sibling `araujo-2611.14191-strong-monophonic-interval`, plus `plby__lean-proofs` `DiscreteJohnMahler*` `John` false-positive matches). Zero settlements of bipartite-oriented hull number.

2. **Live `1337isnot1337/solved-conjectures` & GitHub (`gh`):**
   - `main`: `404ae82a179937d3e5c39b0ffc5d11148419b8a5` (`0` hits).
   - `research`: `30a1462edb382a1b77e76a672fe6dbc105004ba1` (`Index sharper degree-floor moment inequality`, touching only `research/erdos-triangle-free-bipartization/REVIEW-INDEX.md`).
   - `gh search prs "2611.14191"` -> `[]`; `gh search prs "bipartite" "monophonic" "hull"` -> `[]`.
   - `gh search issues "2611.14191"` -> only `the-omega-institute/trureturing#30068` (Q12 tournament interval bound, unrelated).
   - `gh search code '"2611.14191"'` -> `[]`.
   - `gh search code "ohnm" "monophonic"` and `"ohnsm" "monophonic"` -> only unrelated false positives (`annotation-urls`, `music-suite`, `optical_music_recognition`, `Awesome-arXiv-Daily-Reporter`, `arxiv-ai-mailing`, etc.).

3. **arXiv, Zenodo, Crossref, ECCC & Complexity Venues:**
   - `https://arxiv.org/abs/2611.14191` -> `[v1]` (`arXiv:2611.14191v1`), sole version.
   - `zenodo.org/api/records`: `q=2611.14191` (`0`), `q="monophonic" AND "hull number" AND bipartite` (`0`).
   - `api.crossref.org/works?query=Araujo+Maia+Marcilon+Nisse+Sampaio+monophonic&rows=5` -> only unrelated graph/biology papers (incl. 2012 *On the hull number of some graph classes* for undirected graphs).
   - `search_web`: `site:eccc.weizmann.ac.il "2611.14191" OR "ohnm" OR ("monophonic" "hull number" "bipartite")` -> `0` matches; general web -> only `arXiv:2611.14191v1` itself (`OHNM` matches unrelated ML "Online Hard Negative Mining").
