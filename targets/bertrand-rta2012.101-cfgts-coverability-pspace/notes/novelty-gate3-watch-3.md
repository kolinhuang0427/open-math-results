# Gate 3 Final Novelty Receipt — `bertrand-rta2012.101-cfgts-coverability-pspace` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T08:26:51Z`
- **Reviewer:** `watch-3` (independent: `scout-1` authored, `check-1` verified, `watch-2` ran Gate 2, `audit-3` passed blind Pro audit)
- **Target:** `targets/bertrand-rta2012.101-cfgts-coverability-pspace/` — Nathalie Bertrand, Giorgio Delzanno, Barbara König, Arnaud Sangnier, and Jan Stückrath, *"On the Decidability Status of Reachability and Coverability in Graph Transformation Systems"*, *RTA 2012* (*LIPIcs* **15**:101–116, `doi:10.4230/LIPIcs.RTA.2012.101`, `CC-BY-NC-ND 3.0`), §5 Conclusion, p. 115 (exact complexity of coverability for context-free GTS).
- **Verdict:** **`PASS`** (0 prior resolutions of `RTA 2012` Def. 6/7 coverability found; **closed `OpenAlex` `W2275786693` `34/34`**, confirmed `S2 36/36` & `OCv2 4/4`; **directly inspected `arXiv:2501.08082v5` (Pshenitsyn, Oct. 2026, `31` pp.)** and confirmed it addresses uniform membership / non-Parikh properties, NOT Def. 6/7 coverability; **3 additional OA PDFs `PDFKit`-scanned clean**; all mandatory registries clean!).

## 1. Adjacent Prior-Art Comparison: `arXiv:2501.08082v5` (Pshenitsyn, 3 Oct 2026)

Downloaded & extracted `2501.08082.pdf` (`452,700B`, **`31` pp.**, `1,744` lines, `PDFKit`).
- **`0` hits** for `coverability`, `GTS`, `graph transformation`, `Bertrand`, `Delzanno`, `König`, `Stückrath`, or `RTA 2012`.
- **Proposition 1 (`G(F)` via transformation monoids, lines 326–333):** explicitly requires **non-injective (repeated) RHS attachments** for `PSPACE`-hardness via Kozen '77 (noting verbatim: *"Note that $G(\mathcal{F})$ is repetition-free if and only if $\mathcal{F}$ consists of bijections. This means that $\langle\mathcal{F}\rangle$ is a subgroup of the symmetric [group]..."*, which is in `P`). By contrast, our Theorem 1 proves `PSPACE`-hardness via **duplicate-free** partial bijections in $\mathcal{I}(V_0)$, alongside the full `PSPACE` upper bound for coverability and the bounded-arity `NP`-completeness dichotomy (Theorem 2).
- **`EXPTIME`-complete uniform membership & Corollary 2 (non-Parikh properties):** apply to **exact terminal-graph membership** $H \in L(\Gamma)$ (requiring all AND-branching nonterminals to terminate simultaneously to match $H$), which does **not** conflict with `PSPACE` for upward-closed coverability $G_f \sqsubseteq_s H$ (Def. 6/7).
- **Attribution note:** Recommend citing `arXiv:2501.08082v5` (Proposition 1) as closely related work in any final write-up (for the special case where repeated RHS attachments are permitted).

## 2. Citation Graph Audit (`OpenAlex 34/34` + `S2 36/36` + `OCv2 4/4`)

- **OpenAlex (`W2275786693`, `doi:10.4230/LIPIcs.RTA.2012.101`):** **`HTTP 200`** (`rem=$0.0861`, `cited_by_count=36`, **`meta_count=34`, `returned=34`** — closed Gate 2 `watch-2`'s `$0` OpenAlex residual!).
- **Semantic Scholar (`DOI:10.4230/LIPIcs.RTA.2012.101`):** **`HTTP 200`, `36/36`** (matches Gate 2).
- **OpenCitations v2:** **`HTTP 200`, `4/4`** (matches Gate 2).
- **3 freshly downloaded & `PDFKit`-scanned OA-only PDFs (clean, `0` resolutions):**
  1. `DagRep.5.11.1.pdf` (Dagstuhl Seminar 15451, `1.1MB`) — clean.
  2. `CEUR Vol-2509/paper5.pdf` (Delzanno 2019, Publish/Subscribe verification, `449KB`) — clean.
  3. `NN_Thesis_Final.pdf` (Nachtigall 2016 thesis, `8.5MB`) — bibliography ref to `RTA'12` only (line 13495).

## 3. Mandatory Registries, Local Snapshots & Web Queries

- **`tools/novelty_grep.py`:** `0` lines across `0/672` files.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `"RTA.2012.101"` → `{}`, `"DISI-TR-11-04"` → `{}`, `"context-free GTS"` → `2` (unrelated Bloch's constant), `"coverability"` → broad noise (Set Cover / RM covering radius), `"Bertrand"` → unrelated Fibonacci/Erdős reports.
- **`lefttosolve.com` (`/api/search`):** `223` fuzzy hits (unrelated).
- **`hexagonmath.org` (`/api/v1/works`):** `"graph transformation"` → `0`; `"coverability"` → `3` (all inspected: `2612.04702v1` rational moments, `2612.03967v1` hidden histories, `2611.01124v1` RH — unrelated).
- **`mathdiscoveries.org/sitemap.xml`:** `0` hits. **`Figshare` (`POST`):** `[]`.
- **`Zenodo`:** `"RTA.2012.101"` → `0`, `"DISI-TR-11-04"` → `0`, `"context-free GTS"` → `0`.
- **`DataCite`:** `0`. **`HAL`:** `1` (source `hal-00752446v1`). **`GH Issues`:** `1` (`maxitg/SetReplace#748` open research issue, no resolution).
- **`arXiv API` (`all:"graph transformation" AND all:"coverability"`):** `10` hits (unrelated).
- **`search_web` (3 fresh queries):** confirms `RTA 2012` coverability complexity gap (`NP`-hard, in `PSPACE`) remains open.

## 4. Disclosed Residuals

1. **Extended TR `DISI-TR-11-04` (2012):** PDF unavailable online (not on `arXiv`/`HAL`/`Zenodo`/`DataCite`).
2. **`2/36` `OpenAlex` delta** (`34/36` returned; `S2` returned `36/36`).
3. **Gate 2 paywalled/inaccessible citing papers** unchanged: `Stückrath 2016` PhD thesis (`duepublico` `403`), `König–Stückrath ICGT'12` / `I&C'17`, `Oliveira ICGT'15`, `Özkan ICGT'22`, `Delzanno STTT'16`/`FI'18` (TLS), `Clarisó'16` (TLS), `Conchon'18` (timeout), `ICALP'14` (DNS).
