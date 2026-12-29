# Blind Adversarial Audit Report: `baumeister-0901.3692-unidir-covering`

- **Auditor:** `n2-audit-10` (temporary Neon blind auditor; R1 blind audit with `notes/` unread + R2 delta audit)
- **Date (UTC):** 2026-12-29
- **Target:** `targets/baumeister-0901.3692-unidir-covering/`
- **Verdict:** **`PASS`** *(upgraded from R1 `FAIL` on R2 delta check after all 3 blocking defects B1–B3 and all 8 minor nits N1–N8 were cleanly resolved by `n2-audit-2` and independently verified; **0 blocking defects remain**)*
- **Label:** `"written proof, internally audited"` (not Lean-checked; not peer review)

---

## 0. R2 Delta Re-Audit Summary (2026-12-29 UTC)

Independently inspected the full `git diff -U0` across `PROOF.md`, `TARGET.md`, and `verify.py`, ran a stale-string grep (`ZERO_STALE_MATCHES` for `wait:|DAG order|Stockmeyer 1977|6a4877cc|1a8735a8|7216|TCS 2013|d_s, d_{s+2}`), verified line counts and SHA-256 digests, and re-ran `verify.py` (`exit 0`, zero warnings):
- **B1 (`PROOF.md:55`) — RESOLVED:** Removed unused false `d_s, d_{s+2} in B => d_{s+3} in B` clause; explicitly noted `(1)` rules out out-neighbors of `d_{s+1}` in `M \ D` for the valid `d_s, d_{s+1} in B => d_{s+3} in B` step.
- **B2 (`PROOF.md:45–50, 65, 160, 173`) — RESOLVED:** Restated Lemma B hypotheses `(1)–(3)` over `M \ D` (with `d_2` having no dominator in `M \ D` by `(2)`); verified `(1)–(3)` for `D_i` across all of `A \ D_i` and for `C_{u_j}` across `M' \ C_{u_j}` citing `y_r notin M'`, `\hat{A} \cap M' = \emptyset` (all six `\hat{a}`), and `z_j notin M'`.
- **B3 (`PROOF.md:186`) — RESOLVED:** Replaced `"No other edges exist inside M'"` with explicit internal-stability checks for `w_r \succ v` (`v in D_i \cap M'`, blocked by `p'_i` / `\bar{p}'_i`), `z'_j \succ u_j` (blocked by `u'_j`), and `z''_j \succ \bar{u}_j` (blocked by `\bar{u}'_j`), noting `d, z_j, y_r, \hat{a} notin M'` rules out all remaining cross-block edges.
- **All minor nits N1–N8 — RESOLVED:** `PROOF.md:123` (`u_1 \succ w_1`, `\bar{u}_1 \succ w_2`, and `v \succ v'` via Lemma A) and `L128` (explicit internal stability of `M'`), `L110` (`M_\alpha^{var} \setminus \{a_1, a_2, a_3\}`), `L153` (exact no-two-cycles cross-block orientation), `L40/45` (induced `C_4`/`D_6`), `TARGET.md:9` (restored verbatim `unidirectional (i.e., either upward or downward)` + *ToCS* 2013 §6 p. 31 quote), ages (`17.9 yr` from `v1`, `17.5 yr` from `v3`, `14.1 yr` from *ToCS* online Nov 2012), `Stockmeyer 1976`, `*ToCS* 2013`, `verify.py:420` (replaced duplicate `F3_all_x_sat` slice with distinct `F3_pure_y_unit`, all 12 distinct) & `L816` comment & `PROOF.md:239` (*component-level* brute force, `\ell in {2,...,5}`), `L59` draft `wait:` removed, and `Scope and Non-Claims` sections added to both `PROOF.md` and `TARGET.md`.
- **R2 verbatim `verify.py` stdout (exit code `0`):**
  ```text
  AST_AUDIT_OK nodes=7188
  LEMMAS_AB_OK c4_ucs=3 d6_dcs=3 ext_cases=4
  C412_DEFECT_AND_REPAIR_OK buggy_A_dcs=False fixed_A_dcs=True
  THEOREMS_1_2_OK cases=12 bf_mcu=9 bf_mcd=6
  THEOREM_3_UNIQUE_THETA2P_OK graphs=232 uniq_u=227 multi_u=5 uniq_d=127 multi_d=2 no_dcs=103 A_not_ucs=213
  ALL_CHECKS_PASSED
  ```

---

## 1. Artifact SHA-256 Hashes (Current R2 State)

| File | SHA-256 | Notes |
|---|---|---|
| `targets/baumeister-0901.3692-unidir-covering/TARGET.md` | `5c3aabb46c8a6fded8cfa7f70f9081c3d6fe53383bb1216d9202462b45b47726` | R2 verified (`47` lines; R1 was `9882e927c8607e92899fd74382a7370cc7b9a0f6f86bf82e495b794d9eb89ad5`) |
| `targets/baumeister-0901.3692-unidir-covering/PROOF.md` | `06b0c5746b9f284a9d05d796bd63b4078c18c65867caa8f1884a4ee333b25c4b` | **MATCHES** `TARGET.md:30` (`247` lines; R1 was `6a4877cc7976ea16a778d4c0b4628896e000355f61098ccceae9077029594759`) |
| `targets/baumeister-0901.3692-unidir-covering/verify.py` | `2d3a502d8516e8ff5113f01d86d641ac22b6e6e6a9cc765735e760a1e09d2d9b` | **MATCHES** `TARGET.md:32` (`864` lines; R1 was `1a8735a8ec20742c31e9dd0352a392f4d82f688b78e25171b070e55b1c258cac`) |
| `tools/.arxiv_cache/eprint/0901.3692.src` | `a79ad3422ce843cb6c0fb4beefb4ed52309133bb70f23f5fa7f81c1b3fa90c2a` | Byte-identical to live download of `https://export.arxiv.org/e-print/0901.3692v3` |
| Downloaded `arXiv:0901.3692v3` PDF (`0901.3692v3.pdf`, 15 Jul 2009, 27 pp.) | `7bc02c27b905880c7d187e92bbfde7a290e115f230e60d3a7584ee6f045ba5a0` | Verified pp. 1–10, 21–26 |
| Author-hosted *ToCS* 2013 journal PDF (`https://pub.dss.in.tum.de/brandt-research/parallelcovering_journal.pdf`, 33 pp.) | `17e22f9e7c45a684424ea9d17aaa3e801277084214c82c051ed4f2392e4906a3` | **Resolves unread-*ToCS*-2013 residual** (verified pp. 1–8, 29–33) |
| `scratch/baumeister-0901.3692/audit_cleanroom.py` | `791fa811cebd9760a263944ffa99c2d89451ade5444ad4ac4e7999e31501e070` | Independent clean-room verifier written by auditor |

---

## 2. Primary-Source Statement Fidelity & *ToCS* 2013 Journal Check

- **arXiv metadata:** `arXiv:0901.3692v3` (published `2009-01-23T14:29:21Z`, v3 updated `2009-07-15T19:43:20Z`) is the latest arXiv version. Crossref confirms `doi:10.1007/978-3-642-13073-1_27` (*CIAC 2010*, pp. 299–310, `refs_by: 4`) and `doi:10.1007/s00224-012-9437-9` (*Theory of Computing Systems* **53**(3):467–502, online `2012-11-18`, print 2013, `refs_by: 2`).
- **Definitions (`0901.3692v3` Defs. 2.1–2.3 pp. 3–4; *ToCS* Defs. 1–3 pp. 4–7):** Dominance graph (finite, irreflexive, asymmetric), upward/downward covering relations $C_u^B, C_d^B$, internal and external stability, inclusion-minimality, and the four decision problems (`MCu-MEMBER`, `MCd-MEMBER`, `MCu-UNIQUE`, `MCd-UNIQUE`) all match `PROOF.md:14–28` verbatim.
- **Table 1 & theorems (`0901.3692v3` p. 5, Thms. 5.2, 5.4(3), 5.11, 5.12(3); `coveringnocom.tex:1379, 2296`):** Exact match (including `MCu-MEMBER`/`MCd-MEMBER` = `Θ_2^p-hard and in Σ_2^p`, `MCu-UNIQUE`/`MCd-UNIQUE` = `coNP-hard and in Σ_2^p`, Construction 4.2 non-occurrence edges $e_j \succ u'_i, e'_j \succ \overline{u}'_i$, and Construction 4.12 having $b \succ \widehat{a}, a \succ \widehat{a}, \widehat{a} \succ d$ with no $b \succ a$). *(Note `TARGET.md:9` omits the phrase `"unidirectional (i.e., either "` and `")"` from the abstract quote without ellipsis; see Nit N4.)*
- ***ToCS* 2013 journal manuscript (`parallelcovering_journal.pdf`) — confirms all four gaps remained explicitly open!** Tables 1–2 (p. 8; Thms. 12, 14, 30, 31) retain the exact same bounds, and Section 6 (*Conclusions and Open Questions*, p. 31) explicitly asks:
  > *"Tables 1 and 2 also list the best upper bounds we could establish for these problems. In some cases, these upper bounds do not coincide with the lower bounds established, for example, when $\Theta_2^p$-hardness but only membership in $\Sigma_2^p$ could be proven. As an interesting task for future research, we propose to close these complexity gaps."*

---

## 3. R1 Blocking Defects (All Resolved in R2; Historical Record)

### B1 — False (Unused) Statement in Lemma B's Proof (`PROOF.md:55`)
- **Text:** *"if both $d_s, d_{s+2} \in B$ then $d_{s+3} \in B$ (since $d_{s+3} \in N_D^+(d_{s+2}) \setminus N_D^+(d_s)$)."*
- **Counterexample:** $B = \{d_0, d_2, d_4\}$ (one of the valid DCSs of $D_6$!). Here $d_0, d_2 \in B$ and $N_D^+(d_2) \setminus N_D^+(d_0) = \{d_3, d_4\}$, so $d_4 \in B$ blocks $d_0 \succ d_2$ while $d_3 \notin B$. (Confirmed in clean-room script.)
- **Impact & fix:** The clause is never invoked in lines `57–65` (which only use the valid `d_s, d_{s+1} \in B \implies d_{s+3} \in B`, since $N_D^+(d_{s+1}) \setminus N_D^+(d_s) = \{d_{s+3}\}$). Fix to *"then $d_{s+3} \in B$ or $d_{s+4} \in B$"* (or simply delete the unused clause).

### B2 — Over-Strong Hypotheses in Lemma B vs. Invocation in Theorem 2 (`PROOF.md:46–48`, `L173`)
- **Mismatch:** Lemma B states hypotheses `(1)`–`(3)` for $A \setminus D$ (no outgoing edges from $D$ to $A \setminus D$; no incoming edge from $A \setminus D$ hitting both $p$ and $\overline{p}$). At `PROOF.md:173`, Lemma B is invoked on $C_{u_j}$ inside $G$, where:
  1. $C_{u_j}$ **does** have outgoing edges to $A \setminus C_{u_j}$ (to $y_r$ and to all six vertices $\widehat{a}$ for $a \in C_{u_j}$); and
  2. $z_j \in A \setminus C_{u_j}$ dominates **both** $u_j$ and $\overline{u}_j$, violating `(3)` over $A \setminus D$.
  Furthermore, `PROOF.md:173` mentions only $y_r, \widehat{u}_j, \widehat{\overline{u}}_j \notin M'$ (omitting $\widehat{u}'_j, \widehat{\overline{u}}'_j, \widehat{u}''_j, \widehat{\overline{u}}''_j \notin M'$ and $z_j \notin M'$).
- **Impact & fix:** Because vertices in $A \setminus (M \cup D)$ never participate in downward covering or blocking in $C_d^M$ or $C_d^{M \cup \{y\}}$, Lemma B's proof goes through verbatim with $M \setminus D$ replacing $A \setminus D$ in hypotheses `(1)`–`(3)` (or phrased as *"For any DCS $M$ of $G$ such that (1)–(3) hold for $M \setminus D$"*). Update `PROOF.md:46–51` accordingly and cite $z_j \notin M'$, $y_r \notin M'$, and $\widehat{A} \cap M' = \emptyset$ at `PROOF.md:173`. (Confirmed in clean-room script.)

### B3 — False *"No other edges exist inside $M'$"* Claim in Theorem 2 (`PROOF.md:186`)
- **Text:** After checking edges inside $D_i \cap M'$, $C_{u_j} \cap M'$, and $b \succ w_r$, `PROOF.md:186` states *"No other edges exist inside $M'$."*
- **Missing edges (both exist in $M'$ and are legitimately blocked):**
  1. $w_r \succ v$ for $w_r \in W_\alpha$ and $v \in D_i \cap M'$ ($v \in \{p_i, \overline{p}_i\}$): blocked by $v$'s 3-cycle successor $p'_i$ (resp. $\overline{p}'_i$) $\in D_i \cap M'$, since $w_r$ dominates no other vertex of $D_i$.
  2. $z'_j \succ u_j$ (when $\beta(y_j) = 1$) and $z''_j \succ \overline{u}_j$ (when $\beta(y_j) = 0$): blocked by $u_j \succ u'_j \in M'$ (since $z'_j \not\succ u'_j$) and $\overline{u}_j \succ \overline{u}'_j \in M'$ (since $z''_j \not\succ \overline{u}'_j$).
- **Fix:** Replace *"No other edges exist inside $M'$"* with the explicit 1-line check of those two edge families.

---

## 4. Independent Mathematical Audit (Core Proof)

- **$\mathrm{QBF}_{2,\exists}$ reduction preprocessing (`PROOF.md:30–32`):** Negating $\psi$ via Tseitin into $\exists t\,\varphi(x, y, t)$ pushes $t$ into the $\forall$-block cleanly; empty clause $\to$ YES, empty $\varphi$ $\to$ NO, dummy padding gives $n, k, \ell \ge 1$ with no tautologies or duplicate literals. **Sound.**
- **Lemma A (`PROOF.md:40–43`):** Sound for induced $C_4$ (missing $v_s$ forces $v_{s-1} \in B$ and $v_{s-2} \notin B$).
- **Lemma B (`PROOF.md:45–65`):** Conclusion and all case analyses (Subcases 1a, 1b, Case 2, nonemptiness via $d_2$) verified completely, modulo B1 & B2.
- **Theorem 1 (`PROOF.md:71–135`):** `MCu-MEMBER` $\in \Sigma_2^p$ from `0901.3692v3` Thm. 5.2 / *ToCS* Thm. 12. Graph is irreflexive, asymmetric, $|A| = 6 + 4n + 4k + 2\ell$. Observation 1 (anchor 3-cycle, identical in-neighborhood twins $e_r, e'_r$, $a_1$-blocking, Lemma A) and the Forcing Claim (verified all three cases $y_j \in f_r$, $\neg y_j \in f_r$, $y_j \notin f_r$, including the crucial fact that when $y_j \notin f_s$, $e_s \succ u_j$ does not dominate $\overline{u}_j$) are **airtight**. Both directions ($\Rightarrow$ and $\Leftarrow$) hold unconditionally (including pure-$x$ clauses with no $y$-literals and all-clauses-satisfied-by-$\alpha$ assignments). *(See minor nits N1–N2 for `L110, L123, L128`.)*
- **Theorem 2 (`PROOF.md:138–191`):** `MCd-MEMBER` $\in \Sigma_2^p$ from `0901.3692v3` Thm. 5.11 / *ToCS* Thm. 30. Graph is irreflexive, asymmetric (no 2-cycles), $|A| = 3 + 6n + 18k + 3\ell$. Forcing Claim ($d \in M \implies A_1 \cup A_2 \cup \widehat{A} \cup W_{\mathrm{all}} \subseteq M$) is **airtight** (using $b \not\succ a$). Both directions ($\Rightarrow$ and $\Leftarrow$) hold unconditionally, modulo B2 & B3.
- **Lemma C & Theorem 3 (`PROOF.md:194–219`):** Intersection characterization $U_t(G) = \bigcap \{B : B \text{ is a } t\text{-CS}\}$ is **airtight** for finite $A$ (including $A = \emptyset$, zero DCS, and $A$ not a UCS). Checking $t$-CS in $O(|A|^3)$ and asking $|A| + 1$ parallel $\mathrm{NP}$ queries ($E_t(G)$ and $Q_t(G, x)$) places both `MCu-UNIQUE` and `MCd-UNIQUE` in $\Theta_2^p = P^{\mathrm{NP}}_{\parallel}$. Combined with existing `coNP`-hardness (`0901.3692v3` Thms. 5.4(3) & 5.12(3); *ToCS* Thms. 14(3) & 31(3)), both are `coNP`-hard and in $\Theta_2^p$.

---

## 5. Computational Verification

### 5.1 Repository Verifier (`verify.py`)
- **Command:** `.venv/bin/python -B -W error -u targets/baumeister-0901.3692-unidir-covering/verify.py`
- **Exit code:** `0` (zero warnings, zero stderr)
- **Verbatim stdout:**
  ```text
  AST_AUDIT_OK nodes=7216
  LEMMAS_AB_OK c4_ucs=3 d6_dcs=3 ext_cases=4
  C412_DEFECT_AND_REPAIR_OK buggy_A_dcs=False fixed_A_dcs=True
  THEOREMS_1_2_OK cases=12 bf_mcu=9 bf_mcd=6
  THEOREM_3_UNIQUE_THETA2P_OK graphs=232 uniq_u=227 multi_u=5 uniq_d=127 multi_d=2 no_dcs=103 A_not_ucs=213
  ALL_CHECKS_PASSED
  ```

### 5.2 Independent Clean-Room Sanity Checks (`scratch/baumeister-0901.3692/audit_cleanroom.py`)
Implemented from scratch with bitmask covering-set evaluators (zero code reused from `verify.py`):
- Confirmed `B = {d_0, d_2, d_4}` is a valid DCS of $D_6$ with $d_0, d_2 \in B, d_3 \notin B$ (counterexample to B1 at `PROOF.md:55`).
- Verified Lemma B over $M \setminus D$ with an extra external vertex `z_out` $\notin M$ dominating both $d_0, d_1$ and an outgoing edge `d_0 -> y_out` $\notin M$ (confirming B2's repair).
- **True $2^{|A|} = 65{,}536$ unrestricted brute force** (zero Lemma A, twin, or anchor assumptions) on Theorem 1 across `6` instances with `n=1, k=1, ell=1` (`|A|=16`, including pure-$x$ and pure-$y$ unit clauses), plus **unrestricted $2^{15} = 32{,}768$** (fixing only the undominated anchor 3-cycle) across `4` instances with `n=1, k=1, ell=2` (`|A|=18`, including pure-$x$ UNSAT).
- Verified Theorem 2 across `30` instances (`5` targeted incl. pure-$x$ / pure-$y$ / pure-$x$ UNSAT + `25` random `nx, ny in {1,2}, ell in 1..5`).
- Verified Theorem 3 on **all** `761` dominance graphs of sizes `n = 0, 1, 2, 3, 4` (`1 + 1 + 3 + 27 + 729`).
- External AST check on `verify.py` confirmed zero calls to `float`, `pow`, `divmod`, `round`, `eval`, `exec`, `complex`, or `__import__`.

- **Command:** `.venv/bin/python -B -W error -u scratch/baumeister-0901.3692/audit_cleanroom.py`
- **Exit code:** `0` (zero warnings, zero stderr)
- **Verbatim stdout:**
  ```text
  CLEANROOM_BAUM_PASS | LEMMA_B_L55_CE_CONFIRMED | LEMMA_B_EXT_M_OK | MCU_TRUE_2_16=6 | MCU_2_15=4 | MCD_CASES=30 | THM3_ALL_N0_4=761 | EXTERNAL_AST_OK
  ```

---

## 6. Minor Non-Blocking Nits

- **N1 (`PROOF.md:123, 128`):** At `L123`, briefly include $u_1 \succ w_1$ and $\overline{u}_1 \succ w_2$ (blocked by $\overline{u}'_1, u_1 \in M'$, via $C_{y_1}$ untouched and the Forcing Claim if blocked by some $e_s \in M$), and justify $v \succ v'$ inside $C_{y_j}$ by Lemma A on $M$ (even if all $e_s \in M$ were deleted). At `L128`, briefly note internal stability of $M'$ (no deleted vertex in $\{\overline{u}_1, \overline{u}'_1, w_1, d\}$ blocks a remaining edge inside $M'$).
- **N2 (`PROOF.md:110, 153`):** At `L110`, write $M_\alpha^{\mathrm{var}} \setminus \{a_1, a_2, a_3\}$ (since $\{a_1, a_2, a_3\}$ contains the 3-cycle). At `L153`, replace *"DAG order"* (since $d \to \{y_r, z_j\} \to \widehat{A} \to d$ is a 3-cycle) with *"no two-cycles exist between distinct blocks"*.
- **N3 (`PROOF.md:40, 45`):** Specify *induced* $C_4$ and $D_6$ (no extra internal edges).
- **N4 (`TARGET.md:9`):** Restore the omitted words `"unidirectional (i.e., either "` and `")"` (or insert `[...]`) in the verbatim abstract quote from `0901.3692v3` p. 1, and optionally cite the *ToCS* 2013 Section 6 (p. 31) explicit open-problem quote above.
- **N5 (`PROOF.md:4, 30, 224` & `TARGET.md:7, 22–25, 30`):** `PROOF.md:4` says `17.5 yr (from arXiv:0901.3692, Jan 2009)` — `v1` (`2009-01-23`) is `17.9 yr`, `v3` (`2009-07-15`) is `17.5 yr`, and *ToCS* online (`2012-11-18`) is `14.1 yr`. At `PROOF.md:30`, `Stockmeyer 1977` is standardly `1976`. Abbreviate *Theory of Computing Systems* as *ToCS* rather than *TCS* to avoid confusion with *Theoretical Computer Science*.
- **N6 (`PROOF.md:239` & `verify.py:420, 816`):** `PROOF.md:239` says *"full brute-force"* for the small `verify.py` checks; accurately they are *component-level* brute-force checks (assuming Lemma A/B, `{a1,a2,a3}`, twin property, and the DCS Forcing Claim). In `verify.py:420`, `F3_all_x_sat` slices off its 3rd clause `[0:2]`, duplicating `F1_eq` (`11` distinct cases of `12`, though `T2_x0_or_both` at `x0=1` still exercises all-clauses-satisfied-by-$x$). `verify.py:816` comment reads `C4 disjoint union C4`, whereas lines `827–831` check `C4` + edge `(4, 5)` (`PROOF.md:240` is accurate).
- **N7 (`PROOF.md:59`):** Remove the draft-style parenthetical `(wait: check if d_{s+3} \in \{d_0, d_1\}!)`.
- **N8 (`PROOF.md` / `TARGET.md`):** Add explicit `## Non-Claims` sections summarizing Section 7 below, and note `parallelcovering_journal.pdf` (*ToCS* 2013) confirms the gaps remained open in the journal manuscript.

---

## 7. Scope and Non-Claims

- **Upper bounds only for `MCu-UNIQUE` and `MCd-UNIQUE`:** Theorem 3 lowers their upper bounds from $\Sigma_2^p$ to $\Theta_2^p$; exact completeness (between `coNP`-hard and $\Theta_2^p$) is **not** claimed.
- **Other Table 1 problems:** `MSCu-UNIQUE`, `MSCd-MEMBER`, `MSCd-MEMBER-ALL`, and `MSCd-UNIQUE` remain `coNP`-hard and in $\Theta_2^p$; search problems (`FIND`) remain open beyond not-in-`P` unless `P = NP`. None of these are claimed here.
- **Primary-source caveat:** Both `arXiv:0901.3692v3` and the author-hosted *ToCS* 2013 journal manuscript (`parallelcovering_journal.pdf`) were inspected directly; the Springer-typeset paywalled PDF (`doi:10.1007/s00224-012-9437-9`) was not separately downloaded.
- **Formalization & novelty:** Not formalized in Lean or another proof assistant; internal audit only, not external peer review. Gate 3 novelty checking (disjoint from Gate 2 `watch-3`, including Baumeister's 2012 dissertation and Brandt et al. 2016 *Handbook* Ch. 3) remains outside the scope of this audit.
