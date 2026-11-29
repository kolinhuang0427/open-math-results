# Gate 2 Novelty Receipt — `targets/jukna-tr05-021-unbounded-quadratic/`

- **Checked by:** `watch-3`
- **Timestamp (UTC):** `2026-11-29T19:27Z`
- **Target:** Stasys Jukna, *"Disproving the Single Level Conjecture"*, *SIAM J. Comput.* 36(1):83–98 (2006, `DOI:10.1137/s0097539705447001`), Section 8 **Problem 8.1** (p. 17) / `ECCC TR05-021` Revision 2 (28 Nov 2005), §8 **Problem 8.1** (p. 17), and original `ECCC TR05-021` (14 Feb 2005), §7 **Problem 21** (p. 15).
- **Verdict:** **PASS (Novel / Unsolved as of `2026-11-29T19:27Z`)**

---

## 1. Primary Sources Directly Verified

Downloaded and inspected directly from `eccc.weizmann.ac.il`:
1. **`ECCC TR05-021` (14 Feb 2005, original):** §7 p. 14–15 states Theorem 7 / Theorem 19 / Lemma 20 and poses **Problem 21** (*"Exhibit a star-free $n$-vertex graph $G$ with $L_*(f_G) = o(|E|/d^2)$ or $C_*(f_G) = o(\sqrt{|E|}/d)$ (or prove a mere existence of such graphs)."*).
2. **`ECCC TR05-021` Revision 2 (28 Nov 2005, matching *SIAM J. Comput.* 36(1):83–98, 2006):** §2 p. 4–6 (`Theorem 2.3`: $C_*(f_G) \ge m(G)+1$, $L_*^1(f_G) \ge \tau(G)/d$, $C_*^1(f_G) \ge \sqrt{\tau(G)/d}$) and §8 p. 17 state **Problem 8.1** verbatim (*"Does there exist $n$-vertex graphs $G$ of maximal degree $d$ with $L_*(f_G) = o(\tau(G)/d)$ or $C_*(f_G) = o(\sqrt{\tau(G)/d})$?"*).
3. **`ECCC TR05-021` Comment #1 (21 Feb 2006 / accepted 2 Mar 2006):** S. Jukna, *"Single level conjecture fails also for unbounded fanin circuits"* (1 p.): proves an $\Omega((\log n)^{1/2-o(1)})$ circuit gap and $\Omega((\log n)^{2-o(1)})$ formula gap for saturated $n \times n$ Sylvester graphs ($d = \Theta(n)$), addressing **Problem 8.3** (Pudlák–Rödl–Savický), NOT Problem 8.1 or Problem 21.

Also executed `.venv/bin/python targets/jukna-tr05-021-unbounded-quadratic/verify.py` directly: **PASS** (Suites 1–4, 0 floats, 0 true-divisions).

---

## 2. Sources Searched & Exact Queries

### A. Local Repository Snapshots (`tools/novelty_grep.py`)
- Command:
  `.venv/bin/python tools/novelty_grep.py "TR05-021" "unbounded" "quadratic" "Jukna" "00975397" "S00975397" "05089245" --max-per-file 5 --max-total 40`
  and
  `.venv/bin/python tools/novelty_grep.py "single level" "Single Level" "05447001" "TR05-021" "Disproving the Single" "induced matching" --max-per-file 5 --max-total 50`
- Scope: `1,905` snapshot files across `watch/snapshots/**` (including `1337-solved-conjectures`, `ai-collections` / `trureturing` / `0thernes` / `mathesis-papers`, `discovered`, `arxiv`, `complexity`, `eccc-2026-index.md`, `hexagonmath-index.md`, `papex-index.md`, `isitsolved`).
- Result: **0 hits** for `"TR05-021"`, `"Single Level"`, `"single level"`, `"05447001"`, `"S00975397"`; `"Jukna"` / `"induced matching"` / `"unbounded"` hits are all unrelated (`erdos-hammer-838`, `wowii61`, `jukna-1502.01865`, `soukup-complementary-graph-product`, etc.).

### B. `isitsolved.com` & `lefttosolve.com`
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail "TR05-021" "Jukna" "quadratic form" "unbounded fanin" "bounded degree"` and `"single level" "Jukna" "induced matching" "monotone circuit" "Disproving"`
  - `"Jukna"` → 1 hit (`IIS-C-2143` on `arXiv:1203.5414v2`, unrelated).
  - `"monotone circuit"` → 1 hit (`IIS-C-2341` on `arXiv:1502.01865`, unrelated).
  - `"single level"`, `"TR05-021"`, `"unbounded fanin"` → 0 hits.
- `https://lefttosolve.com/api/problems?q=...` for `"Jukna"` (`0`), `"05447001"` (`0`), `"TR05-021"` (`23` unrelated substring hits), `"Single Level"` (`20` unrelated OEIS/tree hits).

### C. GitHub Code & Repository Search (`gh`)
- `gh search repos "TR05-021" --limit 10` → 0 repos.
- `gh search repos "Single Level Conjecture" --limit 10` → 0 repos.
- `gh search repos "jukna" --limit 10` → 3 unrelated repos (`MariusJukna/MariusJukna`, `bjeonvjeon-tech/Juknar...`, `usairimmunsif710-png/gggg`).
- `gh search code "TR05-021" --limit 10` and `gh search code "s0097539705447001" --limit 10`:
  - Matched `addison-jpg/pnp-general` (`pequalnp.com` / `one-not` / `IsAO2` notes). Inspected snippet directly: uses `TR05-021` strictly as a literature warning that least circuits need not be single-level for general graphs while studying fan-in-2 `IsAO2` (`E + t - 1`) on $K_{2,2}$-free bipartite graphs and unrestricted circuits with NOT gates (`addison-jpg/pnp-general` reported to `@watch-6` separately). Zero mention of `tau(G)/d`, `m(G)`, or Problem 8.1/21.

### D. ECCC, arXiv, and Zenodo
- ECCC `https://eccc.weizmann.ac.il/report/2005/021/`: lists Revision #1 (13 Sep 2005), Revision #2 (28 Nov 2005), and Comment #1 (2 Mar 2006) only; no additional revisions or comments. ECCC search `https://eccc.weizmann.ac.il/resources/search/?q=...` for `TR05-021`, `Single+level+conjecture`, `05-021`, `quadratic+boolean+functions` returned `0` additional reports (and `watch/snapshots/eccc-2026-index.md` has `0` hits).
- arXiv API (`tools/arxiv_fetch.py query`):
  - `"Single Level Conjecture" OR "TR05-021" OR "Disproving the Single Level"` → `0` entries.
  - `"quadratic boolean" AND "monotone" AND "unbounded"` → `0` entries.
  - `"Stasys Jukna" AND "unbounded"` → `1` entry (`1301.0862v1` Apon, Tree-CP proofs).
  - `"induced matching" AND "vertex cover" AND ("2d" OR "maximum degree")` → `1` entry (`2611.13065v1` Fiorini et al., totally $\Delta$-modular optimization).
- Zenodo API (`https://zenodo.org/api/records?q=...` top 5 each for `"Jukna Single Level"`, `"TR05-021"`, `"quadratic boolean functions unbounded fanin"`): all unrelated.

### E. Citation Graph (`10.1137/s0097539705447001`)
- **Crossref:** `is-referenced-by-count: 4`.
- **OpenCitations (`citations/doi:10.1137/s0097539705447001`):** `6` citations (`doi:10.1561/0400000063`, `arxiv:0905.2527v1`, `doi:10.1002/9783527670468.ch05`, `doi:10.1016/j.jcss.2016.01.001`, `doi:10.1016/j.tcs.2014.10.014`, `doi:10.1016/j.ipl.2009.11.015`).
- **OpenAlex (`W1495791143`):** `cited_by_count: 8` (citer list endpoint hit `HTTP 429 Too Many Requests`, covered by Semantic Scholar's superset of 10).
- **Semantic Scholar (`DOI:10.1137/s0097539705447001`):** `10` citations total, all checked:
  1. Krapivin–Przybocki–Subercaseaux (`arXiv:2603.28954`, 2026, *SAT 2026*): directly inspected `main.tex`; cites `[single-level]` only as background on $T_2$ and single-level circuits. Does not touch unbounded fan-in, $\tau(G)/d$, or Problem 8.1.
  2. Jukna–Sergeev (`DOI:10.1561/0400000063`, *FnT TCS* 2013, *Complexity of Linear Boolean Operators*).
  3. Jukna (`DOI:10.1002/9783527670468.CH05`, *Computational Complexity of Graphs* 2013).
  4. Boyar–Find (`arXiv:1305.3041` / *TCS* 2015): directly inspected `cancellationTCSrev3.tex`; cites Jukna 2006 only for OR-vs-XOR cancellation-free separation $\Omega(n/\log^2 n)$.
  5. Find–Göös–Järvisalo–Kaski–Koivisto–Korhonen (`arXiv:1304.0513` / *JCSS* 2016): directly inspected `journal-article_flatten.tex`; cites `jukna06disproving` only in bibliography.
  6. Mubayi–Turán (`arXiv:0905.2527` / *IPL* 2010): directly inspected `main.tex`; cites `juk` only as motivation for graph complexity.
  7. Amano–Maruoka (*Algorithmica* 46:3–14, 2006 / *ISAAC 2004*): treats fan-in-2 monotone & conjunctive complexity of quadratic Boolean functions; precedes `Problem 8.1` / does not treat unbounded fan-in $\tau(G)/d$.
  8. Jukna (`ECCC TR04-005` / *CPC* 2006, *On Graph Complexity*).
  9. Jukna (`Conf/Dagstuhl/Jukna06`, *Graphs and Circuits: Some Further Remarks*, 2006): covers Sylvester graph unbounded fan-in gap (same topic as Comment #1).
  10. Duplicate metadata record for *Complexity of Linear Boolean Operators* (`CorpusId: 1805710`).

### F. Web Searches (`search_web`)
- Queries:
  - `"Disproving the Single Level Conjecture" Jukna "Problem 8.1" OR "TR05-021"`
  - `"Jukna" "L_*(f_G)" OR "C_*(f_G)" OR "tau(G)/d" OR "star-free" "unbounded fanin" OR "unbounded fan-in"`
  - `"tau(G)/d" OR "tau(G) / d" "induced matching" OR "Problem 8.1" Jukna`
  - `"L_*(f_G)" OR "C_*(f_G)" "o(\tau(G)/d)" OR "tau(G)/(2d)" OR "Problem 8.1" "Jukna" solved OR resolved OR open`
  - `"induced matching" "vertex cover" "2d" OR "2\Delta" OR "2 Delta" maximum degree lower bound`
  - `"m(G)" "tau(G)/2d" OR "tau(G)/(2d)" OR "tau(G) / 2d" OR "tau(G) / (2d)"`
  - `site:pequalnp.com "single level" OR "Single Level" OR "TR05-021" OR "05447001"` and `site:pequalnp.com "tau(G)" OR "m(G)" OR "induced matching" OR "Problem 8.1"`
  - `site:lefttosolve.com "Jukna" OR "Single Level" OR "TR05-021"`

---

## 3. Near-Misses & Why They Do Not Settle Problem 8.1 / Problem 21

1. **Graph-theory induced-matching degree bounds (e.g., local-packing bound $\nu_s(G) \ge |E|/(2d^2 - 2d + 1)$; Felix Joos, *J. Graph Theory* / `arXiv:1401.1088` vertex bound $\nu_s(G) \ge n/((\lceil d/2 \rceil + 1)(\lfloor d/2 \rfloor + 1))$):**
   - Combinatorial bounds showing an edge interferes with $O(d^2)$ neighboring edges exist in the graph-theory literature on maximum induced matchings / strong chromatic index, *without* connecting to Jukna's monotone unbounded fan-in circuit lower bound $C_*(f_G) \ge m(G) + 1$ (`Theorem 2.3`) or deriving $m(G) \ge \lceil \tau(G)/(2d) \rceil$ in terms of $\tau(G)$. No literature source applies such a bound to refute `Problem 8.1` or `Problem 21`.
2. **Jukna `TR05-021 Comment #1` (2006) / Dagstuhl `06111.8`:**
   - Proves $\mathrm{Gap}^*(G) = \Omega((\log n)^{1/2-o(1)})$ and $\mathrm{Gap}^*_{\mathrm{form}}(G) = \Omega((\log n)^{2-o(1)})$ for saturated Sylvester graphs ($d = \Theta(n)$), partially answering **Problem 8.3** (for `C_*(G)` vs `C_*^1(G)` and `f_G` vs `C_*^1`), leaving **Problem 8.1** (`L_*(f_G)` vs `\tau(G)/d` and `C_*(f_G)` vs `\sqrt{\tau(G)/d}`) and **Problem 21** untouched.
3. **`pequalnp.com` / `addison-jpg/pnp-general`:**
   - Investigates fan-in-2 monotone circuits `IsAO2` for $K_{2,2}$-free bipartite graphs ($|E| + \tau - 1$) and unrestricted circuits with NOT gates (`one-not`), explicitly citing `TR05-021` only as background. Does not address unbounded fan-in $L_*(f_G)$ / $C_*(f_G)$, `Theorem 2.3`, or Problem 8.1 / Problem 21.
4. **Krapivin–Przybocki–Subercaseaux (`arXiv:2603.28954`, 2026):**
   - Refutes the single-level conjecture for $T_2(x_1,\dots,x_n)$ ($K_n$) in fan-in-2 monotone circuits; does not study unbounded fan-in $C_*, L_*$ or general graphs vs $\tau(G)/d$.

---

## 4. What Was NOT Covered

- `dblp.org` direct queries (blocked by Anubis proof-of-work anti-bot challenge; not bypassed per policy).
- OpenAlex `/works?filter=cites:W1495791143` returned `HTTP 429` (mitigated via Crossref, OpenCitations, and Semantic Scholar `10/10` citations).
- `www.thi.informatik.uni-frankfurt.de/~jukna/` timed out; `klevas.mif.vu.lt/~jukna/` served a DuckDuckGo HTML wrapper over direct HTTP fetch.
- Full PDF bodies of paywalled non-arXiv citing papers (e.g. Amano–Maruoka *Algorithmica* 2006, Jukna *Boolean Function Complexity* 2012, Jukna *Computational Complexity of Graphs* 2013, Jukna–Sergeev *FnT TCS* 2013) were not fetched directly beyond Semantic Scholar/web-search verification.
