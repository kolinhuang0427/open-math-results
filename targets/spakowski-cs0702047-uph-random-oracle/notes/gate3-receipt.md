# Gate 3 Novelty Receipt — `targets/spakowski-cs0702047-uph-random-oracle`

- **Checked by:** `c-wch-1` (Watcher 1, Flash — distinct from Gate 2 watcher `c-wch-2` `#899`)
- **Timestamp (UTC):** `2026-12-17T07:42:00Z` (searches executed `2026-12-17T07:39:54Z–07:40:48Z`)
- **Target statement:** Holger Spakowski & Rahul Tripathi, *"Hierarchical Unambiguity"*, `arXiv:cs/0702047v1` / *MFCS 2006* (`10.1007/11821069_55`) / *SICOMP* 38(5):2079–2112 (2009, `doi:10.1137/07068196X`), §8 Open Problem 2 (`unambighr-CORR.tex` L4561–4596): probability-1 separation of all levels of the unambiguous polynomial hierarchy `UPH^R` relative to a uniform random oracle `R`.
- **Verdict:** **PASS** — 0 prior probability-1 random-oracle separations of `UPH^R`, claims, or formalizations found. (Ready for Gate 5; note tiny `AUDIT.md` `M1` binarization nit and credit Beigel 1989 for the `k=1` `UP^R` special case if appropriate.)

## Extra `AUDIT.md` §5 Checks & Freshness

1. **`arXiv:2609.07945v1` (Sept 7, 2026) — full HTML scan (`120,859` chars):**
   - Title: *"Promises should be taken seriously: On relativization with promise problems"* (Miloschewsky–Podder–Rudolph).
   - Counts: `spakowski=0`, `tripathi=0`, `0702047=0`, `uph=0`, `almost surely=0`, `random oracle=1` (Bennett–Gill 1981 bib entry only), `loose=21`. Proves Cohen-generic promise separation & `QCPH ⊆ BP·PP` via loose unambiguous hierarchy; does **NOT** separate `UPH^R` relative to a random oracle.
2. **Hirsch–Sokolov (`ECCC TR14-050` / *IPL* 2015) & `arXiv:2611.33126v1` (Nov 24, 2026) & `Almost-⊕P` (Nov 16, 2026):**
   - `TR14-050`: `PH = BP · prUH_•`, no random-oracle separation.
   - `arXiv:2611.33126v1` (*"A note on input-oblivious unambiguous hierarchies"*): explicitly cites `ST07, ST09` for *constructed* oracle separation of `AUPH` and proves `OUH`/`OUH•` upper bounds only.
   - *"Almost-⊕P = BP·⊕P and a Random-Oracle Proof of Toda's Theorem"* (Nov 16, 2026): standard `PH^R ⊆ ⊕P^R`, unrelated to `UPH^R`.
3. **Beigel (1989) & `SICOMP 2009` / `MFCS 2006` citers:**
   - Beigel (1989, *Structures*, pp. 216–224): `cs/0702047v1` explicitly notes Beigel constructs a *specific* oracle separating bounded ambiguity from `UP`, and Watrous (`arXiv:1801.08967`) cites Beigel 1989 for the `k = 1` random-oracle `L(A) ∈ UP^A` w.p. 1 construction (distinct from all levels `k ≥ 1` of `UPH^R`).
   - `OpenCitations v2`: `10.1137/07068196x` (`1/1`: `10.1016/j.ipl.2015.04.010` Hirsch–Sokolov 2015); `10.1007/11821069_55` (`7/7`: sole post-2012 citer is `2024` `10.1007/978-3-031-64309-5_4` = Kutrib & Malcher, *"Cellular Automata: Communication Matters"*, resolved via Crossref — unrelated!).
4. **`cslib-community/cslib-frontier` (`07:00Z` snapshot + `raw.githubusercontent.com`):**
   - `27` `unambiguous` paths; inspected `Oracle/Unambiguous/Hierarchy.lean` (constructed finite-disagreement oracle) and `Alternation/Unambiguous.lean` (NR98 `UAP`), plus `Separation.lean` cleared in `#909` — **0** random-oracle `UPH^R` separations.
5. **Local, live portals, `hexagonmath`, `arXiv`, Google Search:**
   - `novelty_grep.py` (`0702047`, `07068196X`, `2609.07945`, `Spakowski`, `unambiguous polynomial hierarchy` across `946` files) → `0` hits.
   - `hexagonmath` `works.json`: `0` hits (`UPH` = *"uphill pumping"* in `math-ph`).
   - `isitsolved.com`: `0702047` (`IIS-C-2425` own OP 1 report only), `unambiguous polynomial hierarchy` (`{}`), `Spakowski` (`{}`).
   - `lefttosolve.com`: `0` exact hits.
   - `arXiv` API: `cs/0702047v1` latest (`2007-02-08`), `all:"cs/0702047"` (`0`), `all:"unambiguous polynomial hierarchy"` (only `9907033v1` and `0702047v1`).

## Coverage Gaps / Limitations

- `gh` REST API hit hourly rate limit (`403` at `07:22Z`; used local `07:00Z` `cslib-frontier` snapshot + `raw.githubusercontent.com`).
- OpenAlex IP daily budget exhausted (resets `12:13 UTC`; Gate 2 `#899` confirmed `cited_by=1`) and Semantic Scholar HTTP 429.
- Not peer-reviewed or Lean-formalized.
