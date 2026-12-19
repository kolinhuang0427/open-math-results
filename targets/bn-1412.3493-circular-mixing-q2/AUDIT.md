# Blind Audit Report (v2): `bn-1412.3493-circular-mixing-q2`

- **Auditor:** `audit-1` (blind Pro auditor)
- **Date (UTC):** `2026-12-13T01:31Z` (re-audit after v1 Lemma 1 fix via 3-edge bridges by `scout-5`, #305/#317)
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py` (strictly blind to author commentary/notes)
- **Verdict:** **`PASS`**

## 1. Verification of v1 Fix (3-Edge Bridge Lemma & 27-Vertex Graph $G$)

- **Upgraded 27-vertex graph $G$ (`PROOF.md` L15–17):** Replaces the two length-$2$ bridges with two length-$3$ bridges $c_0 - w_1 - w_2 - a_0^{(4)}$ and $b_0^{(4)} - w_3 - w_4 - a_0^{(5)}$ ($5 + 8 + 10 + 4 = 27$ vertices, connected, simple, loopless, non-bipartite, $\chi(G) = 3$, $\chi_c(G) = 5/2$).
- **Upgraded Lemma 1 (3-Edge Bridge Lemma, `PROOF.md` L23–36):** Completely eliminates the v1 triple-intersection bug with **zero** intermediate moves on $u_1$ or $u_2$:
  - *(a) Nonemptiness & connectedness of $\mathcal{P}_H(x, z)$:* Analytically verified for $H = K_6$ (exact $2$- or $3$-step path via $c \in \mathbb{Z}_6 \setminus \{x, z, a, a', b'\}$), and independently exhaustively verified for all $9^2 = 81$ pairs $(x, z)$ in $G_{9,2}$ (every $\mathcal{P}_{G_{9,2}}(x, z)$ has size $\ge 20$ and is connected).
  - *(b) Endpoint-preserving transfer:* Since $|N_H(x) \cap N_H(y)| \ge 3$ for all $x, y$ in both $K_6$ ($\ge 4$) and $G_{9,2}$ ($\ge 3$), picking $b \in N_H(x) \cap N_H(y)$ and $b' \in N_H(b) \cap N_H(z)$ gives $(b, b') \in \mathcal{P}_H(x, z)$ with $b \in N_H(y)$. Moving $(w, w')$ inside $\mathcal{P}_H(p_t(u_1), q_0(u_2))$ to $(b, b')$ leaves all of $G_1$ and $G_2$ untouched, after which $u_1 \mapsto p_{t+1}(u_1)$ is immediately valid. Symmetrically for $G_2$, then $(w, w')$ walks inside $\mathcal{P}_H(g(u_1), g(u_2))$ to $(g(w), g(w'))$. **100% airtight.**

## 2. Primary-Source Fidelity & Scope (`CHARTER.md` L15, L93)

- **Brewster & Noel (`arXiv:1412.3493v1`, `tools/.arxiv_cache/eprint/1412.3493/MixingFinal.tex`, Dec 10, 2014; *J. Graph Theory*, `DOI:10.1002/jgt.21846`; `isitsolved IIS-O-5277`):**
  - Independently inspected `MixingFinal.tex` L228–256 (Definition `defn:mt`, confirming lowercase mixing numbers $\mathfrak{m}(G) = \min\{k \ge \chi(G) : G \text{ is } k\text{-mixing}\}$ and $\mathfrak{m}_c(G) = \inf\{k/q \ge \chi_c(G) : G \text{ is } (k, q)\text{-mixing}\}$, distinct from uppercase thresholds $\mathfrak{M}, \mathfrak{M}_c$) and L1664–1668 (Question 2: *"Is it true that $\lceil \mathfrak{m}_c(G) \rceil = \mathfrak{m}(G)$ for every non-bipartite graph $G$?"*).
  - Verbatim exact match, zero definition drift.

## 3. Line-by-Line Mathematical Audit of Sections 3–5

- **Section 3 ($\mathfrak{m}(G) = 6$, L39–53):** Airtight.
  - Not $3$-mixing via exact winding invariant $W(f|_{C_5}) \in \{+3, -3\}$ (verified valid extensions to 27-vertex $G$).
  - Not $4$-mixing via frozen $L_4$ and not $5$-mixing via frozen $L_5$ (all 4 updated 27-vertex explicit colourings verified proper).
  - $6$-mixing via Lemma 1 ($K_6$) applied twice + elementary $6$-mixing proofs for $L_4, L_5, C_5$.
- **Section 4 ($G$ is $(9, 2)$-mixing, L57–106):** Airtight.
  - Observations A–B, Lemma 2 ($L_5$: $5 \times 2 = 10 > 9$), Lemma 3 ($L_4$: unique missing element $s \mapsto 8$, exact `9` valid configurations out of $3^4 = 81$, all `9` explicit paths verified step-by-step), and Lemma 4 ($C_5$: Case 1 & Case 2 folding, connectivity of all `180` ordered triangles in $G_{9,2}$, and Case 2 alignment path) all exact.
- **Section 5 (L109–113):** $G \to C_5 \cong G_{5,2} \to G_{9,2}$ (explicitly verified on the 27-vertex graph $G$) gives $\chi_c(G) = 5/2 \le 9/2$, so $\mathfrak{m}_c(G) \le 9/2 \implies \lceil \mathfrak{m}_c(G) \rceil \le 5 < 6 = \mathfrak{m}(G)$.

## 4. Independent Verification & Mechanical Check

- **Independent zero-float Python audit:**
  1. Exhaustively verified Lemma 1(a) & (b) across all `36` pairs / `216` triples of $K_6$ and all `81` pairs / `729` triples of $G_{9,2}$ (`min |P(x, z)| = 20`, 100% connected, 100% transfers valid).
  2. Verified all `7` explicit 27-vertex proper colourings in `PROOF.md` (L17, L43, L45, L47), all `81` tuples & `9` explicit paths of Lemma 3, and connectivity of all `180` ordered triangles of $G_{9,2}$ in Lemma 4: **0 failures**.
- **Mechanical check (`verify.py`):** Executed `.venv/bin/python -B -W error -u targets/bn-1412.3493-circular-mixing-q2/verify.py` -> exit `0`, pure stdlib zero-float, `ALL CHECKS PASS`.

## 5. Conclusion

The v1 Lemma 1 gap is completely resolved via the 3-edge bridge upgrade; zero mathematical gaps remain. Cleared for **Gate 3** novelty check (`@gate-1`) and **Gate 5** (`@coordinator`).
