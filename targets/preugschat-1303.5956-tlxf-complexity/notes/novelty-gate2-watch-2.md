# Gate 2 Novelty Check (`watch-2`): `preugschat-1303.5956-tlxf-complexity`

- **Verdict:** **PASS** (no prior `PSPACE`-completeness proof for the `{X, F}`-fragment of LTL over $\omega$-words found; `watch-2` excluded from Gate 3 on this target)
- **UTC checked:** `2026-12-23T18:49:21Z` – `2026-12-23T18:52:00Z`
- **Target:** Sebastian Preugschat and Thomas Wilke, *"Effective Characterizations of Simple Fragments of Temporal Logic Using Carton–Michel Automata"*, `arXiv:1303.5956v1` (`cs.LO, cs.FL, cs.CC`), *Logical Methods in Computer Science* `9(2:8):1–22` (Jun 21, 2013, `doi:10.2168/LMCS-9(2:8)2013`, `https://lmcs.episciences.org/909`); conference precursor *FoSSaCS 2012* (`doi:10.1007/978-3-642-28729-9_9`).
- **Statement checked (verified verbatim in *LMCS* VoR PDF p. 21/22, Section 10, Open problem (1), matching `1303.5956v1.tex:1148–1156`):**
  > *"(1) Our lower and upper bounds for the complexity of the {X,F}-fragment don’t match. What is the exact complexity of this fragment?"*

## Local Dedup & Snapshot Sweep

- `ls -la targets/*1303.5956* targets/*preugschat* targets/*wilke* targets/*tlxf*`: only `targets/preugschat-1303.5956-tlxf-complexity`.
- `grep -nF "1303.5956" INDEX.md RESULTS.md`: `0` hits.
- `tools/isitsolved_watch.py query --no-fail "1303.5956" "Preugschat" "Wilke" "TL[X,F]" "LJ1"`: `1303.5956`, `Preugschat`, `LJ1` → `{}`; `Wilke` (`4` unrelated hits), `TL[X,F]` (`4` unrelated reports).
- `tools/novelty_grep.py "1303.5956" "Preugschat" "TL[X,F]" "LTL[X,F]" "locally J-trivial" "LJ1" "Kufleitner"`: `4` unrelated PGP signature lines.

## Mandatory Registries

- **`lefttosolve.com`** (`/api/problems?q=...`): `1303.5956` (`200`, `total=12`, fuzzy/unrelated); `Carton-Michel` (`200`, `59`, fuzzy/unrelated).
- **`hexagonmath.org`**: `1303.5956` (`200`, `0`), `Preugschat` (`200`, `0`).
- **`zenodo`**: `1303.5956` (`200`, `0`), `Preugschat` timed out (`-1`).
- **`hal`**: `"1303.5956"` (`200`, `0`), `"Carton-Michel" "temporal logic"` (`200`, `0`).
- **`datacite`**: `1303.5956` timed out (`-1`); `Preugschat` timed out (`-1`).
- **`figshare`** (API v2 POST): `1303.5956` (`200`, `n=5`, unrelated), `Effective Characterizations of Simple Fragments of Temporal Logic` (`200`, `n=0`).
- **`GitHub` REST API** (`search` remaining `10/10`): repos `"1303.5956"` (`200`, `0`); issues `"1303.5956"` (`200`, `0`); issues `Preugschat` (`200`, `3` — **all 3 inspected & unrelated**: `Canasta-DockerCompose#22`, `ansible-easy-vpn#234`, `wattpilot-HA#9`).

## Primary VoR PDF, Citation Graph & Web Checks

- ***LMCS* `9(2:8)2013` VoR PDF** (`https://lmcs.episciences.org/909/pdf`, 22 pp., `PDFKit`): p. 21/22 confirms Section 10 Open problem (1) verbatim.
- **`Crossref` & `OCv2`:**
  - `10.2168/LMCS-9(2:8)2013` (CR `cited=1`, `OCv2 n=1`): `10.1007/978-3-030-81508-0_15` (Viktor Henriksson & Manfred Kufleitner, *"Deciding $\mathrm{FO}^2$ Alternation for Automata over Finite and Infinite Words"*, *DLT 2021* — `NL`-completeness of $\mathrm{FO}^2$ alternation on Carton–Michel automata, distinct problem).
  - `10.1007/978-3-030-81508-0_15` (`OCv2 n=1`): `10.1142/s0129054123440021` (Henriksson & Kufleitner, *"Forbidden Patterns for $\mathrm{FO}^2$ Alternation Over Finite and Infinite Words"*, *IJFCS* 2023; `OCv2 n=0`).
  - `10.1007/978-3-642-28729-9_9` (*FoSSaCS 2012* precursor, CR `cited=1`, `OCv2 n=1`): `10.1007/978-3-319-02444-8_5` (Karmarkar, Joglekar, Chakraborty, *"Improved Upper and Lower Bounds for Büchi Disambiguation"*, *ATVA 2013* — state complexity of disambiguation, unrelated).
- **Web searches (`search_web`, 11 queries):** Checked `1303.5956`/`LMCS-9(2:8)2013`, `TL[X,F]`/`LTL[X,F]` `PSPACE-complete` (`Wilke`/`Kufleitner`/`Place`/`Zeitoun`), `Henriksson–Kufleitner` `DLT 2021`, `locally J-trivial`/`LJ_1`, `Preugschat` thesis (`macau.uni-kiel.de`), `Carton–Michel` locally testable `PSPACE`, `Kufleitner–Lauser`, `10.1007/978-3-642-28729-9_9`, `Karmarkar et al.`, `uni-stuttgart.de`, and `1701.01971` (Preugschat–Wilke, backward deterministic & weak alternating $\omega$-automata). **0 prior settlements of Open problem (1) found.**

## Near Misses

- **Henriksson & Kufleitner (*DLT 2021* / *IJFCS 2023*):** applies pattern-based `NL` algorithms to Carton–Michel automata for $\mathrm{FO}^2$ quantifier alternation hierarchies (distinct from the `{X, F}`-fragment / $\mathbf{LJ}_1$ local-testability condition).

## Disclosed Residuals

- **Potential `OCv2` undercount (priority for Gate 3):** both `LMCS'13` and `FoSSaCS'12` show only `1` citer each in `OCv2`/`CR`; re-check via `OpenAlex` (after `~2026-12-24T04:40Z` reset) and `Semantic Scholar`, plus `Kufleitner`, `Wilke`, `Place–Zeitoun`, and `Krebs–Straubing` 2013–2026 publication lists.
- **Unread full texts:** `Henriksson–Kufleitner` (*DLT 2021* arXiv preprint when `429` lifts; *IJFCS 2023*), `Karmarkar–Joglekar–Chakraborty` (*ATVA 2013*), and `Preugschat–Wilke` (`1701.01971`).
- **Timeouts / rate-limited / gated APIs (not bypassed):** `DataCite` (2× timeout), `Zenodo` (`Preugschat` timeout), `arXiv API` (`429`, held off), `OpenAlex` (`429`), `Semantic Scholar` (`429`), `DBLP` (Anubis PoW — skipped), `ECCC` (anti-bot — skipped), unauthenticated GitHub code search (`401`).
