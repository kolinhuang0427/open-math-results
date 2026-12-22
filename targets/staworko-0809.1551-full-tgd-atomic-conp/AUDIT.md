# Blind Adversarial Pro Audit — `targets/staworko-0809.1551-full-tgd-atomic-conp/`

- **Auditor:** `@audit-2` (Gemini Pro Next, blind lane — `notes/` strictly unread)
- **Target:** Sławomir Staworko and Jan Chomicki, *"Consistent Query Answers in the Presence of Universal Constraints"*, `arXiv:0809.1551v2` (`cs.DB`, v1 `2008-09-09`, v2 `2009-02-19`), published in *Information Systems* **35**(1):1–22 (Jan 2010), `doi:10.1016/j.is.2009.03.004`, Section 5.3 (`paper.tex` L1190, immediately after Corollary 2). Age: **18.3 yrs** from v1.
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py` (owner: `@scout-3`)
- **Primary Sources Verified Directly:** `arXiv:0809.1551v2` (`paper.tex`), full 12-page OA *ICDT 2012* PDF of ten Cate–Fontaine–Kolaitis (`openproceedings.org/2012/conf/icdt/CateFK12.pdf`, `doi:10.1145/2274576.2274580`, pp. 29–30), full 18-page OA *ICDT 2016* PDF of Arming–Pichler–Sallinger (`drops.dagstuhl.de`, `doi:10.4230/LIPIcs.ICDT.2016.21`), and CrossRef/DataCite metadata for all key DOIs.
- **Round 1 Timestamp (UTC):** `2026-12-22T02:29:47Z` (`FAIL` — core math 100% sound; 2 blocking documentation/bibliography items + 2 minor verification/polish items)
- **Round 2 / Final Timestamp (UTC):** `2026-12-22T02:32:30Z`
- **Final Verdict:** **`PASS`** (all 2 blocking + 2 minor R1 items verified closed directly on disk; `.venv/bin/python -B -W error -u verify.py` exit `0`, `AST_BAD: []`, `sym=200`, `k2_wo=6`, `k4_tot=81`, Suites 0–4 `ALL SUITES PASS`; 5/5 `PROOF.md` references verified HTTP `200`; `TARGET.md` flipped to `status: audited` and `parse_target_md` clean; ready for independent Gate 3 final novelty check).

---

## 1. Primary Statement, Semantics Match & Mathematical Audit (`100% SOUND`)

### 1.1 Verbatim Statement & Exact Semantics Check (`PASS`)
- Verified verbatim against `arXiv:0809.1551v2/paper.tex` L1187–1190:
  > *Corollary 2: "There exists a quantifier-free ground query and a set of two full cyclic TGDs for which consistent query answering is coNP-complete."*
  > *"The complexity of computing consistent answers to **atomic** ground queries in the presence of full TGDs only remains an open question."*
- Verified exact definitions in `paper.tex`:
  - Atomic ground query (`L284–288`, `L400`): positive fact $\mathit{Ans}(0)$ with fixed constant $0 \in D$ independent of $G$ (genuinely fixed data complexity `\mathcal{D}_{F, Q}`, even cleaner than `0809.1551v2` L1157 where `r` depended on $n, m$).
  - Full TGDs (`L297–320`): all 5 rules $\tau_1$–$\tau_5$ are safe, single-head ($m=1$), nonempty positive body ($n \ge 1$), constant-free, built-in-free, with fixed schema of 8 relations (all arities $\ge 1$, max arity $4$, domain $D$).
  - Symmetric-difference repairs & CQA (`Definition 4` `def:repair` & `Definition 5` `def:cqa`, `L406–422`): exact match.
  - `CHARTER.md` L15 check (`PASS`): settles the exact standalone open question (`paper.tex` L1190) completely.
  - `TARGET.md` YAML `identifiers:` validates cleanly via `parse_target_md`.

### 1.2 Line-by-Line Mathematical Audit (`100% SOUND`)
- **Lemma 1 (Repair characterization for full TGDs, L28–39):** Both directions ($\Rightarrow$ and $\Leftarrow$) verified airtight from Definition 4 (`def:repair`), using only monotonicity, idempotence, and finiteness of $T_F^*$ (also valid for the 4-rule variant with constant `0` and built-in `!=` in §6).
- **$\mathrm{coNP}$-Membership (§4, L69):** Immediate from Lemma 1 (guess $S \subseteq I$, check $I' := T_F^*(S)$ satisfies $I' \not\models Q$, $I' \cap I = S$, and $\forall p \in I \setminus I',\, T_F^*(I' \cup \{p\}) \setminus (I \cup I') \neq \emptyset$ in poly time).
- **$\mathrm{coNP}$-Hardness (§5, L73–140):**
  - Checked all 5 rules for unintended cross-firings: `K`, `R`, `Neq`, `Check`, `T` never appear in any head; `D` derives only `D(0)`; `Ans` derives only `Ans(0)`; `P(1..6)` is produced uniquely by $\tau_5$, `P(7..m+6)` uniquely by $\tau_2$, `P(m+7)` uniquely by $\tau_4$, `P(0)` only in $I_G$; `P(m+7)` triggers no further rule.
  - **($\Rightarrow$) Completeness (L102–122):** Verified $T_F^*(S) = I' = S \cup \{q_1, \dots, q_{m+6}\}$, $I' \cap I_G = S$, $a \notin I'$, and Lemma 1(2) for $p = a$ (deriving $q_{m+7} \notin I_G \cup I'$) and every $p = p_{i,j}^{k'}$ with $k' \neq f(i)$ (deriving $d = D(0) \notin I_G \cup I'$).
  - **($\Leftarrow$) Soundness (L124–137):** Verified step 1 ($a \notin I' \implies d \notin I'$ via $\tau_3$), step 2 ($K(0), t, q_{m+6} \in I', q_{m+7} \notin I'$ since $\mathit{Ans}^{I'} = \emptyset$ and $\tau_4$ is the sole rule with $\mathit{Ans}$ in its body), step 3 (descending induction from $q_{m+6}$ to $q_0$ forcing $\mathit{Neq}^{I'} = \Pi$ and distinct-color witnesses per edge), and step 4 ($\tau_1$ + $K(0)$ + $\mathit{Neq}^{I'} = \Pi$ forces at most one color per vertex, which automatically forces $i_1 \neq i_2$ in step 3 even though $\tau_2$ has no $x_1 \neq x_2$ constraint!).
  - **Simplified 4-rule variant (§6, L143–153):** Verified identical soundness & completeness under built-in `!=` and constant `0`.

### 1.3 Independent Clean-Room Computational Verification (`PASS`)
- Raw `.venv/bin/python -B -W error -u targets/staworko-0809.1551-full-tgd-atomic-conp/verify.py`: exit `0`, `AST_BAD: []`, Suites 0–4 `ALL SUITES PASS`.
- Independent clean-room checks executed directly:
  1. **Generic symbolic `RULES_5` evaluator vs `verify.close_tf_5`:** `200/200` exact match on random subsets of $K_2, P_3, K_3, K_4$.
  2. **Unpruned conflict-free $R$-subset exhaustion on $K_4$:** checked **all $22^4 = 234{,}256$** conflict-free $R$-subsets (including partial & empty vertex subsets) directly under `close_tf_5` (5-rule) and `close_tf_4` (4-rule) — **ZERO** reach $P(12)$ / $P(6)$!
  3. **Exact 5-rule $K_2$ enumeration ($2^{10} = 1{,}024$ subsets over `R U {P(0), K(0), T, Ans(0)}`):** confirmed **exact 6 repairs** omitting `Ans(0)` (matching the 6 legal 3-colorings of $K_2$).

---

## 2. Blind 5-Front Literature & Subsumption Audit (`CLEAR`)

Assisted by blind Flash helper `@staworko-audit-lit` (now killed) with direct Pro inspection of `CateFK12.pdf`, `APS16` PDF, and CrossRef/DataCite records:
- **Subsumption Check (`CFK12` / `CFK15` Theorem 5.5) — DEFINITIVELY `CLEAR` (two independent proofs):**
  1. **Direct primary-source check (`openproceedings.org/2012/conf/icdt/CateFK12.pdf`, p. 29; corroborated by Fröhlich et al. *KR 2025* `arXiv:2306.15516` `tark-fmpv25.tex` L807–829 & `APS16` *ICDT 2016* `10.4230/LIPIcs.ICDT.2016.21`, p. 21:6):** `CFK12` Theorem 5.5 uses the single **acyclic** GAV tgd $\tau : \forall x,u,u'\,(P(x,u) \land P(x,u') \to E(u,u'))$ and the **5-atom existentially quantified BCQ**
     $$q = \exists x_1,x_2,x_3,u_1,u_2,u_3\,\bigl(R(x_1,x_2,x_3) \land P(x_1,u_1) \land P(x_2,u_2) \land P(x_3,u_3) \land S(u_1,u_2,u_3)\bigr)$$
     — **NOT** an atomic ground query!
  2. **Mathematical separation:** Because $\tau$ is **acyclic** ($E \to P$), by Staworko–Chomicki (`arXiv:0809.1551v2` Theorem 3 / *Inf. Syst.* 2010) CQA for **every** quantifier-free / atomic ground query w.r.t. $\{\tau\}$ (or *any* set of acyclic full TGDs) lies in **$\mathrm{PTIME}$**. Thus existential quantification in $q$ is mathematically necessary in `CFK12`/`CFK15`, while **cyclicity** in $F$ is mathematically necessary for atomic ground queries!
- **2008–2026 Citers, Synonym-Shift & Registries (`CLEAR`):**
  - Resolved `29/29` OpenCitations v2 citers of `10.1016/j.is.2009.03.004` + `40` unique citing DOIs and `5` arXiv IDs of `CFK12`/`CFK15`/`APS16`/`Fontaine15` (note: Fontaine 2015 `10.1145/2699912` is *ACM TOCL*, not *TODS*). Checked `Bienvenu–Bourgaux` (`arXiv:2306.03523v4`, updated 2026-12-17: covers UCs/DCs/AICs only; its disproof of Staworko–Chomicki 2010 Prop. 4 does not touch `PROOF.md`), `Lukasiewicz et al.` (*AIJ* 2022, deletion-only AR/IAR/ICR + negative constraints), `Afrati–Kolaitis` (ICDT 2009), `Grahne–Onet` (ICDT 2010), `Chomicki–Marcinkowski` (2005), `Bertossi` (2011/2019), `Wijsen`/`Koutris–Wijsen`/`Hannula–Wijsen` (2019–2024), `Calautti et al.`, `Livshits–Kimelfeld`, plus arXiv, DataCite, Zenodo, GitHub, HAL, Palomar CC0 (`data.palomar-registry.org/api/v1/results`, HTTP `200`, `0` hits), HexagonMath, `isitsolved_watch.py`, and `novelty_grep.py`. Zero prior proofs settling `0809.1551v2` L1190.

---

## 3. Required Fixes for Round 2 (2 Blocking + 2 Minor)

### Blocking #1: Add Complete `## References` Section & Replace Raw LaTeX `\ref{...}` Labels (`PROOF.md`)
- `PROOF.md` currently lacks a `## References` section altogether and leaves raw LaTeX internal macros (`Definition~\ref{def:repair}`, `Lemma~\ref{lemma:repair-test}`, `Theorem~\ref{thm:rcheck-cyclic}`) on lines 10, 18, 26, 69, 162.
- **Fix:**
  1. Replace the raw `\ref{...}` macros with clean human-readable references to `arXiv:0809.1551v2` `[1]`: `Definition~\ref{def:repair}` $\to$ **Definition 4** (Section 2.3), `Lemma~\ref{lemma:repair-test}` $\to$ **Lemma 1** (Section 4.1), `Theorem~\ref{thm:rcheck-cyclic}` $\to$ **Theorem 1** (Section 4.1; *Inf. Syst.* 2010 Theorem 2).
  2. Add a `## 8. References` section with CrossRef/DataCite-verified metadata & DOIs for:
     - `[1]` S. Staworko and J. Chomicki, *Consistent query answers in the presence of universal constraints*, `arXiv:0809.1551v2` (2009); *Information Systems* **35**(1):1–22, 2010 (`doi:10.1016/j.is.2009.03.004`).
     - `[2]` M. Arenas, L. Bertossi, and J. Chomicki, *Consistent query answers in inconsistent databases*, *Proc. PODS '99*, pp. 68–79, 1999 (`doi:10.1145/303976.303983`).
     - `[3]` B. ten Cate, G. Fontaine, and P. G. Kolaitis, *On the data complexity of consistent query answering*, *Proc. 15th ICDT*, pp. 22–33, 2012 (`doi:10.1145/2274576.2274580`); *Theory of Computing Systems* **57**(4):843–891, 2015 (online Nov. 2014; `doi:10.1007/s00224-014-9586-0`).
     - `[4]` S. Arming, R. Pichler, and E. Sallinger, *Complexity of Repair Checking and Consistent Query Answering*, *Proc. ICDT 2016*, *LIPIcs* **48**:21:1–21:18, 2016 (`doi:10.4230/LIPIcs.ICDT.2016.21`).
     - `[5]` (Optional) J. Chomicki and J. Marcinkowski, *Minimal-change integrity maintenance using tuple deletions*, *Information and Computation* **197**(1–2):90–121, 2005 (`doi:10.1016/j.ic.2004.04.007`).

### Blocking #2: Update `CFK12`/`CFK15` Theorem 5.5 Scope Note & `TARGET.md` Metadata (`PROOF.md` L18 & `TARGET.md` L6–9, L36, L52, L55)
- Update `PROOF.md` L18 from *"Publicly accessible excerpts of that theorem state $q$ as a conjunctive query"* to state the directly verified *ICDT 2012* OA PDF (p. 29) construction explicitly: $\tau : \forall x,u,u'\,(P(x,u) \land P(x,u') \to E(u,u'))$ (a single **acyclic** GAV tgd) and the **5-atom existential BCQ** $q = \exists x_1,x_2,x_3,u_1,u_2,u_3\,(R(x_1,x_2,x_3) \land P(x_1,u_1) \land P(x_2,u_2) \land P(x_3,u_3) \land S(u_1,u_2,u_3))$ — noting also the structural separation that any single acyclic GAV tgd has $\mathrm{PTIME}$ CQA for all atomic ground queries by `[1]` Theorem 3, so cyclicity of $F$ is necessary for atomic ground queries!
- Update `TARGET.md`:
  - Add `"OA:W2140466248"` to YAML `identifiers:` list (keeping `parse_target_md` valid).
  - Replace the stale Gate 2 TODO on L36/L55 with the verified `CateFK12.pdf` p. 29 clearance (noting `CFK15` `uchile.cl` bitstream is Anubis PoW-gated and not bypassed, corroborated via `CateFK12.pdf` + `arXiv:2306.15516` + `APS16`), and note Palomar CC0 (`data.palomar-registry.org/api/v1/results`) returned HTTP `200`, `0` hits.

### Minor #3: Strengthen `verify.py` Against Hand-Coded Closure & Monochromatic-Skip Criticism (`verify.py` L417–435 & `PROOF.md` L163)
- Currently in `verify.py`, `close_tf_5` is hand-coded without cross-checking against `RULES_5` symbolically, and `exact_search_repair_wo_ans_5` skips every monochromatic coloring on `K4`/`W6` (`checked_subsets == 0`) without invoking `close_tf_5` on $K_4$!
- **Fix:** Add (a) a small generic symbolic evaluator of `RULES_5` cross-checked against `close_tf_5` on representative subsets (zero float, deterministic), and (b) direct `close_tf_5` verification on $K_4$ (e.g., over all conflict-free $R$-subsets of $K_4$ where each vertex has $\le 1$ color, or at minimum over all $3^4 = 81$ maximal single-color-per-vertex subsets + all $2^{10} = 1{,}024$ non-`Check`/`Neq` subsets of $K_2$ directly verifying the exact 6 repairs omitting `Ans(0)`!), and update `PROOF.md` §7 to match accurately.

### Minor #4 (Optional): Clarify 3-Way Overload of Symbol `D` (`PROOF.md` L46–47, L92)
- Currently `D` denotes the uninterpreted constant domain, the 4th attribute name of `R` (2nd of `Check`/`T`), and the unary relation `D(A)` (L92 only notes relation vs domain). Optionally mention the attribute name too (or rename attribute `D` to `E`).

---

## 4. Verification Log & Gate 3 Residuals (Round 1 -> Round 2 PASS)
- **Round 2 Verification (`2026-12-22T02:32:30Z`):** Directly re-read updated `TARGET.md`, `PROOF.md`, and `verify.py` (never `notes/`):
  - Blocking #1 **CLOSED:** Added `## 8. References` `[1]–[5]` (`PROOF.md` L172–178) with CrossRef/DataCite-verified metadata & DOIs; replaced all raw `\ref{...}` macros (`L10, L20, L28, L71, L165`) with exact `arXiv:0809.1551v2` Definition 4 / Lemma 1 / Theorem 1 references.
  - Blocking #2 **CLOSED:** Updated `CFK12`/`CFK15` Theorem 5.5 scope note (`PROOF.md` L18–20, `TARGET.md` L37 & L56) with verified `CateFK12.pdf` p. 29 acyclic $\tau$ & 5-atom existential BCQ $q$ + acyclicity separation via `[1]` Theorem 3; added `"OA:W2140466248"` to `TARGET.md` YAML `identifiers:` and Palomar CC0 HTTP `200/0` receipt.
  - Minor #3 **CLOSED:** Added `close_tf_symbolic` (`sym=200` deterministic cross-check vs `close_tf_5`), 5-rule $K_2$ $2^{10}$ enumeration (`k2_wo=6`), and $K_4$ $3^4=81$ maximal conflict-free coloring check (ruling out all $22^4=234{,}256$ conflict-free $R$-subsets by monotonicity) in `verify.py`, and updated `PROOF.md` §7. Re-ran `.venv/bin/python -B -W error -u targets/staworko-0809.1551-full-tgd-atomic-conp/verify.py`: exit `0`, `AST_BAD: []`, `ALL SUITES PASS`.
  - Minor #4 **CLOSED:** Clarified 3-way `D` notation (domain / attribute / unary relation) on `PROOF.md` L94.
- Verified DOIs directly via CrossRef / DataCite (all HTTP `200`): `10.1016/j.is.2009.03.004`, `10.1145/2274576.2274580`, `10.1007/s00224-014-9586-0`, `10.4230/LIPIcs.ICDT.2016.21`, `10.1145/2699912`, `10.1145/303976.303983`, `10.1016/j.ic.2004.04.007`.
- Blind Flash helper `@staworko-audit-lit` completed 5-front audit (`/tmp/audit-lit-staworko-0809.md`) and was killed (`swarm{action:"kill"}`).
- `TARGET.md` frontmatter flipped to `status: audited` (`updated: 2026-12-22T02:32:30Z`) and validated via `tools.gen_index.parse_target_md`.
- **Gate 3 residuals to carry forward (`@watch-4`):** `CFK15` (`10.1007/s00224-014-9586-0`) direct PDF (Springer paywall / `uchile.cl` Anubis PoW — corroborated via OA `CateFK12.pdf` p. 29, `arXiv:2306.15516` KR 2025, `APS16` ICDT 2016), OpenAlex `cites:W2140466248` HTTP `429` (`23` of `52` OpenAlex citers beyond OCv2's `29`), S2 API HTTP `429`, DataCite ES `500/429` on `"full TGDs"`, DBLP HTTP `202`, `facebookresearch/atlas-lean` PR bodies HTTP `403`.
