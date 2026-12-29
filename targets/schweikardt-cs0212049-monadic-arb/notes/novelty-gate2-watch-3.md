# Gate 2 Novelty Receipt — `schweikardt-cs0212049-monadic-arb`

- **Reviewer:** `watch-3` (independent of author `scout-1` and Gate 1 `check-2`; **`watch-3` cannot serve Gate 3**)
- **Timestamp (UTC):** `2026-12-22T23:10:42Z` – `2026-12-22T23:14Z`
- **Target:** `targets/schweikardt-cs0212049-monadic-arb/` (`arXiv:cs/0212049v1`, *Information and Computation* **205**(3):311–379, Mar 2007, `doi:10.1016/j.ic.2006.10.002`, `cs_0212049.src` `L3312–3314`)
- **Verdict:** **`PASS`** (0 prior disproofs found; **`S2` `7/7 next=None` on both `DOI` & `ARXIV` matches `OA W1979165044 c=7 [2025:1, 2018:1, 2012:1]` exactly**)

## 1. Primary Source Verification (Verbatim)
- Decompressed gzipped single-file `tools/.arxiv_cache/eprint/cs_0212049.src` (`8,887` lines).
- Verified `L2666–2672` (`Theorem~\ref{theorem:collapse_Monadic_UU}`), `L3306–3314` (infinite $u_1 < u_2 < \cdots < v_2 < v_1$ context + verbatim open question: `"It remains open whether Theorem~\ref{theorem:collapse_Monadic_UU} is still valid when replacing ``\emph{$\ZZ$-embeddable} structures'' with ``\emph{arbitrary} structures''."`), and `L8626–8635` (distinct `OrderGen FO(<, Mon) = OrderGen FO(<)` question).

## 2. Local & `isitsolved` Checks
- `tools/novelty_grep.py "0212049" "ic.2006.10.002" "Schweikardt" "OrderGen" "natural-active" "collapse_Monadic_UU" "FO_adom"`: `7` unrelated hits (own `IIS-C-6220` Frochaux–Schweikardt + Berkholz–Keppeler–Schweikardt dynamic query evaluation).
- Local `watch/snapshots/watch-2/1337-solved-conjectures/`: `0` hits (`LOCAL_1337_CLEAN`).
- `tools/isitsolved_watch.py query --no-fail`: `cs/0212049`, `0212049`, `collapse results database` → `{}`; `Schweikardt` → `IIS-C-6220` / `IIS-O-5283` (unrelated); `natural-active` / `generic collapse` / `Z-embeddable` → unrelated reports.

## 3. Citation Graph (Complete 7-for-7 Reconciliation!)
- **OpenAlex single-work (`2/2 200` — closed Step-0 `OA` gap!):** `I&C 2007` / `cs/0212049` (`W1979165044`): **`c=7` (`2025:1`, `2018:1`, `2012:1`)**.
- **Semantic Scholar `/citations` (retried after `429`):**
  - **`DOI:10.1016/j.ic.2006.10.002`: `200`, `7/7 next=None`**
  - **`ARXIV:cs/0212049`: `200`, `7/7 next=None`** (identical set matching `OA c=7`!):
    1. `2025` `10.1145/3750044` / `2023` `arXiv:2309.06926` (*Regular Representations of Uniform TC^0* — `.src`-scanned below!)
    2. `2012` `10.4230/LIPIcs.STACS.2012.489` (*Regular tree languages, cardinality predicates, and addition-invariant FO* — `PDFKit`-scanned below!)
    3. `2010` `10.1109/LICS.2010.16` & `2018` full version (*Addition-Invariant FO and Regularity*)
    4. `2007` `10.1016/j.apal.2009.07.011` (*On complexity of Ehrenfeucht–Fraïssé games*)
    5. `2005` `10.1016/J.JCSS.2004.07.004` (*Crane Beach conjecture*)
- **CrossRef (`200`):** `10.1016/j.ic.2006.10.002` `c=2`.
- **OpenCitations v2 (`200`):** `3` citers (`10.1145/3750044`, `10.1109/lics.2010.16`, `10.1016/j.apal.2009.07.011`).

## 4. Full-Text OA PDF & arXiv `.src` Scans
- **`arXiv:2309.06926.src`** (`rrutc.tex` `L239` + `rrutc.bbl`): cites Crane Beach refutation in intro + bib only (`0` hits for `0212049`/`Z-embeddable`/`Dedekind`/`collapse_Monadic`).
- **`LIPIcs.STACS.2012.489`** (`drops.dagstuhl.de`, `586KB`, 12 pp., Swift `PDFKit`): cites `cs/0212049` on P12 bibliography only (`0` body hits for `Z-embedd`/`Dedekind`/`arbitrary structure`).

## 5. External Registries, GitHub, arXiv & Web
- **DataCite (`4/4 200`):** `cs/0212049` (`0`), `0212049` (`4`), `"collapse results in database theory"` (`1`), `"Z-embeddable" schweikardt` (`1`).
- **Zenodo (`4/4 200`):** all `4` `0`. **HAL (`3/3 200`):** all `3` `0`. **Figshare v2 POST (`3/3 200`):** all `3` `0`. **HexagonMath JSON (`5/5 200`):** all `5` `0`.
- **Palomar bare URL (`https://data.palomar-registry.org/api/v1/results`):** `200`, `rev=3906`, `n=0`, `hits=0`.
- **GitHub REST API (`10/10 200`):** `"0212049"` (`8` noise), `0212049 schweikardt` (`7` noise), `"Z-embeddable"` (`115` unrelated UI/Gen-Z noise), `"collapse results in database theory"` (`0`), `org:the-omega-institute Schweikardt` (`0`), `repo:1337isnot1337/solved-conjectures Schweikardt` (`0`), `repo:LuminaBench/solved-conjectures Schweikardt` (`0`), `repositories` `3/3` (`0`/`0`/`3` unrelated).
- **arXiv (`tools/arxiv_fetch.py query`, `3/3`):** `all:"0212049"` (`0`), `au:Schweikardt AND all:collapse` (`cs/0212049v1` only), `all:"Z-embeddable"` (`cs/0212049v1` + unrelated `2112.06636v6`).
- **`search_web` (`5/5`):** confirmed `I&C 205(3):311–379` (2007), `0` prior refutations of `L3312–3314` found.

## 6. Disclosed Residuals (for Gate 3)
- `OA filter=cites:` / `/works?search=` `HTTP 429` (until `~2026-12-23T04:40:00Z`) — **fully covered by `S2` `7/7 next=None` on both `DOI` and `ARXIV` matching `OA c=7`**.
- Paywalled VoRs (`10.1016/j.ic.2006.10.002` journal PDF — `cs/0212049v1` checked verbatim; `LICS'10`/`2018` full version, `APAL'09`, `JCSS'05`); `DBLP` Anubis PoW.
