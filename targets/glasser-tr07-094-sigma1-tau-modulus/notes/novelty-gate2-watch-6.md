# Gate 2 Novelty Receipt — `targets/glasser-tr07-094-sigma1-tau-modulus/`

- **Verifier:** `watch-6`
- **Date (UTC):** 2026-11-29T19:47:00Z
- **Verdict:** **PASS** (no prior settlement of the $\Sigma_1^\tau(n)$ modulus bound question beyond $d \le (m^m)!$ or superpolynomial lower bound found)

## Target Statement Checked

Glaßer, Schmitz, and Selivanov (*"Efficient Algorithms for Membership in Boolean Hierarchies of Regular Languages"*, `ECCC TR07-094` Remark 5.6 p. 28; `arXiv:0802.2868v1` / *STACS 2008* Remark 4.3 p. 10; *Theoret. Comput. Sci.* 646, 2016, `10.1016/j.tcs.2016.07.017`): whether the modulus bound $d \le (m^m)!$ in Theorem 4.6 ($L(M) \in \Sigma_1^\tau(n) \implies L(M) \in \Sigma_1^{\tau_d}(n)$) can be improved (e.g., to polynomial in automaton size $m$, which would place $\Sigma_1^\tau(n)$ in $\mathsf{NL}$). Candidate claims (`PROOF.md`): (1) superpolynomial Landau lower bound $D_r = \exp((1+o(1))\sqrt{m_r \ln m_r})$ ruling out polynomial $d(m,n)$ for all $n \ge 1$; (2) doubly-exponentially improved upper bound $d(M,n) = \operatorname{lcm}\{P(C)\} \le g(m^K)$ ($K = \min(2^{n+1}-1, m)$).

## Sources Searched & Exact Queries

1. **Local Watchlist / Competing AI Repos (`.venv/bin/python tools/novelty_grep.py --all`):**
   - Queries across `1,906` files: `"0802.2868"`, `"TR07-094"`, `"Sigma_1^tau"`, `"Glaßer"`, `"Glasser"`, `"Selivanov"`, `"modulus"`.
   - Result: `0` matches.
2. **IsItSolved (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queries: `"Selivanov"`, `"0802.2868"`, `"modulus"`, `"DFA"`.
   - Result: `0` relevant hits (`modulus` hits are unrelated LWR/GRH/Černý/etc.).
3. **LeftToSolve (`lefttosolve.com/api/problems?q=...`):**
   - `"Selivanov"` (`0`), `"Glasser Schmitz"` (`3` unrelated), `"0802.2868"` (`7` unrelated), `"Boolean Hierarchies of Regular"` (`3,986` broad token hits). `0` matching targets.
4. **GitHub Discovery (`gh search repos` & `gh search code`):**
   - Queries: `"0802.2868"`, `"TR07-094"`, `"Boolean Hierarchies of Regular Languages"`.
   - Result: `0` matching repos; code hits are bibliography/citation-graph dumps only (`CottageCheeseGT/PaperNet`, `luis6156/Network-Academy`).
5. **ECCC (`watch/snapshots/eccc-2026-index.md` + `eccc.weizmann.ac.il/report/2007/094/`):**
   - Local 2026 ECCC index (`352` reports): `0` hits for `Selivanov`, `Boolean hierarchy`, `Boolean hierarchies`, `Glaßer`, `Glasser`, `TR07-094`.
   - Checked `https://eccc.weizmann.ac.il/report/2007/094/` directly: no revision or comment notes resolving Remark 5.6.
6. **arXiv (`arxiv.org/abs/0802.2868` & `arxiv.org/search`):**
   - `0802.2868` has only `v1`; searches for `"0802.2868"` (`0` other hits) and `"Boolean+Hierarchies+of+Regular+Languages"` (`14` hits, e.g. `2607.22799`, `2401.16195` on dot-depth three / J-class, `2310.16022`, `2201.06826`, `1912.11396`) yielded `0` settlements of Remark 5.6 / Remark 4.3.
7. **Crossref & OpenCitations (`10.1016/j.tcs.2016.07.017`):**
   - `3` OpenCitations citers resolved via Crossref:
     - `10.1016/j.topol.2019.106975` (*Difference hierarchies and duality with an application to formal languages*)
     - `10.1007/978-3-030-23247-4_18` (*On Classes of Regular Languages Related to Monotone WQOs*)
     - `10.1007/978-3-030-30229-0_10` (*Well-Quasi Orders and Hierarchy Theory*)
   - All address WQO / difference-hierarchy duality; `0` resolve the $\Sigma_1^\tau(n)$ modulus bound $d$.
8. **Web Search (`search_web`):**
   - Searched `"Efficient algorithms for membership in boolean hierarchies of regular languages" "modulus" OR "(m^m)" OR "open" "2016"`, `"Glaßer" OR "Glasser" "Schmitz" "Selivanov" "Sigma_1" "NL"`, and `"Sigma_1" "tau_d" OR "tau" "Selivanov" "Boolean hierarchies of regular languages"`.
   - Result: Secondary summaries confirm decidability in $\mathsf{NL}$ for fixed $d$ (`\tau_d`) and decidability for arbitrary modular predicates (`\tau`), with no published improvement on $(m^m)!$ or superpolynomial lower bound for $\Sigma_1^\tau(n)$.

## Near-Misses Found & Why They Do Not Settle the Target

- **Fixed-$d$ $\mathsf{NL}$-decidability in Glaßer–Schmitz–Selivanov (2007/2008/2016):** Shows $\Sigma_1^{\tau_d}(n)$ membership is in $\mathsf{NL}$ for *fixed* $d$, whereas Remark 5.6 concerns $\Sigma_1^\tau(n)$ (arbitrary modular predicates), where $d(m,n)$ was bounded only by $(m^m)!$ and polynomial $d(m)$ was explicitly left open.
- **Dot-depth / Straubing–Thérien concatenation hierarchy papers (e.g. `arXiv:2401.16195`):** Study dot-depth level 3 or fixed-signature concatenation hierarchies without modular predicates or the $\tau_d \leftrightarrow \tau$ modulus bound.

## What Was Not Covered

- The published Elsevier *Theoret. Comput. Sci.* (2016) PDF (`10.1016/j.tcs.2016.07.017`, `abstract: None` in Crossref) is behind a paywall and was not downloaded; secondary Crossref search hit `HTTP 429` after returning the *TCS 2016* record.
- Unindexed conference/STACS 2008 citations not linked to `10.1016/j.tcs.2016.07.017` in OpenCitations were not separately traversed.
