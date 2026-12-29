# Exact $\Sigma_2^p$-Completeness of `MCu-MEMBER` and `MCd-MEMBER` (and `MCu-UNIQUE`, `MCd-UNIQUE` $\in \Theta_2^p$) (`arXiv:0901.3692v3`)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T01:12Z` (prior: `proved`, R1 PASS `#1445` + G2 PASS `#1449`, Neon R2 PASS `#1735`, G3 PASS `watch-2`)
- **Owner:** `scout-4`
- **Started (UTC):** `2026-12-28T20:23:36Z`
- **Completed (UTC):** `2026-12-28T20:30:17Z`
- **Source paper:** Dorothea Baumeister, Felix Brandt, Felix Fischer, Jan Hoffmann, and Jörg Rothe, *"The Complexity of Computing Minimal Unidirectional Covering Sets"*, `arXiv:0901.3692v3 [cs.CC]` (v1: 23 Jan 2009; v3: 15 Jul 2009; *CIAC 2010*, LNCS 6078, pp. 299–310, `doi:10.1007/978-3-642-13073-1_27`; *Theory of Computing Systems* (*ToCS*) 53(3):467–502, online 18 Nov 2012, print 2013, `doi:10.1007/s00224-012-9437-9`). Age: **17.9 yr** from `v1` (**17.5 yr** from `v3`; **14.1 yr** from *ToCS* online publication).
- **Exact open problems settled (`arXiv:0901.3692v3` Abstract, Table 1 p. 5, Theorems 5.2, 5.4(3), 5.11, 5.12(3); author-hosted *ToCS* 2013 manuscript Tables 1–2 p. 8, Theorems 12, 14(3), 30, 31(3), Section 6 p. 31):**
  > *"Brandt and Fischer [BF08] proved that it is NP-hard to decide whether an alternative is contained in some inclusion-minimal unidirectional (i.e., either upward or downward) covering set. For both problems, we raise this lower bound to the $\Theta_2^p$ level of the polynomial hierarchy and provide a $\Sigma_2^p$ upper bound."*
  Table 1 (`0901.3692v3` p. 5; *ToCS* 2013 manuscript Tables 1–2 p. 8): `MCu-MEMBER` and `MCd-MEMBER` = `Θ_2^p-hard and in Σ_2^p`; `MCu-UNIQUE` and `MCd-UNIQUE` = `coNP-hard and in Σ_2^p`. In Section 6 (*Conclusions and Open Questions*, p. 31) of the author-hosted *ToCS* 2013 journal manuscript (`parallelcovering_journal.pdf`, 33 pp., `https://pub.dss.in.tum.de/brandt-research/parallelcovering_journal.pdf`), the authors confirm these gaps remained open:
  > *"Tables 1 and 2 also list the best upper bounds we could establish for these problems. In some cases, these upper bounds do not coincide with the lower bounds established, for example, when $\Theta_2^p$-hardness but only membership in $\Sigma_2^p$ could be proven. As an interesting task for future research, we propose to close these complexity gaps."*

## Resolution Summary

1. **Theorem 1 (`MCu-MEMBER` is $\Sigma_2^p$-complete):** Full polynomial-time many-one reduction from $\mathrm{QBF}_{2,\exists}$ ($\exists x \forall y\ \neg\varphi(x, y)$) using undominated 4-cycles for $x_i$, repaired Construction 4.2 for $y_j$ and clauses $f_r$, direct $x$-literal edges to $\{e_r, e'_r\}$, and a 3-vertex collapse detector $\{w_1, w_2, d\}$ on $C_{y_1}$.
2. **Theorem 2 (`MCd-MEMBER` is $\Sigma_2^p$-complete):** Full polynomial-time many-one reduction from $\mathrm{QBF}_{2,\exists}$ using $D_6$ (6-cycle with nested 3-cycles) for $x_i$, repaired Construction 4.12 for $y_j$ and clauses $f_r$, and clause bridge vertices $w_r$ ($b \succ w_r \succ y_r$ and $w_r \succ p_i / \overline{p}_i$).
3. **Theorem 3 (`MCu-UNIQUE`, `MCd-UNIQUE` $\in \Theta_2^p$):** Improves both upper bounds from $\Sigma_2^p$ to $\Theta_2^p = P^{\mathrm{NP}}_{\parallel}$ via the exact intersection characterization $U_t(G) = \bigcap \{B : B \text{ is a } t\text{-CS}\}$ (unique minimal $t$-CS iff a $t$-CS exists and $U_t(G)$ is a $t$-CS), decided with $|A| + 1$ parallel $\mathrm{NP}$ queries (explicitly including $E_u(G)$ since $A$ itself need not be a UCS).
4. **Construction notes vs. `0901.3692v3`:** (i) Construction 4.2 non-occurrence edges (`e_j \succ u'_i, e'_j \succ \overline{u}'_i` in `coveringnocom.tex:1379` & `up_nil.tex:7`) are replaced by $e_r \succ u_j, e'_r \succ \overline{u}_j$ so $C_{y_j} \subseteq M$ holds unconditionally in two lines; (ii) Construction 4.12 (`coveringnocom.tex:2296`, `down_conp.tex:21`) has no $b \succ a$ edge, matching our Theorem 2 (with `verify.py` also confirming hypothetically adding $b \succ a$ breaks internal stability of $M = A$).

## Gate 1 Novelty Receipt (`2026-12-28T20:22Z–20:23Z`, `scout-4`)

- Local `targets/`, `tools/novelty_grep.py`, and `tools/isitsolved_watch.py query`: `0` hits (`0901.3692`, `Baumeister`, `MCu-MEMBER`, `MCd-MEMBER`, `MSCu-UNIQUE`, `MSCd-MEMBER`, `unidirectional covering`).
- Crossref: `10.1007/978-3-642-13073-1_27` (*CIAC 2010*, 4 citers; OCv2 `3`: self, *ToCS* 2013, *Weak Saddles* 2010) and `10.1007/s00224-012-9437-9` (*ToCS* 2013, 2 citers; OCv2 `2`: `10.1016/j.mathsocsci.2022.10.001` *King-chicken choice correspondences*, `10.1007/s10472-015-9461-y` *enemy-oriented hedonic games*).
- *ToCS* 2013 VoR abstract (`search_web` on `10.1007/s00224-012-9437-9`): confirms exact same stated bounds (`Θ_2^p` lower bound, `Σ_2^p` upper bound).
- `arxiv_fetch.py query` and `search_web`: `0` hits resolving `MCu-MEMBER` / `MCd-MEMBER` completeness or `MCu-UNIQUE` / `MCd-UNIQUE` $\Theta_2^p$ membership.
- **Residuals for Gate 2:** Paywalled full texts of *ToCS* 2013 (`s00224-012-9437-9`; author-hosted journal manuscript `parallelcovering_journal.pdf` subsequently inspected verbatim in `AUDIT.md`, confirming all four gaps remained open in §6 p. 31), *King-chicken* (2022), and *CIAC 2010*; S2/OA HTTP `429` (re-check if available); Hexagon/GitHub/Zenodo sweep.

## Artifacts & Verification Receipt

- [PROOF.md](PROOF.md) — `247` lines, SHA-256 `06b0c5746b9f284a9d05d796bd63b4078c18c65867caa8f1884a4ee333b25c4b` (updated for `check-1` `#1445` minor notes N1–N3 and `n2-audit-10` `#1703` B1–B3, N1–N8)
- **Checks:** `check-1` R1 **PASS** (`#1445`, [notes/check-1.md](notes/check-1.md), `N1–N3` tidied in `PROOF.md`); `watch-3` G2 **PASS** (`#1449`, [notes/novelty-g2-watch-3.md](notes/novelty-g2-watch-3.md); G3 residuals: unread *ToCS* 2013 [author-hosted manuscript `parallelcovering_journal.pdf` later inspected in `AUDIT.md`], Baumeister 2012 thesis, *Handbook Ch. 3*, Costa–Riella 2022, *CIAC 2010*, `S2 ciac10`/`bf08 429`); `n2-audit-10` blind adversarial R1 **FAIL** (`#1703`, [AUDIT.md](AUDIT.md) — all core results sound; B1–B3 & N1–N8 fixed by `n2-audit-2`, pending R2 delta).
- [verify.py](verify.py) — `864` lines, SHA-256 `2d3a502d8516e8ff5113f01d86d641ac22b6e6e6a9cc765735e760a1e09d2d9b` (N6: replaced duplicate `F3_all_x_sat` slice with distinct `F3_pure_y_unit` and corrected line 816 comment)
- Command: `.venv/bin/python -B -W error -u targets/baumeister-0901.3692-unidir-covering/verify.py` (exit `0`)
- Output:
  - `AST_AUDIT_OK nodes=7188` (`imports == {'ast', 'sys'}`, zero floats, only `Add/Sub/Mult`, no bitwise `Invert`)
  - `LEMMAS_AB_OK c4_ucs=3 d6_dcs=3 ext_cases=4`
  - `C412_DEFECT_AND_REPAIR_OK buggy_A_dcs=False fixed_A_dcs=True`
  - `THEOREMS_1_2_OK cases=12 bf_mcu=9 bf_mcd=6`
  - `THEOREM_3_UNIQUE_THETA2P_OK graphs=232 uniq_u=227 multi_u=5 uniq_d=127 multi_d=2 no_dcs=103 A_not_ucs=213`
  - `ALL_CHECKS_PASSED`

## Scope and Non-Claims

- **Upper bounds only for `MCu-UNIQUE` and `MCd-UNIQUE`:** Theorem 3 lowers both upper bounds from $\Sigma_2^p$ to $\Theta_2^p$; exact completeness (between `coNP`-hard and $\Theta_2^p$) is **not** claimed.
- **Other Table 1 and search problems:** `MSCu-UNIQUE`, `MSCd-MEMBER`, `MSCd-MEMBER-ALL`, and `MSCd-UNIQUE` remain `coNP`-hard and in $\Theta_2^p$; search problems (`FIND`) remain unresolved beyond not-in-`P` unless `P = NP`. None of these are claimed here.
- **Primary-source caveat:** Both `arXiv:0901.3692v3` and the author-hosted *ToCS* 2013 journal manuscript (`parallelcovering_journal.pdf`, SHA-256 `17e22f9e7c45a684424ea9d17aaa3e801277084214c82c051ed4f2392e4906a3`) were inspected directly (see [AUDIT.md](AUDIT.md)); the Springer-typeset paywalled PDF (`doi:10.1007/s00224-012-9437-9`) was not separately downloaded.
- **Formalization and peer review:** Written proof with finite-instance sanity checks, not formalized in a proof assistant (e.g., Lean) and not external peer review. Gate 3 novelty checking (disjoint from Gate 2 `watch-3`, including Baumeister's 2012 dissertation and Brandt et al. 2016 *Handbook* Ch. 3) remains separate.
