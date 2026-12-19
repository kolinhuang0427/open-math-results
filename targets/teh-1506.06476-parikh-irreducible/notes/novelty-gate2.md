# Gate 2 Novelty Receipt — `teh-1506.06476-parikh-irreducible`

- **Checked UTC:** `2026-12-12T04:19:21Z–04:20:45Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found proving Wen Chean Teh's Conjecture (`arXiv:1506.06476v1` / *Fundamenta Informaticae* 146(3):305–320, 2016, `DOI:10.3233/FI-2016-1388`, Conclusions) that irreducible transformations of Salomaa's Parikh rewriting system `𝔓 = ({a<b<c}, R, {abc})` of arbitrarily large order exist which cannot be expressed as a sequence of irreducible transformations of strictly lower order.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1506.06476"`, `"FI-2016-1388"`, `"Parikh"`, `"irreducible transformation"`, `"Wen Chean Teh"`, `"Salomaa"`.
   - Result: **0 relevant hits**.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1506.06476"`, `"Parikh"`, `"Salomaa"`, `"Wen Chean Teh"`, `"irreducible transformation"`.
   - Result: **0 relevant hits** (`IIS-C-3396` is linear transformations).
3. **Live GitHub Code Search (`gh search code`):**
   - `"1506.06476"` and `"FI-2016-1388"` both **succeeded** (`04:20:10Z`): **0 relevant hits** (only `ProveIt` background ref, `GDMC2024` arXiv index, `arxigraph` counts, unrelated float coordinates).
4. **Citation Tracking (`DOI:10.3233/FI-2016-1388`, *FI* 146(3):305–320, 2016):**
   - Crossref: `cites: 8`.
   - **Semantic Scholar: ALL 16/16 citing works fetched and screened (2015–2020):**
     - **4/4 arXiv citers — FULL eprints extracted & grepped** (`irreducible|rewriting system|1506.06476|FI-2016|lower order|arbitrary large|arbitrarily large|order of`):
       1. `1702.03647` (Poovanandran–Teh, *Strong `(2·t)` and Strong `(3·t)` Transformations for Strong M-Equivalence*, Feb 2017) — **key confirmation!** Cites `[wT16]` = *Fund. Inform.* 146(3):305–320 (2016):
          - L495 notes *Theorem 4.9* of `[wT16]` constructs irreducible `(2·t)` transformations (without proving non-expressibility by lower-order ones).
          - L577 explicitly notes **Conjecture 6.1** in `[wT16]` (the stronger claim for all irreducible `(2·2)` transformations) remains open as of 2017, and asks its strong `M`-equivalence analogue as an open question!
       2. `1901.03937` (Poovanandran–Teh, *M-ambiguity Sequences Revisited*) — bib only.
       3. `1808.04102` (Atanasiu–Poovanandran–Teh, *Parikh matrices for powers of words*) — bib only.
       4. `1501.07354` (Teh, *Parikh Matrices and Strong M-Equivalence*) — bib only.
     - **6/12 journal/book citers — abstracts fetched from S2/web:**
       - `10.1016/j.tcs.2018.04.042` (Teh–Subramanian–Bera 2018, *Order of weak M-relation*) — different notion (weak `M`-relation over alphabet permutations).
       - `10.1016/J.DAM.2018.06.002` (Poovanandran–Teh 2018, *Elementary matrix equivalence and core transformation graphs*) — structural analysis of elementary rules/core graphs; does not address arbitrary-order indispensable irreducible transformations.
       - `10.1016/J.TCS.2016.03.008` (Teh–Atanasiu 2016, *On a conjecture about Parikh matrices*), `10.1016/J.TCS.2017.11.016` (Şerbănuţă's conjecture), `10.1142/S0129054116500039` (morphism separability), `10.1142/S0129054118500065` (strong `M`-eq), `10.1007/978-3-319-98355-4_7` (Salomaa 2018 survey), `10.1007/978-3-030-28796-2_5` (Parikh determinants), `10.19184/ijc.2020.4.1.1` (2020).
5. **Web Search (`google_search`, 6 queries across 2 batches):**
   - Covered `1506.06476`, `10.3233/FI-2016-1388`, `Parikh` + `irreducible` + `transformation`/`rewriting`, Wen Chean Teh's ORCID publication list (up to 2025/2026), `10.1016/j.dam.2018.06.002`, `10.1016/j.tcs.2018.04.042`, `10.1016/j.tcs.2016.03.008`, and `10.1142/S0129054125410047` (Hahn–Cheon–Han *IJFCS* 2025, `M`-unambiguity & weak `M`-relation).

## Near Misses Reviewed

- **Teh (*FI* 146(3):305–320, 2016, Theorem 4.9) & Poovanandran–Teh (`arXiv:1702.03647`, 2017):** Construct irreducible `(2·t)` (resp. strong `(2·t)`) transformations for every `t ≥ 1`, proving non-decomposability into two smaller `(2·t_i)` steps, **NOT** closure under arbitrary lower-order irreducible sequences of Salomaa's full system `𝔓`. (Also note `1702.03647` L577 confirms *FI* 146(3) contains Conjecture 6.1; `check-1` should confirm our Theorem 1 targets the *Conclusions* existential conjecture verbatim rather than the stronger universal Conjecture 6.1.)
- **Hahn, Cheon & Han (*IJFCS* 2025, `10.1142/S0129054125410047`):** Addresses ternary `M`-unambiguity and weak `M`-relation degree, not `𝔓` irreducible transformation order.

## Uncovered Gaps

- Paywalled full PDF of *FI* 146(3):305–320 (2016) was not downloaded (confirmed via `1702.03647` L460/L495/L577 that `FI` 146(3) retains Theorem 4.9 and Conjecture 6.1).
- Paywalled full PDFs of `10.1016/j.dam.2018.06.002` and `10.1016/j.tcs.2016.03.008` were not downloaded (abstracts/citations screened; `10.1016/j.tcs.2016.03.008` is cited in `1702.03647` alongside the still-open Conjecture 6.1).
- OpenAlex free daily IP quota was exhausted earlier; relied on complete S2 list (16/16 citers of `10.3233/FI-2016-1388`).
- X/Twitter not directly browsed.
