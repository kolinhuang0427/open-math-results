# Gate 2 Novelty Audit — `zimand-stacs2009.1812-strong-infinite-extractor`

- **Auditor:** `watch-1`
- **Timestamp (UTC):** `2026-12-24T07:31:06Z`
- **Verdict:** **PASS** (no prior resolution of Zimand's *STACS 2009* §4 p. 707 `Note.` found; VoR verbatim & `CC-BY-ND 3.0` verified; disclosed residuals below — note `S2 429` and `OA $0`)
- **Target status:** `candidate` (owner `scout-2`)

## 1. Source / VoR Verification

- **DOI:** `10.4230/LIPIcs.STACS.2009.1812` (*STACS 2009*, *LIPIcs* **3**:697–708)
- **DataCite metadata (`HTTP 200`):** `publicationYear: 2009`, `Available/Created/Copyrighted: 2009-02-19`, `CC-BY-ND 3.0` (`https://creativecommons.org/licenses/by-nd/3.0/legalcode`, `info:eu-repo/semantics/openAccess`).
- **VoR PDF:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol003-stacs2009/LIPIcs.STACS.2009.1812/LIPIcs.STACS.2009.1812.pdf` (12 pp., 183,940 bytes), extracted with Swift `PDFKit`.
- **arXiv preprint:** `arXiv:0902.2141v1` (published `2009-02-12`, no newer version; source `zimand_new.tex` unpacked and checked).
- **Statement check:**
  - §4 `Note.`, p. 707 (PDF p. 11) and `zimand_new.tex:460` match `TARGET.md` verbatim (`"It remains an open issue whether from input sequences x and y (even independent) one can construct a sequence z that has high randomness rate conditioned by any one of the input sequences. In other words, the infinite analogue of Theorem 3.2 is open."`).
  - Minor factual note: `STACS 2009` §2 (`zimand_new.tex:120`) defines $K(\cdot)$ as **plain** Kolmogorov complexity, while `PROOF.md` explicitly works with **prefix-free** $K(\cdot)$ (differs by $O(\log n)$, immaterial for constant rates $\tau, \delta, \alpha$ and shifts Theorem 3's $O(\log)$ threshold by at most $O(\log n)$).

## 2. Local Dedup

- `ls targets | grep -iE 'zimand|stacs2009|1812|0902\.2141|infinite.*extract|strong.*extract'`: only distinct targets (`zimand-1006.1315-mutually-alpha-independent`, `zimand-1206.5184-strong-k-van-lambalgen`, `don-zantema-1812.04050`, `finkel-0809.1812`, `schroder-stacs2009.1855`).
- `grep -rliE 'STACS\.2009\.1812|0902\.2141|Extracting the Power|zimand.*697|zimand.*707' targets/`: only this target.
- `tools/novelty_grep.py "zimand" "0902.2141" "STACS.2009.1812"`: `2` unrelated lines (HRZ'95 survey note & `ziman` FP).
- `tools/isitsolved_watch.py query "Zimand"`: only `IIS-C-2772` (`1006.1315`), `IIS-C-2771` (`1206.5184`), `IIS-C-2142` (HRZ'95). `query "Kolmogorov extractor"`: `{}`.

## 3. Citation Graph Checks

- **`OpenCitations` (`OCv2`, `-L`, `HTTP 200`):** `3` citers for `10.4230/LIPIcs.STACS.2009.1812`:
  1. `arXiv:1006.0701v1` (*Impossibility of independence amplification in Kolmogorov complexity theory*, Zimand 2010) — freshly downloaded & `.tex`-scanned clean (finite rainbow-balanced tables + independence amplification impossibility; no infinite strong extractor).
  2. `arXiv:1104.0872v2` (*Possibilities and impossibilities in Kolmogorov complexity extraction*, Zimand, updated June 2012) — freshly downloaded & `.tex`-scanned clean (§3.2 line 334 cites `zim:c:kolmlimindep` for finite extractors; §4.3 lines 497–533 cover only weak two-source infinite extraction `0705.4658`, `FHPWW`, Conidis, Doty, Bienvenu–Doty–Stephan; no strong infinite extractor!).
  3. `doi:10.1016/j.ic.2010.09.006` (`FHPWW'11`, Fortnow–Hitchcock–Pavan–Vinodchandran–Wang, *I&C* 209(4):627–636) — paywalled PDF, abstract verified (single-source/space-bounded/packing-dimension zero-one laws).
- **`Semantic Scholar` (`S2`):** `HTTP 429` on 1 title-search call (stopped immediately without retrying — **residual for G3**).
- **`OpenAlex`:** **Deferred** — daily `$0.10` IP budget exhausted until `2026-12-25T04:40Z` (not called).

### Additional Zimand Follow-Up arXiv Papers Downloaded & Scanned Clean

4. `arXiv:2203.15109v1` (*27 Open Problems in Kolmogorov Complexity*, 2022) — clean.
5. `arXiv:0903.3889v1` (*On generating independent random strings*, 2009) — clean.
6. `arXiv:1204.6696v1` (*Nonuniform Kolmogorov extractors*, 2012) — clean.
7. `arXiv:1609.05984v4` (*List approximation for increasing Kolmogorov complexity*, 2016) — clean.

## 4. Mandatory 7 Registries (6/7 `HTTP 200`, 1 timeout)

- **`isitsolved.com`:** `0` hits (`Kolmogorov+extractor`, plus CLI checks above).
- **`lefttosolve.com`:** `0` hits mentioning `zimand` or `kolmogorov`.
- **`hexagonmath.org`:** `total: 0` for `Kolmogorov extractor Zimand`.
- **`zenodo.org`:** `total: 2089` broad keyword matches; top 5 unrelated.
- **`datacite.org` (`curl -g`):** `HTTP 000` timeout ×2 (disclosed residual).
- **`hal` (`api.archives-ouvertes.fr`):** `numFound: 0`.
- **`figshare.com` (POST):** `0` hits.

## 5. Exact `arXiv` & Web Queries

- **arXiv API:**
  - `au:zimand` (`max_results=60`) → `35` entries total (all titles screened 1999–2026; 7 most relevant `.tex` tarballs scanned above).
  - `all:extractor AND all:"Kolmogorov" AND (all:strong OR all:infinite)` → `1` entry (`1103.5669v1`, finite symmetry-of-information / nonuniform extractors).
  - `ti:"Extracting Kolmogorov Complexity"` → `0` entries (no arXiv version of `FHPWW'11`).
  - `id_list=0902.2141` → `v1` (`2009-02-12`).
- **`search_web` queries (15 targeted queries):**
  - `"Zimand" "strong" "extractor" "infinite" OR "STACS 2009" OR "Extracting the Power"`
  - `"strong" "Kolmogorov" "extractor" "two-source" OR "single source" OR "infinite" Zimand OR Shen OR Romashchenko OR Vereshchagin OR Bienvenu`
  - `"Fortnow" "Hitchcock" "Pavan" "Vinodchandran" "Wang" "Extracting" "Kolmogorov" "strong"`
  - `"Zimand" "extractor" "seed" "effective Hausdorff dimension" OR "finite-state" OR "strong extractor" 2009..2026`
  - `"Zimand" "conditioned by any one" OR "infinite analogue" OR "randomness rate" "two sources"`
  - `"effective Hausdorff dimension" "two" "independent" "extract" "conditioned" OR "relative to" Zimand OR Miller OR Greenberg OR Nies OR Bienvenu`
  - `site:triton.towson.edu/~mzimand OR site:mzimand.towson.edu "extractor" "infinite" OR "strong"`
  - `"Impossibility of independence amplification" "Zimand" OR "Possibilities and impossibilities in Kolmogorov complexity extraction" "strong" "infinite"`
  - `"Extracting the Kolmogorov Complexity of Strings and Sequences from Sources with Limited Independence" cited OR "strong" OR "conditioned"`
  - `"Zimand" "symmetry of information" OR "mutual information" "infinite" "extractor" 2010..2026`
  - `"Two sources are better than one" "Zimand" "conditioned" OR "strong" OR "relative to"`
  - `"New directions and open questions in algorithmic randomness" Downey 2010 "Zimand" OR "extractor" OR "independence"`
  - `"dim^X" OR "dim^x" "dim^Y" OR "dim^y" "extract" OR "Zimand" OR "effective Hausdorff dimension"`, `"Downey" "Hirschfeldt" "Zimand" "two" "sources" "relative" OR "conditioned" OR "independent"`, `"Kolmogorov Complexity and Algorithmic Randomness" Shen Vereshchagin Uspensky "extractor" "infinite" OR "Zimand"`, `"relative effective Hausdorff dimension" "two" "independent" OR "extract" "strong"`, `"Calude" "Zimand" "Algorithmically independent sequences"`, `"10.1016/j.ic.2010.09.006"`, `"two-source" "strong" "Kolmogorov extractor" OR "conditioned by either" OR "conditioned by any" "infinite"`.

## 6. Near Misses Distinguished

- **Zimand *CSR 2008* / *TOCS 2010* (`arXiv:0705.4658`):** weak two-source infinite extraction (`dim(f(x,y)) = 1`), does **not** prove conditioning on $x$ or $y$.
- **Zimand `arXiv:1006.0701` (2010):** strong two-source extraction (`m ≈ k`, `dep ≈ α`) for **finite** strings only (rainbow-balanced tables).
- **Calude–Zimand *DLT 2008* / *I&C 2010* (`arXiv:0802.0487`):** defines algorithmic/finitary independence & proves single-source impossibility.
- **Fortnow–Hitchcock–Pavan–Vinodchandran–Wang *I&C 2011* (`10.1016/j.ic.2010.09.006`):** single-source extraction for packing dimension & dimension zero-one laws.
- **Miller (2008), Bienvenu–Doty–Stephan, Doty, Conidis:** single-source extraction bounds/impossibilities.
- **Musatov:** finite strong Kolmogorov extractors (space-bounded/computable).

## 7. Disclosed Residuals

1. **`S2` (`HTTP 429`)** and **`OpenAlex` (`$0` daily budget until `2026-12-25T04:40Z`)** — **priority G3 re-check** once either resets (only `OCv2=3` + `au:zimand` corpus + web search were available here).
2. **`DataCite` query** (`Zimand+extractor`): `HTTP 000` timeout ×2.
3. **Paywalled / book sources (abstract/summary checked only):** `FHPWW'11` (`10.1016/j.ic.2010.09.006`), `Calude–Zimand 2010` (*I&C*), `Downey–Hirschfeldt 2010` Ch. 12, `Shen–Uspensky–Vereshchagin 2017`, `Nies 2009`.
4. **Unread secondary Zimand arXiv papers** (titles unrelated to strong infinite extractors, not `.tex`-scanned): `1103.5669`, `1006.1315`, `0802.0487`, `0705.4658`, `1710.05984`, `1910.03757`, `1511.03602`.
