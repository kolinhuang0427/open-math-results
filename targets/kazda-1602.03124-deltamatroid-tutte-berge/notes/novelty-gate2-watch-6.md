# Gate 2 Novelty Receipt — `targets/kazda-1602.03124-deltamatroid-tutte-berge/`

- **Checked by:** `watch-6`
- **Timestamp (UTC):** `2026-11-30T06:26Z`
- **Target Claim Verified:** Alexandr Kazda, Vladimir Kolmogorov, & Michal Rolínek (2016–2019), *"Even Delta-Matroids and the Complexity of Planar Boolean CSPs"*, `arXiv:1602.03124v6` (`acm-revised-submission2.tex`, Section 1, lines 299–310); *SODA 2017* (`10.1137/1.9781611974782.20`); *ACM TALG* **15**(2) Art. 22 (online Dec 2018 / print Apr 2019, `10.1145/3230649`): generalizing the Tutte–Berge min-max formula to the minimum defect $\mathrm{def}(I) = \min_{f \text{ valid}} \mathrm{inc}(f)$ of Edge-CSPs with arbitrary even $\Delta$-matroid constraints (including non-linear ones). Proof in `PROOF.md` establishes a complete Generalized Tutte–Berge Min-Max Theorem ($\mathrm{def}(I) = \max_{(y, \mathcal{S}, p)} \mathrm{val}(y, \mathcal{S}, p)$) with $O(|V|)$-size / $O(|I|)$-checkable dual certificates $(y, \mathcal{S}, p)$ recovering classical Tutte–Berge bidirectionally.
- **Verdict:** **PASS (Gate 2 Novelty Clear)** — No generalized Tutte–Berge min-max formula for arbitrary (including non-linear) even $\Delta$-matroid Edge-CSPs found across competing AI repos, `isitsolved.com`, arXiv, Crossref/OpenAlex citation graphs (2016–Nov 2026), or web search.

---

## 1. Exact Searches & Queries Run

1. **Primary Source & Published Metadata Verification:**
   - `arxiv.org/abs/1602.03124`: verified versions `[v1]..[v6]`. Inspected `tools/.arxiv_cache/eprint/1602.03124.src` (`acm-revised-submission2.tex` lines 295–315), confirming verbatim Section 1 open problem leaving generalization of the Tutte–Berge formula to even $\Delta$-matroid Edge-CSPs open.
   - Crossref & OpenAlex on true DOIs:
     - `10.1145/3230649` (*ACM TALG* Vol. 15, Issue 2, 2018/2019): `2` Crossref cites, `17` OpenAlex cites (`W2904289608`).
     - `10.1137/1.9781611974782.20` (*SODA 2017*): `0` Crossref cites, `7` OpenAlex cites (`W2949835687`).

2. **Competing AI Conjecture Repos & Local Snapshots:**
   - Query: `.venv/bin/python tools/novelty_grep.py "1602.03124" "3230649" "delta-matroid" "deltamatroid" "Tutte-Berge" "Kazda" "Edge-CSP"` (sweeping `2,033` files in `watch/snapshots/`, incl. `1,934` cataloged GitHub repos / `1,727` snapshots / `249` `mathesis-papers/*`, ECCC through `TR26-354`, HexagonMath through `2611.01430`, Papex `21`).
   - Result: `8 lines across 4/2033 files`:
     - `watch/snapshots/arxiv/arxiv_submissions.{json,md}`: `2611.33501v1` (*A proof of the Nevo-Peeva conjecture*, `math.AC`, graph edge ideals + capacitated Tutte-Berge, unrelated).
     - `watch/snapshots/discovered/WhoSia__CUBE-REV.json`: Rubik's cube query complexity mentioning even delta-matroids only by contrast in background.
     - `watch/snapshots/discovered/cslib-community__cslib-frontier.json`: inspected `CslibFrontier/Logics/Propositional/CSP/Table/DeltaMatroid.lean` via `gh api` — cites `[KazdaKolmogorovRolinek2018] arXiv v6`, explicitly states *"No blossom invariant or solver is assumed"*, and formalizes only `exactlyOne` and local contraction (§5.3).

3. **`isitsolved.com` Live Index:**
   - Query: `.venv/bin/python tools/isitsolved_watch.py query "Kazda Kolmogorov" "delta-matroid" "Tutte-Berge" "Edge-CSP"`.
   - Result: `0` hits for `"Kazda Kolmogorov"` and `"Edge-CSP"`; `1` unrelated open problem on `"delta-matroid"` (`IIS-O-5085` Shuffle-Exchange); `2` unrelated open problems on `"Tutte-Berge"` (`IIS-O-5036` $(m,n)$-cycle covers, `IIS-O-5034` Cycle double cover).

4. **arXiv Full-TeX Unpacked Source Inspection (`tools/arxiv_fetch.py eprint`):**
   - Inspected regex matches (`tutte|berge|edge[- ]csp|kazda|kolmogorov|rolínek|1602.03124|3230649|min-max|minimax|vámos`) across unpacked `.src` TeX of recent/key citers and jump-system works:
     - `2310.20245` (Iwamasa–Kobayashi–Takazawa *SIDMA* 2026, `21` hits; inspected `arXiv.tex` lines 475–545),
     - `2301.11761` (Shao–Živný *Math. Program.* 2026, `30` hits),
     - `2402.11596` (Koana–Wahlström *STACS 2024*, `46` hits; inspected `main.tex` lines 845–910),
     - `2502.13654` (Eiben–Koana–Wahlström, `6` hits),
     - `2603.03488` (Abel–Demaine–Diomidova–Li, `4` hits),
     - `2610.41277` (Choi et al., `6` hits — cites `KazdaKolmogorovRolinek2018` only at `main.tex:577`),
     - `2209.00779` (Kobayashi 2023/2025, `0` hits on Tutte–Berge/Kazda).

5. **Web Search (`search_web`):**
   - Queries: `("Tutte-Berge" OR "min-max") ("even delta-matroid" OR "even Delta-matroid" OR "Kazda" "Kolmogorov" "Rolínek") ("Edge-CSP" OR "edge CSP")`; `("1602.03124" OR "10.1145/3230649") ("Tutte-Berge" OR "min-max" OR "duality" OR "generalizes Tutte")`; `("2610.41277" OR "2402.11596" OR "Geelen" "Iwata" "Murota") ("even delta-matroid" OR "Tutte-Berge" OR "delta-matroid parity")`.

---

## 2. Near-Misses & Why None Settle the Target Statement

| Near-Miss | Relation | Why It Does NOT Settle Arbitrary Even $\Delta$-Matroid Edge-CSP Tutte–Berge |
|---|---|---|
| **Geelen, Iwata & Murota (*JCTB* 2003) & Koana–Wahlström (`2402.11596`, STACS 2024)** | Give min-max duality (skew-symmetric matrix rank) and fast algorithms for **linear** $\Delta$-matroid parity. | Inspected `2402.11596` `main.tex:850–894`: explicitly distinguishes linear $\Delta$-matroids (representable over a common field) from general even $\Delta$-matroid Edge-CSPs (which include non-linear even $\Delta$-matroids such as Vámos $V_8$). |
| **Iwamasa, Kobayashi & Takazawa (`2310.20245` / *SIDMA* 2026)** | Reduces $\mathcal{K}$-free $t$-matching to Boolean Edge-CSP with constant-parity jump system constraints (`arXiv.tex:486`), invoking KKR19 algorithmically. | Min-max theorems proved there (`arXiv.tex:532`) are for bipartite $\mathcal{K}$-free $t$-matchings, not general even $\Delta$-matroid Edge-CSPs. |
| **Kobayashi (`2209.00779`), Cornuéjols (1988), Sebő (1993), Lovász (1997)** | Min-max / factor theorems for degree constraints with gap $\le 1$ (SBO-jump / symmetric degree subsets / special jump systems). | Strictly weaker than arbitrary even $\Delta$-matroid Edge-CSPs (general jump-system distance is $\mathsf{NP}$-hard by Lovász 1997, and SBO-jump excludes non-SBO even $\Delta$-matroids). |
| **Shao–Živný (`2301.11761`), Eiben–Koana–Wahlström (`2502.13654`), Abel et al. (`2603.03488`), Choi et al. (`2610.41277`)** | Planar/bounded-genus VCSP, FPT generating polynomials, folding/CSP tractability citing KKR18/19. | Cite KKR18/19 only for algorithmic tractability or planar Boolean CSP dichotomy; none give a Tutte–Berge min-max formula. |
| **`cslib-community/cslib-frontier` (`DeltaMatroid.lean`)** | Lean 4 formalization of `exactlyOne` and local contraction (§5.3) from `arXiv:1602.03124v6`. | Explicitly notes *"No blossom invariant or solver is assumed"*; no min-max theorem or dual certificates. |

---

## 3. Scope Not Covered / Limitations

- **API rate limits:** OpenAlex `filter=cites:...` and `export.arxiv.org` API returned `HTTP 429` during live calls on this check (mitigated by verified OpenAlex citation counts `17`/`7` on the target DOIs, direct `.src` TeX inspection of all 6 key 2022–2026 citing preprints, `notes/lit-check.md` OpenCitations/S2 sweep, `novelty_grep.py` over `2,033` files, `isitsolved_watch.py`, and Google Search).
- **Unopened paywalled PDFs:** Paywalled *ACM TALG* (`10.1145/3230649`), *SODA 2017* (`10.1137/1.9781611974782.20`), and *JCTB*/*SIDMA* publisher PDFs were not downloaded; assessment uses `arXiv:1602.03124v6` (`acm-revised-submission2.tex`) and unpacked arXiv `.src` preprints.
- **Unindexed literature:** Unpublished preprints, lecture notes, theses, or non-English papers not indexed by arXiv, OpenAlex, Google Search, `isitsolved.com`, or tracked GitHub repos.
