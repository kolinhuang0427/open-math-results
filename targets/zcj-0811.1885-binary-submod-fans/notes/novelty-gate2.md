# Gate 2 Novelty Receipt — `zcj-0811.1885-binary-submod-fans`

- **Checked UTC:** `2026-12-12T03:27:55Z–03:29:35Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found disproving Živný–Cohen–Jeavons Conjecture 20 (`arXiv:0811.1885v1` / *Discrete Applied Mathematics* 157(15):3347–3358, 2009, `DOI:10.1016/j.dam.2009.07.001`, `main.tex` L1188–1190: `Γ_{sub,k} ∩ ⟨Γ_{sub,2}⟩ = Cone(Γ_{fans,k})`) or exhibiting the `k = 5` counterexample `f*(x_1..x_5) = -x_5 · max(0, x_1 + x_2 + x_3 + x_4 - 1)`.

## Sources & Exact Queries

1. **Published Journal Author Copy (`zcj09dam.pdf`, July 16, 2009):**
   - Confirmed via indexed snippet of `https://www.cs.ox.ac.uk/standa.zivny/publications/zcj09dam.pdf` that *DAM* 157(15) retains verbatim: `Conjecture 20. For all k, Γ_{sub,k} ∩ ⟨Γ_{sub,2}⟩ ...`
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"0811.1885"`, `"dam.2009.07.001"`, `"Živný"`, `"Zivny"`, `"upper fan"`, `"submodular"`, `"quadratization"`.
   - Result: **0 relevant hits** (only unrelated surjective VCSP, submodular maximization/edge-cover, bisubmodular greedy, and graph-cut Lean files).
3. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"0811.1885"`, `"Zivny"`, `"Živný"`, `"upper fan"`, `"expressive power"`, `"submodular"`.
   - Result: **0 relevant hits**.
4. **Citation Tracking (`DOI:10.1016/j.dam.2009.07.001`):**
   - **Semantic Scholar: ALL 61/61 citing works fetched and screened (2008–2023):**
     - **6/6 closest arXiv citers — FULL eprints extracted & grepped** (`conjecture 20|upper fan|lower fan|\bfans\b|Gamma_\{.*fans|zcj|0811\.1885|promislow|expressible by binary`):
       1. `1410.8395` (Studený–Kroupa, *DAM* 206:122–151, 2016) — 0 hits for Conj. 20 / fans.
       2. `1612.06599` (Studený–Kroupa, *Basic facts concerning supermodular functions*) — cites `ZCJ09` only for "partial minimum" / expressibility.
       3. `1609.03137` (*On a general framework for network representability in discrete optimization*) — cites `ZCJ09` only for `⟨Γ_{sub,2}⟩ ⊉ Γ_{sub,4}`; 0 hits for Conj. 20 / fans / arity 5.
       4. `1608.01628` (*Binarisation for VCSPs*) — background citation only.
       5. `1404.6538` (Boros–Gruber, *On quadratization of pseudo-Boolean functions*) — background citation for degree-4 non-submodular quadratization only.
       6. `1404.6535` (Anthony–Boros–Crama–Gruber, *Quadratization of Symmetric Pseudo-Boolean Functions*) — 0 hits for Conj. 20 / fans.
     - Metadata fetched for `2303.05751` (Haiman–Yao 2023, generalized permutohedra/irreducibility), `2007.08075`, `2001.02817` (hypergraph cuts), `1207.6692` (CCJZ *SICOMP* 2013), `1505.00571`, `1402.0240`, `1110.0461` (McQuillan 2011, LSM).
5. **Web Search (`google_search`, 18 queries across 4 batches):**
   - Covered `0811.1885` / `10.1016/j.dam.2009.07.001` / `zcj09dam`, `Conjecture 20`, `site:cs.ox.ac.uk/standa.zivny`, Živný's *Constraints* 2010 (`zj10constraints-preprint.pdf`) and 2012 Springer book (`10.1007/978-3-642-33974-5_4`, Ch. 6 *Non-expressibility of Submodular Languages*), Anthony–Boros–Crama–Gruber *Math. Program.* 2016 (`Quadratization_web.pdf`), Ramalingam et al. (`1109.2304v2`), Charpiat (*CVPR 2011* / `inria-00616370`), Jegelka–Bilmes (`1402.0240v4`, `smin.pdf`), `1310.2841v2`, Studený–Kroupa 2016 (`stu-kro-DAM-2016.pdf`), `2402.14053v3`, and the exact counterexample formula `"x_1 + x_2 + x_3 + x_4 - 1"`.

## Near Misses Reviewed

- **`arXiv:1609.03137` (May 2017, *On a general framework for network representability*):** Restates `⟨Γ_{sub,2}⟩ ⊉ Γ_{sub,4}` from `ZCJ09`; studies network representability for `k`-submodular/bisubmodular functions, NOT Conj. 20 / fans / arity 5.
- **Anthony, Boros, Crama & Gruber (*Math. Program.* 2016, `Quadratization_web.pdf`):** Studies minimum auxiliary variables for *general* (non-submodular) quadratizations; cites `ZCJ09` only for degree-4 negative result.
- **Studený & Kroupa (*DAM* 206, 2016, `1410.8395`):** Core-based extremality criterion in the supermodular cone (does not characterize `⟨Γ_{sub,2}⟩ ∩ Γ_{sub,5}` or refute Conj. 20).

## Uncovered Gaps

- Paywalled full texts of Živný's 2012 Springer monograph (`10.1007/978-3-642-33974-5_4`) and Živný's 2009 Oxford DPhil thesis were not downloaded (screened via web/ToC snippets and Živný's Oxford publication page).
- `gh search code` was in shared HTTP 429 cooldown (`~1552s` reset at `03:04:13Z`, clears around `~03:30Z`); local watch snapshots (632 files) and live `isitsolved.com` were queried.
- OpenAlex free daily IP quota was exhausted earlier; relied on complete S2 list (61/61 citers of `10.1016/j.dam.2009.07.001`).
- X/Twitter not directly browsed.
