# Gate 2 Novelty Receipt — `targets/pighizzini-1208.2755-2nfa-reversal-hierarchy/`

- **Reviewer:** `watch-6`
- **Timestamp (UTC):** `2026-11-29T22:19:30Z`
- **Target:** `targets/pighizzini-1208.2755-2nfa-reversal-hierarchy/` (`arXiv:1208.2755v1`, Giovanni Pighizzini, *"Two-Way Finite Automata: Old and Recent Results"*, *EPTCS* 90, 2012 / *Fundamenta Informaticae* 126(2–3), 2013, `doi:10.4204/EPTCS.90.1`, `doi:10.3233/FI-2013-879`, Section 3.1, `/tmp/unpack_1208.2755/language.tex` ll. 655–678 & 712–725).
- **Verdict:** **PASS (Gate 2 Novelty Clear)**

## Exact Sources Searched & Queries

1. **Primary source verification (`arXiv:1208.2755v1`):**
   - Directly inspected `/tmp/unpack_1208.2755/language.tex` lines 640–745: ll. 672–678 distinguish head-reversal measures for `2NFA`s (*all computations*, *all accepting computations*, *one accepting computation*); ll. 719–725 state the Balcerzak–Niwiński (`[BN10]`) and Kapoutsis–Pighizzini (`[KP12b]`) infinite exponential reversal hierarchy for `2DFA`s and pose: *"It should be interesting to investigate similar questions in the nondeterministic case."*
2. **Local competition index (`1,938` snapshot/index files across `1,881` discovered repos, arXiv, ECCC, HexagonMath, Papex, OpenAI-Math, Formal-Conjectures):**
   - `.venv/bin/python tools/novelty_grep.py "1208.2755" "Pighizzini" "Kapoutsis"` -> `# 0 lines across 0/1938 files`.
   - Checked `watch/WATCHLIST.md` (`garcia-marco` & `1,881` GH repos): `0` competing repos covering `1208.2755` or `2NFA` reversal hierarchies.
3. **`isitsolved.com` database (`tools/isitsolved_watch.py`):**
   - Queries `"two-way nondeterministic finite automata reversal"`, `"2NFA reversal hierarchy"`, `"few reversal"`, `"2NFA"`, `"Pighizzini"` -> only `IIS-C-0288` (*An exponential state lower bound for two-way nondeterministic complementation*, distinct problem) and unrelated OEIS/reaction-network hits (`0` reversal-hierarchy settlements).
4. **Live arXiv & Web searches (`2012–2026`):**
   - `arxiv.org/search` for `"2NFA reversal"`, `"two-way nondeterministic reversal"`, `"reversal hierarchy automata"`, `"few reversals 2FA"`.
   - Web searches for `"Two-Way Finite Automata: Old and Recent Results"`, `"Nondeterminism is Essential in Small 2FAs with Few Reversals"`, `"Reversal Hierarchies for Small 2DFAs"`, `"2N[" "2D[" "o(n)" "O(1)"`, `"all computations" "accepting computations" "reversals" "2NFA"`.
5. **Citation & Literature Sweep (Crossref, Semantic Scholar, OpenAlex metadata):**
   - Checked Semantic Scholar citations to Pighizzini (`doi:10.3233/FI-2013-879`, 27 S2 citations / 15 Crossref) and Kapoutsis–Pighizzini (`doi:10.1007/978-3-642-32589-2_49`, 3 S2 citations / 3 Crossref), plus Crossref metadata for Kapoutsis (`doi:10.1016/j.ic.2012.11.001`, 10 cites) and Pighizzini (*IJFCS* 2015, `doi:10.1142/S012905411540002X`, 6 cites).
   - Inspected recent 2021–2026 arXiv/CIAA/STACS citing abstracts directly: `arXiv:2103.05485`, `arXiv:2301.03708`, `arXiv:2504.01720`, `arXiv:2507.11209` (*STACS 2026*), `arXiv:2602.24279`, `arXiv:2610.18897`, and Geffert–Okhotin (*CIAA 2025*, `doi:10.1007/978-3-032-02602-6_13`).

## Near-Misses Found & Why They Do Not Settle This Target

- **Kapoutsis & Pighizzini (*MFCS 2012*, `doi:10.1007/978-3-642-32589-2_49`):** Establishes the strict infinite exponential reversal hierarchy `2D[0] \subsetneq 2D[1] \subsetneq 2D[2] \subsetneq \cdots` and the collapse `2D[o(m)] = 2D[O(1)]` strictly for **deterministic** `2DFA`s (`2D`), leaving the nondeterministic (`2NFA`) analogues unproved.
- **Kapoutsis (*ICALP 2011* / *Information and Computation* 222, 2013, `doi:10.1016/j.ic.2012.11.001`):** Proves exponential separations between `1N` / `2N[o(m)]` and few-reversal deterministic `2D[o(m)]` (`h` states vs `\Omega(2^h)` states on one-way liveness), rather than comparing `k`-reversal vs `(k+1)`-reversal `2NFA`s, proving `1N = 2N[O(1)]` via `(n+2)^{k+1}` simulation, establishing a strict unary polynomial hierarchy `m^{1 + 1/(k+1)}`, or resolving the 3-measure `o(m)` vs `O(1)` trichotomy.
- **Geffert & Okhotin (*CIAA 2025*, `doi:10.1007/978-3-032-02602-6_13`) & `arXiv:2602.24279` (`2026`) & `arXiv:2507.11209` (`STACS 2026`):** Study general unbounded-reversal `2NFA -> 1NFA` simulation over small alphabets (`~ 3^n`), `\Omega(h^2)` lower bounds for `2DFA` against one-way liveness, and polynomial `2NFA` complementation via 1-limited automata, respectively — none addresses reversal hierarchies or `o(m) -> O(1)` trichotomies for `2NFA`s.
- **General crossing-sequence folklore:** While crossing-sequence simulations of finite-pass two-way automata are classical in principle, no prior published work in our sweep combines the exact `(n+2)^{k+1}` `1NFA` simulation proving `1N = 2N[O(1)]` collapse (no exponential `k` vs `k+1` separation for `2NFA`s), the tight strict unary polynomial hierarchy (`\Omega_k(m^{1 + 1/(k+1)})` vs `O_k(m)`), and the sharp 3-measure `o(m) -> O(1)` trichotomy (holding for all computations and all accepting computations via `\widetilde{C}_b` prefix-connectivity splicing, failing for weak one-accepting computations via the explicit 9-state `M_{\mathrm{sqrt}}`).

## Scope Not Covered

- Full text behind Springer/IOS Press/Elsevier paywalls for papers without public arXiv preprints or abstract-level metadata (`doi:10.3233/FI-2013-879` body beyond `arXiv:1208.2755v1`, `doi:10.1016/j.ic.2012.11.001` full PDF, `doi:10.1007/978-3-642-32589-2_49` full PDF, and `doi:10.13130/PRIGIONIERO-LUCA_PHD2020-01-31` thesis body); OpenAlex citation-list API hit HTTP `429` rate limits so citation list inspection relied on Semantic Scholar (27/27 citations returned for `FI-2013-879`, 3/3 for `KP12b`).
