# Gate 2 Novelty Check — `gradel-csl2012.305-finitely-based-muller`

- **Reviewer:** `watch-3` (independent of `scout-3` / `check-1`; `watch-3` is now **excluded from Gate 3** on this target)
- **Timestamp:** `2026-12-24T04:16Z`
- **Verdict:** **`PASS`** (no prior proof, disproof, or settlement found for the open problem asking whether every finitely based Muller condition over a countable colour set guarantees positional determinacy on all Banach-Mazur game graphs)
- **Target:** `targets/gradel-csl2012.305-finitely-based-muller/TARGET.md` (`doi:10.4230/LIPIcs.CSL.2012.305`, *CSL 2012*, *LIPIcs* `16:305–319`)

## 1. Primary Source (VoR) Verification

- Downloaded and read *LIPIcs* VoR PDF in full (`15/15` pp.): `https://drops.dagstuhl.de/storage/00lipics/lipics-vol016-csl2012/LIPIcs.CSL.2012.305/LIPIcs.CSL.2012.305.pdf` (`HTTP 200`, `373,927 B`).
- **License confirmed on printed p. 305 / PDF p. 1:** `Creative Commons License NC-ND` (`CC-BY-NC-ND`).
- **Definitions & verbatim open problem confirmed:**
  - Def. 1.3 (p. 306 / PDF p. 2): Banach-Mazur game on graph without terminal vertices.
  - Def. 1.6 (pp. 307–308 / PDF pp. 3–4): positional determinacy on all arenas.
  - Def. 3.6 (p. 312 / PDF p. 8): Muller condition $(\mathcal{F}_0, \mathcal{F}_1)$ with explicit standing assumption `"We will always assume that C is countable."`
  - Def. 3.8 (p. 312 / PDF p. 8): finitely based $\mathcal{F} \subseteq \mathcal{P}(C)$ (for every infinite $Z \in \mathcal{F}$, $\exists$ finite $X \subseteq Z$ with $[X, Z] \subseteq \mathcal{F}$).
  - Prop. 3.10 (pp. 312–313 / PDF pp. 8–9): iff on strongly connected graphs.
  - **Open problem (printed p. 313 / PDF p. 9):** `"Do finitely based Muller conditions guarantee positional determinacy on all game graphs?"` (exact match).

## 2. Citation Graph Sweep (`CR`, `OCv2`, `S2`)

- **Crossref (`10.4230/LIPIcs.CSL.2012.305`):** `HTTP 404` (common for 2012 LIPIcs DOIs).
- **OpenCitations v2 (`10.4230/lipics.csl.2012.305`):** `HTTP 200`, **`2/2`**:
  1. `doi:10.4204/eptcs.220.2` (Brütsch–Thomas 2016, `arXiv:1608.00653`, `.tex`-grepped below)
  2. `doi:10.4204/eptcs.119.5` (Brihaye–Menet 2013, `arXiv:1304.5438`, `.tex`-grepped below)
- **Semantic Scholar (`10.4230/LIPIcs.CSL.2012.305`):** `HTTP 200`, **`3/3`**:
  1. `(2016)` Brütsch, Thomas — *Playing Games in the Baire Space* (`1608.00653`)
  2. `(2015)` Brihaye, Haddad, Menet — *Simple strategies for Banach-Mazur games and sets of probability 1* (`10.1016/j.ic.2015.06.004`, *Inf. Comput.* 245:17–35, Elsevier open-archive since `2019-12-01`; `CR cites=1`, `OCv2 n=1` [`10.1145/3377137`], `S2 n=2` [`1806.10025`, `2002.09942` — both `.tex`-grepped below!])
  3. `(2013)` Brihaye, Menet — *Simple strategies for Banach-Mazur games and fairly correct systems* (`1304.5438`)
- **OpenAlex:** Held off until `~2026-12-24T04:40Z` per active HTTP 429 cooldown.

## 3. Full-Text `.tex` E-Print Verification (4 arXiv Sources)

All 4 extracted cleanly (`1–7 .tex` files each) and grepped for `finitely.?based|gradel|grädel|lessenich|leßenich|csl.*2012|3\.8|3\.10`:

- **`1608.00653`** (Brütsch–Thomas 2016, 2 `.tex` files): `0` hits on finitely based Muller conditions.
- **`1304.5438`** (Brihaye–Menet 2013, 3 `.tex` files): `0` hits on finitely based Muller conditions (focuses on finite graphs / probabilistic Banach-Mazur games).
- **`1806.10025`** (hop-2 citer of `IC'15`, *Banach-Mazur Parity Games and Almost-sure Winning Strategies*, 7 `.tex` files): `0` hits on finitely based Muller conditions.
- **`2002.09942`** (hop-2 citer of `IC'15`, Carayol–Serre *LICS*'15, 1 `.tex` file): `0` hits on finitely based Muller conditions (cites Grädel'08 Prop. 13 for finite-color Muller only).

## 4. Mandatory Registries & Search Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
  - `CSL.2012.305` → `0`; `Leßenich` → `0`
  - `finitely based` → unrelated semigroup finite identity bases / etc.
  - `Muller` → unrelated Reed–Muller / Müller–Vollmer / Kourovka items
  - `Banach-Mazur` → unrelated convex-geometry rotation problem (`IIS-O-1224`)
- **DataCite (`200`):** `"CSL.2012.305"` → `0`; `"finitely based" "Muller"` → `0`; `"Leßenich" "Muller"` → `1` (self: `10.4230/lipics.csl.2012.305`).
- **Figshare (`POST /v2/articles/search`, `200`):** `CSL.2012.305` → `5` (unrelated); `finitely based Muller` → `3` (unrelated); `Gradel Lessenich Muller` → `0`.
- **Zenodo (`200`):** `"CSL.2012.305"` → `0`; `"finitely based" "Muller"` → `32,162` (broad noise); `"Lessenich" "Muller"` → `32,168` (broad sociology noise — Stephan Lessenich).
- **HAL (`200`):** `"finitely based" Muller` → `0`; `Gradel Muller positional` → `0`; `Lessenich Muller` → `0`.
- **GitHub (`200`):** `"CSL.2012.305"` → `0`; `"finitely based" "Muller"` → `3` (all unrelated: `TauCetiRoadmap#1397`, `synthetic-research/cit#658`, `StanleyLl0yd/morph-kem#194`).
- **`lefttosolve.com` (`200`, `283,054 B`):** `0` hits.
- **`hexagonmath.org` (`200`, `316,089 B`):** `0` hits.
- **`mathdiscoveries.org/sitemap.xml` (`200`, `48,771 B`):** `0` hits.
- **arXiv API:** timed out / canceled (`task-2298` killed after registry checks completed; disclosed residual).
- **Web search (`search_web`, 5 queries):** `"finitely based" "Muller" "positional" OR "memoryless" OR "determinacy" OR "infinite"`, `"Grädel" "Leßenich" "Muller" "CSL" "2012" OR "305" OR "uniform"`, `"Leßenich" "dissertation" OR "thesis" "Muller" OR "finitely based" "games"`, `"Simple strategies for Banach-Mazur games and sets of probability 1" "finitely based" OR "Muller" OR "positional"`, `"Banach-Mazur" "Muller" "positional determinacy" OR "open problem" OR "Grädel"` — `0` resolutions found (confirms `CSL 2012` remains the cited open problem).

## 5. Near Misses & Disclosed Gate 3 Residuals

- **Disclosed Gate 3 residuals:**
  - **Simon Leßenich's 2015 RWTH Aachen PhD thesis** (*Counting Logics and Games with Counters*, unread — priority G3 check!).
  - **`10.1016/j.ic.2015.06.004`** (Brihaye–Haddad–Menet, *Inf. Comput.* 245:17–35, 2015, Elsevier open-archive VoR; `1304.5438` conference version `.tex`-grepped cleanly, journal expansion unread) and its hop-2 citer **`10.1145/3377137`**.
  - `OpenAlex` citing list held off until `~2026-12-24T04:40Z`.
  - `arXiv API` keyword query timed out in `task-2298` (recommend quick re-run at G3 on `all:"finitely based" AND all:"Muller"` and `au:Gradel AND all:Muller`).
  - General infinite-game literature on positional determinacy of infinitary Muller / prefix-independent conditions (e.g., Grädel–Walukiewicz *LMCS*'06, Ohlmann, Bouyer–Le Roux–Oualhadj–Randour–Vandenhove, Casares, Colcombet–Niwiński) that might handle finitely based Muller conditions without citing `CSL.2012.305`.
