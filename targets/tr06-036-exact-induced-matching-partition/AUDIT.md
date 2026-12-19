# Blind Adversarial Audit: `tr06-036-exact-induced-matching-partition`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.eccc_cache/TR06-036.txt` (`ECCC TR06-036`, §3 Thm. 9 p. 5, §5.2 Table 2 p. 14, Thm. 17(4), Thm. 18 p. 17, §6 p. 18), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-1-report.md`, `notes/check-1-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST `FLOATS: []`, `DIVS: []`, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects, 0 minor defects; both tiny editorial notes from `check-1-report.md` §4 are already cleanly resolved in `PROOF.md`!)

---

## 1. Primary-Source Statement & Scope Fidelity: **PASS**

- **Verbatim match (`TR06-036.txt` pp. 14–18):** Confirmed Table 2 Row 3 (`({1}, N)` = `2 | 5`), Theorem 17(4), Theorem 18 (`M_k = {4k+1, ..., 6k-1}` and analogous lift for Thm. 17(4)), and §6 p. 18 (*"This value of $k$ is not yet optimal in some cases"*).
- **Full settlement & scope (`CHARTER.md` L15):** Completely resolves the standalone open fixed-$k$ classification question **`Exact-(4, {1}, N)-Partition` is `DP`-complete** (tightening `TR06-036` Table 2 Row 3 from `2 | 5` to `2 | 4`, Theorem 1), sharpens its `BH_{2r}(NP)` lift range down by $r$ across every level $r \ge 1$ (Theorem 2), and reduces the second `?` cell `({1}, {0, 1})` to the first `?` cell `({0}, {0, 1})` (Corollary 1). Transparently disclaims `k = 3` for `({1}, N)`, `i ∈ {3, 4}` for `({0, 1}, N)`, absolute `DP`-completeness of the three `?` cells, re-proof of Rothe's Theorem 9 (`TR06-036` p. 5), Report `#228`, and `arXiv:2607.09442`.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Proposition 1 (Universal pendant-leaf equivalence, ll. 25–48): SOUND.** Attaching one degree-$1$ leaf $\ell_u$ to each $u \in V(G)$ produces finite, simple, isolate-free $\widehat{G}$ ($\delta(\widehat{G}) \ge 1$). Verified both directions for every $k \ge 1$ and both $\rho \in \{\mathbb{N}, \{0, 1\}\}$ under BOTH the possibly-empty and nonempty-part conventions: degree-$1$ leaves force $\ell_u \in \widehat{V}_i \iff u \in \widehat{V}_i$, making $\widehat{V}_i = V_i \sqcup \{\ell_u : u \in V_i\}$ with exact degree shift $+1$ inside $\widehat{V}_i$ and $+0$ outside ($0 \in \rho$), and preserving nonemptiness of every part.
- **Corollary 1 (ll. 50–57): SOUND.** Verified exact parameter equalities $\chi_{\{1\}, \mathbb{N}}(\widehat{G}) = \chi(G)$ and $\chi_{\{1\}, \{0, 1\}}(\widehat{G}) = \chi(G^2)$ for $V(G) \neq \emptyset$, and empty-graph guard $\emptyset \mapsto K_2$ ($\chi_{\{1\}, \rho}(K_2) = 1 \notin \{k\} \cup M$).
- **Theorem 1 (`Exact-(k, {1}, N)-Partition` = `DP`-complete for all $k \ge 4$, ll. 69–77): SOUND.**
  - $\mathsf{DP}$ membership holds under both conventions (note that under the nonempty-part convention, every nonempty $1$-regular induced subgraph is a disjoint union of $K_2$'s, so any nonempty $(q, \{1\}, \mathbb{N})$-partition with $q \le k - 1$ can always be refined to a nonempty $(k - 1, \{1\}, \mathbb{N})$-partition whenever $|V(H)|/2 \ge k$).
  - Checked deterministic logspace connectedness gadgets: $G_{\mathrm{conn}}$ via consecutive length-$3$ bridges $v_t - a_t - b_t - v_{t+1}$ preserves $\chi(G)$ exactly for $\chi(G) \ge 3$ and keeps $\chi(G_{\mathrm{conn}}) \le 3$ for $\chi(G) \le 2$; $G \oplus K_{k-4}$ shifts $\chi$ by $k - 4$ and is connected for $k \ge 5$.
- **Theorem 2 (`BH_{2r}(NP)`-completeness for $M_r = \{3r+1, 3r+3, \dots, 5r-1\}$, ll. 78–89): SOUND.** Checked strictly descending chain $a_1 > a_1 - 1 > \dots > a_r > a_r - 1 \ge 3r \ge 3$ under both conventions and reduction from `TR06-036` Theorem 9 via $G \mapsto \widehat{G_{\mathrm{conn}}}$ ($\min M_r \ge 4$).
- **Mechanical check:** Independently re-ran both `notes/check-1-verify.py` (150 exhaustive pairs + bridges/joins/chains) and `verify.py` (1,612 SAT checks + 5 negative controls, AST `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Scope Caveats (for `RESULTS.md` *What is not established*)

- `Exact-(3, {1}, N)-Partition` ($k = 3$) remains open (Table 2 Row 3 is improved from `2 | 5` to `2 | 4`, not yet optimal `2 | 3` unless $k = 3$ is resolved).
- `Exact-(i, {0, 1}, N)-Partition` for $i \in \{3, 4\}$ and absolute `DP`-completeness of the three `?` cells in column $\rho = \{0, 1\}$ remain open (Corollary 1 reduces the second `?` cell to the first).
- Re-proof of Rothe's Theorem 9 (`TR06-036` p. 5, via Guruswami–Khanna `[GK00]`) is not claimed; it is cited directly.
- Written proof, internally audited and SAT-verified; not peer-reviewed and not yet Lean-formalized.
