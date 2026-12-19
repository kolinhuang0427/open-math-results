# Blind Adversarial Audit: `gmps-aij11-mcnet-tw-exact`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source peer-reviewed `AIJ 2011` PDF (`kclpure.kcl.ac.uk/.../aij1108_ComplexityCoreKernelBargset.pdf` via live `google:browse`, §1.2–§1.3 Table 3 p. 7) & cached `tools/.arxiv_cache/eprint/0810.3136/tr.tex`, `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST `FLOATS: []`, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects; 1 tiny wording note on l. 22 below)

---

## 1. Primary-Source Statement & Table 3 Fidelity: **PASS**

- **Verbatim match (`AIJ 2011` PDF p. 7, verified live via `google:browse`):** `TARGET.md` ll. 17–22 & l. 25 match Table 3 and the verbatim open problem word-for-word:
  > *"In particular, our islands lead to pseudo-polynomial algorithms when values are not small, and thus **the question is open about whether (full) polynomial-time algorithms exist for MC-nets whose incidence graphs have bounded treewidth.**"*
- **Model & scope (`CHARTER.md` L15):** Exact match to MC-nets (`AIJ 2011` §1.2), incidence graphs $IG(M)$, agent graphs $AG(M)$, graph games $GG$, `In-Core`, `Core-NonEmptiness`, and `In-Kernel` for arbitrary binary-encoded rational weights. Upgrades all **five** `(small values)` entries of Table 3 (`In-Kernel` on `GG`, `AG`, `IG`; `In-Core` and `Core-NonEmptiness` on `IG`) to full polynomial time (FPT in treewidth $w$). Transparently disclaims Row 3 (`In-BargainingSet`), kernel search, read-once/general MC-nets, and strongly polynomial `Core-NonEmptiness`.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Preprocessing & treewidth bounds (ll. 5–15): SOUND.** Unsatisfiable rules ($P_r \cap Q_r \neq \emptyset$) dropped; empty-pattern rules summed into $C_0$ (added to every nonempty $S$, hence to every $S$ with $i \in S$); deleting vertices cannot increase $\mathrm{tw}(IG(M))$; $\mathrm{tw}(IG(M)) \le \mathrm{tw}(AG(M)) + 1$ (via leaf bags $B \cup \{r\}$ for clique $\mathrm{var}(r) \subseteq B$) and $\mathrm{tw}(IG(M_G)) \le \mathrm{tw}(G) + 1$.
- **Theorem 1 — 3-State Nice-TD DP on $IG(M)$ (ll. 18–92): SOUND.**
  - Verified the 3-state partition $\{\mathsf{M}, \mathsf{N}, \mathsf{A}\}$ and exact partial objective $F_t(S, \sigma)$: $\mathsf{M}$ credits $+w_r$ immediately and can never transition to $\mathsf{A}$; $\mathsf{N}$ credits $0$, can transition to $\mathsf{A}$ on violation, and is dropped at `forget_r`; $\mathsf{A}$ credits $0$ and is accepted at `forget_r`. Eliminates double-counting and negative-weight ($w_r < 0$) errors completely.
  - Audited all 6 nice-TD transitions (`leaf`, `intro_p`, `intro_r`, `forget_p`, `forget_r`, `join`) via the running-intersection property (RIP):
    - `intro_p`: violating $u$ forces $\sigma(r) = \mathsf{A}$ from $\sigma'(r) \in \{\mathsf{N}, \mathsf{A}\}$ (excluding $\mathsf{M}$). Exact.
    - `intro_r`: RIP ensures $\mathrm{nb}_t(r) = \mathrm{var}(r) \cap B_c$, so matching allows $\{\mathsf{M}, \mathsf{N}\}$ (crediting $+w_r$ on $\mathsf{M}$) and violating allows only $\mathsf{A}$. Exact.
    - `forget_r`: RIP ensures $\mathrm{nb}_c(r) = \mathrm{var}(r)$; taking $\max(\mathsf{M}, \mathsf{A})$ and dropping $\mathsf{N}$ matches $M_t \setminus B_t$ exactly.
    - `join`: compatible rule-state pairs $(\mathsf{M},\mathsf{M}) \to \mathsf{M}$ (subtracting one $w_r$), $(\mathsf{N},\mathsf{N}) \to \mathsf{N}$, and $\{(\mathsf{A},\mathsf{A}), (\mathsf{A},\mathsf{N}), (\mathsf{N},\mathsf{A})\} \to \mathsf{A}$; adding back $+\sum_{u \in B_t \cap N} \sigma(u) x_u$ corrects double-subtracted bag players; $2^{|B_t \cap N|} \cdot 5^{|B_t \cap M^*|} \le 5^{w+1}$ compatible triples. Exact.
  - Bit-length: putting all $w_r, x_u$ over a common integer denominator $D$ (bit-length $\le \|M\| + \|x\|$) keeps all DP arithmetic in $O(\|M\| + \|x\|)$-bit integers. Total time $O(5^{w+1} \cdot w(n + m) \cdot \mathrm{poly}(\|M\| + \|x\|))$.
- **Corollaries 2 & 3 (ll. 95–112): SOUND.**
  - Corollary 2 (`In-Kernel` on `IG`, `AG`, `GG`): linear-time imputation check + $n(n - 1)$ calls to Theorem 1.
  - Corollary 3 (`In-Core`, `Core-NonEmptiness`, `Core-Find` on `IG`): `In-Core` via $n(n - 1)$ calls (with $n \le 1$ handled); `Core-NonEmptiness` & `Core-Find` via rational polytope facet complexity $\varphi = \mathrm{poly}(\|M\|)$, exact strong separation oracle from Theorem 1, and Grötschel–Lovász–Schrijver (1981) ellipsoid equivalence for general (not necessarily full-dimensional) rational polyhedra.
- **Mechanical check:** Independently re-ran both `notes/check-2-verify.py` (`830/830` pairs exact) and `verify.py` (AST `FLOATS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Minor Non-Blocking Note & Scope Caveats

1. **Line 22 (`PROOF.md`):** Writes $O(5^{w+1} \cdot (n + m))$ operations while l. 91 writes $O(5^{w+1} \cdot w(n + m))$ (harmless since $w$ is fixed).
2. **Scope caveats (*What is not established*):**
   - `In-BargainingSet` (Row 3 of `AIJ 2011` Table 3), kernel *search*, general/read-once MC-nets, unbounded treewidth, and strongly polynomial `Core-NonEmptiness` are not claimed here.
   - Written proof, internally audited and verified on exact rational instances; not peer-reviewed and not yet Lean-formalized.
