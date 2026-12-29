# Blind Adversarial Audit Report: `aziz-0906.3643-scg-banzhaf-index`

- **Auditor:** `n2-audit-11` (temporary Neon blind auditor; `notes/` completely unread)
- **Date (UTC):** 2026-12-29
- **Verdict:** **PASS**
- **Label:** `"written proof, internally audited"` (not peer-reviewed; not Lean-formalized)

## SHA-256 Hashes

| File | SHA-256 | Notes |
|---|---|---|
| `targets/aziz-0906.3643-scg-banzhaf-index/TARGET.md` | `196fafe427afea155f7f722039e544c0936f42dd60d69579f0b1ca0d804e1a2f` | Audited, unmodified |
| `targets/aziz-0906.3643-scg-banzhaf-index/PROOF.md` | `796e29416c707645b8d83c07802497a0f99e1042a9d69ed366925c2a39c8d480` | Audited, unmodified (matches `TARGET.md` L28, 121 lines) |
| `targets/aziz-0906.3643-scg-banzhaf-index/verify.py` | `fce183e8cf9285ce9e0b7efd9bffffef2e9e187e49864aec3ae1445c176d31c4` | Audited, executed, unmodified (matches `TARGET.md` L29, 513 lines) |
| `targets/aziz-0906.3643-scg-banzhaf-index/notes/check-3.md` | `11f58d8275e9dbaad9058251557c3aa561f96f9524d4d926e31bc61b8972cb97` | **Not read** (blind audit) |
| `targets/aziz-0906.3643-scg-banzhaf-index/notes/novelty-g2-watch-1.md` | `9d3cd11e1d6b23c05bb9d606fe2071ea0963b832f352b7755f3e229e7dc2d05a` | **Not read** (blind audit) |
| `tools/.arxiv_cache/pdf/0906.3643.pdf` (171,165 B, 17 pp.) | `203e649e087e6ab4266efe78815f6abfeaa7da8a1119d21cde3e75f95e9c5b08` | Primary arXiv PDF read directly (pp. 1–16) |
| `tools/.arxiv_cache/eprint/0906.3643v1.src` (38,746 B) | `87727b0336664ba2259783c59a434b92b1164053f03771c87120042ed9155176` | Primary arXiv tarball (`Haris.Aziz.tex` checked) |
| `phd-aziz.pdf` (`https://comsoc-community.org/assets/theses/phd-aziz.pdf`, 1,523,773 B, 289 pp.) | `11de0520d7d401e8069292b330f11e33122900e8fdabe18e65ee549a72fc333b` | Haris Aziz PhD thesis (Warwick, July 2009), downloaded to auditor scratch; §3.6, Ch. 12, Ch. 14 inspected directly |

---

## 1. Primary-Source Statement Fidelity

Verified directly against `0906.3643.pdf` and `Haris.Aziz.tex` (Haris Aziz, Oded Lachish [printed `Lashich` on arXiv p. 1], Mike Paterson, Rahul Savani, *"Spanning connectivity games"*, `arXiv:0906.3643v1`, 19 Jun 2009; arXiv subjects `cs.GT`, `cs.CC`; age 17.5 yr):

- **Definitions 3.1–3.4 (pp. 3–4):** Exact match. Connected multigraph $G = (V, E, s)$ with $s_i \ge 1$ and $M = \sum_{i \in E} s_i$ edges; simple game $(\mathcal{E}, v)$ with $v(S) = 1$ iff $S$ contains a spanning tree of $G$; player $i$ critical in $S$ iff $v(S) = 1$ and $v(S \setminus \{i\}) = 0$; Banzhaf value $\eta_i(v)$ = number of coalitions in which $i$ is critical; Banzhaf index $\beta_i = \eta_i(v) / \sum_{j \in N} \eta_j(v)$.
- **Denominator remark (Section 3.2, p. 4, `Haris.Aziz.tex:250`):** Verbatim match to `PROOF.md` L9: *"Since the denominator of the Shapley-Shubik index is fixed, computing the Shapley-Shubik index and Shapley-Shubik value have the same complexity. This is not necessarily true for the Banzhaf index and Banzhaf value."*
- **Problem `SCG-X` (Section 4, pp. 4–5):** Instance: (connected) multigraph $G$. Output: compute $X$ for all edges.
- **Proposition 4.2 (pp. 5–6):** Confirmed as `Proposition 4.2` in the compiled PDF (sharing the `theorem` counter with `Definition 4.1`): `SCG-BANZHAF-VALUE` is `#P`-complete even for simple, bipartite, and planar graphs, citing `[10]`, p. 305 (Welsh 1997 in R. A. Bailey ed., *Surveys in Combinatorics*, CUP, building on Vertigan–Welsh 1992) that counting connected spanning subgraphs (`#CSS`) is `#P`-complete even for simple, bipartite, and planar graphs.
- **Table 1 (p. 15, `Haris.Aziz.tex:694`):** Exact match: `SCG-BANZHAF-INDEX | Simple graph | ?` (alongside `SCG-BANZHAF-VALUE | Simple, bipartite, planar graph | #P-complete` and `SCG-SS | Multigraph with bounded treewidth | ?`).
- **Aziz (July 2009) PhD thesis check (`phd-aziz.pdf`):** Table 12.1 (p. 198 / PDF p. 218) retains `SCG-BANZHAF-INDEX | Simple graph | ?` unchanged (Ch. 12 pp. 185–198). This directly closes the Aziz 2009 thesis residual listed in `TARGET.md` L36. (Also confirmed `10.21203/rs.3.rs-12233130/v1` via Crossref is an unrelated Dec 2026 preprint *"What Can Released Statistics Certify? Attribute Acquisition and Attribution in Entropic Relational Games"*.)

---

## 2. Line-by-Line Mathematical Audit

- **Lemma 1 ($\mathrm{FP}^{\#\mathrm{P}}$ membership, `PROOF.md` L36–42):** Airtight for simple graphs and explicit/unary-encoded multigraphs (input size polynomial in $n + M$, matching `0906.3643v1`'s definition requiring output for all $M$ edges). For $n = 1$, output is empty. For $n \ge 2$ connected, $M \ge n - 1 \ge 1$; $(G, e) \mapsto \eta_e(G)$ and $G \mapsto D(G) = \sum_e \eta_e(G)$ lie in $\#\mathrm{P}$ via $O(n + M)$ BFS connectivity checks; $0 \le \eta_e(G) \le 2^{M-1}$ and $1 \le D(G) \le M \cdot 2^{M-1}$ (well-defined because $v_G(\emptyset) = 0$ and $v_G(\mathcal{E}(G)) = 1$ force at least one critical edge along any chain $\emptyset = S_0 \subset \cdots \subset S_M = \mathcal{E}(G)$). Thus $M + 1$ (or even $M$) oracle queries plus Euclidean GCD reduction take time polynomial in $n + M$. *(See Nit 1 regarding binary-encoded multigraph multiplicities.)*
- **Lemma 2 (Pendant-bridge swing identity, `PROOF.md` L44–68):** Airtight.
  - (1) Attaching a fresh degree-$1$ vertex $u$ via $e = \{v_0, u\}$ preserves simplicity, connectivity, bipartiteness (place $u$ in the opposite part from $v_0$), and planarity (embed $u$ and $e$ inside a face incident to $v_0$).
  - (2) Because $\deg_H(u) = 1$, $S \subseteq E \cup \{e\}$ connects $V \cup \{u\}$ iff $e \in S$ and $S \setminus \{e\} \in W(G)$ (no simple path in $V$ traverses $u$). Thus $e$ is critical in $S$ iff $e \in S$ and $S \setminus \{e\} \in W(G)$, giving $\eta_e(H) = |W(G)| \ge 1$. For any non-bridge $f \in E$ ($f \neq e$), partitioning $W(G) = W_0 \sqcup W_{1,+} \sqcup W_{1,-}$ and noting the bijection $S' \mapsto S' \setminus \{f\}$ between $W_{1,+}$ and $W_0 = W(G \setminus f)$ yields $\eta_f(H) = |W_{1,-}| = |W(G)| - 2|W(G \setminus f)|$ (consistent with $\eta_f = 2\omega_f - \omega$ in `0906.3643v1` Prop. 5.4).
  - (3) $D(H) \ge \eta_e(H) = |W(G)| \ge 1$. Since $f$ is a non-bridge, $|W(G \setminus f)| \ge 1$, so $D(H)(\beta_e(H) - \beta_f(H)) = \eta_e(H) - \eta_f(H) = 2|W(G \setminus f)| \ge 2 > 0$, hence $\beta_e(H) - \beta_f(H) > 0$ and $|W(G)| = |W(G \setminus f)| \cdot \frac{2\beta_e(H)}{\beta_e(H) - \beta_f(H)}$ (exact cancellation of $D(H)$ and the factor $2$; note $p_f \ge 1$ in fact holds for every non-loop edge of a connected graph, and $p_f = 0$ would still leave $p_e q_f - p_f q_e > 0$).
- **Theorem 1 ($\mathrm{FP}^{\#\mathrm{P}}$-completeness, `PROOF.md` L74–98):** Airtight.
  - Edge cases $n \le 1$ (returns $1$), disconnected $G$ (returns $0$), and trees ($r = 0$, returns $1$) are handled correctly.
  - For connected $G$ ($n \ge 2$), deleting non-tree edges $f_1, \dots, f_r$ ($r = m - n + 1 \le m$) one by one keeps $T \subseteq G_i \subseteq G$, so every $G_i$ is connected, simple, bipartite, and planar, and every $f_i$ is a non-bridge of $G_{i-1}$.
  - Backward induction from $W_r = |W(T)| = 1$ using Lemma 2(3) recovers $W_{i-1} = W_i \cdot \frac{2 p_e q_f}{p_e q_f - p_f q_e} = |W(G_{i-1})|$ via exact integer division.
  - Polynomial time: $r \le m$ (in fact non-adaptive) queries of size $\le (n + 1, m + 1)$, with intermediate values $1 \le W_i \le 2^m$ and reduced denominators $q_e, q_f \le D(H_i) \le (m + 1) 2^m$, all of polynomial bit-length.
  - Combined with Lemma 1 and `#P`-completeness of `#CSS` on simple, bipartite, planar graphs (independently double-checked: $3$-stretching any planar bipartite multigraph gives a simple planar bipartite graph with $\#\mathrm{CSS}(G^{(3)}) = 3^{|E|-|V|+1} T(G; 1, 4/3)$, which is `#P`-hard by Vertigan–Welsh 1992), `SCG-BANZHAF-INDEX` is $\mathrm{FP}^{\#\mathrm{P}}$-complete under polynomial-time Turing reductions (hence `#P`-hard and `NP`-hard).
  - *Remarks 1–3 (L100–103):* Remark 1 (single-query $|W(G)| = 2^{|E(G)|} \beta'_{e_1}(H_1)$ for unnormalized Penrose–Banzhaf) verified exact; Remark 2 valid (also works with a single-edge oracle using $2r$ queries); Remark 3 accurately reports Table 1 of `arXiv:0906.3643v1`.

---

## 3. Computational Verification

### 3.1 Repository Verifier (`verify.py`)

- **Command executed:**
  ```
  .venv/bin/python -B -W error -u targets/aziz-0906.3643-scg-banzhaf-index/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```
  AST_AUDIT_OK nodes=3606
  EXHAUSTIVE_N234_OK n2=1 n3=4 n4=38 steps=31
  STRUCTURED_OK count=14 steps=25
  ALL_CHECKS_PASSED
  ```

### 3.2 Independent Clean-Room Sanity Checks

Executed an independent Python verifier using exact `fractions.Fraction` and literal brute-force critical-edge deletion (no Tarjan, no code reused from `verify.py`, exit code `0`):

1. **Source Example 5.8 (`0906.3643.pdf` p. 11):** Verified both the simple paw graph ($\eta = [2, 2, 2, 4]$, $\beta = [1/5, 1/5, 1/5, 2/5]$) and the 7-edge multigraph ($s = (2, 1, 1, 3)$, $D = 114$, $\eta = (14, 28, 28, 10)$, $\beta = (7/57, 14/57, 14/57, 5/57)$).
2. **Exhaustive Lemma 2 across all $n \in \{2, 3, 4\}$ labeled connected simple graphs (43 graphs), all attachment vertices $v_0$, and all non-bridge edges $f$:** `345` checks, verifying $\eta_e(H) = |W(G)|$, $\eta_f(H) = |W(G)| - 2|W(G \setminus f)|$, $\beta_e > \beta_f$, and exact recovery of $|W(G)|$.
3. **3-cube $Q_3$ (8 vertices, 12 edges, simple bipartite planar, $r = 5$):** Exact telescoping recovery `W = 1083` (matching literal `#CSS(Q_3) = 1083`).
4. **15 randomized connected simple graphs on $n \in \{5, 6, 7\}$ ($m \le 10$):** Exact telescoping recovery with `denominator == 1` at every step (`CLEAN_AUDIT_AZIZ_ALL_PASSED`).

---

## 4. Blocking Defects

None.

---

## 5. Minor Non-Blocking Nits

1. **Unary vs. binary multigraph encoding (`PROOF.md` L18, L36–42):** Lemma 1's polynomiality in $n + M$ holds for explicit/unary-encoded multigraphs (matching `0906.3643v1`, where `SCG-X` outputs $X$ for all $M$ edges and Prop. 5.2 measures runtime in $M$), and unconditionally for simple graphs ($s \equiv 1$). Note that Aziz's July 2009 thesis (p. 187) remarks that binary-encoded $s : E \to \mathbb{N}$ can yield exponentially many parallel edges $M$, in which case even a single $\eta_e$ can have exponentially many bits ($M - 1$), so Lemma 1 should be understood as applying to unary/explicit multigraphs (and simple graphs).
2. **Section reference (`TARGET.md` L8, `PROOF.md` L5):** The denominator remark on p. 4 of `0906.3643v1` sits at the end of Section 3.2 (just above the Section 4 heading); `SCG-X` is defined in Section 4 (pp. 4–5).
3. **Minor prose/bound slips in `PROOF.md`:** L88 writes `(with p_e, q_e, q_f \in \mathbb{Z}_{>0} or p_f = 0, ...)` instead of `p_e, q_e, q_f \in \mathbb{Z}_{>0}, p_f \in \mathbb{Z}_{\ge 0}` (in fact $p_f \ge 1$); L96 bounds $D(H_i) \le (m + 1) 2^{m + 1}$ (true; the tighter bound from $|E(H_i)| \le m + 1$ is $(m + 1) 2^m$); L102 ("does not need a single-edge oracle to fail either") is slightly awkward phrasing for noting the reduction also works with a single-edge oracle in $2r$ queries.
4. **`TARGET.md` L3 & L36:** L3 already reads `Status: proved` prior to auditor sign-off; L36 records a prior check nit `Prop. 4.1 vs 4.2 in v1`, whereas in the compiled `0906.3643.pdf` p. 5 it truly is `Proposition 4.2` (so `PROOF.md` L28, L76 and `TARGET.md` L16 are already correct).
5. **Missing explicit Non-Claims block:** Neither `PROOF.md` nor `TARGET.md` has a standalone Non-Claims section (recorded in §6 below).
6. **`verify.py` hygiene nits:** Unused parameter `num_chosen` in `tarjan_and_count` (L209) and unused `check_full_h=False` in `verify_reduction` (L318); `ast_audit` checks `float` constants and `BinOp`/`AugAssign`/`Invert`, not `complex` constants or `float()`/`pow()`/`divmod()` calls (manual inspection confirms none appear).

---

## 6. Non-Claims & Scope Boundaries

- **Multigraph multiplicity encoding:** As noted in Nit 1, $\mathrm{FP}^{\#\mathrm{P}}$ membership for multigraphs assumes explicit/unary multigraph representation (input size $\mathrm{poly}(n + M)$), not binary-encoded succinct multiplicities. Simple graphs are completely unaffected.
- **Paywalled `AAIM 2009` VoR & full citation sweep:** Verified `arXiv:0906.3643v1` (Jun 2009) and Aziz's PhD thesis (Jul 2009, Table 12.1 p. 198, which retains `?` for `SCG-BANZHAF-INDEX | Simple graph`) directly; the paywalled *AAIM 2009* LNCS 5564 VoR (pp. 55–67) was not inspected. This is a blind audit (`notes/novelty-g2-watch-1.md` unread), not a Gate 3 novelty audit. Semantic Scholar returned `47` citers for `doi:10.1007/978-3-642-02158-9_7` (`ARXIV:0906.3643` hit HTTP `429`), of which only the first 15 were inspected (confirming `Algaba & Gonçalves-Dosantos 2026` on demand-weighted edge centrality and `van der Zanden et al. 2022/2023` on low-treewidth Shapley values are unrelated, and `10.21203/rs.3.rs-12233130/v1` is unrelated). Gate 3 novelty clearance (disjoint from `watch-1`) should inspect the remaining S2 citers (e.g. Bachrach et al. 2012, Bachrach–Shah 2013, Molinero–Riquelme–Serna 2015/2024, Dall'Aglio–Fragnelli–Moretti 2019).
- **Reduction type & related problems:** Completeness is under polynomial-time Turing (Cook) reductions (matching `0906.3643v1`), not parsimonious reductions. `SCG-SS` on bounded-treewidth multigraphs and `BANZHAF-INDICES` for `(N, W_m)` (Aziz thesis Table 3.1) are not claimed.
- **No formalization or peer review:** Not Lean-checked; not externally peer-reviewed.
