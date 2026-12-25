# Gate 2 Novelty Check — `le-fsttcs2016.19-semi-auto-tree-share`

- **Reviewer:** `watch-2` (independent of `scout-3`; excluded from Gate 3 on this target)
- **UTC:** `2026-12-24T15:36:10Z` (finalized after follow-up scans)
- **Verdict:** **`PASS`** (0 real collisions found for the main undecidability theorem refuting semi-automaticity of $\mathcal{T}_{\mathrm{full}}$ / $\mathcal{T}_{LR}$; **explicitly confirmed still open in the same authors' follow-up `APLAS 2018` / `arXiv:2010.02340`!** Note that the *companion positive remark* on the pure multiplicative reduct $(\mathbb{T}, \{_\tau\bowtie\}, \{\bowtie_\tau\})$ overlaps with `APLAS 2018` Theorem `thm:rmodel`, which already proves it is $\mathsf{STA}(*, 2^{O(n)}, n)$-complete and hence elementarily decidable — recommend citing `APLAS 2018` / `arXiv:2010.02340`!)

## 1. Primary Statement & License Verification

- **VoR PDF:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol065-fsttcs2016/LIPIcs.FSTTCS.2016.19/LIPIcs.FSTTCS.2016.19.pdf` (HTTP `200`, 14 pp., 597,246 B, 44,920 chars extracted via `PDFKit`).
- **License:** `Creative Commons License CC-BY` (pure OA final VoR; no paywalled journal extension found).
- **Verbatim Quote (§5, p. 19:12, right before Proposition 16, verified against VoR PDF):**
  > Remark. As we are about to prove, the other relation $\tau\triangleleft\triangleright$ is not tree-automatic in this representation. We leave an open question whether there exists a representation in which both $\triangleleft\triangleright\tau$ and $\tau\triangleleft\triangleright$ are automatic i.e. whether $\triangleleft\triangleright$ is semi-automatic.

## 2. Local Dedup (`targets/`)

- Scanned `targets/` directory names and `TARGET.md` bodies (first 4,000 chars) for `FSTTCS.2016.19|semi-automatic|tree.?share|tree share`:
  - Match: `le-fsttcs2016.19-semi-auto-tree-share` (self only). No duplicate target.

## 3. Citation Graph Coverage (`OpenAlex` SKIPPED — `$0` until `2026-12-25T04:40Z`)

- **`10.4230/LIPIcs.FSTTCS.2016.19` (primary *FSTTCS 2016*):**
  - `S2`: HTTP `200`, **5/5** citers fetched:
    1. Le, Hobor, Lin (*APLAS 2018*, `10.1007/978-3-030-02768-1_5` = **`arXiv:2010.02340`**) — **scanned in full below (`.tex` 140.2k chars)**.
    2. Le, Hobor (*ESOP 2018*, `10.1007/978-3-319-89884-1_14`) — Springer PDF returned `503` (residual).
    3. Le, Nguyen, Chin, Hobor (*ICFEM 2017*, `10.1007/978-3-319-68690-5_14`) — paywalled (residual).
    4. *ESOP 2018* proceedings volume (`10.1007/978-3-319-89884-1`).
    5. Le, Hobor, Lin (2017 tech report *"Complexity Analysis of Tree Share Operations"*, `CorpusId:9245611`, precursor to *APLAS 2018*).
  - `OCv2`: HTTP `200`, `0` records. `Crossref`: HTTP `404`.
- **2nd-hop citations:**
  - **`APLAS 2018` (`10.1007/978-3-030-02768-1_5`):** `OCv2=0`, `S2 DOI=0`; `S2 ARXIV:2010.02340` returned `429` (stopped immediately!).
  - **`ESOP 2018` (`10.1007/978-3-319-89884-1_14`):** `OCv2=6`, `S2=13/13` (incl. `2508.18115`, `2205.11325`, `10.1145/3563326`, `10.1145/3498697`, `10.4230/LIPIcs.ITP.2026.27`, `10.1007/978-3-030-53291-8_13`, `10.1007/978-3-030-44914-8_6`, `10.1145/3290385`, `10.1145/3839488`, `10.1016/j.jlamp.2026.101187`, `AFP Unbounded Separation Logic`).
  - **`ICFEM 2017` (`10.1007/978-3-319-68690-5_14`):** `OCv2=2`, `S2=6/6` (incl. *APLAS'18*, *ESOP'18*, Viper 2021 thesis, Paraskevopoulou 2020 PhD thesis).
  - `S2 CorpusId:9245611`: HTTP `429` (stopped immediately).

## 4. OA Full-Text Scans

1. **`arXiv:2010.02340`** (Le, Hobor, Lin, *"Complexity Analysis of Tree Share Structure"*, *APLAS 2018*, `.tex` tarball 140,219 chars across `intro.tex`, `pre.tex`, `complex1-3.tex`, `conclude.tex`, `formula.tex`, `appendix.tex`):
   - **Confirms main question STILL OPEN** in `conclude.tex`:
     > *"We do not know if the Boolean operators $(\sqcup, \sqcap, \bar{\cdot})$ in combination with the left-sided multiplication ${_\tau\bowtie}$ is decidable (existential or first order, with or without the right-sided multiplication $\bowtie_\tau$). Determining if the existential theory with the Boolean operators and *unrestricted* multiplication $\bowtie$ is decidable also..."*
   - **Prior art on companion positive remark only:** `complex3.tex` (`thm:rmodel`) proves that the *pure multiplicative* restricted structure $\mathcal{B} = (\mathbb{T}, \{_\tau\bowtie\}, \{\bowtie_\tau\})$ (no Boolean operators) is $\le_{\text{log-lin}}$-complete for $\mathsf{STA}(*, 2^{O(n)}, n)$ (elementarily decidable via unique prime factorization). `TARGET.md` should cite `APLAS 2018` / `arXiv:2010.02340` for this positive companion remark rather than treating it as new.
2. **`arXiv:2508.18115`** (*Compositional Verification in CSL with Permissions Regions*, 2025, `.tex` 149,147 chars): mentions `tree share` once in related work (ShareInfer); 0 hits on `FSTTCS`/`bowtie`/`semi-automatic`.
3. **`arXiv:2205.11325`** (*Sound Automation of Magic Wands (extended)*, 2022, tarball 251,656 B): 0 hits on `tree share` / `semi-automatic` / `bowtie` / `FSTTCS`.

## 5. Mandatory Registries & Search Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
  - `'FSTTCS.2016.19'` -> `counts={}`
  - `'semi-automatic'` -> `counts={'report': 6}` (none related to tree shares / automatic structures; inspected matching lines)
  - `'tree-share'` / `'tree share'` -> `counts={'outclaim': 1, 'report': 52}` (unrelated; `outclaim` is `IIS-C-4039` LP; tree/plane-tree/dice hits only)
- **`lefttosolve.com`:** `q=FSTTCS.2016.19` -> HTTP `200`, `total=2486` (unmatched fallback / unrelated).
- **`hexagonmath.org`:** `FSTTCS.2016.19` -> HTTP `200`, `total=0`.
- **`zenodo.org`:** `FSTTCS.2016.19` -> HTTP `200`, unrelated hit (`zenodo.5623497`).
- **`hal.science`:** `FSTTCS.2016.19` -> HTTP `200`, `numFound=0`.
- **`datacite.org`:** `FSTTCS.2016.19` -> HTTP `0` (read timeout — residual).
- **`figshare.com` (POST):** `FSTTCS.2016.19` -> HTTP `200`, unrelated hit (`10.1371/journal.pone.0364471.t019`).
- **`GitHub`:**
  - repos/issues `"FSTTCS.2016.19"` -> `0` / `0`.
  - repos `"tree share" automatic` -> `0`; repos `"tree shares" undecidable` -> `0`; issues `"tree shares" undecidable` -> `46` (top 10 inspected, all unrelated CI/git worktree noise).
- **`arXiv API`:**
  - `all:"tree share"` -> 10 hits (only `2010.02340v1` relevant, scanned above).
  - `all:"tree shares"` -> 10 hits (only `2010.02340v1` relevant).
  - `all:"semi-automatic" AND all:"tree" AND all:"share"` -> 1 hit (`2607.08801v2`, privacy detection — unrelated).
- **`search_web` queries:**
  1. `"FSTTCS.2016.19" OR "10.4230/LIPIcs.FSTTCS.2016.19"`
  2. `"semi-automatic" "tree-share" OR "tree share" "automatic structure" OR "undecidable"`
  3. `"Decidability and Complexity of Tree Share Formulas" "Hobor"`
  4. `"Xuan Bach Le" thesis OR dissertation "tree share" OR "permission"`
  5. `"tree share" OR "tree shares" "undecidable" "first-order" OR "Minsky" OR "multiplication"`
  6. `"tree share" "automatic" "Hobor" OR "Dockins" OR "Wang" OR "Lin"`
  7. `"Disjoint Fractional Permissions in Verification" "semi-automatic" OR "undecidable" OR "automatic"`
  8. `"Complexity Analysis of Tree Share" "semi-automatic" OR "automatic" OR "undecidable"`
  9. `"Disjoint Fractional Permissions in Verification" "scholarbank.nus.edu.sg" OR "pdf"`
  10. `"Complexity Analysis of Tree Share Operations" "Le" "Hobor" "Lin"`
  11. `"Boolean operators" "left-sided multiplication" "tree share" OR "tree shares"`

## 6. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`** (`$0` daily budget until `2026-12-25T04:40Z`): re-check `FSTTCS.2016.19` and `arXiv:2010.02340` citers after reset (`S2 ARXIV:2010.02340` & `CorpusId:9245611` both returned `429`).
2. **Xuan-Bach Le (2017) PhD thesis:** *Disjoint Fractional Permissions in Verification: Applications, Systems and Theory*, NUS (archived at ScholarBank@NUS — full PDF not fetched; verify it does not include an undecidability proof of $\mathcal{T}_{LR}$ omitted from *APLAS 2018*).
3. **Unscanned *FSTTCS'16* citers:** *ESOP 2018* (`10.1007/978-3-319-89884-1_14`, Springer `503`), *ICFEM 2017* (`10.1007/978-3-319-68690-5_14`, paywalled), 2017 tech report (`CorpusId:9245611`).
4. **2nd-hop *ESOP'18* / *ICFEM'17* citers** not scanned (most concern rational/region permissions rather than tree-share Boolean+bowtie logic, incl. `ITP.2026.27`, `10.1145/3839488`, `10.1145/3563326`, `CAV'20`, `ESOP'20`).
5. **`DataCite`** timed out (`HTTP 0`).
