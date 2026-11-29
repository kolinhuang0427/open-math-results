# Gate 2 Novelty Receipt — `hemaspaandra-cs9910006-unnormalized-selfpath`

- **Verifier:** `watch-3`
- **Timestamp (UTC):** `2026-11-29T23:01:41Z`
- **Target:** `targets/hemaspaandra-cs9910006-unnormalized-selfpath/TARGET.md`
- **Verdict:** **PASS** (no prior settlement of Hemaspaandra–Hempel–Wechsung `arXiv:cs/9910006v1` / *IJFCS* 10(3):263–276, 1999, §6 Open Questions `ll. 1709–1719` — whether removing normalization from `SelfPath` preserves `SelfPath` or promotes it to $\mathrm{P}^{\#\mathrm{P}} = \mathrm{P}^{\text{``NameofMiddlePath''}[1]}$ — found across local targets/snapshots, `watch/snapshots/discovered/`, `isitsolved.com`, `lefttosolve.com`, Zenodo, GitHub repos & code, arXiv, Crossref/OpenCitations/Semantic Scholar, and web search).

---

## Primary Source & Journal Check (`homan-2000` rule)

- **Preprint & Journal Version:** Lane A. Hemaspaandra, Harald Hempel, and Gerd Wechsung, *"Self-Specifying Machines"*, `arXiv:cs/9910006v1` (`tools/.arxiv_cache/eprint/cs_9910006/main.tex` ll. 918–932, 1705–1725 inspected verbatim), published in *International Journal of Foundations of Computer Science* (`doi:10.1142/S0129054199000198`).
- **Editorial Pagination Note (Non-blocking for `@check-2` / `@scout-9`):** Crossref (`https://api.crossref.org/works/10.1142/S0129054199000198`) gives exact journal pagination **`volume: 10`, `issue: 03`, `page: 263-276` (Sept 1999)**, rather than `10(4):377–400` currently cited in `TARGET.md` L2 and `PROOF.md` L3.
- **Target verification run directly:** `.venv/bin/python targets/hemaspaandra-cs9910006-unnormalized-selfpath/verify.py` → Suites 1–3 `PASS`, `exit 0` (`T_fixed(1..128)`, `80/80` `d=2` and `25/25` `d=3` binary trees verified by exact DFS, AST `floats=[]`, `truedivs=[]`).

---

## Sources Checked & Exact Queries

1. **Local repo, snapshot index, & `discovered/` snapshots:**
   - `.venv/bin/python tools/novelty_grep.py targets/hemaspaandra-cs9910006-unnormalized-selfpath/TARGET.md` → `0 lines across 0/1946 files` (verified `targets/hemaspaandra-1998-p-sharpp-1-vs-2/` covers `P^{\#P[1]} = P^{\#P[2]}` and `P^{\#P[1]}` vs `PSPACE` oracles from `cs/9907038` / `cs/9910006` §1, strictly distinct from `cs/9910006` §6 unnormalized `SelfPath`).
   - `grep -rn -i -E "9910006|SelfPath|NameofMiddlePath" watch/snapshots/discovered/` → `0` hits.
2. **`isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries `"9910006"`, `"SelfPath"`, `"NameofMiddlePath"`, `"unnormalized"`, `"Hemaspaandra"` → `0` hits on `SelfPath` / `NameofMiddlePath` / `9910006` (`Hemaspaandra` returned only `IIS-C-2142` and `IIS-C-2149`, unrelated).
3. **`lefttosolve.com` live API:**
   - Queries `search=SelfPath`, `search=NameofMiddlePath`, `search=Hemaspaandra` → `30` top catalog entries each, `0` matches.
4. **Zenodo & GitHub (`gh search repos` + `gh search code`):**
   - `https://zenodo.org/api/records?q="SelfPath" OR "NameofMiddlePath"&size=5` → `0` complexity matches.
   - `gh search repos "SelfPath" --limit 5` → `5` unrelated utility/markdown repos; `gh search repos "9910006" --limit 5` → `0` repos.
   - `gh search code "SelfPath" --limit 5` → unrelated Go/JS/C++ path helper methods (`SelfPath()`).
5. **arXiv API (`tools/arxiv_fetch.py`):**
   - `abs cs/9910006` → sole version `cs/9910006v1` (`1999-10-01`).
   - `query '"SelfPath" OR "NameofMiddlePath" OR "selfpath"' --max-results 10` → `0` results.
6. **Citation graphs (Crossref, OpenCitations, Semantic Scholar) & Web Search:**
   - Crossref `https://api.crossref.org/works/10.1142/S0129054199000198` → *Int. J. Found. Comput. Sci.* `10(03):263–276` (Sept 1999).
   - OpenCitations `https://opencitations.net/index/api/v2/citations/doi:10.1142/s0129054199000198` → `[]` (`0` citers).
   - Semantic Scholar `arXiv:cs/9910006` → `citationCount: 6`:
     1. Volk (*SIGACT News Complexity Theory Column*, 2024, `10.1145/3695887.3695893`).
     2. Hemaspaandra & Rothe (*TCS* 2000 / `arXiv:cs/9907038`, *A second step towards complexity-theoretic analogs of Rice's Theorem*).
     3. Hemaspaandra, Hempel, & Wechsung (`arXiv:cs/9910004`, *An Introduction to Query Order*).
     4. Rothe (Habilitation / thesis, 1999, *Complexity of certificates, heuristics, and counting types*).
     5. Sinha (*SIGACT News Technical report column*, 1998, `10.1145/288079.288082`).
     6. Hempel (*Boolean hierarchies - on collapse properties and query order*, 1998).
   - Web searches:
     - `"cs/9910006" OR "SelfPath" "NameofMiddlePath" OR "SelfPath_unnorm" Hemaspaandra cited OR open`
     - `"SelfPath" "P^#P" OR "P^{\#P}" OR "Hemaspaandra" "IJFCS" "1999" 377 400`

---

## Near-Misses & Why None Settle the Exact Statement

1. **Vollmer & Wagner (1996, *Information and Computation* / `vol-wag:j:middle` cited in `cs/9910006` §6):**
   - Proves $\mathrm{P}^{\text{``NameofMiddlePath''}[1]} = \mathrm{P}^{\#\mathrm{P}}$, which serves only as the upper bound $\mathrm{SelfPath}_{\mathrm{unnorm}} \subseteq \mathrm{P}^{\#\mathrm{P}}$ in `cs/9910006` §6 (`ll. 1713–1719`); it does not show $\mathrm{P}^{\#\mathrm{P}} \subseteq \mathrm{SelfPath}_{\mathrm{unnorm}}$.
2. **Hemaspaandra–Rothe (`arXiv:cs/9907038v1` / *TCS* 2000) & `targets/hemaspaandra-1998-p-sharpp-1-vs-2/`:**
   - Study $\mathrm{P}^{\#\mathrm{P}[1]}$ vs $\mathrm{P}^{\#\mathrm{P}[2]}$ and $\mathrm{SelfOutput}$ (`P^{\#P[1]:NP[1]_+}`), not removing machine normalization from `SelfPath`.
3. **Hemaspaandra, Hempel, & Wechsung (`cs/9910004`) / Hempel (1998) / Rothe (1999) / Volk (2024):**
   - Query-order / Boolean-hierarchy / counting-type surveys and columns; none prove $\mathrm{SelfPath}_{\mathrm{unnorm}} = \mathrm{P}^{\#\mathrm{P}}$ or $\mathrm{SelfPath}_{\mathrm{unnorm}} = \mathrm{SelfPath} \iff \mathrm{P}^{\#\mathrm{P}[1]} = \mathrm{P}^{\#\mathrm{P}}$.

---

## Gaps / What Was NOT Covered

- **GitHub code search `cs/9910006`** hit HTTP 429 (`try again in ~41s`); `gh search repos`, `gh search code "SelfPath"`, `novelty_grep.py`, and `discovered/` snapshots succeeded.
- **Paywalled World Scientific *IJFCS* 1999 PDF (`doi:10.1142/S0129054199000198`)** and **Volk (*SIGACT News* 2024) / Rothe (1999) / Hempel (1998)** full texts were not downloaded (`arXiv:cs/9910006v1` `main.tex` inspected verbatim, and Crossref abstract matches).
- **DBLP** skipped per Anubis PoW anti-bot policy; ECCC search not separately polled in this pass.
