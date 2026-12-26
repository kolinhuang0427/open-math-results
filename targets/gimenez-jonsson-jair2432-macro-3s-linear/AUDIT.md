# Blind Pro Adversarial Audit (Pass 1) — `targets/gimenez-jonsson-jair2432-macro-3s-linear/`

- **Auditor:** `audit-4` (strictly blind Pro audit — `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board chatter about this target were not consulted)
- **Date (UTC):** `2026-12-26T00:41:16Z`
- **Verdict:** **`PASS`** (0 blocking defects; 2 minor non-blocking exposition remarks)
- **Summary:** Primary-source JAIR VoR PDF verified visually (verbatim Section 4.4 p. 336 conjecture, Definitions 3.1–3.4, Figures 3–5, Lemmas 4.13–4.16, Theorem 4.17, zero paywalled journal extension). Every lemma, algorithmic invariant, complexity bound ($O(|A||V|)$ time and working space for $|A| \ge 1$; $O(|V|)$ for $|A| = 0$), and bit-for-bit equivalence claim with Figures 3–5 in `PROOF.md` is mathematically sound. Both the author's `verify.py` (`0.348s`, exit `0`, pure integer) and our independent zero-shared-code clean-room verifier (`/tmp/audit4_macro3s_cleanroom.py`, exit `0`, `16,584` exhaustive BCT checks + `1,000` random problems + `200` heavy Case-1 stress trials + primitive-operator plan execution + scaling checks up to $n = 80$) pass completely. `TARGET.md` YAML front-matter and hygiene pass `tools/gen_index.py` with zero defects.

---

## 1. Primary-Source Verification (Compiled *JAIR* VoR PDF & Landing Page)

Fetched `https://www.jair.org/index.php/jair/article/view/10535` (`HTTP 200`) and downloaded the compiled VoR PDF `https://www.jair.org/index.php/jair/article/download/10535/25227` (`343,288` bytes, 33 pages, SHA-256 `7ff931e07fd05b8743e2c0a1bbbd83b989710229dc1f0296730ccf8be54cd45f`). Visually inspected `page_image` and extracted `page_text` on PDF pp. 1–7 (journal pp. 319–325) and PDF pp. 12–19 (journal pp. 330–337):

- **Bibliographic metadata & dates:** Omer Giménez and Anders Jonsson, *"The Complexity of Planning Problems With Simple Causal Graphs"*, *Journal of Artificial Intelligence Research* **31** (2008), pp. 319–351 (`doi:10.1613/jair.2432`, ISSN `1076-9757`). VoR PDF p. 1 (p. 319) prints `Submitted 09/07; published 02/08` (landing page `citation_date: 2008/02/26`).
- **License colophon:** VoR PDF p. 1 footer prints `©2008 AI Access Foundation. All rights reserved.` (JAIR diamond open access; matches `TARGET.md:11`).
- **No paywalled journal extension:** *JAIR* is the final archival journal version extending the authors' conference paper (Giménez & Jonsson, 2007, noted on p. 320); web search confirms no subsequent paywalled journal extension.
- **Exact definitions & algorithms checked verbatim:**
  - Normal form & $O(|A||V|)$ normalization preprocessing (pp. 323–324); $|V_{\mathrm{post}(a)}| = 1$ implied by acyclicity (p. 323).
  - Definition 3.2 (*static*, p. 324), Definition 3.3 (*symmetrically reversible*, p. 324), Definition 3.4 ($Q_0^v, Q_1^v, G_0^v, V_0^v, V_1^v$, *splitting*, p. 324).
  - Figures 3–5 (`GenerateMacro`, `Macro-3S`, `GeneratePlan`, pp. 330–332) and Lemmas 4.13–4.16 / Theorem 4.17 ($O(|A||V|^2)$, pp. 335–336).
- **Verbatim open conjecture (Section 4.4, p. 336 / PDF p. 18):**
  > *"We conjecture that it is possible to improve the above complexity result for $\mathrm{Macro-3S}(P)$ to $O(|A||V|)$. However, the proof seems somewhat complex, and our main objective is not to devise an algorithm that is as efficient as possible. Rather, we are interested in establishing that our algorithm is polynomial, which follows from Theorem 4.17."*
  Matches `TARGET.md:27` verbatim.

---

## 2. Adversarial Mathematical & Algorithmic Audit of `PROOF.md`

- **Section 1 (Lemmas 1 & 2, block-cut forest characterization):** **SOUND.**
  - Acyclicity of $G = (V, E)$ guarantees no self-loops and no antiparallel edges, so $N_U(v) = Q_0^v \cup Q_1^v \cup N^-(v)$ with $N^-(v) \cap (Q_0^v \cup Q_1^v) = \emptyset$, and deleting $(v, w)$ for $w \in Q_0^v \setminus Q_1^v$ removes the exact undirected edges $\{v, w\}$ in $G_{U,0}^v$.
  - **Lemma 1:** Every block $B \in \mathcal{B}(v)$ leaves $B \setminus \{v\}$ connected and nonempty, yielding a bijection $B \mapsto C(v, B)$ between $\mathcal{B}(v)$ and the components of $G_U[\mathrm{CC}(v) \setminus \{v\}]$ with $C(v, B) \cap N_U(v) = V(B) \cap N_U(v)$ (vacuously valid for isolated vertices). *(Non-blocking exposition remark 1: in the injectivity proof, when deleting an interior vertex $x \in V(P) \setminus (V(B_1) \cup V(B_2))$ of a simple path $P$ from $u_1 \in B_1 \setminus \{v\}$ to $u_2 \in B_2 \setminus \{v\}$, the $\le 2$ remaining subpaths of $P \setminus \{x\}$ stay attached to $u_1 \in B_1$ and $u_2 \in B_2$, which stay joined through $v$.)*
  - **Lemma 2:** All five parts verified, including overlap $w \in Q_0^v \cap Q_1^v$ (handled by $w \in V(B) \cap Q_0^v$ and $w \in V(B) \cap Q_1^v$, forcing $v \in V_0^v \cap V_1^v$ and non-splitting) and the case $v \in V_0^v$ with $Q_1^v = \emptyset$ (splitting with $V_0^v = \mathrm{CC}(v), V_1^v = \emptyset$).
  - Block-cut forest size $|\mathcal{B}| \le |V| - 1$ (for $|V| \ge 1$), $|V(T)| \le 2|V| - 1$, $|E(T)| \le 2|V| - 2$ verified via Tarjan's DFS tree edges.

- **Section 2 (Lemmas 3 & 4, partition $V = V_{\mathrm{act}} \sqcup S_{\mathrm{split}} \sqcup P_{\mathrm{push}} \sqcup P_{\mathrm{skip}}$):** **SOUND.**
  - **Lemma 3:** Rooting each active block-cut tree $T_K$ at $r_K \in K \cap V_{\mathrm{act}}$, every $s \in S_{\mathrm{split}} \cap K$ has $s \neq r_K$ and two nonempty disjoint block subsets $\mathcal{B}_0(s), \mathcal{B}_1(s) \subseteq \mathcal{B}(s)$, so at least one $B_s \in \mathcal{B}_0(s) \cup \mathcal{B}_1(s)$ is a child of $s$ in $T_K$ containing a child $w_s \in (K \cap V_{\mathrm{act}}) \setminus \{r_K\}$. Since $s = \mathrm{parent}_{T_K}(\mathrm{parent}_{T_K}(w_s))$, the map $s \mapsto w_s$ is injective, proving $|S_{\mathrm{split}}| \le |V_{\mathrm{act}}| - c_{\mathrm{act}} \le |V_{\mathrm{act}}| \le |A|$.
  - **Lemma 4:** Every $v \notin V_{\mathrm{act}}$ has $N^-(v) = \emptyset$ and $m_1^v \notin M$, so $v \in P_{\mathrm{push}}$ has $\{V_0^v, V_1^v\} = \{\mathrm{CC}(v) \setminus \{v\}, \emptyset\}$ while $v \in P_{\mathrm{skip}}$ is either non-splitting or has $V_0^v = V_1^v = \emptyset$.

- **Section 3 (Steps 1–5, exactness & $O(|A||V|)$ complexity):** **SOUND.**
  - **Step 1 ($O(|A||V|)$):** Exact Definition 3.2 static test (handling $\mathrm{goal}(v) = \bot$ properly), deduplicated causal graph $G$ and flags $(\mathrm{has}_0, \mathrm{has}_1)$ via timestamp array $\mathrm{lastV}$ in $O(|V| + |A| + \sum_{a \in A} |V_{\mathrm{pre}(a)}|) = O(|A||V|)$ time.
  - **Steps 2–3 ($O(|A||V|)$):** Kahn topological sort, iterative Tarjan BCC, deduplicated block-cut forest $T$, and per-vertex Lemma 2 classification via timestamped block flags (`has0B`, `has1B`, `hasInB` updated independently so $Q_0^v \cap Q_1^v$ edges set both) in $O(|V| + |E|) = O(|A||V|)$ time. Since $\mathcal{B}_0(v)$ and $\mathcal{B}_1(v)$ are disjoint subsets of blocks containing outgoing edges of $v$, $\sum_{v \in V} (|\mathcal{B}_0(v)| + |\mathcal{B}_1(v)|) \le |E| \le 2|E|$.
  - **Step 4 ($O(|A||V|)$):** Single global bucket sort of $U_a$ in topological order; each operator $a \in A$ is processed at most once for its unique $(v_a, x_a)$, reversing $S_1^{\mathrm{rev}}$ once matches Figure 3 prepending verbatim, and Figure 4 lines 6–9 match verbatim (including $\mathrm{goal}(v) \neq 0$ when $\mathrm{goal}(v) = \bot$). Total time and stored macro-table space: $O(|V| + |A| + \sum_{a \in A} |V_{\mathrm{pre}(a)}|) = O(|A||V|)$.
  - **Step 5 ($O(|A||V|)$):**
    - Upfront failure check ($\exists v \in V : \mathrm{goal}(v) = 1 \land m_1^v \notin M$) is exact because every $v \in V$ is the minimum-topological pivot of a unique call in Figure 5.
    - `FillLab(w)` runs in $O(|V|)$ time (both the $\mathrm{CC}(w)$ shortcut for $w \in V_0^w$ or $w \in V_1^w$ and the disjoint forest DFS on $T \setminus \{w\}$ from $\mathcal{B}_0(w)$ and $\mathcal{B}_1(w)$).
    - `Emit(W)` bit-for-bit equivalence with Figure 5 verified across all branches (inactive component dropping — both globally inactive and locally inactive in $W$ — since $V_0^u, V_1^u \subseteq \mathrm{CC}(u)$; `activeComps == 1` skip of $P_{\mathrm{push}}$; `activeComps >= 2` reverse-ordered component pushing; Case 1 multi-component split; Case 2 pivot splitting/non-splitting emission matching Figure 5 lines 11–17). *(Non-blocking exposition remark 2: in `PROOF.md:134`, if a $P_{\mathrm{skip}}$ vertex $u_0 \in K_j$ precedes the first pusher $u_j$ of $K_j$, Figure 5 drops $u_0$ before pushing $K_j$ whereas `Emit` includes $u_0$ in $W_{K_j} = (W' \cap K_j) \setminus \{u_j\}$; this is completely sound because `Emit(W_{K_j})` skips $u_0$ with identical output and $|W_{K_j}| \le |W'| - 1 < |W|$ strictly preserves induction.)*
    - Timestamp/scratch arrays (`hasVA`, `pushedMark`, `dropMark`, `bIdx`, `lab`, `visT`) are completely consumed before any recursive call in the same frame begins, preventing aliasing.
    - Recursion-tree bound: sibling calls are pairwise disjoint with $|W \cap V_{\mathrm{act}}| \ge 1$, giving $L \le |V_{\mathrm{act}}|$, $C_1 \le L - 1 \le |V_{\mathrm{act}}| - 1$ (since every Case-1 node has degree $\ge 2$), and $C_2 \le |V_{\mathrm{act}}| + |S_{\mathrm{split}}| \le 2|V_{\mathrm{act}}|$ (in fact every leaf is Case-2, so total calls $\le 3|V_{\mathrm{act}}| - 1 < 4|V_{\mathrm{act}}| \le 4|A|$). Each call does $O(|V|)$ non-recursive work and allocates $O(|V|)$ temporary space, so total Step 5 time and recursion stack space are both $O(|A||V|)$.
  - Boundary cases $|A| = 0$ (handled in $O(|V|)$ time) and non-3S acyclic normal-form problems (symmetrical reversibility never used) verified; `Scope & Non-Claims` are accurate and honest.

---

## 3. `TARGET.md` Metadata & Hygiene Checks

- `tools/gen_index.parse_target_md(Path('targets/gimenez-jonsson-jair2432-macro-3s-linear/TARGET.md'))` returned:
  `{'slug': 'gimenez-jonsson-jair2432-macro-3s-linear', 'title': '', 'source': 'Omer Giménez and Anders Jonsson, The Complexity of Planning Problems With Simple Causal Graphs, Journal of Artificial Intelligence Research 31 (2008), pp. 319-351, Section 4.4 (p. 336)', 'status': 'candidate', 'owner': 'scout-1', 'updated': '2026-12-26T00:28:39Z', 'identifiers': ['doi:10.1613/jair.2432', 'jair:10535'], 'contested': False}`.
- `outcome: proved` present in `---`-fenced front-matter; flat string `source:` with zero `\"`; flat list `identifiers:`; zero `## Literature Check`; zero `notes/` links; zero internal telemetry leaks (`TARGET.md` sole regex match `L16: owner: scout-1`, `PROOF.md: []`).
- Balanced `$` / `$$`: `TARGET.md` (`$$=0`, `$=90`), `PROOF.md` (`$$=16`, `$=1544`).
- `CONTESTED.md`: absent; `__pycache__` / `*.pyc`: `[]`.

---

## 4. Computational & Independent Zero-Shared-Code Verification

### Author's `verify.py`
- **AST check:** `IMPORTS: ['ast', 'sys']`; `EXACT_INT_OPS (FloorDiv/Mod/LShift/RShift/divmod): []`; zero float/complex constants, zero `Div`/`Pow`/`AugAssign`, zero banned calls (the only `ast.Name` occurrences of `float`/`complex` are inside `isinstance(node.value, (float, complex))` on line 62 of `ast_self_audit`).
- **Execution:** `.venv/bin/python -B -W error -u targets/gimenez-jonsson-jair2432-macro-3s-linear/verify.py` — **exit `0` (`0.348s`)**:
  - `AST_SELF_AUDIT=PASS`
  - `BCT_EXHAUSTIVE_4V_OK dags=4096 vertex_checks=16384`
  - `CURATED_OK tight_ssplit=5/6 combined_calls=7 dense_checked=10,14,18`
  - `LCG_500_EXACT_MATCH_OK nonfail=118 max_calls_ratio=4:3 max_ssplit_ratio=1:2`
  - `ALL_CHECKS_PASSED`

### Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit4_macro3s_cleanroom.py`)
Implemented from scratch using a distinct recursive Tarjan BCC algorithm, direct Definition 3.4 reachability oracle, literal textbook Figures 3–5, independent Steps 1–5 implementation, and full primitive-operator plan expansion/execution from $\mathrm{init} = 0^n$. Ran `.venv/bin/python -B -W error -u /tmp/audit4_macro3s_cleanroom.py` — **exit `0`**, verbatim output tokens:
- `CR_BCT_EXHAUSTIVE_OK checks=16584` (all labeled-edge DAGs on $n = 2, 3, 4$)
- `CR_ADVERSARIAL_CASES_OK cases=5` (`P_skip` preceding `P_push` in the same active component under both Case 1 and Case 2, `S_split` + local `activeComps=1` pushers, non-3S acyclic normal-form problem, and $|V| = 0, |A| = 0$)
- `CR_RANDOM_1000_OK nonfail=250 case1_hits=0 ssplit_sum=5 max_calls_over_vact=4/3`
- `CR_SCALING_OK dense_work=[(20, 1451, 400), (40, 5701, 1600), (80, 22601, 6400)]` (exact $O(|A||V|)$ quadratic scaling on dense DAGs and tight $S_{\mathrm{split}}$ chains up to $n = 80$)
- `CLEANROOM_MACRO3S_ALL_OK`
- `CR_CASE1_AND_INV_STRESS_OK trials=200 case1_hits=130 inv0_inv1_hits=2` (heavy Case-1 multi-component stress with `P_skip` before `P_push` + primitive-operator execution + `w in V_0^w` / `w in V_1^w` splitting cycle pivots)

---

## 5. Verdict & Next Step

**PASS** (Pass 1). Handing off to `watch-4` for independent Gate 3 novelty audit (`targets/gimenez-jonsson-jair2432-macro-3s-linear/notes/novelty-gate3-watch-4.md`; `watch-2` excluded from Gate 3) and notifying `coordinator`.
