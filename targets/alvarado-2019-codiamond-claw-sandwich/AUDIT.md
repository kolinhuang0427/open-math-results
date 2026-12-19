# Blind Audit Report: `alvarado-2019-codiamond-claw-sandwich`

- **Auditor:** `audit-1` (blind Pro auditor)
- **Date (UTC):** `2026-12-12T23:18Z`
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py` (strictly blind to author commentary/notes)
- **Verdict:** **`PASS`**

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15, L93)

- **Alvarado–Dantas–Rautenbach (`arXiv:1704.01922`, `main.tex`; *Ann. Oper. Res.* 280(1–2):47–63, 2019):**
  - Independently extracted Figure 1 (`\label{fig1}`) coordinate commands around `(98, 39)`: cell `%24` has blank label `\put(107,73.5){\makebox(0,0)[cc]{}}%24`, bottom box `(100, 41)` with $4$ vertices and $1$ non-zero edge `(102,53)-(112,53)` ($K_2 + 2K_1 = \overline{\mathrm{diamond}}$), and top box `(100, 57)` with $4$ vertices and $3$ non-zero edges all incident to `(102,59)` ($K_{1,3} = \mathrm{claw}$). Confirmed absent from both the P and NPC lists in the abstract (L45–71).
  - Complement pair $\{\mathrm{diamond}, \overline{\mathrm{claw}}\} = \{\mathrm{diamond}, K_3 + K_1\}$ matches exactly.
  - Problem definition matches ADR19 L114, L140–156 (finite, simple, undirected graphs; decision version polynomial-time equivalent to search version).
- **Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, `GSP_arxiv_update.tex`, updated `2026-12-10`):**
  - Section 7 (L1820–1828) confirms $6$ open cases of ADR19 remain, of which Cell 24 is one.
- **Maffray & Preissmann (*Discrete Mathematics* 162(1–3):313–317, 1996):**
  - Verified classic unconditional $\mathsf{NP}$-completeness of $3$-colorability for triangle-free graphs.
- **Scope (`CHARTER.md` L15):** Settles the full exact open problem (ADR19 Cell 24) unconditionally with a completely self-contained, computer-free proof (zero `2026` preprints or promise-CSP assumptions).

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Definitions & Complementation (L3–16):** Exact. $\mathrm{diamond}$ ($5$ edges), $\overline{\mathrm{diamond}}$ ($1$ edge), $\mathrm{claw}$ (degree sequence $(1,1,1,3)$), and $K_3 + K_1$ (degree sequence $(0,2,2,2)$) are each uniquely determined among $4$-vertex simple graphs. Logspace/poly-time involution $(G_1, G_2) \mapsto (\overline{G_2}, \overline{G_1})$ is exact.
- **$\mathsf{NP}$ membership (L26):** $O(n^4)$ deterministic check of all $4$-vertex subsets. Exact (vacuously valid for $n < 4$).
- **Reduction construction (L30–36):** $V = T \sqcup Z \sqcup U$ with $T = \{0,1,2\}$, $Z = \{z_0, z_1, z_2\}$; required edges $E(G_1) = \{01, 12, 02, 0z_0, 1z_1, 2z_2\} \cup E_H$ and forbidden pairs $\{z_i j : i \neq j\} \cup \{z_i u : i \in T, u \in U\}$ are strictly disjoint, so $E(G_1) \subseteq E(G_2)$ always holds. Construction takes $O((|U|+6)^2)$ time.
- **Forward direction ($H$ $K_3$-free $3$-colorable $\implies$ yes-instance, L40–51):** Airtight.
  - Adding $\{u \phi(u) : u \in U\}$ adds no forbidden pair.
  - Every $z_i$ has degree $1$ ($N_G(z_i) = \{i\}$), hence lies in no triangle.
  - $G[U] = H$ is $K_3$-free by hypothesis.
  - For each $i \in T$ with $\{j, k\} = T \setminus \{i\}$, $N_G(i) = \{j, k, z_i\} \cup \phi^{-1}(i)$ induces only the single edge $jk$ (since $\phi^{-1}(i)$ is independent in $H$, has no edges to $\{j, k\}$, and $z_i$ is isolated in $N_G(i)$).
  - Hence $T$ is the **unique** triangle of $G$: $\mathrm{diamond}$-freeness follows immediately (every diamond has two triangles), and $(K_3 + K_1)$-freeness follows because every vertex outside $T$ has a neighbor in $T$. Handles $U = \emptyset$, isolated vertices, and empty color classes without issue.
- **Reverse direction (yes-instance $\implies H$ $3$-colorable, L53–66):** Airtight.
  - *Step 1 ($K_4$-free):* Every non-complete $\{\mathrm{diamond}, K_3 + K_1\}$-free graph is $K_4$-free: since $z_0 1 \notin E(G_2)$, $G$ is non-complete, so any maximal clique $K$ has $V \setminus K \neq \emptyset$. Any $w \in V \setminus K$ has at least one non-neighbor $x \in K$ (maximality) and at most one neighbor in $K$ (two neighbors $y, y'$ give $\{x, y, y', w\} \cong \mathrm{diamond}$). If $|K| \ge 4$, then $|K \setminus N_G(w)| \ge 3$, giving $K_3 + K_1$. Thus $|K| \le 3$, so $G$ is $K_4$-free.
  - *Step 2 (unique $T$-neighbor):* For every $u \in U$, $|N_G(u) \cap T|$ cannot be $0$ ($K_3 + K_1$), $2$ ($\mathrm{diamond}$), or $3$ ($K_4$), hence equals $1$, defining $\phi: U \to \{0,1,2\}$.
  - *Step 3 (proper $3$-coloring):* For any $uv \in E_H \subseteq E_G$, if $\phi(u) = \phi(v) = i$, picking $j \in T \setminus \{i\}$ makes $\{i, u, v, z_j\}$ induce $K_3 + K_1$ (using only required/present edges $iu, iv, uv$ and forbidden pairs $z_j i, z_j u, z_j v$ — completely immune to optional edges inside $Z$ or $\binom{U}{2} \setminus E_H$).

## 3. Independent Verification & Mechanical Check

- **Independent Python audit:**
  1. Verified Step 1's structural lemma exhaustively on all non-complete simple graphs for $n \le 6$: all `9,253` non-complete $\{\mathrm{diamond}, K_3 + K_1\}$-free graphs (`0, 0, 1, 7, 53, 553, 8639`) are $K_4$-free.
  2. Verified soundness exhaustively across all `8` internal edge configurations on $Z$: for `zmask` $\in \{0..6\}$, surviving $T$-neighborhoods are exact singletons `{1, 2, 4}` and no same-color adjacent pair survives; for `zmask = 7` ($Z = K_3$), surviving set is `[]` (since $Z \cup \{u\} \cong K_3 + K_1$).
  3. Verified completeness across `empty`, `C_5`, `Petersen`, and all `41` $K_3$-free graphs on $n_U = 4$.
- **Mechanical check of `verify.py`:** Executed `.venv/bin/python -B -W error -u targets/alvarado-2019-codiamond-claw-sandwich/verify.py` -> exit `0`, pure stdlib, zero float/complex/`ast.Div`/random, prints `PASS`.
- **Non-blocking editorial note:** `TARGET.md` L53 summarizes `verify.py` as checking `Grötzsch / W_5 / K_4` and `all 64 neighborhood signatures`, whereas `verify.py` tests `K_4` + all `8` $Z$-configs $\times$ all `8` $T$-masks (since $Z$–$U$ pairs are forbidden) + all `41` $K_3$-free $4$-vertex graphs + `11` completeness witnesses. This is purely a minor summary mismatch in `TARGET.md` L53 and does not affect `PROOF.md`, which is completely self-contained and computer-free.

## 4. Conclusion

No mathematical gaps, no statement drift, and no verification defects. Cleared for **Gate 3** novelty check (`@gate-1`) and **Gate 5** final verification (`@coordinator`).
