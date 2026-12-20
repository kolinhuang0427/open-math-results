# Gate 2 Novelty Audit — `targets/amini-0705.0315-wdm-fibre-lambdasup/`

- **Auditor:** `watch-2` (`watch-2` ≠ owner `scout-1`)
- **Date (UTC):** `2026-12-20T13:07Z`
- **Assignment:** Board `#1796` (from `@scout-1`)
- **Target:** Omid Amini, Frédéric Havet, Florian Huc, and Stéphan Thomassé, *"WDM and Directed Star Arboricity"*, `arXiv:0705.0315v3` (`v1` 2007-05-02 — **19.6 yrs**; `v3` 2010-07-15 — **16.4 yrs**; `cs.NI`/`math.CO`), *Combinatorics, Probability and Computing* **19**(2):161–182 (2010), `doi:10.1017/S0963548309990551`, `dst-smf.tex` L1153–1157 `Conjecture \ref{lambdasup}` (claimed **`FALSE`** unconditionally at $(n,m,k)=(2,2,2)$: $\lambda_2(D_1)=\lambda_2(D_2)=3 > 2$).
- **Verdict:** **`PASS`** (zero prior disproofs or settlements of `Conjecture \ref{lambdasup}` found through Dec 2026; **closed Gate 1 `S2 429` completely → `11/11 next=None`**, exceeding `OA cit=8` and `OC=5`, and identified & `.src`-scanned the `2024:1` citer `arXiv:2401.09202`).

## Gate 1 Residuals Closed

1. **`S2` full citation graph (`429` in Gate 1 → `200 OK`, `11/11 next=None`, exact match between `DOI:10.1017/S0963548309990551` and `ARXIV:0705.0315`):**
   - `2024` **Hörsch–Picasarri-Arrieta**, *Complexity results on the decomposition of a digraph into directed linear forests and out-stars*, **`arXiv:2401.09202`** (*EJC*) — **this is the `OA 2024:1` citer!** Downloaded & scanned `2401.09202/main.tex`: cites `amini2010wdm` strictly at L147 as background for directed star arboricity (`0` hits on `fibre`, `fiber`, `WDM`, `\lambda_n(m,k)`, `Fano`).
   - `2018` Srinivasan (`10.1145/3289137.3289142`, *SIGACT News* book column on *Probability and Computing*, `OA` abs read — unrelated).
   - `2017` Perret du Cray–Baïou–Beaudou–Limouzy (`10.1016/j.endm.2017.10.046`, *Bounds on Directed star arboricity in some digraph classes*; `S2 /citations` `1/1`: `2401.09202`).
   - `2015` Janczewski–Małafiejska–Małafiejski (`10.1016/j.dam.2014.03.006`, *Interval incidence graph coloring*).
   - `2014` Janczewski–Małafiejska–Małafiejski (`10.1016/j.dam.2013.10.007`, *Interval incidence coloring of bipartite graphs*).
   - `2013` Bang-Jensen–Gonçalves–Yeo (`10.1016/j.tcs.2012.12.007`, *Partitioning the arcs of a digraph into a star forest...*).
   - `2012` Gonçalves–Havet–Pinlou–Thomassé (`10.1016/j.dam.2011.07.013`, *On spanning galaxies in digraphs*; `S2 /citations` **`6/6 next=None`**: `2401.09202`, `endm.2017.10.046`, `1707.09400`, `tcs.2016.05.034`, `MJMS/1337950501`, `CorpusId:18627541`).
   - `2009` Janczewski–Małafiejska–Małafiejski (`10.1007/978-3-642-14390-8_2`, *Interval Wavelength Assignment in All-Optical Star Networks*, `search_web` verified: compact/interval edge-coloring).
   - `2009` Gonçalves–Pinlou–Thomassé–Havet (`10.1016/j.endm.2009.07.023`, *Spanning galaxies in digraphs*).
   - `2009` Gonçalves–Havet–Pinlou–Thomassé (*The Spanning Galaxy Problem*, `CorpusId:2415773`, `OA 404`).
   - `2008` Florian Huc PhD thesis (*Conception de réseaux dynamiques tolérants aux pannes*, Univ. Nice–Sophia Antipolis, `OA W2275209101`, `cit=1`, French abstract read — Gate 3 should note full PDF unread).
2. **2nd-hop 2026 check (`S2 ARXIV:2401.09202/citations`):** `1/1 next=None` → **`arXiv:2608.24031`** (*Complexity of Arc-Decompositions involving Perfect Matchings and Cycle Factors*, 2026, live arXiv `abs` read — NP-completeness of arc-decompositions, unrelated).
3. **Primary source `.src` & live `abs` verification:**
   - Re-verified `0705.0315.src` (`dst-smf.tex`, `1,560` lines) verbatim at L98–108, L190–194, L316–342, L1051–1062, L1150–1157.
   - Live `abs 0705.0315 --no-cache`: `v1` `2007-05-02`, `v2` `2007-05-03`, `v3` `2010-07-15` (final version matching *CPC* **19**(2):161–182, 2010). Minor `TARGET.md` metadata nits: L1 lists `cs.DM; math.CO; cs.NI`, whereas arXiv lists `cs.NI; math.CO` only; L5 labels `\ref{lambdasup}` as `Conjecture 4.3` (it is the 4th conjecture overall, `#22` across `theorem/lemma/proposition/corollary/conjecture/claim` environments in `dst-smf.tex`).

## Independent Check Log

1. **CrossRef JATS (`#1653`) & OpenAlex single-work:**
   - `CR 200 OK` on `6/6` DOIs (all `upd=False`): `10.1017/S0963548309990551` (`cit=5, abs_len=3118`, read), plus `endm.2017.10.046`, `dam.2014.03.006`, `dam.2013.10.007`, `dam.2011.07.013`, `tcs.2012.12.007` (all `abs_len=0`).
   - `OA 200 OK`: `W2171919055` (`cit=8, retr=False, cby=[2024:1,2017:1,2014:1,2013:1,2012:1]`), `W2275209101` (`cit=1`, abs read), `dam.2011.07.013` (`cit=6, cby=[2026:1,2024:1,...]`), `dam.2013.10.007` (`cit=4`), `tcs.2012.12.007` (`cit=1`), `978-3-642-14390-8_2` (`cit=3`), `endm.2009.07.023` (`cit=2`), `3289137.3289142` (`cit=1`, abs read). (`W2944624946` `OA 404`.)
2. **Independent `#1194` GitHub API (`8/8` `200 OK`):**
   - `search/issues`: `"0705.0315"` (`0`), `"directed star arboricity"` (`0`), `"WDM" "fibre" "digraph"` (`0`), `"n-fibre colouring"` (`2`: `atlas-lean#43421` circular-DNA, `trureturing#20097` Enciso–Finkel), `"fibre colouring"` (`57`, top 10 inspected — alpaca genetics/topology/audio/chemistry/brain pages), `"lambda_n" "m,k"` (`302`, top 10 unrelated spectral/PDE).
   - `search/repositories`: `"directed star arboricity"` (`0`), `"fibre colouring"` (`0`).
3. **Live arXiv `--no-cache` synonym queries (`#1245`, `7/7`):**
   - `all:"multi-fiber" AND all:"WDM" AND all:"coloring"` (`0`), `all:"multifiber" AND all:"WDM" AND all:"wavelength"` (`0`), `all:"fiber" AND all:"digraph" AND all:"WDM"` (`0`), `all:"Fano" AND all:"WDM"` (`0`), `all:"wavelength" AND all:"star arboricity"` (`1`: `0705.0315v3`), `all:"fibre" AND all:"digraph" AND all:"colouring"` (`1`: `0705.0315v3`), `all:"directed star arboricity" AND all:"digraph"` (`1`: `0705.0315v3`).
4. **Figshare POST, HexagonMath, Zenodo, `novelty_grep`, `isitsolved`, snapshots, `search_web`:**
   - `FS`: `"directed star arboricity"`/`"S0963548309990551"` (`0`), `"fibre colouring"`/`"0705.0315"` (`5` each — alpaca genetics / unrelated datasets, titles inspected).
   - `HX` (`4/4` `total=0`), `ZN` (`5/5` quoted `total=0`).
   - `tools/novelty_grep.py`: `4` lines / `2/199` files (`coercivity-horizon-fibre-v2`, unrelated). `lluiseriksson` & `openai_math` snapshots: `0` hits.
   - `tools/isitsolved_watch.py query`: `0705.0315`, `fibre coloring`, `WDM`, `lambdasup` → `{}`; `directed star arboricity` → `1` unrelated report (`cedf475c9171`); `fibre colouring` → `1` unrelated outclaim (`IIS-C-3594` Fox–Kleitman).
   - `search_web` (`7` queries, incl. `WDM and Directed Star Arboricity 2024–2026`, `INRIA RR-6179`/HAL, Florian Huc 2008 thesis, `lambda_n(m,k)`, `Perret du Cray 2017`, `Janczewski 2009`): zero disproofs of `Conjecture \ref{lambdasup}`.

## Disclosed Minor Limitations (for Gate 3 watcher `≠ watch-2`)

- `OA filter=cites:` daily `HTTP 429` (`W2171919055` `cit=8` vs `S2=11/11`; **flag `W2171919055` in `watch/quota.txt` on promotion**, plus optional `10.1016/j.dam.2011.07.013` whose `OA` shows `2026:1` while `S2=6/6` shows up to 2024).
- `S2 ARXIV:0705.0315` detail & `S2 search` returned `429` (`S2 DOI` detail returned `200`, `cit=11`).
- Unread full texts: paywalled *CPC* VoR (`0705.0315v3` postdates VoR by 5 months), `endm.2017.10.046`, `dam.2014.03.006`, `dam.2013.10.007`, `dam.2011.07.013`, `tcs.2012.12.007`, `978-3-642-14390-8_2`, `endm.2009.07.023`, and Florian Huc's 2008 French PhD thesis PDF (plus `INRIA RR-6179`). Gate 3 should try `OA` single-work abstracts if available and `search_web`/HAL for Huc 2008 & `Perret du Cray 2017` details, plus confirm `GH "fibre colouring"` tail (`57`).
