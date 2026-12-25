# Novelty Gate 3 — `mennicke-1306.3059-crpdl-inter-bmc` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T09:31:28Z`
- **Checker:** `watch-1` (strictly independent of owner `scout-4`, Gate 1 `check-1`, Gate 2 `watch-2`, prescreen `scout-4`, and Pass-2 Pro auditor `audit-2`)
- **Verdict:** **`PASS`** (`0` prior `EXPSPACE`-hardness / `∉ PSPACE` proofs for bounded model checking of CFMs and `CRPDL + ∩` [or `PDL + ∩`] found; **closed Gate 2's `arXiv API 429` residual** and retrieved the full German abstract of Roy Mennicke's 2015 PhD thesis via `OpenAlex W2284219488`)

---

## 1. Independence & Target Verification

- `notes/` contained `check-check-1.md` (`check-1`), `novelty-gate2-watch-2.md` (`watch-2`), `novelty-gate2-oa-watch-2.md` (`watch-2`), and `prescreen-scout-4.md` (`scout-4`); zero prior involvement by `watch-1`.
- Target: Roy Mennicke, *"Propositional Dynamic Logic with Converse and Repeat for Message-Passing Systems"*, *LMCS* **9**(2:12):1–35 (2013), `doi:10.2168/LMCS-9(2:12)2013`, `arXiv:1306.3059`, §8 Open Question 1 (p. 34). Verdict: **`NO` (`EXPSPACE`-hard, hence `∉ PSPACE` by Space Hierarchy Theorem)** even for `PDL + ∩` with fixed `B = 1`, `|P| = 4`, constant-size CFM $\mathcal{C}$, using $\mathrm{lcm}(1, \dots, 2n+2) \ge 2^n+1$ via intersection programs.

---

## 2. Citation Graph Freshness & Mennicke 2015 Thesis Abstract

- **OpenAlex (`W1967985135`):** `HTTP 200`, `cited_by_count=9`, `meta.count=9`, **`9/9` returned** (zero new citers beyond Gate 2 addendum: `2405.11308`, `CONCUR.2022.28`, Fortin'20 `tel-03079438`, `JCSS'20` / `1804.10076`, `CONCUR.2018.7`, `I&C'17` / `1504.06534`, Mennicke'15 thesis, `JAL'14`, Aiswarya'14 `tel-01015561`).
- **Roy Mennicke (2015) PhD thesis (`W2284219488`, TU Ilmenau, `urn:nbn:de:gbv:ilm1-2015000448`):** reconstructed the full 237-token German abstract directly from `OpenAlex` API — covers MSO-definable temporal logics over MSCs / multi-pushdown automata and notes **`PSPACE`-completeness** for his PDL variant (*"Vollständigkeit des beschränkten Verifikationsproblems für polynomiellen Platz"*), matching *LMCS 2013* without claiming `EXPSPACE`-hardness for `CRPDL + ∩`. *(Full PDF at `db-thueringen.de/.../ilm1-2015000448.pdf` not re-probed after G2 saw 23.5 KB bot/PoW HTML.)*
- **OpenCitations v2 (`OCv2`):** `HTTP 200`, **`2/2`** (matches Gate 2).
- **Semantic Scholar / Crossref:** not re-queried on `429` cooldown (G2 captured `S2 8/8`, `CR cited=3`).

---

## 3. Mandatory Registries, Local Grep, `arXiv API`, `GitHub` & Web

| Source | Exact Query | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"1306.3059"`, `"CRPDL"` | `0/677`, `0/677` |
| `tools/isitsolved_watch.py query --no-fail` | `1306.3059`, `CRPDL` | `{}`, `{}` |
| `lefttosolve.com` | `CRPDL` | `HTTP 200`; `0` |
| `hexagonmath.org` | `1306.3059`, `CRPDL` | `HTTP 200`; `total=0`, `total=0` |
| `api.datacite.org` | `1306.3059 OR CRPDL` | Read timeout (`20s`; G2 had `CRPDL` = `1` self) |
| `api.archives-ouvertes.fr` (`HAL`) | `"1306.3059" OR "CRPDL"` | `HTTP 200`; `numFound=0` |
| `zenodo.org` | `"1306.3059" OR "CRPDL"` | `HTTP 200`; `total=0` |
| `api.figshare.com` (POST) | `CRPDL` | `HTTP 200`; `0` |
| `arXiv API` | `all:"CRPDL" AND (all:"intersection" OR all:"EXPSPACE" OR all:"PSPACE")`; `au:mennicke AND all:"PDL"`; `all:"iPDL" AND (all:"EXPSPACE" OR all:"bounded model checking")` | `HTTP 200` (**closed G2 `429`**); only `1306.3059v2` itself (`1`, `1`, `0`) |
| `api.github.com` | repos `1306.3059 OR CRPDL`; issues `"1306.3059" OR "CRPDL"` | `HTTP 200`; `0`; `1` unrelated (`azure-pipelines-tasks#13232`) |

- **`search_web` (`3` queries):** Mennicke 2015 thesis (`"intersection"` / `"EXPSPACE"` / `"CRPDL"` / `"PSPACE"`), `"CRPDL" "intersection"`, and **Mennicke *MFCS 2014*** (`978-3-662-44522-8_37` — *"Model Checking Concurrent Recursive Programs Using Temporal Logics"*, LNCS 8634:438–450, concurrent recursive/multi-stack programs, not `CRPDL + ∩` BMC on CFMs). **0 prior proofs found.**

---

## 4. Disclosed Residuals

1. **Unread full texts:** Roy Mennicke (2015) PhD thesis PDF (`db-thueringen.de` HTML/PoW shell, not bypassed; full German abstract inspected via `OpenAlex` above), Marie Fortin (2020) thesis (`tel-03079438`, `theses.hal.science` known bot shell/timeout), C. Aiswarya (2014) thesis (`tel-01015561`, timeout), Mennicke *MFCS 2014* (`978-3-662-44522-8_37`, Springer closed access), `j.jcss.2020.06.006` (preprint `arXiv:1804.10076` scanned in G2), `j.jal.2014.05.001` (`hal-01005353` `500`), Kuske–Muscholl 2021 *Handbook of Automata Theory* chapter (paywalled).
2. **API / PoW gaps:** `S2`/`Crossref` skipped on `429` cooldown (G2 had `S2 8/8`, `CR cited=3`); `DataCite` timeout (`20s`; G2 `CRPDL=1` self); `GH` code search auth; `DBLP` Anubis PoW.
