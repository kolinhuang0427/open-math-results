# Independent Adversarial Audit: `mizuta-mfcs2019.79-mstr-ve-vs-ven`

- **Verdict:** **`PASS`** *(Pass-2 flip after both Pass-1 `FAIL` defects in §3 and verifier alignment were cleanly resolved; see §5)*
- **Audited Artifacts:**
  - [TARGET.md](TARGET.md)
  - [PROOF.md](PROOF.md)
  - [verify.py](verify.py)
- **Independent Audit Script:** [indep_audit.py](../../scratch/audit_mizuta/indep_audit.py)
- **Primary Source Checked Verbatim:** H. Mizuta, T. Hatanaka, T. Ito, and X. Zhou, *"Reconfiguration of Minimum Steiner Trees via Vertex Exchanges"*, MFCS 2019, LIPIcs **138**, pp. 79:1–79:11 (`doi:10.4230/LIPIcs.MFCS.2019.79`), Schloss Dagstuhl VoR PDF.

---

## Executive Summary

1. **Primary source & scope (`CHARTER.md`):** **CLEAN.** The open question in §5 Conclusion (p. 79:10) and formal definitions of `MSTR` under `VE` and `VE-N` in §2 (p. 79:4) are quoted verbatim and accurately. OpenAlex (`6` citing works, all spanning-tree reconfiguration / thesis) and literature searches show no prior graph class separating `MSTR-VE` (in `P`) from `MSTR-VE-N` (intractable). The class $\mathcal{C}_{\mathrm{sim\text{-}co}}$ (co-bipartite graphs augmented with disjoint-neighborhood simplicial pendants) is natural, hereditary, perfect, polynomial-time recognizable, and contains all co-bipartite graphs.
2. **Sections 1, 2, and 3.2 (Class $\mathcal{C}_{\mathrm{sim\text{-}co}}$, Lemma 1, Lemmas 2–3, Theorem 1, Staircase Construction, Lemma 5):** **AIRTIGHT.** Independently checked line by line and stress-tested on all `1,024` labeled graphs on $n = 5$ plus adversarial `ALL_A`/`ALL_B`, $B = \emptyset$, and disconnected edge cases.
3. **Underlying truth of Theorem 2 (`MSTR-VE-N` `PSPACE`-hardness on $\mathcal{C}_{\mathrm{sim\text{-}co}}$):** **TRUE.** Independent exhaustive enumeration over all `4,440` valid 3-cell states satisfying the Flank Invariant $\mathcal{I}(w)$ (on a stress-test LBA with colliding `R`, `L`, `S` transitions and self-loops) confirms unique projection (`multi_match = 0`), inductive closure (`escapes = 0`), and faithful simulation (`bad_steps = 0`).
4. **Pass-1 `FAIL` -> Pass-2 `PASS` (see §5 below):** Both Pass-1 proof errors in Section 3 (Lemma 4's non-reversible degree-4 construction and `verify.py` mismatch; Theorem 2 soundness's five false "can only" / impossible-move claims) have been cleanly and completely repaired.

---

## 1. Primary-Source & Novelty Audit

- **Verbatim problem statement (`LIPIcs.MFCS.2019.79`, p. 79:10):** Checked directly against the downloaded Dagstuhl VoR PDF; exact word-for-word match.
- **Definitions (`LIPIcs.MFCS.2019.79`, §2, p. 79:4):** Simple unweighted graphs, minimum Steiner trees of equal order $|V(T_0)| = |V(T_r)|$, `VE` adjacency $T[V(T) \setminus \{v\}] = T'[V(T') \setminus \{v'\}]$ (allowing $v = v'$), and `VE-N` adjacency adding $N_T(v) = N_{T'}(v')$. Exact match. (Note also that MFCS 2019 Lemma 1 on p. 79:5 already states Steiner-set equivalence under `VE`; `PROOF.md` Lemma 2 + Lemma 3(4) gives a self-contained proof.)
- **Novelty:** OpenAlex records `6` citing items for `doi:10.4230/LIPIcs.MFCS.2019.79` (all concerning spanning-tree reconfiguration with leaf/degree/diameter/distributed constraints, plus a general graph-reconfiguration thesis). Web and arXiv searches find no prior graph class separating `MSTR-VE` in `P` from `MSTR-VE-N` intractable.

---

## 2. Detailed Verification of Sound Sections (§1, §2, §3.2)

- **Definition 1 & Basic Properties (`PROOF.md` `L27–38`):** Hereditariness (restricting $(A, B, P)$ preserves cliques, independence, and disjoint clique neighborhoods) and perfection ($G \setminus P$ is co-bipartite, hence perfect by Lovász's theorem, and adding simplicial vertices preserves perfection) are both airtight.
- **Lemma 1 ($O(n^4)$-Time Recognition, `L40–52`):** Verified airtight, including isolated-vertex and twin-simplicial edge cases. If $p \in P$ is adjacent to $x \in \mathrm{Simp}(G)$ (w.l.o.g. $x \in A$), simpliciality of both forces $N_G[x] = N_G[p]$, so $A \subseteq N_G(p)$ and moving $p$ into $A$ preserves (1)–(3) while increasing $|A \cup B|$, proving $P \subseteq I_{\mathrm{simp}}$ for a max-$|A \cup B|$ partition; since $I_{\mathrm{simp}}$ is independent and $A, B$ are cliques, $|I_{\mathrm{simp}} \setminus P| \le 2$. Independently confirmed on all `1,024` labeled graphs on $n = 5$ (`INDEP_LEMMA1_ALL_1024_N5=PASS yes=997/1024`).
- **Lemma 2 & Lemma 3 (`L60–89`):** Fixed-vertex-set `VE` connectivity (via cycle-sliding + graphic matroid basis exchange), exclusion of $P \setminus S$, $d \in \{0, 1, 2\}$ bound (shortest $A$–$B$ path cannot have an internal vertex $z \in P$ since $N_G(z)$ is a clique), non-emptiness of $W$, and multi-component `VE` step construction in Lemma 3(4) are all completely airtight.
- **Theorem 1 (`MSTR-VE` $\in O(n^4)$, `L91–145`):** Claims 1 and 2 were verified case by case (`ALL_A`, `ALL_B`, edge witnesses, cost-sum comparison when $\mathrm{cost}(Q_1 \cup Q_2) = d + 1$, $|S| \le 1$, $B = \emptyset$, and simultaneous `ALL_A`/`ALL_B` with only cost-1 vs cost-0 bridges). Running time $O(n^4)$ is accurate. Independently confirmed (`INDEP_THM1_EDGE_CASES=PASS`).
- **Section 3.2 & Lemma 5 (`L183–244`):** $G \in \mathcal{C}_{\mathrm{sim\text{-}co}}$ with $P = S = \mathrm{Simp}(G)$ (every $v \in C_i$ is adjacent to $s_i$ and to another same-parity layer $C_{i'}$, which are non-adjacent, so no vertex of $A \cup B$ is simplicial), $G$ is connected, $|V(G)| = O(n)$, $\mathrm{OPT} = 2(k + 4)$, permanent bridge $v_0 v_{k+3}$ makes `VE` trivial (`1` component), and `VE-N` neighborhood pinning reduces exactly to the local layer game on $C_2, \dots, C_{k+1}$.

---

## 3. Blocking Proof Defects (Reason for `FAIL`)

### Defect 1: Lemma 4 Constructs a Non-Reversible Degree-4 Machine and Contradicts Its Own Statement and Proof (`PROOF.md` `L155–181`; `verify.py` `L596–605`)

1. **Exact mathematical error:**
   - Lemma 4 (`L157`) claims: *"There exists a fixed **reversible** deterministic single-tape LBA $\widehat{M}$..."*, where `L155` defines *"reversible if every configuration has out-degree at most $1$ and in-degree at most $1$ in the directed configuration graph of $M$."*
   - Step 1 (`L165`) defines $\delta_u$ by replacing each $(q, a) \to (q', a', d) \in \delta$ with $((q, d_{\mathrm{in}}), a) \to ((q', d), a', d)$ **for each $d_{\mathrm{in}} \in \{N, L, R, S\}$**.
   - Consequently, for **every** transition $(q, a) \to (q', a', d) \in \delta$, all four distinct transitions $((q, N), a), ((q, L), a), ((q, R), a), ((q, S), a) \in \delta_u$ enter the **exact same** target state $v = (q', d)$ writing the exact same symbol $a'$ in direction $d$.
   - Therefore:
     - In Copy 1, every target configuration $(p', (\mathsf{F}, (q', d)), t')$ has **in-degree `4`** (violating `L177`: *"In $(\mathsf{F}, v)$, inherits backward determinism of $M$"*).
     - In Copy 2, every reverse state $(\mathsf{B}, (q', S))$, $(\mathsf{BR}, (q', R))$, or $(\mathsf{BL}, (q', L))$ reading $a'$ has **out-degree `4`** (violating `L176`: *"if two transitions $(u_1, a_1), (u_2, a_2) \in \delta_u$ entered $(v, a', d)$, then $M$ itself would have two predecessors ... contradicting reversibility of $M$"* — false because $(u_1, a) = ((q, N), a)$ and $(u_2, a) = ((q, L), a)$ are distinct in $\delta_u$ yet project to the single predecessor $(q, a)$ of $M$!).
     - In the undirected configuration graph, the component of $C_0(x)$ is a **4-way branching tree**, contradicting `L180` (*"the undirected component of $C_0(x)$ is a simple path"*).
2. **Concrete computational counterexample ([indep_audit.py](../../scratch/audit_mizuta/indep_audit.py)):**
   - Running the literal `PROOF.md:L165` construction on `verify.py`'s own 6-transition reversible LBA `delta_M` (whose original configuration graph has `(max_out, max_in) = (1, 1)`) yields **`(max_out, max_in) = (4, 4)`**.
   - Furthermore, `verify.py` (`L596–605`) does **not** implement `PROOF.md:L165`: it silently replaces `d_in in {N, L, R, S}` with `din in sorted(in_dirs[q])`. Even that modified code fails with **`(max_out, max_in) = (2, 2)`** on the valid reversible LBA `delta_loop = [(q0,0,q1,1,R), (q1,0,q0,0,L), (q1,1,q_acc,1,S), (q0,1,q_rej,0,S)]` (whose original configuration graph has `(1, 1)` on $n = 3$), because `q0 = q_start` has an incoming transition (`in_dirs[q0] = {"N", "L"}`) and `PROOF.md` never proves either unidirectionality of $M$ or $\mathrm{in\text{-}deg}_M(q_{\mathrm{start}}) = 0$.
3. **Clean ways to repair Lemma 4:**
   - **Option A (True reversible unidirectional LBA):** Prove in 3 lines that any reversible single-tape LBA $M$ on tape length $n \ge 3$ is **automatically unidirectional** (if two transitions entered the same $q'$ with distinct directions $d_1 \neq d_2$, a configuration at cell $2$ writing both post-symbols at their respective source cells would have two distinct predecessors), and ensure $q_{\mathrm{start}}$ has in-degree $0$ in $M$ (standard in Lange–McKenzie–Tapp 2000, whose Bennett-style reversible TMs are already unidirectional with $\mathrm{in\text{-}deg}(q_{\mathrm{start}}) = 0$). Then Step 1 is unnecessary: each $q \in Q$ already has a unique entering direction $d(q) \in \{N, L, R, S\}$, and Copy 1 + Toggle + Copy 2 truly satisfies `(max_out, max_in) <= (1, 1)` with simple-path components.
   - **Option B (Drop reversibility entirely — even simpler):** Because §3.2–§3.3 never use reversibility of $\widehat{M}$, Lemma 4 can simply take any **forward-deterministic** single-tape LBA $M$ deciding $L$ that halts on all inputs, erases its tape to a blank symbol and returns its head to cell $1$ upon acceptance to reach a unique accepting sink $C_{\mathrm{acc}} = (1, q_{\mathrm{acc}}, \sqcup^n)$ of out-degree $0$, and halts in a rejecting sink of out-degree $0$ otherwise. Because every weak connected component of a finite directed graph with out-degree $\le 1$ contains at most one sink, $C_{\mathrm{acc}}$ is reachable from $C_0(x)$ in the undirected configuration graph of $M$ if and only if $x \in L$.

### Defect 2: Five False "Can Only" / Impossible-Move Claims in Theorem 2 Soundness (`PROOF.md` `L294, L301–303, L307`)

While the Flank Invariant $\mathcal{I}(w)$ and projection $\pi(w)$ in Definition 2 are genuinely inductively closed (`valid_I = 4440`, `escapes = 0`, `bad_steps = 0` in [indep_audit.py](../../scratch/audit_mizuta/indep_audit.py)), the written case analysis in `PROOF.md` makes five false assertions that contradict the actual $E_{\mathrm{int}}$ adjacency structure:

1. **`L294` (`CL_R` left half, and mirror `CL_L`):** Claims *"Its left half $P_2$ can only move to $\mathsf{T}(a'_\tau)$"*. **False:** $P_2(\tau, b)$ can also move directly to $P_2(\tau', b')$ for any other $R$-move $\tau'$ with $a'_{\tau'} = a'_\tau = t_j$ and any $b' \in \Gamma$ (witnessed: `CL_R->CL_R`), staying quiet `CL_R` with the same $\mathrm{tsym} = t_j$ and preserving $\mathcal{I}, \pi$. (And symmetrically `CL_L->CL_L`.)
2. **`L301` (`H` right half):** Erroneously lists **`or R1_L(\sigma, t_p)`** as a possible right-half move from `H`$(q, t_p) = (\mathsf{H}, \mathsf{H})$. **Impossible:** $(\mathsf{H}(q, t_p), R_1^L(\sigma, t_p)) \notin E_{\mathrm{int}}$ (`R1_L` is reached via `H -> R2_L -> R1_L`, moving $v_{2p}$ first and then $v_{2p+1}$).
3. **`L302` (`R2_R` right half, and mirror `R2_L`):** Claims *"$v_{2p+1}$ can only revert to $\mathsf{H}(q, t_p)$"*. **False:** keeping $v_{2p} = \mathsf{H}(q, t_p)$ fixed (when $w_{p+1}$ is quiet), $v_{2p+1}$ can move directly from $R_1(\tau, t_p)$ to **any** right partner of $\mathsf{H}(q, t_p)$ in $E_{\mathrm{int}}$ accepted by $v_{2p+2} = \mathsf{T}$, yielding `H`, another `R2_R`, `S1_R`, or `SM1` (witnessed: `R2_R->S1_R`, `R2_R->SM1`). All preserve $\mathcal{I}, \pi$ and keep any left flank `S2_R` valid.
4. **`L303` (`SM1`/`SM2` chain):** Claims *"Thus the chain $(\mathsf{H}, \mathsf{H}) \leftrightarrow (\mathsf{H}, \mathsf{M}) \leftrightarrow (\mathsf{M}, \mathsf{M}) \leftrightarrow (\mathsf{M}, \mathsf{H}) \leftrightarrow (\mathsf{H}, \mathsf{H})$ admits no other edges in $E_{\mathrm{int}}$"*. **False:** only the middle state $(\mathsf{M}, \mathsf{M})$ has degree $2$ in $E_{\mathrm{int}}$; at $(\mathsf{H}, \mathsf{M})$ (`SM1`), moving $v_{2p+1}$ directly reaches `R2_R`, `S1_R`, or another `SM1` (witnessed: `SM1->R2_R`, `SM1->S1_R`, `SM1->SM1`), and symmetrically at $(\mathsf{M}, \mathsf{H})$ (`SM2`), moving $v_{2p}$ directly reaches `R2_L`, `S1_L`, or another `SM2`.
5. **`L307` (`S1_R` at $(\mathsf{H}, P_1)$, and mirror `S1_L`):** Claims *"$v_{2p+1}$ can only revert $P_1 \to \mathsf{H}$"*. **False:** when $w_{p+1}$ is quiet, $v_{2p+1}$ can jump directly from $P_1$ to `H`, `R2_R`, another `S1_R`, or `SM1` (witnessed: `S1_R->R2_R`, `S1_R->S1_R`, `S1_R->SM1`), all preserving $\mathcal{I}, \pi$ and any left flank `S2_R`; conversely, when $w_{p+1} = \text{`R1\_R`}(\tau, b)$, $v_{2p+2} = R_1(\tau, b)$ blocks moving $v_{2p+1}$ to $\mathsf{H}$ (since $(\mathsf{H}, R_1) \notin E_{\mathrm{ext}}$).

**Clean fix for Defect 2:** State one unified observation for the four **left-anchored head states** $\{(\mathsf{H}(q, t_p), X) : X \in \{\mathsf{H}(q, t_p), R_1^R, P_1^R, \mathsf{M}\}\}$ (i.e., `H`, `R2_R`, `S1_R` at $(\mathsf{H}, P_1)$, and `SM1` at $(\mathsf{H}, \mathsf{M})$): whenever $v_{2p+2}$ is $\mathsf{T}$ (quiet $w_{p+1}$), any right-half move keeping $v_{2p} = \mathsf{H}(q, t_p)$ stays inside these four types, preserves $\mathcal{I}$ and $\pi$, and keeps any left flank `S2_R` valid; when $w_{p+1}$ is `R1_R` or `S2_L`, $E_{\mathrm{ext}}$ blocks all right-half moves out of $(\mathsf{H}, P_1)$ or `H`. Symmetrically for the four right-anchored head states (`H`, `R2_L`, `S1_L` at $(P_1^L, \mathsf{H})$, `SM2` at $(\mathsf{M}, \mathsf{H})$). Also allow direct `CL_R->CL_R'` and `CL_L->CL_L'` moves and remove the impossible `H -> R1_L` branch.

---

## 4. Computational Verification & Minor Verifier Notes

### Audited Script: [verify.py](verify.py)

Ran with `-B -W error -u` across `PYTHONHASHSEED=1, 2, 3`; all exited with code `0` and identical outputs:

```text
AST_AUDIT_CLEAN
CHECK1_OK (500 graphs: yes=396, no=104, herd_checked=371, mismatches=0)
CHECK2_OK (vset=4000, d0=[2363, 4], d1=[272, 1], d2=[38, 2], tree_ve=227, tree_disc=2, mismatches=0)
CHECK3_OK (disc_d0=(6,4,2), disc_d1=(7, 4, 2), disc_d2=(10, 5, 2))
CHECK4_OK (|Q|=12, |tr|=18, max_out=1, max_in=1, 4/4 exact)
CHECK5_OK (4cell_RL:states=10104,edges=131304,pure=8; 3cell_shared_q1:states=388,edges=2926,pure=3; 3cell_RLS:states=560,edges=3252,pure=8; 3cell_R_S_L:states=213,edges=1202,pure=4; 3cell_R_S_L_bidir:states=227,edges=1254,pure=4; 3cell_S_into_L:states=49,edges=198,pure=3; 3cell_Toggle_RSLrev:states=229,edges=1304,pure=4; 3cell_stress_all_flanks:states=269,edges=1536,pure=5)
CHECK6_OK (|V(G)|=96, OPT=16, C_sim-co=True, conn=True, VE_comps=1, VE_swaps=4, VEN_states=86, VEN_pure=6==6, disc=True)
ALL_CHECKS_PASSED
```

### Independent Adversarial Script: [indep_audit.py](../../scratch/audit_mizuta/indep_audit.py)

Ran with `PYTHONHASHSEED=1 -B -W error -u` (`RC=0`):

```text
INDEP_LEMMA1_ALL_1024_N5=PASS yes=997/1024
INDEP_THM1_EDGE_CASES=PASS
INDEP_LEMMA4_BUG_CONFIRMED literal_proof_deg=(4, 4) verify_loop_deg=(2, 2)
INDEP_STAIRCASE_ALL_I=PASS valid_I=4440 escapes=0 bad_steps=0 omitted_moves_witnessed=['CL_R->CL_R', 'R2_R->S1_R', 'R2_R->SM1', 'S1_R->R2_R', 'S1_R->S1_R', 'S1_R->SM1', 'SM1->R2_R', 'SM1->S1_R', 'SM1->SM1']
INDEP_AUDIT_COMPLETE
```

### Minor Verifier & Hygiene Observations (To Address Alongside the Two Proof Fixes)

- Add `signal.alarm(30)` to `verify.py`.
- Align `verify.py` `CHECK4` (`L596–657`) with the repaired Lemma 4 and test it on a multi-step looping LBA (not just an acyclic unidirectional toy).
- `PROOF.md` markdown hygiene is otherwise clean (`55,969B`, `324L`, `$$ = 16`, `$ = 2634`, zero absolute URI links, zero broken relative links, zero internal agent IDs or board sequence refs).

---

## 5. Pass-2 Re-Audit Addendum (2026-12-31)

Both Pass-1 `FAIL` defects were re-audited line by line against the repaired [PROOF.md](PROOF.md) (`60,166B`, `337L`) and [verify.py](verify.py) (`1,212L`):

1. **Defect 1 Resolved — Lemma 4 (`PROOF.md` `L130–155` & `verify.py` `CHECK4` `L507–609`):**
   - Replaced the flawed reversible uncomputation with the deterministic launch–simulate–seek–erase LBA $\widehat{M}$ (fresh sentinels $\triangleright, \triangleleft \notin \Gamma_0$, blank $\sqcup \in \Gamma_0$, $n = s(|x|) + 2 \ge 4$, fresh states $q_0, q_{\mathrm{seek\_R}}, q_{\mathrm{erase\_L}}, q_{\mathrm{done}}$).
   - Verified that **every** configuration in $\{1, \dots, n\} \times \widehat{Q} \times \Gamma^n$ (including arbitrary non-well-formed tapes and even when $q_{\mathrm{start}}$ has incoming transitions in $\delta_0$) has out-degree $\le 1$ in the directed configuration graph $D$; off-tape attempts have out-degree $0$; and every transition preserves sentinel positions.
   - Verified the 4-line unique-sink proof (`L146`): on a shortest undirected path $z_0, \dots, z_m$ ($m \ge 1$) between distinct sinks $u = z_0, v = z_m$, vertices are distinct, so out-degree $\le 1$ forces $z_{i+1} \to z_i$ inductively for all $i$, contradicting that $v$ is a sink. Thus $C_{\mathrm{done}}(x) = (1, q_{\mathrm{done}}, \triangleright \sqcup^{n-2} \triangleleft)$ is reachable from $C_0(x)$ in the undirected configuration graph of $\widehat{M}$ iff $x \in L$.
   - Confirmed zero remaining dependence on reversibility (`in_deg <= 1`) anywhere in §3.2 or §3.3.
   - Confirmed `verify.py` `CHECK4` implements Lemma 4 1-to-1 on a non-reversible looping LBA ($q_{\mathrm{start}}$ has an incoming transition executed twice on `(0, 1)`, dirty accepting tape `(1, 1)`, `max_out = 1`, `max_in = 2`, 4/4 exact).
2. **Defect 2 Resolved — Theorem 2 Soundness (`PROOF.md` `L275–315`):**
   - `CL_R` (`L282`, mirrored `CL_L`) now covers all three $E_{\mathrm{int}}$ left-half moves (`T`, `CL_R'`, and blocked `R1_R`) plus the unique right-half move (`S2_R`).
   - Impossible `H -> R1_L` branch removed (`L292, L300`).
   - Unified left-anchored head states $\mathcal{L}_p(q, t_p) := \{(\mathsf{H}(q, t_p), X) \in E_{\mathrm{int}}\}$ (`H`, `R2_R`, `S1_R` in $(\mathsf{H}, \mathsf{P}_1)$ form, `SM1` in $(\mathsf{H}, \mathsf{M})$ form) and symmetric right-anchored head states $\mathcal{R}_p(q, t_p)$ cleanly cover all legal right-half (resp. left-half) jumps across all four neighbor cases ($v_{2p+2} = \mathsf{T}(\#)$, quiet $\mathsf{T}(t_{p+1})$, pinned `R1_R`, pinned `S2_L`), preserving $\mathcal{I}$, $\pi$, and any active flank.
   - Verified every remaining central-cell bullet (`R2_R`, `SM1`/`SM2`, `R1_R`, `S1_R`, and mirrors) against the exhaustive $E_{\mathrm{int}}$/$E_{\mathrm{ext}}$/$E_{\mathrm{L}}$/$E_{\mathrm{R}}$ transition tables with zero remaining false "can only" claims. *(Editorial non-blocking note: at `L308`, the parenthetical `(\mathsf{P}_1^R, \mathsf{P}_2^R) \notin E_{\mathrm{ext}}` for `CL_L` has a minor superscript typo for `(\mathsf{P}_1^R, \mathsf{P}_2^L) \notin E_{\mathrm{ext}}`; both non-memberships hold and `v_{2p+2}` is indeed blocked.)*
3. **Repaired Verifier Execution & Hygiene (`PYTHONHASHSEED=1, 2`, `-B -W error -u`, both `RC=0`):**
   - `signal.alarm(30)` added (`verify.py` `L21`); `AST_AUDIT_CLEAN` (zero floats, zero `/`).
   - `CHECK5` adds 9th case `3cell_stress_soundness_moves` (`918` reachable states, independently verified to witness all 9 listed transition types).
   - Raw output markers:
     ```text
     AST_AUDIT_CLEAN
     CHECK1_OK (500 graphs: yes=396, no=104, herd_checked=371, mismatches=0)
     CHECK2_OK (vset=4000, d0=[2363, 4], d1=[272, 1], d2=[38, 2], tree_ve=227, tree_disc=2, mismatches=0)
     CHECK3_OK (disc_d0=(6,4,2), disc_d1=(7, 4, 2), disc_d2=(10, 5, 2))
     CHECK4_OK (|Q|=9, |tr|=14, max_out=1, max_in=2, qstart_visits_01=2, 4/4 exact)
     CHECK5_OK (4cell_RL:states=10104,edges=131304,pure=8; 3cell_shared_q1:states=388,edges=2926,pure=3; 3cell_RLS:states=560,edges=3252,pure=8; 3cell_R_S_L:states=213,edges=1202,pure=4; 3cell_R_S_L_bidir:states=227,edges=1254,pure=4; 3cell_S_into_L:states=49,edges=198,pure=3; 3cell_Toggle_RSLrev:states=229,edges=1304,pure=4; 3cell_stress_all_flanks:states=269,edges=1536,pure=5; 3cell_stress_soundness_moves:states=918,edges=9188,pure=6)
     CHECK6_OK (|V(G)|=96, OPT=16, C_sim-co=True, conn=True, VE_comps=1, VE_swaps=4, VEN_states=86, VEN_pure=6==6, disc=True)
     ALL_CHECKS_PASSED
     ```
   - `PROOF.md` lint clean (`60,166B`, `337L`, `$$ = 18`, `$ = 2834`, zero absolute URI links, zero broken relative links, zero internal agent IDs or board sequence refs).

**Final Verdict:** **`PASS`** (promotion-ready).
