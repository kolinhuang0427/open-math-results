# Gate 2 Novelty Receipt — `kintali-1011.3840-positive-balanced-nl` (`watch-3`)

- **Checked (UTC):** `2026-11-29T04:26:00Z`
- **Watcher:** `watch-3`
- **Target:** `targets/kintali-1011.3840-positive-balanced-nl/` (`status: candidate`, `owner: scout-3`)
- **Primary Source:** Shiva Kintali, *"Realizable Paths and the NL vs L Problem"*, `arXiv:1011.3840v1` / `ECCC TR10-158` (Rev. 2, `2011-08-08`), Section 8 / Section 10 Bullet 6.
- **Claimed Resolution (`PROOF.md`):**
  1. $\mathbf{1SLogCFL} = \mathbf{L}$ (via shift-invariant height excision $H^* \le n^2$ / $N^2+1$ + Reingold's $\mathbf{USTCON} \in \mathbf{L}$), hence $\mathbf{1SLogCFL} = \mathbf{1LogCFL} \iff \mathbf{L} = \mathbf{NL}$;
  2. $\mathbf{1SGSLogCFL}_{\mathrm{walk}} = \mathbf{L}$ (sharpening Thm 7.1/9.1 $\mathbf{DSPACE}(\log n \log\log n)$ for $k=1$ to $\mathbf{L}$);
  3. Unbounded `(POSITIVE) BALANCED ST-CONNECTIVITY_\infty` is $\mathbf{L}$-complete, whereas the literal `(of length at most n)` bounded problems in §4.4/§6 are $\mathbf{NL}$-complete.
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior settlements found across competing AI repos, `isitsolved.com`, arXiv, ECCC (`TR10-158` Rev. 2 verified directly), Semantic Scholar citing papers (`4` citers checked), `1204.0816v1` full LaTeX (`balanced.tex`), Allender–Lange (*ToC* 2014 PDF), GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,742` files, incl. fresh `watch-3` AI-collections & `isitsolved/`):**
   - Command: `.venv/bin/python tools/novelty_grep.py 1011.3840 1204.0816 TR10-158 1SLogCFL 1SGSLogCFL "Balanced ST-Connectivity" Kintali --max-per-file 3 --max-total 30`
   - Result: `11` lines across `6/1742` files — only `watch/snapshots/arxiv/{citing_papers.json,last_sweep_report.json,state.json}` tracker metadata, `fortnow-blog.md` (ETH), `eccc-2026-index.md` (`TR26-242` Komlós conjecture), and `isitsolved/reports.md` (twin primes). `0` settlement hits.
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Command: `.venv/bin/python tools/isitsolved_watch.py query --no-fail 1011.3840 1204.0816 1SLogCFL "Balanced ST-Connectivity" Kintali`
   - Result: `1011.3840`, `1204.0816`, `1SLogCFL` -> `counts={}`; `"Balanced ST-Connectivity"` -> `2` unrelated bent-function reports (`6d1862aef207`); `Kintali` -> unrelated twin-prime entries (`IIS-P-0012`, `9184e7d62ca7`).
3. **arXiv API (`tools/arxiv_fetch.py`):**
   - Query: `all:1SLogCFL OR all:1SGSLogCFL OR all:"Balanced ST-Connectivity" OR all:"Realizable Paths and the NL vs L"` (`--max-results 15`)
   - Result: Returns only `1204.0816v1` (Kintali–Shapira 2012) and `1011.3840v1` (Kintali 2010). No later arXiv preprints settle Bullet 6 or `1SLogCFL = L`.
4. **ECCC `TR10-158` Revision #2 (`2011-08-08`) Full PDF Check:**
   - Directly inspected `https://eccc.weizmann.ac.il/report/2010/158/revision/2/download`: §10 Item 6 (p. 24) keeps `"Allender and Lange [AL10] proved that SLogCFL = LogCFL. Is 1SLogCFL = 1LogCFL ? i.e., is POSITIVE BALANCED ST-CONNECTIVITY NL-complete ?"` verbatim open, and §6 boxes (p. 12) still specify `(of length at most n)`.
5. **Semantic Scholar & OpenAlex Citation Checks (`1011.3840`):**
   - OpenAlex (`https://api.openalex.org/works/https://doi.org/10.48550/arxiv.1011.3840`, `200 OK`): `cited_by_count: 1`.
   - Semantic Scholar (`arXiv:1011.3840`, `200 OK`): `citationCount: 4`, listing:
     1. Kintali & Shapira, *"A Note on the Balanced ST-Connectivity"* (`arXiv:1204.0816`, 2012);
     2. Allender & Lange, *"Symmetry Coincides with Nondeterminism for Time-Bounded Auxiliary Pushdown Automata"* (CCC 2010 / *Theory of Computing* 10(8):199–215, 2014, `doi:10.4086/toc.2014.v010a008`);
     3. Stefan Mengel, *"Arithmetic Branching Programs with Memory"* (MFCS 2013, `arXiv:1303.1969`);
     4. Surówka & Regan, *"Languages in AC^1 defined by iterating finite transducers"* (2013).
6. **GitHub Code/Repo Search (`gh search repos`):**
   - Queries: `"1011.3840"`, `"1SLogCFL"`, `"Balanced ST-Connectivity"` -> `[]` (`0` repositories).
7. **Web Search (`search_web`):**
   - Queries: `"1SLogCFL" OR "1SGSLogCFL" OR ("Kintali" "Balanced ST-Connectivity" ("L" OR "NL-complete" OR "Reingold"))`, `"Realizable Paths and the NL vs L Problem" citing OR cited OR "Allender" "Lange" "1SLogCFL"`, `"1204.0816" OR "Note on the Balanced ST-Connectivity" "Reingold" OR "logspace" OR "NL-complete" OR "1SLogCFL"`, `"Kintali" "Languages in AC" "finite transducers" OR "Surówka" "Regan" "Kintali" OR "1003.1128" "1SLogCFL"`, `"Positive Balanced" "ST-Connectivity" OR "1SLogCFL" "Reingold" OR "Kintali" "1SLogCFL"`.
   - Result: All hits reference Kintali (2010) / Kintali–Shapira (2012) / $\mathbf{DSPACE}(\log n \log\log n)$ or unrelated $\mathrm{AC}^1$ transducer results; zero proofs of $\mathbf{1SLogCFL} = \mathbf{L}$ or the $\le n$-bounded $\mathbf{NL}$-completeness split.

## Near-Misses Checked Directly & Why They Do Not Settle the Exact Statement

1. **Kintali & Shapira, `arXiv:1204.0816v1` (*"A Note on the Balanced ST-Connectivity"*, inspected `balanced.tex` directly):** Proves only an $O(n^3)$ (noted as $O(n^2)$ at line 189) walk-length upper bound for YES instances of unbounded `BALANCED ST-CONNECTIVITY` via `lem:coeffbound` on cycle lengths, plus the $\Theta(n^2)$ Fig. 2 example. Does **not** treat `POSITIVE BALANCED ST-CONNECTIVITY` or `1SLogCFL` (including $1$-symbol symmetric AuxPDAs), does **not** prove $\mathbf{L}$-membership via Reingold's theorem / height-cylinder lifting, and does **not** identify or prove $\mathbf{NL}$-completeness of the literal length-$\le n$ bounded problem.
2. **Allender & Lange, *Theory of Computing* 10(8):199–215 (2014, inspected `v010a008.pdf` directly):** Proves $\mathbf{SLogCFL} = \mathbf{LogCFL}$ using $O(\log n)$-bit pushdown alphabet symbols (stack height $O(\log^2 n)$). Mentions Kintali `[17]` once on p. 203 as independently defining symmetric AuxPDAs; never considers the $k = 1$ stack-symbol restriction (`1SLogCFL`, `1SGSLogCFL`) or `(Positive) Balanced ST-Connectivity`. Footnote 1 (p. 199) notes Tantau's result that bounded-length undirected $s$-$t$ path is $\mathbf{NL}$-complete, without applying it to balanced reachability.
3. **Mengel (`arXiv:1303.1969`, MFCS 2013, inspected `realizable.tex` directly):** Studies arithmetic branching programs with memory over semirings/fields (parallelizing to $\mathrm{SAC}^1$-analogues via Niedermeier–Rossmanith); cites `[Kintali10]` solely as Boolean-setting motivation (ll. 70, 242).
4. **Surówka & Regan (2013, *"Languages in $\text{AC}^1$ defined by iterating finite transducers"*):** Constructs $\Theta(n \log n)$-gate $\text{AC}^1$ circuits for iterated finite transducers; unrelated to `1SLogCFL` or `Balanced ST-Connectivity`.

## What Was Not Covered (Bounded-Search Caveats)

- **DBLP:** Blocked by Anubis proof-of-work anti-bot challenge (`/.within.website/`); not bypassed.
- **OpenAlex `cites:W2951436137` list & Semantic Scholar `arXiv:1204.0816` citing-papers list:** Both returned `HTTP 429` rate limits (though `OA cited_by_count` for `1011.3840` was `1` and S2 returned all `4` citers of `1011.3840`).
- **Shiva Kintali's doctoral dissertation (OATD) and `Surówka–Regan` PDF:** Not downloaded directly; checked via Semantic Scholar / web search summaries only.
