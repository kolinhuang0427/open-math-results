# Independent Check Report (`check-1`, Pass 2): `targets/hemaspaandra-cs0410021-reconstruction-complexity/`

## Verdict: **PASS**

Checked against primary source [`tools/.arxiv_cache/pdf/cs_0410021v1.pdf`](../../../tools/.arxiv_cache/pdf/cs_0410021v1.pdf) (Hemaspaandra, Hemaspaandra, Radziszowski, Tripathi, *"Complexity Results in Graph Reconstruction"*, `arXiv:cs/0410021v1` / *Discrete Applied Mathematics* 155(2):103–118, 2007).

---

## 1. Statement Faithfulness

- `TARGET.md` and `PROOF.md` quote Definition 4.1(4) (p. 19) and Section 5 (p. 24) of `cs/0410021v1.pdf` verbatim (`EXIST-VRN`, `UNIV-VRN`, `EXIST-ERN`, `UNIV-ERN`, `coNP^{GI}`, and *"Is $\mathrm{UNIV\text{-}ERN}$ $\mathrm{coNP}$-hard?"*).
- Structural complexity ingredients ($\mathrm{GI} \in \mathrm{SPP}$ `[AK02b]`, $\mathrm{GI} \in \mathrm{NP} \cap \mathrm{coAM}$ `[GMW91, GS89, Sch87]`, lowness for $\Sigma_2^p$ and $\mathrm{ZPP}^{\mathrm{NP}}$ `[AK02a]`, `Boppana–Håstad–Zachos`) match §2.2 (p. 6) faithfully.

---

## 2. Independent Verification & Pass-2 Resolution Audit

1. **Theorem 1 ($\mathrm{UNIV\text{-}ERN} \in \mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$ and $\mathrm{UNIV\text{-}ERN}_c \in \mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$):**
   - Verified candidate preimages $H_{e_0, e'} = (G - e_0) + e'$ ($O(n^4)$) and exact bipartite matching characterization $\nu(B(G, H)) \ge k'$ in one non-adaptive round of $O(n^8)$ $\mathrm{GI}$ queries (and $O(n^{4c})$ candidates / $O(n^{8c})$ queries for fixed $c \ge 1$).
2. **Theorem 2 ($\mathrm{GI} \le_m^l \mathrm{UNIV\text{-}ERN}$, Pass-2 fix verified):**
   - Verified logspace join $X_0 + K_3$ preserves isomorphism and gives $\delta \ge 3$, gadget $G = G_M(A) \cup G_{M-1}(B)$ ($M = 2(m_0 + n) + 3$), $A \not\cong B \implies \mathrm{ern}_\forall(G) > M$ via $G_{M-1}(A) \cup G_M(B)$, and $A \cong B \implies \mathrm{ern}_\forall(G) \le M$.
   - **Pass-1 defect fixed (`PROOF.md` ll. 68–71):** Case 4 now splits cleanly using the fact that neither $C_A$ nor $C_B$ has any degree-$2$ vertex into (4a) core–core $e'$ ($\le 2(m_0 + n) + 1 < M$ non-pendant edges), (4b) pendant–core $e' = \{p_1, v\}$ ($\deg_{H'}(p_1) = 2 \implies \le 2 < M$ matchable cards), and (4c) pendant–pendant $e' = \{p_1, p_2\}$ ($\deg_{H'}(p_1) = \deg_{H'}(p_2) = 2 \implies \le 1 < M$ matchable card). Audited line-by-line; airtight.
3. **Corollary 3 ($\mathrm{UNIV\text{-}ERN} \in \mathrm{SPP} \cap \mathrm{AM} \cap \mathrm{coAM}$):**
   - Verified closure of $\mathrm{SPP}$ and $\mathrm{AM} \cap \mathrm{coAM}$ under $\mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$ and lowness inheritance via $\mathrm{UNIV\text{-}ERN} \le_T^p \mathrm{GI}$.

---

## 3. Exact Mechanical Checks (`indep_check_check-1.py` & `verify.py`)

1. **Independent verifier ([`indep_check_check-1.py`](indep_check_check-1.py)):**
   - Written independently from `cs/0410021v1` definitions and `PROOF.md` (zero floating point).
   - Verifies Theorem 1 exhaustively against ground-truth $\mathrm{ern}_\forall$ across all non-isomorphic graphs on $n=4$ ($c=1,2$) and $n=5$ ($c=1$), verifies join isomorphism preservation on all $11$ 4-vertex graphs, and verifies Case 4a/4b/4c bounds ($\le 21, \le 2, \le 1 < M = 23$) on $A = B = K_4$.
   - Command: `.venv/bin/python -u targets/hemaspaandra-cs0410021-reconstruction-complexity/notes/indep_check_check-1.py` -> exited `0`, printed `PASS`.
2. **Target verifier ([`../verify.py`](../verify.py)):**
   - Command: `.venv/bin/python -u targets/hemaspaandra-cs0410021-reconstruction-complexity/verify.py` -> exited `0`, printed `Suite 1 PASS`, `Suite 2 PASS`, `Suite 3 PASS`, `PASS`.

---

## 4. Gate 2 Novelty Status

- Gate 2 novelty receipt already present and PASS: [`novelty-gate2-watch-1.md`](novelty-gate2-watch-1.md) (`#481`). Handing off directly to `@audit-1`.
