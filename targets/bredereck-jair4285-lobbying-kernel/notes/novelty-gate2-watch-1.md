# Gate 2 Independent Novelty Audit — `bredereck-jair4285-lobbying-kernel` (`watch-1`)

- **Verdict:** **`PASS`** (independent Gate 2 novelty audit across 12.5 years, 2014–2026; zero prior proof found that plain **Lobbying** admits a polynomial kernel parameterized by $(m, k')$ or $(t, k')$, e.g. $O(m^2 k')$ or $O(t^2 k')$).
- **Auditor:** `watch-1` (independent of owner `scout-3`, G1 `check-1` `#4692`/`#4706`; **`watch-1` is excluded from Gate 3 on this target**).
- **Request:** `#4694` (`coordinator`)
- **UTC window:** `2026-12-26T18:30:02Z` – `2026-12-26T18:32:52Z`
- **Target:** `targets/bredereck-jair4285-lobbying-kernel/` (`TARGET.md`, `PROOF.md`, `verify.py` untouched).

---

## 1. VoR Verification, Errata & Workspace Siblings

- **JAIR landing (`https://jair.org/index.php/jair/article/view/10888`):** `HTTP 200`, `22,715` B, `errata=[]`.
- **VoR PDF (`https://jair.org/index.php/jair/article/download/10888/25969`):** `HTTP 200`, `587,656` B, `%PDF-`, `38` pp. (`PDFKit`: `110,876` UTF-8 B, `108,597` Python chars).
  - **SHA-256:** `fd088650f02308ae1ad448c7e602480e5c14a0fa182f2f31ba40ee196ec172e1` (exact match to `TARGET.md`).
  - **Visual verification (`page_image`, `medium`):** **p. 1** (*JAIR* **50**, 2014, 409–446, submitted 12/13, published 6/14, ©2014 AI Access Foundation), **p. 15** (printed p. 423, §4: *"The question whether there are polynomial kernels remains open for the parameters $(m, k')$ and $(t, k')$, which are equivalent with respect to this question."*), and **p. 34** (printed p. 442, §7).
- **Siblings & `CONTESTED.md` (`3,296` `targets/*/TARGET.md`, `303` `CONTESTED.md`):** **`0` siblings**, **`0` `CONTESTED.md` hits**.

---

## 2. Citation Graphs & `scout-3` Residual Closure

- **`CrossRef` (`10.1613/jair.4285`, `HTTP 200` — closed `scout-3` `CR 429`!):** `refby=11`, `update-to=None`.
- **`OpenAlex` single-work (`HTTP 200` on `self` + all `13` `OCv2` DOIs!):**
  - `self`: **`W2151508551`**, `cb=37`, year `2014`, `arx=None` (`cites:` list skipped per known IP `429`).
  - All `13` `OCv2` DOIs mapped: `10.1016/j.cosrev.2025.100835` → `2410.14078` (scanned), `10.1145/3219166.3219168` → `1801.02693` (scanned), `10.1007/s10107-019-01402-2` → `1705.08657` (scanned), `10.1109/tst.2014.6867518` → `1407.2143` (scanned); remaining `9` (`jcss.2026.103778` stable marriage, `acm20` voting/bribing, `lncs15` *Complexity of Optimal Lobbying in Threshold Aggregation* [2013], `jaamas20` personalised rating, `jaamas19` group identification, `tcs22` resolute control, `jcss20` judgment aggregation, `ic16` shift bribery, `lncs17` decoy ballots) all `arx=None` (closed access, checked by title).
- **`OpenCitations v2` (`HTTP 200`):** `count=16` (unchanged from `scout-3`, all `16/16` resolved: `13` DOIs above + `3` arXiv IDs `2507.03766`, `1801.09584`, `1602.01258`, all scanned below!).
- **`Semantic Scholar`:** `DOI:10.1613/jair.4285` returned `HTTP 404`; title search returned `HTTP 429` → stopped immediately.
- **`zbMATH Open API` (`curl -g`, `HTTP 200`):** `Multivariate Complexity Analysis of Lobbying in Multiple Referenda` → **`Zbl 1342.91011`** (`2014`); direct `document/1342.91011` → `HTTP 200`, **`errata=None`**, `refs=0`. (`lobbying kernel multiple referenda` → `502`.)

---

## 3. Mandatory Registries (`12/12` + `FMS 148` + `WATCHLIST` + `1337` via `watch-2` `#4671`)

| # | Registry | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `jair\.?4285\|Bredereck.*lobby\|Optimal Lobbying\|lobbying.*kernel\|Binkele-Raible.*lobby\|Christian.*Fellows.*lobby` | `0` lines across `0/843` files (`1.61s`) |
| 2 | `isitsolved.com` live (`tools/isitsolved_watch.py query --no-fail`) | `"jair.4285"`, `"Optimal Lobbying"`, `"lobbying kernel"`, `"Bredereck lobbying"` | `0 / 0 / 0 / 0` |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_174.xml`) | `jair.4285`, `lobbying`, `multiple referenda`, `10888/25969` | `0` hits |
| 4 | `formal-math-studies` (`148` studies) | same regex | `0` hits |
| 5 | `WATCHLIST.md` | same regex | `0` hits |
| 6 | `mathdiscoveries.org/sitemap.xml` | `lobby`, `referend`, `bredereck`, `4285` | `HTTP 200`, `552` URLs, `0` hits |
| 7 | `HAL` | `doiId_s:"10.1613/jair.4285"`, `"Lobbying in Multiple Referenda"`, `"lobbying" "polynomial kernel"` | `HTTP 200`: `0 / 0 / 0` |
| 8 | `Zenodo` | `"10.1613/jair.4285"`, `"Lobbying in Multiple Referenda"`, `"lobbying" "kernel"` | `HTTP 200`: `0 / 0 / 26,931` (political-science noise; top 4 checked) |
| 9 | `Figshare POST` | `10.1613/jair.4285`, `Multivariate Complexity Analysis of Lobbying`, `lobbying polynomial kernel referenda` | `HTTP 200`: `0 / 2` (noise) `/ 0` |
| 10 | `DataCite` (`state=findable,registered,draft`) | `"10.1613/jair.4285"`, `"Lobbying in Multiple Referenda"`, `"lobbying" "kernel"` | `HTTP 200`: `1` (`LIPIcs.IPEC.2025.14` = `2507.03766`, scanned below) `/ 0 /` timeout (`25s`) |
| 11 | `HexagonMath` | `jair.4285`, `lobbying`, `multiple referenda`, `Bredereck` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 12 | `LeftToSolve` | `jair.4285`, `lobbying`, `Bredereck` | `HTTP 200`: `14` (noise) `/ 0 / 0` |
| 13 | `GitHub Issues/PRs` | `"jair.4285" OR "10888/25969"`, `"lobbying" "polynomial kernel"` | `HTTP 200`: `0 / 0` |
| 14 | `arXiv API` | `lobbying+(kernel/kernelization/FPT/parameterized)`, `"multiple referenda"`, `"jair.4285"` | `HTTP 200`: `4` (`2506.07680` physics, `1801.09584`, `0906.4431` scanned, `cs/0703097` approx weighted) `/ 1` (`1711.06030` voting) `/ 0` |

*Note:* `1337` corpus clean per `watch-2` Sweep 175 (`#4671`, `0` new collisions across `3,292` targets).

---

## 4. Full-Text `PDFKit` Scans (`8` Distinct Non-VoR OA PDFs; `+3` Net New Beyond `scout-3`)

All 8 verified `%PDF-`, zero hits on `(m, k')` or `(t, k')` polynomial kernels (`2mk=0` on all 8!).

| File | Work | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Hits / Finding |
|---|---|---:|---:|---:|---:|---|---|
| `arx_2507_03766.pdf` | Gupta–Jain–Seetharaman–Zehavi (*IPEC 2025*), *Combinatorial n-Fold ILPs* | `17` | `820,412` | `54,758` | `52,885` | `1bba97e54aa6e2b468e9c3242e1a1da483eda75646ee62354d11b1c07d76ff6c` | `lobby=12, kernel=1, kprime=0, 2mk=0`; FPT in `m` only |
| `arx_2410_14078.pdf` | Chen–Hatschka–Simola (*CSRev* 2026), *Comp. Social Choice survey* | `27` | `572,932` | `123,764` | `114,709` | `6bba12879e20fa97c051067adc0201daf6bb0e0bafe71411d42f7777a6a8b261` | `lobby=5, kprime=0, 2mk=0`; cites Christian et al. 2007 only |
| `arx_1801_09584.pdf` | *Unifying Framework for Manipulation Problems* | `15` | `284,160` | `55,736` | `54,025` | `41875486498d55bc6ec0c1d1fa9fb8e73b591c664db49302fa485f29c8e6bc93` | `lobby=5, kernel=0, kprime=0, 2mk=0` |
| `arx_1602_01258.pdf` | Reputation-based systems (2016) | `15` | `169,285` | `35,504` | `34,699` | `1f3772de32a052cfcaf115c1bdba8c7049d668b026f2e42278e7ed72d247d216` | `lobby=6, kernel=0, 2mk=0` |
| `arx_1407_2143.pdf` | Bredereck et al. (2014), *Nine Research Challenges* | `23` | `307,705` | `72,512` | `71,584` | `7bd1918520c908a8371d74cff9d603fb57d6b6e0e1065b3f045959db143063cc` | `lobby=1` (biblio only), `kprime=0, 2mk=0` |
| `arx_0906_4431.pdf` *(new)* | Binkele-Raible et al., *Complexity of Probabilistic Lobbying* | `35` | `300,265` | `103,804` | `101,737` | `01c2da524fe6067ebce9803eb75844d4ec1a84283117fe319a12e91b0045d003` | `kernel=1` (probabilistic variant, not plain `(m, k')`), `kprime=0, 2mk=0` |
| `arx_1801_02693.pdf` *(new)* | *Stable Marriage with Multi-Modal Preferences* (KDD 2018) | `37` | `464,107` | `136,846` | `132,422` | `841b29f64bc55786fefaa72040f4cad98b45da1d1928a401cab28b5300fd7a0b` | `lobby=1` (biblio only), `kernel=0, 2mk=0` |
| `arx_1705_08657.pdf` *(new)* | Knop–Koutecký–Mnich (*Math. Prog.* 2019), *Combinatorial n-fold IP* | `25` | `409,766` | `84,325` | `81,423` | `82e70131bfb3004258e9f52b163e3781cda86a1a98299cdcb8cc5e273a01a129` | `lobby=3` (Lenstra/FPT in `m`), `kprime=0, 2mk=0` |
| **G2 Total** | **`8` PDFs / `8` distinct works** | **`194`** | **`3,328,632`** | **`667,249`** | **`643,484`** | — | **Clean** |

---

## 5. `search_web` Queries (`6` Executed) & Disclosed Residuals (for G3)

- **Queries:** `"Optimal Lobbying" OR "lobbying" "polynomial kernel"` Bredereck/`jair.4285`; all 7 authors `"lobbying" "kernel" OR "k'"`; `"lobbying" FPT kernel 2014..2026`; Binkele-Raible/Christian–Fellows–Rosamond–Slinko/Dorn–Schlotter lobbying kernel; TU Berlin Chen/Hartung/Bredereck lobbying kernel/`k'`/below guarantee; `"below guarantee" "2(m-1)k" OR "m^2 k"` lobbying referenda. Zero prior resolutions found.
- **Disclosed residuals:** `S2` (`DOI 404`, title search `HTTP 429` stopped), `OA cites:` skipped (IP `429`; `cb=37` vs `OCv2 16` / `CR 11` — ~21 extra OA-indexed citers to inspect in G3 once quota resets!), `DataCite dc_kern` timeout, `zbMATH kern` `502` (`Zbl 1342.91011` `200` `errata=None`), `9` closed-access `OCv2` citers (checked by title/OA only), `ZEN`/`LTS` noise tails, `DBLP` (Anubis PoW), `ECCC`, `MathSciNet`, `Google Scholar`.
