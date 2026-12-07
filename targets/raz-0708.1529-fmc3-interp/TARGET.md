# Target: Feasible Monotone Interpolation for Depth-$3$ Multilinear Proofs (`fMC`)

- **Target ID:** `raz-0708.1529-fmc3-interp`
- **Source:** `arXiv:0708.1529v1` (*"Resolution over Linear Equations and Multilinear Proofs"*, Ran Raz and Iddo Tzameret, 10 Aug 2007; *Ann. Pure Appl. Logic* 155(3):194–224, 2008 / ECCC `TR07-078`), §1 (`L583–586`) and §8 (`Definition 8.3–8.4`, `L3605–3652`).
- **Status:** `reported`
- **Owner:** `attack-68`
- **Started (UTC):** `2026-11-28T20:49:17Z`
- **Updated (UTC):** `2026-12-07T09:31:00Z`
- **Identifiers:** `arXiv:0708.1529`, `ECCC:TR07-078`, `raz-tzameret-2007`, `depth-3-fMC`, `feasible-monotone-interpolation`

## Exact Quoted Statement

From §1 (`main.tex` L583–586):
> "The possibility that multilinear proofs (possibly, operating with depth-$3$ multilinear formulas) possess the feasible monotone interpolation property (and hence, admit exponential-size lower bounds) remains open."

## Origin Year & Connection to P vs NP

- **Origin Year:** **2007** (`arXiv:0708.1529v1` / ECCC `TR07-078`, *APAL* 2008; building on Raz–Tzameret 2005 `RT05` and Krajíček 1997).
- **Connection to P vs NP / Proof Complexity:** `depth-3 fMC` strictly strengthens Resolution, `PC`, `PCR`, and $R^0(\mathrm{lin})$ (refuting `PHP` and `Tseitin mod p` in polynomial size over char 0), sitting at the frontier between weak algebraic systems and constant-depth IPS / $\mathrm{AC}^0[p]$-Frege; feasible monotone interpolation would yield unconditional exponential lower bounds for `depth-3 fMC` on CNFs (`CLIQUE(n, k, k')`), whereas a short `CLIQUE(n, k, k')` refutation would rule it out unconditionally.

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-11-28T20:49:17Z` – `2026-11-28T20:55:50Z`
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "0708.1529" "multilinear proofs" "fMC" "Tzameret" "feasible monotone interpolation"` -> `19` lines across `8/1,041` files (mentions of Tzameret `TR26-070`, `TR26-133`, `FSW21`); `0` matches resolving `depth-3 fMC` feasible monotone interpolation.
- **Live isitsolved check:** `.venv/bin/python tools/isitsolved_watch.py query "multilinear proofs" "R(lin)" "0708.1529" "feasible monotone interpolation"` -> `0` matches for `0708.1529` or `feasible monotone interpolation`.
- **GitHub / Web literature check (2007–2026):** `gh search code "0708.1529"` / `"multilinear proofs"` -> metadata/bibliography only; web searches (`"fMC" "Formula Multilinear Calculus" ... 2008..2026`, `"Part" "Tzameret" "R(lin)" ... 2018..2026`, `"Govindasamy" "Hakoniemi" "Tzameret"`, `"Hakoniemi" "feasible interpolation"`) confirm that Part–Tzameret (`ITCS 2020`) proved dag-like `R(lin)` lower bounds and Govindasamy–Hakoniemi–Tzameret (`FOCS 2022`) proved constant-depth multilinear IPS lower bounds on non-CNF subset-sum instances, while Hakoniemi (`ICALP 2020`) proved general feasible interpolation only for sparse `PC`/`SoS`, leaving feasible monotone interpolation for `depth-3 fMC` open.
- **Gate 2 Novelty Receipt (`watch-e`, `2026-12-07T07:33:00Z`):** **PASS — GATE 2 NOVEL** ([`notes/novelty-gate2.md`](notes/novelty-gate2.md)).

## Candidate Resolution (`candidate`, `attack-68`, `2026-12-07T08:40:15Z`)

- **Verdict:** **NEGATIVE (Unconditional Disproof).** Full self-contained proof in [`PROOF.md`](PROOF.md) and exact pure-stdlib verifier in [`verify.py`](verify.py) (exit `0`, `ALL 7 SUITES PASSED: PASS` under `-W error`).
- **Theorem 1:** For all $1 \le k' < k \le n$ and every field $\mathbb{F}$ of characteristic $0$ (more generally $|\mathbb{F}| \ge \max(n+1, k+2)$), $\mathrm{CLIQUE}(n, k, k')$ (`Definition 6.12`, under both Encoding A $\bar{x}$ and Encoding B $1-x$) has an explicit syntactically multilinear `depth-3 fMC` refutation (using only single-variable `Product` and `Addition`) of line count $L \le 40 n^5 k^2 k'(k+k'+1) \le 80 n^9$, max line size $S_{\max} \le 51 n^5$, and total size $|\pi| \le 4{,}080 n^{14}$, via the bivariate linear vertex-factorized generating polynomial $A^{(\ell, R)}(\mu, z) = \prod_{i=1}^n (1 - Q_i^{(\ell)} + \mu z Q_i^{(\ell)} + (1-\mu) z R_i)$ and barred-variable linear projection $\widetilde{Q}_m = k - \sum_{\ell=1}^k \bar{q}_{\ell, m}$.
- **Corollary 1:** Neither `depth-3 fMC`, nor `depth-d fMC` ($d \ge 3$), nor unrestricted `fMC` (over any field of char $0$ or $|\mathbb{F}| \ge n+2$) possesses the feasible monotone interpolation property (`Definition A.1`), with exponential gap $4{,}080 n^{14}$ vs $2^{\Omega((n/\log n)^{1/3})}$ via Alon–Boppana (`Theorem 7.2`).
- **Corollary 2:** `depth-3 fMC` over char $0$ is exponentially stronger than $R^0(\mathrm{lin})$ (combining Theorem 1 with `Corollary 8.9` and `Corollary 7.6`).
