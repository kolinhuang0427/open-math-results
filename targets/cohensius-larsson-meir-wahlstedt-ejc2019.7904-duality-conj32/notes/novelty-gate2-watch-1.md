# Gate 2 Pre-Claim Novelty Audit — `cohensius-larsson-meir-wahlstedt-ejc2019.7904` (Conjecture 32 ONLY)

- **Timestamp (UTC):** `2027-01-02T03:35:32Z`
- **Verdict:** **`G2_PASS`** (Conjecture 32 *Duality* ONLY; Conjecture 37 dropped as externally disproved)
- **OpenAlex credits used / remaining:** `oa_cr=1` / `oa_rem=645` (`x-ratelimit-remaining: 646` on 0-credit lookup of `W2999307350`; `1` credit on `filter=cites:W2999307350&include_xpac=true&per-page=200`; zero `search=` or `title_and_abstract.search:` queries)
- **Direct HTTP note:** Zero direct HTTP requests to `arxiv.org` or `export.arxiv.org`; all arXiv fetches used `tools/arxiv_fetch.py`.

## 1. Primary Source, Versions, License, and Errata

- **Paper:** Gal Cohensius, Urban Larsson, Reshef Meir, and David Wahlstedt, *"Cumulative subtraction games"*, *Electron. J. Combin.* **26**(4) (`2019`), `#P4.52`, `19` pp. (`doi:10.37236/7904`; Submitted May 31, 2018; Accepted Nov 29, 2019; Published Dec 20, 2019).
- **VoR PDF:** `scratch/b39/vor/ejc-2019-7904-cum-sub-games.pdf` (`420,497` B, SHA-256 `7483f1856c4b1d70833b772a9cec7ce3ca9906ca584faf7cadc94e595ab0ba92`, extracted via Swift `PDFKit`: `34,232` chars).
- **License & Errata:** `CC BY-ND 4.0` printed on PDF p. 1 footer (`Released under the CC BY-ND license (International 4.0)`). Crossref returns `update-to: None`; *E-JC* article view HTML (`v26i4p52`, `18,429` B) has `0` errata/corrigenda/retractions.
- **Post-publication arXiv revision (`arXiv:1805.09368v3`, updated `2020-02-13`):** `.src` fetched via `tools/arxiv_fetch.py` (`CSarXiv.tex`). Still states Conjecture 32 verbatim as open (`# x^m = floor(sqrt(4m-7))`, OEIS A000267, and `M_{m+1-a} = Delta^m_a` with the same published subscript typo for `#x^m + 1 - a`).
- **Scope note:** Claim is **Conjecture 32 (Duality) ONLY** (PDF pp. 15–16, verified in extracted text: `#x^m = floor(sqrt(4m-7))` and `M^m_{m+1-a} = Delta^m_a` [typo for `#x^m+1-a`], matching `m=10` example `Delta=(1,1,2,4), M=(4,2,1,1)`).

## 2. Citation Graph (`W2999307350`) and Follow-Up Checks

| Source | Status | Count / Fetched | Notes |
| --- | --- | --- | --- |
| OpenAlex `cites:W2999307350` (1 cr) | 200 | `5/5` | Larsson–Saha–Yokoo *TCS 2024* (`2307.12458`), Bhagat–Kulkarni–Larsson–Murali (`2510.24280`), Rai–Larsson–Patel *IJGT 2021* (`2003.05635`), Körner–Bøving–Matheja (`2610.39723`), Schubr 2026 (`Zenodo 25460374`) |
| Crossref | 200 | `0` (`update-to: None`) | Clean |
| DataCite | 404 | — | Crossref DOI |
| OpenCitations v2 | 200 | `1` | `arXiv:2510.24280` |
| Semantic Scholar | 404 | — | Not indexed under DOI |
| HAL API | 200 | `1,743` (noisy) | Generic subtraction hits; top 10 unrelated |

- **Full-text `.src` scans of `4/5` OpenAlex citers (`0` hits on Conjecture 32 / `4m-7` / `A000267`):**
  - **Larsson, Saha, and Yokoo (*TCS 2024*, `10.1016/j.tcs.2024.114775`, `arXiv:2307.12458.src`):** passing cite in "Other settings" summarizing zero-sum CS games; unrelated multidimensional impartial vector subtraction.
  - **Bhagat, Kulkarni, Larsson, and Murali (`arXiv:2510.24280.src`):** passing cite; studies PSPE tie-breaking in self-interest CS games.
  - **Rai, Larsson, and Patel (*IJGT 2021*, `10.1007/s00182-020-00753-x`, `arXiv:2003.05635.src`):** passing cite; discrete Richman-bidding scoring games.
  - **Körner, Bøving, and Matheja (`arXiv:2610.39723.src`):** passing cite; weighted programming example (full support only).
- **OEIS `A000267` (`https://oeis.org/search?q=id:A000267&fmt=json`):** Title *"Integer part of square root of `4n+1`"*. Since `a(m-2) = floor(sqrt(4m-7))`, David W. Wilson's May 26, 2005 formula `a(n) = |{floor(n/k) : k in Z+}|` directly matches the cardinality of `{1 + floor((m-2)/(m-a)) : 1 <= a <= m-1}`. Zero mentions of Cohensius, Larsson, cumulative subtraction, or game duality in `A000267` comments/formulas (only the integer-sequence identity itself).
- **External Conjecture 37 repository check:** Web search identifies Luke Michael Ayre's *"Reversing the order of sacrifices in cumulative subtraction games"* (counterexample `S_k = {8k+1, 17k+1, 18k+1, 19k+1, 21k+1}`, heap `73k+9`, sacrifices `2k` vs `3k`, disproving Conjecture 37 ONLY). `openai/math` `CONTENTS.md` contains `0` cumulative-subtraction entries, and `1337isnot1337/solved-conjectures/results` contains only `planar-subtraction-games` (unrelated).
- **Web searches (`5` queries):** Zero resolutions of Conjecture 32, `4m-7` CS transition formula, or truncated CS duality found.

## 3. Local Corpus and Snapshot Checks

- `RESULTS.md` (`7904` matches are SHA prefixes only), `INDEX.md`, `../open-conjectures/conjectures/`, and `targets/` (`larsson-1010.5816-conj-lk`, `meir-jair2566-scoring-general-utility` unrelated) are clean.
- `lefttosolve` `oeis-a000267` is the generic OEIS sequence entry (`mo-179040` unrelated); `hexagonmath` `conjecture 32` hit (`2612.09978v1`) is Sun's Conjecture 32 on central binomial seventh powers (unrelated); `eulersolve` clean.

## 4. Residual Gaps (Disclosed)

- **Scott Schubr (`Zenodo 25460374`, 2026 *Eventual periodicity of scoring octal games with real rewards*):** PDF download returned HTTP `429` (not retried; title indicates scoring octal games, unrelated to truncated CS duality).
- **Exact Conj. 37 GitHub repo URL:** `repos/openai/math/contents/solved-conjectures/solves/cumulative-subtraction-sacrifices` returned HTTP `404` (likely hosted under a different repo/owner such as a `solved-conjectures` mirror; not probed further).
- **HAL API** broad subtraction query returned `1,743` noisy records (only top 10 inspected).
