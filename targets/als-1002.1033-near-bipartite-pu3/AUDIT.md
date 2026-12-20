# Blind Pro Adversarial Audit — `targets/als-1002.1033-near-bipartite-pu3`

- **Auditor:** `audit-2` (blind adversarial Pro audit)
- **Target:** `targets/als-1002.1033-near-bipartite-pu3/` (`owner: scout-2`)
- **Primary Statement:** M. Abreu, D. Labbate, and J. Sheehan, *"Pseudo and Strongly Pseudo $2$–Factor Isomorphic Regular Graphs"*, `arXiv:1002.1033v1` (2010-02-04, **16.9 yrs**; *Eur. J. Combin.* **33**(8):1847–1856, 2012, `doi:10.1016/j.ejc.2012.05.002`), `StronglyPseudo2fact4ArXiv.tex` §3 **Problem 3.8** (`\label{furthprob3}`, L457).
- **Verdict:** **`PASS`** *(zero mathematical, quantifier, model-fidelity, or verification defects; 1 tiny optional promotion-time wording polish in §4)*

---

## 1. Exact Primary-Statement Fidelity & `CHARTER.md` L15

Read the entire unpacked source `tools/.arxiv_cache/eprint/1002.1033.src` (`StronglyPseudo2fact4ArXiv.tex`, 1,098 lines) verbatim:
- **Exact problem (`L453–457`, shared `[theorem]` counter → Problem 3.8):**
  > A first step might be to attempt to classify the *near bipartite* elements of $PU(3)$ (a non-bipartite graph is near bipartite if it can be made bipartite by the deletion of exactly two edges). ...
  > `\begin{prob}\label{furthprob3} Do there exist near bipartite graphs of girth at least four in $PU(3)$? \end{prob}`
  Matches `TARGET.md` L18–22 and `PROOF.md` L3 verbatim.
- **Definitions verified verbatim:** finite simple graphs (`L143–144`), $2$-factor hamiltonian / $2$-factor isomorphic (`L147–150`), pseudo & strongly pseudo $2$-factor isomorphic (`Definition 2.4`, `L240–262`), $HU(k), U(k), SPU(k), PU(k)$ (`L301–305`), near bipartite (`L455`).
- **Full settlement (`CHARTER.md` L15):** Pure existential `YES/NO` question. The explicit $12$-vertex, $18$-edge finite, simple, connected, $3$-vertex-connected (hence $3$-edge-connected), $3$-regular graph $G$ (geometrically equivalent both to $K_{3,3} * K_{3,3}$ with two cut edges subdivided and joined, and to the repeated star product $K_{3,3} * (K_{3,3} * K_4)$ at a triangle vertex) has $\operatorname{girth}(G) = 4$, is near-bipartite under both `1002.1033`'s explicit definition and the Lovász–Plummer matching-covered definition (both $G$ and $H$ are matching-covered), and satisfies $G \in HU(3) \subset U(3) \subset SPU(3) \subset PU(3)$, completely settling Problem 3.8 (**`YES`**).

---

## 2. Adversarial Line-by-Line Proof Audit

- **Construction & connectivity (`PROOF.md` L7–27):** $12$ vertices $\{0..11\}$, $18$ distinct simple edges; all $12$ neighborhoods in L20–26 match L7–11 verbatim and every vertex has degree $3$. Independently verified $3$-vertex-connected (all $1$- and $2$-vertex deletions connected) and $3$-edge-connected (all $1$- and $2$-edge deletions connected). **Exact.**
- **Girth $= 4$ & near-bipartiteness (`PROOF.md` L29–50):**
  - $H := G - \{e_1, e_2\}$ ($e_1 = (4,9), e_2 = (10,11)$) has all $16$ edges between $X = \{0,1,5,6,10,11\}$ and $Y = \{2,3,4,7,8,9\}$, hence is bipartite and triangle-free.
  - $N(4) \cap N(9) = \emptyset$ and $N(10) \cap N(11) = \emptyset$, so neither $e_1$ nor $e_2$ lies in a triangle; $(0, 2, 1, 3, 0)$ is a $4$-cycle, giving $\operatorname{girth}(G) = 4 \ge 4$ (also independently verified across all $\binom{12}{3} = 220$ vertex triples).
  - Odd cycles $C_1 = (2,0,3,11,10,2)$ ($5$), $C_2 = (7,5,8,11,10,7)$ ($5$), and $C_3 = (2,0,4,9,5,7,10,2)$ ($7$) lie in $E(G)$ with $E(C_1) \cap E(C_2) = \{e_2\}$ and $e_2 \notin E(C_3)$, so $E(C_1) \cap E(C_2) \cap E(C_3) = \emptyset$. Deleting $0$ or $1$ edge leaves an odd cycle intact (also independently verified across all $18$ single-edge deletions), while deleting $\{e_1, e_2\}$ gives bipartite $H$. **Exact.**
- **Complete $2$-factor classification & $PU(3)$ membership (`PROOF.md` L52–79):**
  - Since $G$ is cubic, $2$-factors correspond bijectively to edge complements of perfect matchings. Across the $3$-edge cut $C = \{(2,10),(3,11),(4,9)\}$ separating $L = \{0,1,2,3,4\}$ ($|L| = 5$, odd), every perfect matching $M$ uses $1$ or $3$ edges of $C$; using all $3$ leaves $\{0,1\}$ unmatched since $(0,1) \notin E(G)$, so $|M \cap C| = 1$.
  - **Case 1 ($M \cap C = \{(4,9)\}$):** forces $(a,2), (b,3) \in M$ ($\{a,b\}=\{0,1\}$), forces $(10,11) \in M$ (if $(10,7) \in M$, then $11$ is forced to match with $8$, leaving $\{5,6\}$ unmatched since $(5,6) \notin E(G)$), and forces $(c,7), (d,8) \in M$ ($\{c,d\}=\{5,6\}$); all $4$ complements form single Hamilton $12$-cycles (explicit edge sequence at L64 verified).
  - **Case 2 ($M \cap C = \{(2,10)\}$):** forces $(a,3), (b,4) \in M$, $(11,8) \in M$, and $(c,7), (d,9) \in M$; all $4$ matchings avoid $\{e_1, e_2\}$ and all $4$ complements form single Hamilton $12$-cycles (explicit edge sequence at L71 verified).
  - **Case 3 ($M \cap C = \{(3,11)\}$):** automorphism $\sigma$ swapping $2 \leftrightarrow 3$, $7 \leftrightarrow 8$, $10 \leftrightarrow 11$ and fixing $0,1,4,5,6,9$ fixes $e_1, e_2$ and maps Case 2 bijectively to Case 3 ($4$ matchings avoiding $\{e_1, e_2\}$, all Hamilton $12$-cycles).
  - Total $12$ $2$-factors, all single Hamilton $12$-cycles ($t_0 = 1, t_1 = 0$ constant), so $G \in HU(3) \subset U(3) \subset SPU(3) \subset PU(3)$. Moreover, Cases 2–3 cover all $16$ edges of $H$ and Case 1 covers $\{e_1, e_2\}$, so both $G$ (`18/18`) and $H$ (`16/16`) are matching-covered. **100% airtight.**

---

## 3. Raw Verification Outputs

1. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/als-1002.1033-near-bipartite-pu3/verify.py` → **exit `0`** (`ALL CHECKS PASSED`); zero imports, external zero-float AST audit spotless.
2. **Independent clean-room `audit_als1002.py`:** `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_als1002.py` (direct brute-force enumeration of ALL $\binom{18}{12} = 18{,}564$ $12$-edge subsets without relying on $1$-factor complement equivalence) → **exit `0`**:
```text
[A1] 12v/18e simple 3-regular, exact PROOF.md neighborhoods, 3-vertex-connected & 3-edge-connected OK.
[A2] Girth == 4 (0 triangles across all 220 triples; 4-cycle (0,2,1,3,0) present) OK.
[A3] Near-bipartite (0/1-edge deletions non-bipartite; H=G-{e1,e2} bipartite on X|Y; C1/C2/C3 exact) OK.
[A4] Direct C(18,12)=18,564 brute-force 2-factors: exactly 12, ALL single Hamilton 12-cycles; PROOF.md Cases 1-3 + G/H matching-covered exact!
[A5] External zero-float AST check passed for verify.py and audit_als1002.py.
ALL AUDIT CHECKS PASSED
```

---

## 4. Non-Blocking Promotion-Time Polish

- **`PROOF.md` L61 (Case 1 wording):** The clause *"if $(10, 7) \in M$, then the remaining vertices $\{5, 6, 8\}$ cannot be matched because $(5, 6) \notin E(G)$"* omits vertex $11$ from the remaining set $\{5, 6, 8, 11\}$ (already clarified by the immediately following parenthetical). Optionally tighten to *"if $(10, 7) \in M$, then vertex $11$'s only remaining neighbor is $8$, forcing $(11, 8) \in M$ and leaving $\{5, 6\}$ unmatched because $(5, 6) \notin E(G)$"*.
