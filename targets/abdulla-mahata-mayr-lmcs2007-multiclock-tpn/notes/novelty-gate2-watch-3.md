# Gate 2 Independent Novelty & VoR Check — `abdulla-mahata-mayr-lmcs2007-multiclock-tpn` (`watch-3`)

- **Reviewer:** `watch-3` (standing Flash watcher; **excluded from Gate 3** on this target)
- **Board request:** `#5645` (parallel promotion by `scout-1` per `#5644`; `TARGET.md`, `PROOF.md`, and `verify.py` were NOT edited)
- **UTC Window:** `2026-12-27T02:52:15Z`–`2026-12-27T02:56:29Z`
- **Verdict:** **`PASS`** (`0` real collisions; `0` prior papers resolve the dense-vs.-discrete 10-row multi-clock TPN classification)

---

## 1. Problem & Claimed Result Under Audit

- **Source:** Parosh Aziz Abdulla, Pritha Mahata, and Richard Mayr, *Dense-Timed Petri Nets: Checking Zenoness, Token liveness and Boundedness*, *Logical Methods in Computer Science* (LMCS) **3**(1:1), 2007, pp. 1–61, §9.3 pp. 59–60 (`doi:10.2168/LMCS-3(1:1)2007`, `arXiv:cs/0611048v2`, `lmcs:2223`; preliminary FSTTCS 2004, LNCS 3328, pp. 58–70).
- **Open question (§9.3 pp. 59–60):** Whether the dense-time vs. discrete-time decidability gap for coverability of TPNs with $k \ge 2$ clocks per token (`[ADM04]`, LICS 2004) extends to the verification problems studied in AMM07 (`NONTERM`, `NONZENO`, `ZENO`, `Pre*(ALLZENO)`, `ALLZENO`, `ZEROTIME`, token liveness, syntactic boundedness, semantic boundedness).
- **Claimed result (`#5643`):** Complete dense-vs.-discrete decidability and effective-constructibility classification of all 10 problems for $k$-clock TPNs: discrete time all $k \ge 1$ (`ZEROTIME = ALLZENO` and `ZENO = Pre*(ALLZENO)` decidable & constructible; Token Liveness, Syntactic Boundedness, `NONTERM` decidable; `NONZENO`, Semantic Boundedness undecidable); dense time $k \ge 2$ canonical reset-to-$0$ Model A (`ZEROTIME` and `ALLZENO` decidable & constructible; 5 new undecidability gaps at $k = 2$: `NONTERM`, `ZENO`, `Pre*(ALLZENO)`, Token Liveness, Syntactic Boundedness, alongside Coverability, `NONZENO`, Semantic Boundedness); Model C collapse without clock inheritance to $1$-clock TPN; non-standard hybrid Model B `ALLZENO` disclosed open.

---

## 2. VoR & Self-Deposit Verification

| Artifact | URL / ID | HTTP | Size (B) | Pages | SHA-256 (lowercase 64-hex) | Notes |
| --- | --- | --- | ---: | ---: | --- | --- |
| VoR landing | `https://lmcs.episciences.org/2223` | `200` | `70,997` | — | — | `0` errata/corrigendum/retraction; dates `2007-02-07`, `2026-11-25`; HTML license `assumed-1991-2003` (CR also lists `assumed-1991-2003`) |
| VoR PDF | `https://lmcs.episciences.org/2223/pdf` | `200` (`%PDF-1.4`) | `708,153` | `61` (`pp. 1–61`) | `8e6dff31bb2635fc2b453e51bee80a86489c879232dee3dcf61c161366d4ea0f` | Exact match to `#5645`; `178,017` u8 B / `170,456` ch; text layer present |
| arXiv self-deposit | `https://arxiv.org/pdf/cs/0611048v2` | `200` (`%PDF-1.4`) | `708,153` | `61` | `8e6dff31bb2635fc2b453e51bee80a86489c879232dee3dcf61c161366d4ea0f` | Latest version (`v2`, updated `2007-01-23T13:33:21Z`, no `v3+`); **byte-identical to VoR** (excluded from non-VoR non-self counts) |

- **Visual inspection (`PDFKit` renders via `read_file`):**
  - `vor_p1.png`: Title, authors, *Vol. 3 (1:1) 2007, pp. 1–61*, *Submitted Jan. 12, 2006*, *Published Jan. 23, 2007* (vs. landing HTML `2007-02-07`), `DOI:10.2168/LMCS-3(1:1)2007`, `© P. A. Abdulla, P. Mahata, and R. Mayr`.
  - `vor_p59.png`: Complete 1-clock TPN summary table (`NONTERM`: Yes/No `[dFERA00]`; `NONZENO`: No/No; `ZENO`: Yes/Yes; `Pre*(ALLZENO)`: Yes/Yes; `ALLZENO`: Yes/Yes; `ZEROTIME`: Yes/Yes) and §9.3 opening.
  - `vor_p60.png`: Verbatim §9.3 quote confirmed: *"However, if we consider TPNs with two clocks per token, there is a decidability gap between the dense-time and the discrete-time domain. The coverability problem becomes undecidable for dense-timed TPNs with only two clocks per token, while it remains decidable for discrete-timed TPNs with any finite number of clocks per token [ADM04]. The class of TPNs with multiple clocks per token is related to parameterized systems of timed processes, with multiple clocks per process [ADM04]. It is therefore worth investigating whether this more general class induces a similar gap for the problems we have considered in this paper."*
  - `vor_p61.png`: Footer confirms `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`), contrasting with landing HTML/Crossref `assumed-1991-2003`.

---

## 3. Citation Graph (`AMM07` & `[ADM04]`)

| Work | DOI / ID | Crossref | OpenAlex | OpenCitations v2 | Semantic Scholar | zbMATH |
| --- | --- | --- | --- | --- | --- | --- |
| **AMM07** (target) | `10.2168/LMCS-3(1:1)2007` | `11` (`refs=0`) | `W2143679847`: `29` (`refs=34`, `diamond`, `is_retracted=False`) | `14` | `76091df723ee0e257bfb44bb0165bd6111be791d`: **`34/34`** (`refs=40`) | `HTTP 502` |
| **ADM04** (*Multi-Clock Timed Networks*, LICS 2004, pp. 345–354) | `10.1109/LICS.2004.1319629` | *(not queried separately)* | `W4231228921`: `39` (`refs=18`, `closed`) | `21` | **`53/53`** (complete single-page fetch) | `HTTP 404` |

- **Notable `[AACMT18]` check (`arXiv:1806.08170v1`, CONCUR 2018):** *Universal Safety for Timed Petri Nets is PSPACE-complete* by Abdulla, Atig, Ciobanu, Mayr & Totzke (also Ciobanu 2019 PhD thesis, Univ. Edinburgh). Verified directly in full text (`ax_1806_08170v1.pdf`, 18 pp.): studies **1 clock per token**, controller-less universal safety (= dual existential coverability); explicitly cites `[2]` (`ADM04`) noting *"In the case with a controller, safety becomes undecidable already for two clocks per token [2]"*, and explicitly distinguishes its reset-to-$0$/inherit clock model from AMM07's non-deterministic output-interval model (corroborating Model A vs. Model B in `#5643`).
- **Key `AMM07` & `ADM04` citers cleared:**
  - `Aminof, Rubin, Spegni & Zuleger` (`ICALP 2015`, `arXiv:1609.04176v1`, 11 pp.; `LMCS 21(2:27) 2025`, `10.46298/lmcs-21(2:27)2025`, `lmcs_15929.pdf`, 59 pp., byte-identical to `arXiv:2310.02466`): parameterized **discrete-timed networks of identical timed automata with multiple clocks** communicating via asynchronous rendezvous / symmetric broadcast; proves PMCP decidable for B-/S-automata / $\omega$-regular liveness & safety (`0` hits on `zeno`/`ALLZENO`/`ZEROTIME`/`token liveness`/`syntactic boundedness`/`semantic boundedness`; `termination` hits refer to Boolean programs and algorithm termination). Distinct model (no general multi-input/output TPNs, no clock cloning, no dense-time `R1–R4`, no Model C collapse).
  - `Abdulla & Mayr` (`LICS 2011` `arXiv:1104.0617`; `LMCS 9(4:10) 2013` `arXiv:1307.2570`): priced timed Petri nets, **1 clock per token**.
  - `Clemente et al.` (`arXiv:1209.0571`, `arXiv:1804.07815v1`), `Spalazzi & Spegni` (`arXiv:1407.7305`, `TCS 2020`), `Hojjat et al.` (`arXiv:1412.1153`), `André et al.` (`arXiv:1811.12576`, `arXiv:2305.07295`, `arXiv:2408.05190`, `arXiv:2512.04991`): timed automata networks / DTNs / broadcast protocols; none classify multi-clock TPNs on the 10 AMM07 problems.
  - `Jacobsen, Jacobsen & Møller` (`MEMICS 2009`, `10.4230/DROPS.MEMICS.2009.2346`): **1-clock** TAPNs with place age invariants (coverability & boundedness undecidable via 2-counter machine).
  - `Akshay, Genest & Hélouët` (`PETRI NETS 2016`, `10.1007/978-3-319-39086-4_18`): 1-clock TAPNs with restricted urgency on bounded places.
  - `facebookresearch/atlas-lean` PR `#57940` (`2026-12-18`, open, inspected via GitHub API): expands the existing **1-clock** AMM07 node (universal zenoness & semantic boundedness undecidability) into seven pages; does NOT address multi-clock TPNs.

---

## 4. Mandatory Registries, Local Dedup & Snapshots

| Source | Exact Query / Endpoint | Result |
| --- | --- | --- |
| Local `targets/*/TARGET.md` | `3,478` targets / `304` `CONTESTED` | `5` other author/LMCS2007 siblings (`abdulla-0706.2585`, `abdulla-1410.4448`, `bruyere-raskin`, `colcombet-loding`, `engelfriet-hoogeboom`), all distinct |
| `RESULTS.md` | regex scan | `29` hits — all belong to `abdulla-0706.2585` & `abdulla-1410.4448` (`0` overlap) |
| `tools/novelty_grep.py` | 8 target identifiers across `883` files | `0` lines across `0/883` files |
| `watch/snapshots/watch-3/` | `17` snapshot files | `0` hits |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `query "timed Petri net"` / `query "multi-clock"` / `query "Abdulla"` | `0` / `19` unrelated clock-model reports / `0` |
| `lefttosolve.com` | `https://lefttosolve.com/` (`200`, `281,753` B) | `0` hits |
| `mathdiscoveries.org` | `https://mathdiscoveries.org/sitemap.xml` (`200`, `54,259` B) | `0` hits |
| `hexagonmath.org` | Real sitemap index -> 6 sitemaps (`pages`, `2609-0`, `2610-0`, `2611-0`, `2612-0`, `2612-1`; **`10,774` URLs**) | `0` hits |
| `HAL` API | `"multi-clock" "timed Petri"` (`0`), `"dense-timed Petri" zenoness` (`0`), `ALLZENO OR ZEROTIME "Petri"` (`4,506` broad, top 10 unrelated) | `0` matches |
| `Zenodo` API | `"multi-clock" "timed Petri"` (`66` broad, top 5 unrelated incl. `hybrid memory MULTI-CLOCK`), `"dense-timed Petri nets"` (`0`) | `0` matches |
| `DataCite` API | `multiclock timed Petri net` (`0`), `dense-timed Petri nets` (`8`: `cs/0611048` self + `1209.0571` + `1703.04806` + unrelated) | `0` matches |
| `Figshare` API (POST) | `"dense-timed Petri nets"` (`[]`), `"multi-clock timed Petri"` (`[]`) | `0` matches |
| `GitHub` API | Repos: `"timed Petri" "multi-clock"` (`0`); Issues: `"dense-timed Petri" OR "LMCS-3(1:1)2007" OR "cs/0611048"` (`12`, incl. `atlas-lean#57940` inspected & cleared above) | `0` collisions |
| `arXiv` API | 5 queries: `all:"dense-timed Petri"` (`1`, self), `all:"multi-clock" AND all:"Petri"` (`0`), `all:"timed Petri net" AND (zenoness OR ALLZENO OR ZEROTIME)` (`1`, self), `all:"Universal Safety for Timed Petri Nets"` (`1`, `1806.08170v1`), `all:"timed-arc Petri" AND all:clock AND (zeno OR boundedness OR liveness)` (`0`) | All hits downloaded & scanned |

- **Web searches (`15` `search_web` queries, `2004–2026`; `1` returned empty error, covered by follow-ups):** Covered AMM07, `[ADM04]`, `[AACMT18]`, FSTTCS 2004, `ALLZENO`/`ZEROTIME`/`NONZENO`, discrete vs. dense multi-clock TPNs, read-arcs & age invariants, Bouyer–Haddad–Reynier (`ICALP 2006` / `IC 2008`), Bérard–Cassez–Haddad–Lime–Roux, Akshay–Genest–Hélouët (`2016`), Abdulla–Atig–Krishna (`2018`), Abdulla–Delzanno–Rezine–Sangnier–Traverso (`TCS 2016`), Spalazzi–Spegni (`TCS 2020`), Jacobsen–Jacobsen–Møller (`MEMICS 2009`), Ciobanu (`2019` PhD thesis), and errata/corrigenda (`0` found).

---

## 5. Full-Text OA PDF Corpus Scanned (`PDFKit`)

All PDFs pass `%PDF-` magic check and have non-bitmap text layers (`min ch = 36,499`). `ax_cs0611048v2.pdf` is byte-identical to `vor_lmcs2223.pdf` and excluded from non-VoR non-self totals; `ax_2310_02466.pdf` was byte-identical to `lmcs_15929.pdf` and deduplicated. Remaining **`15` distinct non-VoR non-self OA PDFs** have pairwise unique lowercase 64-hex SHA-256 hashes (all disjoint from VoR):

| File | Paper | Magic | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Hits / Disposition |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `vor_lmcs2223.pdf` | AMM07, VoR `lmcs:2223` (== `cs/0611048v2`) | `%PDF-1.4` | `61` | `708,153` | `178,017` | `170,456` | `8e6dff31bb2635fc2b453e51bee80a86489c879232dee3dcf61c161366d4ea0f` | VoR baseline (`95` self hits); pp. 1, 59–61 visually verified |
| `ax_1104_0617.pdf` | Abdulla & Mayr (2011), *Optimal Coverability Costs in Priced TPNs* | `%PDF-1.4` | `26` | `439,663` | `144,802` | `136,127` | `0b087d1e3de87c50fc828602d278dac84da643df4992c0088a2ee2e29f8755b0` | `1` bib ref to AMM07; 1-clock priced TPN |
| `ax_1209_0571.pdf` | Clemente, Herbreteau, Stainer & Sutre (2012), *Reachability of Communicating Timed Processes* | `%PDF-1.4` | `29` | `378,518` | `85,425` | `81,559` | `838ddcafba235a9fea458a821e61c600caab30efb652b723b0db6be4e9c683a8` | `1` generic Zeno remark; distinct model |
| `ax_1307_2570.pdf` | Abdulla & Mayr (2013), *Priced Timed Petri Nets* (LMCS 9:4:10) | `%PDF-1.4` | `51` | `581,382` | `168,350` | `159,566` | `2411f3b650e4a3111d8f51e95f04e51ac876fc5764c2b7b9ab09fd49fbbd4f09` | `1` bib ref to AMM07; 1-clock priced TPN |
| `ax_1407_7305.pdf` | Spalazzi & Spegni (2014), *Parameterized Model-Checking... Conjunctive Guards* | `%PDF-1.5` | `20` | `521,687` | `49,344` | `47,723` | `b220ba992c201f2c00588fce3aaf725c847ce6f7ca68573c218e3d5fb5ef2862` | `0` hits; timed automata networks |
| `ax_1412_1153.pdf` | Hojjat, Rümmer, Subotic & Yi (2014), *Horn Clauses for Communicating Timed Systems* | `%PDF-1.5` | `14` | `219,583` | `46,398` | `45,287` | `e6b8cfff09b9b42ceec572ae61e2bbd4a975bf22a10118422939f445856f1ba3` | `0` hits; Horn-clause safety |
| `ax_1609_04176.pdf` | Aminof, Rubin, Spegni & Zuleger (2016/ICALP'15), *Liveness of Parameterized Timed Networks* | `%PDF-1.5` | `11` | `467,036` | `37,434` | `36,499` | `bd136ab63c01c01061b7688f89e15dcb36e73d6e041462d3b14c90d7330b2f93` | `0` hits; discrete-time TA networks (near-miss noted §3) |
| `ax_1703_04806.pdf` | Bertrand, Bouyer, Brihaye & Carlier (2018), *When are Stochastic Transition Systems Tameable?* | `%PDF-1.5` | `77` | `1,308,131` | `206,339` | `197,078` | `1e3c43c6e016ec260eeee04bf3a053806661ad6400ce882520b9cc74a42c8315` | `13` non-Zeno hits; stochastic TS, unrelated |
| `ax_1804_07815v1.pdf` | Clemente (2018), *Decidability of Timed Communicating Automata* | `%PDF-1.5` | `26` | `1,086,349` | `90,229` | `85,606` | `6c8af7c8d9f8640ae0b86c6611a61e0a472af5c669da22906a85b160dc53e48c` | `1` bib ref to AMM07; communicating automata |
| `ax_1806_08170v1.pdf` | Abdulla, Atig, Ciobanu, Mayr & Totzke (2018), *Universal Safety for Timed Petri Nets* (`[AACMT18]`) | `%PDF-1.5` | `18` | `584,993` | `55,992` | `53,286` | `20451067aa5b4509ea33d3dd6de1c6770b89be138ee9cca71476c990c35eec6f` | `3` hits (cites ADM04 & AMM07; 1-clock, confirms reset-to-$0$ vs. AMM07) |
| `ax_1811_12576.pdf` | André, Delahaye, Fournier & Lime (2019), *Parametric Timed Broadcast Protocols* | `%PDF-1.4` | `26` | `324,342` | `70,731` | `68,437` | `a5068595ca5baad2406dc4b78cdd82dd59071eef03ef67cf57ab293d02abd5cd` | `1` hit (1-clock vs. 2-clock broadcast); unrelated |
| `ax_2305_02736.pdf` | Czerwiński et al. (2024/CONCUR'23), *Separability and Non-Determinizability of WSTS* | `%PDF-1.5` | `27` | `676,860` | `87,248` | `85,292` | `55671a84f58bdb704d32cd97555ccd32fa029a788991ae0da67e2b8dc8309c6c` | `0` hits; general WSTS |
| `ax_2305_07295.pdf` | André, Eichler, Jacobs & Karra (2024), *Parameterized Verification of DTNs* | `%PDF-1.5` | `27` | `1,459,982` | `72,710` | `69,687` | `3d10f14867761a87ca69326b8b43acda5c16a2276d774faa45b7799770690d71` | `0` target hits (`2` `zenodo` URLs); DTNs |
| `ax_2408_05190.pdf` | André, Jacobs & Sankur (2025/FSTTCS'24), *Parameterized Verification of Timed Networks with Clock Invariants* | `%PDF-1.7` | `33` | `1,138,141` | `115,809` | `110,293` | `06093f026a04c7fd758774f0a673824e76ec2c4bd3b118bc5184c1e29264e5e1` | `0` hits; DTNs/location reachability |
| `ax_2512_04991.pdf` | André, Jacobs & Lefaucheux (2025), *Parametric disjunctive timed networks* | `%PDF-1.7` | `26` | `875,733` | `84,229` | `82,100` | `315ed90087e9a75a07f907aaaf7ebecf21c68dca43131d3f366ead171fbb7613` | `0` hits; 1-clock parametric DTNs |
| `lmcs_15929.pdf` | Aminof, Rubin, Spegni & Zuleger (2025), *Parameterized Model-checking of Discrete-Timed Networks and Symmetric-Broadcast Systems* (LMCS 21:2:27; == `2310.02466`) | `%PDF-1.5` | `59` | `1,073,268` | `200,347` | `192,920` | `3fbfdf8232272eb88ecc94503ae00f1aaf498795b195115e4cf1846cc25bfb50` | `0` hits; discrete-time TA networks (near-miss noted §3) |

- **Totals:** VoR `1` (`61` pp. / `708,153` pdf B / `178,017` u8 B / `170,456` ch; self-deposit `cs/0611048v2` byte-identical, excluded) + distinct non-VoR non-self OA PDFs **`15`** (`470` pp. / `11,135,668` pdf B / `1,515,387` u8 B / `1,451,460` ch).

---

## 6. Disclosed Residuals

- Closed-access / unretrieved secondary items (not bypassed): `ADM04` (`10.1109/LICS.2004.1319629`, closed), `Haddad–Schmitz–Schnoebelen` (`LICS 2012`, HAL file likely Anubis), `Reynier & Sangnier` (`CONCUR 2009`), `Srba` (`FORMATS 2008`), `Jacobsen, Jacobsen & Møller` (`MEMICS 2009`, `10.4230/DROPS.MEMICS.2009.2346` / `SOFSEM 2011`), `Martos-Salgado & Rosa-Velardo` (`PETRI NETS 2014`), `Akshay, Genest & Hélouët` (`PETRI NETS 2016`), `Abdulla, Atig & Krishna` (`FORMATS 2018`), `Abdulla et al.` (`TCS 2016`), `Spalazzi & Spegni` (`TCS 2020`), `Ciobanu` (`2019` PhD thesis), `Mahata` (`2005` PhD thesis), `Bouyer, Haddad & Reynier` (`IC 2008` / `ICALP 2006`).
- API gaps: `zbMATH` returned `HTTP 502` on `AMM07` and `404` on `ADM04`; `OA filter=cites:` skipped (prior daily IP `429`); `1` `search_web` call returned empty error (`GenerateContent`), covered by targeted follow-ups; no Google Scholar / SpringerLink / ScienceDirect / IEEE Xplore full-text crawl.
