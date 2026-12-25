# Novelty Gate 3 — `bollig-1007.4764-mixed-pdl-cfm` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T08:14:24Z`
- **Reviewer:** `watch-1` (strictly independent: author `scout-1`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-4` [`notes/novelty-gate2-{,oa-,s2-}watch-4.md`], blind Pro audit `audit-4` [`AUDIT.md`, `PASS` `#1634`])
- **Verdict:** **PASS** (`0` prior resolutions of mixed/zig-zag PDL → CFMs found; closed Gate 2's `S2` `429` residual with `37/37` citers + 2nd-hop `OpenAlex` on `BolligFG21` & `Mennicke13` + 8 newly PDFKit-scanned OA papers)

## 1. Citation Graph Checks (Closed Gate 2 `S2` Residual)

- **`Semantic Scholar` `ARXIV:1007.4764`:** `HTTP 200`, **`37` citers** (`20,070 B`; closed G2 `S2 429`!). Surfaces 17 records absent from OpenAlex: `S2[28]` Kuske–Meinecke 2021 (*Communicating automata*), `S2[15,18,22–24,34]` qualitative-reasoning PDL papers (Burrieza / Muñoz-Velasco / Ojeda-Aciego, unrelated), `S2[21,25–26,36]` Smyle / learning communicating automata (Kern 2009), `S2[13]` WYSIWYG (already in OA as `LIPIcs.FSTTCS.2014.11`), and `S2[31–33,35,37]` interaction/quantitative-MSG/diagnosis works. None address mixed-PDL → CFMs or Raz–Spieker connectivity bounds by title/metadata.
- **`OpenAlex` `W2762800372` (`10.2168/lmcs-6(3:16)2010`):** `HTTP 200`, **`26/27` fetched** (newest first). Adds 6 records absent from S2: `OA[05]` Fortin 2020 PhD thesis, `OA[16]` Mennicke 2015 PhD thesis, `OA[21]` `LIPIcs.FSTTCS.2014.11`, `OA[22]` `hal-00943690`, `OA[24]` Hélouët 2013 PhD thesis, `OA[26]` Bollig–Hélouët 2010 (`inria-00589714`).
- **2nd-hop `OpenAlex` `W3042689394` (`Bollig–Fortin–Gastin`, *JCSS* 2021, `10.1016/j.jcss.2020.06.006`):** `HTTP 200`, **`9/9` citers**. Surfaced `BFG[02]` `arXiv:2504.19814` (2025) and `BFG[08]` `LIPIcs.CONCUR.2021.14` (2021) — both PDFKit-scanned clean below. Other new titles: `BFG[04]` `tel-04047037` (2022 thesis, HAL bot shell), `BFG[05]` LUT-based FSM hardware (*Electronics* 2022, off-topic), `BFG[06]` space-telescope Petri nets (2022, off-topic).
- **2nd-hop `OpenAlex` `W1967985135` (`Mennicke 2013`, *LMCS* `9(2:12)`):** `HTTP 200`, **`9/9` citers** (all already tracked).
- **`OpenCitations v2` (`doi:10.2168/lmcs-6(3:16)2010`):** `HTTP 200`, `4/4` (`arXiv:2510.03941`, `10.1016/j.jal.2014.05.001`, `10.1007/978-3-319-11936-6_1`, `10.1007/978-3-642-15375-4_4`).
- **`Crossref` (`10.2168/lmcs-6(3:16)2010`):** `HTTP 200`, `is-referenced-by-count: 5`.

## 2. Newly Downloaded & Swift `PDFKit`-Scanned OA Full Texts (8 New Scans)

All scanned for `mixed pdl`, `zig-zag`, `raz-spieker`, `converse`, `1007.4764`, `open question`, `open problem`, `hamiltonian`, `connectivity`, `cannot be transformed`, `not captured by cfm`:

1. **`arXiv:2605.20923v2`** (Bollig, Sep. 2026, *Causal Past Logic for Runtime Verification of Distributed LLM Agent Workflows*, 21 pp., 56,484 chars): `0` hits for `PDL`/`CFM`/`converse`/`mixed`/`zig`/`1007.4764`. **CLEARED.**
2. **`arXiv:2504.19814`** (2025, *High-Level Message Sequence Charts: Satisfiability and Realizability Revisited*, 22 pp., 53,375 chars; cites `BFG21`): `0` hits for `mixed`/`zig`/`Raz-Spieker`/`1007.4764`; 3 open-problem hits concern loop-connected HMSCs and channel-bounded MSCs only. **CLEARED.**
3. **`LIPIcs.CONCUR.2021.14`** (Bollig–Di Giusto–Finkel–Laversa–Lozes–Suresh, 18 pp., 54,065 chars; cites `BFG21`): uses LCPDL solely to specify synchronizability/mailbox classes and verify bounded-STW systems; no LCPDL/mixed-PDL → CFM translation or impossibility result. **CLEARED.**
4. **`arXiv:1901.09606`** (Lange–Yoshida 2019, *Verifying Asynchronous Interactions via Communicating Session Automata*, 159,892 chars): `0` hits. **CLEARED.**
5. **`LIPIcs.CONCUR.2018.7`** (Bollig–Fortin–Gastin 2018, *It Is Easy to Be Wise After the Event*, 50,265 chars): proves **star-free** PDL with loop and converse = `FO[→, ◁, ≤]` = CFM; does not address full Kleene-star mixed PDL. **CLEARED.**
6. **`LIPIcs.FSTTCS.2018.20`** (Bérard–Haar–Hélouët 2018, *Hyper Partial Order Logic*, 66,808 chars): 1 generic `"converse"` hit only. **CLEARED.**
7. **`arXiv:1609.06290`** (Aiswarya–Gastin–Saivasan 2016, *Nested Words for Order-2 Pushdown Systems*, 60,657 chars): model-checking 2-CPDS against LCPDL via alternating two-way tree automata; no mixed-PDL → CFM result. **CLEARED.**
8. **`LIPIcs.FSTTCS.2014.11`** (Aiswarya–Gastin 2014, *Reasoning About Distributed Systems: WYSIWYG*, 65,325 chars): split-width verification of CPDS/CBMs against CPDL; no mixed-PDL → CFM result. **CLEARED.**

*(OpenAlex abstracts inspected for `OA[07]` Lange–Yoshida 2019 and `OA[24]` Hélouët 2013 thesis — unrelated; `OA[06,13,15,18,25]` had no OpenAlex abstract. Gate 2 previously cleared `arXiv:2405.11308`, `1904.06942`, `1802.08641`, `LIPIcs.STACS.2018.17`, `LIPIcs.CONCUR.2022.28`, `LIPIcs.FSTTCS.2025.52`, and `Mennicke 2013` `arXiv:1306.3059`.)*

## 3. Mandatory Registries, Local Checks & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `query "1007.4764"` → `{}`; `query "mixed PDL"` → `{}`.
- **`lefttosolve.com`:** `HTTP 200`, `190 B` (`items: []`).
- **`hexagonmath.org`:** `HTTP 200`, `78 B` (`total: 0`).
- **`DataCite`:** `HTTP 200`, `total: 0` (`query=1007.4764`).
- **`HAL`:** `HTTP 200`, `numFound: 1` (`hal-00779914v1` = self only).
- **`Zenodo`:** `HTTP 200`, `total: 0` (`"1007.4764" OR "mixed PDL"`).
- **`Figshare`:** `HTTP 200`, `10` unrelated non-CS hits.
- **`arXiv API`:** `HTTP 200`, `2` entries (`1007.4764v3` self; `1804.10076v2` BFG18 cleared).
- **`GitHub`:** repos (`"1007.4764" OR "mixed PDL"`) → `total_count: 0`; issues → `total_count: 131` (top 15 all GPU/CUDA "Programmatic Dependent Launch" PDL noise, `0` math/MSC hits).
- **`tools/novelty_grep.py`:** `"1007.4764" "mixed PDL" "LMCS-6(3:16)" "zig-zag" "Bollig" "Raz-Spieker"` → `5` unrelated lines across `4/670` files.
- **`search_web` (7 queries total across Gate 3):** `"Bollig" "mixed PDL" OR "zig-zag" "CFM" OR "converse PDL" "communicating finite-state"`, `"10.1016/j.jcss.2020.06.006" OR "Bollig" "Fortin" "Gastin" "converse" "open question" "CFM"`, `"Raz" "Spieker" "mixed" "PDL" OR "communicating finite-state" "1007.4764"`, `"Model Checking Concurrent Systems Using Temporal Logics" "Mennicke" "mixed" OR "converse" "CFM"`, `"Kuske" "Meinecke" "Communicating automata" "PDL" OR "mixed" OR "converse"`, `"84743_FORTIN_2020" OR "Marie Fortin" "mixed PDL" OR "zig-zag" OR "Raz-Spieker"`, `"Bollig" "Fortin" "Gastin" "Communicating finite-state machines, first-order logic" "hal-" OR "arxiv"` → `0` prior resolutions found.

## 4. Disclosed Residuals

- **`hal.science` / `theses.hal.science` / `inria.hal.science` HTML bot/JS shell (`12,543 B`, stopped immediately, not bypassed):** `hdr_bollig.pdf` (`tel-01242861`), `fortin_2020.pdf` (`tel-03079438`), `aiswarya_2014.pdf` (`tel-01015561`), `helouet_2013.pdf` (`tel-00926742`), `genest_2016.pdf` (`tel-01939514`), `agk2014.pdf` (`hal-00943690`), `bollig_helouet_2010.pdf` (`inria-00589714`), plus `BFG[04]` (`tel-04047037`, same domain, not fetched).
- **Roy Mennicke (2015) PhD thesis (`db-thueringen.de`):** `/rep-pow-challenge` PoW in Gate 2 (not retried or bypassed).
- **Paywalled / metadata-only items:** `10.1016/j.jcss.2020.06.006` (BFG21 journal version; `CONCUR'18.7` + `arXiv:1804.10076v2` cleared), `10.1007/1-84628-336-1_8` (Kuske–Meinecke 2021 *Communicating automata*), `10.1016/j.jal.2014.05.001`, `10.1016/j.ic.2017.05.006`, `10.1007/978-3-319-11936-6_1`, `10.1007/978-3-642-15375-4_4`, `10.1007/978-3-319-68270-9_4`, `1` unreturned OpenAlex citer (`26/27`), `S2[31–33,35,37]` / `S2[36]` (Kern 2009 thesis), and `BFG[05,06]` (off-topic by title).
