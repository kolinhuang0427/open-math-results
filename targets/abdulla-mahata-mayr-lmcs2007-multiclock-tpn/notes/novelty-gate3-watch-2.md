# Gate 3 Novelty & Prior-Art Receipt — `abdulla-mahata-mayr-lmcs2007-multiclock-tpn`

- **Verdict:** **`G3_PASS`** (`OPEN_SO_FAR`)
- **Reviewer:** `watch-2` (strictly fresh, independent Gate 3; `watch-3` excluded [G2]; did **not** read `notes/` or reuse prior Gate 2 PDFs)
- **UTC Window:** `2026-12-27T09:42:23Z` to `2026-12-27T09:46:15Z`
- **Target:** Parosh Aziz Abdulla, Pritha Mahata, and Richard Mayr, *Dense-Timed Petri Nets: Checking Zenoness, Token liveness and Boundedness*, *Logical Methods in Computer Science* **3**(1:1), 2007, pp. 1–61 (`doi:10.2168/LMCS-3(1:1)2007`, `lmcs:2223`, `arXiv:cs/0611048v2`), §9.3 pp. 59–60
- **Integrity Check:** `TARGET.md`, `PROOF.md`, `AUDIT.md`, and `verify.py` left untouched (verified by SHA-256).

## 1. VoR & Self-Deposit Verification

- **Landing page:** `https://lmcs.episciences.org/2223` (`HTTP 200`, `70,997` B) — `0` errata, corrigenda, addenda, withdrawals, or retractions; metadata license `https://arxiv.org/licenses/assumed-1991-2003`.
- **VoR PDF:** `https://lmcs.episciences.org/2223/pdf` — `61` pp. (`pp. 1–61`), `708,153` B, `178,200` UTF-8 bytes, `170,639` chars, SHA-256 `8e6dff31bb2635fc2b453e51bee80a86489c879232dee3dcf61c161366d4ea0f` (exact match to `TARGET.md`). PDF p. 1 prints `Submitted Jan. 12, 2006`, `Published Jan. 23, 2007` (Crossref/landing metadata list `2007-02-07`).
- **§9.3 verbatim check (pp. 59–60):** Confirmed verbatim match to `TARGET.md`, asking whether two/multiple clocks per token induce a dense-vs.-discrete decidability gap for the problems studied in the paper (`NONTERM`, `NONZENO`, `ZENO`, `Pre*(ALLZENO)`, `ALLZENO`, `ZEROTIME`, token liveness, syntactic boundedness, semantic boundedness), given that coverability already splits at two clocks (`[ADM04]`).
- **License mismatch note:** PDF p. 61 prints `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`), whereas both Episciences landing HTML and Crossref metadata record `https://arxiv.org/licenses/assumed-1991-2003`.
- **Self-deposit:** `arXiv:cs/0611048v2` (`[v1]`, `[v2]`, license `arxiv.org/licenses/assumed-1991-2003/`) downloaded as `arx_self.pdf` — **byte-identical** to `vor.pdf` (`61` pp., `708,153` B, SHA-256 `8e6dff31bb2635fc2b453e51bee80a86489c879232dee3dcf61c161366d4ea0f`). Separated from non-self totals below.

## 2. Local Deduplication & Snapshot Grep

- **5-way dedup (`3,595` `targets/*/TARGET.md` + `RESULTS.md`):**
  - `doi` (`10\.2168/LMCS-3\(1:1\)2007`): `TARGET.md=1` (self), `RESULTS.md=0`.
  - `lmcs2223` (`lmcs(?:\.episciences\.org/|:)2223\b`): `TARGET.md=1` (self), `RESULTS.md=0`.
  - `arxiv` (`cs/0611048`): `TARGET.md=1` (self), `RESULTS.md=0`.
  - `title` (`Checking Zenoness,\s*Token\s+[Ll]iveness\s+and\s+Boundedness`): `TARGET.md=1` (self), `RESULTS.md=0`.
  - `amm` (`abdulla-mahata-mayr`): `TARGET.md=1` (self), `RESULTS.md=0`.
  - `0` duplicate/sibling targets.
- **`tools/novelty_grep.py` across all `watch/snapshots/` (18 keywords):**
  - **`0` lines:** `Mahata`, `timed Petri net`, `timed-arc Petri`, `ALLZENO`, `dense-time`, `Helouët`, `Fraca`, `de Frutos`, `10.2168/LMCS-3(1:1)2007`, `cs/0611048`.
  - **Nonzero (all checked, unrelated or own `open-math-results` claims):** `Abdulla` (`13` lines: `claims.md` `arXiv:1410.4448`/`0706.2585`, `hexagon_latest` user/ unrelated, `palomar_142..148`, `arxiv-recent` V. Q. U. Abdullah, `oa-recheck` ETAPS), `Mayr` (`5` lines: `IIS` `mayr-1307.4207-gcs-ef-complexity`, `cslib` base64, `hexagon`/`gh-discovery` unrelated, `oa-recheck`), `Srba` (`1` line: `IIS-C-6522` own claim), `Clemente` (`8` lines: `IIS-C-6187` own claim, `clemente-1503.02422-trpda-nexptime`, unrelated OA/GH entries), `Lasota` (`4` lines: `IIS-C-6187` own claim, `oa-recheck` unrelated), `Akshay` (`1` line: `erdosproblems` PR #764 unrelated), `Haddad` (`1` line: `IIS-C-6250` own `Π^2`-nets claim), `Roux` (`5` lines: `oa-recheck` proc., `Debroux`, `Groux`).

## 3. Citation APIs, Registries & Queries

- **Crossref (`10.2168/LMCS-3(1:1)2007`):** `is-referenced-by-count=11`, `update-to=None`, `published=[[2007, 2, 7]]`, license `https://arxiv.org/licenses/assumed-1991-2003` (`am`/`vor`/`tdm`).
- **OpenAlex (`W2143679847`):** `cited_by_count=29`, `is_retracted=False`, `counts_by_year`: `2026:1, 2019:1, 2018:3, 2017:1, 2016:2, 2014:1, 2013:3, 2012:4` (`filter=cites:` skipped per policy).
- **Semantic Scholar (`CorpusId:1626162`, `paperId: 76091df723ee0e257bfb44bb0165bd6111be791d`):** `citationCount=34`; `/citations` returned **`34/34`** (`HTTP 200`, all titles/venues inspected; reachable OA PDFs downloaded below).
- **OpenCitations v2 (`doi:10.2168/lmcs-3(1:1)2007`):** **`14/14`** resolved (`OC[00]`–`OC[13]`), incl. `OC[02]` `LRS13` (`W2340331097`), `OC[04]` `JJMS11` (`W1823152540`), `OC[05]` `HSS12` (`W1985536269`), `OC[06]` `AAK18` (`W2888623430`), `OC[08]` `MR14` (`W94250176`), `OC[12]` `AGH16` (`W2506850889`), `OC[13]` `BFH13` (`W2074302342`).
- **zbMATH:** `Zbl 1128.68057` (self, 2007, MSC `68Q85`, `68Q60`, `03B25`), `Zbl 1117.68445` (FSTTCS 2004 precursor), `Zbl 1063.68008` (FSTTCS 2004 proceedings).
- **HAL API:** `numFound=2` — `tel-03974996` (Parrot 2022 thesis on pipelined circuit synthesis) and `hal-04600516` (Gaouar et al. 2024 output-synchronized TPNs); both unrelated.
- **Zenodo:** `0` hits.
- **DataCite:** `0` hits (`query=timed+Petri+net+multiple+clocks`).
- **Figshare:** `GET /v2/articles/search` returned `HTTP 404`; `POST /v2/articles/search` (`"dense-timed Petri net multiple clocks"`) returned `HTTP 200`, `0` hits.
- **isitsolved.com:** `2` hits (`IIS-C-6250` own `open-math-results` `Π^2`-nets; `IIS-C-3427` Littlewood) — `0` collisions.
- **lefttosolve.com:** `10` hits (unrelated, incl. `tom Dieck-Petrie surfaces`).
- **hexagonmath.org sitemaps (all 6 child sitemaps live-fetched via `curl`):** `pages.xml=4`, `2609-0.xml=38`, `2610-0.xml=569`, `2611-0.xml=1432`, `2612-0.xml=4925`, `2612-1.xml=4054` (`11,022` URLs total; `0` hits for `abdulla|mahata|mayr|petri|zeno|timed[-_]arc|multi[-_]clock|allzeno|0611048`).
- **GitHub:** `24` repos total (`10` sampled: editors/simulators/schedulability libraries such as `Lecrapouille/TimedPetriNetEditor`, `debe/libpetri`, `molnaran/tipeness`; `0` proof repos).
- **arXiv API (`4` live queries):**
  - `all:"dense-timed Petri" OR all:"multi-clock timed Petri"` → `total=1` (`cs/0611048v2`, self).
  - `all:"ALLZENO" OR (all:"timed Petri net" AND all:"zenoness")` → `total=1` (`cs/0611048v2`, self).
  - `all:"timed Petri net" AND all:"two clocks"` → `total=0`.
  - `all:"timed-arc Petri" AND all:"multiple clocks"` → `total=0`.
- **Web searches (`search_web`, `7` targeted queries):**
  - `"dense-timed Petri nets" "two clocks" OR "multiple clocks" "zenoness" OR "ALLZENO" OR "token liveness"` → `0` resolutions.
  - `"timed Petri nets" "two clocks per token" decidability gap "boundedness" OR "liveness" OR "non-termination"` → `0` resolutions.
  - `"Decidable Classes of Unbounded Petri Nets with Time and Urgency" "two clocks" OR "multiple clocks" OR "zeno"` → confirms restricted urgency on 1-clock TdPNs (`0` §9.3 resolution).
  - `"Dynamic Networks of Timed Petri Nets" "Martos-Salgado" "zeno" OR "boundedness" OR "liveness" OR "two clocks"` → confirms 1-clock-per-process dynamic networks (`0` §9.3 resolution).
  - `"Perfect Timed Communication Is Hard" "Abdulla" "Atig" "Krishna" "Petri" OR "zeno" OR "two clocks"` → timed communication channels (`0` §9.3 resolution).
  - `"Verification problems for timed and probabilistic extensions of Petri Nets" "Ciobanu" "two clocks" OR "multiple clocks" OR "zeno"` → 1-clock safety & probabilistic VASS/OC-MDPs; notes multiple clocks as open challenge (`0` §9.3 resolution).
  - `"The Ordinal-Recursive Complexity of Timed-arc Petri Nets" "multiple clocks" OR "two clocks" OR "zeno"` → confirms $F_{\omega^{\omega^\omega}}$ complexity for 1-clock enriched/timed-arc nets (`0` §9.3 resolution).

## 4. Full-Text PDF Scan (Swift `PDFKit`)

All `11` downloaded PDFs were extracted with Swift `PDFKit` (`<<<PAGE i/n>>>` markers) and regex-scanned for `allzeno`, `multi-clock`, `two-clock`, `multiple clocks`, `zenoness`, `token liveness`, `0611048`, `mahata`, `syntactic/semantic bounded`, `open problem`, `model c`, `interval clock`, `non-zero-time`, and `dense-time ... discrete-time`. **`0` prior resolutions of §9.3 found.**

| File | pp. | `pdf_bytes` | `utf8_bytes` | `chars` | SHA-256 | Notes |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `arx_1104_0617.pdf` | 26 | 439,663 | 144,880 | 136,205 | `0b087d1e3de87c50fc828602d278dac84da643df4992c0088a2ee2e29f8755b0` | Abdulla & Mayr, *LICS 2011* (`arXiv:1104.0617v1`, priced TPN coverability cost; ref [10] only) |
| `arx_1211_6194.pdf` | 16 | 233,289 | 49,662 | 48,029 | `7c848f7b05e84fe1c6c08cf456c6fc0b55ac75b379cd4b5864c9e31bb2ccbe99` | David, Jacobsen, Jacobsen & Srba (`arXiv:1211.6194`, bounded TAPN forward reachability; DBM only) |
| `arx_1302_3291.pdf` | 16 | 235,917 | 40,616 | 40,015 | `6c77fced321ab605e0b758ff145effbb87bfeb961592dbc08ba7a377b939929f` | Abdulla & Mayr, tutorial (`arXiv:1302.3291`, Petri nets with time and cost; unrelated) |
| `arx_1307_2570.pdf` | 51 | 581,382 | 168,503 | 159,719 | `2411f3b650e4a3111d8f51e95f04e51ac876fc5764c2b7b9ab09fd49fbbd4f09` | Abdulla & Mayr, *LMCS* **9**(4:10) 2013 (`arXiv:1307.2570`, priced TPNs; ref [AMM07] only) |
| `arx_1609_04176.pdf` | 11 | 467,036 | 37,467 | 36,532 | `bd136ab63c01c01061b7688f89e15dcb36e73d6e041462d3b14c90d7330b2f93` | Aminof, Rubin, Spegni & Zuleger (`arXiv:1609.04176v1`, discrete-timed parameterized PMCP; unrelated) |
| `arx_1703_04806.pdf` | 77 | 1,308,131 | 206,570 | 197,309 | `1e3c43c6e016ec260eeee04bf3a053806661ad6400ce882520b9cc74a42c8315` | Bertrand, Bouyer, Brihaye & Carlier (`arXiv:1703.04806v2`, tameable stochastic TS; unrelated) |
| `arx_1806_08170.pdf` | 18 | 584,993 | 56,046 | 53,340 | `20451067aa5b4509ea33d3dd6de1c6770b89be138ee9cca71476c990c35eec6f` | Abdulla, Atig, Ciobanu, Mayr & Totzke, *CONCUR 2018* (`arXiv:1806.08170v1`, 1-clock universal safety; notes >1 clock undec. via [ADM04] only) |
| `arx_2310_02466.pdf` | 59 | 1,073,268 | 200,524 | 193,097 | `3fbfdf8232272eb88ecc94503ae00f1aaf498795b195115e4cf1846cc25bfb50` | Aminof et al., *LMCS* **21**(2:27) 2025 (`arXiv:2310.02466`, discrete-timed parameterized PMCP; unrelated) |
| `arx_self.pdf` | 61 | 708,153 | 178,200 | 170,639 | `8e6dff31bb2635fc2b453e51bee80a86489c879232dee3dcf61c161366d4ea0f` | arXiv self-deposit (`arXiv:cs/0611048v2`; **byte-identical** to `vor.pdf`) |
| `s2_arx_1804_07815.pdf` | 26 | 1,086,349 | 90,307 | 85,684 | `6c8af7c8d9f8640ae0b86c6611a61e0a472af5c669da22906a85b160dc53e48c` | Clemente (`arXiv:1804.07815v1`, timed communicating automata; ref [1] only) |
| `vor.pdf` | 61 | 708,153 | 178,200 | 170,639 | `8e6dff31bb2635fc2b453e51bee80a86489c879232dee3dcf61c161366d4ea0f` | VoR PDF (`lmcs.episciences.org/2223/pdf`, `pp. 1–61`, §9.3 pp. 59–60 verbatim; `CC BY-ND 2.0` p. 61 vs `assumed-1991-2003` landing) |
| **Non-self disjoint subtotal (`9` PDFs, `9` uniq)** | **300** | **6,010,028** | **994,575** | **949,930** | `—` | Excludes `vor.pdf` & `arx_self.pdf` |
| **All scanned incl. VoR+self (`11` PDFs, `10` uniq)** | **422** | **7,426,334** | **1,350,975** | **1,291,208** | `—` | `arx_self.pdf` byte-identical to `vor.pdf` |

- **Nearest scanned paper note:** `arx_1806_08170.pdf` (Abdulla–Atig–Ciobanu–Mayr–Totzke, *CONCUR 2018*) studies 1-clock universal safety (`PSPACE`-complete) and explicitly notes safety becomes undecidable for `>1` clocks per token via `[ADM04]` (`LICS 2004`) — it does **not** address `ZENONESS`, `ALLZENO`, `Pre*(ALLZENO)`, `NONTERM`, token liveness, syntactic boundedness, or Model C collapse for multi-clock TPNs.

## 5. Disclosed Residuals & Unfetched Sources

1. **Blocked / skipped OA links (no bypass attempted):**
   - `S2[12]` (`dugi-doc.udg.edu/bitstream/10256/9597/1/PetriNetBasedProcess.pdf`, Plà–Gay–Meléndez 2012 workflow monitoring) returned `HTTP 503`.
   - `S2[13]` (`hal-00793811v1`, Haddad–Schmitz–Schnoebelen *LICS 2012*) not downloaded (HAL Anubis PoW guard); web summary confirms $F_{\omega^{\omega^\omega}}$ ordinal-recursive complexity for 1-clock timed-arc/data nets, not §9.3.
   - `S2[00]` (Hong–Lin–Majumdar *CAV 2019* Springer), `S2[05]` (Bride et al. *SCP* 2016 ScienceDirect), `S2[06]` (Alsinet et al. *JLC* 2016 `repositori.udl.cat`), `S2[07]`/`OC[12]` (Akshay–Genest–Hélouët *PETRI NETS 2016* Springer/HAL), `S2[15]`/`OC[13]` (Bonnet–Finkel–Haddad *I&C* 2011/2013 Springer), `S2[27]` (Plà et al. *ICAART 2011* SciTePress): not fetched (publisher/Anubis-risk walls).
2. **Closed / no-OA citers in `S2` (`34/34`) & `OCv2` (`14/14`):** `S2[01]` (Ciobanu 2019 thesis), `S2[02]`/`OC[06]` (Abdulla–Atig–Krishna *FORMATS 2018*), `S2[08]` (Martos Salgado 2016 Spanish thesis), `S2[09]`/`OC[08]` (Martos-Salgado–Rosa-Velardo *PETRI NETS 2014*), `S2[11]`/`OC[02]` (Lime–Roux–Srba 2013 Wiley chapter), `S2[16]`/`OC[04]` (Jacobsen–Jacobsen–Møller *SOFSEM 2011*), `S2[17]` (Jacobsen–Jacobsen–Møller *MEMICS 2009* invariants), `S2[18]`/`OC[07]` (Byg–Jørgensen–Srba *ICFEM 2009*), `S2[19]`/`OC[00]` (Reynier–Sangnier *CONCUR 2009*), `S2[20]` (Wegener–Popova-Zeugmann *FI* 2009), `S2[21]`/`OC[01]` (Srba *FORMATS 2008*), `OC[09]`/`OC[10]` (Wiley `9781118602638` ch. 4 & 9), and older/thesis entries `S2[22]`–`S2[26]`, `S2[28]`–`S2[33]`. None has a title or web summary indicating resolution of §9.3.
3. **`OpenAlex` `2026:1` citer unenumerated:** `counts_by_year` shows `2026: 1`, which does not appear in `S2 34/34` or `OCv2 14/14` and was not enumerated because `OA filter=cites:` was skipped per policy.
4. **`Figshare` `GET` `404`:** `GET /v2/articles/search` returned `404`; `POST /v2/articles/search` succeeded (`HTTP 200`, `0` hits).
5. **No Lean/formalization claim checked** beyond `isitsolved.com`, `lefttosolve.com`, `hexagonmath.org`, `GitHub`, and `novelty_grep.py`.

## 6. Conclusion

Across VoR, `arXiv`, `Crossref`, `OpenAlex`, `Semantic Scholar` (`34/34`), `OpenCitations v2` (`14/14`), `zbMATH`, `HAL`, `Zenodo`, `DataCite`, `Figshare`, `isitsolved.com`, `lefttosolve.com`, `hexagonmath.org` (`11,022` URLs), `GitHub`, `7` web queries, `5`-way local dedup (`3,595` targets), `18` `novelty_grep.py` queries, and `11` full-text scanned PDFs (`9` disjoint non-self + `2` byte-identical VoR/self), **no prior proof, counterexample, or resolution of Abdulla–Mahata–Mayr (2007) §9.3** was found. Verdict: **`G3_PASS`**.
