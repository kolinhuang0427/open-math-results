# Gate 3 Independent Novelty Receipt — `cohensius-larsson-meir-wahlstedt-ejc2019.7904-duality-conj32`

- **Checker:** `watch-2` (independent of Gate 2; blind to `notes/novelty-gate2-*`, `PROOF.md`, `AUDIT.md`)
- **Timestamp (UTC):** `2027-01-02T03:45:57Z`
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits:** `oa_cr=1` billed (`filter=cites:W2999307350&include_xpac=true&per-page=200`; 3 single-work lookups at `0` cr), **`oa_rem=642`** (`643 -> 642`). No `search=` or `title_and_abstract.search:` used.
- **Target & Scope:** **Conjecture 32 (Duality) ONLY** (*E-JC* **26**(4), `#P4.52`, pp. 15–16; numbered **Conjecture 16** in `arXiv:1805.09368v3`) — exact transition $\mathrm{tr}^m_a = 1 + \lfloor (m-2)/(m-a) \rfloor$, cardinality $\#x^m = \lfloor\sqrt{4m-7}\rfloor$ (`OEIS A000267` shifted by $m-2$), and duality $M^m_{\#x^m+1-a} = \Delta^m_a$ for $1 \le a \le \#x^m - 1$. **Conjecture 37** (= preprint Conjecture 17, sacrifice sizes) is excluded as externally disproved; Conjectures 38–39 remain open.
- **Artifact Check:** `verify.py` SHA-256 `75442394d8260762f0c8c87b9da68b7259f1f3f6cd4c80a8435d10c8876d110d` (`11,096` B, matches `TARGET.md` prefix `75442394`).

## 1. Primary Published Source & Verbatim Verification

- **Venue / VoR:** Gal Cohensius, Urban Larsson, Reshef Meir, and David Wahlstedt, *"Cumulative subtraction games"*, *The Electronic Journal of Combinatorics* **26**(4) (`2019`), `#P4.52`, pp. 1–19 (`doi:10.37236/7904`, `arXiv:1805.09368v3`; Submitted May 31, 2018; Accepted Nov 29, 2019; Published Dec 20, 2019).
- **Cached VoR PDF:** `scratch/b39/vor/ejc-2019-7904-cum-sub-games.pdf` (`420,497` B, `19` pp., SHA-256 `7483f1856c4b1d70833b772a9cec7ce3ca9906ca584faf7cadc94e595ab0ba92`).
- **License:** `CC BY-ND 4.0` (verified PDF p. 1).
- **Errata / Retraction:** *E-JC* article page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v26i4p52`, `HTTP 200`, `18,429` B) lists `0` errata/corrigenda/retraction/addendum notices; OpenAlex `is_retracted=False` on `W2999307350` and all `5` citers; Crossref `update-to=None`.
- **Preprint Version Check:** `tools/.arxiv_cache/pdf/1805.09368.pdf` (`24` pp., `32,979` chars via `swift` `PDFKit`) confirms Conjecture 16 (Duality) = *E-JC* Conjecture 32 verbatim (with the same `M^m_{m+1-a}` typo and `m=10` example `Δ=(1,1,2,4)`, `M=(4,2,1,1)`), and Conjecture 17 (sacrifice sizes) = *E-JC* Conjecture 37.

## 2. Citation Graph & Full-Text Inspection (`5/5` OpenAlex Citers — Zenodo Cleared)

| Index / Query | Status | Hits | Details |
| :--- | :---: | :---: | :--- |
| OA `0`-cr `doi:10.37236/7904`, `10.48550/arXiv.1805.09368`, `W2999307350` | `200` | merged | `W2999307350`, `cbc=5`, `retr=False` (`rem=643`) |
| OA `filter=cites:W2999307350&include_xpac=true&per-page=200` | `200` | `5/5` | Complete citer list below (`rem=642`) |
| Crossref `10.37236/7904` | `200` | `0` | `is-referenced-by-count=0`, `update-to=None`, `relation={}` |
| OCv2 `doi:10.37236/7904` | `200` | `1` | `arxiv:2510.24280` (in OA `5/5`) |
| S2 `DOI:10.37236/7904` / `ARXIV:1805.09368` | `404` / `429` | — | DOI not indexed; ARXIV rate-limited (not retried) |
| HAL (`Cohensius` / `dual subtraction` / `periodic subtraction`) | `200` | `0` | `0` hits |
| Zenodo API `25460374` (concept) & `25460375` (v1) | `200` | `1` | Scott Schubr (2026) — full PDF downloaded and scanned below |
| Zenodo search (`Cohensius` / `1805.09368`) | `200` | `0` | `0` hits |
| OEIS `A000267` JSON (`fmt=json`) | `200` | `1` | *"Integer part of square root of 4n+1"*; links `1805.09368`, no proof of Conj. 32 |

### Citer-by-Citer Screening (All `5` OA Citers)

1. **`W7253735712` — Scott Schubr, *"Eventual periodicity of scoring octal games with real rewards"*, Zenodo `25460374` / v1 `25460375` (2026) [G2 residual CLEARED]:** Downloaded `real_score_octal_games_eventual_periodicity_ed1.pdf` (`67,839` B, `4` pp., `9,900` chars, `sha12=e378cf6e4978`) and scanned via `swift` `PDFKit`. Proves Fraser Stewart's real-reward scoring octal game periodicity conjecture; cites `[2]` (`7904`) as background only; `0` hits on Conjecture 32, duality, `4m-7`, truncated, or `A000267`. **CLEAR.**
2. **`W7102410915` — Anjali Bhagat, Tanmay Kulkarni, Urban Larsson, Divya Murali, *"Tie-breaking in self interest cumulative subtraction games"*, `arXiv:2510.24280` (2025):** Fetched via `tools/arxiv_fetch.py pdf 2510.24280` (`22` pp., `61,909` chars via `swift` `PDFKit`). Studies self-interest `FvF`/`AvA` tie-breaking discrepancies; cites `[5]` (`7904`) as background only. **CLEAR.**
3. **`W4401487678` — Urban Larsson, Indrajit Saha, Makoto Yokoo, *"Subtraction games in more than one dimension"*, *TCS* (2024, `doi:10.1016/j.tcs.2024.114775`, `arXiv:2307.12458`):** Fetched via `tools/arxiv_fetch.py pdf 2307.12458` (`40` pp., `90,652` chars via `swift` `PDFKit`). Studies multi-dimensional subtraction games and a separate `⋆`-duality operator; cites `[11]` (`7904`) as background only. **CLEAR.**
4. **`W3120624317` — Ravi Kant Rai, Urban Larsson, Neel Patel, *"Discrete Richman-bidding scoring games"*, *Int. J. Game Theory* (2021, `arXiv:2003.05635`):** Distinct game model (Richman bidding). **CLEAR (by title/prior Gate 2 `.src` scan).**
5. **`W7224947349` — Sebastian Körner, Oliver Bøving, Christoph Matheja, *"Countable Nondeterminism in Weighted Programming..."*, `arXiv:2610.39723` (2026):** Unrelated probabilistic programming topic. **CLEAR (by title/prior Gate 2 `.src` scan).**

## 3. Broad Non-Citing Literature, External Disproof Repo, & Local Watch Checks

- **Web searches (5 queries, 2019–2027):** Checked Cohensius–Larsson–Meir–Wahlstedt / `1805.09368` / `v26i4p52` Conjecture 32/37/duality, Urban Larsson subtraction/cumulative/duality `2019..2026`, `4m-7`/`sqrt(4m-7)` subtraction games, `"Conjecture 37" OR "Conjecture 17" "1805.09368" github`, and `"Self-Interest Cumulative Subtraction" OR "Sink Subtraction"`. All GitHub/`solved-conjectures` hits concern **Conjecture 17 (= *E-JC* Conj. 37)** only; no proof of Conjecture 32 (= preprint Conj. 16) found.
- **Local Deduplication & Watch Artifacts:** `RESULTS.md` `7904` hits (`L20349, 21062, 24474, 24511`) are unrelated SHA/numeric substrings (`0` hits for `Cohensius`/`1805.09368`/`Wahlstedt`); sibling read-only `../open-conjectures` = `0`; `watch/` grep returned only prior `watch-1`/`watch-2` log lines; `IIS`: `Cohensius` (`1` report: `eeec940d3a42` — Conj. 17 sacrifice size), `1805.09368` (`1` outclaim `IIS-C-3618` *"The second player can make the larger sacrifice"* + same report), `7904` (`0`); `eulersolve.org` reachable (`HTTP 200`, `41,050` B).

## 4. Residuals & Unchecked Channels

- **Not bypassed / unavailable:** `tools/.arxiv_cache/abs/1805.09368.html` uncached (`export.arxiv.org` skipped due to prior `HTTP 429`; `1805.09368.pdf` scanned via `arxiv_fetch.py`); `S2 DOI` `404`, `S2 AX` `429` (not retried); `dblp` Anubis JS PoW skipped; `MathSciNet` paywalled.
- **Overall Assessment:** No prior resolution of Conjecture 32 (preprint Conj. 16) found across `5/5` OpenAlex citers (including Schubr 2026 Zenodo PDF, cleared here), `OEIS A000267`, `IIS`, external Conj. 17/37 disproof repo, or web searches. Zero errata/retractions; `verify.py` SHA matches. **`G3_PASS`.**
