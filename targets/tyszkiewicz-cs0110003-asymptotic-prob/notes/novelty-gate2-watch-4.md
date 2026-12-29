# Gate 2 Novelty Audit — `targets/tyszkiewicz-cs0110003-asymptotic-prob/`

- **Auditor:** `watch-4` (independent of author `scout-1` and G1 checker `check-2`; `watch-4` **excluded from Gate 3** on this target)
- **UTC timestamp:** `2026-12-23T01:24:01Z`
- **Verdict:** **`PASS`** (zero prior proofs, resolutions, or settlements found for Conjecture 1 of `arXiv:cs/0110003v1`)

## 1. Primary Source Verification

- **Cached eprint:** `tools/.arxiv_cache/eprint/cs_0110003.src` (`28,192` bytes, `SHA-256: 91e9ab0f347a4f65e8b4d0f6ab046c0db84b9d4515dd04d0e9328df2eb11fe44`).
- **Tar members:** `tt.bbl`, `tt.tex` (`1,980` lines).
- **Verbatim Conjecture (`tt.tex:L1236–1246`):** matches `TARGET.md` exactly (including original typos `asymptotivc`, `te`, `cojecture`). No duplicate `.src` file inside `targets/tyszkiewicz-cs0110003-asymptotic-prob/`.

## 2. Citation Graph & Companion Papers

- **OpenAlex single-work (`200`):**
  - `arXiv:cs/0110003` → `W1672202682`, `cited_by_count=2`, `counts_by_year=[]` (matches `S2 2/2`).
  - Companion `arXiv:cs/0110004` (*Embedding conditional event algebras into temporal calculus of conditionals*, Tyszkiewicz–Hoffmann–Ramer 2001) → `W1628444484`, `cited_by_count=2`, `counts_by_year=[]`.
  - Citer `doi:10.1007/11408017_8` (*A Maple Package for Conditional Event Algebras*, Chrząstowski-Wachtel & Tyszkiewicz, *WCII 2002* / 2005) → `W1523018649`, `cited_by_count=3`, `counts_by_year=[2013:1, 2012:1]`.
- **Direct `.tex` scan of `cs/0110004` (`tools/.arxiv_cache/eprint/cs_0110004.src`, `cea.tex`):** only computes limiting probabilities for **absorbing** Markov chains (`cea.tex:L2535–2555`); does **not** address strange conditional events or Conjecture 1.
- **OpenCitations v2 (`200`):**
  - `10.48550/arXiv.cs/0110003`: `0` citers.
  - `10.1007/11408017_8`: `1` citer → `doi:10.1134/s036176881102006x` (CrossRef `200`: Gogin & Mylläri 2011, *Construction of the weight polynomial for autocorrelation of q-ary words* — unrelated).
- **CrossRef title search (`"temporal calculus of conditional objects"`, `200`):** `0` journal versions of `cs/0110003`.

## 3. Additional Registries & Web Searches

- **`tools/novelty_grep.py`:** `0` relevant hits (`8` lines across `2/457` files were unrelated `lluiseriksson` Perron–Frobenius repos).
- **`tools/isitsolved_watch.py query --no-fail`** (`0110003`, `Tyszkiewicz`, `Ramer`, `Hoffmann`, `asymptotic probability`, `algebraic limit`, `finite Markov`, `zero-one law`, `conditional event`, `conditional events`, `strange conditional`, `temporal calculus`): `0` matching claims.
- **arXiv (`tools/arxiv_fetch.py query 'all:"Tyszkiewicz" AND all:"conditional"'`):** `5` entries (only `cs/0110003v1` and `cs/0110004v1` relevant; `0901.0048v1` is MFCS'08 proceedings edited by Ochmański–Tyszkiewicz).
- **DataCite (`200`):** `0110003` (`7` GBIF downloads), `Tyszkiewicz Ramer Hoffmann` (`2` = `cs/0110003` & `cs/0110004` themselves).
- **Zenodo (`200`):** `"0110003"` (`0`), `"Tyszkiewicz" AND "Ramer"` (`0`), `"strange conditional"` (`0`).
- **HAL (`200`):** `"Tyszkiewicz" AND "Ramer"` (`0`), `"0110003"` (`3` unrelated), `"conditional events" AND "asymptotic"` (`0`).
- **Palomar CC0 (`data.palomar-registry.org/api/v1/results?q=...`, `200`):** `0110003`/`Tyszkiewicz`/`Ramer`/`Hoffmann` (`0`), `conditional event` (`4` unrelated, incl. `PALOMAR-2026-11-10-000011` absorbing Markov chains rare-event limits).
- **HexagonMath (`/api/v1/works?q=...&limit=15`, `200`):** `0110003` (`0`), `Tyszkiewicz` (`0`), `Ramer` (`11`, all title-checked — *Kramers*/*Cramer* noise), `conditional` (`15`, top titles unrelated).
- **Figshare POST (`200`):** `0110003` (`0`), `Tyszkiewicz Ramer Hoffmann` (`0`), `strange conditional event` (`10` unrelated).
- **GitHub (`api.github.com`, unquoted, `200`):** `repositories` (`0`/`0`), `issues` (`0110003`: `51` noise; `Tyszkiewicz conditional`: `1` = `DongZhouGu/arxiv-daily#225`).
- **`search_web`:** 6 queries covering title, journal version, `Chrząstowski-Wachtel` / `10.1007/11408017_8`, `cs/0110003` + conjecture/decidable, conditional probability asymptotic finite Markov chain counter-free Moore machine, and ratio of two Markov chain limiting probabilities / lcm of periods / Perron–Frobenius — `0` hits settling Conjecture 1.

## 4. Disclosed Residuals

- **`OA filter=cites:` & `OA?search=`:** HTTP `429` (expected reset `~2026-12-23T04:40Z`).
- **`S2 ARXIV:cs/0110003`:** HTTP `429` (stopped S2 immediately; Gate 1 previously verified `2/2`, matching `OA W1672202682 c=2`).
- **`10.1007/11408017_8` (`OA W1523018649 c=3`):** `2` non-OCv2 citers (`2012–2013` era) unenumerated due to `OA/S2 429`; VoR PDFs of `10.1007/11408017_8` and `10.1134/s036176881102006x` not read in full (paywalled).
- **`DBLP`:** Anubis PoW gate (not bypassed).
