# Adversarial Audit Report: `bertrand-rta2012.101-cfgts-coverability-pspace`

**Auditor:** `audit-3` (blind Pro audit)  
**Target:** `targets/bertrand-rta2012.101-cfgts-coverability-pspace/`  
**Primary Source Checked:** Nathalie Bertrand, Giorgio Delzanno, Barbara König, Arnaud Sangnier, and Jan Stückrath, *"On the Decidability Status of Reachability and Coverability in Graph Transformation Systems"*, RTA 2012, LIPIcs 15:101–116 (`doi:10.4230/LIPIcs.RTA.2012.101`, all 16 pages read directly from Dagstuhl DROPS).

## Verdict: `PASS`

Both **Theorem 1** (`PSPACE`-completeness of coverability for general context-free GTS with unbounded hyperedge arity) and **Theorem 2** (`NP`-completeness for every fixed bounded arity $c \in \mathbb{N}_0$) are **mathematically sound**, faithful to every definition, quantifier, and hypothesis of `LIPIcs.RTA.2012.101`, and independently verified against both `verify.py` and a zero-shared-code test suite (including concrete unabstracted SPO hypergraph BFS on the `PSPACE`-hardness reduction).

---

## 1. Primary-Source Statement, Definitions & Hypotheses (`PASS`)

Verified directly against `LIPIcs.RTA.2012.101`:

- **Exact open problem quote (`TARGET.md` L17):** Matches `LIPIcs.RTA.2012.101`, §5 Conclusion, p. 115 verbatim:
  > *"One unsolved problem remains: the exact complexity of coverability for context-free GTS. We currently know that the problem is in PSPACE and we have an NP-hardness proof, but the exact complexity is open."*
- **Hypergraph and morphism definitions (`PROOF.md` §1 vs `RTA 2012` Defs. 1–2, p. 102):** Finite label set $\Lambda$ with arity map $\mathrm{ar}: \Lambda \to \mathbb{N}_0$ (0-ary edges explicitly included in Def. 1 and Example 4, p. 104); ordered attachment tuples $c_G : E_G \to V_G^*$ with $|c_G(e)| = \mathrm{ar}(l_G^E(e))$; subgraph order $G \sqsubseteq_s H$ defined by existence of a total, injective, label-preserving morphism (`RTA 2012` p. 103). Exact match.
- **SPO rewriting (`PROOF.md` §1 vs `RTA 2012` Def. 3, pp. 103–104):** Matches $m : L \hookrightarrow G$ are total, injective, label-preserving; rules $r : L \rightharpoonup R$ are partial morphisms. Under Def. 7, $r_V$ is total and injective on $V_L$ and $r_E$ is undefined on $e_L$, so $E_D = \emptyset$ and rewriting deletes only $m(e_L)$, glues $r_V(V_L)$ to $m(V_L)$, and adds $V_R \setminus r_V(V_L)$ and $E_R$ disjointly. Exact match.
- **Context-free GTS & Coverability (`PROOF.md` §1 vs `RTA 2012` Defs. 6–7, pp. 105, 107):** Every rule $r \in \mathcal{R}$ has a single LHS hyperedge attached to a duplicate-free sequence of nodes, with $r$ total and injective on $V_L$ and undefined on $e_L$. Def. 7 restricts only $\mathcal{R}$ (not $G_0$, as p. 107 explicitly drops the single-axiom non-terminal distinction; moreover, even under a single-axiom requirement, one $0$-ary rule $S_0 \rightharpoonup G_0$ yields an equivalent reduction).
- **Arity regime:** Uniform unbounded arity (Theorem 1, `PSPACE`-complete) and every fixed arity bound $\max_{\ell \in \Lambda_{\mathrm{used}}} \mathrm{ar}(\ell) \le c$ (Theorem 2, `NP`-complete) are both cleanly separated and proved in full.

---

## 2. Adversarial Proof Audit

### 2.1. Theorem 1 — Membership in `PSPACE` (`PROOF.md` §2.1, L30–79): `PASS`

- **Backward relation $K \Longleftarrow_{\mathrm{req}} P$ (L32–41):** Carefully enforces condition (1) (no vertex mapped outside $r_V(V_L)$ may touch $E_K \setminus S_E$) and condition (2) (non-triviality: either $S_E \neq \emptyset$ or at least one isolated vertex of $K$ maps outside $r_V(V_L)$). Every fresh vertex in $P$ occurs in $c_P(e_{\mathrm{new}})$, which is duplicate-free by injectivity of $r_V$ and $\psi_V$.
- **Lemma 1 (L43–50):** $\mathrm{iso}(P) \subseteq \mathrm{iso}(K) \setminus (S_V \setminus \psi_V^{-1}(r_V(V_L)))$ holds without exception (no vertex of $V_K \setminus S_V$ can lose an incident edge since all endpoints of $S_E$ lie in $S_V$; vertices in $S_V \cap \psi_V^{-1}(r_V(V_L))$ attach to $e_{\mathrm{new}}$; fresh vertices attach to $e_{\mathrm{new}}$). Case split $S_E \neq \emptyset$ vs $S_E = \emptyset$ (condition (2)) yields $\Phi(P) \le \Phi(K)$ and $|V_P| \le |E_P| M_{\mathrm{ar}} + |\mathrm{iso}(P)| \le \Phi(P)\max(1, M_{\mathrm{ar}})$, including $M_{\mathrm{ar}} = 0$.
- **Lemma 2 (L52–71):** Both directions verified step-by-step:
  - ($\Leftarrow$) $\beta : K \hookrightarrow H$ is well-defined, label-preserving, and injective on both $V_K$ and $E_K$; cross-injectivity between $S_V$ and $V_K \setminus S_V$ holds because $\iota_R(V_R \setminus r_V(V_L)) \cap V_G = \emptyset$, forcing any collision into $r_V(V_L)$ where $\beta_V = \alpha_V$.
  - ($\Rightarrow$) Handles erasing steps cleanly: if condition (2) fails ($S_E = \emptyset$ and no isolated vertex maps outside $r_V(V_L)$), then condition (1) forces $S_V \subseteq \psi_V^{-1}(r_V(V_L))$, so $G_f \sqsubseteq_s H_{L-1}$ directly with no backward step needed. Otherwise $\alpha : P \hookrightarrow H_{L-1}$ is injective (a collision $\phi_V(v) = m(v_i) = \iota_R(r_V(v_i))$ for fresh $u_i$ would force $v \in S_V$ and $\psi_V(v) = r_V(v_i)$, contradiction).
- **`NPSPACE` space bound (L73–79):** Crucially, L23 discards unused labels in $\Lambda \setminus \Lambda_{\mathrm{used}}$, so $M_{\mathrm{ar}} = \max(\{0\} \cup \{\mathrm{ar}(\ell) : \ell \in \Lambda_{\mathrm{used}}\})$ is bounded linearly by the unary length of edge attachment tuples in the input. Hence $|V_K| \le \Phi(G_f)\max(1, M_{\mathrm{ar}})$ is polynomial in input size, and Savitch's theorem gives `PSPACE`.

### 2.2. Theorem 1 — `PSPACE`-Hardness (`PROOF.md` §2.2, L81–182): `PASS`

- **Reduction validity:** All rules in (1)–(4) (L121–137) have $L = (V_0, \{e_L\}, [e_L \mapsto (x)_{x \in V_0}], E)$ (duplicate-free), $r_V = \mathrm{id}_{V_0}$ (total, injective), and $r_E$ undefined on $e_L$, satisfying Def. 7 strictly. Every partial map $f_{\tau,i}, f_{\mathrm{er},i,c}, f_{\mathrm{mv},i,d}$ is injective on its domain and preserves the block partition $V_Q \sqcup V_1 \sqcup \cdots \sqcup V_m$; thus every $R_f$ has a duplicate-free $E$-edge. Polynomial size $O((|\delta| + |\Gamma|)(|Q| + |\Gamma|) m^2)$ verified (even logspace).
- **Lemma 3 (Execution invariant, L146–158):** Checked the composition/inversion direction explicitly: slot $y$ of $e_{\ell+1}$ holds $m(f^{-1}(y)) = u_\ell(f^{-1}(y)) = h_\ell^{-1}(f^{-1}(y)) = (f \circ h_\ell)^{-1}(y) = h_{\ell+1}^{-1}(y)$ iff $y \in \mathrm{im}(h_{\ell+1})$, and a vertex in $V_{H_{\ell+1}} \setminus V_0$ otherwise. All $N$ unary anchor edges $m_x(x)$ remain unique and untouched.
- **Coverability equivalence (L161–166):** Uniqueness of each $m_{s_r}(s_r)$ forces $\phi_V(s_r) = s_r$ for all $r \in \{0, \dots, m\}$, uniqueness of $F$ (which terminates rewriting since no rule rewrites $F$ and the unique $E$-edge is consumed) forces $u_\ell(t_r) = s_r \in V_0$, which by Lemma 3(2) is equivalent to $h_\ell(s_r) = t_r$ for all $r$.
- **Simulation equivalence (L168–181):** Verified all edge cases:
  - $q_0 = q_{\mathrm{acc}}$ ($T = 0$, immediate cleanup + $r_{\mathrm{fin}}$);
  - $m = 1$ (no move rules needed; transitions with $d \in \{-1, +1\}$ are vacuously impossible on both sides; $q_0 = q_{\mathrm{acc}}$ still erases cell $1$ if non-blank);
  - empty word $w = \varepsilon$ ($m \ge 1$);
  - transitions out of $q_{\mathrm{acc}}$ in $\delta$ (excluded from rules (1), harmless because acceptance occurs at the minimal $p^*$ with $q_{p^*} = q_{\mathrm{acc}}$);
  - dropped-cell impossibility: since $\mathrm{dom}(f \circ h) \subseteq \mathrm{dom}(h)$, any mismatched transition/symbol drops $s_r$ permanently and cannot be resurrected.

### 2.3. Theorem 2 — Bounded-Arity `NP`-Completeness (`PROOF.md` §3, L184–230): `PASS`

- **`NP`-hardness (L189–191):** The $c = 0$ Set Cover reduction uses $0$-ary hyperedges ($0 \le c$ for every $c \ge 0$), valid under Defs. 1 & 7, and is exact; $k$-Clique for $c \ge 2$ with $\mathcal{R} = \emptyset$ is also exact.
- **Membership in `NP` (L193–230):** Audited all subtle hyperedge-replacement edge cases carefully:
  - *Dropping a boundary vertex into $\mathrm{iso}(G_f)$:* If a vertex $w \in V(e_a)$ is dropped into an isolated vertex of $G_f$ at step $k_2 \in (a, b]$, then $\mathrm{dom}(\pi_p)$ strictly shrinks at $k_2$ (and never regrows), so no repeated summary state $(l(e_i), \pi_i) = (l(e_j), \pi_j)$ can straddle $k_2$.
  - *Local fresh vertices copied into branching nodes:* If a fresh vertex $w \notin \phi_V(V_{G_f})$ created in $(a, j]$ survives to slot $q' \notin \mathrm{im}(\pi_j)$ of $e_j$ and is copied by a branching rule $r_{b+1}$ into two branches before being dropped, the bijection $\sigma : V(e_j) \to V(e_i)$ maps $w$ to the fresh slot vertex $c(e_i)[q'] \notin V(P_a)$ (disjoint from all other branches of $T$), preserving the exact slot equality pattern and branching applicability.
  - *Duplicate attachments in leaf $e_b$:* Summary states are taken strictly for $i, j \in \{a, \dots, b-1\}$ (all rewritten, hence duplicate-free), so $\pi_i$ is always a well-defined partial injection and $\sigma$ preserves any duplicate vertex pattern in $e_b$.
  - *Exact length bound (L221–225):* There are at most $|\Lambda|(c+1)^c$ summary states per chain, at most $\Phi(G_f)$ leaves, at most $\Phi(G_f) - 1$ branching nodes, and at most $|V_{G_f}|$ unique vertex-birth steps $b(v) = p$ (covering both marked unary nodes and any 1-child erasing step $|S_{E,p}| = 0$ eliminating a leaf $v \in \mathrm{iso}(G_f)$). Summing yields $t \le (2\Phi(G_f) + |V_{G_f}|)(1 + |\Lambda|(c+1)^c)$, polynomial for fixed $c$, including the empty-target edge case $G_f = \emptyset$ ($t = 0$).

---

## 3. Verification Runs & Independent Zero-Shared-Code Audit

### 3.1. Target Verifier (`verify.py`)
Command:
```
.venv/bin/python -B -W error -u targets/bertrand-rta2012.101-cfgts-coverability-pspace/verify.py
```
Result: exited with code `0`:
```
AST_CLEAN_OK
BACKWARD_REQ_AGREEMENT_OK adv=5 rand=30 rand_yes=8
NTM_REDUCTION_OK tests=9 sample_sizes=(V=18,R=19,states=27)
DROPPED_CELL_TRAP_OK explored=6
CHAIN_SHORTENING_OK full=(0, 4, 4) short=(0, 4, 4)
BOUNDED_ARITY_NP_OK
ALL_CHECKS_PASSED
```

### 3.2. Independent Zero-Shared-Code Check (`/tmp/independent_cfgts_audit.py`)
Implemented all hypergraph, SPO rewriting, subgraph isomorphism, backward $\Longleftarrow_{\mathrm{req}}$, NTM reduction, and shortening checks from scratch with zero shared code from `verify.py`.

Command:
```
.venv/bin/python -B -W error -u /tmp/independent_cfgts_audit.py
```
Result: exited with code `0` in `0.03s`:
- `TEST_1_LEMMAS_1_2_OK`: 100% forward/backward coverability agreement on 3 extra adversarial cases (boundary vertex dropped to isolated vertex, empty $G_f$, multi-step fresh-to-isolated cascade) plus 60 random context-free GTS instances (28 YES, 32 NO), checking Lemma 1's $\Phi(P) \le \Phi(K)$ and $|V_P| \le \Phi(P)\max(1, M_{\mathrm{ar}})$ bounds and Theorem 2's exact shortest-length bound $b_d \le (2\Phi(G_f) + |V_{G_f}|)(1 + |\Lambda|(c+1)^c)$ on every instance.
- `TEST_2_PSPACE_HARDNESS_OK`: **concrete unabstracted SPO hypergraph BFS** directly on the reduced $(G_0, G_f, \mathcal{R})$ for 5 $m = 2$ NTM inputs (accepting, rejecting, empty word $w = \varepsilon$, spurious outgoing transition from $q_{\mathrm{acc}}$) confirming no hypergraph shortcut exists outside Lemma 3, plus a 4-cell binary-counter NTM (accepting & rejecting inputs) with full concrete SPO witness replay.
- `TEST_3_MULTIBRANCH_SHORTENING_OK`: verified Theorem 2 chain shortening on an interleaved two-branch derivation combining a dropped isolated vertex of $G_f$, a parallel branch creating a vertex of $G_f$ interleaved inside the chain, a repeated $(l, \pi)$ state replacing a local fresh vertex copied into two branches by $r_{b+1}$, and a duplicate-vertex leaf $D(u, u)$.

---

## 4. Minor Non-Blocking Expositional Notes

None of the following affect mathematical validity, and no fix is required:
1. **Parallel-independence reordering in Theorem 2 (`PROOF.md` L206–207, L228):** Context-free rewriting steps on disjoint hyperedges commute (parallel independence), so the steps along a chain in the derivation forest $T$ may be assumed contiguous after topological reordering of $T$ (making global snapshot claims like *"every vertex of $V(K_p)$ outside $V(e_p)$ already belongs to $V(K_a)$"* literally true even when $T$ has parallel branches). Explicitly stating this one-line reordering remark would make the exposition slightly cleaner.
2. **1-child erasing nodes (`PROOF.md` L195, L203, L223–225):** Grouping 1-child steps with $|S_{E,p}| = 0$ (which eliminate a single leaf $v \in \mathrm{iso}(G_f)$ at its unique birth step $b(v) = p$) explicitly alongside marked unary nodes in L203 (as already noted parenthetically in L225) makes the partition of non-leaf nodes of $T$ completely transparent; the stated bound $t \le (2\Phi(G_f) + |V_{G_f}|)(1 + |\Lambda|(c+1)^c)$ holds verbatim as written.
3. **Set Cover budget `b` (`PROOF.md` L190):** Standard Set Cover assumes $b \le k$ (clamping $b := \min(b, k)$ in polynomial time otherwise), ensuring $|E_{G_0}| = b \le k$ is polynomial in the input size.
