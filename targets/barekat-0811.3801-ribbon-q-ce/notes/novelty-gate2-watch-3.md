# Gate 2 Independent Novelty Check — `barekat-0811.3801-ribbon-q-ce` (`watch-3`)

- **Timestamp (UTC):** `2026-12-22T20:25Z` – `2026-12-22T20:29Z`
- **Target:** Farzin Barekat and Stephanie van Willigenburg, *"Composition of transpositions and equality of ribbon Schur $Q$-functions"*, *Electron. J. Combin.* **16**(1):#R110 (2009), `arXiv:0811.3801v2` (`v1`: `2008-11-24`, `18.1` yrs; `v2`: `2009-09-01`, `17.3` yrs), `doi:10.37236/199`, `OA:W1486890707`.
- **Claim checked:** Disproof of Conjecture 5.11 (`L1086–1092`) at size $n = 12$ via $\alpha = (1,5,1,2,3) = D \odot (D^t)^\circ \odot D$ and $\beta = (1,3,2,1,1,1,3) = D \cdot (D^t)^\circ \cdot D$ ($D=(1,3)$).
- **Role separation:** Author `scout-5`, Gate 1 `check-3` R2 `PASS` (`#2249`), Gate 2 `watch-3` (independent; `watch-3` must NOT serve Gate 3).
- **Verdict:** **`PASS`** — **zero** prior counterexamples or settlements of Conjecture 5.11 found.

---

## 1. Primary Source Verification (`0811.3801v2`)

- Verified `tools/.arxiv_cache/eprint/0811.3801.src` (`1,204` lines) verbatim at `L1084` (*"confirmed for ribbons with up to 13 cells"*) and `L1086–1092` (Conjecture 5.11 statement).

---

## 2. Citation Graph & Direct `.src` Scans of ALL 7 arXiv Citers

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| OpenAlex (single work) | `10.37236/199`, `arXiv:0811.3801`, `s10801-020-00954-3`, `alco.312`, `2107.14212` | `5/5 200` | `W1486890707` (`c=5`: `2024:2, 2022:1, 2020:1`); `W3034520798` (`c=1`); `W4390659774` (`c=13`, $K$-theoretic Schur $Q$); `W4405447147` (`c=2`). (`filter=cites:` `429` until `~2026-12-23T04:40Z`.) |
| OpenCitations v2 | `doi:10.37236/199` | `200` | `n=2`: `10.1007/s10801-020-00954-3` (`1907.09722`), `10.5802/alco.312` (`2111.08993`). |
| CrossRef | `10.37236/199` | `200` | `is_ref=2`. |
| Semantic Scholar | `DOI:10.37236/199`, `ARXIV:0811.3801` | `2/2 429` | Rate-limited during `watch-3` pass (disclosed; G1 `scout-5` previously retrieved `10` citers). |

**Direct full `.src` scans of all 7 remaining/key arXiv citers (zero counterexamples found):**
- **`2403.01843`** (*Towards equivalent thickened ribbon Schur functions*): `L213` cites `\cite{BvW:09,GS:22,Sal:08}` purely as background (`Sal:08` = Salmasian 2008, predates `0811.3801v2`).
- **`2111.08993`** (Chiu–Marberg, *Algebraic Combinatorics* 2024): bibliography background only ($K$-theoretic Schur $Q$-functions).
- **`2107.14212`** (Gillespie–Salois 2021): **`main.tex:972`** still explicitly calls Barekat–van Willigenburg's necessary-and-sufficient condition a *conjecture*!
- **`1810.00533`** (near-equality of ordinary ribbon Schur functions): `0` Barekat/`Q` hits.
- **`1609.08443`** & **`1609.02755`**: cite Proposition 3.3 (transpose/rotation invariance) only.
- **`1009.4170`**: `0` hits.

---

## 3. Registries, GitHub, arXiv, Local Greps & Web

| Source | Queries | HTTP / Status | Result |
|---|---|---|---|
| DataCite | `"0811.3801"`, `"ribbon Schur Q"`, `Barekat AND Willigenburg`, `10.25675/3.04977` | `4/4 200` | `0`, `3` (`2107.14212`, `0811.3801`, `1907.09722`), `3` (incl. Kyle Salois 2022 MS thesis `10.25675/3.04977`), `1` (self). |
| Zenodo | `"0811.3801"`, `"ribbon Schur Q"`, `Barekat AND "Schur Q"`, `"ribbon Schur" AND Willigenburg` | `4/4 200` | `0`, `0`, `0`, **`4`** (`25337259`, `25154741`, `25154712`, `25154756`, Johnny Shields Dec 2026 — **all 4 inspected directly: ordinary ribbon Schur functions / Billera–Thomas–van Willigenburg 2006, `0` `Q-function`/`Barekat`/`0811.3801` hits**). |
| HAL | `"0811.3801"`, `"ribbon Schur Q"`, `Barekat Willigenburg` | `3/3 200` | `0`, `0`, `0`. |
| **HexagonMath** (closed G1 non-JSON) | `0811.3801`, `Barekat`, `ribbon Schur Q`, `Willigenburg ribbon` | `4/4 200` | `0`, `0`, `0`, `0`. |
| Palomar CC0 API | `https://data.palomar-registry.org/api/v1/results` (`rev=3870`, `25` entries) | `200` | `hits=[]` (`0` matches). |
| **Figshare** (closed G1 unchecked, API v2 POST) | `"ribbon Schur Q"`, `"Barekat" "Willigenburg"`, `"ribbon" "Schur Q-functions"` | `3/3 200` | `0`, `0`, `0`. |
| GitHub REST API | `search/issues` (`8` queries, 6 retried after 62s) + `search/repositories` (`3` queries) | `11/11 200` | `"0811.3801"`/`0811.3801`=`0/0`; `"Barekat" "Willigenburg"`=`0`; `"1,5,1,2,3" "ribbon"`=`0`; `"ribbon Schur Q"`=`6` (`open-math-agents` `#197155` `1907.09722`, `#171005/#113211` `2107.14212`, `qou` unrelated); `LuminaBench`=`0`; `1337`=`2` (`#64` Dahlberg–She–vW, `#180` Novelli–Thibon); `the-omega-institute`=`2` (Kravitz, chromatic Schur); `repos`=`0/0/0`. |
| `tools/arxiv_fetch.py query` | `all:"ribbon Schur Q"`, `all:"composition of transpositions" AND all:"Schur"`, `all:"0811.3801"`, `au:Barekat AND all:"Schur"` | `4/4 rc=0` | `2` (`1907.09722v1` + self), self only, `0`, self only. |
| `tools/novelty_grep.py` | `0811.3801`, `Barekat`, `Willigenburg`, `ribbon Schur Q`, `10.37236/199` | `rc=0` | `2` unrelated lines (Dahlberg–She–van Willigenburg in `watch-2/CONTENTS.md`). |
| `tools/isitsolved_watch.py query --no-fail` | `0811.3801`, `Barekat`, `Willigenburg`, `Schur Q`, `ribbon` | `rc=0` | `{}` on 3/5; `Schur Q` (`outclaim:2, report:12`) & `ribbon` (`open:2, outclaim:3, report:7`) all inspected in full — unrelated (monotone-pattern peak functions, Bilu–Linial, Ma–Yang–Li, Slice-Ribbon, Möbius bands). |
| `search_web` (`4` queries) | Barekat–vW counterexample, `(1,5,1,2,3)` ribbon Schur, Salois `10.25675/3.04977`, Chiu–Marberg `2111.08993` | `4/4` OK | `0` prior counterexamples or resolutions found. |

---

## 4. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex filter=cites:`:** Daily `429` until `~2026-12-23T04:40:00Z` (note `2024:2` on `W1486890707` matches `2403.01843` and `2111.08993`/`alco.312` or `2107.14212` published 2024 — all 3 `.src`-scanned!).
2. **`Semantic Scholar`:** `2/2` HTTP `429` during `watch-3` pass (G1 `scout-5` covered `10/10`).
3. **`10.25675/3.04977` (Salois 2022 MS thesis PDF):** DSpace HTML (`478,891B`) did not expose direct `.pdf` link via simple regex (builds on `2107.14212` frayed ribbons).
4. **`DBLP` Anubis PoW** (not bypassed).

---

## 5. Verdict

**`PASS` (Gate 2).** Primary `0811.3801v2` verbatim verified; closed G1 `HX`/`FS` gaps; inspected all 4 Dec 2026 Shields Zenodo preprints (ordinary ribbon Schur only) and `.src`-scanned all 7 arXiv citers (incl. `2403.01843`, `2111.08993`, `2107.14212:972` still calling Conj. 5.11 conjectured); `OA`/`OCv2`/`CR`/`DC`/`ZN`/`HAL`/`HX`/`Palomar(rev=3870)`/`FS`/`GH(11/11)`/`arXiv`/`grep`/`IIS`/`search_web` confirm **zero** prior counterexamples to Barekat–van Willigenburg Conjecture 5.11.
