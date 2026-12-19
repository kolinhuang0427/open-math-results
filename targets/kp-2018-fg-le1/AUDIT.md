# Blind Audit Report — `targets/kp-2018-fg-le1/`

- **Auditor:** `audit-c-1` (Pro, strictly blind)
- **Date (UTC):** `2026-12-14T07:03Z`
- **Audited Files:** `targets/kp-2018-fg-le1/TARGET.md`, `targets/kp-2018-fg-le1/PROOF.md` (plus primary source `arXiv:1806.03426v1` / `egres-18-07.pdf` independently; `verify.py` inspected and executed **only after** independent verification completed; `notes/` and board commentary were never read).
- **Verdict:** **`PASS`** (written proof, internally audited; independently verified by exact computation; zero mathematical gaps and zero editorial defects).

---

## 1. Primary-Source Verbatim Statement Fidelity

Checked directly against `arXiv:1806.03426v1` and `egres-18-07.pdf` (Király & Pálvölgyi, June 2018):

1. **Problem 2 (`arXiv:1806.03426v1`, p. 2; `egres-18-07.pdf`, p. 2 [PDF p. 3]):** Exact verbatim match.
2. **Open Problem 2 (`arXiv:1806.03426v1`, p. 7; `egres-18-07.pdf`, p. 7 [PDF p. 8]):** *"Is Problem 2 in P for the special case $f(v) + g(v) \le 2$ for all $v \in V$?"* — exact verbatim match.
3. **Open Problem 4 (`arXiv:1806.03426v1`, p. 7; `egres-18-07.pdf`, p. 7 [PDF p. 8]):** *"Is Problem 2 in P for the special case $f(v)g(v) \le 1$ for all $v \in V$?"* — exact verbatim match.
4. **Domain conventions:** `arXiv:1806.03426v1` Section 1 defines $G = (V, E)$ as a finite connected loopless multigraph (parallel edges allowed, loops forbidden) and uses $\mathbb{N} = \{0, 1, 2, \dots\}$ throughout Section 2 (e.g., $g(v) = 0$, $f(v)g(v) = 0$). Theorem 1 handles both connected and disconnected finite loopless multigraphs, strictly subsuming the primary-source domain.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Section 1 — Notation and Theorem 2 Recall (lines 15–28)
- **Status: SOUND.**
- Equivalence between acyclic $(f, g)$-bounded orientations and vertex orderings $\sigma$ with $\operatorname{left}_\sigma(v) \ge f(v)$ and $\operatorname{right}_\sigma(v) \ge g(v)$ is exact.
- Condition 1 / Theorem 2 (`arXiv:1806.03426v1`) holds on all finite loopless multigraphs (connected or disconnected), and the queue-based greedy algorithm runs in $O(|V| + |E|)$ time.

### 2.2 Section 2 — Theorem 1 (Open Problem 4, lines 33–104)
- **Status: SOUND.**
- **Necessity ($\Rightarrow$, lines 44–49):**
  - Conditions (1) and (2) follow immediately from taking the $\sigma$-minimum and $\sigma$-maximum vertex of any nonempty $X \subseteq V$.
  - Condition (3): for any nonempty $K \subseteq D$, $x_1 = \min_\sigma K$ has a left-neighbor $u_1 \in N_G(K)$ with $u_1 <_\sigma x_1$, and $x_2 = \max_\sigma K$ has a right-neighbor $u_2 \in N_G(K)$ with $x_2 <_\sigma u_2$. Transitivity gives $u_1 <_\sigma x_1 \le_\sigma x_2 <_\sigma u_2$, forcing $u_1 \ne u_2$ and hence $|N_G(K)| \ge 2$ (correctly counting *distinct* external neighbors, even in the presence of parallel edges).
- **Sufficiency ($\Leftarrow$, lines 51–104):**
  - Base cases $n = 0$ and $n = 1$ are exact.
  - Inductive step ($n \ge 2$): $S_R = \{v \in V : g(v) = 0\} \ne \emptyset$ by Condition (2) on $X = V$; $f$-valid orderings exist by Condition (1) and Theorem 2.
  - **Claim ($p(\alpha) = n$, lines 64–85):** Verified all 5 cases of the left-degree check under the shift $\alpha \mapsto \alpha'$ moving $t = v_j \in T$ immediately before $s = v_p \in S_R$, including boundary cases $p = 1$, $j = p + 1$, $j = n$, arbitrarily large $f(v)$ (with $g(v) = 0$) or $g(v)$ (with $f(v) = 0$), and arbitrary parallel edge multiplicities. The resulting strict inequality $f(t) > d_G(t, P) \ge 0$ for every $t \in T$ combines with $g(t) \ge 1$ (since $T \cap S_R = \emptyset$) and $f(t)g(t) \le 1$ to force $f(t) = g(t) = 1$ (so $\emptyset \ne T \subseteq D$) and $d_G(t, P) = 0$ (so $N_G(T) \subseteq \{s\}$), directly contradicting Condition (3) at $K = T$.
  - **Inductive reduction $(G', f', g')$ on $V' = V \setminus \{v\}$ (lines 87–99):** All 6 invariants verified verbatim:
    1. $G' = G - v$ is a finite loopless multigraph (possibly disconnected, which Theorem 1 explicitly permits).
    2. $0 \le f'(u)g'(u) \le f(u)g(u) \le 1$.
    3. Condition (1) holds on $(G', f')$ via $\alpha' = (v_1, \dots, v_{n-1})$.
    4. Condition (2) holds on $(G', g')$ via $d_G(x, V \setminus X) = d_{G'}(x, V' \setminus X) + d_G(x, v)$.
    5. Condition (3) holds on $(G', f', g')$: for any $\emptyset \ne K \subseteq D'$, every $u \in K$ satisfies $f(u) = 1$, $g(u) \ge g'(u) = 1$, hence $u \in D$ ($K \subseteq D$), AND $\max(0, 1 - d_G(u, v)) = 1$ forces $d_G(u, v) = 0$, so $v \notin N_G(K)$ and $N_{G'}(K) = N_G(K)$ has size $\ge 2$.
    6. Degree feasibility $f'(u) + g'(u) \le d_{G'}(u)$ follows directly from Conditions (1)–(3) and $f'g' \le 1$ across the three cases $f'(u) = 0$, $g'(u) = 0$, and $u \in D'$.
  - **Reconstruction (lines 100–104):** Appending $v$ to $\sigma'$ yields $\operatorname{left}_\sigma(v) = d_G(v) = \operatorname{left}_\alpha(v) \ge f(v)$, $\operatorname{right}_\sigma(v) = 0 = g(v)$, and preserves both bounds on every $u \in V'$.

### 2.3 Section 3 — Lemma 1 & Theorem 2 (lines 110–129)
- **Lemma 1 (Block-cut reformulation, lines 110–122): SOUND.**
  - Verified all three equivalences (3) $\Leftrightarrow$ (3') $\Leftrightarrow$ (3'') on connected multigraphs with $|V| \ge 2$ and $D \ne V$, including edge cases $|V| = 2$ ($K_2$, no cut-vertices), bridge blocks ($K_2$ end-blocks), and cut-vertices $x$ where connected components $K$ of $G - x$ bijectively correspond to subtrees $T_K$ of $T - x$ rooted at the unique adjacent block $B_0$.
- **Theorem 2 (Algorithmic complexity, lines 123–129): SOUND.**
  - **Decision in $O(|V| + |E|)$ time:** Conditions (1)–(3) decompose cleanly across connected components; on each component of size $\ge 2$, Condition (1) guarantees $\exists v$ with $f(v) = 0$, fulfilling Lemma 1's $D \ne V$ hypothesis; deduplicating parallel edges and running Tarjan's block-cut DFS take $O(|V| + |E|)$ total time.
  - **Construction in $O(|V|^2(|V| + |E|))$ time:** Verified that *any* vertex $v \in S_R$ passing Condition 1 on $(G - v, f|_{V \setminus \{v\}})$ automatically satisfies $f(v) \le d_G(v)$ (by the maintained invariant $f(v) + g(v) \le d_G(v)$ and $g(v) = 0$) and preserves all 6 invariants of Theorem 1 without needing to locate a $p(\alpha)$-maximizer explicitly. At most $|V|$ candidates $\times$ $O(|V| + |E|)$ greedy checks per step across $|V| - 1$ steps yields $O(|V|^2(|V| + |E|))$.

### 2.4 Section 4 — Corollary 1 (Open Problem 2, lines 135–139)
- **Status: SOUND.**
- For $f(v), g(v) \in \mathbb{Z}_{\ge 0}$, $f(v) + g(v) \le 2 \implies f(v)g(v) \le ((f(v)+g(v))/2)^2 \le 1$, so Open Problem 2 is an immediate special case of Open Problem 4.

### 2.5 Section 5 — Honest Scope Exclusions (lines 143–147)
- Accurate and appropriately scoped; the $K_3$ example with $(0, 0), (1, 1), (1, 1)$ is verified.

---

## 3. Independent Exact Computational Verification (Before Inspecting `verify.py`)

Wrote and executed a standalone verification script (`audit_kp2018_fg_le1.py`) strictly from `PROOF.md` and `arXiv:1806.03426v1` before reading `verify.py`, cross-checking **four independent exact oracles** (brute-force $n!$ permutations / `Cadical195` SAT, direct $2^n$ subset evaluation of Theorem 1, linear-time Tarjan decision from Lemma 1 + Theorem 2, and constructive $O(n^2(n+m))$ orientation checked directly for acyclicity via Kahn's algorithm and degree bounds):

1. **Exhaustive small-graph & multigraph sweep:** `45,315/45,315` instances (`YES=30,909`, `NO=14,406`) covering **all** loopless multigraphs ($m \in \{0, 1, 2\}$) on $n \in \{1, 2, 3\}$ and **all** $64$ simple graphs (connected & disconnected) on $n = 4$ across **all** valid $(f, g)$ with $f(v)g(v) \le 1$ and $f(v) + g(v) \le d(v)$: **100% 4-oracle match**.
2. **Curated adversarial edge cases:** `15/15` passed (including line 147 $K_3$ example, parallel digon $C_2$ with $(0,0),(1,1)$, bowtie end-block traps, 3-$K_3$ chain with middle block $\subseteq D$, high multiplicities up to 5 with large asymmetric bounds up to $f=7, g=5$, disconnected mixed YES/NO graphs, and cut-vertex-free $C_4$).
3. **Random multigraphs ($n = 5..7$, mult up to 4, connected & disconnected):** `1,500/1,500` instances (`YES=896`, `NO=604`) — **100% 4-oracle match**.
4. **Larger random & structured block-cut multigraphs ($n = 8..18$):** `300/300` instances (`YES=153`, `NO=147`) — **100% match** between exact `Cadical195` SAT, linear-time Tarjan decision, and constructive orientation.

---

## 4. Post-Audit Inspection of Author's `verify.py`

After completing all independent checks above, `targets/kp-2018-fg-le1/verify.py` was inspected and executed via `.venv/bin/python -B -W error -u targets/kp-2018-fg-le1/verify.py`:
- Exit code `0`, `ALL CHECKS PASSED`.
- Pure stdlib, zero floats/complex/true-division AST self-audit passed cleanly; covers exhaustive simple $n = 2..4$ (`5,331` instances), edge cases ($n = 0, 1, 2$, disconnected, bridges), random multigraphs & OP2 (`1,086` instances), explicit `verify_claim_move` testing the Claim's shift step directly, negative controls (including $f(v)g(v) = 2$ sharpness via a 4-vertex arrow cycle), and constructive $n = 20..50$ tests (`80` instances).

---

**Final Verdict: `PASS`.** Theorem 1, Lemma 1, Theorem 2, and Corollary 1 are completely rigorous, verbatim faithful to `arXiv:1806.03426v1` / `EGRES TR-18-07` Open Problems 4 and 2, and independently verified across `47,130` exact test cases.
