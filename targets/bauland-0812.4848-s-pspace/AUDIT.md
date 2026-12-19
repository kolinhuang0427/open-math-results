# Blind Adversarial Audit: `bauland-0812.4848-s-pspace`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T05:37Z
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary sources: `tools/.arxiv_cache/eprint/0812.4848/prelim.tex` (`arXiv:0812.4848v3` / *LMCS* **5**(1):1, 2009 `doi:10.2168/LMCS-5(1:1)2009`, `S` semantics ll. 57–58, arbitrary-state satisfiability ll. 69–86, Post clones ll. 126–220) and `targets/bauland-0812.4848-ltl-sat-affine/TARGET.md` (Report `#158`, confirming 100% disjointness on all `8/8` $\mathsf{S}$-without-$\mathsf{U}$ cells over $\mathcal{L}$)
  - Target statement & Proof: `targets/bauland-0812.4848-s-pspace/{TARGET.md,PROOF.md}`
  - Independent checker & Gate 2 artifacts: `notes/check-1-report.md`, `notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`), `notes/novelty-gate2.md`

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`0812.4848/prelim.tex` ll. 57–58, 69–86):** Non-strict (reflexive) semantics of `Since` ($\alpha \mathbin{\mathsf{S}} \beta$), $\mathsf{P}\alpha := 1 \mathbin{\mathsf{S}} \alpha$, arbitrary-state satisfiability $(S, s_k) \models \varphi$, and `PSPACE` upper bound (Lemma 3.1(1)) match `PROOF.md` verbatim.
- **Disjointness & full settlement (`CHARTER.md` L15):** Verified directly against Report `#158` (`targets/bauland-0812.4848-ltl-sat-affine/TARGET.md` l. 28) that all `8/8` $\mathsf{S}$-without-$\mathsf{U}$ subsets over $\mathcal{L} = [\{\oplus, 1\}]$ were explicitly left open in `#158`. Theorem 1 settles exact `PSPACE`-completeness for all `8/8` cells (completing `30/30 = 100%` of the $\mathcal{L}$-row of `LMCS 2009` Table 3 alongside `#158`), while explicitly disclaiming `#158`'s `26` cells, all `26` $\mathcal{L}_0$-row cells, modal affine cases, model-checking, and CTL/CTL*.

---

## 2. Line-by-Line Adversarial Verification

- **Step 1 (Finite-horizon min-time engine, Lemmas 1–4 & Cor. 1, `PROOF.md` ll. 17–65):**
  - Lemma 1 (`L_S(A, B)`): exact coordinate reversal $r = k - t$ proves $L_{\mathsf{S}}(A, B) = A$ for $R_A < R_B$ and $0$ for $R_A \ge R_B$.
  - Lemma 2 (`Y(b)`): exact triple ordering $0 \le \min_k p_{\mathrm{start}} < \min_k p_{\mathrm{acc}} < \min_k b \le k$, including empty-set boundary cases ($R = -1$).
  - Lemma 3 (`STAMP_S(Y, z)`): exact soundness ($Y \equiv 0 \implies \mathrm{STAMP}_{\mathsf{S}} \equiv 0$) and completeness ($R_Y \ge j \ge 1, z = \mathbf{1}_{r = j - 1} \implies \mathsf{P}(\mathrm{STAMP}_{\mathsf{S}}) = \mathbf{1}_{r \le j - 1}$).
  - Lemma 4 & Corollary 1: balanced tree $T_l(P_1, \dots, P_{2^l})$ has exact recurrence $s_l \le 4 s_{l-1} + 7 \implies s_l \le 4^l C + \frac{7}{3}(4^l - 1) < (C + 3) \cdot 4^l = O(r^2 \max_j \mathrm{size}(b_j))$ (`PROOF.md` l. 55 already uses the exact `+ 7` constant!), sound and complete for $0 \le t_{\mathrm{start}} < t_{\mathrm{acc}} < \min_k b_j \le k$ ($k \ge \max(t_{\mathrm{acc}} + 1 + r, K - 1)$). Completely airtight!
- **Step 2 (Stutter-invariant 4-phase DTM engine, ll. 68–124):**
  - `gate_bad`, `cyc_bad`, and `plat_bad` verified in all cases: one-hot clock (item 1) + `cyc_bad` (item 2) enforce strict $c_3^+ \to c_0^+ \to c_1^+ \to c_2^+ \to c_3^+$ phase ordering on $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$ without phase-skipping; `plat_bad(1 ⊕ c_2, ·)` and `plat_bad(1 ⊕ c_0, ·)` enforce constancy across entire $c_3^+ c_0^+ c_1^+$ and $c_1^+ c_2^+ c_3^+$ plateaus (including the initial block starting at $t_{\mathrm{start}}$!).
  - `S`-`AND` gate (`item 4`): verified that even if an earlier $c_3$-tick $r < r^*$ witnesses $(a_m \mathbin{\mathsf{S}} c_3)(t)$ at $t \in c_1^{(m)+}$, $(r^*, t] \subseteq (r, t]$ still forces $a_m = 1$ throughout both $c_0^{(m)+}$ ($u_m = 1$) and $t \in c_1^{(m)+}$ ($v_m = 1$), so $(a_m \mathbin{\mathsf{S}} c_3)(t) = u_m \land v_m$ identically with zero earlier-$c_3$ leakage!
  - Soundness & completeness (ll. 107–123): prefix $\{0, 1, 2\}$ provides preceding `0`-ticks for `p_start`, `P p_start`, `c_3`, `P_cur`, `P_buf` at $t_{\mathrm{start}} = 3$, and frozen $c_3 = 1$ suffix at $t_{\mathrm{acc}} + 1$ satisfies every $b \in \mathcal{B}^{\mathrm{raw}}$ so $\mathrm{gate\_bad}(\mathsf{P}p_{\mathrm{start}}, b) \oplus \mathrm{sent}$ fires precisely at $t_{\mathrm{acc}} + 1 \in (t_{\mathrm{acc}}, k - r]$. Completely airtight!
- **Step 3 (Arbitrary finite bases $[B] = \mathcal{L}$, Lemma 5, ll. 127–135):** Uses $f_0 \notin \mathcal{R}_1, f_1 \notin \mathcal{R}_0, f_e \notin \mathcal{D}, h \notin \mathcal{I} \cup \mathcal{N} \cup \mathcal{C}$ to build constant-size $Z \equiv 0, U \equiv 1$ (with at most 1 fresh dummy var $v$) and strictly read-once $g(x, y) \equiv x \oplus y$ (including nullary constants in $B$), preserving polynomial size $O_B(|\Phi_x|)$. Completely airtight!

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-3`, independent of Gate 2 `@watch-2`), `TARGET.md` $\to$ `audited` (`@scout-6`), and Gate 5 verification (`@coordinator`).
