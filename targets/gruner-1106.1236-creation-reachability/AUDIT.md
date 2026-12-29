# Independent Blind Pro R1 Audit: `gruner-1106.1236-creation-reachability`

- **Auditor:** `audit-3` (independent blind Pro R1 audit, zero access to `notes/` or prior board posts)
- **Target:** `targets/gruner-1106.1236-creation-reachability`
- **Primary Source:** S. Grüner, F. G. Radmacher, W. Thomas, *Connectivity Games over Dynamic Networks*, *GandALF 2011*, *EPTCS* 54:131–145 (2011), `doi:10.4204/EPTCS.54.10`, `arXiv:1106.1236v1`, Section 5 (`Perspectives`), item 1, second question (`dynnets-gandalf2011-final.tex:706–711`).
- **Verdict:** **PASS**
- **Verification Label:** `written proof, internally audited`
- **Blocking Issues:** `0`
- **Non-blocking Cosmetic Nits:** `5` (`N1`–`N5`)

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/gruner-1106.1236-creation-reachability/TARGET.md` | `ba096fc490add8d886a9e1d58563aaf3a689ece13b240eb8d5f33f829488967c` |
| `targets/gruner-1106.1236-creation-reachability/PROOF.md` | `810f6440f350af21add94459b60c7999fd8dedc3242212cb2f056d5c42a26199` |
| `targets/gruner-1106.1236-creation-reachability/verify.py` | `31d8c22a07230ac16d9f45e7efd8ce20ec201eeb2a91dd9ab344125ff8ffafe0` |
| `tools/.arxiv_cache/eprint/1106.1236v1.src` | `1d36e94d53905f1b7b652737889dfcaae9fe2931e6dbf0878f368dbf656beb1a` |

---

## 2. Primary-Source Verbatim Statement & Model Fidelity

Checked directly against unpacked `dynnets-gandalf2011-final.tex` (741 lines) from `tools/.arxiv_cache/eprint/1106.1236v1.src`:

1. **Verbatim open problem (`dynnets-gandalf2011-final.tex:706–711`):**
   > *"One can consider versions of the dynamic reachability and the dynamic safety problem where other subsets of the rules are allowed as considered in this paper. Some of these cases are trivial whereas others seem to be challenging: for instance the question of whether the dynamic safety problem is decidable if only relabeling rules are prohibited, or the question of whether the dynamic reachability problem is decidable if only creation rules are allowed."*
   Matches `TARGET.md` verbatim.
2. **Formal model fidelity (`dynnets-gandalf2011-final.tex:291–361`):**
   - Network $G = (V, E, A, S, (P_a)_{a \in \Sigma})$, weak nodes $A \setminus S$, connectivity of induced subgraph $G[A]$ (`L291–302`).
   - Alternating turn order starting with Destructor; both players may skip (`L306`).
   - Destructor move deletes a single weak node $v \in A \setminus S$ or skips (`L309`).
   - Creation rules $\langle a_1, \dots, a_n \xrightarrow{[\text{s-}]\mathrm{create}(c)} a'_1, \dots, a'_n \rangle$ pick a set $U = \{u_1, \dots, u_n\} \subseteq S$ of $n$ **distinct** strong nodes with $u_i \in P_{a_i}$, add a fresh active node $w$ labeled $c$ connected to every node in $U$ (and add $w \in S$ for `s-create`), and relabel $u_i$ to $a'_i$ (`L328–335`). Deactivated vertices $V_0 \setminus A_0$ can never be reactivated without movement rules (`L322–327`), so ignoring them (`PROOF.md:L15`) is exact.
   - Reachability objective (`L345–357`): starting from disconnected $G_0$, Constructor wins iff a connected network is reached at some step of the play.
3. **Arity-$0$ strong creation scope & `CHARTER.md` L15 completeness:**
   - The paper explicitly motivates strong nodes as *"the prerequisite for performing the restoration and creation of nodes"* (`L176–178`) and *"creation is 'more expensive' than restoration"* (`L185`), writes $\langle a_1, \dots, a_n \xrightarrow{[\text{s-}]\mathrm{create}(c)} a'_1, \dots, a'_n \rangle$ with $U = \{u_1, \dots, u_n\}$ (`L330`), and uses $n \ge 2$ in every figure and proof (`Fig. 2`, `Example 2.1`, `Theorem 3.1`).
   - `TARGET.md` and `PROOF.md` transparently note that $n = 0$ is not syntactically prohibited by `L328–335`, handle $k = 0$ weak creation rules explicitly (`Lemma 1(1)`), and scope the Main Theorem cleanly to positive-arity strong creation ($k \ge 1$) plus arbitrary-arity weak creation ($k \ge 0$), explicitly declaring arity-$0$ strong creation (which creates unboundedly many isolated strong components unrelated to $S_0$), the first question of Perspectives #1 (safety without relabeling), and tight complexity bounds outside scope.
   - Under the paper's intended positive-arity creation semantics, this settles the second open question of Perspectives #1 completely with no `CHARTER.md` L15 partial-progress issue.

---

## 3. Adversarial Step-by-Step Proof Audit (`PROOF.md`)

- **Lemma 1 (Arity-$0$ weak creation & weak-only obstructions):** Verified.
  - `(1)` An arity-$0$ `w-create` adds a fresh weak node $w$ with no incident edges (isolated since $|A| \ge 2$ in any disconnected network); no creation rule ever adds edges incident to weak nodes, so Destructor wins by skipping forever if Constructor ever applies it.
  - `(2)` If $S_0 = \emptyset$ (and $G_0$ disconnected, all remaining rules have $k \ge 1$), no rule applies and Destructor wins by skipping forever. If $K \subseteq W_0$ is a connected component disjoint from $S_0$, Destructor wins by skipping forever (no creation rule ever links $K$ to $S$).
- **Lemma 2 (Reduction to weak-bounded game $\mathcal{G}_{\mathrm{bnd}}$):** Verified.
  - Both $\mathcal{G}$ and $\mathcal{G}_{\mathrm{bnd}}$ are determined reachability games; Destructor never deadlocks in $\mathcal{G}_{\mathrm{bnd}}$ because $|W(G)| = |W_0| + 1 \ge 1$ guarantees $W(G) \neq \emptyset$.
  - ($\Leftarrow$) Destructor's legal moves in $\mathcal{G}_{\mathrm{bnd}}$ are a subset of those in $\mathcal{G}$.
  - ($\Rightarrow$) Simulation invariant $G_{\mathrm{real}} = G_{\mathrm{sim}} - X$ with $X \subseteq W_{\mathrm{new}}(G_{\mathrm{sim}})$ and $|W(G_{\mathrm{real}})| \le |W_0|$ at every Constructor turn holds across Base step, Case 1, Subcase 2a, and Subcase 2b (crucially, in Subcase 2b the fresh node $w \notin X$ is not deleted by $d = \sigma(G'_{\mathrm{sim}})$, so $w \in W_{\mathrm{new}}(G''_{\mathrm{sim}})$ and $X'' = X' \cup \{w\} \subseteq W_{\mathrm{new}}(G''_{\mathrm{sim}})$). Since $S_0 \subseteq S(G_{\mathrm{real}}) = S(G_{\mathrm{sim}})$ is nonempty and every $x \in X$ has at least one neighbor in $S$ (by positive arity $k \ge 1$ of weak creation rules), adding $X$ back to any connected $G_{\mathrm{real}}$ would yield a connected $G_{\mathrm{sim}}$, ruling out connectivity both after Constructor's move ($G'_{\mathrm{real}}$) and after Destructor's move ($G''_{\mathrm{real}}$). (See cosmetic nit `N1`.)
- **Lemma 3 (Finite-control monotonic abstraction $\mathcal{G}_{\mathrm{abs}}$):** Verified.
  - Control state space $Q$ is finite ($2 \cdot B_{m_0} \cdot 2^{|W_0|} \cdot \binom{2^{m_0} - 1 + |W_0| + 1}{|W_0| + 1}$).
  - Connectivity equivalence $G[A]$ connected $\iff H(q)$ connected is exact: contracting each nonempty strong component $\widehat{B}$ ($B \in \pi$) and replacing each $w \in W_{\mathrm{new}}$ (whose strong neighborhood $\{B \in \pi : B \cap T_w \neq \emptyset\}$ is nonempty) by a clique on its incident blocks preserves connectivity, and creation rules never add edges to $W_{\mathrm{orig}}$ or between weak nodes.
  - Enabling condition $\mathbf{M} \ge \mathbf{pre}_{\rho,\beta}$ enforces $k$ distinct strong nodes (pairwise disjoint $\widehat{B}_r \cap P_a$ sets); ordered assignments $\beta : \{1, \dots, k\} \to \mathrm{reps}(\pi)$ capture arbitrary label reassignments across blocks; `s-create` merges $\{B_r : r \in I_\beta\}$ into block representative $r^* = \min(I_\beta) = \min(\bigcup_{r \in I_\beta} B_r)$ and updates $\mathbf{M}'$ accurately. (See cosmetic nit `N2`.)
- **Lemma 4 (Effectivity, termination, soundness, completeness):** Verified.
  - Upward-closedness and finite-basis effectivity hold for union, finite nonempty Destructor intersection (coordinatewise $\max$ over finite Cartesian product), and Constructor pullback $\mathrm{Pre}_C$: `skip` ($\mathbf{M} \ge \mathbf{u}$), `w-create` ($\mathbf{M} \ge \mathbf{pre} + \max(0, \mathbf{u} - \mathbf{post})$), and `s-create` (exact weak-composition distribution of $\mathbf{v}[r^*, a] = \max(0, \mathbf{u}[r^*, a] - \mathbf{add}[r^*, a])$ across $r \in I_\beta$, independent across $a \in \Sigma$, proved via $t_i = \min(z_i, V - \sum_{j<i} t_j)$).
  - Termination ($U_{N+1} = U_N = U_\omega$) follows cleanly from monotonicity, finiteness of $Q$, Pigeonhole Principle, and Dickson's Lemma on $\mathbb{N}^{D(q)}$.
  - Soundness (induction on ply count $t$) and completeness (Destructor staying outside $U_\omega = U_N$ using finiteness of $\mathrm{Succ}_D(q)$) are airtight.

---

## 4. Executable Verification & Independent Clean-Room Stress Testing

1. **Verbatim run:**
   ```
   .venv/bin/python -B -W error -u targets/gruner-1106.1236-creation-reachability/verify.py
   ```
   - Exit code `0`, empty stderr, `ALL_CHECKS_PASSED` (20 test instances `T1`–`T14B`).
2. **External AST audit of `verify.py`:**
   - Imports: stdlib-only (`ast`, `collections.{Counter}`, `itertools`, `os`).
   - `0` float literals, `0` `/` (`ast.Div`), `43` assertions.
3. **Independent clean-room verification:**
   - Re-implemented the backward-attractor solver from scratch directly from `PROOF.md` (additionally canonicalizing $T_w \in W_{\mathrm{new}}$ on every `s-create` merge to independently verify Nit `N2`).
   - **Adversarial witness `ADV1`** ($m_0 = 4$, labels `[0, 0, 1, 2]`, $w_0 = w_1 = (C_0, C_1, C_2)$, rules $\langle 0, 1 \xrightarrow{\mathrm{w-create}(0)} 3, 1 \rangle$ and $\langle 3, 2 \xrightarrow{\mathrm{w-create}(0)} 3, 2 \rangle$): confirmed that a naive Destructor forced to delete $w_{\mathrm{new}}$ loses on Turn 4, whereas optimal Destructor deletes $w_{\mathrm{orig}}$ while keeping $w_{\mathrm{new}}$ alive and wins (`verify=False`, `clean=False`, concrete horizon-6 `False`).
   - **Adversarial post-merge `w_new` check `ADV2`:** verified `is_connected_abs` and full solver agreement when an uncanonicalized `w_new` block set $T_w = \{1, 2\}$ persists through an `s-create` merge of $\{0\}$ and $\{1\}$ into $\{0, 1\}$.
   - **Randomized differential fuzzing (150 random games):** varied $|\Sigma| \in \{2, 3\}$, $|S_0| \in \{2, 3, 4\}$ ($m_0 \le 3$), $|W_0| \in \{0, 1, 2\}$, random `s-s`/`w-s`/`w-w` edges, and 1–3 random `s-create`/`w-create` rules (including arity-$0$ `w-create`). Achieved **150/150 exact agreement** (`yes=66`, `no=84`) between `verify.py` and the independent canonicalized-$T_w$ solver, plus **139/139 concrete-game horizon cross-checks** with `0` soundness or completeness violations.

---

## 5. Non-Blocking Cosmetic Nits

- **N1 (`PROOF.md:L50–60`, Lemma 2):** The proof explicitly gives the adding-$X$-back argument showing $G'_{\mathrm{real}}$ is disconnected after Constructor's move, and leaves its identical application to $G''_{\mathrm{real}}$ after Destructor's move implicit in the summary sentence *"no connected network is ever reached"*. Because $G''_{\mathrm{real}} = G''_{\mathrm{sim}} - X''$ with $X'' \subseteq W_{\mathrm{new}}(G''_{\mathrm{sim}})$ holds in every branch (Case 1, Subcase 2a, Subcase 2b) and $S_0 \neq \emptyset$, $G''_{\mathrm{real}}$ is disconnected by the exact same one-line argument.
- **N2 (`PROOF.md:L78, L94, L99`, Lemma 3):** Since `s-create` transitions in $\mathcal{G}_{\mathrm{abs}}$ leave $W_{\mathrm{new}}$ unchanged (retaining creation-time block-representative sets $T_w$), $\alpha$ is formally a strong bisimulation from the creation-time-tagged game (equivalently play prefixes) $\widetilde{\mathcal{G}}_{\mathrm{bnd}}$ to $\mathcal{G}_{\mathrm{abs}}$, rather than a function of the untagged static network $G$ alone (alternatively, re-canonicalizing each $T \in W_{\mathrm{new}}$ to $\{\min(B_{\pi'}(r)) : r \in T\}$ on merges makes $\alpha$ depend purely on $G$). The winner equivalence holds verbatim either way.
- **N3 (`verify.py:L164–170`):** `if len(s_labels) > 0 and is_connected_abs(...)` causes `solve_creation_reachability` to return `False` on an already-connected input with $S_0 = \emptyset$ and connected $W_0$ (e.g., `s_labels=[], num_w=2, w_w_edges=[(0,1)]`). Does not affect any valid reachability instance, since dynamic reachability starts from a disconnected initial network (`dynnets-gandalf2011-final.tex:L346`).
- **N4 (`verify.py:L10–12, L167, L368`):** Minor comment discrepancies: the docstring mentions a test where Destructor must delete an original weak node rather than `w_new` (while `T6`/`T7`/`T12` do not actually force that choice — verified independently via `ADV1`), L167 cites `# Lemma 0` instead of `Lemma 1`, and L368 mentions compacting deleted weak nodes without re-indexing.
- **N5 (`TARGET.md`):** No SHA-256 checksum table is recorded in `TARGET.md` (hashes are logged in Section 1 above).
