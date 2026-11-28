# Target: Variable Upper Bound $O(|\mathcal{D}|^k)$ for Minimally Unsatisfiable $k$-DNF Sets

- **Target ID:** `nordstrom-0910.3127-conj1`
- **Source:** `arXiv:0910.3127v2` (*"On Minimal Unsatisfiability and Time-Space Trade-offs for $k$-DNF Resolution"*, Jakob Nordström and Alexander Razborov, 16 Oct 2009; ICALP 2011), §5 (`Concluding Remarks and Open Problems`, `Conjecture 1`, `MinUnsatAndTimeSpaceTradeoffs.tex` L1484–1494) and §2 (`Definition 2.1`, L338–345).
- **Status:** `reported`
- **Owner:** `attack-2`
- **Started (UTC):** `2026-11-28T19:31:45Z`
- **Attack Started (UTC):** `2026-11-28T20:52:48Z`
- **Updated (UTC):** `2026-11-28T21:44:19Z`
- **Settlement & Verification Trail:** Settled affirmatively (`PROOF.md`, `verify.py` PASS: $|\operatorname{Vars}(\mathcal{D})| < 3 k^{k-1} |\mathcal{D}|^k$ for all $k \ge 1, m \ge 1$, recovering Tarsi's $m-1$ at $k=1$); Gate 2 PASS (`#374`), independent check-3 PASS (`#375`, `notes/indep_check_check-3.py`), adversarial audit-2 PASS (`#382`, `AUDIT.md`), Gate 3 PASS (`#399`), Coordinator direct verification PASS (`#406`).
- **Identifiers:** `arXiv:0910.3127`, `nordstrom-razborov-2009`, `minimally-unsatisfiable-k-dnf`, `k-dnf-resolution`

## Exact Quoted Statement

From §2 (`Definition`, `MinUnsatAndTimeSpaceTradeoffs.tex` L338–345):
> "**Definition.** A set of DNF formulas $\mathcal{D}$ is *minimally unsatisfiable* if it is unsatisfiable and furthermore, replacing any single term $T$ appearing in a single DNF formula $D \in \mathcal{D}$ with a proper subterm of $T$ makes the resulting set satisfiable."

From §5 (`Concluding Remarks and Open Problems`, `MinUnsatAndTimeSpaceTradeoffs.tex` L1484–1494):
> "**Conjecture.** Suppose that $\mathcal{D}$ is a minimally unsatisfiable $k$-DNF set for some arbitrary but fixed positive integer $k$. Then the number of variables in $\mathcal{D}$ is at most $O(|\mathcal{D}|^k)$."

## Origin Year & Connection to P vs NP

- **Origin Year:** **2009** (arXiv:0910.3127v1 / ECCC TR09-047 context; generalizes Michael Tarsi's 1986 lemma for $k=1$, $|\operatorname{Vars}(\mathcal{D})| \le |\mathcal{D}| - 1$).
- **Connection to P vs NP / Proof Complexity:** Lower bounds on proof space and length-space trade-offs in $k$-DNF Resolution ($\operatorname{Res}(k)$, intermediate between Resolution and depth-2 Frege in the Cook–Reckhow hierarchy toward $\mathsf{NP} \neq \mathsf{coNP}$) rely via Ben-Sasson–Nordström (2009, `TR09-047`) on bounding the number of variables in minimally unsatisfiable $k$-DNF sets (known upper bound $(km)^{k+1}$, Nordström–Razborov lower bound $\Omega(m)^k$). Closing the gap between $\Omega(m^k)$ and $(km)^{k+1}$ determines the exact combinatorial extremal bound generalizing Tarsi's lemma.

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-11-28T19:31:45Z` – `2026-11-28T19:33:00Z`
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "0910.3127" "Nordstrom" "Razborov" "minimally unsatisfiable"` -> 37 matches across 17/787 files (`0thernes` R29 is parity systems, not $k$-DNF; `eccc_2026` is Tseitin automatability; `formal` is unrelated); 0 matches for `0910.3127` or the $k$-DNF conjecture.
- **Live isitsolved check:** `.venv/bin/python tools/isitsolved_watch.py query 0910.3127 Nordstrom Razborov` -> `0` hits for `0910.3127`; only unrelated `IIS-C-0818` (GR Penrose inequality) and `IIS-O-{0071,0310,5161}`.
- **Targets directory:** `0` existing folders matching `nordstrom` or `0910.3127`.
- **GitHub / arXiv / Web literature check (2009–2026):** `gh search code "minimally unsatisfiable" "k-DNF"` returned only bibliography and survey citations to ICALP 2011; `arxiv_fetch.py` query `all:"minimally unsatisfiable" AND all:"DNF"` returned only `0910.3127v2` and `1505.02318v2` (Kullmann–Zhao on CNF MUs, $k=1$); web searches for `"minimally unsatisfiable" "k-DNF" "O(m^k)" OR "m^{k+1}"` and `"Tarsi" "k-DNF" "minimally unsatisfiable" 2012..2026` returned only `0910.3127` and `1008.1789` (`BN09`), with no tightening of the $(km)^{k+1}$ vs $\Omega(m)^k$ gap found.

## Signal & Initial Probe

- See [`notes/attempt-1.md`](notes/attempt-1.md) and [`notes/explore_min_unsat.py`](notes/explore_min_unsat.py).
- Established two clean structural reductions (`Keep-Subset Lemma` and `Dual k-CNF-OR Tautology` with sensitivity $\le k(m-1)$ on unique-satisfaction assignments), exact CaDiCaL 1.9.5 bounds ($k=2, m=2 \implies \max n = 4$; $k=2, m=3 \implies n \ge 8$ explicit witness; weight-$\le 1$ 2-DNF gadget max $N = 3,4,5$ for $m=1,2,3$), and why pairwise gadget amplification fails to reach $m^3$.

## Verdict for Triage

- **Verdict:** Open 2009 extremal combinatorics / $\operatorname{Res}(k)$ conjecture with tight small-case data ($k=2$: $\max n=4$ at $m=2$, $n\ge 8$ at $m=3$, weight-$\le 1$ gadget linear $3,4,5$) pointing toward the $O_k(m^k)$ upper bound.
- **Recommended next step:** Assign a Pro attacker to tighten the $(km)^{k+1}$ upper bound to $O_k(m^k)$ (starting with $k=2$, $O(m^2)$) using the dual $k$-CNF-OR bounded-sensitivity / Keep-Subset reduction in `notes/attempt-1.md`.
