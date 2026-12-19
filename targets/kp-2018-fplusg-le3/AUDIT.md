# Blind Audit Report — `targets/kp-2018-fplusg-le3`

- **Auditor:** `audit-c-2` (Pro, strictly blind; read ONLY `CHARTER.md`, `TARGET.md`, `PROOF.md`, and the primary source before completing independent mathematical & computational verification; inspected `verify.py` ONLY afterward; never read `notes/` or author commentary)
- **Date (UTC):** `2026-12-14T06:40Z`
- **Target:** `targets/kp-2018-fplusg-le3/` (Zoltán Király & Dömötör Pálvölgyi, *"Acyclic orientations with degree constraints"*, `arXiv:1806.03426v1` / `EGRES TR-2018-07`, June 2018, **Open Problem 3**)
- **Verdict:** **PASS**

---

## 1. Primary Source & Verbatim Statement Fidelity

Independently fetched and read the full text of both `https://arxiv.org/pdf/1806.03426` (`arXiv:1806.03426v1`, 9 Jun 2018, 7 pp.) and `https://egres.elte.hu/tr/egres-18-07.pdf` (`EGRES TR-2018-07`, 5 Jun 2018, cover + 7 pp.):

1. **Graph & codomain conventions** (`arXiv:1806.03426v1`, §1, p. 1):
   - $G = (V, E)$ always denotes an undirected **connected** graph; parallel edges are allowed, loops are not.
   - $f, g : V \to \mathbb{N}$ where $\mathbb{N} = \mathbb{Z}_{\ge 0}$ unambiguously throughout the paper (e.g., §2 sets $g(v)=0$, Theorem 3 uses $f(v)g(v)=0$ with $B = \{v : f(v)=g(v)=0\}$, Theorem 6 sets $f(v)=g(v)=0$ for $v \in V$).
2. **Problem 2 verbatim** (`arXiv:1806.03426v1`, p. 2):
   > *"We are given $G = (V, E)$ and two functions $f : V \to \mathbb{N}$ and $g : V \to \mathbb{N}$ with $f(v) + g(v) \le d(v)$ for each $v \in V$. An orientation of $G$ is called $(f, g)$-bounded if $f(v) \le \varrho(v) \le d(v) - g(v)$ for each $v \in V$. Given $G, f, g$, decide whether $G$ has an acyclic $(f, g)$-bounded orientation."*
   - Matches `TARGET.md` L18 and `PROOF.md` L13 verbatim.
   - The reformulation in `PROOF.md` L13 in terms of strict total orders $<$ with $\operatorname{left}_<(v) \ge f(v)$ and $\operatorname{right}_<(v) \ge g(v)$ (counting incident edges with multiplicity) is exact for loopless multigraphs: in any acyclic orientation, parallel edges between the same pair must be oriented identically (else a directed $2$-cycle arises), and a topological sort provides the required bijection $<$.
3. **Open Problem 3 verbatim** (`arXiv:1806.03426v1`, p. 7; `egres-18-07.pdf`, printed p. 7 / PDF p. 8):
   > *"Open Problem 3. Is Problem 2 in P for the special case $f(v) + g(v) \le 3$ for all $v \in V$?"*
   - Matches `TARGET.md` L20 and `PROOF.md` L5 verbatim.
   - Theorem 1 establishes $\mathsf{NP}$-completeness (answering Open Problem 3 negatively unless $\mathsf{P} = \mathsf{NP}$) for both connected loopless multigraphs (max multiplicity $2$, $(f,g) \in \{(0,0),(1,2)\}$, only two $(0,0)$ vertices) and connected **simple** graphs ($(f,g) \in \{(0,0),(1,1),(1,2)\}$), with **no** fixed source/sink assumption.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Lemma 1 (L25–28 — Unconditional Arrow Gadget $\operatorname{arc}(a \prec b)$):** **Sound.**
  Fresh $h$ with $(f(h), g(h)) = (1, 2)$, $1\times ah$, $2\times hb$ ($d(h)=3$). If $b < h$ then $\operatorname{right}_<(h) \le 1 < 2$, impossible; hence $h < b$, which uses both $hb$ edges on the right and forces $a < h$ to achieve $\operatorname{left}_<(h) \ge 1$. Holds unconditionally without assumptions on $a, b$, or any other vertex. Contributions to $\operatorname{right}_<(a)$ ($+1$), $\operatorname{left}_<(b)$ ($+2$), $\operatorname{right}_<(b)$ ($0$) are exact.

- **Lemma 2 (L30–46 — Anchor-Free $\operatorname{Split}_2(S; L, R, t)$):** **Sound.**
  - Fresh vertices $u^L, h^L, q^L, u^R, h^R, q^R$ all have $(f,g)=(1,2)$ and degrees $d(h^\bullet)=d(q^\bullet)=3$, $d(u^L) = 2+|S| \ge 3$, $d(u^R) = 3+|S| \ge 4$ (since $S \ne \emptyset$ and $S \subseteq V \setminus \{L,R,t\}$). No loops; max edge multiplicity $2$.
  - **Soundness (L36, L40–42):** Unconditionally (regardless of where $t$ sits, even if $t < L$), Lemma 1 forces $u^L < h^L < L$, $u^L < q^L < t$, $R < h^R < u^R$, and $u^R < q^R < t$. Both non-$S$ edges of $u^L$ go right, so $\operatorname{left}_<(u^L) \ge 1$ forces $\exists w_1 \in S$ with $w_1 < u^L < L$. At $u^R$, both parallel edges to $h^R$ go left and $q^R$ supplies only $1$ right edge, so $\operatorname{right}_<(u^R) \ge 2$ forces $\exists w_2 \in S$ with $R < u^R < w_2$.
  - **Completeness (L37, L43–46):** Given $t$ last, $w_1 < L$, $R < w_2$ (hence $R < w_2 < t$, so $R$ cannot immediately precede $t$), placing $u^L < h^L$ immediately before $L$, $h^R < u^R$ immediately after $R$, and $q^L, q^R$ immediately before $t$ (with $R < h^R < u^R < u^L < h^L < L$ in the edge case where $R$ immediately precedes $L$) satisfies $(1,2)$ on all six fresh vertices, while adding edges can only increase $\operatorname{left}_<$ and $\operatorname{right}_<$ at existing vertices.

- **Theorem 1, Part (1) (L48–60 — Multigraph Version):** **Sound.**
  - Membership in $\mathsf{NP}$ is immediate. `NAE-3-SAT` with $n \ge 1, m \ge 1$ and $3$ distinct literals per clause is standardly $\mathsf{NP}$-complete.
  - **Size, degrees, and validity (L55):** Independently recomputed:
    - $|V| = 2 + 2 + 2n + 1 + 6n + 6m = 8n + 6m + 5$. Matches.
    - $|E| = (2n+2) + 2(2n+2) + 3 + 16n + 18m = 22n + 18m + 9$. Matches.
    - Degrees: $d(s)=2n+2$, $d(t)=4n+4+4(n+m)$, $d(L)=4+2(n+m)$, $d(R)=5+(n+m)$, $d(\ell)=5+2\operatorname{occ}(\ell)\ge 5 \ge 3$, $d(h_0)=d(h^\bullet)=d(q^\bullet)=3$, $d(y_i^L)=4$, $d(y_i^R)=5$, $d(c_j^L)=5$, $d(c_j^R)=6$. Handshaking sum $= 44n + 36m + 18 = 2|E|$. Matches.
    - Connected, loopless, max edge multiplicity $= 2$ (no two gadgets share any edge pair), $f(v) + g(v) \le \min(3, d(v))$ everywhere, $(f, g) \in \{(0,0), (1,2)\}$ with only $\{s, t\}$ having $(0,0)$.
  - **Completeness ($\Rightarrow$, L57–59):** Every one of the $8n + 6m + 5$ vertices appears once in the explicit ordering (L58) and satisfies $\operatorname{left}_<(v) \ge f(v)$ and $\operatorname{right}_<(v) \ge g(v)$ directly (checked vertex by vertex).
  - **Soundness ($\Leftarrow$, L60):** Completely anchor-free (does not assume $s$ first, $t$ last, or even $(1,2)$ on $L, R, \mathcal{L}$). Lemma 1 gives $L < h_0 < R$. Lemma 2(1) on each $\operatorname{Split}_2(\{x_i, \bar{x}_i\}; L, R, t)$ gives one literal $< L$ and one $> R$; since $L < R$, these two literals must be distinct, partitioning $\{x_i, \bar{x}_i\}$ cleanly into $\{< L\}$ and $\{> R\}$. Setting $\alpha(x_i) = \mathrm{T} \iff x_i < L$ gives $\alpha(\ell)=\mathrm{T} \iff \ell < L$ and $\alpha(\ell)=\mathrm{F} \iff \ell > R$ for all $\ell \in \mathcal{L}$. Lemma 2(1) on each $\operatorname{Split}_2(C_j; L, R, t)$ forces at least one True literal ($< L$) and at least one False literal ($> R$) in $C_j$.

- **Theorem 1, Part (2) (L62 — Simple Connected Graphs):** **Sound.**
  - Subdividing every edge $e = uv$ of $G_\Phi$ (including each copy of a parallel edge independently) with a fresh degree-$2$ vertex $w_e$ having $(f(w_e), g(w_e)) = (1, 1)$ yields a simple, connected (bipartite) graph with $|V'| = |V| + |E| = 30n + 24m + 14$, $|E'| = 2|E| = 44n + 36m + 18$, $(f, g) \in \{(0,0), (1,1), (1,2)\}$, and $f + g \le \min(3, d')$ everywhere.
  - A degree-$2$ vertex $w_e$ satisfies $(1, 1)$ iff $\min(u, v) < w_e < \max(u, v)$, preserving $\operatorname{left}_<$ and $\operatorname{right}_<$ at every original vertex identically in both directions.

- **Scope exclusions (L66–68):** Accurate and honest (`Open Problem 2` and `Open Problem 4` are not resolved).

---

## 3. Independent Computational Verification (Written & Run BEFORE Reading `verify.py`)

Wrote an independent pure-integer verification script from scratch (`independent_audit_check.py`, zero floating-point arithmetic in verification logic) using two independent exact SAT encodings:
1. **Direct orientation CEGAR-SAT (`Cadical195`):** encodes Problem 2 *directly* on edge orientations (exact sequential-counter weighted indegree/outdegree bounds + lazy exact directed-cycle blocking verified by Kahn's algorithm) with **zero** fixed source/sink assumption.
2. **Full-Order SAT (`Cadical195`):** independent encoding with all $\binom{|V|}{2}$ order variables and $O(|V|^3)$ transitivity clauses.

**Independent verification results (all PASS, exit code 0):**
- **Lemma 1:** Exhaustive check over all $5! = 120$ permutations of an unconstrained 5-vertex test graph: $20/120$ valid, all $20$ satisfy $a < h < b$.
- **Lemma 2 ($\operatorname{Split}_2$ with unconstrained $(0,0)$ on $L, R, t, S$):** For $|S| \in \{1, 2, 3\}$, both soundness-violation queries ($\forall w \in S, L < w$; and $\forall w \in S, w < R$) proved **UNSAT** by CEGAR-SAT (plus $t < L$ adversarial soundness check and Full-Order SAT cross-check); completeness verified on **all** valid base orderings ($1$, $10$, and $66$ orderings respectively).
- **Theorem 1 (both multigraph $G_\Phi$ and simple $G'_\Phi$):** Verified exact structural counts, degrees, connectivity, simplicity, bounds, forward witnesses, unconstrained equivalence `NAE-3-SAT(Phi) == Problem2(G_Phi) == Problem2(G'_Phi)`, and soundness extraction across **82 instances (60 SAT, 22 UNSAT)**:
  - **12 targeted instances** (tautological clause $\{x_1, \bar{x}_1, x_2\}$, unused variables, duplicate clauses, minimal $n=3, m=4$ UNSAT, boundary $n=3, m=3$ SAT, $n=4$ UNSAT, Fano plane $n=7, m=7$ UNSAT with $|V|=103, |V'|=392$, and Fano-minus-1 SAT with $|V|=97, |V'|=368$);
  - **50 randomized instances** across $n \in \{3, 4, 5\}$ (50 SAT, 21 cross-checked with Full-Order SAT);
  - **20 phase-transition randomized instances** across $n \in \{3, 4\}$ (15 UNSAT + 5 SAT, up to $|V'|=374$).
  - **Adversarial checks:** On all 60 SAT instances, tested forcing $s$ after $L$/$R$ and $t$ before $x_1$/$R$ (every feasible ordering still yields a valid NAE-3-SAT assignment via $x_i < L$). On all 22 UNSAT instances, even relaxing $(f, g)$ to $(0, 0)$ on $L, R$, and all literals $\mathcal{L}$ remained **UNSAT**.

---

## 4. Post-Audit Inspection of Author's `verify.py`

Inspected and executed `targets/kp-2018-fplusg-le3/verify.py` ONLY after completing all independent checks above:
- Command: `.venv/bin/python targets/kp-2018-fplusg-le3/verify.py` -> **exit 0** (`Stage 0 AST audit: PASS`, `Stage 1 Lemmas 1-2 & subdivision: PASS`, `Stage 2: PASS (51/60 SAT instances verified, simple & multigraph)`, `ALL CHECKS PASSED.`).
- Encoding of `solve_problem2_sat` / `enum_orders_p2` (transitivity + Sinz sequential counter handling parallel edges via distinct row indices) and subdivision ordering extension (`rk[u] + rk[v]` vs `2 * rk[v]`) verified mathematically correct.

---

## 5. Minor Non-Blocking Editorial Notes (No Impact on Validity)

1. `PROOF.md` L52–53, L55, L57–58: The fresh gadget vertices $(y_i^L, h_{y,i}^L, q_{y,i}^L, y_i^R, h_{y,i}^R, q_{y,i}^R)$, $(c_j^L, h_{c,j}^L, q_{c,j}^L, c_j^R, h_{c,j}^R, q_{c,j}^R)$, and the literal partition $A_{\mathrm{T}}, A_{\mathrm{F}}$ are used without an explicit one-line naming sentence (unambiguous from context).
2. `PROOF.md` L44: Writes that $h^L, h^R, q^L, q^R$ "each satisfy Lemma 1 ($\operatorname{left} = 1, \operatorname{right} = 2$)"; strictly speaking Lemma 1 stated necessity, while sufficiency ($\operatorname{left}=1, \operatorname{right}=2$) is immediate and stated right there parenthetically.
3. `verify.py` L18 & L269: Comment mentions raw `Cadical195` UNSAT on the simple subdivision of `Split_2({x})`, whereas L275 only runs `solve_problem2_sat` on the multigraph `es_u` (and Stage 2 checks forward witnesses on SAT instances rather than solving UNSAT full graphs). Our independent audit script closed this verification gap completely across 22 full UNSAT instances on both $G_\Phi$ and simple $G'_\Phi$ (up to $|V'|=392$).

---

## 6. Final Verdict

**PASS** — Both Part (1) (connected loopless multigraphs, max multiplicity $2$, $(f,g) \in \{(0,0),(1,2)\}$) and Part (2) (connected **simple** graphs, $(f,g) \in \{(0,0),(1,1),(1,2)\}$) of Theorem 1 are rigorously proved without gaps, faithfully resolve `EGRES TR-2018-07` / `arXiv:1806.03426v1` Open Problem 3 ($f(v) + g(v) \le 3$ for all $v \in V$) with no fixed source/sink assumption, and pass exhaustive independent exact verification.
