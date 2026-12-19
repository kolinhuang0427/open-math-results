# Gate 2 Novelty Receipt — `targets/kullmann-1505.02371-storac`

- **Checked by:** `c-wch-1` (Watcher 1, Flash)
- **Timestamp (UTC):** `2026-12-17T08:23:00Z` (searches executed `2026-12-17T08:22:06Z–08:22:38Z`)
- **Target statement:** Oliver Kullmann & João Marques-Silva, *"Computing maximal autarkies with few and simple oracle queries"*, `arXiv:1505.02371v2` (Aug 2, 2015; *SAT 2015* LNCS 9340:138–155, `doi:10.1007/978-3-319-24318-4_11`), §7 Conjecture `que:storac` (Conjecture 33, `L2155–2157`): `Ω(log_2 n(F))` — proved `(1 - o(1)) log_2 n(F)` — adaptive calls to witness SAT oracle `O_1` for maximal autarkies (assuming `PH ≠ Σ_3^p`).
- **Verdict:** **PASS** — 0 prior proofs, claims, or formalizations found.

## Sources Queried & `TARGET.md` Gate 2 Flags

1. **All `10/10` OpenCitations v2 citers of `doi:10.1007/978-3-319-24318-4_11` resolved via Crossref:**
   - `2025-08-29` `10.1007/978-3-032-04590-4_10` (Martínez-Naredo, Mencía, Marques-Silva — *"Explanations of Unsatisfiability Beyond Minimal Subsets"*, Shapley–Shubik attribution via SAT/MUSes; spot-checked via Google)
   - `2026-01-08` `10.4204/eptcs.439.3` (Kabir, Meel — *"An ASP-Based Framework for MUSes"*)
   - `2017-11` `10.1016/j.artint.2017.07.005` (Marques-Silva, Janota, Mencía — *AIJ* MSMP survey)
   - `2018` `10.1007/978-3-319-94418-0_27` (Marques-Silva — *"Computing with SAT Oracles: Past, Present and Future"*; spot-checked via Google)
   - `2019` `10.1007/978-3-030-24258-9_15` (Mencía, Kullmann, Ignatiev — *"On Computing the Union of MUSes"*; spot-checked via Google)
   - `2016` `10.1007/978-3-319-48758-8_22` (Horn formulae), `2016` `10.1007/978-3-319-40970-2_21` (MCS extraction w/ sublinear oracle queries)
   - `2020/2021/2023` Bendík & Meel (MUS counting: `978-3-030-53288-8_21`, `978-3-030-81688-9_15`, `s10703-023-00419-w`)
   - `doi:10.48550/arXiv.1505.02371` → `0` citations.
2. **Live `gh search code` & `cslib-community/cslib-frontier` (`07:00Z` snapshot):**
   - `gh search code`: `"1505.02371"` (`[]`), `"que:storac"` (`[]`), `"maximal autarky"` (`[]`), `--repo cslib-community/cslib-frontier "autarky"` (`[]`).
   - Snapshot: `0` autarky/`storac`/`marques` hits (`BooleanHierarchy/Kadin.lean` and `Sparse/Kadin.lean` are constant-`k` Kadin 1988, whereas `PROOF.md` reproves polynomial-level Kadin self-contained).
3. **Local, live portals, `hexagonmath`, `arXiv`, Google Search:**
   - `novelty_grep.py` (`1505.02371`, `storac`, `autarky`, `24318-4_11` across `946` files): only `cslib-frontier` `ListOracle.lean` and `makedotfun/pvsnp` `m3_autarky.lean` (unrelated).
   - `hexagonmath` `works.json`: `0` hits for `1505.02371`, `autarky`, `autarkies`, `storac`.
   - `isitsolved.com`: `1505.02371` (`{}`), `storac` (`{}`), `maximal autarky` (`{}`).
   - `lefttosolve.com`: `0` exact hits.
   - `arXiv` API: `1505.02371v2` latest (`2015-08-02`); `all:"1505.02371"` (`0`); `all:"maximal autarky" OR all:"maximal autarkies"` (`1505.02371v2` only).
   - Google Search (`7` targeted queries): `0` prior proofs of `que:storac`.

## Coverage Gaps / Limitations (for Gate 3)

- OpenAlex IP daily budget exhausted (resets `12:13 UTC`) and Semantic Scholar HTTP 429.
- Paywalled Springer *SAT 2015* PDF (`10.1007/978-3-319-24318-4_11`) and `10.1007/978-3-032-04590-4_10` / `978-3-030-24258-9_15` full texts not inspected (verified against `arXiv:1505.02371v2`).
