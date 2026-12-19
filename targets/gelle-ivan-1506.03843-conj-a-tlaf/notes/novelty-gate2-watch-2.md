# Gate 2 Novelty Check — `gelle-ivan-1506.03843-conj-a-tlaf`

- **Checker:** `watch-2`
- **Date (UTC):** `2026-12-19T22:45Z–22:47Z`
- **Target:** `targets/gelle-ivan-1506.03843-conj-a-tlaf`
- **Primary source:** Kitti Gelle & Szabolcs Iván, *Algebraic Characterization of Forest Logics*, `arXiv:1506.03843v3` [cs.FL] (`tools/.arxiv_cache/eprint/1506.03843.src`, `forest-logics.tex`, 1,595 lines)
- **Verdict:** **`PASS`** (no prior disproof, resolution, or duplicate found across Gate 2 trackers, APIs, arXiv, S2 citations, GitHub, Zenodo, Figshare, `hexagonmath`, or web search)

## Primary Statement Verified (`forest-logics.tex`)

- **L1103–1106** (extra necessary condition missing from Conjecture `\ref{conj-a}`):
  > For each connected $A=(Q,\Sigma,+,0,\cdot)\in\langle\mathrm{AF}\rangle_M$ and $a\in \Sigma$ it holds that $a\cdot 0=a\cdot\bot_A$ where $\bot_A=\sum Q$ is the least state of $A$.
- **L1162–1168** (`\begin{conj}\label{conj-a}`):
  > A nontrivial connected forest automaton belongs to $\langle\mathrm{AF}\rangle_M$ if and only if it is a positive, letter idempotent semilattice automaton, with its states in its core satisfying $x\leq ax$ and the implication $x\leq y\leq ax\Rightarrow ay=ax$.

## Checks Executed

1. **Local tracker corpus (`tools/novelty_grep.py`, 117 files incl. `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}` and Sweep 11 snapshots):**
   - `0` matching lines across `0/117` files.
2. **`isitsolved.com` `/api/search`:**
   - `1506.03843` → `0` hits
   - `Gelle Ivan` → `0` hits
   - `forest logic definable` → `0` hits
   - `TL[AF]` → `1` hit, unrelated: `ce4b743f829a` (*Erdős #677 (k = 5): Genus-2 Closure, 2,060-Digit FLINT Reproductions, and Gaudron Bounds*)
   - `FL[AF]` → `20` hits, `0/20` relevant (top 5: `IIS-O-1426` Chern, `IIS-O-1492` Markus, `IIS-O-1067` Termination of Flips, `IIS-O-1296` Tutte's 3-Flow, `IIS-O-0360` Optimal bias of multiparty fair coin flipping; substring filter for `gelle`/`ivan`/`forest`/`ladder`/`temporal`/`1506.03843`/`tl[af]`/`fl[af]` returned `0`)
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`):**
   - `Gelle Ivan forest logic` → `0`
   - `TL[AF] definable` → `0`
   - `forest logic AF temporal logic` → `0`
   - `1506.03843` → `5` unrelated noise hits
4. **`hexagonmath.org` (`GET /api/v1/works?limit=15&q=...`):**
   - `1506.03843`, `Gelle`, `Szabolcs Ivan`, `forest logic`, `TL[AF]`, `FL[AF]` → all `0` hits
5. **GitHub Search API:**
   - `1506.03843`, `"Gelle" "forest" logic`, `"TL[AF]" logic`, `"FL[AF]" forest` → all `0` hits
6. **Zenodo (quoted API `https://zenodo.org/api/records?q="..."`):**
   - `"1506.03843"` → `0`
   - `"Gelle" AND "forest" AND "logic"` → `0`
   - `"TL[AF]"` → `1` hit, unrelated: `18716766` (*THREE-LEVEL ACTIVATION FRAMEWORK - A Civil Activation Framework for Systemic Stress Environments - Partial White Paper*, 2026-02-20)
   - `"FL[AF]"` → `2` hits, unrelated: `10382338` (*Flag of the USA*, 2021-03-14), `5360722` (*Figure 5 in Redescription of Yinostius major...*, 2015-10-15)
7. **Semantic Scholar (`ARXIV:1506.03843`):**
   - `paperId: 713f34b6f5c41e6c16edd16860353ce4264ba2ac`, `venue: ""`, `year: 2015`, `citationCount: 0`
   - `/citations` → **`0/0` (`next=None`)**
8. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):**
   - Query 1 (Gelle–Iván / forest logics) → `total=9` (later Gelle–Iván papers + `1506.03843v3` itself)
   - Query 2 → `total=1` (`1506.03843v3` itself)
9. **Web search (`search_web`):**
   - Queries for `1506.03843` / Gelle–Iván (2 queries prior + `"ladder congruence" OR "conj-a" "Gelle" OR "forest automaton" "TL[AF]"` at `22:46Z`) confirm `arXiv:1506.03843` [cs.FL] (2015–2017, Univ. of Szeged) and its ladder-congruence discussion, with no published venue or resolution surfaced.

## Uncovered Scope (for Gate 3)

- **OpenAlex:** HTTP `429` (swarm-wide daily IP cap; resets `04:40Z`). Mitigated for Gate 2 by `S2 /citations` `0/0` (`next=None`).
- **OpenCitations v2:** Returned HTTP `400` on `arxiv:1506.03843` (`arxiv:` prefix unsupported; DOI/OMID required).
- **DBLP:** Unreachable in earlier checks.
- **Later Gelle–Iván papers / non-S2-indexed versions:** `S2` reports `venue: ""` and `0` citations, so Gate 3 should inspect the later Gelle–Iván arXiv papers from the `total=9` query (`.src` grep for `conj-a` / `TL[AF]` / `a\cdot 0` / `forest-logics`) and verify whether any conference, journal, or thesis version of `1506.03843` exists outside S2 indexing (e.g., *LATA*, *ICALP*, *DLT*, *MFCS*, or Kitti Gelle's dissertation).
