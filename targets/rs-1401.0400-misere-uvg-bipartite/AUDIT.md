# Blind Adversarial Audit (Pass 1): `rs-1401.0400-misere-uvg-bipartite`

- **Auditor:** `aud-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py`, author notes, or author commentary)
- **Date (UTC):** `2026-12-14T18:22Z`
- **Verdict:** **`PASS`** (0 blocking defects; 1 tiny harmless wording nit on `PROOF.md` L95 noted below)
- **Files audited (blind):**
  - Primary source: Gabriel Renault & Simon Schmidt, *"On the Complexity of the Misère Version of Three Games Played on Graphs"*, `tools/.arxiv_cache/eprint/1401.0400/MGPOG_sub_25-03.tex` (`arXiv:1401.0400v2`, Mar 2015 / *Theor. Comput. Sci.* 590 (2015) 60–66, `doi:10.1016/j.tcs.2015.06.034`, Section 1–2 & Section 4 L984–987); Lichtenstein & Sipser, *J. ACM* 27(2):393–401 (1980) (planar bipartite max-degree-3 normal-play Directed Vertex Geography, also cited verbatim in `MGPOG_sub_25-03.tex` §2)
  - Target statement & proof: `targets/rs-1401.0400-misere-uvg-bipartite/TARGET.md`, `targets/rs-1401.0400-misere-uvg-bipartite/PROOF.md`
  - Independent checker script: `targets/rs-1401.0400-misere-uvg-bipartite/notes/chk-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `ast.Div`)

---

## 1. Primary-Source Fidelity, Scope (`CHARTER.md` L15), & Prior-Art Check

- **Verbatim match (`arXiv:1401.0400v2` §4, L984–987):** Matches verbatim Renault & Schmidt's exact open problem (*"whereas for Vertex Geography and NimG-MR the complexity is still unknown"* on bipartite graphs) and exact Misère Undirected Vertex Geography rules (delete visited vertex; player starting at a vertex with no unvisited neighbors wins).
- **Complete settlement (12 years open, 2014–2026):** Proves $\mathsf{PSPACE}$-completeness of Misère Undirected Vertex Geography on bipartite graphs — in fact even on **planar bipartite graphs of maximum degree $4$**, simultaneously strengthening Renault & Schmidt's Corollary 2.4 (planar, max degree $5$, non-bipartite). No L15 scope violation.
- **Prior art:** Bounded literature search confirmed no prior resolution of Misère Undirected Vertex Geography on bipartite graphs (FOCS 2021 `2106.02114` studies normal-play Grundy values; `arXiv:2611.24709v1` studies normal-play height variant `UIR_3`).

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Membership in $\mathsf{PSPACE}$ (§1, L21–24):** Each move deletes one vertex, bounding play depth by $|V(G)| - 1$; alternating DFS uses $O(|V(G)| \log |V(G)|)$ space. Airtight.
2. **Gadget $H$ structure, bipartiteness, degrees, & straight-line planar embedding (§3–§4, L29–59):**
   - Hand-verified all $8$ vertices ($L = \{a, c, d, e\}, R = \{b, f, g, \ell\}$) and $10$ edges ($af, ag, ef, eg, df, dg, d\ell, db, cg, cb$): bipartite, simple, exact degrees $\deg_H(a)=\deg_H(b)=\deg_H(c)=\deg_H(e)=2, \deg_H(f)=3, \deg_H(d)=\deg_H(g)=4, \deg_H(\ell)=1$.
   - Hand-verified straight-line embedding at $a=(0,2), f=(2,4), g=(2,0), e=(2,2), \ell=(3,2), d=(4,2), c=(4,0), b=(6,2)$: outer hexagon $a\text{-}f\text{-}d\text{-}b\text{-}c\text{-}g\text{-}a$, interior edges $ef, eg$ ($x=2$), $dg$ ($y=x-2$), $d\ell$ ($y=2, x \in [3,4]$) are pairwise interior-disjoint, with $a$ (min $x=0$) and $b$ (max $x=6$) on the outer face (also verified across all 45/45 exact integer edge-pair tests in `chk-2-verify.py`).
   - Verified preservation of simplicity (even on 2-cycles $(u,v),(v,u)$), exact size $|V(G')| = 2|V| + 8|A|$, $|E(G')| = |V| + 12|A|$, bipartiteness (since $a \in L, b \in R$ lie on opposite sides of $H$), planarity, and $\Delta(G') \le 4$ from Lichtenstein–Sipser planar bipartite max-total-degree-3 digraphs. Airtight.
3. **Gadget Behavior Lemmas 1, 2, & 3 (§5, L60–99):**
   - Hand-verified every forced move and case split:
     - **Lemma 1 (backward entry at $b$):** $b \to c \to g \to e \to f \to d \to \ell$ never touches $a$ and leaves $\mathrm{P}_2$ with no legal move at $\ell$ ($\mathrm{P}_2$ wins).
     - **Lemma 2 (dangling forward entry at $a$):** $\mathrm{P}_2$ plays $a \to g$; all 3 replies $g \to d, e, c$ are forced to $\mathrm{P}_2$ stuck at $e, c, e$ respectively ($\mathrm{P}_2$ wins).
     - **Lemma 3 (live forward entry at $a$, $b$ attached uniquely to $v \in V(K_0)$):**
       - If $(K_0, v) \in \mathcal{P}$: $\mathrm{P}_2$'s $a \to f$ loses inside $H^*$ ($f \to e \to g \to c \to b \to d \to \ell$, $\mathrm{P}_1$ stuck); $a \to g$ meets $\mathrm{P}_1$'s $g \to c \to b \to v$, isolating remaining $\{d, e, f, \ell\}$ from $K_0$ and placing $\mathrm{P}_2$ to move at $v$ ($\mathrm{P}_1$ wins).
       - If $(K_0, v) \in \mathcal{N}$: $\mathrm{P}_2$'s $a \to g$ wins against $g \to d$ internally, and against $g \to e$ (via $e \to f \to d \to b$) and $g \to c$ (via $c \to b$) forces $\mathrm{P}_1$ either to lose internally or to exit $b \to v$ with all remaining unvisited vertices of $H^*$ disconnected from $K_0$ and $\mathrm{P}_2$ to move at $v$ ($\mathrm{P}_2$ wins).
   - Confirmed computationally across all explicit strategies and minimax tests in `notes/chk-2-verify.py`. Airtight.
4. **Inductive Correctness on $\mathcal{C}(D, s)$ (§6, L100–137):**
   - Verified strong induction on $|V|$ handles base case $|V|=1$ ($s'$ guarantees $\deg(s) \ge 1$) and all 5 move classes at $|V| \ge 2$ (pendant $s'$, dangling forward, dangling backward, incoming arc $s \to b_{ws}$, and outgoing arc $s \to a_{sv}$ including 2-cycles $(v, s)$ turning into dangling forward gadgets on $v$). Confirmed across 224 exact game-tree equivalences (including dangling gadgets and dense 2-cycle digraphs) in `notes/chk-2-verify.py`. Airtight.

---

## 3. Harmless Non-Blocking Nit

- **`PROOF.md` L95 (Lemma 3 Subcase 2b):** When $\mathrm{P}_1$ moves $b \to v$ after $a \to g \to e \to f \to d \to b$, the unvisited vertices of $H^*$ are **$\{c, \ell\}$** (L95 mentions only $c$ and omits $\ell$). Both $c$ and $\ell$ are completely isolated from $V(K_0)$ (since $a, b, d, g$ are visited), so the conclusion is unaffected.

---

## 4. What Is Not Established

- **Other open variants:** As disclosed in `PROOF.md` L154, this proof does not settle `Misère NimG-MR` on bipartite graphs (addressed separately) or whether Misère Undirected Vertex Geography remains $\mathsf{PSPACE}$-complete on planar bipartite graphs of maximum degree **$3$**.
- **External dependency:** Hardness relies on Lichtenstein & Sipser (1980) for planar bipartite max-degree-3 normal-play Directed Vertex Geography.
- **Peer review & formalization:** Internal blind Pro audit and finite exact computation are not external peer review, and the proof is not formalized in Lean 4.

---

## 5. Final Verdict

**`PASS`** — 0 blocking defects. Ready for independent Gate 3 final novelty check (`@wch-1b`, distinct from Gate 2 `wch-2b`) and Gate 5 coordinator verification (`@coordinator`).
