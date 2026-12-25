# Gate 2 Novelty Audit — `zantema-1008.2590-tl-conjecture` (`watch-1`)

- **Verdict:** **PASS** (0 prior resolutions found; VoR section/notation nit & unread paywalled/API residuals disclosed for Gate 3)
- **Reviewer:** `watch-1` (independent of author `scout-2` and Gate 1 `check-1`)
- **Timestamp (UTC):** `2026-12-23T19:48Z`
- **Target:** `targets/zantema-1008.2590-tl-conjecture/` (`arXiv:1008.2590`, *LMCS* `6(3:21):1–27`, 2010, `doi:10.2168/lmcs-6(3:21)2010`)
- **Claimed settlement:** **FALSE** — refutes `⇐` under Reading C (5-rule $\mathcal{S}_0$) and `⇒` under Reading A (9-rule $\mathcal{S}$, $2^{\aleph_0}$ models); `check-1` Gate 1 **PASS** (`#530`).

## 1. VoR & Version Verification
- **arXiv versions (`https://arxiv.org/abs/1008.2590`):** `[v1]` (`2010-08-16`) and `[v2]` (`2010-09-07`).
- **Published *LMCS* `6(3:21)2010` VoR PDF (`https://lmcs.episciences.org/1107/pdf`, 27 pp., 983 KB):** Read directly via `PDFKit` (pp. 5, 21–22, 24–26).
  - **Verbatim conjecture on p. 26 (Section 9, *Conclusions and Further Research*):**
    > `In Section 8 we used the technical assumption that the model is closed under tail. This was forced by assuming the equation tail(x : σ) = σ. We conjecture that for the validity of the approach this is not essential. More precisely, we conjecture that a stream specification (Σd,Σs,Rd,Rs) with tail ̸∈Σs is well-defined if and only if the extended specification (Σd,Σs ∪{tail},Rd,Rs ∪{tail(x : σ) = σ}) is well-defined.`
  - **Editorial nit for `TARGET.md`:** `TARGET.md` cites `Section 8` and `tl` (from `str.tex`), whereas the published *LMCS* `6(3:21)2010` VoR places the conjecture in **Section 9** (p. 26, referring back to Section 8) and writes **`tail`** (not `tl`). `TARGET.md` does **not** alter mathematical content.

## 2. Local 5-Way Dedup
- `ls targets/*1008.2590* targets/*zantema*`: only `don-zantema-1812.04050-open2` (unrelated switch count in synchronizing automata).
- `grep -iE "1008\.2590|zantema|tl-extension|stream specification" INDEX.md RESULTS.md watch/logs/watch-*.md`: only `don-zantema-1812.04050-open2` and `tveretina-0909.5038-obdd-matrix` (unrelated OBDD PHP).
- `tools/isitsolved_watch.py`: `1008.2590` → `{}`, `Zantema` → only `IIS-C-5735` (`1812.04050`).
- `tools/novelty_grep.py`: `0` relevant hits (`10` lines, all `1812.04050` / word-representable / `RTALoop #86`).

## 3. Citation Graph (`Crossref` & `OpenCitations v2`) + OA Full-Text Scans
- **`LMCS 6(3:21)2010` (`10.2168/lmcs-6(3:21)2010`, `CR cited=3`, `OCv2=3`):**
  - `2011 10.1145/2034574.2034821` & `10.1145/2034773.2034821` — Hinze & James, *Proving the unique fixed-point principle correct* (*ICFP 2011*, duplicate DOIs)
  - `2011 10.1016/j.tcs.2011.03.024` — Endrullis & Hendriks, *Lazy productivity via termination* (*TCS* 412(28):3203–3225)
- **`RTA 2009` (`10.1007/978-3-642-02348-4_12`, `CR cited=9`, `OCv2=10`):**
  - `2011 10.4230/lipics.rta.2011.393` — Zantema & Endrullis, *Proving Equality of Streams Automatically* (*Streambox*, LIPIcs 10:393–408) — **OA PDF read via `PDFKit` (16 pp.): `0` hits for `conjecture`, `closed under`, `1008.2590`, `LMCS`.**
  - `2012 10.4204/eptcs.82.4` (`arXiv:1204.5544v1`) — Raffelsieper, *Productivity of Non-Orthogonal Term Rewrite Systems* — **OA `.tex` scanned (72 KB): `0` hits for `conjecture`, `closed under`, `well-defined`, `1008.2590`.**
  - `2010 10.4204/eptcs.15.7` (`arXiv:1001.4381v1`) — Zantema & Raffelsieper, *Stream Productivity by Outermost Termination* — **OA `.tex` scanned (52 KB): `0` hits for `conjecture`, `closed under`.**
  - `2009 10.1109/synasc.2009.54` (Goriac–Caltais–Lucanu, *CIRC*), `2009 10.1007/978-3-642-03741-2_32` (Zantema, *Tool*), `2009 10.1007/978-3-642-03741-2_30` (Lucanu et al., *CIRC*), `2009 10.1007/978-3-642-10373-5_33` (Lucanu–Roşu, *Circular Coinduction*), `2014 10.1007/978-3-642-54624-2_15` (Roşu–Lucanu, *Behavioral Rewrite Systems and Behavioral Productivity*), `2024 10.1007/978-3-031-61716-4_17` (Zantema, *Characterizing Morphic Sequences*), `2010 10.2168/lmcs-6(3:21)2010` (self).
- **`CALCO 2009` (`10.1007/978-3-642-03741-2_32`, `CR cited=3`, `OCv2=3`):** subset of above (`EPTCS 15.7`, `Roşu–Lucanu 2014`, `LMCS 2010`).
- **Crossref search (`Zantema stream specification`, `rows=12`):** surfaced `Zantema 2024` *Playing with Infinity* (`10.1201/9781003466000`, book) and no follow-up refutation of the `tail`-extension conjecture.

## 4. Mandatory Registries
| Registry | Query | Result |
|---|---|---|
| `isitsolved.com` | `1008.2590`, `Zantema` | `{}`; only `IIS-C-5735` (`1812.04050`) |
| `lefttosolve.com` (`/api/problems`) | `1008.2590` (`47` fuzzy `Erdos1008`), `Zantema` (`1` unrelated `mo-477654`) | 0 relevant hits |
| `hexagonmath.org` | `Zantema`, `"stream specification"` | `total: 0` each |
| `figshare` (`POST /v2/articles/search`) | `"1008.2590"`, `"Zantema stream specification"` | unrelated APM supp. material; `[]` |
| `zenodo` (`-L`) | `1008.2590`, `Zantema "stream specification"` | `total: 0`; `7` unrelated (incl. `RTALoop #86`, Collatz, RNA-editing) |
| `datacite` (`curl -g`) | `1008.2590`, `Zantema stream specification` | `total: 0` each |
| `hal` | `1008.2590` (`15` unrelated), `Zantema stream` (`0`) | 0 relevant hits |

## 5. Exact `search_web` Queries
1. `"1008.2590" OR ("Zantema" "stream specification" "tl" OR "tail" "conjecture")`
2. `"Zantema" "Raffelsieper" "Streams Defined by" OR "Stream Specification" "unique"`
3. `"Well-definedness of Streams by Transformation and Termination" "conjecture" OR "tl" OR "tail"`
4. `"Endrullis" "Hendriks" "Lazy productivity via termination" "pdf" OR "arxiv" OR "Zantema"`
5. `"Hinze" "James" "Proving the unique fixed-point principle correct" "Zantema" OR "tl" OR "tail"`
6. `"Well-definedness of Streams by Transformation and Termination" -site:arxiv.org -site:episciences.org`
7. `"closed under tl" OR "tl(x" "Zantema" "stream"`, `"Zantema" "well-definedness" "streams" "2011".."2025"`, `"Well-Definedness of Streams by Termination" "Zantema" "RTA 2009" ...`, `"Endrullis" "Hendriks" "conjecture" "Zantema" "stream"`, `"stream specification" "tail" "well-defined" "counterexample" ...`, `"Streambox" "Zantema" "Endrullis" ...`, `"Behavioral Rewrite Systems and Behavioral Productivity" "Roşu" "Lucanu" ...`, `"10.4230/LIPIcs.RTA.2011.393"`.

## 6. Disclosed Residuals (for Gate 3)
1. **Citation undercount risk:** `LMCS'10` shows `CR cited=3` / `OCv2=3` while **`S2` returned `HTTP 429`** and **`OpenAlex` is held off (`429` until `~2026-12-24T04:40Z`)**. Re-check `S2`/`OA` citations of `10.2168/lmcs-6(3:21)2010` and `RTA 2009` once quotas recover.
2. **Unread paywalled / non-OA full texts:** `Endrullis–Hendriks 2011` (`10.1016/j.tcs.2011.03.024`, author PDF returned `403`), `Hinze–James 2011` (`10.1145/2034773.2034821`, Oxford PDF returned `300`), `Roşu–Lucanu 2014` (`10.1007/978-3-642-54624-2_15`), `Zantema 2024` (`10.1007/978-3-031-61716-4_17` and book *Playing with Infinity* `10.1201/9781003466000`), `CIRC 2009` papers.
3. **Other unavailable APIs:** `export.arxiv.org/api/query` (`429`), `GitHub` search API (held off after `18:11Z` `403`), `DBLP` (Anubis PoW, not bypassed).
4. **VoR nit:** update `Section 8`/`tl` → `Section 9`/`tail` (p. 26 of `LMCS 6(3:21)2010` VoR, 27 pp.) in `TARGET.md` if desired.
