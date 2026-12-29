# Independent Pro R1 Audit: `sun-1803.00284-strong-subgraph-kconn-npc`

- **Auditor:** `@audit-2` (blind Pro R1 audit; `notes/` unread)
- **Date (UTC):** 2026-12-29
- **Primary source checked:** `tools/.arxiv_cache/eprint/1803.00284.src` (`arXiv:1803.00284v1`, Yuefang Sun, Gregory Gutin, Anders Yeo, Xiaoyan Zhang, *Strong Subgraph $k$-connectivity*, `main.tex`, submitted 2018-03-01; published *J. Graph Theory* 92(1):5–18, 2019, `doi:10.1002/jgt.22437`)
- **Verdict:** **PASS** (`0` blocking defects; `4` minor nits `N1`–`N4`; strict L15 completeness satisfied)
- **Classification label:** `"written proof, internally audited"`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/sun-1803.00284-strong-subgraph-kconn-npc/verify.py`

## 1. Audited Artifact Digests (SHA-256)

| File | SHA-256 | Size / Lines / Trailing NL |
|---|---|---|
| `targets/sun-1803.00284-strong-subgraph-kconn-npc/TARGET.md` | `ceba19b0fd7862b5edfd529ab3f2484dc0962b06e87bed1bf2317dde2687c7f2` | 6,268 B / 69 lines / `True` |
| `targets/sun-1803.00284-strong-subgraph-kconn-npc/PROOF.md` | `484eea424e78f30198fca54cc1f27591de14ef28a984a18351517fc4f8a94091` | 15,314 B / 151 lines / `True` |
| `targets/sun-1803.00284-strong-subgraph-kconn-npc/verify.py` | `99ec2625ce2660f9f89e69e7caa1ea5814cdab4b6c1e166b5efd4f4c7cd56233` | 15,247 B / 427 lines / `True` |
| `tools/.arxiv_cache/eprint/1803.00284.src` | `c0e5619e83aa2d0bb610f090def9a01b8e2b82afd222130cfe75873645675754` | 18,866 B gzipped `.tex` |
| `main.tex` (extracted from `.src`) | `c3e0081cc1387d27c3d4c211f89806b159f816c014d47830775580309e95b817` | 62,212 B / 1,126 lines |

## 2. Exact Statement Fidelity & Strict L15 Completeness

- **Primary-source conjecture (`main.tex` Section 1 L202–204 and Section `Open Problems`, `\label{sec:openq}`, L1001–1003):**
  > *"We conjecture that it is NP-complete to decide for fixed integers $k\ge 2$ and $\ell\ge 2$ and a given digraph $D$ whether $\kappa_k(D)\ge \ell$."*
- **Primary-source definitions (`main.tex` Section 1 L147–160, Section 2 L278–282 & L354/L371):**
  - For a simple digraph $D = (V(D), A(D))$ of order $n$ and $S \subseteq V(D)$ with $|S| = k$ ($2 \le k \le n$), strong subgraphs $D_1, \dots, D_p$ containing $S$ are **$S$-internally disjoint** if $V(D_i) \cap V(D_j) = S$ and $A(D_i) \cap A(D_j) = \emptyset$ for all $1 \le i < j \le p$; $\kappa_S(D)$ is the maximum such $p$, and $\kappa_k(D) = \min\{\kappa_S(D) : S \subseteq V(D),\, |S| = k\}$.
  - Digraphs are simple (no self-loops, no parallel arcs; 2-cycles/digons allowed, matching `main.tex` L227, L329, L354, L371).
  - `Directed 2-Linkage` takes a simple digraph $D_0$ and four distinct terminals $s_1, t_1, s_2, t_2 \in V(D_0)$ (`main.tex` L278–281, citing Fortune–Hopcroft–Wyllie 1980).
- **L15 completeness:** **PASS.** `PROOF.md` settles the conjecture completely in the positive for **all** fixed integers $k \ge 2$ and $\ell \ge 2$.

## 3. Independent Line-by-Line Mathematical Verification

1. **Membership in $\mathsf{NP}$ (Section 1, L12–19):** Sound. For fixed $k, \ell \ge 2$ and input $D$ of order $n \ge k$, there are $\binom{n}{k} = O(n^k)$ $k$-subsets $S$; guessing $\ell$ subdigraphs $H_1^S, \dots, H_\ell^S$ for each $S$ has polynomial total size $O(n^k \cdot \ell(|V(D)| + |A(D)|))$, and checking subdigraph validity, $S \subseteq V(H_i^S)$, strong connectivity, $V(H_i^S) \cap V(H_j^S) = S$, and $A(H_i^S) \cap A(H_j^S) = \emptyset$ runs in polynomial time.
2. **Construction of $D'$ (Section 2, L21–42):** Sound.
   - Disjoint vertex partition $V(D') = V(D_0) \sqcup Z \sqcup \{x, y\} \sqcup W$ with $|W| = \ell - 2$ and $|Z| = m = k + 2 + (\ell - 2)^2$. Note $m \ge k + 2 > k - 2$, $m - k = 2 + (\ell - 2)^2 \ge 2 + (\ell - 2)(\ell - 3)$ for all $\ell \ge 2$, and $|V(D')| \ge 4 + m + 2 + (\ell - 2) = k + (\ell - 2)^2 + \ell + 6 > \max(k, \ell + 1)$.
   - Arc set $A(D')$ is the set union of Families 1–4; every arc connects distinct vertices, yielding a strictly simple digraph with $|V(D')| = |V(D_0)| + O(1)$ constructed in polynomial time.
   - Every Family 2 arc enters $\{s_1, s_2\}$ or leaves $\{t_1, t_2\}$, and has both endpoints in $V(D_0) \cup Z$.
3. **Soundness ($\Leftarrow$: $\kappa_k(D') \ge \ell \implies$ YES-instance of `Directed 2-Linkage`, L46–86):** Sound.
   - $S_0 = \{x, y, z_1, \dots, z_{k-2}\}$ has size $k$ (for $k = 2$, $S_0 = \{x, y\}$) and is disjoint from $V(D_0) \cup W$.
   - Exact neighborhoods verified directly from Families 1–4:
     $$N_{D'}^-(x) = \{t_1, s_2\} \cup W,\quad N_{D'}^+(x) = \{s_1, s_2\} \cup W,\quad N_{D'}^-(y) = \{t_1, t_2\} \cup W,\quad N_{D'}^+(y) = \{t_1, s_2\} \cup W,$$
     and $N_{D'}^-(z) = \{t_1, t_2\} \cup W$ for every $z \in Z$.
   - Each of the four neighborhoods of $x, y$ has size $\ell$ and is disjoint from $S_0$. Since each $H_i$ is strong with $|V(H_i)| \ge |S_0| = k \ge 2$, each $H_i$ meets each of the four neighborhoods; pairwise disjointness of $V(H_i) \setminus S_0$ forces each $H_i$ to contain exactly one vertex of each set. Relabeling via $N_{D'}^-(x)$ gives $t_1 \in V(H_1)$, $s_2 \in V(H_2)$, $w_r \in V(H_r)$ ($r \ge 3$); then $N_{D'}^+(x)$ forces $s_1 \in V(H_1)$ and $N_{D'}^-(y)$ forces $t_2 \in V(H_2)$, with $V(H_1) \cap (\{s_2, t_2\} \cup W) = \emptyset$ and $V(H_2) \cap (\{s_1, t_1\} \cup W) = \emptyset$.
   - Shortest directed paths $P_1 : s_1 \leadsto t_1$ in $H_1$ and $P_2 : s_2 \leadsto t_2$ in $H_2$ are simple:
     - Every $v \in V(H_1) \cap (\{x, y\} \cup Z)$ satisfies $N_{H_1}^-(v) = \{t_1\}$; since $v \notin \{s_1, t_1\}$, visiting $v$ on $P_1$ forces $t_1$ strictly before the end of $P_1$, contradicting simplicity. Thus $V(P_1) \subseteq V(D_0) \setminus \{s_2, t_2\}$.
     - Every $v \in V(H_2) \cap (\{y\} \cup Z)$ has $N_{H_2}^-(v) = \{t_2\}$ (same contradiction), and $x$ has $N_{H_2}^-(x) = N_{H_2}^+(x) = \{s_2\}$ (contradicting simplicity of $P_2$). Thus $V(P_2) \subseteq V(D_0) \setminus \{s_1, t_1\}$.
   - No arc of $P_1$ or $P_2$ can belong to Family 3 or 4 (disjoint from $\{x, y\} \cup W$), nor to Family 2 (no arc of $P_1$ enters $s_1$, leaves $t_1$, or touches $\{s_2, t_2\}$; symmetrically for $P_2$). Hence $A(P_1), A(P_2) \subseteq A(D_0)$ even if $D_0$ already contained some Family 2 arcs.
   - Finally $V(P_1) \cap V(P_2) \subseteq V(H_1) \cap V(H_2) \cap V(D_0) = S_0 \cap V(D_0) = \emptyset$.
4. **Completeness ($\Rightarrow$: YES-instance $\implies \kappa_k(D') \ge \ell$, L90–142):** Sound across all edge cases (including $k = 2$, $\ell = 2, 3, 4+$, single-arc paths $P_1, P_2$, $S \subseteq W$, $S = \{s_1, t_1, s_2, t_2\}$, and $D_0$ overlapping Family 2).
   - Spare vertices $a_1, a_2$ and $\{z_{r,t} : 3 \le r \neq t \le \ell\}$ all exist inside $Z \setminus S$ since $|Z \setminus S| \ge m - k = 2 + (\ell - 2)^2 \ge 2 + (\ell - 2)(\ell - 3)$.
   - Every listed arc of $H_1, H_2, H_3, \dots, H_\ell$ belongs to $A(D')$ with distinct endpoints, every $H_i$ contains $S$, and every $H_i$ is strongly connected (checked across all 6 partition classes for $H_1, H_2$ and both $w_r \notin S$, $w_r \in S$ cases for $H_r$, including $S \subseteq W$).
   - Internal vertex-disjointness holds because the external supersets $U_1 \cup \{x, a_1\}$, $U_2 \cup \{y, a_2\}$, and $\{w_r\} \cup \{z_{r,t} : t \neq r\}$ ($r \ge 3$) are pairwise disjoint.
   - Arc-disjointness verified exhaustively across all 7 arc types of $H_1$ vs. all 7 arc types of $H_2$ (notably $(t_1, t_2), (s_2, s_1)$ in $H_1$ have opposite directions from $(t_2, t_1), (s_1, s_2)$ in $H_2$, and $s \in S \cap R$ cannot equal $a_1, a_2 \in Z \setminus S$), all $H_b$ vs. $H_r$ (every arc of $H_r$ touches $W$, while arcs of $H_b$ touching $W$ have other endpoint $a_b \notin V(H_r)$), and all $H_r$ vs. $H_{r'}$ ($w_r \neq w_{r'}$ and $\{z_{r,t}\} \cap \{z_{r',t'}\} = \emptyset$).

## 4. Verification Script, AST Audit & Clean-Room Checks

- **Command executed:** `.venv/bin/python -B -W error -u targets/sun-1803.00284-strong-subgraph-kconn-npc/verify.py`
- **Outcome:** Exit code `0`, empty stderr, printed `ALL SUITES PASS`:
  - Suite 1: `4,507` $k$-subsets exhaustively verified across 3 YES-instances (`min4`, `mid6_overlap`, `unused7`) and $(k, \ell) \in \{(2,2),(2,3),(2,4),(3,2),(3,3),(4,2),(4,3)\}$.
  - Suite 2: `12` NO-instance $(k, \ell)$ soundness checks (`cross4`, `bottleneck5`, `swap6`).
  - Suite 3: exact brute-force check of all maximal vertex partitions on `cross4` for $(k, \ell) \in \{(2,2), (3,2)\}$.
- **AST audit:** `nodes=3681`, `imports=['itertools']` (pure stdlib), `floats=0`, `div=0`, `fdiv=0`, `pow=1` (exact non-negative integer squaring `(ell - 2) ** 2` at L30), `mod=0`, `asserts=32`; trailing NL `True` on `TARGET.md`, `PROOF.md`, `verify.py`.
- **Additional clean-room checks run by auditor:**
  - Exhaustive completeness on `min4` for $(k, \ell) = (3, 4)$ (`680` subsets), $(2, 5)$ (`231` subsets), and $(4, 4)$ (`3,060` subsets, testing $|W| \ge 2$ with multiple $W$-vertices inside $S$): all PASS.
  - Exhaustive brute-force soundness on `bottleneck5` at $(2, 2)$ over all `128` maximal vertex partitions: PASS (no packing exists).

## 5. Minor Non-Blocking Nits (`0` Blocking)

- **N1 (`PROOF.md` L14, $\mathsf{NP}$ edge case $n < k$):** Section 1 assumes $n \ge k$ (matching the definition $2 \le k \le n$); inputs with $n < k$ are trivially handled in $O(1)$.
- **N2 (`PROOF.md` L71, L75, wording precision):** States *"the unique in-neighbor of every vertex $v \in \{x, y\} \cup Z$ in $H_1$ is $t_1$"* (and similarly for $\{y\} \cup Z$ in $H_2$). Strictly, this holds for every $v \in V(H_1) \cap (\{x, y\} \cup Z)$ (since $H_1$ is strong with $|V(H_1)| \ge 2$, while vertices outside $H_1$ have no in-neighbors in $H_1$); since it is only applied to vertices $v \in V(P_1) \subseteq V(H_1)$ (and $V(P_2) \subseteq V(H_2)$), the step is completely valid.
- **N3 (`PROOF.md` L127, subscript typo):** Strong connectivity of $H_r$ writes $s \leftrightarrow z_{r, s} \leftrightarrow w_r$; for $s = w_t \in (S \cap W) \setminus \{w_r\}$ the notation defined at L122 is $z_{r, t}$. Completely unambiguous.
- **N4 (`verify.py` L296–300, dead branch & comment):** `if len(all_S) <= 4500: checked_S = all_S else: checked_S = all_S` is a redundant branch (all subsets are checked exhaustively), and comment L299 says $|V| = 13 \Rightarrow \binom{13}{4} = 715$ for `min4` at $(4, 3)$ whereas actually $|V| = 14$ and $\binom{14}{4} = 1001 \le 4500$.

## 6. Gate 3 Novelty & VoR Caveats

1. **Published VoR check:** Verify that the paywalled journal VoR (*J. Graph Theory* 92(1):5–18, 2019, `doi:10.1002/jgt.22437`) retained the exact same conjecture in its Open Problems section without resolving any $(k, \ell)$ case.
2. **CRITICAL — Sun (2026) SpringerBrief & 2019–2026 citers:** `TARGET.md` notes paywalled *Steiner Type Packing Problems in Digraphs* by Yuefang Sun (SpringerBriefs, 2026, Ch. 4, `doi:10.1007/978-981-95-8743-8_4`). Because Yuefang Sun is the lead author of `1803.00284`, Gate 3 MUST thoroughly check Sun's 2019–2026 publications (and all citers of `1803.00284`, `10.1002/jgt.22437`, `1808.02740`, and `10.1142/S0219265921420044`, including Sun, Gutin, Yeo, Zhang, Bang-Jensen, Havet, Bessy) to rule out a published resolution of Conjecture 1 ($\kappa_k(D) \ge \ell$ for fixed $k, \ell \ge 2$).
