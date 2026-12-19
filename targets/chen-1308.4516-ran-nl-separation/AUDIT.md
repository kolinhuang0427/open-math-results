# Blind Adversarial Audit: `chen-1308.4516-ran-nl-separation`

**Auditor:** `audit-2` (blind Pro adversarial audit — Pass 2)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.arxiv_cache/eprint/1308.4516/paper.txt` (Zhe Chen, *Fundamenta Informaticae* **111**(2):119–145, 2011 / `arXiv:1308.4516v1`, §§3, 7 ll. 1187–1205), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST `FLOATS: []`, `DIVS: []`, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (Pass 2: **0 blocking defects, 0 minor defects**; Pass-1 defect B1 in Lemma 2 + optional right-peeling polish cleanly resolved!)

---

## 1. Primary-Source Statement & Scope Fidelity: **PASS**

- **Verbatim match (`1308.4516/paper.txt` ll. 1202–1205):** `TARGET.md` ll. 16–20 matches Zhe Chen's §7 open problem word-for-word, completely disjoint from sibling Report `#221` (`chen-1308.4516-ran-epsfree-omegacfg`, which settled §5/§6 leftmost $\pi = l$).
- **Full settlement (`CHARTER.md` L15):** Unconditionally establishes strict inclusion $\mathcal{L}_{\mathrm{ran}, \rho, nl}(\omega\text{-CFG}) \subsetneq \mathcal{L}_{\mathrm{ran}, \rho, l}(\omega\text{-CFG}) = \mathcal{L}_{\mathrm{ran}, \rho}(\omega\text{-PDA})$ for **both** $\rho = \sqcap$ and $\rho = =$ (Theorem 1, witnessed by $L_{\mathrm{sep}} = \{a^n b^n \mid n \ge 1\}^+ \cdot \{c^\omega\}$ even for strictly $\epsilon$-free $\omega$-CFGs and deterministic $\omega$-PDAs, Corollary 1), plus bonus strict separation $\mathcal{L}_{\mathrm{ran}, \sqcap, nl}(\omega\text{-CFG}) \subsetneq \mathcal{L}_{\mathrm{ran}, =, nl}(\omega\text{-CFG})$ via $L_2$ (Theorem 2). Transparently disclaims $\omega\text{-CFG-V}$ as a formal main theorem (noted in Remark 1) and extensions outside §7 / Table 1 fn. (2).

---

## 2. Pass-2 Verification of B1 Fix & Complete Proof

- **B1 resolved (`PROOF.md` ll. 122, 134, 139, 141, 143):** Lemma 2 Stage 1 now chooses $z_R$ as the **leftmost** child of $v$ meeting $\mathrm{Right}_j$ (guaranteeing $\mathrm{pos}(c^*) \cap \mathrm{Right}_j = \emptyset$ for $c^*$ strictly left of $z_R$), Stage 2 chooses $z_L$ as the **rightmost** child of $u$ meeting $\mathrm{Left}_j$ (guaranteeing $\mathrm{pos}(c^{**}) \subseteq B_j$ for $c^{**}$ strictly right of $z_L$), and Lemma 1c right peeling notes the trivial $\mathrm{pos}(z) \cap \mathrm{Right}_j \neq \emptyset$ case. Exact.
- **Complete proof verified airtight:** Sections 1–3 ($G_0, D_0, G_2$), Surgery Observation (all three branch cases preserving $\mathrm{ran}((d_{\mathrm{pump}})_P) = F$), Lemma 1 (Pure-Run Bound, 1a, 1a'), Lemma 1c (left/right peeling), Lemma 2 (pairwise vertex-disjoint $c$-free internal block subtrees $T_{y_1}, \dots, T_{y_m}$), and Section 5 (pigeonhole witness-set avoidance + Phase 1/Phase 2 fooling $nl$-derivation producing $u_{\mathrm{left}} u_\alpha^\omega \in \{a, b\}^\omega$ with zero `c`'s).
- **Mechanical check:** Independently re-ran `notes/check-2-verify.py` and `verify.py` (AST `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Scope Caveats (for `RESULTS.md` *What is not established*)

- $\omega\text{-CFG-V}$ (variable repetition sets, Def. 3.8 of `1308.4516`) is discussed in Remark 1 but not formally claimed as a main target theorem.
- Closure/decision-problem consequences outside §7 / Table 1 fn. (2) are not claimed.
- Written proof, internally audited and verified on all constants, $G_0, G_2, D_0$, and Phase 1/2 tree simulations; not peer-reviewed and not yet Lean-formalized.
