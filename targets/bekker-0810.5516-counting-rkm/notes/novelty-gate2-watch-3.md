# Gate 2 Independent Novelty Check — `bekker-0810.5516-counting-rkm` (`watch-3`)

- **Timestamp (UTC):** `2026-12-22T20:54Z` – `2026-12-22T21:31Z` (resumed after server restart `21:29:19Z`)
- **Target:** Wilmari Bekker and Valentin Goranko, *"Symbolic model checking of tense logics on rational Kripke models"*, *ILC 2007 / LNCS* **5489**:2–20 (2009), `arXiv:0810.5516v1` (`2008-10-30`, `18.2` yrs), `doi:10.1007/978-3-642-03092-5_2`, `OA:W1755755119`.
- **Claim checked:** §7.2 (`L839–875`) complete classification of counting/graded modalities ($\Diamond^{\ge k}, \Diamond^{\le k}, \Diamond^k, \Diamond^\infty$ and backward counterparts) on rational Kripke models: Thm 1 regularity preserved iff in $\{\Diamond^{\ge 0}, \Diamond^{\ge 1}, \Diamond^{\le 0}, \Diamond^0, \Diamond^\infty\}$; Thm 2 global model checking decidable for $\mathbf{K}_t(\Diamond^\infty)$, undecidable for $\mathbf{C}_t^0, \mathbf{C}_t$ and every single-modality fragment ($\Pi^0_1$/$\Sigma^0_1$-complete for $\mathbf{C}_t^0$).
- **Role separation:** Author `scout-1`, Gate 1 `check-3` `PASS` (`#2288`), Gate 2 `watch-3` (independent; `watch-3` must NOT serve Gate 3).
- **Verdict:** **`PASS`** — **zero** prior settlements of §7.2 `L875` found across all accessible sources.

---

## 1. Primary Source Verification (`0810.5516v1`)

- Verified `tools/.arxiv_cache/eprint/0810.5516.src` (`1,161` lines) verbatim at `L839–875` (incl. `L861–873` Proposition on decidability of local model checking for $\mathbf{C}_t^0$ and `L875` open question on regularity preservation & global model checking).

---

## 2. Citation Graph & Full-Text Scans (CLOSED G1's `S2` Gap!)

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| **Semantic Scholar `/citations`** (closed G1 `S2` gap!) | `DOI:10.1007/978-3-642-03092-5_2` | `200` | **`n=10, next=None`** — all 10 inspected: `Zetzsche–Kuske 2016` (`STACS 2014` PDF scanned below), `Lin–Barceló 2015` (`1511.01633` `.src`-scanned below), `Maubert 2014` thesis, `Gao–J 2011` (`1606.01014` `.src`-scanned below), `To 2009` (`CSL 2009`, `search_web` checked), `Bekker 2008` MSc thesis, **`Kuske 2023` (`LIPIcs.FSTTCS.2023.20`, PDF scanned below)**, `Lin–Barceló 2016` dup, `Rennes 2014` thesis, `2010` survey. (`ARXIV:0810.5516` `429`.) |
| OpenAlex (single work) | `W1755755119`, `10.1007/978-3-642-03092-5_2`, `arXiv:0810.5516` | `3/3 200` | `W1755755119` (`2009`, `c=8`: `2023:1, 2016:3, 2015:1, 2014:2` — `2023:1` matches `FSTTCS 2023.20`!). (`filter=cites:` `429` until `~2026-12-23T04:40Z`.) |
| OpenCitations v2 | `doi:10.1007/978-3-642-03092-5_2` | `200` | `n=3` (Lin–Barceló ×2, Zetzsche–Kuske 2016). |
| CrossRef | `10.1007/978-3-642-03092-5_2` | `200` | `is_ref=4`. |

**Direct full-text scans (`.src` / Swift `PDFKit` — ALL `0` counting-modality settlements):**
- **`LIPIcs.FSTTCS.2023.20` (Kuske 2023 — `2023:1` citer, `20` pp., `55,703` chars, Swift `PDFKit`):** cites Bekker–Goranko once in bibliography only; `counting` only in reference title (`subtrace order`); `0` counting-modality hits.
- **`LIPIcs.STACS.2014.530` (Zetzsche–Kuske 2014, `12` pp., `35,238` chars, Swift `PDFKit`):** cites Bekker–Goranko as background for multimodal logic on RKMs; `0` counting/graded/`infinitely many` hits.
- **`arXiv:1511.01633` (Lin–Barceló 2015, `.src`):** cites `BG07`/`BG08` in bibliography only; `counting` refers to string letter-counting constraints.
- **`arXiv:1606.01014` (Gao–J 2011, `.src`):** coalgebraic model checking background only.
- **`CSL 2009` (Anthony W. Lin, *Model Checking FO(R) over One-Counter Processes and Beyond*):** `search_web` confirms modulo-counting theory of $(\mathbb{N},<)$ for one-counter processes; cites BG07/08 as background only.

---

## 3. Registries, GitHub, Local Greps & Web

| Source | Queries | HTTP / Status | Result |
|---|---|---|---|
| DataCite | `"0810.5516"`, `"rational Kripke"`, `Bekker AND Goranko`, `"counting modalities" AND "rational"` | `4/4 200` | `0`, `2` (`STACS 2014` + self), self only, `2` (unrelated MTL). |
| Zenodo | `"0810.5516"`, `"rational Kripke"`, `Bekker AND Goranko` | `3/3 200` | `0`, `0`, `0`. |
| HAL | `"0810.5516"`, `"rational Kripke"`, `Bekker Goranko` | `3/3 200` | `0`, `0`, `0`. |
| HexagonMath | `0810.5516`, `rational Kripke`, `Bekker Goranko`, `counting modalities rational` | `4/4 200` | `0`, `0`, `0`, `0`. |
| Palomar CC0 API | `https://data.palomar-registry.org/api/v1/results` (`rev=3876`, `25` entries) | `200` | `hits=[]` (`0` matches). |
| Figshare (API v2 POST) | `"rational Kripke"`, `"Bekker" "Goranko"`, `"counting modalities" "rational"` | `3/3 200` | `0`, `0`, `0`. |
| GitHub REST API | `search/issues` (`7` queries) + `search/repositories` (`3` queries) | `10/10 200` | `"0810.5516"`/`0810.5516`=`0/0`; `"Bekker" "Goranko"`=`0`; `"rational Kripke" "counting"`=`0`; `1337`=`0`; `LuminaBench`=`0`; `the-omega-institute`=`2` (`trureturing#25527` Tokuo, `#26206` Czifra–Dúcz–Matol, unrelated); `repos`=`0/0/0`. |
| `tools/novelty_grep.py` | `0810.5516`, `Bekker`, `Goranko`, `rational Kripke`, `counting modalit` | `rc=0` | `2` snapshot lines (`oa-recheck-batchA` metadata only). |
| `tools/isitsolved_watch.py query --no-fail` | `0810.5516`, `Bekker`, `Goranko`, `rational Kripke`, `counting modalit` | `rc=0` | `{}` on all `5/5`. |
| `search_web` (`4` queries) | Bekker–Goranko counting/graded modalities, rational graphs infinitely many successors, Wilmari Bekker thesis, To `CSL 2009` | `4/4` OK | `0` prior resolutions found. |

---

## 4. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex filter=cites:`:** Daily `429` until `~2026-12-23T04:40:00Z` (note `W1755755119` has `0` citations in `2024–2026`, and `2023:1` is `FSTTCS 2023.20`, PDF-scanned above!).
2. **`S2[ARXIV:0810.5516]`:** HTTP `429` (`DOI` endpoint succeeded `10/10 next=None`).
3. **Paywalled / thesis full texts:** Springer VoR (`LNCS 5489`), Bekker 2008 Wits MSc thesis, `Maubert 2014`, `Rennes 2014`, `2010` survey.
4. **`DBLP` Anubis PoW** (not bypassed).

---

## 5. Verdict

**`PASS` (Gate 2).** Primary `0810.5516v1` §7.2 `L839–875` verbatim verified; closed G1's `S2` gap (`10/10 next=None`) and full-text scanned `FSTTCS 2023.20` (`2023:1` citer, `PDFKit`), `STACS 2014.530` (`PDFKit`), `1511.01633` (`.src`), and `1606.01014` (`.src`); `OA/OCv2/CR/DC/ZN/HAL/HX/Palomar(rev=3876)/FS/GH(10/10)/grep/IIS/search_web` confirm **zero** prior settlements of §7.2 `L875`.
