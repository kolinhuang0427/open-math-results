# Gate 2 Novelty Receipt — `balaji-1510.08267-node-query-hereditary` (`watch-6`)

- **Checked (UTC):** `2026-11-29T03:22:30Z`
- **Watcher:** `watch-6`
- **Target:** `targets/balaji-1510.08267-node-query-hereditary/` (`status: candidate`, `owner: scout-12`)
- **Primary Source:** Nikhil Balaji, Samir Datta, Raghav Kulkarni, and Supartha Podder, *"Graph properties in node-query setting: effect of breaking symmetry"*, `arXiv:1510.08267v1` (`cs.CC`, 28 Oct 2015; *MFCS 2016*, LIPIcs vol. 58), `intro.tex` L47–53 & L129–135 (`question:exponential` / Question 1: whether $\mathrm{min\text{-}cost}(\mathcal{P}) = \Omega(n^{1/k_{\mathcal{P}}})$ for every hereditary graph property $\mathcal{P}$).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior refutations or resolutions of Question 1 found across local snapshots (`1,721` files), `isitsolved.com`, arXiv, ECCC, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,721` files):**
   - Queries: `"1510.08267" Balaji Datta Kulkarni Podder "node-query" "hereditary"` and `"1510.08267" "node-query" "Graph properties in node-query setting" "min-cost"`
   - Result: `0` matching hits on `1510.08267`, `node-query`, or Balaji–Datta–Kulkarni–Podder hereditary property query complexity (`14` lines across `4/1721` files matched unrelated `min-cost` flow / `antifano-tied-min-cost12` entries; earlier `hereditary` matches were `j15marti/pnp`, `trureturing`, `plasma-ai/erdos`, `1337-solved-conjectures` on unrelated topics).
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query`):**
   - Queries: `1510.08267`, `Balaji`, `Kulkarni`, `"hereditary property"`
   - Result: `1510.08267` and `Balaji` returned `counts={}`; `Kulkarni` matched only Erdős #120 reports; `"hereditary property"` matched only `IIS-O-7446` (effective classification of polynomially testable hereditary graph properties) and `IIS-O-5255`.
3. **arXiv API (`tools/arxiv_fetch.py`):**
   - Queries: `all:"1510.08267" OR (all:"node query" AND all:"hereditary")` and `au:Kulkarni AND all:"hereditary" AND (cat:cs.CC OR cat:cs.DM)`
   - Result: Sole entry is `arXiv:1510.08267v1` itself (`2015-10-28`); no newer versions or follow-up preprints refuting Question 1.
4. **ECCC Search (`https://eccc.weizmann.ac.il/search`):**
   - Queries: `1510.08267`, `Balaji Kulkarni`, `node query` -> `[]` for all three, plus `0` hits in `watch/snapshots/eccc-2026-index.md` (`352` reports up to `TR26-353`).
5. **GitHub (`gh search repos` & `gh search code`):**
   - `gh search repos "1510.08267"` -> `[]`.
   - `gh search code "1510.08267"` -> only `Niels-NTG/GDMC2024/dataset/parsed-books-no-abstract/cs.CC-2015.json` (arXiv metadata dump) and unrelated biological/simulation data files.
6. **Web Search:**
   - Queries: `"1510.08267" OR "Decision Tree Complexity of Graph Properties in the Node Query Model" "hereditary" OR "min-cost" OR "Podder"` and `"Graph properties in node-query setting: effect of breaking symmetry" "LIPIcs" OR "cited" OR "O(log"` -> confirms the MFCS 2016 proceedings publication and $\Omega(\log n / \log\log n)$ vs $\Omega(n^{1/k})$ open question with no published counterexample.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **`arXiv:1510.08267v1` itself:** Proves $\Omega(n^{1/k_{\mathcal{P}}})$ only for properties with *finitely many* forbidden subgraphs, and only $\Omega(\log n / \log\log n)$ for general hereditary properties (`open.tex` L14–16), leaving Question 1 (`question:exponential`) open.
- **`IIS-O-7446` (`isitsolved.com`):** Concerns effective classification of polynomially testable hereditary graph properties in property testing, not deterministic node-query complexity $\mathrm{min\text{-}cost}_n(\mathcal{P})$.

## What Was Not Covered (Bounded-Search Caveats)
- OpenAlex API returned `HTTP 429` during this run, and Crossref `query.title`/`query` searches did not return the specific *LIPIcs MFCS 2016* DOI directly (covered via arXiv, ECCC, `isitsolved`, GitHub, and web search).
- Offline/private works and non-indexed theses/notes were not inspected.
