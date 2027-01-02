# Gate 3 Independent Novelty Receipt — `bes-choffrut-lmcs2021-real-add-z-no-order-dec`

- **Checker:** `watch-2` (independent of Gate 2; blind to `notes/novelty-gate2-*`, `PROOF.md`, `AUDIT.md`)
- **Timestamp (UTC):** `2027-01-02T03:58:59Z`
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits:** `oa_cr=1` billed (`filter=cites:W3006670620&include_xpac=true&per-page=200`; 1 single-work lookup at `0` cr), **`oa_rem=635`** (`636 -> 635`). No `search=` or `title_and_abstract.search:` used.
- **Target & Scope:** Section 9 Conclusion, p. `18:25` — deciding whether a $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$-formula is equivalent to a formula without $<$ (affirmative, decidable for all $n \ge 1$, both $\langle \mathbb{R}, +, \mathbb{Z} \rangle$ without $1$ and $\langle \mathbb{R}, +, \mathbb{Z}, 1 \rangle$ with $1$). Explicitly excludes the separate Section 9 / Theorem 6.1 question noted in Footnote 2 (`arXiv:2102.06160` / *FI* 2022).
- **Artifact Check:** `verify.py` SHA-256 `4115b8d0a2248bcce4e71087d1e4437b8b41c04728f232a6d1d657c80cfa7590` (`27,009` B, matches `TARGET.md` prefix `4115b8d0`).

## 1. Primary Published Source & Verbatim Verification

- **Venue / VoR:** Alexis Bès and Christian Choffrut, *"Theories of real addition with and without a predicate for integers"*, *Logical Methods in Computer Science* **17**(2:18), pp. `18:1–18:27` (May 2021, `doi:10.23638/LMCS-17(2:18)2021`, `arXiv:2002.04282v4`).
- **Cached VoR PDF:** `scratch/b40/vor/lmcs-17-2-18-real-add-z.pdf` (`27` pp., `78,132` chars via `swift` `PDFKit`, SHA-256 `f01eaeac121e4353bfad4c171f670c89ee90121a21002c9f6c7256ff97e8aa99`).
- **License / Errata:** `CC BY 4.0` (printed p. `18:27`). *LMCS* search (`https://lmcs.episciences.org/search/index/q/2002.04282`, `HTTP 200`, `2,451` B) shows `0` errata/corrigenda/retraction notices; OpenAlex `is_retracted=False` on `W3006670620` and all `8` citers; Crossref `update-to=None`.
- **Verbatim Quote (p. `18:25`, Section 9 Conclusion):** Confirmed verbatim via `swift` `PDFKit`: *"Another question is the following. In Presburger arithmetic it is decidable whether or not a formula is equivalent to a formula in the structure without $<$, cf. [CF10]. What about the case of the structure $\langle\mathbb{R},+,<,\mathbb{Z}\rangle$?"*

## 2. Citation Graph & Full-Text Inspection (`8/8` OpenAlex Citers + S2 Extras)

| Index / Query | Status | Hits | Details |
| :--- | :---: | :---: | :--- |
| OA `0`-cr `W3006670620` | `200` | `1` | `doi:10.23638/lmcs-17(2:18)2021`, `cbc=8`, `retr=False` (`rem=636`) |
| OA `filter=cites:W3006670620&include_xpac=true&per-page=200` | `200` | `8/8` | Complete citer list below (`rem=635`) |
| Crossref `10.23638/lmcs-17(2:18)2021` | `200` | `0` | `is-referenced-by-count=0`, `update-to=None` |
| OCv2 `doi:10.23638/lmcs-17(2:18)2021` | `200` | `1` | `arxiv:2102.06160` (`fi.8986`) |
| S2 `DOI:10.23638/LMCS-17(2:18)2021` | `200` | `10` | OA `8/8` plus `2110.11596` (Fujita 2021) & `CorpusId:231879792` (*"A characterization of definability..."*, 2021) |
| S2 `ARXIV:2002.04282` | `429` | — | Rate-limited (not retried) |
| HAL (`"Choffrut" "real addition"`, `"Alexis Bès" "Choffrut"`) | `200` | `2` / `4` | No follow-up after 2022 (`FI` 2022 `fi.8986` is latest) |
| Zenodo (`2002.04282` / `Bès Choffrut`) | `200` | `1449` | Noisy unrelated hits (top 5 unrelated) |

### Full-Text PDFKit Scans Completed (Clears G2 Fujita Residual)

1. **`W3127408556` — Alexis Bès & Christian Choffrut, *"Decidability of Definability Issues in the Theory of Real Addition"*, *FI* (2022, `doi:10.46298/fi.8986`, `arXiv:2102.06160`):** Downloaded `https://fi.episciences.org/10753/pdf` (`278,376` B, `25` pp., `69,455` chars, `sha12=50922b1c9b26`) and scanned via `swift` `PDFKit`. Only cites `17(2:18)` in bibliography (`1` hit); resolves the separate Theorem 6.1 question excluded by Footnote 2. **CLEAR.**
2. **`W7223766765` — Dmitry V. Chistikov, *"An Introduction to the Theory of Linear Integer Arithmetic"*, *LIPIcs.FSTTCS.2024.1* (2024):** Downloaded Dagstuhl OA PDF (`1,091,841` B, `36` pp., `123,547` chars, `sha12=1599c24163e6`) and scanned via `swift` `PDFKit`. Only cites `17(2:18)` in bibliography (`1` hit). **CLEAR.**
3. **`W4386330109` — Masato Fujita, *"Pregeometry over locally o-minimal structures and dimension"*, *MLQ* **69**(4):472–481 (2023, `doi:10.1002/malq.202200069`) [G2 residual CLEARED]:** Fetched `arXiv:2204.01895` via `tools/arxiv_fetch.py pdf 2204.01895` (`12` pp., `33,919` chars via `swift` `PDFKit`): **`0` hits** on `without <`, `without order`, `order-free`, `CF10`, `2002.04282`, or `17(2:18)`. **CLEAR.**
4. **`W4406072710` — Philipp Hieronymi, Sven Manthe, Chris Schulz, *"A Cobham theorem for scalar multiplication"*, `arXiv:2407.15118` (2024):** Fetched via `tools/arxiv_fetch.py pdf 2407.15118` (`28` pp., `75,023` chars via `swift` `PDFKit`): **`0` hits**. **CLEAR.**
5. **`W3215517434` — A. L. Semenov & S. F. Soprunov, *"Lattice of definability (of reducts) for integers with successor"*, *Izv. Math.* (2021, `doi:10.4213/im9107` / `10.1070/IM9107`):** Verified via API + web: concerns the reduct lattice of $(\mathbb{Z}, S)$, distinct from $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$ order-free definability. **CLEAR.**
6. **Remaining citers (distinct model-theory topics):** `W2981652299` (Walsberg 2021, `1910.10572`, NIP expansions), `W3007250231` (Walsberg 2020, `2002.10508`, generalizing Bès–Choffrut), `W4320854025` (Fujita 2023, `2302.06026`, geometric progression), `arXiv:2110.11596` (Fujita 2021, simple product locally o-minimal), `CorpusId:231879792` (2021 precursor/title variant of `fi.8986` / `17(2:18)`).

## 3. Broad Non-Citing Literature & Local Watch Checks

- **Web searches (4 queries, 2021–2027):** Checked Bès–Choffrut `2002.04282`/`17(2:18)` order-free definability, Fujita *MLQ* 2023, Semenov–Soprunov 2021, and `"A characterization of definability in the theory of real addition"` (confirms 2021 Bès–Choffrut work on $\langle\mathbb{R},+,<,1\rangle$ vs $\langle\mathbb{R},+,<,\mathbb{Z}\rangle$, not removing $<$). No post-2021 paper resolving the Section 9 order-elimination decidability question found.
- **Local Deduplication & Watch Artifacts:** `RESULTS.md` hits (`L7549, 14621, 27976`) are unrelated (`bes-1310.8182`, `DMTCS 9:2`, etc.); sibling read-only `../open-conjectures` = `0`; `watch/` grep returned only prior `watch-1`/`watch-3`/`watch-4` references; `IIS` (`Choffrut=0`, `2002.04282=0`; `17(2:18)` returned generic substring noise); `eulersolve.org` reachable (`HTTP 200`, `41,050` B).

## 4. Residuals & Unchecked Channels

- **Not bypassed / unavailable:** `S2 ARXIV:2002.04282` returned `HTTP 429` (not retried; `S2 DOI` `200`); `10.1002/malq.202200069` Wiley VoR not fetched (preprint `2204.01895` scanned in full); `10.4213/im9107` MathNet Russian PDF not downloaded (title/topic verified distinct via API + web); `1910.10572`, `2002.10508`, `2302.06026`, `2110.11596` screened by title/prior G2 `.src` scan; `dblp` Anubis JS PoW skipped; `MathSciNet` paywalled.
- **Overall Assessment:** No prior resolution of Section 9 (p. `18:25`) order-free definability decidability in $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$ found; G2 Fujita *MLQ* 2023 residual cleared via `2204.01895`. Zero errata/retractions; `verify.py` SHA matches. **`G3_PASS`.**
