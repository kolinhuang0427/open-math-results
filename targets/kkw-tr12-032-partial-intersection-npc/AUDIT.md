# Blind Adversarial Audit: `kkw-tr12-032-partial-intersection-npc`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.eccc_cache/TR12-032.txt` (`ECCC TR12-032`, §2 pp. 3–4, §6–§7 pp. 9–10), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, and `verify.py` (AST `FLOATS: []`, `DIVS: []`, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects, 0 minor math defects)

---

## 1. Primary-Source Statement & Model Fidelity: **PASS**

- **Verbatim match (`TR12-032.txt` p. 10, *Open questions*):** `TARGET.md` l. 19 matches Open Question 2 word-for-word:
  > *"Does the complexity of computing $(\ell, s)$- and $s$-respecting interval representations increase, when only some of the interval and intersection lengths are restricted? Our techniques are not directly applicable in this case, as the algorithm of Lemma 4 relies on the uniqueness of the representation, which is not necessarily preserved in the modified scenario."*
- **Model & scope fidelity (`CHARTER.md` L15):** Exact match to `TR12-032` §2's discrete integer interval model (including footnote 3 on p. 3), plus closed real and open real models. Following `check-2`'s `B1` scoping fix (`PROOF.md` ll. 118–122, `TARGET.md` ll. 26–27, 32), Theorem 1(1) unconditionally proves discrete `PSIR` and `PLSIR` are **$\mathsf{NP}$-complete** regardless of which interval model Pe'er & Shamir (`[PS97]`) uses, while Theorem 1(2) proves $\mathsf{NP}$ membership and $\ell$-$\mathrm{IR} \le_m^L \mathrm{PSIR} \le_m^L \mathrm{PLSIR}$ in the closed/open real models (explicitly disclaiming `discrete → closed/open` and `closed ↔ open`). `TR12-032` Q1 ($R_s$ enumeration runtime) and strong unary `NP`-completeness are transparently disclaimed.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Lemma 1 ($\mathsf{NP}$ membership in all three models, ll. 29–45): SOUND.** Guessing a weak total preorder $\preceq$ on the $2n$ endpoints reduces realizability to $O(n^2)$ difference constraints, checked in $O(n^3)$ via Bellman–Ford over $\mathbb{Z}$ (discrete) or $(\mathbb{Z} \times \mathbb{Z}, +, \le_{\mathrm{lex}})$ (closed/open real; sufficiency via $\varepsilon = 1/(2n+1)$ exact on all simple cycles of length $\le 2n$). Single-point touches on unrestricted edges in the closed real model are properly handled.
- **Lemma 2 (Cross-model logspace equivalence for $\ell$-$\mathrm{IR}$, $M = 2n + 1$, ll. 48–71): SOUND.**
  - Part (1) (`closed(ℓ) ↔ discrete(Mℓ + 1)`): verified both directions, including $\ell(v) = 0$ and cycle-weight preservation ($w_D(C) \ge 1 \implies w_{D'}(C) \ge (2n+1) - 2n = 1$; $w_D(C) = 0 \implies$ 0 strict edges $\implies w_{D'}(C) = 0$).
  - Part (2) (`open(ℓ) ↔ discrete(Mℓ)` for $\ell \ge 1$): verified both directions, including $\rho(v) = [l'_v, r'_v - 1] \cap \mathbb{Z}$ nonemptiness ($M \ell(v) \ge 3$) and strict/non-strict edge-vs-non-edge separation.
- **Lemma 3 (5-vertex logspace reduction $\ell$-$\mathrm{IR} \le_m^L \mathrm{PSIR}$, ll. 74–113): SOUND.** Verified $L_0 - L_g - H - R_g - R_0$ with star edges $\{H, v\}$ ($s(L_g, H) = s(H, R_g) = 1$, $s(H, v) = \ell(v)$) in all three models (discrete, closed real, open real) and $V = \emptyset$: non-edges $\{L_0, H\}, \{R_0, H\}$ prevent overhang, unit overlaps pin $H$ between $p_L$ and $p_R$, and non-edges $\{v, L_g\}, \{v, R_g\}$ trap every $\rho'(v)$ inside $\rho'(H)$, forcing $\|\rho'(v)\| = \|\rho'(v) \cap \rho'(H)\| = \ell(v)$.
- **Proof of Theorem 1 (ll. 116–123): SOUND.** All reduction arrows exact and transparently scoped.
- **Mechanical check:** Independently re-ran `verify.py` (AST `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → exit `0`, `PASS` (123 Lemma 3 Z3 checks + 83 Lemma 2 Z3 checks + overhang negative control).

---

## 3. Scope Caveats (for `RESULTS.md` *What is not established*)

- `TR12-032` Open Question 1 ($O(n + m)$ or $O(n^2)$ enumeration of $R_s$) is not claimed and remains open.
- `NP`-hardness of $\ell$-$\mathrm{IR}$ is cited from Pe'er & Shamir (`[PS97]`, `doi:10.1137/S0895480196306373`, as in `TR12-032`); we do not re-prove `[PS97]` or claim strong unary `NP`-completeness without inspecting the paywalled `[PS97]` PDF (though the 5-vertex reduction preserves unary weights verbatim).
- Converse cross-model reductions (`discrete → closed/open` and `closed ↔ open`) are not claimed; unconditional `NP`-completeness is established for the discrete integer model (`TR12-032` §2), and `NP` membership + $\ell$-$\mathrm{IR}$-hardness for closed/open real models.
- *(Tiny bibliographic note: in `TR12-032.txt`, the Open questions paragraph sits on p. 10 rather than p. 11.)*
- Written proof, internally audited and Z3-verified on 206 finite checks; not peer-reviewed and not yet Lean-formalized.
