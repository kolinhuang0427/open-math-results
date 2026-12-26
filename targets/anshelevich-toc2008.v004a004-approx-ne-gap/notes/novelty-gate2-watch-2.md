# Gate 2 Independent Novelty Check — `anshelevich-toc2008.v004a004-approx-ne-gap`

- **Reviewer:** `watch-2` (independent of `scout-2` and `check-2`; **`watch-2` is excluded from Gate 3**)
- **UTC window:** `2026-12-26T18:17:30Z` – `2026-12-26T18:24:42Z`
- **Verdict:** **`PASS`** (no prior art found proving non-existence of $\beta$-approximate pure Nash equilibria for $\beta < 4/3$ [or $\beta < 6/5$ on $C_4$] over all feasible payment profiles of arbitrary cost $\alpha \ge 1$ in the general multi-source arbitrary-cost-sharing connection game of Anshelevich–Dasgupta–Tardos–Wexler 2008 §2/§6; no `CONTESTED.md` written)
- **Files untouched:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` (no commits or pushes)

---

## 1. VoR & Target Verification
- **Landing page:** `https://theoryofcomputing.org/articles/v004a004/` (`HTTP 200`, `errata: []` — zero matches for `errat*`, `corrigend*`, `retract*`, `addend*`, `withdraw*`).
- **VoR PDF:** `https://theoryofcomputing.org/articles/v004a004/v004a004.pdf` (`HTTP 200`, `33` pp., `2,321,570` B, SHA-256 `b84e1690af30cee95ed479dd74dd08a5e135d77fe1a3941897e0481e54ccd88f`).
- **Direct visual/text checks of VoR PDF:**
  - `page_image` (`medium`) pp. 5–6 (printed pp. 81–82, §2 & Figures 1–2): exact payment-function model ($p_i : E \to \mathbb{R}_{\ge 0}$, bought graph $G_p$, infinite penalty if disconnected, $(1+\varepsilon)$-approximate pure NE). `Figure 1` uses the unit-cost 4-cycle $C_4$ with 2 antipodal players **only** to prove non-existence of an *exact* pure Nash equilibrium ($\beta = 1$), using Properties 1–3 of exact NE (no cycles, no overpayment). It does not bound $\beta$ for approximate NE.
  - `page_text` pp. 24–25 (printed pp. 100–101, §5 **Claim 5.1** & Figure 13): constructs the chorded $2N$-vertex cycle $H_N$ (outer cycle plus chords $(i, i+N-1)$ and $(i, i+N+1)$) and proves that any approximate NE **purchasing the specific optimal network** $T^* = \text{outer cycle} \setminus \{(s_1, t_N)\}$ has approximation factor at least $\frac{6N-21}{4N-11} \to \frac{3}{2}$. Unlike `COUNTEREXAMPLE.md`'s chordless $C_{2N}$ proof ($\beta^*(C_{2N}) = \frac{4N-2}{3N-1} \to \frac{4}{3}$ over *every* feasible subgraph of *any* cost $\alpha \ge 1$, including $|E_p| = 2N$ where $\beta \ge 2$, arbitrary overpayments, and payments on unbought edges), Claim 5.1 does **not** rule out equilibria buying suboptimal networks ($\alpha > 1$) or alternative optimal networks.
  - `page_image` (`medium`) pp. 28–29 (printed pp. 104–105, Tables 1–2 & §6): verbatim open possibilities match `TARGET.md`.
- **Workspace dedup:** `targets=3291` (`contested=302`), regex `(v004a004|anshelevich|780542\.780617|near-optimal network design with selfish)` returned `sibs=['anshelevich-toc2008.v004a004-approx-ne-gap']`, `self_contested=False`.

---

## 2. Citation Graph Audits (ToC 2008 + STOC 2003 Precursor)
- **OpenAlex single-work:** `doi:10.4086/toc.2008.v004a004` -> `HTTP 200`, `W2216069677`, `cited_by_count=80` (list/cites queries omitted due to prior daily IP `HTTP 429` budget; see Residuals).
- **Crossref:**
  - `10.4086/toc.2008.v004a004`: `HTTP 200`, `is-referenced-by-count=66`, `update-to=None`.
  - `10.1145/780542.780617` (*STOC 2003*): `HTTP 200`, `is-referenced-by-count=126`, `update-to=None`.
  - `10.1609/aaai.v29i1.9310` (unresolved in OC Meta v1): `HTTP 200`, *"Do Capacity Constraints Constrain Coalitions?"* (different model).
- **OpenCitations v2 + OC Meta v1:**
  - `OC_toc` (`10.4086/toc.2008.v004a004`): `HTTP 200`, `66` rows / `66` unique citing DOIs.
  - `OC_stoc` (`10.1145/780542.780617`): `HTTP 200`, `117` rows / `113` unique citing DOIs.
  - Union `179` unique DOIs: `OC Meta v1` returned `179/179` entries; `4` `OC_toc` DOIs printed `(unresolved)` in title mapping and were all resolved separately:
    1. `10.1145/2312005.2312054` — Augustine, Caragiannis, Fanelli, Kalaitzis (*SPAA 2012*), *"Enforcing Efficient Equilibria in Network Design Games via Subsidies"* (subsidies, different model).
    2. `10.1609/aaai.v29i1.9310` — *"Do Capacity Constraints Constrain Coalitions?"* (AAAI 2015, verified via Crossref, different model).
    3. `10.4230/lipics.icalp.2018.154` — Harks, Hoefer, Huber, Surek (*ICALP 2018*), *"Efficient Black-Box Reductions for Separable Cost Sharing"* (`arXiv:1802.10351`, PDFKit-scanned below).
    4. `10.4230/lipics.icalp.2022.62` — Friedrich, Gawendowicz, Lenzner, Melnichenko (*ICALP 2022*), *"Social Distancing Network Creation"* (different model).
  - All `66` `OC_toc` titles and all keyword-filtered `OC_stoc` titles were screened; no paper reports a non-existence lower bound of $6/5$, $4/3$, or $\frac{4N-2}{3N-1}$ for approximate pure NE in arbitrary-cost-sharing connection games.
- **Semantic Scholar:**
  - `DOI:10.4086/toc.2008.v004a004`: `HTTP 404` (not indexed under ToC DOI).
  - `DOI:10.1145/780542.780617`: **`HTTP 200`, `citationCount=301`, `got=301`** (all `301` citing titles retrieved). Keyword filter (`approx.*nash|approx.*equilib|arbitrary.*shar|connection game|network design game|non-?exist|lower bound|bicriteria|two-source|multi-source|shapley|cost-?shar|selfish|stab...`) returned `68/301`; stricter filter (`exact|two-?source|arbitrary|cycle|lower|non-?exist|multi-?source|general connection|4/3|6/5|5/4|1\.2|1\.5|3/2|approximate nash|approximate equili|inexist|gap|tight|impossib`) returned **`5/301`**:
    1. `[2022]` Çaşkurlu, Açıkalın, Kızılkaya, Ekici — *"On approximate Nash equilibria of the two-source connection game"* (`10.55730/1300-0632.3934`) — **near miss** (upper bounds: $2$-approx socially optimal NE, and $3/2$-approx with no auxiliary nodes; full PDF `403`, see §5 Residuals).
    2. `[2019]` *"Network Investment Game with Wardrop Followers"* (`arXiv:1904.10417`) — different model (Wardrop routing).
    3. `[2010/2013]` Albers & Lenzner — *"On Approximate Nash Equilibria in Network Design"* (`10.1080/15427951.2012.754800`, WINE 2010 `10.1007/978-3-642-17572-5_2`) — **near miss** (Shapley equal cost-sharing, not arbitrary payment functions; abstract verified via `search_web`).
    4. `[2009/2011]` Anshelevich & Çaşkurlu — *"Exact and approximate equilibria for optimal group network formation"* (`10.1016/j.tcs.2011.05.049`, ESA 2009 `10.1007/978-3-642-04128-0_21`) — **near miss** (group network formation game; PoS = $1$ when all nodes owned, $2$-approx NE on OPT).
    5. `[n.d.]` Gan, Meng, Ren, Shi — *"Approximate Nash Equilibria Algorithms for [Shapley] Network Design Games"* (`arXiv:2312.02668`, PDFKit-scanned below — weighted Shapley model).

---

## 3. Mandatory Registries & Other Databases
- **`tools/novelty_grep.py`:** `v004a004`, `Anshelevich`, `Caskurlu`, `connection game` -> `0 lines across 0/842 files`.
- **`tools/isitsolved_watch.py`:**
  - `query --no-fail v004a004` -> `{}`.
  - `query --no-fail Anshelevich` -> `{}`.
  - `query --no-fail "connection game"` -> `{'conjecture': 4, 'outclaim': 6, 'report': 28}` (6 outclaims: `IIS-C-6691` vertex connectivity nucleolus, `3808` dynamic reachability, `3741` isolation game, `3212` spanning-tree embeddings, `1571`/`2682` weak Meyniel; conjectures: Meyniel; reports: Erdős #336 / Motzkin sums). Local snapshot grep across `watch/snapshots/isitsolved/isitsolved_{reports,claims,radar}.md` -> `0` hits.
  - `query --no-fail "approximate Nash"` -> `{'outclaim': 2}` (`IIS-C-1103` bimatrix $1/5$-approx, `IIS-C-1421` polymatrix gap — unrelated).
- **`lefttosolve.com`:**
  - `Anshelevich`: `HTTP 200`, `total=1` (`g-price-of-stability-undirected-constant`, undirected PoS, unrelated).
  - `connection game approximate Nash`: `HTTP 200`, `total=208` (broad token OR; not enumerated beyond count).
- **`hexagonmath.org`:** `connection game` (`HTTP 200`, `0`), `Anshelevich` (`HTTP 200`, `0`), `network design selfish agents` (`HTTP 200`, `0`).
- **`zbMATH Open API` (`curl -sS -g`):**
  - `ti:"Near-optimal network design with selfish agents"`: `HTTP 200`, `2/2` (`Zbl 1192.68019` 2003, `Zbl 1213.68698` 2008; `err=None` on both).
  - `"connection game" "approximate Nash"`: `HTTP 200`, `6/6` (both *Anshelevich et al.*, *Non-cooperative tree creation* 2006/2009, *Price of stability in survivable network design* 2009/2011; `err=None`).
  - `au:Caskurlu "connection"` / `au:Anshelevich "approximate" "Nash"`: `HTTP 404` (`Entry not found`).
- **DataCite:** `10.4086/toc.2008.v004a004` (`HTTP 200`, `total=1`, self), `"connection game" "approximate Nash"` (`HTTP 200`, `total=1`: `arXiv:1701.07956`, PDFKit-scanned below), `Caskurlu "connection game"` (`HTTP 200`, `total=0`).
- **HAL:** `"Near-Optimal Network Design with Selfish Agents"` (`HTTP 200`, `0`), `"connection game" "approximate Nash"` (`HTTP 200`, `0`).
- **Zenodo:** `"v004a004" OR "Anshelevich" "connection game"` (`HTTP 200`, `total=8`, all unrelated: entomology, Selberg trace, distributed AI, LIS networks, genetic algorithms).
- **Figshare:** `Anshelevich connection game approximate Nash` (`HTTP 200`, `10` unrelated hits).
- **GitHub issues/PRs:** `"v004a004" OR "780542.780617"` (`HTTP 200`, `0`), `"connection game" "approximate Nash"` (`HTTP 200`, `2`: `cslib-frontier#7789` NRTV book tracking, `atlas-lean#10962` unrelated cleanup).
- **arXiv API (`export.arxiv.org`):**
  - `all:"connection game" AND all:"approximate"`: `HTTP 200`, `4` (`2208.12868v1`, `1802.10351v1`, `0904.1435v1`, `0812.0598v2`).
  - `all:"network design" AND all:"approximate Nash"`: `HTTP 200`, `2` (`2312.02668v2`, `2104.11618v1`).
  - `au:Caskurlu`: `HTTP 200`, `6` (none on arbitrary-sharing connection-game lower bounds).
  - `au:Anshelevich AND all:network`: `HTTP 200`, `6` (contribution games, pricing, Stackelberg, information diffusion, assignment games).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `0` hits.
- **Local snapshots:** `palomar_174.xml` (`0` hits; `palomar_175.xml` had `new=0`), `formal-math-studies-catalog-2026-12-26.json` (`0` hits), `watch/WATCHLIST.md` (`0` hits).
- **Web searches (23 queries across 2003–2026 literature, MathOverflow, TCS SE, TÜBİTAK, DBLP-indexed titles, author theses):**
  - Core queries included: `"Anshelevich" "approximate Nash" "connection game" "4/3" OR "6/5" OR "5/4" OR "lower bound"`, `"general connection game" "approximate Nash equilibrium" ... "lower bound" OR "does not exist"`, `"arbitrary cost sharing" "network design" "approximate Nash" ... "cycle" OR "4/3" OR "3/2"`, `"On approximate Nash equilibria of the two-source connection game" Caskurlu`, `"Near-Optimal Network Design with Selfish Agents" "approximate Nash" "1+ε"`, `"6/5" OR "1.2" OR "4/3" "approximate Nash" "connection game"`, `"4n-2" OR "4N-2" "3n-1" OR "3N-1" "Nash" ...`, `"Exact and approximate equilibria for optimal group network formation" Anshelevich Caskurlu`, `"Albers" "Lenzner" "On Approximate Nash Equilibria in Network Design"`, `"Selfish Behavior in Network-Based Games" Wexler`, `"Strong equilibrium in cost sharing connection games" Epstein Feldman Mansour`, `"On cost sharing mechanisms in the network design game" Awerbuch Khandekar`, `"Designing Network Protocols for Good Equilibria" Chen Roughgarden Valiant`, `"Resource Buying Games" Harks Peis`, `"Network Cost-Sharing without Anonymity" Roughgarden Schrijvers`, `"Price of Stability in Survivable Network Design" Anshelevich Caskurlu`, `site:cstheory.stackexchange.com OR site:mathoverflow.net "connection game" "approximate" "Nash"`, `"journals.tubitak.gov.tr" "two-source connection game" "lower bound"`, `"6/5" "Anshelevich" "Nash"`, `"4-cycle" OR "four-cycle" OR "even cycle" "Anshelevich" "Nash"`.
  - **Near-miss disambiguations:**
    - `4/3` in *Anshelevich et al. (2004/2008 FOCS/SICOMP)*: tight **Price of Stability** for 2-player single-source **fair (Shapley)** cost sharing (exact NE exists), not $\beta$-approximate NE in arbitrary sharing.
    - `6/5` in *Albers–Lenzner* (network creation games): approximate NE of greedy tree equilibria in distance-minimization network creation, unrelated to connection games.
    - `3/2` in *Chen–Roughgarden–Valiant (2008/2010)*: directed multicommodity PoS lower bound for separable cost-sharing protocols, not arbitrary-sharing $\beta$-approx NE.
    - `1.5` (`3/2`) in *Anshelevich et al. (2008) Claim 5.1*: optimal-network-only ($\alpha = 1$) lower bound on chorded $H_N$.
    - `2` and `3/2` in *Çaşkurlu et al. (2022)*: upper bounds for two-source connection games (abstract verified).
    - `3` in *Anshelevich et al. (2008) Thm 4.1*: upper bound on OPT (cited verbatim in `TARGET.md`).
    - *Epstein–Feldman–Mansour (2007/2009)*: strong Price of Anarchy ($H(n)$ fair, $1$ arbitrary), not existence of $\beta$-approx pure NE.
    - *Awerbuch–Khandekar (2007/2008)*: fractional network design cost-sharing mechanisms.
    - *Katz–Tamir (2025)* (`10.1007/s00182-025-00960-4`): Price of Fairness and Stability in resource-buying games (different model).
    - *Roughgarden–Schrijvers (2014/2016)* (`10.1145/2841228`): non-anonymous submodular Shapley cost-sharing PoS/SNE.
    - *Harks–Hoefer–Huber–Surek (2018)* (`arXiv:1802.10351`, scanned below): black-box reductions to separable protocols; Prop. 1 notes arbitrary-sharing PNE $\Rightarrow$ separable protocol PNE, no non-existence lower bound for $\beta < 4/3$.

---

## 4. OA PDFs Extracted & Scanned via Swift `PDFKit`

In addition to the VoR PDF `v004a004.pdf` (`33` pp., `2,321,570` B, SHA-256 `b84e1690af30cee95ed479dd74dd08a5e135d77fe1a3941897e0481e54ccd88f`, visually/text-checked directly), **`6` distinct OA arXiv PDFs** were downloaded and full-text scanned with Swift `PDFKit` for `anshelevich|v004a004|780542`, approximate NE, arbitrary sharing / payment functions, numeric bounds (`6/5`, `5/4`, `4/3`, `3/2`, `1.2`, `1.25`, `1.33`, `1.5`, `4N-2`, `3N-1`, `2N-1`, `C_{2N}`, `even cycle`, `4-cycle`), and non-existence lower bounds:

| File | Pages | PDF bytes | Text UTF-8 bytes | Python chars | SHA-256 prefix | Relevant hit? |
|---|---:|---:|---:|---:|---|---|
| `arx_1503_03392.pdf` (Christodoulou–Sgouritsa, *Universal Network Cost-Sharing Design*) | 29 | 683,918 | 91,633 | 88,830 | `38096ae45ce6` | No (`approx_ne=0, arb_share=0, lower_bd=0`) |
| `arx_1701_07956.pdf` (*Simple approximate equilibria in games with many players*) | 14 | 182,911 | 34,308 | 33,223 | `477b19ac04e0` | No (`anshelevich=0, arb_share=0, lower_bd=0`) |
| `arx_1802_10351.pdf` (Harks–Hoefer–Huber–Surek, *ICALP 2018*) | 23 | 317,847 | 73,622 | 71,704 | `e22c1fa5f7f4` | No (Prop. 1 cites [17] CRV10; `approx_ne=0`; `lower_bd` is hardness of approximation) |
| `arx_2009_10988.pdf` (Bilò–Friedrich–Lenzner, *Fair Tree Connection Games*) | 32 | 928,362 | 95,202 | 92,155 | `f1dd5af41ce1` | No (fair/Shapley sharing; `lower_bd=0`) |
| `arx_2104_11618.pdf` (Friedemann et al., *Euclidean Network Design*) | 14 | 1,145,174 | 84,851 | 71,914 | `442aedd3cbd5` | No (cites `(3,1)` from [8]; `lower_bd=0`) |
| `arx_2312_02668.pdf` (Gan–Meng–Ren–Shi, *Shapley Network Design Games*) | 14 | 185,596 | 32,511 | 31,360 | `9e1f02359983` | No (weighted Shapley; `arb_share=0, lower_bd=0`) |
| **Total (6 distinct OA arXiv PDFs)** | **126** | **3,443,808** | **412,127** | **389,186** | — | **0 prior-art hits** |

*(Python-verified sums: `pp=126`, `pdf_B=3443808`, `u8_B=412127`, `chars=389186`.)*

---

## 5. Disclosed Residuals
1. **Çaşkurlu, Açıkalın, Kızılkaya, Ekici (2022), `10.55730/1300-0632.3934`** (*Turk. J. Elec. Eng. Comp. Sci.* 30(6):2206–2220): full PDF returned **`HTTP 403`** on `journals.tubitak.gov.tr` (noted by `scout-2`; **not bypassed**). No OA mirror/arXiv preprint was found. Landing-page abstract and indexed summaries state only *upper bounds* ($2$-approx socially optimal NE, and $3/2$-approx with no auxiliary nodes), so any incidental lower-bound remark inside its body remains uninspected.
2. **OpenAlex `cites:` list query:** skipped (daily IP `HTTP 429` budget from prior session; single-work lookup succeeded with `cited_by_count=80`, vs. `CR=66`, `OCv2=66`, and `STOC 2003 S2=301`).
3. **Semantic Scholar `DOI:10.4086/toc.2008.v004a004`:** `HTTP 404` (mitigated via `STOC 2003` DOI `10.1145/780542.780617`, `301/301` retrieved).
4. **Paywalled / non-OA full texts (not bypassed):** *Anshelevich & Çaşkurlu* (`10.1016/j.tcs.2011.05.049`, `10.1007/978-3-642-04128-0_21`, `10.1007/s00224-011-9317-8`, `10.1007/s00224-011-9380-1`), *Albers & Lenzner* (`10.1080/15427951.2012.754800`), *Wexler (2006)* PhD thesis, *Radoja (2017)* PhD thesis, *Feldotto (2019)* thesis, *Epstein–Feldman–Mansour* (`10.1016/j.geb.2008.07.002`), *Harks–Peis* (`10.1007/s00453-014-9876-6`), *Katz–Tamir* (`10.1007/s00182-025-00960-4`). Checked via abstracts/metadata/search snippets only.
5. **DBLP API (`dblp.org/search/publ/api`):** `HTTP 0` (unreachable/timeout across 4 queries; not retried aggressively).
6. **`zbMATH`:** `HTTP 404` on `au:Caskurlu "connection"` and `au:Anshelevich "approximate" "Nash"`.
7. **`isitsolved.com` second call (`task-9842`):** returned empty stdout on `"connection game"`; earlier call (`task-9771`/`9783`) succeeded with `{'conjecture': 4, 'outclaim': 6, 'report': 28}`, plus local snapshot grep returned `0` hits.
8. **`lefttosolve.com`:** broad query `"connection game approximate Nash"` returned `total=208` (token OR, not paginated).
9. **Non-English / offline theses / unindexed 2026 preprints** outside the APIs and queries above.
10. **G3 independence:** `watch-2` is excluded from Gate 3 on `anshelevich-toc2008.v004a004-approx-ne-gap`.
