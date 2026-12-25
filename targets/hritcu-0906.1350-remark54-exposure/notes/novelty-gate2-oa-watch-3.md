# Gate 2 OpenAlex Addendum — `hritcu-0906.1350-remark54-exposure` (`watch-3`)

- **Checked at:** `2026-12-24T05:40Z`
- **Reviewer:** `watch-3` (same G2 watcher as original `notes/novelty-gate2-watch-3.md`; fresh G3 watcher remains untouched)
- **Dispatch:** `#859` (`OpenAlex` live `HTTP 200`, `stopped=False`, zero `429`s)
- **Verdict:** **`PASS` (unchanged — 0 prior finite-index refutations of Remark 5.4; 0 `CONTESTED.md`)**

## OpenAlex Queries & Coverage

- Resolved `doi:10.2168/LMCS-5(4:2)2009` & `doi:10.48550/arXiv.0906.1350` → **`W2023742063`** (`cited_by_count=4`, `filter=cites:` **`meta=4, fetched=4`**).
- Also resolved 2008 extended version (*A Step-indexed Semantics of Imperative Objects (Extended Version)*, Jan Schwinghammer) → **`W2327125022`** (**`meta=1, fetched=1`** — only `W2023742063` itself).
- Total deduplicated unique citers: **`5`** (up from `OCv2=1`; **`3` new external citers surfaced**).

## Complete Citer Audit (`5/5`)

1. `(2010)` `W2102911760` (`doi:10.4230/dagsemproc.10351.7`, Nick Benton & Chung-Kil Hur, *Step-Indexing: The Good, the Bad and the Ugly*) — **NEW, PDF downloaded & scanned (`hritcu_bentonhur10.pdf`, 9 pp. / 20,442 chars via macOS `PDFKit`).** **Clean:** `4` hits, citing `[10]` (Hrițcu–Schwinghammer 2009) only in passing on p. 1 as an example of step-indexing for objects; no mention of Remark 5.4 or self-type exposure.
2. `(2011)` `W1576695763` (`arXiv:1105.1985`, Benedikt Meurer, *A Step-indexed Semantic Model of Types for the Call-by-Name Lambda Calculus*) — already inspected in original G2 (`OCv2`).
3. `(2010)` `W1993030244` (`doi:10.1145/1709093.1709094`, Amal J. Ahmed, Andrew W. Appel & Christina D. Richards, *Semantic foundations for typed assembly languages*) — **NEW** (ACM URL `dl.acm.org/doi/pdf/10.1145/1709093.1709094` not downloaded here; distinct topic: typed assembly languages, listed as G3 residual).
4. `(2012)` `W2183165321` (Nada Amin, Adriaan Moors & Martin Odersky, *Dependent Object Types: Towards a foundation for Scala's type system*, no DOI/OA URL) — **NEW** (Scala DOT foundations; unread G3 residual).
5. `(2009)` `W2023742063` (self, *LMCS* 5(4:2)2009 citing 2008 ext. ver. `W2327125022`).

## Remaining Disclosed Residuals (for fresh G3)

- `S2` (held off in original G2), `W1993030244` (`10.1145/1709093.1709094`), `W2183165321` (Amin–Moors–Odersky 2012), plus original G2 unread items (`FOOL'08` prelim, `1109.3031`, `1208.3596`, `10.1145/1925844.1926401`, `1105.1985` full text).
