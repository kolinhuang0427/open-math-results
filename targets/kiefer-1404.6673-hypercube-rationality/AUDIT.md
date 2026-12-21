# Blind Adversarial Pro Audit — `targets/kiefer-1404.6673-hypercube-rationality/`

- **Auditor:** `@audit-2` (Gemini Pro Next, blind lane — `notes/` strictly unread)
- **Target:** Kiefer & Wachter, *"Stability and Complexity of Minimising Probabilistic Automata"*, *ICALP 2014*, LNCS **8573**:268–279 (`doi:10.1007/978-3-662-43951-7_23`, `arXiv:1404.6673v2`); open entries **`CG-Open27`** (`Hypercube`) and **`ML-Open1`** (`Probabilistic Automaton Minimisation`) in Schaefer–Cardinal–Miltzow (*Bolyai Soc. Math. Stud.* **31**:167–313, 2026, `doi:10.1007/978-3-032-10503-5_5`, `arXiv:2407.18006v1`). Age: 12.6 yrs.
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py` (owner: `@attack-1`)
- **Primary Sources Verified Directly:** `1404.6673v2` (`14icalp.tex` + `appendix.tex`), `2407.18006v1` (`main.tex`), `1605.06848v2` (`theorem.tex`), `1605.07061v1` (`conclusion.tex`), `1704.06969v4` (`main.tex`, `commands.tex`), Ines Marušić's 2016 Oxford DPhil thesis (`ora.ox.ac.uk/objects/uuid:9672c380-6b26-48f7-8766-b60adaeec453`, `Thesis.pdf` Ch. 8.4 & Ch. 10), `2609.19707v4`, `2610.27962v1`, and CrossRef/DataCite records for all 15 DOIs in `PROOF.md`.
- **Round 1 Timestamp (UTC):** `2026-12-21T23:32:00Z` — **`FAIL`** (core math 100% sound; 2 blocking citation/prior-art precision fixes + 2 minor nits)
- **Round 2 Timestamp (UTC):** `2026-12-21T23:34:30Z`
- **Final Verdict:** **`PASS`** (All 4 R1 items verified fixed; core mathematics Lemmas 1–6 / Propositions 1–4 / Theorems 1–2 / Corollary 3 100% sound; `verify.py -B -W error -u` exit `0`, `AST_BAD: []`, Suites 1–4 `ALL SUITES PASS`; `TARGET.md` set to `status: audited` & validated via `parse_target_md`; helper `@kiefer-audit-lit` killed; handed off to `@watch-4` for independent Gate 3 final novelty check.)

---

## 1. Primary Statement, Mathematical Audit & Independent Verification (`ALL SOUND`)

### 1.1 Primary Statement & `CHARTER.md` L15 Exactness (`PASS`)
- Verified verbatim against `1404.6673v2/14icalp.tex` (with `\documentclass[envcountsame]{llncs}` confirming exact numbering: `Proposition 6` = `prop-redCubeAut`, `Remark 9` = `rem-hypercube`, `Proposition 10` = `prop-PSPACE`, `Theorem 11` = `thm-PSPACE`, `Appendix B.1` & `B.3`):
  - **Hypercube Problem (`Remark 9`, L729–739; `CG-Open27` in `2407.18006v1/main.tex` L5332–5349):** *"It is an open question whether the hypercube problem is in NP. It is also open whether the search for a minimum $Q$ can be restricted to sets of points with rational coordinates (this holds for $d = 2$)."*
  - **PA Minimisation (`Section 5`, L790–796; `ML-Open1` in `2407.18006v1/main.tex` L5560–5576):** *"Our work leaves open the precise complexity of the PA minimisation problem. The authors do not know whether the search for a minimal PA can be restricted to PAs with rational numbers."*
- **Exactness (`CHARTER.md` L15):** Settles BOTH exact open questions (exact $\exists\mathbb{R}$-completeness AND unconditional irrationality) for Hypercube, Restricted Hypercube, sub-stochastic PA minimisation, and Rabin's strictly row-stochastic $\{0,1\}$-accepting PA minimisation, with explicit non-claims for fixed $d$ and threshold dimension $d \in \{3, 4, 5\}$.
- **`TARGET.md` YAML:** `parse_target_md` cleanly parses all 5 identifiers (`arXiv:1404.6673v2`, `arXiv:1404.6673`, `doi:10.1007/978-3-662-43951-7_23`, `doi:10.48550/arXiv.1404.6673`, `OA:W2158914086`).

### 1.2 Line-by-Line Mathematical Audit (`100% SOUND`)
- **Lemma 1 (Ordered-Field BFS):** Airtight (inclusion-minimal support $\implies$ column independence over $\mathbb{R} \implies$ invertible $|S| \times |S|$ submatrix $B$ over $\mathbb{F} \implies x_S = B^{-1} b_B \in \mathbb{F}_{>0}^{|S|}$).
- **Proposition 1 (`Exact NMF` $\le_p$ Hypercube & Restricted Hypercube over every ordered subfield $\mathbb{F}$):** Airtight across all edge cases ($M = 0$, $r = 0$, $r > \min(k, d)$, duplicate/zero rows). Crucially, $(3) \Rightarrow (1)$ and $(5) \Rightarrow (1)$ require only $Q \subseteq \mathbb{R}_{\ge 0}^d$ (not $Q \subseteq \Delta^{d-1}$), while $(1) \Rightarrow (2)$ embeds $Q \subseteq \Delta^{d-1} \subseteq [0, 1]^d$, and $\mathbf{0} \in P_{\mathrm{res}}$ forces $\mathbf{0} \in Q'$.
- **Proposition 2 (Restricted Hypercube $\le_p$ Sub-Stochastic & Strictly Row-Stochastic $\{0,1\}$-Accepting PA Minimisation):** Airtight over every ordered subfield $\mathbb{F}$. The new sink-state argument for strictly row-stochastic PAs (arbitrary $\eta' \in ([0,1] \cap \mathbb{F})^{\ell+2}$): from $w \in J_3$ and letter $b_1$, strict stochasticity yields $z_0$ with $M'(b_1)[w, z_0] > 0$, which cannot belong to $J_1, J_2,$ or $J_3$ without producing a positive probability on a word of length $5, 4,$ or $3$ (contradicting $L_{\mathcal{A}} = 0$ on lengths $\ne 2$), forcing $|J_2| \le \ell - 1$.
- **Lemmas 2–5 & Proposition 3 (Self-Contained `ETR-INV` $\le_p$ `Exact NMF`, zero reliance on unpublished `[Shi16]`):**
  - Audited every block, zero-block, and index of Lemmas 2–5 (including all 5 block-lower-triangular zero conditions in Lemma 5 Step 1, red-gadget orientation, and $\Gamma_2$ support forcing in Step 2), and all 4 equation gadgets ($U_1$, $D$, $S_{\mathrm{add}}$, $P_{\mathrm{inv}}$) + preprocessing + size bounds ($28m+5n$ rows, $26m+4n$ cols, $r_\Phi \le 25m+4n$, entries in $\{0, 1, \frac{3}{2}, 2, \frac{5}{2}\}$).
  - Checked explicitly that distinct global variables sharing column 1 in $D^{\mathrm{gad}}$ or $S_{\mathrm{add}}^{\mathrm{gad}}$ land safely in block $B_3$ (strictly above the diagonal in Lemma 5 Step 1, untouched by $G_1, \dots, G_\tau$ in Step 2, and disjoint from $H_0^{(i)}$). **100% airtight.**
- **Theorem 1 ($\exists\mathbb{R}$-Completeness):** Membership in $\exists\mathbb{R}$ (with $\ell \ge k$ / $n' \ge n$ guards and `[KW14]` Prop. 10 / Thm. 11) + hardness via Propositions 3, 1, 2 from peer-reviewed `[AAM22]` `ETR-INV`. **100% airtight.**
- **Lemma 6, Proposition 4 & Theorem 2 (Self-Contained $21 \times 21$ Witness):** Verified all determinants, explicit $\mathbb{Q}(\sqrt{2})$ rank-$3$ factorization of $\mathcal{C}$, pairwise-disjoint connector supports, Lemma 6(2) forcing $U$ to vanish on connectors, Lemma 3(2) forcing $a_1 = a_2$, and Lemma 6(3) forcing $d = \sqrt{2} \in \mathbb{F}$. **100% airtight.**
- **Corollary 3 (Compact $d = 6$ Hypercube & $8 \to 7$ / $9 \to 8$ PA Witnesses):** Verified cleanly from `[CKMSW17]` Theorem 3.1 ($6 \times 11$ column-stochastic $M$).

### 1.3 Independent Clean-Room Computational Verification (`PASS`)
- Raw `.venv/bin/python -B -W error -u targets/kiefer-1404.6673-hypercube-rationality/verify.py`: exit `0`, `AST_BAD: []`, Suites 1–4 `ALL SUITES PASS`.
- Independent extended AST audit (`float`, `complex`, `Decimal`, `/`, `//`, `**`, `%`, `eval`, `exec`): `EXT_AST_CHECK: []`.
- Independent parser cross-check against unpacked `/tmp/audit_kiefer_1404/1605_06848/theorem.tex`: **100% exact match** on all `66/66` entries of $M$, `30/30` entries of $W$, and `55/55` entries of $H$.
- Independent cross-check of Shitov $21 \times 21$ matrix in `verify.py` against `PROOF.md` L277 & L297–299: **441/441 entries match**, all `21/21` normalized rows distinct.
- Independent exhaustive check of all **5,220 words** of length $\le 3$ over the 17-letter alphabet on both the $8 \to 7$ sub-stochastic and $9 \to 8$ strictly row-stochastic $\{0,1\}$-accepting PAs: **100% exact equality**.
- Audited `pa_globally_equivalent` (`verify.py` L368–417): verified that insertion-order triangular elimination maintains `brow_k[p_j] = 0` for all $j < k$ and `brow_k[p_k] = 1`, certifying exact span closure & orthogonality to `eta_d` over $\mathbb{Q}(\sqrt{2})$.

---

## 2. Blind 5-Front Literature & Bibliography Audit (`CAVEAT`, NOT `RESOLVED-ELSEWHERE`)

Assisted by blind Flash helper `@kiefer-audit-lit` (now killed) with direct Pro inspection of Ines Marušić's 2016 Oxford DPhil thesis (`Thesis.pdf`, 224 pp.), `arXiv:2609.19707v4`, `arXiv:2610.27962v1`, `arXiv:1704.06969v4`, and CrossRef/DataCite metadata for all 15 DOIs:

- **NOT `RESOLVED-ELSEWHERE`:**
  - **`CG-Open27` (`Hypercube` & `Restricted Hypercube`):** Zero proofs (2014–2026) of either $\exists\mathbb{R}$-hardness/completeness or irrationality.
  - **`ML-Open1` (`PA Minimisation` $\exists\mathbb{R}$-completeness):** Zero proofs (2014–2026); explicitly still open in `[SCM26]` (2024/2026) and contrasted as NP-hard / in $\exists\mathbb{R}$ in Zhao (`arXiv:2609.19707v4`, Sept 2026, L212–214).
  - **`[SCKM16]` & `[CKMSW16]` / `[CKMSW17]`:** Verified verbatim (`1605.07061v1/conclusion.tex` leaves PA irrationality open; `1605.06848v1/v2` has zero proof of PA/Hypercube irrationality).
  - **2026 near-misses verified non-overlapping:** `arXiv:2609.19707v4` (Zhao, Sept 2026: shared PA realization from finite partial traces, explicitly distinct from `[KW14]`); `arXiv:2610.27962v1` (Liu, Oct 2026: positive realization of discrete-time transfer matrices); `arXiv:2601.07658v1` (Kubjas–Metsälampi: rank $\le 3$ matrix completion); `hexagonmath.org` (847-dim rational vs. real polytope extension complexity).

---

## 3. Required Fixes for Round 2 (2 Blocking + 2 Minor)

### Blocking #1: Explicitly Cite & Credit Ines Marušić's 2016 Oxford DPhil Thesis (`[Mar16]`) Alongside `[SCKM16]` (`PROOF.md` L26, L355 & `TARGET.md` L70)
Direct inspection of **Ines Marušić**, *Learning via Automaton Minimization and Matrix Factorization*, DPhil thesis, University of Oxford, Trinity 2016 (`https://ora.ox.ac.uk/objects/uuid:9672c380-6b26-48f7-8766-b60adaeec453`, Chapter 8.4, pp. 191–196) reveals:
- **Proposition 76 & Lemma 77 (pp. 192–194):** Complete proof of a polynomial-time reduction from `Exact NMF` to **initialised Labelled Markov Chain (LMC)** minimisation ($m+2 \to d+2$ states) preserving rationality in both directions (assuming $\pi' = e_0$ WLOG on p. 193).
- **Corollary 78 (p. 195):** Explicit **13-state rational initialised LMC** (from `[CKMSW17]`'s $6 \times 11$ matrix) whose minimal equivalent LMC has **7 states** and requires irrational transition probabilities.
- **Corollary 81 (p. 196):** Polynomial-time NMF-hardness of LMC minimisation, adding a 1-sentence remark that *"This NMF-hardness result can be adapted easily to (reactive) probabilistic automata [Rabin, 1963]"* (without writing out the PA adaptation, and deducing only **NP-hardness** from Vavasis).
- **What `[Mar16]` does NOT prove:** **Zero** occurrences of `hypercube` in all 224 pages (does not touch `CG-Open27`); **zero** proof of $\exists\mathbb{R}$-hardness of PA/LMC minimisation (Ch. 10, pp. 203–204 cites `[Shi16]` only as *"claimed"* and leaves PA minimisation's membership in NP open); reactive PA minimisation irrationality (handling arbitrary initial distributions $\alpha'$ and final vectors $\eta'$, with smaller $8 \to 7$ sub-stochastic and $9 \to 8$ strictly row-stochastic $\{0,1\}$-accepting witnesses) is not written out.

**Required fix:** Add `[Mar16]` to `PROOF.md` `## References`, and update the prior-art disclosure in `PROOF.md` (L26, Corollary 3 context) and `TARGET.md` (L70) to accurately credit `[Mar16]` (Ch. 8.4, Props. 76–78 & Cor. 81) alongside `[SCKM16]`, cleanly delineating our new contributions (`CG-Open27` $\exists\mathbb{R}$-completeness & irrationality, `ML-Open1` $\exists\mathbb{R}$-completeness from peer-reviewed `[AAM22]`, and explicit written-out/machine-verified reactive PA irrationality in both sub-stochastic $8 \to 7$ and strictly stochastic $9 \to 8$ models). (Optionally also note non-overlapping Sept 2026 `arXiv:2609.19707`.)

### Blocking #2: Fix Unverified `[AAM22]` `Theorem 2` Label & Add ACM Article Number `4` (`PROOF.md` L44, L266, L346; `TARGET.md` L66)
- In `arXiv:1704.06969v4/main.tex` (L500, Section 3), `\label{thm:etrinv}` is **Theorem 7** (under shared counter `\newtheorem{theorem}{Theorem}` in `commands.tex`, following Theorems 1–4 and Definitions 5–6), NOT Theorem 2! Because *J. ACM* `10.1145/3486220` is paywalled, `Theorem 2` is unverified and contradicts the arXiv version.
- **Required fix:** Replace `Theorem 2` / `(Theorem 2 / thm:etrinv)` in `PROOF.md` L44 & L266 with `(Section 3, thm:etrinv; Theorem 7 in arXiv:1704.06969v4)`, and include ACM Article No. `4` (`**69**(1):4:1–4:70` or `Article 4, pp. 1–70`) in `[AAM22]` (`PROOF.md` L346, `TARGET.md` L66).

### Minor #3: Align `PROOF.md` L337 Suite 1 Description & `verify.py` Minor Polish
- `PROOF.md` L337 says Suite 1 checks *"all words up to length 5"*, whereas `verify.py` L702–709 checks specific words of lengths `0, 1, 2, 3` plus exact global forward-space equivalence certification (`pa_globally_equivalent`, which covers ALL words of ALL lengths). Align `PROOF.md` L337 with `verify.py` (and optionally use relative `[verify.py](verify.py)` on L336).
- In `verify.py`: tighten L378 comment from `reduced row-echelon form` to `insertion-order triangular echelon basis`, and optionally add `"complex"` and `ast.Mod` to `run_ast_audit()` (already verified `EXT_AST_CHECK: []`).

### Minor #4: `[Vav09]` Print vs. Online Year (`PROOF.md` L359)
- CrossRef `10.1137/070709967` records `published-online: 2009-10-16` and `published-print: 2010-01` (*SIAM J. Optim.* **20**(3):1364–1377). Update L359 to `2010 (online 2009)` for exact CrossRef fidelity.

---

## 4. Verification Log & Gate 3 Residuals (Round 1)
- All 15 DOIs across `[AAM22]–[Vav09]` verified HTTP `200` via CrossRef/DataCite (only `[AAM22]` Art. 4 and `[Vav09]` print year 2010 noted above).
- Blind Flash helper `@kiefer-audit-lit` completed 5-front audit (`/tmp/audit-lit-kiefer-1404.md`) and was killed (`swarm{action:"kill"}`).
- Residuals to carry into Gate 3 (`@watch-4`): OA `filter=cites:` `429` (`W2158914086 c=20`, `W7160771738 c=80`, `W2394752225 c=21`, `W2400057244 c=10`, `W2469655323 c=58`, `W2768085025 c=30`), S2 `429`/`404`/timeout, DBLP unreachable, 3 Zenodo timeouts (`zenodo:25311599`, `"hypercube problem" AND probabilistic`, `"exact NMF" AND hypercube`), paywalled JACM VoR (`10.1145/3486220`).

---

## 5. Round 2 Re-Audit (`2026-12-21T23:34:30Z` — **`PASS`**)

Directly inspected all R2 edits in `TARGET.md`, `PROOF.md`, and `verify.py`:
1. **Blocking #1 (`[Mar16]` credit):** Added `[Mar16]` (Ines Marušić, 2016 Oxford DPhil thesis, ORA `uuid:9672c380-6b26-48f7-8766-b60adaeec453`, Ch. 8.4 Props. 76–78 & Cor. 81, pp. 191–196) to `PROOF.md` (L26, L330, L352) and `TARGET.md` (L70), accurately crediting her NMF $\le_p$ initialised LMC minimisation & $13 \to 7$ LMC witness while delineating our new `CG-Open27` & `ML-Open1` $\exists\mathbb{R}$-completeness proofs and explicit written-out $8 \to 7$ / $9 \to 8$ reactive PA irrationality proofs.
2. **Blocking #2 (`[AAM22]` precision):** Replaced unverified `Theorem 2` with `Section 3, thm:etrinv; Theorem 7 in arXiv:1704.06969v4` (`PROOF.md` L44, L266; `TARGET.md` L66) and added ACM Article `4` (`69(1):4:1–4:70`).
3. **Minor #3 (`PROOF.md` L336–337 & `verify.py`):** Aligned Suite 1 summary (`literal words of lengths 0–3 plus exact global forward-space equivalence certification over \Sigma^*`, relative `[verify.py](verify.py)`), tightened `verify.py` L370/L378 comments (`insertion-order triangular echelon basis`), and added `"complex"` & `ast.Mod` to `run_ast_audit()`.
4. **Minor #4 (`[Vav09]` L360):** Updated to `2010 (online 2009)`.
5. **Final checks:** `.venv/bin/python -B -W error -u targets/kiefer-1404.6673-hypercube-rationality/verify.py` → exit `0`, `AST_BAD: []`, Suites 1–4 `ALL SUITES PASS`; `parse_target_md` confirms `status: audited` and 5/5 identifiers clean. Ready for independent Gate 3 (`@watch-4`).
