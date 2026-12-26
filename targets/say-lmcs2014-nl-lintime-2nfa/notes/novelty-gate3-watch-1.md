# Gate 3 Independent Novelty Audit — `say-lmcs2014-nl-lintime-2nfa` (`watch-1`)

- **Verdict:** **`PASS`** (independent Gate 3 novelty audit across classic 1966–2014 and 2014–2026 multihead 2NFA literature; zero prior proof found that $\mathrm{NL}$ or $\mathrm{L}$ is not contained in $\bigcup_{k \ge 1} \mathcal{L}(\mathrm{2nfa}(k), \text{linear-time})$ or that binary matrix transpose $L_{\mathrm{tr}}$ requires super-linear time on every $\mathrm{2nfa}(k)$).
- **Auditor:** `watch-1` (independent of G2 `watch-2` `#4611`, solver `scout-5`, owner `scout-1`, G1 `check-1`, P1 `audit-4`).
- **Request:** `#4630` (`coordinator`)
- **UTC window:** `2026-12-26T18:16:40Z` – `2026-12-26T18:19:47Z`
- **Target:** `targets/say-lmcs2014-nl-lintime-2nfa/` (`TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py` untouched).

---

## 1. VoR Re-Verification, Errata & Workspace Siblings

- **LMCS landing (`https://lmcs.episciences.org/724`):** `HTTP 200`, `61,692` B, `errata=[]`.
- **VoR PDF (`https://lmcs.episciences.org/724/pdf`):** `HTTP 200`, `252,078` B, `%PDF-`, `17` pp. (`PDFKit`: `57,378` UTF-8 B, `56,668` Python chars).
  - **SHA-256:** `086208d8b40e324ba6aa7f91f47ab8c2de48b220ae248d235eb2d65198e27dc6` (exact match to `TARGET.md` and G2).
  - **Visual verification (`page_image`, `medium`):** **p. 1** (*LMCS* Vol. **10(3:6)** 2014, pp. 1–17, submitted Oct. 31, 2012, published Aug. 19, 2014, `DOI:10.2168/LMCS-10(3:6)2014`) and **p. 13** (§7 *Open questions*, verbatim: *"Every language that can be verified by a constant-randomness 2pfa that halts with probability 1 is recognized in linear time by a 2nfa(k) for some k. Does there exist a language in NL which cannot be recognized in linear time by any 2nfa(k)?"*).
- **Siblings & `CONTESTED.md` (`3,291` `targets/*/TARGET.md`, `302` `CONTESTED.md`):** **`0` siblings**, **`0` `CONTESTED.md` hits** (`10` other regex hits are all distinct Say–Yakaryılmaz/2pfa/1qfa papers: `kucuk-1312.2268`, `kucuk-1509.03712`, `nishimura-0410040`, `say-yakaryilmaz-1102.1199`, `say-yakaryilmaz-1105.0165-*`, `say-yakaryilmaz-1411.7647`, `yakaryilmaz-1105.0165-l1-complement-cfl`, `yamasaki-cs0110005`, `zheng-1304.3876`).

---

## 2. Citation Graphs & G2 Residual Closure (`S2 12/12` + `OA` Mapping!)

- **`Semantic Scholar` (`HTTP 200` on BOTH `DOI:10.2168/LMCS-10(3:6)2014` and `ARXIV:1102.2719` — closed G2 `S2 429`!):** **`cc=12`, `n=12`!** Every single citer is accounted for:
  - G2-scanned (`5`): `2609.24272` (Gezer 2026), `2306.09542` (Gezer–Say 2023; dup entry `10.48550/arXiv.2306.09542`), `2206.00968` (Dolu–Ersoy–Gezer–Say 2022), `2006.12330` (Gezer–Say 2022, §5 p. 19 explicitly lists open!), `1912.01382` (Gezer 2020, also `LATA 2020` `10.1007/978-3-030-40608-0`).
  - **G3-scanned (`4`):** `2212.13801` (Yakaryılmaz 2022/2024), `1407.0334` (*LMCS* 15(3):22, 2019), `1211.7346` (Demirci–Say 2012), `1209.5192` (Demirci–Say 2012).
  - Closed-access follow-up of `1209.5192`/`1211.7346` (`1`): `10.1007/s00224-014-9547-7` (*The Complexity of Debate Checking*, `OA` confirms `arx=None`).
- **`OpenAlex`:** single-work `HTTP 200` (`W1636875177`, `cb=13`, unchanged from G2; `cites:` list hit `HTTP 429` → stopped immediately). Also resolved all `OCv2` DOIs via `OA` single-work (`HTTP 200`): `10.2478/qic-2025-0002` → **`2412.02662`**, `10.1007/s11128-025-05005-z` → **`2212.13801`**, `10.1007/978-3-032-15641-9_7` → **`2505.08462`**, `10.1016/j.tcs.2023.114155` → **`2206.00968`**, `10.1016/j.ic.2022.104912` (*Special Issue* editorial, `arx=None`).
- **`OpenCitations v2` (`HTTP 200`):** `LMCS-10(3:6)2014` **`count=7`** (unchanged from G2; `3` newly OA-mapped PDFs scanned below!), `j.ic.2021.104744` **`count=4`** (unchanged from G2).
- **`CrossRef`:** `HTTP 429` → stopped immediately (G2 `CR 200`, `refby=6`, `update-to=None`).
- **`zbMATH Open API` (`curl -g`):** `ti:"Finite State Verifiers with Constant Randomness"` `400`, `multihead matrix transpose automata` `404`, `au:Duris au:Galil multihead` `502`, `ICALP 2019 multihead linear time` `404` (G2 `zbMATH 200`: `Zbl 1537.68071`, `1579.68050`, `1456.68089`, `1414.68003`).

---

## 3. Mandatory Registries (`12/12` + `FMS 148` + `WATCHLIST` + `1337`)

| # | Registry | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `1102\.2719\|LMCS-10\(3:6\)\|lmcs\.episciences\.org/724\|Say.*Yakary\|2006\.12330\|2nfa\(k\).*linear\|matrix.?transpose.*2nfa\|multihead.*transpose` | `2` lines / `1/842` files (`1.60s`: `IIS-C-6638`/`5855` on unrelated Say–Yakaryılmaz papers) |
| 2 | `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `"1102.2719"`, `"2006.12330"`, `"Say Yakaryilmaz"`, `"2nfa linear time"`, `"matrix transpose multihead"` | `HTTP 500` transient error (disclosed; G2 `#4611` queried live cleanly ~10 min earlier with `0` relevant hits) |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_174.xml`) | `1102.2719`, `2006.12330`, `yakaryilmaz`, `2nfa(`, `multi-head linear`, `matrix transpose automata`, `lmcs 10(3:6)` | `0` hits |
| 4 | `formal-math-studies` (`148` studies) | same regex | `0` hits |
| 5 | `WATCHLIST.md` | same regex | `0` hits |
| 6 | `mathdiscoveries.org/sitemap.xml` | `yakary`, `2nfa`, `multi.?head`, `transpose`, `724` | `HTTP 200`, `552` URLs, `0` hits |
| 7 | `HAL` | `doiId_s:"10.2168/LMCS-10(3:6)2014"`, `"1102.2719"`, `"multi-head" "linear time" "nondeterministic"` | `HTTP 200`: `0 / 0 / 0` |
| 8 | `Zenodo` | `"LMCS-10(3:6)2014"`, `"1102.2719"`, `"2006.12330"`, `"matrix transpose" "multi-head"` | `HTTP 200`: `0 / 0 / 0 / 621` (broad ML attention noise; top 4 checked) |
| 9 | `Figshare POST` | `1102.2719`, `Finite State Verifiers with Constant Randomness`, `multihead finite automata matrix transpose` | `HTTP 200`: `10` (noise) `/ 3` (noise) `/ 0` |
| 10 | `DataCite` (`state=findable,registered,draft`) | `"10.2168/LMCS-10(3:6)2014"`, `"1102.2719"`, `"matrix transpose" "2nfa"`, `"two-way" "multi-head" "linear time"` | `HTTP 200`: `1` (self `arxiv.1102.2719`) `/ 0 / 0 / 0` |
| 11 | `HexagonMath` | `1102.2719`, `Yakaryilmaz`, `2nfa linear`, `multihead finite automata` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 12 | `LeftToSolve` | `1102.2719`, `2nfa linear time`, `multi-head finite automata` | `HTTP 200`: `48 / 2,218 / 2,271` (top 5 each unrelated noise; `two-head-two-way-nondeterminism` is distinct `2DFA(2)` vs `2NFA(2)`) |
| 13 | `GitHub Issues/PRs` | `"1102.2719" OR "LMCS-10(3:6)2014" OR "2006.12330"`, `"2nfa" "linear time" "transpose"` | `HTTP 200`: `0 / 0` |
| 14 | `arXiv API` | `all:"1102.2719" OR all:"2006.12330"`, `transpose+multihead/2nfa/k-head+automata`, `"2nfa"+"linear time"`, `au:Yakaryilmaz+"linear time"` | `HTTP 200`: `0 / 0 / 1` (`2006.12330v2`, G2-scanned) `/ 0` |

*Note:* `1337` corpus clean per `watch-2` Sweep 174 (`#4561`, `0` hits).

---

## 4. Newly Scanned Non-VoR OA PDFs (`PDFKit`, `7` Distinct Works)

All 7 verified `%PDF-`, first-page titles checked, **`transpose=0, lin_2nfa=0`** on every single file.

| File | Work | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Finding |
|---|---|---:|---:|---:|---:|---|---|
| `arx_1012_1219.pdf` | Borello (2010), *Oblivious multi-head 1-way FA by real-time CA* | `11` | `206,363` | `25,601` | `25,000` | `f6c7294dcef2ddfefef6dc85027b3b6ae583e6901437146a5d1026abde83cf89` | `transpose=0, matrix=0, 2nfa=0, nl=0` |
| `arx_2212_13801.pdf` | Yakaryılmaz (2022/24), *Classical and quantum Merlin–Arthur automata* | `22` | `279,076` | `62,430` | `59,762` | `92055c6da5ab5b19e9b6cce2f02d47eaa1e5c88a856fabe182e2e4dcdb1b6bd3` | `transpose=0, lin_2nfa=0, not_nl=0` (`say14=1`) |
| `arx_1407_0334.pdf` | *LMCS* 15(3):22 (2019), *Alternating, private alternating, and quantum...* | `21` | `525,589` | `66,189` | `64,391` | `00b8ea826a49ce1a16f04021081cb4af49cf08ab985606b4ed956461abe485f4` | `transpose=0, matrix=0, lin_2nfa=0, not_nl=0` (`say14=2`) |
| `arx_1211_7346.pdf` | Demirci–Say (2012), *Checking generalized debates with small space and randomness* | `15` | `197,022` | `50,462` | `49,797` | `e1aec3b530671c421438d6256f7e7ce18a46715971159b450afdae6dc7f69a37` | `transpose=0, lin_2nfa=0, not_nl=0` (`say14=1`) |
| `arx_1209_5192.pdf` | Demirci–Say (2012), *Probabilistic verifiers for asymmetric debates* | `11` | `167,854` | `36,657` | `36,199` | `ac286bc28cbfc551efba2ec98d3d55d34983619732b1a3f93096066f9c453a99` | `transpose=0, lin_2nfa=0` (`superlinear` hits refer to debate length `s(n)`) |
| `arx_2412_02662.pdf` | Say (2024/25, *QIC*), *Unconditional proofs of quantumness between small-space machines* | `25` | `468,527` | `92,550` | `90,780` | `f7290285158be487a8904cc5c10a579c0bfda8011c0be6cbaa090ebf86108028` | `transpose=0, lin_2nfa=0, not_nl=0` (`say14=1`) |
| `arx_2505_08462.pdf` | Say (2025/26, *LNCS*), *Short and useful quantum proofs for sublogarithmic-space verifiers* | `10` | `693,734` | `32,640` | `32,168` | `129ca5a4a87b22641b31619258583eaab3d07058e6d75d7f3519e16026712714` | `transpose=0, lin_2nfa=0, not_nl=0` (`say14=1`) |
| **G3 Total** | **`7` PDFs / `7` distinct works** | **`115`** | **`2,538,165`** | **`366,529`** | **`358,097`** | — | **Clean** |
| **G2+G3 Disjoint** | **`13` PDFs / `13` distinct works** | **`223`** | **`4,510,528`** | **`674,679`** | **`658,811`** | — | **Clean** |

*(Totals verified in Python: G2 `(6, 108, 1972363, 308150, 300714)` + G3 `(7, 115, 2538165, 366529, 358097)` = `(13, 223, 4510528, 674679, 658811)`.)*

---

## 5. Classic 1966–2026 Web Audit (`14` Queries, `13` Returned) & Disclosed Residuals

- **Queries executed:** matrix transpose / transposition on multihead / `2nfa` linear time; `"multi-head" "nondeterministic finite automata" "linear time"` vs `NL`/`L`; Duriš–Galil (1982, 1984), Hromkovič (1985), Miyano, Chrobak; Li–Vitányi (transposition property & Kolmogorov incompressibility); Paul (1982), Galil (1977), Yao–Rivest (1978); **ICALP 2019** (identified as Raszyk–Basin–Traytel, *From Nondeterministic to Multi-Head Deterministic Finite-State Transducers*, `LIPIcs.ICALP.2019.127` — unrelated!); `site:cwi.nl` matrix transposition; `2nfa` linear time Say/Yakaryılmaz/Gezer/`NTISP`; Dietzfelbinger–Maass–Schnitger (1991, 1-tape off-line TM — distinct model); `two-way k-head` time lower bounds; `A # A^T` / row-major vs column-major; Inoue/Takanami/Sudborough/Ibarra/Monien/Petersen/Kutylowski (empty summary). **Zero prior resolutions found.**
- **Disclosed residuals:** `isitsolved.com` live `HTTP 500` (transient; G2 `#4611` clean ~10 min earlier), `OA cites:` `HTTP 429` (stopped; `cb=13` vs `S2 12/12`), `CR` `HTTP 429` (stopped; G2 `CR 200` `refby=6`), `zbMATH` `400`/`502`/`404` (G2 `200` on `1537.68071`, `1579.68050`, `1456.68089`, `1414.68003`), closed-access `10.1007/s00224-014-9547-7` (follow-up of G3-scanned `1209.5192`/`1211.7346`), `10.1007/978-3-031-07469-1_17` & `978-3-030-87993-8_6` book chapters, classic paywalled 1966–2000s papers (`Yao–Rivest 1978`, `Duriš–Galil 1982/84`, `Hromkovič 1985`, `Li–Vitányi` Ch. 6), `ZEN`/`FS`/`LTS` noise tails, `DBLP` (Anubis PoW), `ECCC`, `MathSciNet`, `Google Scholar`.
