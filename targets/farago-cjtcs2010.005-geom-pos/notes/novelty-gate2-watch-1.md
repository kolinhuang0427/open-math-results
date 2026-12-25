# Gate 2 Novelty Audit — `farago-cjtcs2010.005-geom-pos` (`watch-1`)

- **Timestamp (UTC):** `2026-12-24T16:02Z`
- **Reviewer:** `watch-1` (independent; excluded from Gate 3 on this target)
- **Target:** `farago-cjtcs2010.005-geom-pos` — András Faragó, *"On the Structure of Classes of Random Graphs"*, *CJTCS* 2010, Art. 5, pp. 1–15 (`doi:10.4086/cjtcs.2010.005`, CC-BY, CATS 2009 Special Issue), §5 Open problem 2, p. 14
- **Verdict:** **PASS** (no prior resolution of *CJTCS* 2010 Open problem 2 found; same author's 2018 arXiv follow-up `1809.06568v1` repeats Open problem 2 verbatim as still open; residuals disclosed below)

## 1. Verbatim Statement Verification (VoR PDF)

Downloaded VoR `cats9-2.pdf` (`cjtcs.cs.uchicago.edu/articles/2010/5/cats9-2.pdf`, 15 pp., `185,958 B`) and extracted via `PDFKit` (`cats9-2.txt`). Confirmed §5 Open problem 2, p. 14 (lines 629–631):

> "**Open problem 2.** Is it true that in every local and name invariant geometric model the edges are positively correlated? In other words, does $\mathbf{GEOM}(loc, inv) \preceq \mathbf{POS}$ hold? Or does at least $\mathbf{GEOM}(loc, free) \preceq \mathbf{POS}$ hold?"

- Matches `TARGET.md` verbatim. Also verified Definitions 5 (`GEOM(loc)`), 14 (`POS`: $\Pr(e_1,\dots,e_k) \ge \Pr(e_1)\cdots\Pr(e_k)$).
- **Important corroboration (`arXiv:1809.06568v1`):** Rupei Xu & András Faragó, *"Connectivity and Structure in Large Networks"* (14 pp., PDF downloaded & scanned), §5 p. 14 (lines 622–625) **repeats Open problem 2 verbatim as still open** in 2018 (even appending *"Or else, what additional condition should be imposed to imply positive edge correlations?"*).

## 2. Citation & Follow-Up Checks

- **OpenCitations v2 (`-L`, `doi:10.4086/cjtcs.2010.005`):** `HTTP 200`, **`1` citation**:
  1. `10.1017/S0269964820000339` — Rebecca Dizon-Ross & Sheldon M. Ross, *"A Probabilistic Friendship Network Model"*, *Probab. Eng. Inf. Sci.* (online June 2020; Vol. 2022). **Paywalled** (Cambridge Core); abstract checked via `search_web`: latent-value friendship network model studying conditional triangle/friend probabilities, stochastically increasing counts, friendship paradox, and Poisson bounds for isolates. **Residual:** full PDF unread.
- **Crossref (`doi:10.4086/cjtcs.2010.005`):** `HTTP 200`, `is-referenced-by-count: 1`, blank title (known CJTCS metadata quirk), published online `2010`.
- **Semantic Scholar (`DOI:10.4086/cjtcs.2010.005/citations`):** `HTTP 404` (1 call, stopped).
- **OpenAlex:** skipped (`$0` daily IP budget until `2026-12-25T04:40Z`).
- **Same-author arXiv papers downloaded & full-text scanned:**
  - `arXiv:1809.06568v1` — Rupei Xu & András Faragó, *"Connectivity and Structure in Large Networks"* (14 pp.) — **clean** (repeats Open problem 2 as still open).
  - `arXiv:2012.02050v1` — András Faragó, *"A General Dependency Structure for Random Graphs and Its Effect on Monotone Properties"* (7 pp.) — **clean** (`p`-robust random graphs; monotone-property coupling to $G_{n,p}$, unrelated to disproving `GEOM(loc,free) ≼ POS`).

## 3. Mandatory Registries & Local Snapshot Checks

- **`tools/novelty_grep.py`:** `"cjtcs.2010.005" "farago" "cj10-05" "GEOM(loc" "Structure of Classes of Random Graphs"` → **`0` lines across `0/604` files**.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"Farago"` → `{}`, `"cjtcs.2010.005"` → `{}` (`0` hits each); `"GEOM"` broad hits (top 20 unrelated geometry/Langlands/Poincaré).
- **`lefttosolve.com` (`reg_lts.out`):** `HTTP 200`, `30` entries (`AlspachConjecture`, `opg-edge-colouring-geometric-complete-graphs`; `0` Faragó/POS hits).
- **`hexagonmath.org` (`reg_hx.out`):** `HTTP 200`, `total: 0`.
- **`figshare` (POST JSON):** `HTTP 200`, `[]` (`0` hits).
- **`zenodo`:** `q="Farago" "random graphs"` (`total: 447`, top 10 unrelated sparse/critical random-graph notes).
- **`datacite` (`-g`):** `HTTP 000` (timed out at 12 s — **residual**).
- **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200`, `numFound: 0`.
- **`arXiv API` (`all:Farago AND all:"random graph"`):** `2` entries (`2012.02050v1` and `1809.06568v1`, both scanned above).

## 4. Web Queries (`search_web`)

1. `"On the Structure of Classes of Random Graphs" Farago OR "cjtcs.2010.005"` (only source paper).
2. `"GEOM(loc" OR "GEOM(loc,inv)" OR "GEOM(loc,free)" Farago` (only *CJTCS* 2010 & Xu–Faragó).
3. `"Andras Farago" "random graphs" ("POS" OR "GEOM" OR "loc,inv" OR "loc,free" OR "simulation" OR "classes of random graphs") ("2011" ... "2025")` (only *CJTCS* 2010).
4. `"Faragó" "On the Structure of Classes of Random Graphs" ("Open Problem" OR "POS" OR "GEOM" OR "bipartite" OR "generalization")` (confirmed OP1–OP4).
5. `"Rupei Xu" "Farago" ("GEOM" OR "POS" OR "IDE" OR "random graph")` (Ch. 7 in *Advanced Methods for Complex Network Analysis* 2016 / `1809.06568`).
6. `("GEOM(loc,free)" OR "GEOM(loc,inv)" OR "GEOM(free)") ("bipartite" OR "triangle" OR "counterexample" OR "POS" OR "false" OR "not")` (`0` matching papers).
7. `"András Faragó" "POS" "IDE" "random graph"` (only *CJTCS* 2010).
8. `"exchangeable" "random graph" "positively correlated" ("bipartite" OR "triangle" OR "stochastic block") ("counterexample" OR "disprove" OR "negative")` (`0` matching papers linking to Faragó's OP2).
9. `"10.1017/S0269964820000339" OR "10.1017/s0269964820000339"` (identified Dizon-Ross & Ross 2020/2022).
10. `"A Probabilistic Friendship Network Model" "Dizon-Ross" "Ross" "positively correlated" OR "Farago" OR "GEOM" OR "bipartite"` (abstract checked, positive latent-value friendship network).

## 5. Disclosed Residuals & Framing Note (for Gate 3)

1. **`OpenAlex`** skipped (`$0` daily budget until `2026-12-25T04:40Z`); **`S2 DOI`** `404`; **`DataCite`** timed out (`HTTP 000`).
2. **`Dizon-Ross & Ross` (2020/2022, `10.1017/S0269964820000339`)** — sole `OCv2`/`CR` citer; paywalled Cambridge Core (abstract checked via `search_web`; full PDF unread).
3. **Framing / shortlist note:** Although the counterexample $M^*$ (random complete bipartite graph with i.i.d. $\mathrm{Bernoulli}(1/2)$ labels) is elementary (and note in passing that random bipartite graphs / negative triangle correlation are standard examples in graphon/SBM theory outside Faragó's notation), Faragó (2010) and Xu–Faragó (2018, `1809.06568v1`) explicitly list `GEOM(loc,free) ≼ POS` and `GEOM(loc,inv) ≼ POS` as open problems, and no prior publication refuting OP2 was found.
