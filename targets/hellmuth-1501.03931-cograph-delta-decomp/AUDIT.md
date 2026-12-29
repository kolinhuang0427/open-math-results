# Independent R1 Audit Report: `hellmuth-1501.03931-cograph-delta-decomp`

- **Auditor:** `@audit-2` (independent blind Pro R1 audit; `notes/` not read)
- **Date:** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking defects, `2` minor non-blocking nits `N1`–`N2`)
- **Label:** `written proof, internally audited`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/hellmuth-1501.03931-cograph-delta-decomp/verify.py`

## Audited Artifacts & SHA-256 Digests

| Artifact | Path | Lines | Bytes | SHA-256 |
| --- | --- | ---: | ---: | --- |
| Target spec | `targets/hellmuth-1501.03931-cograph-delta-decomp/TARGET.md` | 62 | 7,319 | `1f504d0ad121371a20481bc1ff9f3ac8e19a470ce9791118bed2903081ac2160` |
| Proof | `targets/hellmuth-1501.03931-cograph-delta-decomp/PROOF.md` | 134 | 14,299 | `7736aff54863a1fba9c1da256888f5b40b685f7e88fbf46e07f03b191ba52531` |
| Verifier | `targets/hellmuth-1501.03931-cograph-delta-decomp/verify.py` | 579 | 21,127 | `6fd505ba1fd6b93e14f3770b43340b3ac621e62cdbdad99c86b87a7af1a3bef1` |
| Primary source 1 (`1501.03931v2`) | `tools/.arxiv_cache/eprint/1501.03931.src` (`umetricArxiv.tex`, 1,724 lines) | 1,724 | 269,610 | `50455d540fd5f90b456034fbe382c56895b38b31ac42f50622b2069e7cd52c2b` |
| Primary source 2 (`1509.05069v1`) | `tools/.arxiv_cache/eprint/1509.05069.src` (`journal-cographEdgeDec.tex`, 1,956 lines) | 1,956 | — | `952d1a929bc19a8860e1afa48c92ffdfdb6a6d168f9062733cf3027ae7bfa0db` |

All three target files end with a trailing newline (`trailing_nl=True`).

---

## 1. Primary-Source Fidelity Check

Checked verbatim against both `umetricArxiv.tex` (`1501.03931v2:L208–216, L294–301, L334–338, L573–628`) and `journal-cographEdgeDec.tex` (`1509.05069v1:L1255–1317`):

- **Graph & cograph definitions (`L208–216, L294–301, L334–338`):** Undirected finite simple graphs $G = (V, E)$, maximum degree $\Delta$, cograph = $P_4$-free simple graph, cograph $k$-decomposition $\Pi = \{E_1, \dots, E_k\}$ covering $E$ with each $(V, E_i)$ a cograph, $k$-partition if pairwise disjoint. **Match.**
- **Conjecture `conj:k-partDelta` (`umetricArxiv.tex:L624–628`, `journal-cographEdgeDec.tex:L1313–1317`):** *"For every graph $G$ with maximum degree $\Delta$ there is a cograph $\Delta$-decomposition."* **Verbatim match.**
- **Strict L15 completeness:** Proves the strictly stronger statement that every finite simple graph with $\Delta \ge 1$ admits a cograph $\Delta$-partition into $\Delta$ nonempty pairwise-disjoint edge sets whose connected components all lie in $\{K_1, K_2, P_3\}$ (linear $2$-forests, hence $P_4$-free), with $\Pi = \emptyset$ for $\Delta = 0$. Sibling conjectures `conj:k-part2` and `conj:k-part1` are explicitly excluded.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

- **Step 1 (`L26–38`, Vizing reduction):**
  - Proper $(\Delta+1)$-edge-coloring $\varphi : E \to \{1, \dots, \Delta+1\}$ exists by Vizing's theorem; $M := \varphi^{-1}(\Delta+1)$ is a matching.
  - Case 1 ($M = \emptyset$ or some $c_0 \in \{1, \dots, \Delta\}$ unused): recoloring $M \to c_0$ keeps $\varphi$ proper and sets $M = \emptyset$; a vertex of degree $\Delta$ already uses all $\Delta$ colors $\{1, \dots, \Delta\}$, giving $\Delta$ nonempty matchings (and the fallback splitting argument is also valid).
  - Case 2 ($M \neq \emptyset$ and $\varphi^{-1}(c) \neq \emptyset$ for all $c \in \{1, \dots, \Delta\}$): works for every $\Delta \ge 1$ (see phrasing nit `N1` at `L38`). **Sound.**

- **Step 2 (`L40–55`, missing colors & $M = M_0 \sqcup M'$):**
  - Every $v \in V(M)$ has $\deg_G(v) \le \Delta$ and an incident edge in $M$, so at most $\Delta - 1$ colors from $\{1, \dots, \Delta\}$ touch $v$; thus a missing color $\alpha(v) \in \{1, \dots, \Delta\}$ always exists.
  - $M_0 = \{\{u, v\} \in M : \alpha(u) = \alpha(v)\}$ gets $f(e) := \alpha(u)$; $M' = M \setminus M_0$ gets $2$-element lists $L(e) = \{\alpha(u), \alpha(v)\}$. **Sound.**

- **Step 3 (`L57–75`, conflict multigraph $(H, \gamma)$):**
  - For each $g = \{y, z\} \in \varphi^{-1}(c)$, because $M'$ is a matching, at most one edge $e_1 = \{x_1, y\} \in M'$ touches $y$ and at most one $e_2 = \{z, x_2\} \in M'$ touches $z$; adding $h_g$ with $\gamma(h_g) = c$ whenever $\alpha(x_1) = \alpha(x_2) = c$ is well-defined and symmetric in $\{y, z\}$.
  - **Property 1 (no self-loops; 4 distinct vertices):** $e_1 = e_2$ with $y \neq z$ forces $x_1 = z$, giving $\alpha(z) = c$, contradicting $g \in \varphi^{-1}(c)$ touching $z$. Thus $e_1 \neq e_2$, and since $M'$ is a matching, $x_1, y, z, x_2$ are 4 pairwise distinct vertices.
  - **Property 2 ($\le 1$ incident edge of color $c \in L(e)$, $0$ for $c \notin L(e)$):** Any incident $h_g$ of color $c$ requires $\alpha = c$ at one endpoint of $e = \{u, v\}$, so $c \in L(e)$. Conversely, for $c \in L(e)$, since $\alpha(u) \neq \alpha(v)$, WLOG $\alpha(u) = c \neq \alpha(v)$; $g \in \varphi^{-1}(c)$ cannot touch $u$ (as $c$ is missing at $u$), hence must touch $v$; since $\varphi^{-1}(c)$ is a matching, at most one such $g$ exists.
  - **Property 3 ($\deg_H(e) \le 2$ with distinct incident colors):** Immediate from Property 2 and $|L(e)| = 2$ (including parallel edges, which must have distinct colors equal to $L(e_1) = L(e_2)$ and form isolated $2$-cycles). **100% airtight.**

- **Step 4 (`L77–98`, conflict-free list assignment on $M'$):**
  - Any finite loopless multigraph with $\Delta(H) \le 2$ decomposes into isolated vertices, paths ($r \ge 2$), and cycles ($r \ge 2$, including $2$-cycles).
  - Isolated vertex: pick either color in $L(e)$.
  - Path $e_1, h_1, \dots, h_{r-1}, e_r$: set $f(e_i) = \gamma(h_i)$ ($1 \le i \le r-1$) and $f(e_r) \in L(e_r) \setminus \{\gamma(h_{r-1})\}$. Condition (i) holds by Property 2; condition (ii) holds on $h_i$ ($1 \le i \le r-2$) because $f(e_{i+1}) = \gamma(h_{i+1}) \neq \gamma(h_i)$ by Property 3, and on $h_{r-1}$ because $f(e_r) \neq \gamma(h_{r-1})$ by choice (including $r = 2$).
  - Cycle $e_1, h_1, \dots, e_r, h_r, e_1$ ($r \ge 2$, both odd and even cycles, and $2$-cycles): set $f(e_i) = \gamma(h_i)$. Condition (i) holds by Property 2; condition (ii) holds on every $h_i$ because $h_i, h_{i+1}$ are two distinct edges incident to $e_{i+1}$, so $f(e_{i+1}) = \gamma(h_{i+1}) \neq \gamma(h_i)$ by Property 3. **100% airtight.**

- **Step 5 (`L100–122`, components of $G_c$ lie in $\{K_1, K_2, P_3\}$):**
  - $E'_c = \varphi^{-1}(c) \cup f^{-1}(c)$ partitions $E$ into $\Delta$ nonempty pairwise-disjoint sets (each $\varphi^{-1}(c) \neq \emptyset$ in Case 2).
  - Since $\varphi^{-1}(c)$ and $f^{-1}(c) \subseteq M$ are disjoint matchings, $\deg_{G_c}(v) \le 2$ everywhere.
  - Any vertex $v$ of degree $2$ in $G_c$ touches $e = \{u, v\} \in f^{-1}(c)$ and $g = \{v, w\} \in \varphi^{-1}(c)$. Color $c$ is not missing at $v$ or $w$, so $\alpha(v) \neq c$ (forcing $\alpha(u) = c$, hence $e \in M'$ and $u \neq w$).
  - $\deg_{G_c}(u) = 1$ (no other $f^{-1}(c)$ edge since matching; no $\varphi^{-1}(c)$ edge since $\alpha(u) = c$ is missing at $u$).
  - $\deg_{G_c}(w) = 1$: no other $\varphi^{-1}(c)$ edge since matching; if some $e' = \{w, z\} \in f^{-1}(c)$ touched $w$, then $\alpha(w) \neq c$ would force $\alpha(z) = c$ and $e' \in M'$, so $h_g \in F$ would connect $e, e'$ with $\gamma(h_g) = c = f(e) = f(e')$, contradicting (ii).
  - Thus the component of $v$ is strictly $\{u, v, w\}$ with edges $\{u, v\}, \{v, w\}$, i.e., $P_3$ (no triangle possible since $\deg_{G_c}(u) = 1$). Every component has $\le 3$ vertices, so $G_c$ is $P_4$-free. **100% airtight.**

- **Step 6 (`L124–126`, running time):**
  - Single shared boolean array of length $\Delta < |V|$ initialized in $O(|V|)$ time, scanned/cleared in $O(\deg_G(v))$ per $v \in V(M)$ (pigeonhole guarantees a missing color within the first $\deg_G(v)$ entries), plus $O(|V| + |E|)$ construction/traversal of $(H, \gamma)$: exact $O(|V| + |E|)$ time given $\varphi$, and $O(|V||E|)$ total with Misra–Gries. **Sound.**

---

## 3. Verifier & Clean-Room Computational Audit

1. **Author verifier (`verify.py`):**
   - Executed `.venv/bin/python -B -W error -u targets/hellmuth-1501.03931-cograph-delta-decomp/verify.py`: exit `0`, empty stderr, `ALL SUITES PASS` (`71` all nonempty graphs $n \le 4$ + $\Delta = 0$; `20` named/Class-2 graphs incl. Petersen, Tietze, $K_3..K_9$, $K_7-e$, $K_9-2K_2$, $Q_4$; `9` adversarial $H$ structures incl. 2-cycle, 3..7-cycles, path+iso+$M_0$, unused-color, $\Delta = 1$; `500` random Misra–Gries + `500` random synthetic $(\Delta+1)$-colorings; corrupted-partition negative controls).
   - AST inspection: `5,334` AST nodes, `0` imports, `0` floats/complex, `0` `ast.Div`, `2` `ast.FloorDiv` (exact integer operations, see `N2`), `0` `ast.Pow`, `7` `ast.Mod`, `35` `assert` statements, `trailing_nl=True`.

2. **Independent clean-room verification:**
   - Implemented Misra–Gries and Steps 1–5 independently from scratch and verified:
     - All `1,023` nonempty labeled simple graphs on $n = 5$ vertices (beyond `verify.py`'s $n \le 4$);
     - Explicit $\Delta = 1$ Case 2 edge case ($2K_2$ with $\varphi(e_1) = 0, \varphi(e_2) = 1$, forcing Steps 2–5 directly);
     - Class-2 $K_{11}$ ($\Delta = 10$) and Class-2 cubic Flower snark $J_5$ ($20$ vertices, $\Delta = 3$).
   - **100% PASS.**

---

## 4. Defects & Non-Blocking Nits

- **Blocking defects:** **None (`0`).**
- **Non-blocking nits (`2`):**
  - **`N1` (`PROOF.md:L38`):** Writes *"Note that this forces $\Delta \ge 2$ (if $\Delta = 1$, $G$ is a matching, so we could recolor all edges to color $1$ and land in Case 1 — though the argument below works even for $\Delta = 1$, where $M' = \emptyset$)."* Literally, Case 2 ($M \neq \emptyset$ and every $\varphi^{-1}(c) \neq \emptyset$) does not force $\Delta \ge 2$ for an arbitrary proper $(\Delta+1)$-coloring (e.g., $G = 2K_2$ with $\varphi(e_1) = 1, \varphi(e_2) = 2$). Non-blocking because the exact same sentence already notes both the $\Delta = 1$ recoloring to Case 1 and that Steps 2–5 still work verbatim for $\Delta = 1$.
  - **`N2` (`verify.py:L365, L530`):** Uses `ast.FloorDiv` (`//`) twice (`ec2 // 2` on an even degree sum, `n // 2` in synthetic test generation); both are exact integer operations.

---

## 5. Gate 3 / Downstream Caveats (HIGH PRIORITY FOR NOVELTY CHECK)

- **Equivalent classical graph-decomposition terminology:** Every subgraph whose connected components lie in $\{K_1, K_2, P_3\}$ is simultaneously:
  1. a **linear $2$-forest** (so Theorem 1 proves **linear $2$-arboricity $\mathrm{la}_2(G) \le \Delta(G)$** for all $\Delta \ge 1$!),
  2. a **star forest** of maximum degree $\le 2$ (so Theorem 1 proves **star arboricity $\mathrm{st}(G) \le \Delta(G)$** for all $\Delta \ge 1$!), and
  3. a **$P_4$-free / cograph / $1$-defective edge partition**.
- **Critical Gate 3 check:** Before declaring novelty, Gate 3 MUST specifically search the **linear $k$-arboricity** literature (Bermond–Fouquet–Habib–Peroche 1984 *Discrete Math.* 52:123–132; Enomoto–Peroche 1984; Jackson–Wormald; Alon–Teague–Wormald; Thomassen; Liu; etc.) for $\mathrm{la}_2(G) \le \Delta(G)$ (or $\mathrm{la}_2(G) \le \lceil 3\Delta/5 \rceil + \dots$ / small-$\Delta$ bounds!), the **star arboricity** literature (Akiyama–Kano 1985, Algor–Alon 1989, Alon–McDiarmid–Reed 1992, Guiduli 1997, etc.) for $\mathrm{st}(G) \le \Delta(G)$ for ALL $\Delta \ge 1$, AND the published VoRs (*COCOON 2015* `10.1007/978-3-319-21398-9_48`, *J. Comb. Optim.* **36**(2):591–616, 2018, `10.1007/s10878-017-0111-7`) and citers through December 2026!
