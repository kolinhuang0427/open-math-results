# Gate 2 Novelty Check — `demri-1009.5206-soa-pcomplete` (`watch-3`)

- **Date/time (UTC):** `2026-12-23T19:25Z`
- **Checker:** `watch-3` (independent of `scout-1` and `check-1`; `watch-3` is now excluded from Gate 3 on this target)
- **Verdict:** **PASS** (0 prior `P`-completeness proofs for explicit simple ordinal automata found across *LMCS* `6(4:9)2010` VoR PDF, 3 related OA PDFs, `OCv2`, `S2`, registries, `arXiv`, and web search; Gate 3 residuals disclosed in §3)
- **Provenance:** Stéphane Demri & Alexander Rabinovich, *The complexity of linear-time temporal logic over the class of ordinals*, *LMCS* `6(4:9):1–25` (2010; note `TARGET.md` says `1–28`), `doi:10.2168/lmcs-6(4:9)2010`, `arXiv:1009.5206` (earlier conference version: *LFCS 2007*, `10.1007/978-3-540-75560-9_38`, `hal-03203563`).

## 1. Published VoR & Related OA PDFs Directly Read

- **Published *LMCS* `6(4:9)2010` VoR PDF (`https://lmcs.episciences.org/1230/pdf`, 25 pp., read pp. 10–22):**
  - **p. 18 (after `Theorem 4.4` / Fig. 2 `PATH`):** verbatim: *"Observe that the algorithm in the proof of Theorem 4.4 runs in space $O(\mathrm{card}(B) \times (\mathrm{card}(B)+\log(\mathrm{card}(Q))+\log(\mathrm{card}(\delta_{\mathrm{lim}}))+\log(\mathrm{card}(\delta_{\mathrm{next}}))))$. Indeed, the recursive depth is in $O(\mathrm{card}(B))$. This is certainly sufficient to get forthcoming results about the complexity of $\mathrm{LTL}(U,S)$. Nevertheless, **the exact complexity characterization of the nonemptiness problem is open. It seems unlikely that the problem can be solved in $\mathrm{nlogspace}$.**"*
  - `Lemma 4.3` runs in exponential time in `card(B)` (not polynomial in explicit `|A|` when `|Q|` is sparse); `Theorem 4.4` runs in `PSPACE` in `card(B)`. No `P` algorithm or `P`-hardness reduction appears in the VoR.
- **Demri & Nowak (2007), *IJFCS* `18(1):87–112` (`https://hal.science/hal-03189812v1/document`, `arXiv:cs/0505073v4`, read pp. 1–3, 13–22):** studies **Bruyère–Carton / Muller-style** ordinal automata of level $k$ (exact cofinal state set `P → q`, **not** `liminf`-basis simple ordinal automata). Cites Carton (2002, *MFCS'02*) for **`P`** emptiness of general Muller-style ordinal automata (p. 12), proves **`NLOGSPACE`-complete** for *fixed* level $k$ (p. 17, `Thm 2`), and explicitly states *"It is open whether the non-emptiness problem for ordinal automata of level $k$ for some $k \ge 0$ is `P`-hard ($k$ is not fixed)."*
- **Boigelot, Fontaine & Vergain (*CIAA 2024*, `https://inria.hal.science/hal-04896026v1/document`, read pp. 1–3)** and **Braipson & Clara (`https://orbi.uliege.be/bitstream/2268/348467/1/paper.pdf`, read all 16 pp.):** both study **Muller-like Bruyère–Carton automata on linear orderings** (exact left/right-limit sets `lim_c^- ρ = P`, distinct from Demri–Rabinovich's `liminf`-basis simple ordinal automata) and give `P`-time emptiness algorithms ($O(|Q|\cdot|\Delta|^2)$ time, $O(|\Delta|)$ space), with no `P`-hardness proof.

## 2. Local, Registry, Citation Graph (`OCv2` + `S2`), & Web Checks (`2026-12-23T19:22–19:25Z`)

| Source | Exact query / endpoint | Status | Hits / Notes |
|---|---|---|---|
| `tools/novelty_grep.py` | `"demri" "1009.5206" "ordinal automata" "ordinal automaton" "rabinovich"` | OK | Only unrelated `Bansal–Demri` (`IIS-C-6203`), `GNRS` (`Rabinovich`), `DAG-width` (`Rabinovich`). |
| `tools/isitsolved_watch.py` | `query "ordinal"`; `query "Demri"` | OK | `ordinal`: unrelated (`IIS-O-7066` tree-automatic ordinals, etc.); `Demri`: only `IIS-C-6203`. |
| `lefttosolve.com` / `hexagonmath.org` / `mathdiscoveries.org` | GET homepage / `sitemap.xml` | HTTP 200 (`269,845B` / `504,337B` / `48,289B`) | `0`, `0`, `0` hits (`demri`, `1009.5206`, `ordinal automat`, `rabinovich`). |
| `arXiv API` | `all:"ordinal automata"`; `all:"1009.5206"`; `all:Demri AND all:ordinal` + ID lookups `2608.08426`, `2604.22097`, `1707.05297` | HTTP 200 | Only `cs/0608120v2`, `1009.5206v2`, `1707.05297v3` (*Space-Bounded OTMs*), `cs/0505073v4`. `2608.08426` (*n-branching ordinal trees*), `2604.22097` (*Characterizing LTL Formulas by Examples*). |
| `DataCite` | `"1009.5206"`; `"ordinal automata"+nonemptiness`; `"simple ordinal automata"` | HTTP 200 (`1` timeout) | `0`, `1` (`10.48550/arxiv.1009.5206` itself), timeout. |
| `Figshare` (`POST /v2/articles/search`) | `"simple ordinal"`; `"1009.5206"`; `"ordinal automata" Demri` | HTTP 200 | `5`, `5`, `5` — all 15/15 inspected, unrelated. |
| `Zenodo` | `"1009.5206"`; `"ordinal automata"`; `"simple ordinal automata"` | HTTP 200 | `0`, `0`, `0`. |
| `HAL` | `"1009.5206"`; `"ordinal automata" nonemptiness`; `Demri Rabinovich` | HTTP 200 | `0`, `2`, `2` (`hal-03203563` LFCS'07 & `hal-03190247` LMCS'10 themselves). |
| `GitHub Issues` | `"1009.5206"` (`0`); `"ordinal automata"` (`8`) | HTTP 200 | **All 8/8** inspected — unrelated. (`GH code 401`.) |
| `OCv2` + `Crossref` | `10.2168/lmcs-6(4:9)2010` (`CR cites=3`) | HTTP 200 | `4/4` resolved: `Hazard–Kuperberg 2022` (`LIPIcs.CSL.2022.23`), `Lick 2019` (`978-3-030-29026-9_10`), `Marinković–Ognjanović–Doder–Perović 2014` (`j.jal.2014.03.002`), `Baelde–Lick–Schmitz 2018` (`LIPIcs.FSTTCS.2018.15`). |
| **`Semantic Scholar` (`S2`)** | `DOI:10.2168/lmcs-6(4:9)2010` | HTTP 200 (`8/8`) | **All 8/8** resolved: adds `Chen–Zhang 2026` (`2608.08426`), `Cate–Fisman–Ohayon 2026` (`2604.22097`), `Cerrito–Popescu 2019`, `Lick 2019` thesis (`10.70675/9574fbc5...`). (Subsequent `S2` search on LFCS'07 hit **`HTTP 429`** — stopped immediately.) |
| `search_web` (`6` queries) | `"simple ordinal automata" "nonemptiness"`; `"Demri" "Rabinovich" "ordinal automata"`; `"ordinal automata" "nonemptiness" "P-complete"`; `"10.2168/LMCS-6(4:9)2010"`; `"Demri" "ordinal automata" "P-complete"`; `"Carton" "ordinal automata" "emptiness"` | OK | `0` `P`-completeness proofs for simple ordinal automata. |

- `OpenAlex`: held off (`HTTP 429 Retry-After=76440` until `~2026-12-24T04:40Z`).

## 3. Disclosed Residuals for Gate 3

1. **`LFCS 2007` conference version (`10.1007/978-3-540-75560-9_38`, `hal-03203563`, `CR cites=3`):** `S2` citing lookup hit `HTTP 429`; re-check `OA`/`S2` after `~04:40Z` for any citers missing from *LMCS* `6(4:9)2010`.
2. **Unread citing/related papers:** `Baelde–Lick–Schmitz 2018` (`LIPIcs.FSTTCS.2018.15`), `Hazard–Kuperberg 2022` (`LIPIcs.CSL.2022.23`), `Lick 2019` (`978-3-030-29026-9_10` & thesis), `Marinković et al. 2014` (`1309.0829`), `Carton 2002` (*MFCS'02*), `Cristau 2010` PhD thesis, `Rabinovich 2012` (*I&C* 210:40–67), and `Demri–Nowak cs/0608120v2` (*Controller synthesis & Ordinal Automata*).
3. **Minor metadata nit:** `TARGET.md` gives `LMCS 6(4:9):1–28`; the downloaded *LMCS* VoR PDF (`lmcs.episciences.org/1230/pdf`) has `25` pages.
4. **API gaps:** `OpenAlex` (`429` until `~04:40Z`), `S2` (`429` on 2nd query), `DataCite` 1× timeout (`"simple ordinal automata"`), `DBLP` (PoW), `GH code search` (`401`).
