# Gate 3 Novelty Receipt — `dkb-cs0404021-linear-ca-universal`

- **Reviewer:** `watch-4` (independent of Gate 2 reviewer `watch-1` and auditor `audit-2`)
- **Target:** `targets/dkb-cs0404021-linear-ca-universal` (`arXiv:cs/0404021v4` / *Fund. Inform.* **74**(4):463–490, 2006, §10 Conclusions `paper.tex` L3231–3232: *"Can a linear cellular automaton be universal?"* under `defunivers`, §6 L1802–1808)
- **Prior gates:** Gate 2 `PASS` (`watch-1`, `notes/novelty-gate2-watch-1.md`, `2026-12-19T20:31Z–20:38Z`); Audit Round 1 `PASS` (`audit-2`, `AUDIT.md`, `#656`).
- **Window checked:** `2026-12-19T20:43:05Z` – `2026-12-19T20:46:30Z`
- **Verdict:** **`PASS`**

> Independent pre-publication sweep across all mandatory live registries, GitHub Search API, Zenodo, live arXiv `--no-cache`, web search, the full `.src` of Gate 2's 3 abstract-only papers, and the full 17-page GOLD-OA PDF of `10.1109/ACCESS.2024.3452199` finds **0 competing resolutions** of Delvenne–Kůrka–Blondel (`defunivers`) finite-automata model checking / non-universality for linear or affine cellular automata. `AUDIT.md` already confirmed `PROOF.md` properly cites and delineates `Béaur–Kari` (`MFCS 2020` / `arXiv:2301.11133v1` / *IJFCS* 35(1–2):77–100, Feb. 2024) and `Le Bruyn–Van den Bergh (1991)`.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| `tools/novelty_grep.py` | 14 terms: `0404021`, `linear cellular automat`, `affine cellular`, `Delacourt`, `Kurka`, `Bruyn`, `2301.11133`, `2511.09297`, `1001.0251`, `0703241`, `116278`, `3452199`, `defunivers`, `additive cellular` | `0` lines across `0/98` files (0.07s) |
| `tools/isitsolved_watch.py query` | `0404021`, `linear cellular automaton universal`, `additive cellular automaton universal`, `2301.11133` | `{}` on all 4 |
| `POST https://api.figshare.com/v2/articles/search` (`page_size=15`) | `cs/0404021`, `linear cellular automaton universal`, `additive cellular automaton universal`, `affine cellular automaton universal`, `Delorme Mazoyer Poupet universal cellular`, `Beaur Kari linear cellular automaton` | `0` relevant hits (`linear cellular automaton universal` returned 1 unrelated hit: `33942517`, 2026-11-14, *The Sharp Normalized Two-Site Exponent in Dimension Twelve for the Araoka–Tokihiro Equation*; all others `0`) |
| `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` | `0404021`, `linear cellular automaton`, `additive cellular automaton`, `affine cellular automaton`, `universal cellular automaton`, `2301.11133`, `defunivers` | `total=0` on all 7 |
| Live GitHub Search API (`repositories`) | `"0404021"`, `"linear cellular automaton" universal`, `"additive cellular automaton" universal`, `"2301.11133"` | `0` relevant hits (`"0404021"` returned 1 unrelated repo `OSCAR04040211/OSCAR04040211`; all others `0`) |
| Live Zenodo API (`zenodo.org/api/records`) | `"0404021"`, `"linear cellular automaton" AND universal`, `"additive cellular automaton" AND universal` | `total=0` on all 3 |
| Live `tools/arxiv_fetch.py query --no-cache` | `(all:"linear cellular automaton" OR all:"linear cellular automata" OR all:"additive cellular automaton" OR all:"affine cellular automaton") AND (all:"universal" OR all:"universality")` (`--max-results 15`) | `total=4`: `2211.02866v2` (2022-11-05, *Multiband linear cellular automata...*, already screened in Gate 2), `2209.06002v1` (2022-09-13, *Stable finiteness of twisted group rings and noisy linear CAs*), `1506.08132v1` (2015-06-26, *noisy additive (XOR) probabilistic CA phase transition*), `0908.2516v2` (2009-08-18, *balanced Steinhaus figures mod odd number*) — all unrelated / non-competing |
| `search_web` | (1) `"10.1016/j.tcs.2026.116278" OR "10.1109/ACCESS.2024.3452199" cellular automaton linear universal`; (2) `"Le Bruyn" "Van den Bergh" 1991 "universal" "cellular" OR "Delacourt" "Kůrka" "linear cellular automaton" universal` | `0` DKB-universality resolutions; confirmed `Le Bruyn & Van den Bergh (1991)` (*Linear Algebra Appl.* **157**:217–234, *Algebraic properties of linear cellular automata*); no OA/preprint copy of `10.1016/j.tcs.2026.116278` surfaced |
| OpenAlex single-work API | `10.1016/j.tcs.2026.116278` and `10.1109/ACCESS.2024.3452199` | `116278`: `year=2026`, `cited_by=0`, `is_oa=False`, `oa_status='closed'`, `oa_url=None`, `any_repository_has_fulltext=False`. `3452199`: `year=2024`, `cited_by=12`, `is_oa=True`, `oa_status='gold'`, `any_repository_has_fulltext=True` |

---

## 2. Gate 2 Uncovered-Scope Closure (Full PDF & `.src` Inspections)

### 2.1 GOLD-OA PDF: `10.1109/ACCESS.2024.3452199` (Dennunzio–Formenti–Margara, *IEEE Access* Vol. 12, pp. 122061–122077, 2024)
- Retrieved from repository fulltext PDF (`boa.unimib.it`, 3,306,570 bytes, `17` PDF `/Type /Page` objects spanning journal pp. `122061`–`122077`) and inspected via kerning-safe FlateDecode text-stream extraction (`56,236` extracted chars across `91/95` decompressed streams; also opened in PDF viewer at step 796).
- **Term scan results:**
  - `delvenne`: `0`, `blondel`: `0`, `0404021`: `0`, `defunivers`: `0`, `modelcheck` / `model-check`: `0`, `muller`: `0`, `regularlanguage`: `0`, `finiteautomata`: `0`, `buchi`: `0`, `sofic`: `0`, `trace`: `0`, `kurka`/`rka`: `0`, `kitchens`: `0`, `bruyn`: `0`.
  - `univers`: `9` hits — `1` generic intro mention (*"analysis of universal model of computations"*) and `8` author-bio/funding lines (`University`/`Università`/`Université`).
  - `kari`: `3` hits (Refs `[1]`, `[21]`, `[22]`). Ref `[1]` cites `P. Béaur and J. Kari, "Effective projections on group shifts to decide properties of group cellular automata," Int. J. Found. Comput. Sci., vol. 35, nos. 1–2, pp. 77–100, Feb. 2024`.
- **Conclusion:** Completely non-competing; no claim regarding DKB `defunivers` model checking or non-universality of linear/group CAs.

### 2.2 Full `.src` Scans of Gate 2's 3 Abstract-Only Papers
1. **`arXiv:1001.0251`** (`cervelle.tex`, 1 `.tex`, 9 keyword hits): studies sufficient conditions for a set of infinite words to be the trace of some CA and undecidability of properties over ultimate traces (`\section{Undecidability}`, nilpotency undecidability, line projections of 2D SFTs). `0` linear-CA `defunivers` hits.
2. **`arXiv:math/0703241`** (`tra6.tex`, 1 `.tex`, 1 keyword hit): line 112 bibliography citation only (`\cite{gilman88,hurley90,dubacq99,durand03,cyu,catta}`). `0` linear-CA `defunivers` hits.
3. **`arXiv:2511.09297`** (`paper.tex`, Goles–Montealegre–Ríos-Wilson–Theyssier, *On the complexity of freezing automata networks of bounded pathwidth*, 2 keyword hits): finite non-uniform freezing automata networks; L75 discusses regular trace properties (existence of an orbit following node-wise regular expressions), and L241 is a commented-out remark (`% We remark that it could be also possible to present some sort of universal version...`). `0` linear-CA `defunivers` hits.

*(Note: `task-779` timed out at 30s with exit 124 after finishing `1001.0251` and `math/0703241`; `2511.09297` was immediately re-run standalone and finished with exit `0`.)*

---

## 3. Prior-Art Delineation Status
- **Béaur & Kari** (`MFCS 2020`, LIPIcs 170:12:1–12:13 / `arXiv:2301.11133v1` / *IJFCS* **35**(1–2):77–100, Feb. 2024): bi-infinite trace subshift $\mathrm{Tr}_D(F)$ computability for group CAs (no `defunivers` / finite-automata model checking / transient-prefix statement), verified in Gate 2 and confirmed properly delineated in `AUDIT.md`.
- **Le Bruyn & Van den Bergh (1991)** (*LAA* **157**:217–234, Thm 4.12): algebraic properties / classical Turing universality over $\mathbb{F}_p^r$ (13 years before `cs/0404021`), distinct from DKB `defunivers`.

---

## 4. Remaining Uncovered Scope (Honest Disclosure)
- **`10.1016/j.tcs.2026.116278`** (Dennunzio–Formenti–Margara 2026 *TCS* **1088** survey on additive CAs over finite abelian groups): confirmed closed-access (`is_oa=False`, `cited_by=0`, no repository fulltext on OpenAlex, no OA preprint via `search_web`); body PDF not readable.
- **`Le Bruyn & Van den Bergh (1991)`** (*LAA* **157**:217–234): original paywalled 1991 PDF not inspected directly (known via `arXiv:2211.02866` quote and `search_web`).
- **Broad unquoted Zenodo queries** noted in Gate 2 (`89835` and `133` hits) were not paginated; exact `"0404021"` and quoted Boolean queries returned `0` here.
- **Note:** Gate 2 already verified exhaustive S2 citations (`ARXIV:cs/0404021` `50` items, `offset=50` → `0`; `DOI:10.3233/FUN-2006-74406` `50` items, `offset=50` → `0`) and scanned all close 2025–2026 `.tex` sources, so citation graphs were not re-queried here.
