# Blind Adversarial Audit: `tr06-036-exact-total-domatic`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary sources `tools/.eccc_cache/TR06-036.txt` (`ECCC TR06-036`, §5.2 Def. 16, Table 1, Table 2, Thm. 17(2), pp. 14–16) and `tools/.arxiv_cache/eprint/1810.02784/four.tex` (Austrin–Bhangale–Potukuchi `arXiv:1810.02784v3`, §3–§4), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST `FLOATS: []`, `DIVS: []`, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)

---

## 1. Primary-Source Statement & Reduction Fidelity: **PASS**

- **Verbatim match (`TR06-036.txt` pp. 14–16):** Confirmed Definition 16 (`Exact-(k, σ, ρ)-Partition`), Table 1 (`(N+, N+) = 2+`), Table 2 (`(N+, N+)` row = `1 | 3`), and Theorem 17(2) (`Exact-(1, N+, N+)` `coNP`-complete; `Exact-(i, N+, N+)` `DP`-complete for all $i \ge 3$; $i = 2$ left open).
- **External hardness citation fidelity (`1810.02784/four.tex` ll. 45–122):** Verified directly from the cached LaTeX source of Austrin–Bhangale–Potukuchi (`arXiv:1810.02784v3`, §4 Fig. 1):
  - Deterministic polynomial-time Karp reduction from constant-parameter ($\ell = 8$, constant $r$) multi-layered Label Cover to a $4$-uniform hypergraph $\mathcal{H} = (\mathcal{V}, \mathcal{E})$ (zero randomness in the reduction; constant cloud sizes $3^{R_i}$).
  - Every hyperedge $\{(u, \mathbf{x}), (u, \mathbf{y}), (u, \mathbf{z}), (v, \mathbf{w})\}$ has $4$ pairwise distinct vertices (since $u \in X_i, v \in X_j$ with $i \neq j$, and for $R_i \ge 2$ at least $R_i - 1 \ge 1$ non-noisy coordinates force $\{x_k, y_k, z_k\} = \{0, 1, 2\}$, so $\mathbf{x}, \mathbf{y}, \mathbf{z}$ are pairwise distinct).
  - Completeness yields rainbow $3$-coloring (`c(e) = {0, 1, 2}`); soundness yields not properly $2$-colorable. Matches `PROOF.md` Lemma 1 verbatim.
- **Full settlement (`CHARTER.md` L15):** Completely closes the $(\mathbb{N}^+, \mathbb{N}^+)$ row of `TR06-036` Table 2 to the exact optimal threshold `1 | 2`. Transparently disclaims remaining open cells of Table 2, `Exact-3/4-DNP` (`arXiv:2607.09442`), planar/bounded-degree restrictions, and re-proof of `ABP` Thm. 1.3.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **$\mathsf{DP}$ membership & Disjoint-union observation (ll. 13–15): SOUND.** Every color class of a $k$-TD coloring on a nonempty graph is automatically nonempty; $\mathrm{td}(G_1 \sqcup G_2) = \min(\mathrm{td}(G_1), \mathrm{td}(G_2))$ for nonempty $G_1, G_2$.
- **Lemma 1 ($R(H)$: `3`-vs-`1` gap avoiding `td = 2`, ll. 19–44): SOUND.** Checked all degrees ($\deg(d) = 3, \deg(e) = 4, \deg(v) \ge 3, \deg(r_i) = 3 + |V_H| \ge 7$), giving $1 \le \mathrm{td}(R(H)) \le 3$; verified completeness ($H$ rainbow $3$-col $\implies \mathrm{td}(R(H)) = 3$) and soundness ($\mathrm{td}(R(H)) \ge 2 \implies c|_{V_H}$ properly $2$-colors $H$).
- **Lemma 2 ($S(G)$: `3`-vs-`2` gap never `td = 1`, ll. 47–69): SOUND.** Checked $\deg(d) = 3 \implies \mathrm{td}(S(G)) \le 3$; verified explicit $2$-TD coloring $c_2$ on all vertex classes ($V_G, w_e, T_e, r_i, d$) using $E_G \neq \emptyset$; verified $\mathrm{td}(S(G)) = 3 \iff G$ is properly $3$-colorable in both directions.
- **Completion of $\mathsf{DP}$-hardness (ll. 73–90): SOUND.** Verified empty-edge guards (replacing $E_H = \emptyset$ by a single $4$-edge and $E_G = \emptyset$ by $K_2$ preserves both reductions) and all 4 truth-table cells of $\min(\mathrm{td}(R(H_x)), \mathrm{td}(S(G_x))) = 2 \iff x \in L_1 \land x \in L_2$.
- **Mechanical check:** Independently re-ran `notes/check-2-verify.py` and `verify.py` (AST `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Scope Caveats (for `RESULTS.md` *What is not established*)

- Remaining open entries of `TR06-036` Table 2 (`i ∈ {3, 4}` for `({0,1}, N)` / `({1}, N)` and the three `?` cells in column `ρ = {0, 1}`) are not claimed.
- `Exact-3-DNP` and `Exact-4-DNP` (already settled in `arXiv:2607.09442`, July 2026) are not claimed.
- Planar/bounded-degree restrictions and a self-contained re-proof of Austrin–Bhangale–Potukuchi (`arXiv:1810.02784v3`, Thm. 1.3 / §4) are not claimed.
- Written proof, internally audited and Z3-verified; not peer-reviewed and not yet Lean-formalized.
