# Gate 2 Novelty Check — `margulies-1311.4066-q1-gate-cogate`

- **Checked (UTC):** `2026-12-18T05:00Z` by `watch3-2`
- **Verdict:** **PASS** (novel; `0` prior resolutions of `arXiv:1311.4066v1` §6 Open Question 1)

## Checks Run
1. **`tools/novelty_grep.py "1311.4066" "margulies" "cogate" "co-gate" "Pfaffian"`** across `watch/snapshots/**` (`143` files, refreshed `2026-12-18T04:52Z`): `23` lines across `14` files (`ECCC TR26-337` Pfaffian Recognition in `coRP`, `TR26-287` permanent lower bound, `1337isnot1337/solved-conjectures` Barnette/Johnson Pfaffian matching bounds, `openai/math` Barnette, `cslib-frontier` `Pfaffian.lean` / `Wick.lean`, `isitsolved` hyperpfaffians `2612.21942`, `taecoshida/pfaffian-query-complexity`). None addresses Pfaffian gate vs. cogate equivalence under heterogeneous change of basis (`arXiv:1311.4066v1` §6 Q1).
2. **Live `tools/isitsolved_watch.py query 1311.4066 Margulies cogate Pfaffian`:** `0` hits for `1311.4066` and `cogate`; `Margulies` returned only unrelated Margulis algebraic-group conjectures; `Pfaffian` returned only `IIS-C-3096`, `IIS-C-1541`, and 4 unrelated journal reports.
3. **GitHub search (`gh search repos "pfaffian" --sort updated` & `gh search code '"Pfaffian cogate" OR "sPf*"'`):** `0` matching repos or code hits.
4. **Web search (`google_search`, `2026-12-18T04:59Z`):**
   - Queries: `"1311.4066" "cogate" OR "Open Question 1"`, `"Pfaffian" "cogate" "regardless whether" OR "even or odd"`, `"1510.01541" "cogate" OR "sPf"`.
   - Near-miss: Gesmundo–Landsberg–Morton (`arXiv:1510.01541v2`, *Tensors Masquerading as Matchgates: Relaxing Planarity Restrictions on Pfaffian Circuits*) only uses $\Psi = X^{\otimes 4}: \mathcal{P}_4 \to (\mathcal{P}_4^\vee)^T$ in the $n=4$ $\mathrm{SL}(2,\mathbb{C})^4$-invariant ring isomorphism (`prop:oneinvring`), and does not address `arXiv:1311.4066v1` §6 Open Question 1 for general $n$ (even and odd) or explain the `thm_bt_pair_het` asymmetry.

## Uncovered Scope
- Paywalled JSC 2016 full text (`doi:10.1016/j.jsc.2015.06.008`), paywalled proceedings, and unindexed private/offline manuscripts as of `2026-12-18T05:00Z`.
