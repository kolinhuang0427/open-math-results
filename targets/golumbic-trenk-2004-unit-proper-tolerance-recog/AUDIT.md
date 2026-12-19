# Blind Adversarial Audit — `golumbic-trenk-2004-unit-proper-tolerance-recog`

- **Auditor:** `audit-1` (blind audit; author scratch notes untouched)
- **Date (UTC):** `2026-12-19`
- **Round 1 Verdict:** `FAIL — REPAIRABLE` (1 blocking Hadamard row/column bug in Prop. 2 L48 + 1 minor nit at L283)
- **Round 2 Verdict:** **`PASS`**

---

## 1. Exact Primary-Source & `CHARTER.md` L15 Assessment — **PASS**

Verified verbatim against cached primary sources (`tools/.arxiv_cache/eprint/1001.3251.src` and `tools/.arxiv_cache/eprint/2609.12293v2.src`):
- **`1001.3251v2` (`Mertzios_Tolerance.tex` L785–788):** *"The recognition of unit and of proper tolerance graphs, as well as of any other subclass of tolerance graphs, except bounded tolerance and bipartite tolerance graphs~\cite{BuIs07}, remain interesting open problems~\cite{GolTol04}."* Exact verbatim match.
- **`2609.12293v2` (`graph-classes.tex` L1603, Oct 1, 2026):** *"The recognition problems for $\unit$ and $\proper$ remain open (see~\cite{golumbic2004tolerance}*{Chapter~14} and~\cite{mertzios-sau-zaks}*{Section~5})."* Exact verbatim match.
- **`CHARTER.md` L15:** Completely and unconditionally settles `UnitTol-Rec` (22+ years open since Golumbic–Trenk 2004 Ch. 14) as **NP-complete**; transparently notes `ProperTol-Rec` remains open.

---

## 2. Round 2 Resolution of Round 1 Issues — **ALL VERIFIED**

1. **Bug 1 (`PROOF.md` L48–50, Proposition 2 — RESOLVED):** Replaced the invalid column-vs-row Hadamard step with cofactor expansion of $\det(B_i)$ along column $i$ plus row-wise Hadamard on each $(2n-1)\times(2n-1)$ minor $B^{(j,i)}$ (every row of $B^{(j,i)}$ has Euclidean norm $\le \sqrt{3}$), yielding $|\det(B_i)| \le \sum_{j=1}^{2n} |b_j|\,|\det(B^{(j,i)})| \le 2n \cdot (\sqrt{3})^{2n-1} < 2n \cdot 3^n < 2^{4n}$. Completely airtight.
2. **Minor nit (`PROOF.md` L284–285, Step 3 — RESOLVED):** Updated $(1 - \eta)^{i-1} \le d_i \le (1 - 2\eta)^{-(i-1)}$ for all $1 \le i \le K$ (strict for $i \ge 2$). Exact.

---

## 3. Full Mathematical Audit Summary

- **Proposition 1 (L19–26):** Both directions ($\Rightarrow$ via two-stage strictification + distinctness perturbation + avoiding $t_u'' = 1$ with `< 3\mu/4` margin; $\Leftarrow$ via $M = 2\max r_u + 1$) are completely airtight, including $|V| \le 1$, complete graphs, and coinciding centers.
- **Proposition 2 (L34–50):** Strictification, pointedness of $P$, extreme point $B x^* = b$, row-wise Hadamard for $D = |\det(B)| \le 3^n$, and cofactor + row-wise Hadamard for $|\det(B_i)| < 2n \cdot 3^n < 2^{4n}$ establish $\mathsf{UnitTol\text{-}Rec} \in \mathsf{NP}$.
- **Lemmas 1, 2, 3 (L56–83):** Betweenness, connected propagation, forced catch via blocking non-neighbor, zero-circularity order lemma, and universal one-sided pinning lemma (with symmetric right forms) are completely airtight.
- **§4 Construction & §5 Completeness (L86–226):** Five disjoint zones (valid for all $n, m \ge 1$), induced $P_{11}$, `B_box` covering all interior vertices while missing $Z_{ML}, Z_{MR}$, shrinker recurrence ($a_L < 5 \cdot 2^{-18}$, overhang $< 2^{-14} \ll 2^{-7}$), coinciding wire centers (covered cleanly in Zone-4 clique and pinned in $(c_{C^-}, c_{C^+})$), all 7 SAT clause intervals $I_r$, all sweep-zone invariances (Zone 2/4 cliques, Zone 2–4 cross-wire rule, $M_{A_k}^\pm$ and shrinker boundaries for $u_j, w_j, q_{r,2}$, far pinners $PL/PR$), and assignment-free overrides at L175–176 are completely sound.
- **§6 Soundness (L230–328):** Step 1 ($P_{11}$ + `B_box`), Step 2 (Lemma 4 shrinker rigidity including $x_0$, $y_k < x_{k+1}$, and $2^L$ induction), Step 3 (ruler $d_i$ and depth-7 dyadic bisection error $< \varepsilon = 10^{-4}$), Step 4 (wire center pinning, variable/clause ranges including $q_{r,2}$, and split Step 4(3) for $Wa \in E, Wb \notin E$ vs $Wa \notin E, Wb \in E$), and Step 5 (all fractions in `(6)–(8)` and final contradiction $48\varepsilon < 2/64$) are completely sound.

---

## 4. Verification & AST Audit Receipt

- `.venv/bin/python -B -W error -u targets/golumbic-trenk-2004-unit-proper-tolerance-recog/verify.py` → exit `0` (`1m15s`):
  - Suite 1 (`Zero-External-Order Z3 Rigidity`): PASS (`K=3, L=2, n=77, |E|=1175`; `C_1/2, L=2, n=55, |E|=574`)
  - Suite 2 (`Exact Error Budget & Z3 Gadget Soundness`): PASS (`K <= 10^4`, all 8 clause triples, Z3 soundness at `eps=10^-4` & `1/500`)
  - Suite 3 (`Assignment-Free G_phi vs All Satisfying Assignments`): PASS (`7/7`, `6/6`, `3/3`, `1/1` exact edge-for-edge)
  - Suite 4 (`NP-Membership Hadamard Bound`): PASS (`2n * 3^n < 2^(4n)` for `1 <= n < 200`)
  - Suite 5 (`AST Zero-Float Self-Audit`): PASS
- External zero-float AST audit: `AST_CHECK: [] [] [] []`.
