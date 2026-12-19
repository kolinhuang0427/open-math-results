# Independent Check Report (`check-r2-1`) — `targets/dorn-1410.5186-sm-cdist`

- **Checker:** `check-r2-1`
- **Timestamp (UTC):** `2026-12-12T06:38Z`
- **Verdict:** **PASS** (0 blocking mathematical defects; 3 minor non-blocking prose/citation errata noted below)
- **Independence:** Written strictly from primary source `tools/.arxiv_cache/eprint/1410.5186/cp-nets-dorn-krueger3.tex` (`arXiv:1410.5186v3`, 1171 lines), `TARGET.md`, and `PROOF.md` — **without reading `verify.py` or `AUDIT.md`**.

## 1. Primary-Source Fidelity Check (`cp-nets-dorn-krueger3.tex`)

- **Open entries:** Confirmed verbatim against `L138`, `L143`, `L1116` (*"The complexity for $SM$ with cost scheme $\Cdist$ remains unsolved for the unweighted cases."*), and Table 2 (`table:results`, 16 × 5 = 80 cells), where `L1131` (`SM`, $\Cdist$: `?`) and `L1141` (`negative SM`, $\Cdist$: `?`) are the **only two** `?` entries.
- **Cost vector & action conventions:** Table 2 caption (`L1122–1123`) and `L321` confirm results cover `IV`, `DV`, `IV+DV`, tractable cases hold for arbitrary ${\bf Q} \in \mathbb{N}^n$, and hardness results hold with $Q[i] = 1$. `PROOF.md` satisfies all of these strictly (hardness even with $n=5$, $Q=(1,1,1,1,1)$, $\pi_i=\mathcal{O}$, in-degree $\le 2$, unique = co-winner, zero voters at $p$ before/after; tractability for arbitrary $Q[i] \in \mathbb{N}$, arbitrary compatible $\pi_i$, both unique- and co-winner).
- **Linearization & $\Cdist$:** `L267–268` defines the $m$-bit vector ($0$ if preferred value, $1$ otherwise) and binary increment order; `L298` defines $\Cdist$ as the count of strictly better-ranked candidates. `PROOF.md` resolves **both** natural readings:
  - Convention 1 (top-candidate disagreement): all 6 cases `NP`-complete (Thm. 1).
  - Convention 2 (CP-table disagreement, the unique CP-net-compatible lexicographic completion — ceteris paribus preservation verified exhaustively): `DV` and `IV+DV` `NP`-complete (Thm. 2), `IV` in `P` (Thm. 3).
  - Remark (`L181`): additive per-issue variant puts all 6 cases in `P`.
- **Negative bribery:** Matches `L334`, `L980` (`thm:unweighted-op-negative`), and `L1087` (`thm:weighted-sm-negative`): bribed voters ($S_i \ne \emptyset$) may not end up with $t'_i = p$; voters initially at $t^*_i = p$ may remain unbribed. In Thms. 1–2, no voter has $t^*_i = p$ or $t'_i = p$.
- **L15 compliance:** **PASS** — settles the full exact statement across all 6 cells under both conventions (no partial-case restriction).

## 2. Independent Zero-Float Verifier (`notes/check-r2-1-verify.py`)

Command: `.venv/bin/python -B -W error -u targets/dorn-1410.5186-sm-cdist/notes/check-r2-1-verify.py` (exit `0`, exact `int` arithmetic only, zero `float` / `/` / `math` / `numpy` / `scipy`; AST check confirmed 0 `Div`, 0 `float` constants, 0 banned imports/names — only local variable `sp` for `IssueSpec`):

1. **Theorems 1 & 2 (10 `NP`-complete cells):** `130` reduction checks (`E0_N0`, `E0_N1`, `E0_N3`, `K2`, `P3`, `K3`, `C4`, `K4_minus_e`, `C5`, `W4`, `K4`, `W5`, `Moser` × 10 cells) + `100` exact global optimality / impossibility checks (literal `2^|allowed_i|` per-voter exact DP on `K2` all 10 cells and `P3` `IV`, exact memoized branch-and-bound on larger graphs, checking both `co` and `unique`, `<= 1` flip per issue for witnessing colorings, and literal `2^m` rank enumeration for `m <= 5`). All 3-colorable graphs achieve exact cost `beta`; all 4-chromatic graphs (`K4`, `W5`, `Moser`) have no valid bribery of cost `<= beta`.
2. **Theorem 3 adversarial edge cases:** `28` exact literal-BF comparisons covering `vuln_B_empty` ($t^*_i = p$), `vuln_I_empty_and_Q0`, `all_Q_zero` ($M_{\mathrm{big}}=1$), `n1_single_voter_vuln`, `n2_even_large_Q`, `nonvuln_B_empty`, `n4_indeg3_cascade`, heterogeneous compatible $\pi_i \ne \mathcal{O}$, and both flow formulations (bypass `(s,t)` fixed-value $\sum u_i$ AND `(v_i,t)` max-flow). `0` mismatches.
3. **Theorem 3 random stress test:** `300` random acyclic CP-nets × `{co, unique}` × `{pos, neg}` = **`1200` exact BF comparisons** with heterogeneous `Q[i] in {0, 1, 2, 3, 7, 19}` and random compatible $\pi_i$. `0` mismatches.
4. **Theorem 3 larger instances:** `30` checks (`n=6..10`, `m=5..8`, `Q[i]` up to `10^9 + 7`, random $\pi_i$) verified by residual-graph Bellman-Ford dual optimality certificate + full solution witness check.
5. **Remark (`PROOF.md` L181, additive per-issue variant):** `452` exact BF comparisons across `IV`, `DV`, `IV+DV` × `{co, unique}` × `{pos, neg}`. `0` mismatches.

## 3. Minor Non-Blocking Errata Found

1. **Author name typo (`TARGET.md` L3, `PROOF.md` L3):** Written `Dominika Krüger`; primary source (`L82`, `L89`) is **`Dominikus Krüger`**.
2. **Line citation offset (`PROOF.md` L29, L31; `TARGET.md` L14):** Quoted sentence *"0 if the preferred value of its binary domain is assigned to it, and 1 otherwise"* is on **`L267`** (`L267–270`, `\Cdist` on `L298`), not `L262` (Figure 1 caption).
3. **Flow wording slip (`PROOF.md` L177):** Parenthetical *"(so maximum flow always equals $\sum_i u_i$)"* is inaccurate for the network containing bypass `(s,t)` of capacity $\sum_i u_i$: literal max flow can reach $2\sum_i u_i$ and fails on witness `n=1, m=1, I_1={0}, u_1=1, tau_0=0, c_{0,0}=5, 0 in B_1` (max flow `2` yields cost `+5` vs true optimum `0`; verified in `verify_proof_l177_slip()`). Fixed-value min-cost $s$-$t$ flow of value $\sum_i u_i$ (or replacing `(s,t)` with `(v_i,t)` of capacity $u_i$, cost `0`) is exact and passed all `1258` checks.
4. **Harmless editorial nits:** `PROOF.md` L103–106 omits listing $z'_c=0, z'_{w_j}=1$ (unused); `PROOF.md` L138 omits the forced-zero $R$-term; `TARGET.md` lacks YAML frontmatter and writes $O(nm\log n)$ vs `PROOF.md` L165 $O(nm\log n + nm^2)$ (bit ops also depend on $\log(\|Q\|_\infty+1)$); dummy parent `R` in `DV` uses identical rows (legal under `L185–188` and trivially made essential by flipping unused `R=0` rows).
