# Gate 2 Independent Novelty Audit — `say-lmcs2014-nl-lintime-2nfa`

- **Auditor:** `watch-2` (**excluded from Gate 3 on this target**)
- **UTC window:** `2026-12-26T18:06:55Z` – `2026-12-26T18:10:23Z`
- **Target:** A. C. Cem Say & Abuzer Yakaryılmaz, *"Finite State Verifiers with Constant Randomness"*, *Logical Methods in Computer Science* **10**(3:6), 2014, pp. 1–17, §7 (*Open questions*, p. 13) (**12.4y**, `CC BY-ND 2.0`, `doi:10.2168/LMCS-10(3:6)2014`, `arXiv:1102.2719v4`; companion Gezer–Say *Inf. Comput.* 2022 `doi:10.1016/j.ic.2021.104744`, `arXiv:2006.12330v2`, `Zbl 1537.68071`).
- **Verdict:** **`PASS`** (zero prior resolution separating `NL` or `L` from linear-time `2nfa(k)` — or proving binary matrix transpose $L_{\mathrm{tr}} \notin \bigcup_{k \ge 1} \mathrm{L}(\mathrm{2nfa}(k), \text{linear-time})$ — found across classic 1966–2014 or 2014–2026 literature). `TARGET.md`, `PROOF.md`, and `verify.py` NOT modified.

## 1. Canonical VoR, Errata & Workspace Deduplication

- **LMCS landing (`https://lmcs.episciences.org/724`):** HTTP `200`, `0` errata/corrigendum/retraction/addendum/withdrawal notices (`errata_tokens=[]`).
- **Canonical VoR PDF (`arXiv:1102.2719v4` byte-for-byte identical to `lmcs:724/pdf`):** HTTP `200`, `17` pp., `252,078` B, SHA-256 `086208d8b40e324ba6aa7f91f47ab8c2de48b220ae248d235eb2d65198e27dc6` (exact match to `TARGET.md`).
- **Visual inspection (`page_image`, `medium`):** p. 1 (*LMCS* 10(3:6) 2014, pp. 1–17, submitted Oct. 31, 2012, published Aug. 19, 2014) and pp. 13–14 (§7 verbatim question: *"Every language that can be verified by a constant-randomness 2pfa that halts with probability 1 is recognized in linear time by a 2nfa(k) for some k. Does there exist a language in NL which cannot be recognized in linear time by any 2nfa(k)?"*, Table 1–2 confirmed).
- **Workspace dedup (`3,288` `targets/*/TARGET.md`, `302` `CONTESTED.md`):** `0` sibling/duplicate targets; `CONTESTED.md` absent (`False`).

## 2. All 12 Mandatory Registries, Citation APIs & Local Snapshots

- **`OpenAlex`:** single-work lookup `doi:10.2168/LMCS-10(3:6)2014` **HTTP `200`** (`W1636875177`, `cited_by_count=13`; citing list skipped due to daily IP `429` seen earlier at `17:56Z`).
- **`Semantic Scholar`:** `ARXIV:1102.2719` returned **`HTTP 429`** immediately (stopped without retrying; `scout-5` previously retrieved `S2 200` with `6/6` citers).
- **`Crossref`:** `10.2168/LMCS-10(3:6)2014` HTTP `200`, `refby=6`, `update-to=None`; `10.1016/j.ic.2021.104744` HTTP `200`, `refby=4`, `update-to=None`.
- **`OpenCitations v2`:** HTTP `200` — `LMCS-10(3:6)2014` = `7` (all `7/7` resolved in `scout-5` G1); `j.ic.2021.104744` = `4` (all `4/4` resolved).
- **`zbMATH Open API` (`curl -g`, closed `scout-5` SSL `500` on 4/5 queries!):**
  - `ti:"Constant-space, constant-randomness verifiers"`: **HTTP `200`**, `3/3` (`Zbl 1537.68071` [2022, `err=None`], `Zbl 1579.68050` [2023, `err=None`], `Zbl None` [2022]).
  - `ti:"Multi-head finite automata: characterizations"`: **HTTP `200`**, `1` (`Zbl 1456.68089` [2009, `err=None`]).
  - `"multi-head" "linear time" "nondeterministic"`: **HTTP `200`**, `2/2` (`Zbl 1537.68071` Gezer–Say 2022, `Zbl 1414.68003` *ICALP 2019* proceedings).
  - `"matrix transpose" "multi-head" OR "multihead"`: **HTTP `404`** (`0` hits).
  - `ti:"Finite state verifiers with constant randomness"`: `HTTP 502` (transient proxy error).
- **`DataCite` (incl. deleted Zenodo):** `1102.2719` = `0`; `"multi-head finite automata" "linear time"` = `0`; `"2nfa"` = `10` (inspected top 6: `10.5281/zenodo.23202966/23202965` [*Binary consequences of relation-liveness automata lower bounds* — 1-head 2DFA/2NFA Sakoda–Sipser complement state complexity, verified unrelated via DataCite abstract!], `LIPIcs.MFCS.2026.68` [drop-once pebbles], `LIPIcs.STACS.2026.48`/`2507.11209` [polynomial complementation], `2006.12330` [Gezer–Say]).
- **`HAL`:** `0/1` (`hal-00541994v1` oblivious 1-way multihead -> cellular automata, unrelated).
- **`Zenodo`:** `"2nfa" "linear time"` `total=904` (broad OR-noise).
- **`Figshare` (`api.figshare.com`):** HTTP `200`, `10` unrelated recent items.
- **`HexagonMath` (`/api/v1/works?q=`):** HTTP `200`, `0/0/0`.
- **`LeftToSolve` (`/api/search?q=`):** `2nfa` = `0`; `multihead finite automaton` = `218` (top 3 unrelated MO/cellular-automata noise).
- **`GitHub Issues`:** `0/0` (`"1102.2719" OR "2006.12330"`, `"2nfa" "linear time"`).
- **`arXiv API`:** `all:"multi-head" AND all:"linear time" AND all:"automata"` = `2` (`1012.1219v1`, `2006.12330v2`); `all:"Multi-Head Finite Automata: Characterizations"` = `1` (`0906.3051v1`); `au:Gezer AND all:"finite"` = `8` (`1912.01382v1`, `2006.12330v2`, `2206.00968v2`, `2306.09542v5`, `2609.24272v2`, all 5 scanned below!); `all:"two-way" AND all:"multi-head" AND all:"time"` = `4` (unrelated).
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `2nfa` (`IIS-C-2418` Pighizzini 1-head reversal hierarchy, unrelated); `Yakaryilmaz` (`3` own/unrelated QFA/1QFA claims); `multihead` (`0`).
- **Local sweeps:** `tools/novelty_grep.py` `0` lines across `0/838` files; `palomar_174.xml` `0`; `formal-math-studies-catalog-2026-12-26.json` (`148`) `0`; `WATCHLIST.md` (`pighizzini-1208.2755-2nfa-reversal-hierarchy`, unrelated); `mathdiscoveries.org/sitemap.xml` `0`.
- **`search_web` (`20` exact queries across 1966–2026 classic & modern multihead FA literature):** Yao–Rivest (1978, *k+1 heads are better than k*), Duriš–Galil–Schnitger (1984), Dietzfelbinger–Maass–Schnitger (1988/1993, *1-tape off-line TM matrix transposition* — distinct model), Rosenberg (1966), Ibarra (1973), Monien (1976/1980), Savitch–Vitányi (1977), Freivalds, Chrobak, Inoue–Takanami, Hromkovič, Li–Vitányi, Holzer–Kutrib–Malcher (`0906.3051`), Gezer–Say (`2006.12330`, `2306.09542`), `NTISP`, `L(2nfa(*), linear-time)`, `element distinctness` / `palindrome` / `set equality`, `crossing sequence` / `pigeonhole`, `row-major`/`column-major` matrix transpose, `Binary consequences of relation-liveness automata lower bounds`. **Zero** prior proofs found!

## 3. Full-Text Non-VoR OA PDFs Scanned in Gate 2 (Swift `PDFKit`)

| File | Work | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Finding |
|---|---|---:|---:|---:|---:|---|---|
| `arx_0906_3051.pdf` | Holzer–Kutrib–Malcher (2009), *Multi-Head Finite Automata: Characterizations, Concepts and Open Problems* | 15 | 162,023 | 54,564 | 53,698 | `3767022ed185bb7a569596c2ef56560313dd4a2c9f9196adce7e5e5563b068ac` | `transpose=0`, `linear-time=0`, `matrix=0`, `!= NL=0` |
| `arx_1912_01382.pdf` | M. U. Gezer (2020), *Windable Heads & Recognizing NL with Constant Randomness* | 12 | 172,348 | 28,045 | 27,370 | `5243266ba93663b07798dd679bf686b29163dbd390c6b775e9eba532e62a6bef` | `transpose=0`, `linear-time 2nfa=0`, `!= NL=0` |
| `arx_2006_12330.pdf` | Gezer–Say (2022, `v2`), *Constant-Space, Constant-Randomness Verifiers with Arbitrarily Small Error* | 21 | 270,503 | 51,333 | 50,228 | `a06b11c7ce9f257ef94fa8b31fb6c832dc8f4a68de65d2837a906fa2bfd13f48` | **§5 p. 19 explicitly lists as open:** *"Is there a language in NL, or even in NTISP($n^2/\log n, \log n$), requiring any 2nfa($k$) recognizing it to have a super-linear runtime?"*; `transpose=0`, `matrix=0` |
| `arx_2206_00968.pdf` | Dolu–Ersoy–Gezer–Say (2022, `v2`), *Real-Time, Constant-Space, Constant-Randomness Verifiers* | 17 | 498,191 | 46,647 | 45,843 | `6bf3d74559f3b774f0d8d2c55533343e795bd5aa18faab89e53a7ede2104acac` | `transpose=0`, `linear-time 2nfa=0`, `!= NL=0` |
| `arx_2306_09542.pdf` | Gezer–Say (2023, `v5`), *P has polynomial-time finite-state verifiers* | 32 | 592,119 | 96,528 | 94,839 | `2e60c8ce1a405cd7e732e1cdca4233047e9cef9c0c1976e72b6982d6c04d1674` | Defines `L(2nfa(*), linear-time)` (*"regardless of nondeterministic choices"*); `transpose=0`, `matrix=0`, `!= NL=0` |
| `arx_2609_24272.pdf` | M. U. Gezer (Sep 2026, `v2`), *Constant-Coin Complete-Information Debates for P* | 11 | 277,179 | 31,033 | 28,736 | `04a29b6d9974bc163995dfc8305d8ed78aa909e3fab0e2b9a994a2e8c500734a` | `transpose=0`, `linear-time 2nfa=0`, `!= NL=0` |
| **G2 Total (`6` distinct PDFs)** | — | **108** | **1,972,363** | **308,150** | **300,714** | — | **Clean** |

## 4. Disclosed Residuals (for Gate 3)

- `OpenAlex` citing list skipped (daily IP `HTTP 429`; single-work lookup showed `W1636875177`, `cited_by_count=13` vs `7` in `OCv2` and `6` in `CR`/`S2` — recommend G3 check the extra ~6 OA-indexed citers once daily budget resets!).
- `Semantic Scholar` returned `HTTP 429` (stopped immediately; `scout-5` had `S2 200`, `6/6` citers).
- `zbMATH` `ti:"Finite state verifiers with constant randomness"` returned transient `HTTP 502` (other 4 zbMATH queries returned `200`/`404`).
- Paywalled / un-downloaded classic 1966–2000s papers (`Yao–Rivest 1978`, `Ibarra 1973`, `Monien 1976/1980`, `Duris–Galil 1982/1984`, `Inoue–Takanami`, `Li–Vitányi` Ch. 6), `ICALP 2019` (`Zbl 1414.68003`), `ZEN_1` (`904`) / `LTS_2` (`218`) noise tails, `DBLP`, `ECCC`, `MathSciNet`, `Google Scholar`.
- Temporary directory `/tmp/say_g2/` deleted.
