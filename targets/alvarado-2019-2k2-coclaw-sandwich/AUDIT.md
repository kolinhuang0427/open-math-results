# Blind Audit Report (`audit-2`): `targets/alvarado-2019-2k2-coclaw-sandwich/`

- **Auditor:** `audit-2` (blind Pro auditor, `auto`)
- **Timestamp (UTC):** `2026-12-12T23:28:05Z`
- **Verdict:** **`PASS`**
- **Result label (`CHARTER.md` L101):** `written proof, internally audited` (completely self-contained elementary written proof; key lemmas and reduction properties independently verified by exact zero-float computation)
- **Blindness confirmation:** Audited strictly from primary sources (`arXiv:1704.01922/main.tex`, `arXiv:2510.09128/GSP_arxiv_update.tex`, `arXiv:1811.00970/arxiv-v3.tex`, `arXiv:2003.11351/arxiv.tex`, and journal metadata), `TARGET.md`, and `PROOF.md` (with `verify.py` and `notes/check-check-1.md` inspected only for mechanical verification after completing the full independent proof audit and independent Python verification). No author screening/attempt/log/triage-brief files were read.

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Scope Check

1. **Alvarado, Dantas, and Rautenbach (`arXiv:1704.01922/main.tex`; *Ann. Oper. Res.* 280(1–2):47–63, 2019, DOI `10.1007/s10479-019-03174-6`):**
   - Verified Figure 1 cell `%31` directly in `main.tex`: outer frame `\put(58,78){\framebox(18,37)[cc]{}}` (`L779`), blank status label `\put(67,112.5){\makebox(0,0)[cc]{}}%31` (`L755`), bottom box `(60,80)` with 2 disjoint edges `(62,92)-(62,82)` and `(72,92)-(72,82)` ($= 2K_2 = \overline{C_4}$), top box `(60,96)` with 3 edges forming a triangle + isolated vertex ($= K_3 + K_1 = \overline{\mathrm{claw}}$). Complement pair: $\{C_4, \mathrm{claw}\}$.
   - Confirmed exact decision-problem statement (ADR19 §1 L113–156, poly-time equivalent to search) and full-statement resolution (`CHARTER.md` L15).
2. **Bodirsky and Guzmán-Pro (`arXiv:2510.09128v2`, `GSP_arxiv_update.tex`, updated `2026-12-10`):**
   - Confirmed Section 7 (`L1820–1828`) explicitly leaves Cell 31 among the 6 remaining open cases of ADR19.
3. **Unconditional $\mathsf{NP}$-hardness of $\mathrm{PCSP}(C_5, K_3)$:**
   - Verified directly in Barto, Bulín, Krokhin, and Opršal (`arXiv:1811.00970v3/arxiv-v3.tex`; *J. ACM* 68(4), Art. 28, July 2021, DOI `10.1145/3457606`), Lemma `C_5,K_3` (`L1566–1607`) and Theorem (`L1609–1611`): *"$\mathrm{PCSP}(\mathbb{C}_5, \mathbb{K}_3)$ is NP-hard."*
   - Verified directly in Krokhin, Opršal, Wrochna, and Živný (`arXiv:2003.11351v3/arxiv.tex`; *SIAM J. Comput.* 52(1):38–79, 2023, DOI `10.1137/20M1378223`), Corollary `thm:square-free` (`L345–347`): $\mathrm{PCSP}(H, G)$ is $\mathsf{NP}$-hard for all non-bipartite loopless $H \to G$ with $G$ square-free (applied to $C_5 \to K_3$).
   - As both $C_5$ and $K_3$ are symmetric and loopless, restricting instances to finite simple undirected graphs $H = (U, E_H)$ introduces zero gap (any looped binary structure trivially maps to a fixed NO-instance such as $K_4$).

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

Every step of `PROOF.md` (L1–93) was checked adversarially:

- **Definitions & complement equivalence (L5–14):** Exact. On 4 vertices, $(1,1,1,1)$ uniquely determines $2K_2$ (complement $C_4$, $(2,2,2,2)$) and $(0,2,2,2)$ uniquely determines $K_3 + K_1$ (complement $\mathrm{claw} = K_{1,3}$, $(1,1,1,3)$). Complementation $(G_1, G_2) \mapsto (\overline{G_2}, \overline{G_1})$ is a logspace involution bijecting $\mathcal{SW}_{\{2K_2, K_3+K_1\}}(G_1, G_2)$ with $\mathcal{SW}_{\{C_4, \mathrm{claw}\}}(\overline{G_2}, \overline{G_1})$.
- **Lemma: $\chi(F) \le 3$ for every finite $\{2K_2, K_3\}$-free graph $F$ (L18–49):**
  - Connected-component reduction and $V = \emptyset$ / bipartite cases: exact (hereditary property).
  - Shortest odd cycle $C = (v_0, \dots, v_{2k})$: necessarily induced (any chord splits $C$ into an even and odd path, forming a shorter odd cycle); $K_3$-free forces $2k + 1 \ge 5$; if $2k + 1 \ge 7$ then $\{v_0, v_1, v_3, v_4\}$ induces $2K_2$ (all cyclic cross-distances $\ge 2$ since $7 - 4 = 3 \ge 2$). Thus $C$ is an induced $C_5$.
  - Step 1 (every $w \in V \setminus V(C)$ has a neighbor on $C$): shortest path to $V(C)$ gives edge $xy$ outside $V(C)$ with $N_F(x) \cap V(C) = \emptyset$ and $N_F(y) \cap V(C)$ a nonempty independent set of $C_5$ (by $K_3$-freeness), hence $\{v_0\}$ or $\{v_0, v_2\}$ up to cyclic relabeling; $\{x, y, v_2, v_3\}$ or $\{x, y, v_3, v_4\}$ induces $2K_2$, contradiction.
  - Step 2 (every $u \in V$ has exactly 2 non-adjacent neighbors on $C$): holds for $u \in V(C)$; for $u \notin V(C)$, $|N_F(u) \cap V(C)| = 1$ (say $\{v_i\}$) gives induced $2K_2$ on $\{u, v_i, v_{i+2}, v_{i+3}\}$, contradiction. Thus $I_i = \{u \in V : N_F(u) \cap V(C) = \{v_{i-1}, v_{i+1}\}\}$ ($i \in \mathbb{Z}_5$) partition $V$ with $v_i \in I_i$.
  - Step 3 (explicit $3$-coloring): $C_0 = I_0 \cup I_2 \subseteq N_F(v_1)$, $C_1 = I_1 \cup I_3 \subseteq N_F(v_2)$, $C_2 = I_4 \subseteq N_F(v_0)$ partition $V$, and every neighborhood $N_F(w)$ is independent by $K_3$-freeness. Airtight!
- **Theorem ($\mathsf{NP}$-completeness, L52–93):**
  - **$\mathsf{NP}$ membership (L58):** Sound ($O(n^2)$ witness, $O(n^4)$ deterministic verification over 4-subsets; vacuous for $n < 4$).
  - **Construction (L62–68):** $V = \{0, 1, 2\} \sqcup U$, $E(G_1) = \{01, 12, 02\} \cup E_H$, forbidden non-edges $\{0u : u \in U\}$. Disjoint for every finite simple graph $H$ (including $U = \emptyset$, where $G_1 = G_2 = K_3$ is vacuously $\mathcal{F}$-free). Runs in $O((|U| + 3)^2)$ time.
  - **Completeness (L70–84):** Given $h : H \to C_5$, $E_G$ is well-defined and satisfies $E(G_1) \subseteq E_G \subseteq E(G_2)$, with $1, 2$ universal, $N_G(0) = \{1, 2\}$, and $G[U]$ a $C_5$-blow-up.
    - *$2K_2$-free:* Any pair of vertex-disjoint edges hitting $\{1, 2\}$ has cross-edges from the universal vertex; otherwise neither edge can contain $0$ (since $N_G(0) = \{1, 2\}$), so both lie in $U$ and map to two edges of $C_5$. All three relative positions in $C_5$ (equal, sharing a vertex, disjoint $\{i, i+1\}$ and $\{i+2, i+3\}$) force a cross-edge between the two edges.
    - *$(K_3 + K_1)$-free:* Every triangle $K$ must intersect $\{1, 2\}$ (since $0$ is isolated in $G[\{0\} \cup U]$ and $h : G[U] \to C_5$ forbids triangles in $G[U]$), so $K$ contains a universal vertex and dominates every $w \in V \setminus K$.
  - **Soundness (L86–92):** For any $G \in \mathcal{SW}_{\{2K_2, K_3+K_1\}}(G_1, G_2)$, $G[U]$ is $2K_2$-free (hereditary) and $K_3$-free (any triangle $K \subseteq U$ gives $K \cup \{0\} \cong K_3 + K_1$ via forbidden $\{0u : u \in U\}$). By the Lemma, $\chi(H) \le \chi(G[U]) \le 3$, so $H \to K_3$. Together with $\mathrm{PCSP}(C_5, K_3)$ $\mathsf{NP}$-hardness and complement equivalence, both decision problems are $\mathsf{NP}$-complete.

No logical gaps, hidden assumptions, or edge-case failures were found.

---

## 3. Independent Adversarial Computation & Verifier Check

An independent zero-float Python script (written directly from `PROOF.md`, before inspecting `verify.py` or `notes/check-check-1.md`) passed 100%:

- **Lemma exhaustive check (`n = 0..6`):** Checked all simple graphs up to $n = 6$ (including all `32,768` at $n = 6$), identifying all `2,926` $\{2K_2, K_3\}$-free graphs (`264` non-bipartite) and verifying that the exact constructive $3$-coloring of `PROOF.md` produces a valid proper $3$-coloring on every one.
- **Completeness + complementation:** Verified sandwich bounds, $\{2K_2, K_3+K_1\}$-freeness, and $\{C_4, \mathrm{claw}\}$-freeness of $\overline{G}$ on 9 $C_5$-homomorphic instances (including $U = \emptyset$, edgeless, bipartite, $C_5, C_7, C_9$, and balanced/unbalanced 10- and 11-vertex $C_5$ blow-ups).
- **Direct exhaustive soundness check on $K_4$:** Tested all $2^8 = 256$ possible completions of $(G_1, G_2)$ for $H = K_4$ (`0` valid completions).
- **Finder's `verify.py`:** `.venv/bin/python -B -W error -u targets/alvarado-2019-2k2-coclaw-sandwich/verify.py` exited `0` and printed `PASS` (AST-verified pure stdlib, zero float/complex/`ast.Div`/`random`).

### Non-blocking Editorial / Verifier-Metadata Notes (Not Mathematical Gaps)

These cosmetic docstring/summary notes do **not** affect the completely self-contained, computer-free proof in `PROOF.md` or the validity of the executed checks:
1. `verify.py` L8 and `TARGET.md` L54 mention `1,097` graphs for $n \le 5$, whereas `verify.py` L205–211 checks $1 + 2 + 8 + 64 + 1024 = 1,099$ labeled simple graphs ($n = 1..5$).
2. `verify.py` docstring L10–13, L19 and `TARGET.md` L54 mention `J_0, J_1`, a 15-vertex witness, `W_5`, `K_3`, and all 4-vertex soundness checks, whereas `verify.py` executes the exact `PROOF.md` `I_0..I_4` algorithm (no `J_0, J_1` exist in a connected $\{2K_2, K_3\}$-free graph!), a 12-vertex $C_5$ blow-up witness, and a direct `K_4` check.
