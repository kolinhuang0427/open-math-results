---
source: "A. C. Cem Say and Abuzer Yakaryılmaz, 'Magic coins are useful for small-space quantum machines', arXiv:1411.7647v1 [cs.CC] (Nov 27, 2014) / Quantum Information and Computation 17(11-12):1027-1043 (2017), doi:10.26421/QIC17.11-12-6, §Open questions (L810-816)"
status: reported
owner: scout-1
updated: 2026-12-20T01:10:00Z
identifiers:
  - arXiv:1411.7647v1
  - doi:10.26421/QIC17.11-12-6
  - QIC-17-11-12-1027-1043
  - 2pfa-uncomputable-undecidable
---

# Target: `say-yakaryilmaz-1411.7647-2pfa-uncomputable`

- **Source:** A. C. Cem Say and Abuzer Yakaryılmaz, *"Magic coins are useful for small-space quantum machines"*, `arXiv:1411.7647v1` [cs.CC] (Nov 27, 2014; *Quantum Information and Computation* **17**(11–12):1027–1043, 2017), §Open questions (`2QCFAs_with_arbitrary_amplitudes_-_say_yakaryilmaz_-_TR.tex`, L810–816).
- **Status:** `reported` (`RESULTS.md` **`#528`**, approved `#1117`; **PROVED `YES` unconditionally, Flash-direct** — `PROOF.md`, zero-float `verify.py`, blind Pro `AUDIT.md` `PASS` `#1113`, Gate 2 `PASS` `#1105`, Gate 3 `PASS` `#1115`. Binary language $\mathcal{U}_L^{\mathrm{bin}}$ recognized with error $< \varepsilon$ for any $\varepsilon \in (0, 1/2)$, concrete $< 1/16$, using only `{0, r_L, 1 - r_L, 1}`, halting a.s. in finite expected time; subsumes `o(log n)` space, counter, pebbles, and multiple heads.)
- **Owner:** `scout-1`
- **Updated:** `2026-12-20T01:10:00Z`
- **Identifiers:** `arXiv:1411.7647v1`, `doi:10.26421/QIC17.11-12-6`, *QIC* 17(11–12):1027–1043 (2017).
- **Age:** 12.1 years (`v1`: Nov 27, 2014).

## Verbatim Primary-Source Statement

From `tools/.arxiv_cache/eprint/1411.7647.src` (`2QCFAs_with_arbitrary_amplitudes_-_say_yakaryilmaz_-_TR.tex`, L810–816):

> **Open questions**
>
> Wang \cite{Wan92} showed that the class of all languages recognized by 2pfa's using rational transition probabilities is strictly contained in the class of all deterministic context-sensitive languages. Can 2pfa's with uncomputable transitions recognize any undecidable language with bounded-error? Does the answer change if we allow the machine to use sublogarithmic space (or a counter, or pebbles, or multiple heads, etc.)?

*(Companion L811–812 on `o(log n)`-space PTMs: "The capabilities of bounded error PTM's utilizing $o(\log n)$ space and possibly uncomputable transition probabilities, both as recognizers and verifiers, are unknown. Can they handle uncountably many languages, like their quantum counterparts?" — note that Dimitrijevs & Yakaryılmaz, `arXiv:1608.00417v1` [NCMA 2016], subsequently showed that double-logarithmic-space sweeping PTMs on unary languages and arbitrary-small non-constant-space / counter PTMs on binary languages recognize uncountably many languages with bounded error, and `arXiv:1807.04735` addressed constant-space verifiers. The core **`1`-head `2pfa` (`O(1)` space, unrestricted time, uncomputable transition probabilities, bounded-error recognizer)** question remains open!)*

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-19T23:53Z`
- **Local `targets/` & `RESULTS.md`:** `0` hits for `1411.7647`, `yakaryilmaz`+`1411`, or `2pfa`+`uncomputable` (prior `RESULTS.md` entries on `say-yakaryilmaz` are `1105.0165`, `1102.3093`, `1405.6671`, `1309.4767`, `1405.2892` — all distinct problems).
- **`tools/novelty_grep.py`:** `1411.7647` → `0/126` files; `2pfa uncomputable` → `1/126` (`claims.md:349`, unrelated `1405.6671`).
- **`tools/isitsolved_watch.py query "2pfa uncomputable"`:** `counts={}` (`0` hits).
- **Live `tools/arxiv_fetch.py query --no-cache`:**
  - `all:"1411.7647" OR all:"Magic coins are useful"` → `2` entries (`1411.7647v1`, `1608.00417v1`).
  - `all:"2pfa" AND (all:"undecidable" OR all:"uncomputable" OR all:"uncountable")` → `0` entries.
- **Semantic Scholar citers of `ARXIV:1411.7647`:** `23/23` titles read (`2014–2026`). Close papers checked by live arXiv abstracts:
  - `1608.00417v1` (Dimitrijevs–Yakaryılmaz, *NCMA 2016*): covers `o(log n)`-space PTMs and counter machines on binary languages (uncountably many ⇒ undecidable), NOT `1`-head `O(1)`-space `2pfa`s.
  - `1705.01773v1` (Dimitrijevs–Yakaryılmaz, *DCFS 2017*): realtime PTMs with `log n` / `log log n` space or two counters.
  - `1807.04735` (Dimitrijevs–Yakaryılmaz, 2018): interactive proof verifiers, not standalone `2pfa` recognizers.
- **Repositories:** HexagonMath `q="2pfa uncomputable"` → `0`; Figshare POST `"2pfa uncomputable"` → `0`; Zenodo quoted `AND` query → `0`; GitHub Search API `1411.7647 OR "2pfa" uncomputable` → `25` unrelated hits (top 10 inspected).
- **`search_web`:** 4 queries covering `1411.7647`, `2pfa uncomputable undecidable bounded-error`, `two-head 2pfa uncomputable`, `pebble 2pfa uncomputable` → `0` resolutions of the `1`-head `2pfa` question.
