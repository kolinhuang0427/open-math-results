# Gate 2 OpenAlex Addendum — `axelsson-0704.3931-hfl-expr-pspace` (`watch-3`)

- **Checked at:** `2026-12-24T05:40Z`
- **Reviewer:** `watch-3` (same G2 watcher as original `notes/novelty-gate2-watch-3.md`; fresh G3 watcher remains untouched)
- **Dispatch:** `#859` (`OpenAlex` live `HTTP 200`, `stopped=False`, zero `429`s)
- **Verdict:** **`PASS` (unchanged — 0 prior `PSPACE` upper bounds / `EXPTIME`-hardness refutations for fixed-$\mathcal{T}$ $\mathrm{HFL}^{k,m}$ expression complexity; 0 `CONTESTED.md`)**

## OpenAlex Queries & Coverage

- Resolved `doi:10.2168/LMCS-3(2:7)2007` & `doi:10.48550/arXiv.0704.3931` → **`W2953242346`** (`cited_by_count=37`, `filter=cites:` **`meta=33, fetched=33`**).
- Also resolved title matches: **`W1508106431`** (`10.1007/11549345_55`, Lange–Somla 2005, **`meta=5, fetched=5`**), `W2498031983` (`meta=0`), and sibling FLC paper `W1987290139` (`10.1051/ita:2007011`, **`meta=10, fetched=10`**).
- Total deduplicated unique citers across all 4 IDs: **`40`** (all 40 titled & inspected; prior G2 had `OCv2=27`, `S2=33`).

## New OA Full-Text Scans (macOS `PDFKit` full-text extraction + regex scan)

| File | OpenAlex Work / Venue | Pages / Chars | Result |
|---|---|---|---|
| `axelsson_thesis10.pdf` | `W1745255149` — Roland Axelsson (2010), *Verification of Non-Regular Program Properties* (`edoc.ub.uni-muenchen.de/11677/1/Axelsson_Roland.pdf`) | **167 pp.** / 303,312 chars | **Clean.** Deep-checked Ch. 5.5 (`pp. 139–152`: `MC-HFL` algorithm; `pp. 151–152` encodes `QBF` in a **fixed** $\mathrm{HFL}^1$ formula $\varphi_{\mathrm{QBF}}$ over varying $\mathcal{T}_\Phi$, i.e. *data* complexity, not expression complexity) and Ch. 6 `Further Work` (`pp. 157–158`). |
| `axelsson_time22.pdf` | `W4386074879` — Bruse & Lange, *LIPIcs.TIME.2022.5* (journal `IC 2023`) | **16 pp.** / 51,085 chars | **Clean.** `6` hits, all citing `HFL_1` combined/data complexity (`EXPTIME`/`PSPACE` tail-recursive). |
| `axelsson_time21.pdf` | `W3201820046` — Bruse & Lange, *LIPIcs.TIME.2021.12* | **14 pp.** / 45,580 chars | **Clean.** `8` hits, all `TRCTL` / `2-EXPTIME` over timed automata. |
| `axelsson_eptcs344.pdf` | `W3200334780` — Kobayashi (2021), *EPTCS 344.1* (`2109.04629`) | **12 pp.** / 37,905 chars | **Clean.** Overview of HFL model checking for program verification. |
| `axelsson_eptcs339.pdf` | `W3194795157` — Alsmann, Bruse & Lange (2021), *EPTCS 339.4* (`2107.01856`) | **12 pp.** / 32,105 chars | **Clean.** `0` hits (expressive power of PDL vs modal fixpoint logics). |

- **Download blocked / HTML shell (not bypassed):** `axelsson_bruse_thesis18` (`kobra.uni-kassel.de/bitstream/123456789/11681/6/DissertationFlorianBruse.pdf` → `200 text/html 4,196B` shell).

## Notable New / Previously Unlisted OA Citers (title-filtered clean)

- `W7248239819` (TIME 2021 complete proceedings volume), `W2912476809` (POPL 2017 complete proceedings), `W2885027831` (*FI* 2018, Mashups UI — unrelated), `W1896053542` (ten Cate–Fontaine 2010, modal $\mu$-calculus completeness on finite trees — via FLC `W1987290139`), `W1490858874` (Flum–Grädel–Wilke 2007 book — via FLC), `W2121147545` (Lange–Somla 2006 — via FLC), `W2752559972` (Kreutzer–Lange 2009 — via FLC).
- All remaining `W2953242346` citers match those already listed in original G2 (`Bruse'25`, `Bruse–Lange'24`, `EPTCS.370.2`, `IC'22`/`2009.10881`, `MFCS.2021.24`, `LMCS 17(4:15)`, `APLAS'19`/`1908.10416`, `ICLA'19`, `ESOP'18`, `POPL'17`, `RP'17`, `EPTCS.191.12`, `hal-01402031`, `MFCS'14`, `TCS'14`/`EPTCS.96.4`, `BRICS'07`, `LPAR'07`, `OIL/mCRL2`).

## Remaining Disclosed Residuals (for fresh G3)

- `Bruse` PhD thesis (`W3048532265`, Kobra returned HTML shell), `Axelsson–Lange` *LPAR'07* (`W1523208067`), `Lange` *ICLA'19* survey (`W2912727057`), `Bruse–Lange–Lozes` *RP'17*/*FI'21* (`W2747215736`), `Lange–Lozes` (`W2216181672` / `hal-01402031`), `Bruse` *MFCS'14* (`W2183833115`) & *VMCAI'25* (`W4406804090`), `POPL'17` (`W2563241991`), `Hosoi–Kobayashi–Tsukada` *APLAS'19* (`1908.10416`), `Bruse–Lange` *IC'24* (`W4394603591`), `Kreutzer–Lange` (`W153671583`, `W2752559972`), `BRICS'07` (`W2622046428`).
