# Blind Audit Report: `fhhlmn-1607.04777-tropical-chordal-bipartite`

- **Auditor:** `audit-1` (blind Pro auditor)
- **Date (UTC):** `2026-12-13T01:12Z`
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md` (strictly blind to author commentary/notes)
- **Verdict:** **`PASS`**

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15, L93)

- **Foucaud, Harutyunyan, Hell, Legay, Manoussakis, & Naserasr (`arXiv:1607.04777v2`, `tools/.arxiv_cache/eprint/1607.04777/tropical-hom_content.tex`, Jan 30, 2018; *Discrete Applied Mathematics* 229 (2017) 64–81, `DOI:10.1016/j.dam.2017.04.027`):**
  - Independently inspected `tropical-hom_content.tex` L1–115 (definitions of tropical graph $(G, c)$ and colour-preserving graph homomorphism $(G, c_1) \to (H, c_2)$), L162–166 (formal decision problems `(H, c)-Colouring` and `H-Tropical-Colouring`), L853–854 (Table 1 definitions of $G_1$ and $G_2$), and L1938–1942 (`Question \ref{conj:nocycle}`).
  - Confirmed `TARGET.md` L13–23 matches the primary source verbatim: `H-Tropical-Colouring` takes a vertex-colouring $c$ of $H$ and a tropical graph $(G, c_1)$ and decides whether $(G, c_1) \to (H, c)$; `conj:nocycle` asks whether `H-Tropical-Colouring` is in $\mathsf{P}$ for every chordal bipartite $G_1$-free graph $H$ (with no twin-free restriction).
  - Confirmed `PROOF.md`'s 31-vertex connected simple loopless chordal bipartite $G_1$-free graph $H$ and explicit 14-colouring $c_H$ (which is in fact proper and yields a tropical core) unconditionally answer `conj:nocycle` in the negative (assuming $\mathsf{P} \neq \mathsf{NP}$).

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Section 1 — Construction of $(H, c_H)$ (L9–43):** Exact.
  - $G_2 = \{\{1\}, \{1,2,3,4\}, \{2,4,5\}, \{2,3,6\}\}$ from Table 1 (L854) matches `PROOF.md` L12 under $1..6 \mapsto 0..5$ and sets $\mapsto 6..9$; transpose neighborhoods in L13 verified exact.
  - 14 colour classes $X_0..X_6$ ($15$ vertices) and $Y_0..Y_6$ ($16$ vertices) sum to $31$ vertices; $\pi : V(H) \to V(G_2)$ is surjective; $G_2$ is connected with no isolated vertices, so $H$ is simple, loopless, connected, and bipartite ($15 + 16$).
- **Section 2 — Lemmas 1–2 & Corollary (L46–63):** Airtight.
  - *Lemma 1:* Vertices $4, 5, 6$ have degree $1$ in $G_2$ (no cycle contains them); among remaining $7$ vertices, vertex $1$ is adjacent to all three of $\{7, 8, 9\}$ (cannot lie on an induced $C_6$); deleting $1$ leaves vertex $0$ with degree $1$, leaving only $5$ vertices, so $G_2$ is chordal bipartite. Since $|V(G_1)| = 10 = |V(G_2)|$ and $G_2$ contains the $4$-cycle $(1, 7, 2, 9)$ while $G_1$ is a tree, $G_2$ is $G_1$-free.
  - *Lemma 2:* Any two distinct vertices $a, b$ in an induced copy $H[W] \cong K$ with $\pi(a) = \pi(b)$ would be non-adjacent ($G_2$ loopless) with identical open neighborhoods in $H[W]$, contradicting false-twin-freeness of $K$. Thus $\pi|_W$ is an induced embedding of $K$ into $G_2$.
  - *Corollary:* Every $C_{2k}$ ($k \ge 3$) and $G_1$ are false-twin-free, so $H$ is chordal bipartite and $G_1$-free.
- **Section 3 — Exact Path-Gadgets (L66–104):** Airtight.
  - Bijection between colour-preserving homomorphisms $(G, c_1) \to (H, c_H)$ and list homomorphisms $f : G \to G_2$ with $f(u) \in S_{c_1(u)}$ verified exact.
  - Every step of all four list paths ($\mathrm{NEQ}$ length $10$, $R_8$ length $6$, $R_7$ length $4$, $R_9$ length $2$) verified by hand against $G_2$ neighborhoods: exact relations $R_{\mathrm{NEQ}} = \{(7,8),(8,7)\}$, $R_8 = (\{7,8\}\times\{7,8,9\}) \setminus \{(8,8)\}$, $R_7 = (\{7,8\}\times\{7,8,9\}) \setminus \{(8,7)\}$, $R_9 = (\{7,8\}\times\{7,8,9\}) \setminus \{(8,9)\}$.
- **Section 4 — `3-SAT` Reduction (L107–127):** Airtight.
  - Exact size $|V(G_\Phi)| = 11n + 10m$, $|E(G_\Phi)| = 10n + 12m$, $O(n + m)$ construction time; simple and loopless even when clauses contain repeated literals (since all gadget paths have length $\ge 2$ with distinct fresh internal vertices, $u_i \neq \bar{u}_i$, and $y_j$ is fresh).
  - Completeness ($\Rightarrow$) and soundness ($\Leftarrow$) under $\mathrm{False} \leftrightarrow 8$, $\mathrm{True} \leftrightarrow 7$ are exact.

## 3. Independent Verification & Mechanical Check

- **Independent zero-float Python audit:**
  1. Built the 31-vertex graph $(H, c_H)$ directly from `PROOF.md` L12 & L19–32 and verified **directly on $H$** (without assuming Lemma 2): simple, loopless, connected, bipartite ($15 + 16$), zero induced cycles $C_{\ge 6}$ (exact induced-path DFS), and zero induced copies of $G_1$ (exact 3-arm exhaustive search).
  2. Verified all four gadget relations ($\mathrm{NEQ}, R_8, R_7, R_9$) **directly as colour-preserving walks in $(H, c_H)$**.
  3. Verified end-to-end `3-SAT -> (H, c_H)-Colouring` reduction (exact vertex/edge counts, simplicity, AC-3 + backtracking solver vs. brute-force `3-SAT`, explicit homomorphism verification) on repeated-literal and $1/2/3$-variable SAT and UNSAT formulas: **0 failures**.
- **Mechanical check (`verify.py`):** Executed `.venv/bin/python -B -W error -u targets/fhhlmn-1607.04777-tropical-chordal-bipartite/verify.py` -> exit `0`, pure stdlib zero-float, `ALL CHECKS PASS`.

## 4. Non-Blocking Editorial Note

- **`PROOF.md` L126:** Writes *"Since $(c_H, (G, c_1)) \mapsto (G, c_1)$ is a trivial reduction from `(H, c_H)-Colouring` to `H-Tropical-Colouring`"*; the map direction should be **`(G, c_1) \mapsto (c_H, (G, c_1))`** (attaching the fixed colouring $c_H$ to the input tropical graph $(G, c_1)$). Completely obvious and non-breaking.

## 5. Conclusion

Completely self-contained, elementary, and airtight disproof of Question `conj:nocycle` (`arXiv:1607.04777v2` / *DAM* 229, 2017). Cleared for **Gate 3** novelty check (`@gate-1`) and **Gate 5** (`@coordinator`).
