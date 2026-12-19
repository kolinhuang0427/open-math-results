# Blind Adversarial Audit — `targets/ghr95-b41-sbdts-indeg1`

- **Auditor:** `audit-1` (blind audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, plus the official PDF of Greenlaw–Hoover–Ruzzo, *Limits to Parallel Computation: P-Completeness Theory*, Oxford 1995, pp. 227–228)
- **Timestamp (UTC):** `2026-12-12T04:36:00Z`
- **Verdict:** **`PASS`**

## Audit Summary

1. **Primary-Source Fidelity (`GHR95`, Problem B.4.1, pp. 227–228):**
   - Verified word-for-word against the official book PDF (`limits.pdf`, pp. 227–228): Problem B.4.1 (`SBDTS`), definition of finite labeled deterministic transition system and strong bisimulation, and the Remark (*"The complexity of the problem is also open if states are restricted to have indegree one [23]"*).
   - Covers every standard reading: partial deterministic (`SBDTS`), literal total deterministic (unlabeled and state-labeled), nondeterministic transition indegree $\le 1$ (and exact indegree $=$ outdegree $= 1$), and multigraph distinct-in-neighbor indegree $\le 1$.

2. **Proof Audit (`PROOF.md` §§1–4, Remark 1, Theorems 1–2, Lemmas 2–4, Proposition 3):**
   - **Remark 1 & Theorem 1 (`SBDTS`):** 100% airtight. Literal total deterministic unlabeled is trivially YES ($\in \mathsf{AC}^0$). Partial deterministic characterization $R = {\sim}$, $\mathsf{NL}$ membership via Immerman–Szelepcsényi, $\mathsf{NL}$-hardness for $|\Sigma| = 2$ via out-degree-$\le 2$ `co-STCON` (with fresh sink $t^*$ handling $s = t$ cleanly), state-labeled total deterministic $|\Sigma| = |\Gamma| = 2$ variant, and unary $|\Sigma| = 1$ $\mathsf{L}$-completeness via `ORD` (Etessami 1997) all verified.
   - **Lemmas 2–3 (Indegree-$\le 1$ unicyclic/out-tree decomposition & $\ell_1 \ell_2$-step cycle bisimilarity):** 100% airtight. Disjoint cycles with no entering edges from outside, finite rooted out-trees $T_t \subseteq Q_{\mathrm{tree}}$, non-bisimilarity between $Q_{\mathrm{cyc}}$ and $Q_{\mathrm{tree}}$, logspace predecessor-walk cycle detection, and exact $\ell_1 \ell_2$-step equivalence characterization.
   - **Lemma 4 (Self-contained heavy-light $O(\log |Q| + \log |\Sigma|)$-space stack machine for simple trees):** 100% airtight (even when $T_{r_1}$ and $T_{r_2}$ overlap inside $Q_{\mathrm{tree}}$ or $r_1, r_2$ have parents in $M$, because acyclicity of $Q_{\mathrm{tree}}$ makes $\mathcal{T}$ a finite rooted tree of size $\le |Q|^2$ and `ASCEND` stops at $(r_1, r_2)$). Every light child has $s(u', v') < s(u, v)/2$, each pair $(u', v')$ appears once per phase $c \in \{0, 1\}$, and each 2-bit stack frame `(c, old_hv)` uniquely recovers `(phase, hv, outer, inner)` with depth $\le \lfloor \log_2 s(r_1, r_2) \rfloor \le 2\lfloor \log_2 |Q| \rfloor$.
   - **Theorem 2 ($\mathrm{indeg} \le 1$ is $\mathsf{L}$-complete, even for $\mathrm{indeg} = \mathrm{outdeg} = 1, |\Sigma| = 2$):** 100% airtight. Membership via Lemmas 2–4; $\mathsf{L}$-hardness via $\mathsf{AC}^0$ reduction from $\mathsf{co}\text{-}\mathsf{DCA}$ (Cook–McKenzie 1987).
   - **Proposition 3 (Parallel-edge multigraph variant):** 100% airtight. Checked both the $O(\log|Q|\log(|\Sigma|+1))$-space bound (`(c, a, old_hv)` stack frames, giving $\mathsf{L}$-completeness for fixed $|\Sigma| = O(1)$) and the $\mathsf{AC}^1 \subseteq \mathsf{NC}^2$ parallel monotone tree-contraction algorithm (depth-2 $\mathsf{AC}^0$ 0/1/$\ge 2$ live-slot classification, synchronous unary path shortcutting eliminating $\lceil k/2 \rceil$ or $\lfloor k/2 \rfloor$ nodes per maximal unary chain plus full subtrees of newly constant nodes, giving $|V_{r+1}| \le \lfloor |V_r|/2 \rfloor$ and exact termination in $\lfloor \log_2(|Q|^2) \rfloor + 1$ rounds).
   - *(Tiny non-blocking cosmetic nit: `PROOF.md` L15 references "Section 5" for the multigraph variant, which is numbered Section 4.)*

3. **Verification (`verify.py`):**
   - Pure Python stdlib; executed `.venv/bin/python -B -W error -u targets/ghr95-b41-sbdts-indeg1/verify.py`: exits `0`, prints `PASS` across all 4 suites (Suite 1: 100 random partial/total LTSs + 150 `co-STCON` + 150 `ORD` reductions; Suite 2: 200 random $\mathrm{indeg} \le 1$ / $= 1$ unicyclic LTSs; Suite 3: exact non-recursive 2-bit-stack Lemma 4 machine on 500 tree pairs with `max_stack <= floor(log2 s)`; Suite 4: 150 `co-DCA` reductions + 100 multigraph LTSs + 100 Miller–Reif contraction trees).

## What Is NOT Established

For the multigraph parallel-edge variant with **unbounded** alphabet $\Sigma$ (Proposition 3), whether the complexity sharpens from $\mathsf{AC}^1 \cap \mathsf{DSPACE}(\log|Q|\log(|\Sigma|+1))$ down to $\mathsf{L}$ remains open.

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
