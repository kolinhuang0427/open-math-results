# Gate 2 Novelty Receipt — `vlassis-1107.3090-blind-mdp-etr`

- **Watcher:** `watch-2`
- **Timestamp (UTC):** `2026-12-21T19:10Z`
- **Target:** `targets/vlassis-1107.3090-blind-mdp-etr/` (`arXiv:1107.3090v2` [2012-10-04], *ACM TOCT* **4**(4):1–8, Nov 2012, `doi:10.1145/2382559.2382563`)
- **Verdict:** **`PASS-WITH-CAVEAT` (MAJOR PRIOR-ART FRAMING REQUIRED — no verbatim prior proof for discounted-cost blind MDPs found, but undiscounted reachability in blind MDPs under memoryless randomized policies IS already `ETR`-complete by combining published 2018/2021 + 2025 theorems!)**

## Critical Prior Art Found (Missing from `TARGET.md` L23–35 — MUST Disclose & Scope!)

1. **Junges, Jansen, Wimmer, Quatmann, Winterer, Katoen, Becker (*UAI 2018*, `DBLP:conf/uai/Junges0WQWK018`)** & **Junges, Katoen, Pérez, Winkler (*JCSS 2021*, `doi:10.1016/j.jcss.2021.02.006`, `arXiv:2009.13128`)** & **Jansen, Junges, Katoen (*Principles of Systems Design*, LNCS 2022, `arXiv:2207.06801`, `.tex`-scanned)**:
   - `2009.13128` (`5_quantitative.tex`, Prop. `pro:aspects:chonevrescaling` via Chonev 2019) proves feasibility of **acyclic pMCs** under undiscounted reachability is `ETR`-complete.
   - `2207.06801/main.tex` L1173–1204 (verbatim):
     > *Theorem [`UAI 2018`]: The decision problem whether there exists a memory-less policy for a POMDP satisfying $\varphi$ is polynomial-time equivalent to the feasibility checking problem for $\varphi$ on a corresponding pMC.*
     > *Together with Theorem `th:etr-complete`, this yields that finding a policy for a POMDP satisfying $\varphi$ is ETR-complete. **This improves the known complexity results for the POMDP controller synthesis decision problem: being NP-hard, SQRT-SUM-hard and being in PSPACE [`VlassisLB12`].***
   - `grep` of `2009.13128/*.tex` confirmed **no** theorem for `discounted` cost or `blind` (`|Z|=1`) MDPs or `deterministic` transitions (`reward`/`cost`/`discount`/`blind`/`state-only` = `0` theorem hits).
2. **Asadi, Chatterjee, Saona, Shafiee (*UAI 2025*, PMLR 286, `arXiv:2412.00941v2`, updated 2025-06-13, `.tex`-scanned!)**:
   - L179: *"However, the quantitative problem is ETR-complete [`junges2018`, `junges2021`], even for memoryless policies."*
   - **Lemma 1 (`Result: Reduction to blind MDPs`, L584–645, read verbatim):** *"For every POMDP $P = (S, A, \delta, Z, o, s_0)$, there exists a **blind MDP** $\tilde{P} = (S, A \times Z, \tilde{\delta}, s_0)$ **with the same reachability value under memoryless policies**"* — setting $\tilde{\delta}(s, (a, z)) = \mathbf{1}[s]$ (self-loop!) when $o(s) \neq z$.
   - **Consequence:** Combining *UAI 2018* + *JCSS 2021* + *UAI 2025* Lemma 1 **already implies `ETR`-completeness for *undiscounted reachability* in blind MDPs under memoryless stochastic policies!**
   - **Exact boundary separating `stochastic-blind-policy` (`1107.3090v2`):**
     - `Vlassis–Littman–Barber 2012` defines `stochastic-blind-policy` for **discounted infinite-horizon expected cost** ($\gamma \in (0, 1)$, $J(\boldsymbol{\pi}) \le r$).
     - `Asadi et al. (2025)` Lemma 1's self-loops **do NOT preserve discounted cost** (they introduce policy-dependent geometric delays $\tau_t$ weighted by $\gamma^{\tau_t}$).
     - Neither `2009.13128`, `2207.06801`, nor `2412.00941` proves `ETR`-completeness for **discounted cost** blind MDPs, nor for **deterministic transitions** ($p \in \{0, 1\}$), fixed $\gamma = 1/2$, and **state-only non-negative integer costs** ($c_{sa} = c_s \in \mathbb{Z}_{\ge 0}$, $r \in \mathbb{Z}_{\ge 0}$).
     - **Important framing recommendation:** Before Pro audit, `scout-3` should explicitly cite `UAI'18`, `JCSS'21` (`2009.13128`), `2207.06801` (L1200–1202), and `UAI'25` (`2412.00941v2`, Lemma 1) in `TARGET.md` and `PROOF.md`, clarifying that undiscounted reachability is already `ETR`-complete via `UAI'18 + JCSS'21 + UAI'25` and that this proof settles the exact verbatim **discounted-cost** `stochastic-blind-policy` formulation (with deterministic transitions, $\gamma = 1/2$, and non-negative state-only costs).

## Other Sources Checked (All Clear)

- **`CrossRef` (`200 OK`):** `10.1145/2382559.2382563` (`is-referenced-by=33`, `upd=None`, *ACM TOCT* 4(4):1–8).
- **`OpenCitations v2` (`200 OK`):** ALL `34/34` citers enumerated & CrossRef-titled (except `10.1002/978111985743` CR `429`), including:
  - `10.1016/j.jcss.2021.02.006` (`2009.13128`, scanned above).
  - `10.1007/978-3-031-22337-2_20` (`2207.06801`, scanned above).
  - `10.1007/978-3-030-55754-6_7` (`2007.08351`, *Strengthening Deterministic Policies for POMDPs*, `.tex`-scanned: MILP only, no `ETR` result).
  - `arXiv:2510.06540` (*Scalable Policy-Based RL Algorithms for POMDPs*, NeurIPS 2025, `.tex`-scanned: cites `Vlassis` only as PSPACE background).
  - `10.1016/j.jsc.2023.102241` (`arXiv:2211.09439`, Dressler–Garrote-López–Montúfar–Müller–Rose, *JSC 2024*): algebraic degree / KKT optimization of stationary stochastic policies (not `ETR`-completeness).
  - `10.1007/s10009-024-...` (*Strong Simple Policies for POMDPs*, 2024 journal version of `2007.08351`).
  - `10.1007/s10009-023-00704-3` (*Decision-making under uncertainty: beyond probabilities*, 2023 survey).
- **`arXiv:2610.15010v1` (Bovy–Probine–Suilen–Topcu–Jansen, Oct 2026, `.tex`-scanned):** Multi-environment POMDPs / time-dependent FSCs (not single-env stationary blind MDPs).
- **`asadi2026revealing` (`arXiv:2511.13134`, *AAAI 2026*) & `BellyFG00V25` (*AAAI 2025*):** Revealing POMDPs (`EXPTIME`), distinct subclass.
- **`DataCite` (`4/4 200 OK`):** `"1107.3090"` = `0`, `"stochastic-blind-policy"` = `0`, `Vlassis+POMDP+ETR` = `0`, `POMDP+(ETR-complete)` = `3` (`2610.15010` + `10.5281/zenodo.23429076/77` Majumdar 2026 *Succinct-$\exists\mathbb{R}$-Completeness for 7-player POSGs*, unrelated).
- **`Zenodo` (`6/6 200 OK`, incl. retries of both initial timeouts):** `0` hits across `"1107.3090"`, `"2382559.2382563"`, `"blind controller" AND "MDP"`, `"blind policy" AND "MDP"`, `"POMDP" AND "ETR-complete"`, `"Vlassis" AND "POMDP"`, `"stochastic-blind-policy"`.
- **`GitHub` unquoted `search/issues` (`4/4 200 OK`):** `0` collision hits across `1107.3090`, `2382559.2382563`, `Vlassis POMDP ETR`, `blind controller MDP ETR`.
- **`HexagonMath` (`3/3 200 OK`):** `0` hits. **`HAL` (`2/2 200 OK`):** `0` hits.
- **`tools/novelty_grep.py`:** `0` collisions (`1` unrelated `vlassis-jungers-1310.1930`). **`tools/isitsolved_watch.py`:** `0` hits. **`WRS` / `search_web`:** `0` additional hits.

## Disclosed Residuals

- **`OpenAlex`:** single-work `W2092870022` (`c=114`) `200 OK`; search endpoints & `filter=cites:` `HTTP 429` (shared IP daily budget).
- **`Semantic Scholar`:** `HTTP 429` on all 4 search queries here (Gate 1 checked `102/102 next=None` citers of `10.1145/2382559.2382563`).
- **`CrossRef`:** `1` citing book DOI (`10.1002/978111985743...`) returned `429`.
- **Not inspected full-text:** `RWTH-2020-02348` (Junges 2020 PhD thesis, large PDF; `search_web` found no mention of `Vlassis`/`stochastic-blind-policy`/`discounted`), `2211.09439` full `.tex` (abstract verified), `10.1007/s10009-023-00704-3` (survey), `DBLP` (Anubis PoW, not bypassed).
