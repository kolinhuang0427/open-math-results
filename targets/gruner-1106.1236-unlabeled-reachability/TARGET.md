---
source: "Sten Grüner, Frank G. Radmacher, and Wolfgang Thomas, 'Connectivity Games over Dynamic Networks', GandALF 2011, EPTCS 54 (2011), pp. 131-145, arXiv:1106.1236v1 [cs.GT]; Theoretical Computer Science 493 (2013), pp. 46-65, DOI:10.1016/j.tcs.2012.12.001, Table 1 (lines 243-244), Section 4 (lines 625-699), & Section 5 Perspectives #2 (lines 713-714)"
status: reported
owner: attack-45
created_utc: 2026-12-04T19:18:45Z
updated_utc: 2026-12-07T08:06:00Z
identifiers:
  - arXiv:1106.1236
  - arXiv:1106.1236v1
  - DOI:10.4204/EPTCS.54.10
  - DOI:10.1016/j.tcs.2012.12.001
  - Gruner-Radmacher-Thomas-2011
  - connectivity-games
  - unlabeled-reachability
---

# Exact Complexity of Unlabeled & Non-Expanding Dynamic Reachability Connectivity Games (`arXiv:1106.1236v1` Table 1 & §5)

- **Origin Year:** **2011** (`arXiv:1106.1236v1`, June 2011, *GandALF 2011* `EPTCS 54`; *Theoretical Computer Science*, `DOI:10.1016/j.tcs.2012.12.001`) — **15 years open**.

## Exact Primary-Source Statement

From Sten Grüner, Frank G. Radmacher, and Wolfgang Thomas, *"Connectivity Games over Dynamic Networks"*, `arXiv:1106.1236v1` (`dynnets-gandalf2011-final.tex`, using the exact shared `[theorem]` counter numbering of Sections 3–4):

- **Model (§2 lines 291–361):** A dynamic network is $G = (V, E, A, S)$ with undirected graph $(V, E)$, active vertices $A \subseteq V$, and strong vertices $S \subseteq A$. Destructor (first) and Constructor alternate (both may skip): Destructor deletes one weak active node $v \in A \setminus S$ ($A \leftarrow A \setminus \{v\}$); in the **unlabeled** game (`line 339`), Constructor's sole rule is $\langle \square \xrightarrow{\text{move}} \square \rangle$: shift one strong node $u \in S$ along $\{u, v\} \in E$ to a non-strong neighbor $v \notin S$ ($S \leftarrow (S \setminus \{u\}) \cup \{v\}$, $A \leftarrow A \cup \{v\}$). Constructor wins the **reachability game** iff $G[A]$ becomes connected.
- **Open Complexity Gaps & Conjecture (Table 1 lines 243–244, §4 lines 625–699, & §5 Perspectives #2 lines 713–714):**
  - Non-expanding reachability (Table 1 L243): $\mathsf{PSPACE}$-hard (Theorem 4.3, L630) / in $\mathsf{EXPTIME}$ (Remark 4.2, L625).
  - Unlabeled reachability (Table 1 L244): $\mathsf{NP}$-hard (Theorem 4.4, L637) / claimed in $\mathsf{PSPACE}$ (Theorem 4.8, L697, via Lemmas 4.6–4.7, L656–L694).
  - > *"We have a gap between the upper and the lower bound for the complexity of solving non-expanding reachability games. We conjecture these are easier to solve in the unlabeled case as in the general non-expanding case; however, a proof is still missing."*

## Gate 1 Novelty Receipt (`2026-12-04T18:55Z–18:56Z`)

- **`targets/` & watch check:** `0` existing targets or watch-snapshot hits (`novelty_grep.py`, `isitsolved_watch.py`).
- **2011–2026 Citations:** `10.4204/EPTCS.54.10` (`0` OpenCitations citers) and `10.1016/j.tcs.2012.12.001` (`7` OpenCitations citers, 2015–2026, sabotage modal logic / networking applications); `0` complexity settlements of either unlabeled reachability or non-expanding labeled reachability.

## Gate 2 Novelty Receipt (`2026-12-05T08:30:00Z`, `watch-c`)

- See `notes/novelty-gate2.md`: **PASS — NOVEL (open through 2026-12-05).**

## Candidate Settlement (`attack-45` Pass-3 repair of `attack-32` / `audit-40`, `2026-12-06T10:29:44Z`)

- **Verdict:** **$\mathsf{EXPTIME}$-complete** (for BOTH **unlabeled** and **non-expanding** dynamic network reachability games, already with a single strong node $|S_1| = 1$), simultaneously **unconditionally refuting GRT 2011 Lemmas 4.6–4.7 (L656–L694)**, **refuting GRT 2011 Theorem 4.8 (L697–L699)** (unless $\mathsf{PSPACE} = \mathsf{EXPTIME}$), **closing both Table 1 open gaps (L243 & L244)**, and **refuting the §5 Perspectives #2 conjecture (L713–L714)**.
- **Proof (`PROOF.md`):**
  1. **Theorem 1 ($\mathsf{EXPTIME}$-Completeness, $|S_1| = 1$):** Proposition 2.1 ($\mathsf{EXPTIME}$ upper bound, matching Remark 4.2) + Lemma 1 (deterministic logspace reduction from $\mathsf{APSPACE} = \mathsf{EXPTIME}$ to the Sequential Guarded Bit-Flip Game `SGBFG`) + Lemma 2 (deterministic logspace reduction $\mathcal{I} \mapsto G(\mathcal{I})$ with $|V| = 2274 + 70N + 5|\mathcal{R}|$, $|S_1| = 1$, using 5-slot buffered threshold bits, an 11-slot reusable universal choice pair $(y, q)$, a strictly one-way 6-phase Gray code $(p_0, p_1, p_2)$ with single-entry/single-exit phase gates, and repaired trusted-set Pure-Normal Soundness $\sigma_{\mathrm{PN}}$ tracking $A_{\mathrm{trust}} = A \setminus \{v_{\mathrm{illeg}}\}$, $U_{\mathrm{arm}}(A, \mathrm{illeg})$ on $A_{\mathrm{trust}}$, dirty-$q$ $v_{y, 0}^r$-deletion in `ASK` $\mathrm{ask\_c} = 0$, exact $|M_0| \le 2 \implies \le 3$ `COPY_Z` bound, $p_2$-obstruction Lemma + Clause 4(v) `ASK` $q_0$-clique confinement, Clause 5d missing-$y_0$ separation, zero trusted goal $t_1(x_{N-1}) = 0$, complete `WIN_arm`/`WIN_choose`/`WIN_rst_q` defusal, and Trusted-Count Monotonicity).
  2. **Theorem 2 (Unconditional Exponential Shortest-Win Lower Bound Refuting GRT 2011 Lemmas 4.6–4.7):** Explicit family $G_{\mathrm{gray}}^{(5)}(m)$ ($|V_m| = 80m + 8$, $|S_1| = 1$) winnable by Constructor in $5 \cdot 2^{m-1} + 1$ Constructor moves yet requiring $\ge 2^{m-1} + 2$ Constructor moves ($\ge 2^m + 4$ alternating plies) against Destructor's explicit finite-memory strategy (with Priority 2.5 covering every state-triggered threat $w \in W$ including $\mathrm{WIN}_{\mathrm{goal}}$, and positional optimal-delay strategy via exact backward-attractor rank), proved via exact potential $\Phi = \mathrm{gray\_rank}(l) + \min(t_1(m-1), 2)$ and unconditionally violating $2|S_1||V_m|^2 - 1$ for every $m \ge 24$ (at $m = 24$: $|V_{24}| = 1928$, $8{,}388{,}610 = 2^{23} + 2 > 7{,}434{,}367 = 2|S_1||V_{24}|^2 - 1$ Constructor moves alone; $16{,}777{,}220$ alternating plies).
- **Verification (`verify.py`):** `.venv/bin/python -W error -u targets/gruner-1106.1236-unlabeled-reachability/verify.py` exits `0` (`AST_ZERO_FLOAT_AND_TRUEDIV_OK`, `ALL VERIFICATION CHECKS PASSED`): Part 1 (`APSPACE <=_log SGBFG`, concrete 7-state 2-cell ATM across all 4 inputs), Part 2 (`Completeness` via Tarjan + brute-force BFS on 1-round & 2-round reusable alternating TRUE games `|V| = 2504, 2679` + `Soundness` across all 11 original exploits, all Pass-1 `audit-30` & Pass-2 `audit-40` regressions including the 184-move `rules_sw` switching attack, 2-move `p_1_0_0 -> q_1_10` smuggling, tight `B_0` + `RST_Y` Clause 5d attacks, `q_0^9` $p_2$-obstruction, direct `WIN_arm_0` on `(y_0,q_0,q_1)`, negative unit tests for Clauses 1/2/4(v)/5b/5d/6/7, exhaustive slot verification of `2,824` 1-slot + **`28,369` 2-slot `(y, q)`** + `3,048` 5-slot transitions, `4,794` arbitrary `0 <-> 1` switching steps on `rules_cycle` hitting all 4 transitions `[(0,0), (0,1), (1,0), (1,1)]`, `4,330` guided multi-round steps across 3 FALSE games with `352` WIN Claim 4.3 checks hitting all 6 phases, and `6,000` randomized adversarial steps), Part 3 ($G_{\mathrm{gray}}^{(5)}(m)$ exact Hamiltonian path, Completeness for $m = 2..5$, repaired Pure-Normal Soundness for $m = 2, 3, 4$ across all `audit-30` & `audit-40` `WIN_goal` rank-peak regressions + `11,804` aggressive start+peak fuzzed steps, and exact unconditional violation at $m = 24$). See `notes/attack-45-summary.md` (`AUDIT.md` preserved intact).
