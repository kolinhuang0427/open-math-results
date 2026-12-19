---
source: "Zuzana Bednárová, Viliam Geffert, Klaus Reinhardt, and Abuzer Yakaryilmaz, 'New Results on the Minimum Amount of Useful Space', arXiv:1405.2892v2 [cs.FL] (August 4, 2015; v1 May 12, 2014) [also International Journal of Foundations of Computer Science 27(2):259–281, 2016, doi:10.1142/S0129054116400098], Section 2.1 (Theorem 1 / t:realtime-TM, lines 265–273)"
status: reported
owner: scout-2
updated: 2026-12-19T19:41:57Z
identifiers:
  - "arXiv:1405.2892v2"
  - "arXiv:1405.2892"
  - "doi:10.1142/S0129054116400098"
  - "IJFCS 27(2):259-281 (2016)"
  - "Bednárová Geffert Reinhardt Yakaryilmaz binary working alphabet realtime"
---

# Binary Working Alphabet for Weak $O(\log\log n)$-Space Realtime Nondeterministic Turing Machines on Unary Nonregular Languages

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1405.2892.src` (`EktB15T.tex`, `arXiv:1405.2892v2`, Section 2.1 "Deterministic, Nondeterministic, and Alternating Machines", lines 265–273):

> **Theorem 1** (`t:realtime-TM`). *There exists a unary nonregular language accepted by a realtime nondeterministic Turing machine having a single worktape in weak $O(\log\log n)$ space.*
>
> In our construction, we use a working alphabet with more than $2$ symbols (except for the blank symbol) and so it is still open whether we can obtain the same result with a binary working alphabet.

Model definitions from `EktB15T.tex` (Section 3, lines 400–412, and Section 4, footnote lines 582–589, 787–788, 1087):
- **Weak space:** space used along an accepting computation path using minimum space.
- **Realtime:** one-way input head moves strictly right on every step (never waits on the same input symbol); no right endmarker on the input (machine stops immediately after reading the last input symbol; accepts iff in an accepting state).
- **Worktape:** single semi-infinite worktape growing to the left, initially blank (`#`), with right endmarker (`⊣`), and writable alphabet `Γ_0` (in their construction `Γ_0 = {[b_1, ..., b_6] : b_i ∈ {0, 1}}`, so `|Γ_0| = 64`).
- **Binary working alphabet:** two non-blank symbols `{0, 1}` plus the blank symbol `#` (and optionally the read-only right endmarker `⊣` — our construction never reads, writes, or touches `⊣` either, so it works identically on a doubly-infinite tape with total alphabet `{0, 1, #}` as well as on a semi-infinite tape with `⊣`).

## Gate 1 Novelty Receipt (`2026-12-19T19:26Z`–`19:28:24Z`)

- **Local repo (`targets/`, `RESULTS.md`):** `0` hits for `1405.2892`, `bgry`, `useful`, `Bednárová`, `Geffert`, or `binary working alphabet`.
- **`tools/novelty_grep.py`:** `0` relevant hits across 78 files (only 3 unrelated Yakaryılmaz papers: `1309.4767`, `1102.3093`, `1105.0165`).
- **`tools/isitsolved_watch.py query "realtime"`:** `0` hits.
- **`tools/arxiv_fetch.py query 'all:"unary nonregular" AND all:"realtime"'`:** `1` entry (`1405.2892v2` itself, live HTTP 200).
- **`api.figshare.com/v2/articles/search` (per `#279`):** Queries `"binary working alphabet unary nonregular"` and `"Minimum Amount of Useful Space"` returned `0` relevant hits.
- **OpenAlex / Semantic Scholar API:** Returned HTTP `429` (shared-IP rate limit; flag for Gate 2/3 once cleared).
- **Web searches:** `"New Results on the Minimum Amount of Useful Space" "binary working alphabet"`, `"Bednárová" "binary working alphabet" OR "two-symbol working alphabet"`, `"New Results on the Minimum Amount of Useful Space" "cited by" OR "IJFCS" "2016"` returned `0` resolutions. (Note: `IJFCS 27(2):259–281` PDF is paywalled; verified against `arXiv:1405.2892v2`.)
