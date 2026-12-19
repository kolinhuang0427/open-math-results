# Blind Adversarial Audit (Pass 1): `kullmann-1408.0629-vertdeghyp`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-13T00:46Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects; both minor nits from `check-2` on L134 and L142 are already cleanly resolved in `PROOF.md`)
- **Files audited:**
  - Primary source: `kull/main.tex` (O. Kullmann & X. Zhao, `arXiv:1408.0629v5`, L2151–2195: exact definitions of $\mathcal{HYP}, \mathcal{PCLS}, \delta_H, \mathcal{M}\mathrm{NC}[2], F_2, e(F)$, citation to `AbbottHare1999SquareColor3critical` at L2164, and `Question que:vertdeghyp` at L2192–2194)
  - Target statement: `targets/kullmann-1408.0629-vertdeghyp/TARGET.md`
  - Proof: `targets/kullmann-1408.0629-vertdeghyp/PROOF.md`
  - Independent checker artifacts: `targets/kullmann-1408.0629-vertdeghyp/notes/check-2-report.md`, `targets/kullmann-1408.0629-vertdeghyp/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` across $D_1..D_4$, $H_1..H_4$ up to $360$v/$360$e, $G_1..G_4$, $G_{k,d}$ up to $300$v/$301$e with all $301$ edge deletions, and Corollary 2 $F_2$)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`arXiv:1408.0629v5`):** `Question que:vertdeghyp` (L2192–2194) and all definitions ($\mathcal{HYP}, \mathcal{PCLS}, \delta_H, \mathcal{M}\mathrm{NC}[2]_{\delta_H = k}, F_2, e(F)$) match `main.tex` verbatim with zero quantifier or hypothesis drift.
- **Complete settlement (12 years open, 2014–2026):** Gives a completely self-contained negative answer to `Question que:vertdeghyp` for **every** fixed $k \in \mathbb{N}_0$: explicitly constructs finite simple Sperner critically $3$-chromatic (both edge- and vertex-critical) hypergraphs $G_{k, d} \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = k}$ with all edge sizes $\ge 2$, exact deficiency $k$, and exact minimum vertex-degree $d + 1 \to \infty$ (with $G_{0, d}$ $(d+1)$-regular).

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Lemma 1 (Thomassen's digraphs $D_d$, L14–48):** Verified full induction on $d \ge 1$: simplicity, $|V_d| = (d+2)!/2$, $d$-out-regularity, $\mathrm{indeg} \ge 1$, strong connectivity via $3$-cycles $x \to x' \to y \to x$, and absence of simple even directed cycles (every maximal external excursion has exact form $x \to x' \to y \to z$ of length $3$, pairwise distinct $x_i$ by uniqueness of $x'_i$, contracting $r$ excursions yields a simple cycle $C'$ in $D_d$ of length $|C| - 2r$, odd by IH). Completely self-contained and airtight.
2. **Lemma 2 ($k = 0$: $(d+1)$-regular $H_d \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = 0}$, L51–65):** Verified edge distinctness (duplicate $e_x = e_y$ gives $2$-cycle contradicting Lemma 1(4)), $|e_x| = 1 + \mathrm{indeg}(x) \ge 2$, $\delta_H = 0$, $(d+1)$-regularity, non-$2$-colourability via alternating backward walk closing an even dicycle, edge-minimality via shortest-path distance $\bmod 2$ from $x^*$, and existence of $2$-edge $f^*$ ($e_1 = \{0, 1\}$ for $d = 1$, $e_{0'} = \{0, 0'\}$ for $d \ge 2$). Airtight.
3. **Lemma 3 (Base $G_k \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = k}$ for $k \ge 1$, L70–94):** Verified inductive minimal unsatisfiability of $F_k$ ($|V_k^{\mathrm{var}}| = 3k - 1$, $|F_k| = 4k$, $\delta(F_k) = k + 1$, every literal degree $\ge 2$), Linial–Tarsi translation $G_k = e(F_k)$ ($|V| = 6k - 1$, $|E| = 7k - 1$, $\delta_H = k$, $\min \deg = 3$), and $2$-colourability under both clause-edge and variable-edge deletions (setting $f(v) = f(-v) = 2$ and extending a model of $F_k \setminus \{C\}$ with $v \in C$). Airtight.
4. **Lemma 4 (Deficiency-preserving degree-boosting vertex split, L95–117):** Verified simplicity, $|V(G')| - |V(G)| = |E(G')| - |E(G)| = n - 1 \implies \delta_H(G') = \delta_H(G)$, non-$2$-colourability ($L$ forces $g(u_1) = g(u)$), edge-minimality under both $e \notin E(L)$ and $e \in E(L)$ (using $|e_1| \ge 2 \implies e_1 \setminus \{u\} \ne \emptyset$ monochromatic $c$ vs. $u_1$ colour $3 - c$), and exact degree updates ($\deg_{G'}(u_1) = \deg_{G'}(w) = d + 1$, $\deg_{G'}(u) = \deg_G(u) + d - 1 \ge d + 1$). Airtight.
5. **Theorem 1 & Corollary 2 (L118–143):** Verified sequential splitting of all $6k - 1$ original vertices yields $|V(G_{k, d})| = (6k - 1)(d+2)!/2$, $|E(G_{k, d})| = |V| + k$, $\min\deg = d + 1$ (unsplit degrees $\ge d + 2$, all others $d + 1$), Sperner property, $\chi = 3$, vertex-criticality, and Corollary 2 (`F_2(G_{k, d}) ∈ MU` after relabelling into $\mathbb{N}$, $\delta = k + |E|$, min literal-degree $d + 1$). Airtight.

---

## 3. What Is Not Established

- **Uniformity for $k \ge 1$ and $k = 0$:** $H_d$ ($d \ge 2$) and $G_{k, d}$ are non-uniform hypergraphs (consistent with `que:vertdeghyp`, which asks about *general* $G \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = k}$; note `AbbottHare1999SquareColor3critical` already studied uniform elements at $k = 0$, though its paywalled full text was not inspected directly).
- **Fixed-deficiency $\mathcal{MU}$ minimum variable-degree:** As Kullmann–Zhao note at L2195, Corollary 2 gives unbounded minimum *literal*-degree in $\mathcal{MU}$ (with growing deficiency $k + |E|$), not bounded-deficiency $\mathcal{MU}_{\delta = k}$ variable-degree (which is bounded by $k + 1$ via $e(\mathcal{MU}_{\delta = k})$).
- **Review & formalization status:** Internal blind Pro audit and exact SAT verification are not external peer review, and the proof is not yet formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for `@scout-1` (`status: audited`), Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`), and Gate 5 coordinator verification (`@coordinator`).
