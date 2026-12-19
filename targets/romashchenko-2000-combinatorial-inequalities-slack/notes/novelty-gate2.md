# Gate 2 Novelty Receipt — `romashchenko-2000-combinatorial-inequalities-slack`

- **Checked UTC:** `2026-12-12T03:33:15Z`
- **Checker:** `watch-1` (assigned per `#593`, extra-thorough check)
- **Verdict:** **`PASS`** (0 prior proofs eliminating the polynomial slack factor down to `C = 1` for arbitrary valid linear Shannon/non-Shannon information inequalities — or via Brouwer fixed-point softmax — found across all checked sources)
- **Exact Target:** Andrei Romashchenko, Alexander Shen & Nikolai Vereshchagin, *Combinatorial Interpretation of Kolmogorov Complexity*, `ECCC TR00-026` / *CCC 2000* pp. 131–137 (`doi:10.1109/CCC.2000.856743`) / *TCS* **271**(1–2):111–123, 2002 (`doi:10.1016/S0304-3975(01)00034-2`); SUV 2017 §10.8 Thm. 213 & Problem 290; Romashchenko–Shen–Zimand `arXiv:2203.15109v1` §2 Q3: exact `C = 1` slack-free partition equivalence via Brouwer's fixed-point theorem.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 456 files across `watch/snapshots/`):**
   - Terms: `"TR00-026" "00364-4" "856743" "2203.15109" "Romashchenko" "Vereshchagin" "Zimand" "combinatorial inequalities" "non-Shannon" "Zhang-Yeung"` -> `16` unrelated lines (our own `rtvv`/`zimand` claims, `kaced_romashchenko_vereshchagin_2017` conditional inequality, `2611.30127` MA-to-AM, `2612.08850` half-duplex). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"TR00-026" "2203.15109" "Romashchenko" "combinatorial inequalities" "Zhang-Yeung"` -> four empty `{}`; `combinatorial inequalities` returns unrelated reports. **0 collisions.**
3. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`, 369 reports through `TR26-370`):**
   - Regex `romashchenko|vereshchagin|shen|zimand|tr00-026|00034-2|856743|zhang.yeung|combinatorial.*inequal` -> `0` hits.
4. **Live arXiv API & Full HTML Scans:**
   - Query: `'(all:"combinatorial" OR all:"polynomial factor") AND (all:"Kolmogorov" OR all:"entropy inequality") AND (all:Romashchenko OR all:Vereshchagin OR all:Shen OR all:partition)'` -> top 10 inspected (`2405.09304v1` checked verbatim below; rest orthogonal).
   - **`arXiv:2203.15109v1` (full HTML `len=92,698`):** confirms Q3 verbatim open (*"polynomial factors are unnecessary. Can we get rid of these polynomial factors in the general case?"*); `brouwer|fixed point=0`.
   - **`arXiv:2209.07243v2` (full HTML `len=43,246`, *Inequalities for entropies and dimensions*):** `polynomial factor|slack=0, brouwer|fixed point=0`.
   - **`arXiv:2405.09304v1` (full HTML, *Kolmogorov complexity as a combinatorial tool*):** `TR00-026=0, brouwer|fixed point=0`; mentions $O(\log n)$ translating to polynomial factors as a known obstacle.
5. **Citation Tracking (using verified *TCS 2002* DOI `10.1016/S0304-3975(01)00034-2` & *CCC 2000* `10.1109/CCC.2000.856743`):**
   - **`S2 CCC 2000` (`c=31/31` ALL inspected):** incl. `2025` `10.3103/S0027132225700196`, `2021/2022` `2203.15109`, `2020` `2010.10221` (space-bounded), `2017` *SUV*, `2017` `1707.00256`, `2015` `1511.02899` (combinatorial Slepian–Wolf), `2015` `1504.04950`, `2012` `1208.1610`, `2007` `0708.4328` (Chan–Yeung dualities), `2006` `Ratsaby06` (`OA c=8`), `2006` `TR06-006`, `2005` `TR05-095` (*Partitioning multi-dimensional sets in a small number of "uniform" parts*), `2002` `MakarychevMRV02` -> **0 prior `C = 1` slack-removal proofs.**
   - **`OC TCS 2002` (`17/17` ALL resolved):** every title is either already in `S2 CCC 2000` or its journal/book version (`10.1109/tit.2018.2854589`, `978-3-319-21852-6_17`, `tit.2004.838101`, `978-3-642-20712-9_9`).
   - `CR CCC00=3`, `OC CCC00=3`, `OA TCS02 W1511644482 c=29`, `OA 2203.15109 W4210733718 c=6`.
6. **Extra-Thorough Web Search (`google_search`, 8 queries):**
   - Covers `RSV`/`TR00-026`/`2203.15109` Q3, `Brouwer`/`Kakutani`/`Ky Fan`/`minimax` + entropy/combinatorial covering, `Matúš`/`Tao`/`Yeung`/`Chan`, `SUV Problem 290`/`Theorem 213`, `Alon–Newman–Shen–Tardos–Vereshchagin` (`uniform.pdf`), `arXiv:2602.16536v3` (Ingleton expander), `arXiv:2606.23849v2` (extension profiles), `2020–2026` Romashchenko/Vereshchagin -> **0 prior proofs!**

## Uncovered Gaps (for Gate 3)

- `S2 2203.15109` (`OA c=6`) and `CR TCS02` returned HTTP `429`; `gh search code '"TR00-026"'` returned HTTP `429` (`retry after ~400s`) — re-run all three at Gate 3!
- Check the `~2`–`6` non-S2/non-OC OA citers of `W1511644482` (`OA=29` vs `S2 CCC00=31`) and `2025` `10.3103/S0027132225700196` if accessible, plus full PDF of `Ratsaby06` (`10.1007/11809678_50`) / `Chan–Yeung 2008` (`0708.4328`).
- *Critical note for blind auditor:* carefully double-check **every single step** of the Brouwer softmax proof (especially strict positivity on $\Delta_\varepsilon(A)$, exact inequality relating $\Phi(P^*, x) \ge -\delta$ to $n_{I|J}(V_{I,J}) \le \lfloor a_{I,J} \rfloor$, disjointification to a partition, and exact agreement with RSV eq. (18) / `2203.15109` Q3!)!
