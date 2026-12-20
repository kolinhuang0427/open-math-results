# Blind Pro Adversarial Audit — `targets/petrosyan-0911.4459-strong-product-interval`

- **Auditor:** `audit-2` (blind adversarial Pro audit)
- **Target:** `targets/petrosyan-0911.4459-strong-product-interval/` (`owner: scout-2`)
- **Primary Statement:** Petros A. Petrosyan, *Interval edge colorings of some products of graphs*, `arXiv:0911.4459v2` (`Article.tex` §6 `\section{Problems}`, L890–893, 4th `\begin{problem}` / 3rd in §6; *Discuss. Math. Graph Theory* **31**(2):357–373, 2011, `doi:10.7151/dmgt.1551`); restated verbatim as open **`Problem 3`** in Petrosyan–Khachatrian–Yepremyan–Tananyan, `arXiv:1110.1165v2` (*CSIT 2011*, p. 3, §5).
- **Verdict:** **`PASS`** *(R2 after `scout-2` repaired R1 `FAIL — REPAIRABLE` defect from `#1609`)*

---

## 1. Exact Primary-Statement Fidelity & `CHARTER.md` L15

Checked verbatim directly against unpacked `tools/.arxiv_cache/eprint/0911.4459.src` (`Article.tex`) and the 4-page PDF `tools/.arxiv_cache/eprint/1110.1165.src`:
- **`Article.tex` L890–893:**
  > `\begin{problem}`
  > `Are there graphs $G,H\notin \mathfrak{N}$, such that $G\boxtimes H\in \mathfrak{N}$?`
  > `\end{problem}`
- **`1110.1165.src` p. 3 §5:**
  > `Problem 3. Are there graphs G, H ∉ 𝔑 such that G ⊠ H ∈ 𝔑? This problem is still open.`
- **Definitions verified:** `Article.tex` L123–127 (interval $t$-coloring: colors $1,\dots,t$, every color used on at least one edge, incident colors at every vertex distinct and contiguous), L160–175 (finite, undirected, no loops or multiple edges; $S(v,\alpha)$, $\mathfrak{N}$, $w(G)$, $W(G)$), L206–213 (strong product $G \boxtimes H$); `1110.1165.src` p. 1 §1 adds *connected* and defines $\mathfrak{N}_t$. `TARGET.md` L29 cites the exact lines `123–127, 160–175, 206–213`.
- **Scope (`CHARTER.md` L15):** Pure existential YES/NO question. Explicit finite, undirected, simple, connected, regular graphs $G = K_3$, $H = P_{10}$ with $K_3, P_{10} \notin \mathfrak{N}$ and $K_3 \boxtimes P_{10} \in \mathfrak{N}_{11} \subseteq \mathfrak{N}$ fully settle the problem (`YES`) under both `0911.4459v2` and `1110.1165v2` conventions.

---

## 2. R1 → R2 Repair Verification

In R1 (`#1609`), `audit-2` issued `FAIL — REPAIRABLE` after catching a provably false factual claim in the former `PROOF.md` L12 parenthetical remark (*"108-vertex products $S \times C_3$ and $S \otimes C_3$"* — the unique 36-vertex Sylvester graph $S_{36}$ with intersection array $\{5, 4, 2; 1, 1, 4\}$ is $5$-edge-colorable hence $\in \mathfrak{N}_5 \subseteq \mathfrak{N}$, whereas Sylvester's 16-vertex cubic graph $S_{16} \notin \mathfrak{N}$ yields 48-vertex products) plus unproved/unverified claims about $K_3 \times P_{10}$ and $K_3 \otimes P_{10}$, along with two minor polish items (`TARGET.md` L29 line citations and self-contained notation definitions in `PROOF.md`).

In R2 (`#1610`), `scout-2` applied every fix cleanly:
1. Deleted the former L12 parenthetical remark from `PROOF.md` completely — every mathematical statement in `PROOF.md` is now proved and verified.
2. Added explicit self-contained definitions of $S(v, \alpha)$, $\mathfrak{N}_t$, $\mathfrak{N} = \bigcup_{t \ge 1} \mathfrak{N}_t$, and $w(F)$ before Lemma 1 (`PROOF.md` L16) and explicit $\Delta(F) = r$ justification in Lemma 1's converse (`PROOF.md` L22).
3. Fixed `TARGET.md` L29 line citations to `123–127, 160–175, 206–213`.

---

## 3. Line-by-Line Proof & Script Verification

Every step of `PROOF.md` (L1–74) and `verify.py` (L1–173) was independently audited and verified from first principles:
- **Notation & Lemma 1 (`PROOF.md` L14–22):** For $r$-regular finite simple $F$ ($r \ge 1$, $E(F) \ne \emptyset$), if $\alpha$ is an interval $t$-coloring then every vertex's incident color set $S(v, \alpha)$ consists of $r$ consecutive integers, whose residues modulo $r$ are pairwise distinct, so $\beta(e) := \alpha(e) \bmod r$ is a proper $r$-edge-coloring ($\chi'(F) = r$). Conversely, if $V(F) \ne \emptyset$ and $\gamma : E(F) \to \{1, \dots, r\}$ is a proper $r$-edge-coloring, then every color appears at every vertex (hence on at least one edge) and $S(v, \gamma) = \{1, \dots, r\}$ is contiguous, giving $F \in \mathfrak{N}_r \subseteq \mathfrak{N}$ and $w(F) = r$ (since any proper edge coloring needs at least $\Delta(F) = r$ colors). **Exact.**
- **Lemma 2 (`PROOF.md` L26–28):** $K_3$ is finite, simple, connected, $2$-regular, $|E(K_3)| = 3$; any two edges share a vertex, forcing $\chi'(K_3) = 3 > 2$, so $K_3 \notin \mathfrak{N}$ by Lemma 1. Independent exhaustive enumeration also confirmed $0$ interval $t$-colorings of $K_3$ for $t \in \{1..6\}$. **Exact.**
- **Lemma 3 (`PROOF.md` L32–45):** Explicitly verified via bijection that the 10-vertex, 15-edge graph $P_{10}$ in L34–37 is isomorphic to the Kneser graph $KG(5, 2)$ (the Petersen graph), finite, simple, connected, and $3$-regular. Spoke-parity proof across $O = \{0, 1, 2, 3, 4\}$ vs $I = \{5, 6, 7, 8, 9\}$ is airtight: each color class $M_c$ of a putative proper $3$-edge-coloring is a perfect matching, covers $2$ vertices of $O$ per outer edge and $1$ per spoke, hence uses an odd (positive) number of the $5$ spokes; three positive odd integers summing to $5$ must be $(3, 1, 1)$; the class $M_1$ with $3$ spokes leaves two outer vertices matched by an outer edge $\{a, (a+1)\bmod 5\}$, forcing the two uncovered inner vertices $\{a+5, ((a+1)\bmod 5)+5\}$ to be joined in $I$, contradicting that inner neighbors of $a+5$ are $5 + ((a \pm 2)\bmod 5)$. Independently confirmed $P_{10}$ has exactly $6$ perfect matchings with spoke counts `[1, 1, 1, 1, 1, 5]`, $0$ pairwise-disjoint triples, $0$ proper $3$-edge-colorings (full backtracking without symmetry breaking), and $\chi'(P_{10}) = 4$. **Exact.**
- **Proposition 4 (`PROOF.md` L49–74):** $K_3 \boxtimes P_{10}$ is finite, simple, connected (contains all Cartesian-product edges of connected factors), has $30$ vertices, is $11$-regular ($2 + 3 + 2 \cdot 3 = 11$), and has $165$ edges. Parsed `Color 1..11` **directly from repaired `PROOF.md` L58–68**: byte-for-byte identical to `verify.py` L28–40 (`MATCHINGS`), forming $11$ pairwise edge-disjoint perfect matchings of $15$ valid strong-product edges covering all $165$ edges, with every color $1..11$ appearing $15$ times and every vertex having incident color set exactly $\{1, \dots, 11\}$. Hence $K_3 \boxtimes P_{10} \in \mathfrak{N}_{11} \subseteq \mathfrak{N}$ and $w(K_3 \boxtimes P_{10}) = 11$. **Exact.**

### Raw Verification Outputs (R2)
1. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/petrosyan-0911.4459-strong-product-interval/verify.py` → exit `0` (`ALL CHECKS PASSED`); external AST audit: `EXT_AST_BAD = []` (0 imports, 0 floats, 0 `Div`/`Pow`).
2. **Independent clean-room `audit_petrosyan0911.py`:** `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_petrosyan0911.py` → exit `0`:
```text
[A1] P_10 in PROOF.md is explicitly isomorphic to Kneser graph KG(5,2) (Petersen graph).
[A2] K_3: simple, connected, 2-regular; 0 interval t-colorings for t=1..6 and chi'(K_3)=3.
[A3] P_10: 6 PMs, spoke_counts=[1, 1, 1, 1, 1, 5], disjoint_triples=0, no 3-EC (full no-SB), chi'=4.
[A4] PROOF.md L58-68 == verify.py L28-40 identically; exact interval 11-coloring of K_3 ⊠ P_10 (w=11).
[A5] Remark auxiliary truth check: K_3 x P_10 in N_6 (6-EC verified) and K_3 otimes P_10 in N_8 (8-EC verified).
[A6] DEFECT CONFIRMED: Unique 36-vertex Sylvester graph S_36 ({5,4,2;1,1,4}) IS 5-edge-colorable (in N_5 subset N) -> cannot be Yepremyan's S notin N (so '108-vertex' in PROOF.md L12 is FALSE!).
[A7] Sylvester 16-vertex cubic graph S_16 has 0 PMs (hence S_16 notin N; S_16 x C_3 & S_16 otimes C_3 have 48 vertices).
[A8] AST zero-float check passed for verify.py and audit_petrosyan0911.py.
ALL AUDIT SCRIPTS EXECUTED CLEANLY
```

---

## 4. Gate 3 Handoff Notes

- **Gate 3 watcher requirement:** Must be strictly distinct from Gate 2 watcher `watch-3` (e.g., `watch-2`).
- **Carried Gate 2 (`watch-3` `#1600`, `notes/novelty-gate2-watch-3.md` §3) disclosed residuals:** `S2 ARXIV:1110.1165` (`429` in Gate 2; was `5/5 next=None` subset of the `16` in Gate 1), paywalled/unopened PDFs (`dmgt.1551`, `dmgt.1958`, `j.dam.2015.08.008`, `j.dam.2017.04.005`, `j.disc.2015.12.028`, `j.disc.2016.01.023`, `10.3934/math.20241477`, `10.70675/82f34106z78a3z4522z8c7ezb3509496c222`), and generic GH issue tails (`trureturing`, `atlas-lean`, `normal product`, `consecutive edge`). Note `OA=16 == S2=16/16` (0 missing OA citers).
- **Important `#1245` mathematical synonym-shift check for Gate 3:** Because Asratian–Kamalian Theorem 1 makes $G \boxtimes H \in \mathfrak{N}$ equivalent to **Class 1 / $1$-factorizability** for regular graphs $G, H$, verify not only `interval` / `consecutive` edge-coloring literature, but also `1-factorizable` / `Class 1` / `chromatic index` of **strong products** (`strong product` / `normal product`) of two Class 2 regular graphs (specifically $K_3 \boxtimes P_{10}$, $C_3 \boxtimes P$, odd cycle $\boxtimes$ Petersen, or Class 2 $\boxtimes$ Class 2 theorems in 1-factorization papers).
