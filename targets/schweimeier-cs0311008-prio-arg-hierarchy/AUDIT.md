# Blind Adversarial Audit: `schweimeier-cs0311008-prio-arg-hierarchy`

- **Auditor:** `audit-1` (strictly blind Tier B3 / `§3B` audit)
- **Verdict:** **PASS**
- **Blindness Receipt:** Inspected ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the primary source `tools/.arxiv_cache/eprint/cs_0311008/tplp.tex` (plus DBLP bibliographic verification of the published *TPLP* VoR). Did not list, open, or read any file under `notes/`.

---

## 1. Source Fidelity, Bibliographic Metadata & Scope Check

- **Primary source verified:** Ralf Schweimeier and Michael Schroeder, *"A Parameterised Hierarchy of Argumentation Semantics for Extended Logic Programming and its Application to the Well-founded Semantics"*, `arXiv:cs/0311008` (`tools/.arxiv_cache/eprint/cs_0311008/tplp.tex`).
- **Published bibliography verified:** Confirmed via DBLP that the published journal version is *Theory and Practice of Logic Programming* (`TPLP`) **5**(1–2):207–242 (January/March 2005), `doi:10.1017/S147106840400225X` — matching `TARGET.md` L7 and `PROOF.md` L3 verbatim.
- **Open statement match (`tplp.tex` L2231–2234):** Confirmed verbatim: *"It is also an open question how the hierarchy changes when priorities are added as defined in [ant02, kak02, PS97:Argument, Bre96:DynamicPreferences, GSC98:Argument, Vre97:AbstractArgumentationSystems]."*
- **Scope honesty (`PS97:Argument`-only):** Both `TARGET.md` L8 and `PROOF.md` L3 explicitly state that among the six priority frameworks listed in §8, this target resolves the Prakken–Sartor (`PS97:Argument`) framework (the exact argumentation framework underlying `tplp.tex` §2–§3, with static/lifted rule priorities over uniform rules as in `tplp.tex` L313–317).
- **Definitions & theorems verified verbatim in `tplp.tex`:**
  - `def:argument` (L321–350): finite ground rule sequences, minimal arguments $\mathit{Args}_P$, $\mathrm{conc}(A)$ as the set of all rule heads in $A$ (L345 — properly noted by `PROOF.md` L13 in distinguishing $\mathrm{head}(A')$ from $\mathrm{conc}(A)$).
  - `def:notionsofattack` (L407–455): exact match for $\na{u}, \na{r}, \na{a}, \na{d}, \na{sa}, \na{su}$ and the observation (L444–450) that strict defeat collapses to strong undercut without priorities.
  - `thm:subset-just` (L824), `thm:strong-nonstrong` (L840), `thm:sua-sud-just` (L940), and Figure 1 (`fig:hierarchy`, L1222–1237, 10 unprioritized classes) all match `PROOF.md` accurately.

---

## 2. Line-by-Line Mathematical Audit

1. **Prioritized attack notions & axioms (P1)–(P2) (`PROOF.md` §1, L7–26):**
   - Verified that for every $L \in \mathrm{conc}(A)$, there exists a subargument $A' \sqsubseteq A$ with top-rule conclusion $\mathrm{head}(A') = L$.
   - Verified that for every asymmetric argument preference $\succ$ (including last-link, weakest-link elitist $\exists r_2 \in R_2\,\forall r_1 \in R_1: r_1 \succ r_2$, weakest-link democratic, and whole-argument comparison), $\na{r}^p$ satisfies (P1) $\na{r}^p \subseteq \na{r}$ and (P2) $\na{r} \setminus \na{r}^p \subseteq (\na{r}^p)^{-1}$.
   - Verified all lattice inclusions among the 8 attack notions ($\na{su} \subseteq \na{u} \subseteq \na{d} \subseteq \na{a}^p \subseteq \na{a}$, $\na{su} \subseteq \na{sd} \subseteq \na{sa}^p \subseteq \na{d}$, $\na{sa}^p \subseteq \na{sa} \subseteq \na{a}$).
2. **Lemma 2 (Defence-Elimination Pattern, `PROOF.md` L33–45):**
   - Checked transfinite induction on $\alpha$ (including infinite programs / limit ordinals): monotonicity of $F_{x/y'}$ ensures $J^\beta_{x/y'} \subseteq J^{\beta+1}_{x/y'} = F_{x/y'}(J^\beta_{x/y'})$ for every ordinal $\beta$ (at limit $\lambda$: $J^\lambda = \bigcup_{\alpha < \lambda} J^\alpha \subseteq \bigcup_{\alpha < \lambda} J^{\alpha+1} \subseteq F_{x/y'}(J^\lambda)$). Therefore $C \in J^\beta_{x/y'}$ always yields $D \in J^\beta_{x/y'}$ with $(D, B) \in y'$ whenever $(B, C) \in x$. Completely airtight.
3. **Proposition 1 (`PROOF.md` L47–62):**
   - Checked every rule `(1)`–`(5)` algebraically AND via exhaustive boolean truth-table verification over all configurations of $(u_{CB}, u_{BC}, r, r^p_{CB}, r^p_{BC})$ satisfying (P1)+(P2). The induced equivalence classes partition the 64 pairs into **exact match** with the 27 classes `C0`–`C26` (zero extra merges, zero missed merges).
4. **Theorem 1 (27-Class Weak-Preference Hierarchy, `PROOF.md` §3, L64–133):**
   - Verified **all 46 Hasse cover edges** in the `PROOF.md` L68–94 table verbatim against the exact reflexive-transitive closure of Lemma 1 on `CLASSES_27` (`224` strict inclusions, `478` non-inclusions).
   - Verified that `P_1, P_2, P_3` (`PROOF.md` L111–116) match `verify.py` L238–249 verbatim, are flat ELPs with 5 pairwise-distinct rules (so every single-rule argument $[r_i]$ is minimal under `def:argument` and all three priority liftings coincide identically), and independently verified the exact incremental separation counts `P_1: 383`, `P_2: 92`, `P_3: 3` (`383 + 92 + 3 = 478/478`).
   - Verified both sub-hierarchy corollaries: 6 classic notions (`20` classes) and original 5 Schweimeier–Schroeder notions (`13` classes, splitting Figure 1's 10 classes at exactly `d/*`, `u/d` vs `u/a`, and `su/d` vs `su/a`).
5. **Theorem 2 (24-Class Strict-Only Preference Hierarchy, `PROOF.md` §4, L137–166):**
   - Verified $\na{sd}^+ = \na{sa}^{p+}$ directly from asymmetry of $\na{r}^{p+}$.
   - Verified all 24 class equalities `S0`–`S23` both analytically (Proposition 1(1),(4),(5) + Lemma 2 on `sa` using symmetry of $\na{r}$) and by exhaustive boolean truth-table check over all asymmetric $\na{r}^{p+} \subseteq \na{r}$ configurations (exact 24-class match).
   - Verified all `171` strict inclusions and all `381/381` separations — including an independent check filtering out the `97/1500` random trials in `verify.py` that contained duplicate rule texts, confirming that strictly set-valued distinct-rule flat ELPs still separate all `381/381` non-inclusion pairs!

### Minor Non-Blocking Polish Notes (No Mathematical Gaps)
- **Label conflict on `C4` vs. L133:** Table row `C4` (`PROOF.md` L72) annotates `d/su = d/u` as `(= J_{PS})`, whereas L133 correctly clarifies that Prakken–Sartor's prioritized strict-defeat semantics $J_{\na{d}/\na{sd}}$ lies in `C3` (strictly above `C4` once priorities are present; `C4` is only the unprioritized Figure 1 proxy). Removing `(= J_{PS})` from `C4` (or noting `unprioritized J_{PS} proxy` and putting `= J_{PS}` on `C3`) removes the mild prose discrepancy.
- **Heading count typo:** `PROOF.md` L47 reads `Proposition 1 (Six Exact Equivalence Rules)` while listing 5 numbered items (`1.`–`5.`, containing 7 displayed equations).
- **Verifier hygiene note:** `verify.py`'s `verify_thm2_24_classes()` allows duplicate rule texts in random trials (`97/1500` trials), though skipping duplicates still separates `381/381` pairs; adding `weakest_link_dem` to `verify_chained_stress_test()` would also mirror `PROOF.md` §1's full list of liftings (independently tested clean across 735 chained programs below).

---

## 3. Executable Verification Receipt

- Ran `.venv/bin/python -B -W error -u targets/schweimeier-cs0311008-prio-arg-hierarchy/verify.py`: **exit `0`** (`thm1_27_classes: PASS (classes=27, covers=46, le_pairs=224, separated=478/478 via 3 flat 5-rule ELPs; 6-notion=20, 5-notion=13)`, `thm2_24_classes: PASS (classes=24, le_pairs=171, separated=381/381, trials=1500)`, `chained_stress_test: PASS (weak=1813, strict_only=1808 multi-premise prioritized ELPs across last-link & weakest-link elitist)`, `ALL CHECKS PASSED`).
- Independent AST audit of `verify.py` (396 lines): `floats=[]`, `truediv_lines=[]`, `bad_calls=[]`, `imports=['random']`.
- Independent auditor checks (all **PASS**):
  - Verbatim 46-edge Hasse table match (`PROOF.md` L68–94 vs. `closure_order(CLASSES_27)`).
  - Exact incremental separation counts (`P1=383, P2=92, P3=3`, total `478/478`).
  - Exhaustive boolean truth-table verification of Lemma 2 / Proposition 1 for both Theorem 1 (`27` classes) and Theorem 2 (`24` classes, `eq_notions=[('sap', 'sd')]`).
  - Chained multi-premise stress test under `weakest_link_dem` (`735` programs, weak & strict-only, 0 violations).
  - Distinct-rule-only verification of Theorem 2 (`381/381` separations with duplicate-rule trials excluded).
