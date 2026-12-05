# Gate 2 Deep Novelty Receipt (SPSE Subproblem) — `targets/brihaye-1205.6346-multiplayer-secure-eq`

- **Timestamp (UTC):** `2026-12-05T08:22:00Z`
- **Watcher:** `watch-c`
- **Target Scope Checked:** Existence of **subgame perfect secure equilibria (`SPSE`)** in finite turn-based multiplayer ($|\Pi| \ge 3$) quantitative reachability games (`arXiv:1205.6346v3` *FoSSaCS 2012* / *LMCS* 2013 §5 & §9 L3118–3120; `arXiv:1405.1615v1` *MFCS 2014* §6 p. 15). *(Note: non-subgame-perfect `SE` existence was resolved in `arXiv:1405.1615v1` Theorem 1, documented in `CONTESTED.md` and excluded from the narrowed `TARGET.md` claim.)*
- **Verdict:** **PASS — NOVEL FOR MULTIPLAYER `SPSE` EXISTENCE (open through 2026-12-05).**

## Sources Checked & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "SPSE" "subgame perfect secure" "1405.1615" "1205.6346" "secure equilibria" "secure equilibrium"`
   - Result: `0 lines across 0/172 files in 0.17s`.
2. **Live `isitsolved.com` Lookup (`tools/isitsolved_watch.py`):**
   - Query: `.venv/bin/python tools/isitsolved_watch.py query "1405.1615" "1205.6346" "SPSE" "secure equilibrium"`
   - Result: `counts={}` for `1405.1615`, `1205.6346`, `SPSE`; `1` unrelated hit for `secure equilibrium` (`Arxiv/2610.08796/BayesianSecurityGames`, Bayesian simple security games).
3. **Primary Sources (`1205.6346v3` & `1405.1615v1`):**
   - `1405.1615v1/secure_equilibria.tex` §6 (*Concluding Remarks — Subgame-perfect secure equilibrium*, p. 15): De Pril, Flesch, Kuipers, Schoenmakers, and Vrieze explicitly state: *"Brihaye et al [BBDG13] introduced the concept of subgame-perfect secure equilibrium, and showed its existence in two-player quantitative reachability games. We do not know if Theorem 1 can be extended to subgame-perfect secure equilibrium. Perhaps it is possible to make use of the recently developed techniques for subgame-perfect equilibria in [FKMSSV10,PS11]."*
   - Note on `FKMSSV10` (Flesch–Kuipers–Mashiah-Yaakovi–Schoenmakers–Solan–Vrieze 2010, *Math. Oper. Res.* 35(4)) and `1405.1615v1` §5: `1405.1615v1` Theorem 2's $\delta$-perturbation $u_i - \delta \sum_{j \ne i} u_j$ requires a *finite* payoff range $M$ (with gap $d > 0$) and fails for infinite-range reachability payoffs $2^{-\mathrm{Cost}_i}$, so `FKMSSV10` / Fudenberg–Levine (1983) do not directly apply without a non-scalar/lexicographic argument.
4. **2014–Dec 2026 Citers & Related Work Checked:**
   - **Bruyère–Meunier–Raskin (*CSL-LICS 2014*, `arXiv:1402.3962`):** Two-player weighted SE only; no multiplayer SPSE.
   - **Brihaye–Bruyère–Meunier–Raskin (*CSL 2015*):** Weak SPE and SPE in quantitative reachability games; no SPSE.
   - **Le Roux–Pauly (*CSL 2014* / `arXiv:1505.06320`):** Infinite SPE in the Hausdorff difference hierarchy (finite-range / Boolean preferences); does not treat secure equilibria or quantitative reachability SPSE.
   - **Bruyère–Le Roux–Pauly–Raskin (*FoSSaCS 2017* / *Inf. Comput.* 276, 2021, `arXiv:1612.01402`):** `ArticleWSPEFinal.tex:137–139` explicitly contrasts weak SPE with secure equilibria (`Depril14`, `BMR14`), noting secure equilibria are subject to non-credible threats; no SPSE result.
   - **Brihaye–Bruyère–Goeminne–Raskin–van den Bogaard (*CONCUR 2019*, `arXiv:1905.00784`):** Complexity (`PSPACE`-complete) of constrained SPE in quantitative reachability games; no SPSE.
   - **Bruyère (*ACM SIGLOG News* 8(2), 2021 survey):** Surveys NE, SPE, and SE (`De Pril et al. 2014`), no multiplayer SPSE existence theorem.
   - **Flesch–Predtetchinski (*MOR* / *IJGT* 2016–2017) & Brihaye–Bruyère–Meunier–Raskin (*CONCUR 2021* / *LMCS* 2023, `2101.10685` / `2203.08546`):** SPEs in Borel / mean-payoff games; no SPSE.
   - **Nayak–Schmuck (`arXiv:2401.09957v2`, 2024):** Most general winning secure equilibria (GWSE) for $k$-player $\omega$-regular games (non-subgame-perfect, qualitative).
   - **2025–2026 Preprints (`2503.14690`, `2602.08549`, `2609.22906`):** Finite-horizon probabilistic SPE verification (`2503.14690`), $\omega$-automatic NE threshold (`2602.08549`), and finite-payoff $\omega$-recognizable SPE (`2609.22906`, by Bruyère–Grandmont–Meunier–Raskin); `0` hits on `SPSE` or `secure equilibrium` in `2609.22906` and `2602.08549`.
   - **Google Scholar / Web / DBLP queries** for `"subgame-perfect secure"`, `"subgame perfect secure"`, `"1405.1615"`, `"10.1007/978-3-662-44465-8_19"`, `"10.2168/LMCS-9(1:7)2013"`, and `"Aline Goeminne" "SPSE"`: `0` papers resolving multiplayer quantitative reachability SPSE existence.
