# Independent Blind Audit (R1 -> R2 PASS): `pasareanu-pelanek-visser-lmcs2007-nk-bisim-completeness`

- **Auditor:** `@audit-1` (independent blind Pro audit; `notes/` not read)
- **Date:** 2026-12-28
- **Target:** C. S. Păsăreanu, R. Pelánek, and W. Visser, *Predicate Abstraction with Under-approximation Refinement*, *LMCS* **3**(1:5), 2007, pp. 1–22 (`doi:10.2168/LMCS-3(1:5)2007`, `arXiv:cs/0701140v2`), §6.1 p. 11; and K. S. Namjoshi and R. P. Kurshan, *Syntactic Program Transformations for Automatic Abstraction*, *CAV 2000*, LNCS 1855, pp. 435–449 (`doi:10.1007/10722167_33`, **NK00**).
- **Verdict:** **PASS (R2 — all 3 R1 defects and both polish nits closed and verified)**
- **Verification label:** `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4)*
- **Verified file SHA-256 hashes:**
  - `TARGET.md`: `0f2481731fdeed842a4521a760bbce4055bdfaf9ce5d76555420e3aa83ece0d5`
  - `PROOF.md`: `780c69b2d68d107dc8c2c76f943906814925849e7c290f6139b4de876541e3e8`
  - `verify.py`: `530de1e0ab6bdff62481297d60bb07285fbe4730daf1429017ecd437af09bba6`

---

## 1. Primary Source Fidelity Check

Independently fetched and inspected both primary PDFs:
1. **PPV07 VoR PDF** (`arXiv:cs/0701140v2`, `291,121` bytes, `22` pp., SHA-256 `af66aaa5059e4cc37870022bb10eaee4fb1802df119a9d25944d8117c4b862fc` — exact match). Verified Figure 4 and §6.1 verbatim quote (p. 11).
2. **NK00 Author PDF** (`https://kedar-namjoshi.github.io/papers/Namjoshi-Kurshan-CAV-2000.pdf`, `247,085` bytes, `15` pp., SHA-256 `e79b47012bef54cb2b9bb46f360f56a897179b66234ad604bd485ec499e4c5be` — exact match). Read pp. 3–15 via rendered page images; confirmed §2.1, §2.4, §3, §3.1, §3.2, Fig. 1–3, Lemma 0, Theorems 0–4, Proof Sketch (p. 10), and §4.1–§6. *(Paywalled Springer LNCS 1855 VoR not downloaded; disclosed in §5.)*

---

## 2. R1 Defects & Nits — All Verified Closed in R2

1. **R1 Defect 1 (`PROOF.md` L11):** Fixed — step count from initial abstract state $t_0$ to $pc = 1$ corrected from $K + 5$ to **$2K + 7$ steps** ($K + 2$ steps to $\alpha_K(s_{\mathrm{good}}) = \alpha_K(s_{\mathrm{bad}})$, plus $K + 5$ additional steps to $pc = 1$).
2. **R1 Defect 2 (`PROOF.md` L51 & L61–66):** Fixed — Fig. 3 formula accurately prints Dijkstra's bounded disjunction `$(\bigvee a :: \dots)$` matching `nk2000.pdf` p. 9, and §2.3 item 2 notes only the omitted action guard $\overline{g_a}(b)$.
3. **R1 Defect 3 (`PROOF.md` L18, L219–225, L237; `TARGET.md` L63, L88; `verify.py` L440–468):** Fixed — Q2 `newPred ≠ ∅` witness switched to $a_1: (pc = 0 \land x \ge 0) \hookrightarrow x := x - 1$, preserving $|\Pi_{\mathrm{tot}}| = 2$ while generating $x - k \ge 0$ ($k \ge 0$) that are pairwise semantically inequivalent **even restricted to the guard region $pc = 0 \land x \ge 0$** (separated at $x = k \ge 0$), holding under both literal §2.4 `wlp` (even with semantic simplification modulo $g_{a_1}$) and §3.1 guard-`true` simplification.
4. **R1 Nit 1 (`PROOF.md` L89):** Fixed — explicit $(K + 1)$-step spurious trace under the literal $\Phi(c)$ typo on PPV07 Fig. 4 for all $K \ge 1$.
5. **R1 Nit 2 (`PROOF.md` L179):** Fixed — explicitly notes $S \neq \emptyset$ by NK00 Definition 2 ($m = |\Pi_{\mathrm{tot}}| \ge |\Pi_0| \ge 1$) and $K = \min(1, K_{\mathrm{term}}) \le m$ when $I = \emptyset$.

---

## 3. Section-by-Section Proof Verification Summary

- **§3.1 Proposition 1 (PPV07 Fig. 4):** Under intended NK00 ($newPred_0 \supseteq \mathrm{atoms}(I)$, $\Psi(b)$, $\Phi_{\mathrm{int}}(b, c)$, guarded $T_{\mathcal{A}}^{\mathrm{int}}$), $\uparrow t_0 = \{(0, 0, 0)\}$ forces a unique self-loop at $K = 1$, bisimilar to concrete Fig. 4; without bound $K$, `newPred` generates $y + kx \ge 0$ forever; under literal Fig. 3 $\Phi(c)$ typo, Fig. 4 fails at every $K \ge 1$ via a $(K + 1)$-step spurious trace. Sound.
- **§3.2 Theorem (Refutation of NK00 Theorem 3 via $M_3$):** Left-totality, determinism, `sim == seq`, and $\delta(x, y) = 2x - y + 1$ invariance verified; reachable bisimulation quotient has size $1$ (both on reachable sub-TS and as reachable classes of $\Pi_{\mathrm{tot}}$); inductive closure `oldPred_K ⊆ F_K`, `newPred_K ⊆ F_{K+1}` holds under negation, `=`/`≠` splitting, sign/gcd normalization, $\pm 1$ rewriting, guard-`true` or literal `g_a ⇒ P[e_a]`, and semantic deduplication; $(s_{\mathrm{good}}, s_{\mathrm{bad}})$ agree on all of $\mathcal{F}_{K+1}$ (every LHS $\ge 3 > b \in \{-1,0,1,2\}$), producing a $(2K + 7)$-step spurious path from $t_0$ to $pc = 1$ in every abstraction simulating $M_3$ per Theorem 1; $\mathbb{N}^3$ variant (Remark 1) also verified. Sound.
- **§4.1 Theorem (Repaired Bisimulation Completeness):** Symbolic partition refinement reaches $\Pi_{\mathrm{tot}}$ in $r \le m - |\Pi_0|$ steps; definability of $\Pi_j$ over $oldPred_{j+1}$ (and early `newPred = ∅` closure) and bisimulation $B = R \cup R^{-1}$ over $S_{\mathcal{A}} = \{t : \uparrow t \neq \emptyset\}$ verified in all four conditions. Sound.
- **§4.2 Necessity Analysis:** Instance-wise NO (Fig. 4), class-wise YES ($M_3$), and unbounded-termination separation (`|Π_tot| = 2`, `x := x - 1`, `newPred ≠ ∅` even modulo $g_{a_1}$) all verified. Sound.

---

## 4. Exact Verification Command and Raw Output

- **Command:** `.venv/bin/python -B -W error -u targets/pasareanu-pelanek-visser-lmcs2007-nk-bisim-completeness/verify.py`
- **Exit status:** `0`
- **Raw stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=3816
  PPV07_NK00_OK fig4_k=10 m3_k=20 m3_pts=2662 m3_nat_k=10 q2_k=20 | ALL_CHECKS_PASSED
  ```
