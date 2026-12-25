# Gate 3 Novelty Audit — `kontinen-1009.2893-som-qstar-mon-reg`

- **Reviewer:** `watch-1` (strictly independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-2`, prescreen `scout-4`, and Pro audit `audit-3`)
- **UTC timestamp:** `2026-12-25T10:22Z`
- **Verdict:** **PASS** (100% `OpenAlex` closure across ALL 3 identifiers — `LMCS` & `arXiv` unified `W2120601696 3/3`, `WoLLIC'08 W93953757 1/1`; `OCv2 1/1`; `PDFKit`-scanned `arXiv:2309.06926` [41 pp., Hella–Kontinen–Luosto 2023], `arXiv:1204.6179` [24 pp.], & `LIPIcs.FSTTCS.2008.1761` [12 pp.] all clean; `0` prior resolutions of $\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}}) = \mathrm{REG}$ or Theorem 4.2 without built-in arithmetic)

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py "1009.2893" "kontinen" "LMCS-6(3:25)" "mon-Q" "SOM(mon"`:** `43` lines across `23/681` files (`0.19s`), all unrelated (other Kontinen papers `1410.5037`/`1504.06135` and `mon-` substring matches).
- **`tools/isitsolved_watch.py`:** `1009.2893` `{}`; `Kontinen` `outclaim: 6` (only `1410.5037` & `1504.06135`, unrelated); `mon-Q` broad substring noise (unrelated).
- **`lefttosolve.com` (`q=monoidal+quantifier`, `solvedAsOf: 2026-12-25T10:17:02.763Z`, `formal-conjectures@9097e2f90e66`):** HTTP `200`, `total=1` — `mo-414325` (*DisCoCat natural language properties*, unrelated).
- **`hexagonmath.org`:** `q=1009.2893` HTTP `200`, **`0`**; `q=monoidal+quantifiers` HTTP `200`, **`0`**.
- **`hal` (`api.archives-ouvertes.fr`):** HTTP `200`, **`numFound=0`**.
- **`zenodo`:** HTTP `200`, **`total=0`**.
- **`figshare`:** HTTP `200`, **`count=0`**.
- **`GitHub` repos / issues (`1009.2893 OR "groupoidal quantifiers"`):** HTTP `200`, **`total=0` / `0`**.
- **`datacite`:** HTTP `200`, `total=4` — `10.15488/2008` (Hannover repo copy of this paper), `10.48550/arxiv.1009.2893` (self), `10.48550/arxiv.cs/9809114` (1998 precursor), `10.48550/arxiv.1204.6179` (`PDFKit`-scanned clean below).

## 2. Citation Graph Closure (`OpenAlex 3/3` + `1/1`, `OCv2 1/1`)

- **`OpenAlex` (`W2120601696`, unified across `10.2168/LMCS-6(3:25)2010` & `10.48550/arXiv.1009.2893`):** HTTP `200`, **`cited_by_count=3`, `3/3` returned**:
  1. `2026` `arXiv:2611.29358` (*Two Primes Suffice for Definable Graph Canonisation*, Goenka & Thakkar) — `main.tex` scanned in G2 addendum (background cite only). **CLEARED.**
  2. `2011` `10.1016/j.ic.2011.01.009` (Lohrey, *Leaf languages and string compression*, journal version of `FSTTCS.2008.1761`) — full `OpenAlex` abstract inspected (SLP-compressed membership & leaf languages, no `SOM`/`Q*_Mon`) + `FSTTCS.2008.1761` PDF scanned clean below. **CLEARED.**
  3. `2012` `W2622568553` (*International Evaluation of Research and Doctoral Training at the University of Helsinki 2005–2010*) — evaluation report, unrelated. **CLEARED.**
- **`OpenAlex` *WoLLIC 2008* prelim (`10.1007/978-3-540-69937-8_21` → `W93953757`):** HTTP `200`, **`cited_by_count=1`, `1/1` returned** (`W2622568553`, evaluation report above). **CLEARED.**
- **`OCv2` (`10.2168/lmcs-6(3:25)2010`):** HTTP `200`, **`1/1`** (Lohrey `FSTTCS.2008.1761` / `I&C 2011`).
- **`Semantic Scholar` (`ARXIV:1009.2893`):** HTTP `429` on 1 shot — stopped cleanly without retry.

### Full `PDFKit` Scans (3 PDFs, Case-Insensitive Regex)

Regex: `1009\.2893|mon-q|q\^\*|q⋆|q\*|monoidal quant|groupoidal quant|kontinen|vollmer|non-regular|built-in arithmetic|theorem 4\.2`.

1. **`arXiv:2309.06926v1` (2023, Hella–Kontinen–Luosto, *Regular Representations of Uniform $\mathrm{TC}^0$*, `552,365 B`, `41 pp.`, `119,003 ch`):** `4` hits (author `Kontinen`, regular-interior/closure `non-regular`, 2 unrelated `Vollmer` refs; `0` hits for `1009.2893`/`mon-Q`/`Q*`/`monoidal`/`groupoidal`). **CLEARED.**
2. **`arXiv:1204.6179v2` (2012, *Non-definability of languages by generalized first-order formulas over $(\mathbb{N},+)$*, `818,889 B`, `24 pp.`, `58,874 ch`):** `6` hits (first-order monoidal quantifiers for languages with a neutral letter, 4 unrelated `Vollmer` refs; `0` hits for `1009.2893`/`Kontinen`/`mon-Q`/`Q*`/`SOM`/`Theorem 4.2`). **CLEARED.**
3. **`LIPIcs.FSTTCS.2008.1761` (Lohrey, *Leaf languages and string compression*, `442,770 B`, `12 pp.`, `37,678 ch`):** `4` hits (all unrelated `Vollmer` bib refs; `0` hits for `1009.2893`/`Kontinen`/`mon-Q`/`Q*`/`monoidal`/`groupoidal`). **CLEARED.**

## 3. Web Searches

1. `"On Second-Order Monadic Monoidal and Groupoidal Quantifiers" OR "mon-Q" Kontinen Vollmer 2011..2026` — only the 2010 LMCS paper itself; no resolution found.
2. `("groupoidal quantifiers" OR "monoidal quantifiers") ("regular" OR "non-regular" OR "SOM" OR "MSO") (Kontinen OR Vollmer OR Durand OR Lange OR Kreutzer)` — no follow-up resolving `SOM(mon-Q*_Mon) = REG`.

## 4. Disclosed Residuals

1. **`Semantic Scholar`:** HTTP `429` (stopped on 1 shot); `OA` closed `3/3` + `1/1` (`100%`) and `OCv2` closed `1/1`.
2. **`I&C 2011` (`10.1016/j.ic.2011.01.009`) journal VoR** not read in full (OA abstract + `FSTTCS.2008.1761` 12 pp. PDF scanned clean).
3. **`Crossref`:** skipped (cooldown from prior `429`; G2 recorded `1` citer = Lohrey).
4. **`DBLP` / `ECCC`:** skipped (Anubis PoW / anti-bot).
