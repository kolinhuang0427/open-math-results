# Blind Pro R1 Audit: `askalidis-1302.3309-soc-stable-tree-master`

- **Auditor:** `audit-3` (independent Pro R1, strictly blind — `notes/` and prior board messages unread)
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Blocking Issues:** `0`
- **Cosmetic / Minor Nits:** `4` (`N1–N4`, non-blocking)
- **Primary Source Verified:** `arXiv:1302.3309v2` (Georgios Askalidis, Nicole Immorlica, Emmanouil Pountourakis, *"Socially Stable Matchings"*, submitted Feb 14, 2013, revised Feb 23, 2013; latest arXiv version per `tools/.arxiv_cache/abs/1302.3309.html`), local cache `tools/.arxiv_cache/eprint/1302.3309.src` (`conclusion.tex:L2–L7`, `prelim.tex:L3–L17`, `nphard.tex:L65–L100`, `approx.tex`).

## 1. File Provenance (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/askalidis-1302.3309-soc-stable-tree-master/TARGET.md` | `8b5313d0ac89cd58a070b15800e9b18a713abdc8093cf73674fe64f13e18041e` |
| `targets/askalidis-1302.3309-soc-stable-tree-master/PROOF.md` | `8f2c8268d2610cbb7f34e3f845c130ee6e535ec3e647332c85d7eca32edb87eb` |
| `targets/askalidis-1302.3309-soc-stable-tree-master/verify.py` | `86b3952d76f4d082bfff7c3d8a7b60a831c7a38fe18685ff9c35639d437af9dc` |
| `tools/.arxiv_cache/eprint/1302.3309.src` | `bd061f4fc58a6c79e6e9399864783b2204d1fdcb78dff6d0b6d6ed76a44ecce7` |

## 2. Verbatim Statement Fidelity & L15 Completeness

- **Verbatim quote check:** `TARGET.md:L28` matches `conclusion.tex:L7` word-for-word (*"We believe that when the graph is a tree as well as when there is a master preference list in at least one side of the market, the problem becomes polynomial-time solvable."*). `TARGET.md:L31–41` matches `prelim.tex:L3, L5, L7, L9, L13, L17` verbatim.
- **Model conventions:** Checked directly against `prelim.tex`, `nphard.tex`, and `approx.tex`:
  - Matchings may pair mutually acceptable agents $(m, w) \notin E(G)$ (`prelim.tex:L5, L15`, `nphard.tex:L80`); edges of $G$ restrict which pairs can form social blocking pairs.
  - Unacceptable agents (incomplete acceptable lists) are part of the exact definition (`prelim.tex:L3`, `nphard.tex:L68–71`), and the complete-lists remark in `PROOF.md` is verified (any Gale–Shapley stable matching is socially stable and attains $\min(|M|, |W|)$ matched pairs when all pairs are acceptable).
  - The factor-of-2 cardinality convention difference between `prelim.tex:L7` (matched agents) and `nphard.tex:L81` (matched pairs) is explicitly noted and harmlessly resolved (perfect matching = $N$ pairs = $2N$ agents).
- **`CHARTER.md` L15 completeness & prior-art attribution:** **Fully satisfied.** `conclusion.tex:L7` poses two tractability beliefs: (a) when $G$ is a tree, and (b) when there is a one-sided master preference list. `TARGET.md` and `PROOF.md` transparently credit Augustine Kwanashie's 2015 Glasgow PhD thesis (`Thms 5.3.1, 5.3.3, 5.3.4`) for already disproving the standalone master-list conjecture (b) and disconnected max-degree-$1$ forests, and make **no** novelty claim for those. `PROOF.md` completely disproves the remaining open **connected spanning bipartite tree** conjecture (a): proving `Dec-Soc-Stable` is `NP`-complete (and `Soc-Stable` is `NP`-hard, hence not polynomial-time solvable unless $\mathrm{P} = \mathrm{NP}$) even on connected spanning bipartite trees of diameter $\le 4$ (with every social edge mutually acceptable, every acceptable list non-empty, and a simultaneous one-sided strict master preference list).

## 3. Adversarial Proof Audit (`PROOF.md`)

Every step of the reduction and both directions of correctness were independently verified from first principles:

1. **§1 (`NP` membership):** Standard and airtight.
2. **§2 (Reduction from `3-SAT`, $N = 3n + 3m + 2$):** Airtight.
   - Disjointness and sizes: $|M_1| = 3n$, $|M_2| = 3m$, $|\{z_M, z_M'\}| = 2 \implies |M| = N$; $|W_1| = n + 2n = 3n$, $|W_2| = 3m$, $|\{z_W, z_W'\}| = 2 \implies |W| = N$.
   - Exhaustive check across all 5 men types and 5 women types confirms exact mutual-acceptability symmetry ($w \in A(m) \iff m \in A(w)$), non-empty acceptable lists, and exact agreement of every man's acceptable prefix and unacceptable suffix with $\succ_{\mathrm{master}}$.
   - Social graph $G = (M \cup W, E_1 \cup E_2 \cup E_3 \cup E_4)$ is a depth-$2$ rooted tree rooted at $z_W$: all $N$ men lie at depth $1$ (via $E_2$); $z_W'$ and $W_1$ hang off $z_M$ at depth $2$ (via $E_4, E_3$); and each $w_{j,t} \in W_2$ hangs off $m_{\ell_{j,t}} \in M_1$ at depth $2$ (via $E_1$). Because $w_{j,1}, w_{j,2}, w_{j,3}$ are distinct leaves, repeated variables or repeated literals inside a clause preserve $|E_1| = 3m$, $|E| = 2N - 1$, simplicity, connectivity, and acyclicity. Diameter is $3$ when $m = 0$ and exactly $4$ when $n \ge 1, m \ge 1$ (via the unique tree path $w_{1,1} - m_{\ell_{1,1}} - z_W - z_M - w_{x_1}$). Every edge of $E$ is mutually acceptable.
3. **§3 Forward direction ($\phi$ SAT $\implies$ socially stable matching of $N$ pairs):** Airtight. All $N$ pairs are mutually acceptable and cover $M \cup W$. Edges in $E_4$ are matched; edges in $E_3$ are blocked from deviating by $\mu(z_M) = z_W'$ (top of $\succ_{\mathrm{master}}$); edges in $E_2$ are matched or blocked by $\mu(z_W) = z_M'$ (top of $\succ_{z_W}$); edges $\{m_\ell, w_{j,t}\} \in E_1$ are blocked by $\mu(w_{j,t}) \in \{m_{j,a}, m_{j,b}\} \succ_{w_{j,t}} m_\ell$ when $t \neq t^*$, and by $\mu(m_\ell) = w_{x_i} \succ_{m_\ell} w_{j,t}$ when $t = t^*$.
4. **§3 Backward direction (socially stable matching of $N$ pairs $\implies$ $\phi$ SAT):** Airtight.
   - Step 1: $A(z_W') = \{z_M\}$ and $A(z_M') = \{z_W\}$ force $\mu(z_M) = z_W'$ and $\mu(z_M') = z_W$.
   - Step 2: $\forall w \in W_1, A(w) \subseteq M_1 \cup \{z_M\}$ with $\mu(z_M) = z_W' \notin W_1$ forces $\mu(W_1) \subseteq M_1$; since $|W_1| = |M_1| = 3n$, bijection forces $\mu(W_1) = M_1$ and $\mu(W_2) = M_2$.
   - Step 3: $\mu(w_{x_i}) \in A(w_{x_i}) \cap M_1 = \{m_{x_i}, m_{\bar{x}_i}\}$ induces a unique truth assignment $\tau$, and the false literal $\ell$ satisfies $\mu(m_\ell) \in (A(m_\ell) \cap W_1) \setminus \{w_{x_i}\} = \{w_\ell^F\}$.
   - Step 4: For each clause $C_j$, $\mu(q_j) = w_{j,t^*} \in A(q_j) \cap W_2$; if $\tau(\ell_{j,t^*}) = 0$, then $\mu(m_{\ell_{j,t^*}}) = w_{\ell_{j,t^*}}^F$ and $\{m_{\ell_{j,t^*}}, w_{j,t^*}\} \in E_1$ is a social blocking pair ($w_{j,t^*} \succ_{m_\ell} w_\ell^F$ and $m_\ell \succ_{w_{j,t^*}} q_j$), contradiction. Thus $\tau$ satisfies $\phi$.

## 4. Verification Command, AST Audit & Clean-Room Stress Tests

- **Exact command executed verbatim:**
  ```bash
  .venv/bin/python -B -W error -u targets/askalidis-1302.3309-soc-stable-tree-master/verify.py
  ```
  **Result:** Exit `0`, empty stderr, `ALL SUITES PASS` (Suite 1 structure + exhaustive SAT/UNSAT + partial-matching exhaustive; Suite 2 25 structured + 30 exhaustive 2-var/2-cl `4320` IR perfect matchings; Suite 3 complete-lists Gale–Shapley check).
- **External AST audit of `verify.py`:** Stdlib-only (`collections.deque`, `itertools`, `random`), `0` float/complex literals, `0` `/`, `0` `**`, `1` exact integer floor division `len(mu) // 2` at L559, `49` assertions, trailing newline present.
- **Independent clean-room verification (`CLEAN_ROOM_ASKALIDIS_ALL_OK`):**
  - Rebuilt the entire reduction from `PROOF.md` §2 independently and ran an exact sound-and-complete MRV backtracking solver `find_any_perfect_ss_matching` (making **zero** block-separation or connector-forcing assumptions) across **33 formulas** (`n=0/m=0`, `n=1/m=0`, `n=2/m=0`, duplicate-literal `n=1/m=1`, `n=1/m=2` UNSAT, full 8-clause 3-variable UNSAT $N=35$, 7-clause unique-SAT $N=32$, 4-variable 8-clause UNSAT $N=38$, plus 25 random 2–4 variable 3–9 clause formulas): **33/33** matched exact SAT/UNSAT, tree structure, exact diameter (`3` for $m=0$, `4` for $n,m \ge 1$), mutual acceptability, and master-list agreement.
  - Verified on `n=1, m=2` UNSAT ($N = 11$) an explicit size-10 socially stable matching (confirming max cardinality is strictly $10 < 11$) and a **negative ablation** removing a single edge $\{m_{\bar{x}_1}, w_{2,1}\} \in E_1$ (confirming a spurious size-11 socially stable matching immediately appears).

## 5. Non-Blocking Cosmetic Nits

- **`N1` (`PROOF.md:L24` — Theorem Item 4 wording):** Writing *"the restriction of $\succ_m$ to $W$ agrees identically with $\succ_{\mathrm{master}}$ on all acceptable women and on all unacceptable women"* is slightly awkward on first reading (since $w \in A(m)$ ranks above $w' \notin A(m)$ even if $w' \succ_{\mathrm{master}} w$); the accompanying parenthetical clarifies the exact (and standard incomplete-list master-list) meaning: $\succ_m|_{A(m)} = \succ_{\mathrm{master}}|_{A(m)}$ and $\succ_m|_{W \setminus A(m)} = \succ_{\mathrm{master}}|_{W \setminus A(m)}$, with $A(m) \succ_m \{m\} \succ_m (W \setminus A(m))$.
- **`N2` (`PROOF.md:L42` — $n = 0, m \ge 1$):** L42 states $n \ge 0, m \ge 0$; when $n = 0$ the literal set is empty so valid 3-SAT instances necessarily have $m = 0$ (handled cleanly with $G = P_4$, diameter 3).
- **`N3` (`verify.py:L432–497` — non-exhaustive check for $n \ge 3$):** For `var3_sat`, `var3_unsat_8`, and `var4_sat_random`, `verify.py` sets `do_exhaustive=False` and only checks block-separated matchings; our clean-room solver exhaustively verified all arbitrary IR perfect matchings on `var3_unsat_8` ($N = 35$), `n4_m8_unsat_sub` ($N = 38$), and 25 random 2–4 variable formulas with zero assumptions.
- **`N4` (`TARGET.md` & `verify.py:L559`):** `TARGET.md` omits a SHA-256 table; `verify.py:L559` has one exact integer `len(mu) // 2` division.
