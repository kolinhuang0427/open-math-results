# Independent Check Report (`check-1`): `targets/alvarado-2019-i4-diamond-sandwich/`

**Verdict: `PASS`** (primary-source fidelity verified, zero-float independent verifier `notes/check-check-1.py` written blind to `verify.py` passed 100%, finder's `verify.py` passed separately).

**Gate 2 novelty status at time of check:** Pending (no `notes/novelty-gate2*.md` present yet). Do **not** start blind audit until Gate 2 passes.

---

## 1. Primary-Source Verification (Verbatim, Zero Drift)

All three cited arXiv sources were fetched and inspected independently:

1. **Alvarado, Dantas, & Rautenbach (`arXiv:1704.01922`, `main.tex`; *Ann. Oper. Res.* 280(1–2):47–63, 2019, DOI `10.1007/s10479-019-03174-6`):**
   - Section 1 (`L106–107`): verbatim match — *"we initiate the study of the graph sandwich problem for $\mathcal{F}$-free graphs, where $\mathcal{F}$ is a set of two non-isomorphic graphs of order four."*
   - `Instance` / `Task` / `Decision` (`L121–122`, `L140–149`): faithful synthesis with no quantifier drift; finite, simple, undirected graphs (`L114`). Note `L150–155` also shows the search and decision versions are polynomial-time equivalent.
   - Conclusion (`L2238–2239`): verbatim match — *"Figure \ref{fig1} shows eight open cases, and, since the hardness results were typically slightly harder to obtain, we tend to believe that most of the corresponding problems are hard."*
   - Figure 1 (`L354–916`), cell `%18`:
     - Outer frame: `\put(158,0){\framebox(18,37)[cc]{}}` (`L798`), blank label `\put(167,34.5){\makebox(0,0)[cc]{}}%18` (`L742`).
     - Bottom box: `\put(160,2){\framebox(14,14)[]{}}` (`L682`), containing **0** nonzero-length lines ($= I_4 = \overline{K_4}$; `L622` is zero-length).
     - Top box: `\put(160,18){\framebox(14,14)[]{}}` (`L712`), containing exactly **5** edges (`L728, L907, L909, L911, L913`): `(162,30)-(172,30)`, `(162,30)-(162,20)`, `(162,20)-(172,20)`, `(172,20)-(172,30)`, `(172,30)-(162,20)` ($= \mathrm{diamond}$). (Note: `L302` `(160,30)-(160,40)` lies in the earlier `picture` environment `L232–332`, not Figure 1.)
     - Complement pair: $\{K_4, K_2 + 2K_1\} = \{K_4, \overline{\mathrm{diamond}}\}$.
   - Eight blank cells in Figure 1: `%13, %14, %15, %17, %18, %22, %24, %31`.
   - Journal DOI `10.1007/s10479-019-03174-6` confirmed via web search (`Ann. Oper. Res. 280:47–63, 2019`).

2. **Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, `GSP_arxiv_update.tex`, updated 2026-12-10):**
   - Section 7 (`L1820–1828`): confirms `{I_4, P_4}`-free and `{I_4, C_4}`-free are resolved, followed verbatim by *"This leaves only six open cases"*.
   - `lem:kcolred` (`L1859`) and `cor:I4C4` (`L2037`) confirmed.

3. **Barto, Bulín, Krokhin, & Opršal (`arXiv:1811.00970v3`, `arxiv-v3.tex`; *J. ACM* 68(4), Art. 28, July 2021, DOI `10.1145/3457606`):**
   - `Theorem \ref{thm:hardness-k-vs-2k-1}` (`L1553–1556`): verbatim — *"Deciding whether a given graph is $k$-colourable or not even $(2k-1)$-colourable is NP-hard for any $k \ge 3$."* At $k = 3$, $\mathrm{PCSP}(K_3, K_5)$ is unconditionally $\mathsf{NP}$-hard.
   - Journal reference `J. ACM 68, 4, Article 28 (July 2021), 66 pages`, DOI `10.1145/3457606`, confirmed via arXiv/web search.

No quantifier drift, weakened hypotheses, or partial-case restriction found (`CHARTER.md` L15 satisfied: settles the full ADR19 Cell 18 decision problem, and search is poly-time equivalent per ADR19 L150–155).

---

## 2. Independent Zero-Float Verification (`notes/check-check-1.py`)

Written strictly from the primary-source definitions and `PROOF.md` (parsing **Appendix A directly from `PROOF.md`**, not from `notes/cert43.json` or `verify.py`), **before** reading `verify.py`. Pure Python stdlib, integer/bitwise arithmetic only (zero `float`, `complex`, `random`, or numeric division; `ast.Div` appears only once in `pathlib.Path / "PROOF.md"`).

Command:
`.venv/bin/python -B -W error -u targets/alvarado-2019-i4-diamond-sandwich/notes/check-check-1.py` -> **exit `0`, PASS**:

- **Appendix A direct parse (`PROOF.md`):** `43` canonical base graphs, `418` valid `D`-type entries, zero duplicates or unparsed text.
- **Per-base certificate checks (`B_1..B_{43}`):** Every `B_i` is `{K_4, K_2+2K_1}`-free with triangle `T={0,1,2}` and exact canonical interval partition `(R, S_a, S_b, S_c)`. Recomputing `\mathcal{D}(B_i)` from scratch across all `3 * 2^{|W|}` types (testing every 4-subset of `B_i \cup \{u\}`) matches Appendix A identically. Conditions `(C1)`, `(C2)`, and `(C3)` pass for all 43 bases (testing every 4-subset of `B_i \cup \{u_1, u_2\}` with `u_1 u_2 \in E`, and confirming `tm_1 = tm_2` always forces a `K_4`).
- **Canonical uniqueness & exhaustive enumeration:** All `43` Appendix A bases are pairwise non-isomorphic as `(T, W)`-marked graphs. Enumerating all `25` weakly decreasing tuples satisfying Claim 1(1)–(4) across all `8,847` cross-edge assignments confirms the `3` excluded tuples `(2,1,1,1)`, `(1,2,2,1)`, `(1,2,2,2)` yield `0` valid bases, the remaining `22` tuples match `PROOF.md` L83–86 verbatim, and all `153` valid labeled bases are `(T, W)`-isomorphic to an Appendix A base (every ID `1..43` hit).
- **Exhaustive small graphs (`n = 0..6`, all `32,768` labeled graphs at `n = 6`):** `(total_free, K3_free)` counts = `{0:(1,1), 1:(1,1), 2:(2,2), 3:(8,7), 4:(57,35), 5:(653,183), 6:(10659,752)}`. Every `K_3`-free graph is 4-colorable, every triangle-containing graph is 5-colorable, and complementation matches `{I_4, diamond}`-freeness on every graph.
- **Adversarial & Theorem 2 checks:** `W_5` is `{K_4, K_2+2K_1}`-free with `\chi(W_5) = 4`. `157` adversarial `D`-clone and greedy maximal `D`-extension graphs across all `43` bases are properly 5-colored by Appendix A. All `53` complete 3-partite graphs with `n <= 9` (and all 4-vertex profiles `(4),(3,1),(2,2),(2,1,1)`) are `{K_4, K_2+2K_1}`-free (complements `{I_4, diamond}`-free). Reduction sanity passes on `K_6` (no-instance) and `C_5` (yes-instance).

---

## 3. Manual Proof Walk & Comparison with Finder's `verify.py`

- **Manual check of `PROOF.md`:** Case 1 (`K_3`-free -> 4-colorable), Claim 1(1)–(6), Claim 2, Type-Coloring Extension Lemma, and Theorem 2 (NP membership + logspace reduction from `PCSP(K_3, K_5)` + completeness/soundness) have no logical gaps found.
- **Finder's `verify.py` (run separately after `check-check-1.py`):**
  `.venv/bin/python -B -W error -u targets/alvarado-2019-i4-diamond-sandwich/verify.py` -> **exit `0`, `PASS`**.
  Counts agree exactly (`8,847` cross-edge graphs, `153` valid -> `43` canonical bases, `721` free graphs for `1 <= n <= 5`).
- **Minor non-blocking note:** `TARGET.md` L59 counts `721` free graphs on `n <= 5` (summing `n = 1..5`; including the empty graph `n = 0` gives `722`). `W_5` establishes `4 <= max chi <= 5` as stated.
