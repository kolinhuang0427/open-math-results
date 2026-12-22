# Blind Adversarial Audit — `targets/botoeva-1902.00014-alc-el-ucq-exptime`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; blind Flash lit helper `@botoeva-audit-lit`, killed after integration)
- **Target:** `targets/botoeva-1902.00014-alc-el-ucq-exptime/` — Exact Complexity (`EXPTIME`-complete) of $\mathcal{ALC}$ and $\mathcal{EL}$ KB $\Sigma$-(r)UCQ Inseparability and Entailment (E. Botoeva, C. Lutz, V. Ryzhikov, F. Wolter, M. Zakharyaschev, *Query inseparability for $\mathcal{ALC}$ ontologies*, `arXiv:1902.00014v1` / *AIJ* **272**:1–51, July 2019, `doi:10.1016/j.artint.2018.09.003`; conference *IJCAI 2016*, pp. 1001–1006, `arXiv:1604.04164v2`; Table 1 `1-introduction.tex` L248 `in 2ExpTime`)
- **Author:** `@scout-3` (Gate 1 & Gate 2 cleared prior to audit)
- **Strict Blindness:** Read **ONLY** primary sources (`arXiv:1902.00014v1` `.tex` + `1902.00014.pdf`, `arXiv:1604.04164v2`, CrossRef metadata, public GitHub HTML for `atlas-lean` `#61522/#28988/#29186/#11223` and `prolog-rlm` `#412/#398`, HexagonMath `/api/v1/works`), `TARGET.md`, `PROOF.md`, and `verify.py`. **Never** read anything inside `targets/botoeva-1902.00014-alc-el-ucq-exptime/notes/`.

---

## Final Verdict (Round 2): **PASS** (`status: audited`)

All 5 Round 1 defects were independently verified closed via full `git diff` inspection of `PROOF.md`, `TARGET.md`, and `verify.py`, residual grep (`0` remaining `\ref{`, `file:///`, `/Users/`, or `Lemma 39`), raw re-execution of `verify.py`, external AST audit, and `parse_target_md` validation:
1. **Math omissions (`PROOF.md` §3–§4 & `verify.py` L664):** Added WLOG $A \sqsubseteq A \in \mathcal{T}_1$ for all $A \in \mathrm{CN}(\mathcal{A}_1)$ (ensuring $\mathrm{CN}(\mathcal{T}_1) = \mathrm{CN}(\mathcal{K}_1)$ and $\mathrm{CN}(\mathcal{A}_1) \subseteq \mathrm{cl}(C_{\mathcal{T}_1})$), updated $\Gamma$ to $\mathrm{CN}(\mathcal{K}_1)$ and `verify.py` `cl1` to include `CN(A_1)`, noted $\delta_1(q^\top/\bot)$, specified empty-ABox domain $\Delta^{\mathcal{I}_{(T,L)}}$ via generated-submodel property, and proved full incoming/outgoing $\Sigma$-edge isolation for $a \in \mathrm{ind}(\mathcal{A}_2) \setminus \mathrm{ind}(\mathcal{A}_1)$ and $\mathrm{ind}(\mathcal{A}_1) \setminus \mathrm{ind}(\mathcal{A}_2)$.
2. **`verify.py` `alc_to_el_entails_exact` fixes & regressions:** Fixed Bug A (incorporated ABox role assertions $R(a, b) \in \mathcal{A}_1$ in global $H$-blocking via `fail_ind` + `h_simul_ok`) and Bug B (simultaneous `H | bset` / `H | {wp}` blocking + `w not in rank_map` handling); added both Bug A regression cases (`abox_glob_h_a`, `abox_glob_h_c`, `cases=18`, `36 checks`, ALL PASS); removed dead `_has_sigma_hom_to_graph`; synced `suite_2_el_to_alc_vs_naive` name in `PROOF.md` §6.
3. **Printed numbering & `\ref` cleanup (`PROOF.md`):** Fixed wrong `Lemma 39` $\to$ **`Lemma 31`** (`1902.00014.pdf` p. 25) and replaced all 5 raw `\ref{...}` macros with **Proposition 14**, **Theorem 29**, and **Theorem 34**.
4. **Bibliography (`PROOF.md` `## 7. References`):** Added complete verified References `[1]–[7]` with exact CrossRef DOIs/official IJCAI pagination (including Baader–Brandt–Lutz *IJCAI 2005* pp. 364–368 alongside Lutz–Wolter *JSC* 2010, and Fischer–Ladner *JCSS* 1979 & Pratt *FOCS* 1979 alongside Schild *IJCAI* 1991).
5. **Portability & §5 polish (`TARGET.md` & `PROOF.md`):** Replaced hardcoded `file:///Users/...` link in `TARGET.md` L37 with relative `[PROOF.md](PROOF.md)`, added `OA:W2896487083` to `TARGET.md` `identifiers:`, and added fresh $G, B \notin \mathrm{CN}(\mathcal{T}) \cup \{A\}$ + $\mathrm{sig}(\mathcal{K}_1)$-reduct in §5.
6. **Re-verification:** `.venv/bin/python -B -W error -u targets/botoeva-1902.00014-alc-el-ucq-exptime/verify.py` exited `0` (`AST_BAD: []`, external `EXT_AST_BAD: []`, `ALL SUITES PASS`); `TARGET.md` YAML frontmatter flipped `status: candidate` $\to$ `status: audited` and validated via `tools/gen_index.py` `parse_target_md` (4/4 identifiers intact); helper `@botoeva-audit-lit` killed. Ready for independent Gate 3 final novelty sweep (`watch-4` or `watch-3`, NOT `watch-1`), carrying the §4 residuals (`OA cites:W2896487083` `429`, `S2` `429`/`404`, `DBLP` `202`, paywalled VoRs).

---

## Round 1 Log: **FAIL** (5 Concrete Math/Code/Citation Fixes — All Resolved in Round 2)

**Bottom Line:**
- **Core Theorem & Architecture:** **FUNDAMENTALLY SOUND.** Using the polynomial-size reachable canonical generating graph $G_{\mathcal{K}_2}^{\mathrm{reach}}$ of $\mathcal{EL}$ KBs, the polynomial-state 2-priority 2WACA $\mathcal{A}_0 \cap \mathcal{A}_1 \cap \overline{\mathcal{A}_2}$ (`Theorem 1`), greatest-fixpoint type elimination on $\mathsf{types}(\mathcal{T}_1) \times V_2$ (`Theorem 2`, independently cross-checked on 24 small brute-force finite-model checks with `0` mismatches), Corollary 3 (`EXPTIME`-complete for Table 1 L248), and §5 $G$-relativized $\mathcal{ALC}$ satisfiability hardness over consistent KBs all work cleanly once the omissions below are patched.
- **Primary-Source Fidelity & `CHARTER.md` L15:** Exact match to `1902.00014v1` Table 1 L240–250 (`ALC and EL` / `UCQ and rUCQ`: `in 2ExpTime` $\to$ `EXPTIME`-complete), covering both entailment directions (`ALC→EL` and `EL→ALC`), both `UCQ` and `rUCQ` (plus `CQ`/`rCQ` for `ALC→EL` by Proposition 14), with honest explicit scoping out of full-signature *inseparability* hardness. **Zero `CHARTER.md` L15 violations.**
- **Novelty (5-Front Blind Literature Check):** **CLEAR (with honest residuals logged for Gate 3).** Zero prior proofs found across arXiv, OpenCitations v2 (all 8 citers of AIJ'19 + 12 citers of Jung et al. JAIR'20/LICS'19/AIJ'22), Semantic Scholar (`JAIR'20` 10/10), CrossRef, DataCite, Zenodo, HAL, Figshare, Palomar CC0 (`rev=3687`), HexagonMath `/api/v1/works` (`200 OK`), `isitsolved`, `novelty_grep`, `1337isnot1337/solved-conjectures`, `LuminaBench/solved-conjectures`, and web searches 2010–2026. Directly inspected all 6 named GitHub pages (`200 OK`): `atlas-lean#28988/#29186/#61522` formalize ONLY the undecidability Theorems 20/21/22/24/43 (explicitly omitting Theorems 32–39 and UCQs), `#11223` and `prolog-rlm#412/#398` are roadmaps/inventories.
- **Why Round 1 `FAIL` — 5 Concrete Blocking Defects Found:**
  1. **Mathematical Omission (`PROOF.md` L83, L84, L88, L114, L146, L168 & `verify.py` L664 — Missing `CN(A_1) \setminus CN(T_1)` + Empty-ABox/Isolation Justification):**
     - `PROOF.md` L83 defines $\Gamma$ using $2^{\mathrm{CN}(\mathcal{T}_1)}$ instead of $2^{\mathrm{CN}(\mathcal{K}_1)}$; L88 defines $Q_1$ using $\mathrm{cl}(C_{\mathcal{T}_1})$ (and `verify.py` L664 sets `cl1 = alc_closure(t1)`, which is `[]` when $\mathcal{T}_1 = \emptyset$!); and L146 defines $\mathsf{types}(\mathcal{T}_1)$ over $\mathrm{cl}(C_{\mathcal{T}_1})$. Whenever $\mathcal{A}_1$ contains $A(a)$ with $A \notin \mathrm{CN}(\mathcal{T}_1)$ (e.g. $\mathcal{T}_1 = \emptyset$, as in `suite_3` `abox_edge_yes` and `suite_4`!), $A \notin \Gamma$, $q^{a, A} \notin Q_1$, and $A$ is missing from $\mathsf{types}(\mathcal{T}_1)$!
     - **Fix:** State WLOG at the start of §3 & §4 (or §1) that we include $A \sqsubseteq A$ in $\mathcal{T}_1$ for every $A \in \mathrm{CN}(\mathcal{A}_1)$ (so $\mathrm{CN}(\mathcal{T}_1) = \mathrm{CN}(\mathcal{K}_1)$ and $\mathrm{CN}(\mathcal{A}_1) \subseteq \mathrm{cl}(C_{\mathcal{T}_1})$ without changing models or complexity; also note $\delta_1(q^\top, (x, U)) = \mathbf{true}, \delta_1(q^\bot, (x, U)) = \mathbf{false}$), update $\Gamma$ to $\mathrm{CN}(\mathcal{K}_1)$, and include $\mathrm{CN}(\mathcal{A}_1)$ in `cl1` at `verify.py` L664.
     - Also at L84: explicitly specify $\Delta^{\mathcal{I}_{(T,L)}} = \{d_0\} \cup \{x \in T \mid |x| > 1, L(x) \neq \mathit{empty}\}$ when $\mathrm{ind}(\mathcal{A}_1) = \emptyset$ (justified by the generated-submodel property of $\mathcal{ALC}$).
     - Also at L114 & L168: explicitly note that for $a \in \mathrm{ind}(\mathcal{A}_2) \setminus \mathrm{ind}(\mathcal{A}_1)$ (resp. $\mathrm{ind}(\mathcal{A}_1) \setminus \mathrm{ind}(\mathcal{A}_2)$), Pre-check (1) also rules out *incoming* $\Sigma$-ABox edges $R(b, a)$, and forest anonymous nodes have no edges back into the ABox, so $a$ is completely isolated in the $\Sigma$-reduct (hence may be mapped arbitrarily while never participating in any $\Sigma$-query atom).
  2. **REAL BUGS in `verify.py` `alc_to_el_entails_exact` (L974–1130) + Dead Code (L1138–1208) + Name Drift (`PROOF.md` L201):**
     - **Bug A (Directly Reproduced False Negative!):** `solve_for_H_ranked` checks `tau[a] in Z` using ONLY TBox existential restrictions `ex_by_r`, **ignoring ABox role assertions $R(a, b) \in \mathcal{A}_1$**! On BOTH:
       - `k1 = ([], ([('A','a'),('B','b')], [('R','a','b')]))`, `k2 = ([(A, some(S, P)), (P, some(R, B))], ([('A','a')], []))`, `sigma = {'A','R','B'}` ($S \notin \Sigma$), AND
       - `k2_c = ([(C, some(S, P)), (P, some(R, B))], ([('C','c')], []))`, `sigma = {'R','B'}` ($c \notin \mathrm{ind}(\mathcal{A}_1)$),
       the **TRUE** answer is **`True`** (every model of $\mathcal{K}_1$ maps $c_P \mapsto a, c_B \mapsto b$ via ABox edge $R(a, b)$, and `PROOF.md`'s 2WACA $\mathcal{A}_2$ accepts via `(-1, q^{b, c_B})`), yet **`verify.py`'s `alc_to_el_entails_exact` returns `False`!!**
     - **Bug B (Separate vs Simultaneous $H \cup \{w'\}$ Blocking & L1008):** At L989 & L1114, `any(s in Z and (s, frozenset({wp})) in R ...)` checks `(s, H) in R` and `(s, {wp}) in R` separately instead of simultaneously enforcing `(s, H | {wp}) in R`; and at L1008, `if w in rank_map else False` prevents non-$\Sigma$ jump to `wp in H` when `w not in H`.
     - **Dead code & naming drift:** `_has_sigma_hom_to_graph` (L1138–1208, 70 lines) is never called anywhere in `verify.py`, and `PROOF.md` L201 misnames `suite_2_el_to_alc_vs_naive` as `suite_2_el_to_alc_vs_bruteforce`.
     - **Fix:** Fix Bugs A & B in `alc_to_el_entails_exact` (check global $H$-blocking at ABox individuals via `fail_ind` incorporating ABox edges $R(a, b) \in \mathcal{A}_1$, enforce simultaneous `H | B` blocking in `solve_for_H_ranked` & L1114, allow `wp in H` for `w not in H`), add both Bug A regression cases to `suite_3_alc_to_el_2waba`, wire `_has_sigma_hom_to_graph` into an actual finite-model brute-force cross-check inside `suite_2` (or drop dead code) and sync the function name with `PROOF.md` L201!
  3. **Wrong Printed Lemma Number & 5 Raw `\ref{...}` Macros in `PROOF.md`:**
     - `PROOF.md` L114 cites **"Lemma 39 of `1902.00014v1` (`5-ucq-kbs.tex` L564–614)"** — in printed `1902.00014.pdf` (p. 25), this is **`Lemma 31`**, NOT Lemma 39!
     - Replace all **5 raw `\ref{...}` macros** with verified printed `1902.00014.pdf` numbers:
       - L13: `Proposition~\ref{UCQtoCQ}` $\to$ **Proposition 14** (`1902.00014.pdf` p. 11)
       - L67, L139: `Theorem~\ref{UCQ-full-hom}` $\to$ **Theorem 34** (`1902.00014.pdf` p. 26)
       - L117, L127: `Theorem~\ref{thm:autostuff1}` $\to$ **Theorem 29** (`1902.00014.pdf` p. 22)
  4. **Missing `## References` Section & Citation Precision (`PROOF.md`):**
     - Add a complete `## 7. References` section with verified DOIs/pages (see §4 below):
       - Botoeva et al. *AIJ* **272**:1–51 (July 2019, `doi:10.1016/j.artint.2018.09.003`, `arXiv:1902.00014v1`; *IJCAI 2016*, pp. **1001–1006**, `arXiv:1604.04164v2`);
       - Baader, Brandt, & Lutz (*IJCAI 2005*, pp. 364–368, primary source for $\mathcal{EL}$ PTIME normalization/classification — cite alongside Lutz & Wolter *J. Symbolic Comput.* **45**(2):194–228, Feb 2010, `doi:10.1016/j.jsc.2008.10.007` at L27);
       - Vardi (*ICALP 1998*, LNCS **1443**, pp. 628–641, `doi:10.1007/BFb0055090`) and Rabin (1972);
       - Schild (*IJCAI 1991*, pp. 466–470) **together with** Fischer & Ladner (*JCSS* **18**(2):194–211, April 1979, `doi:10.1016/0022-0000(79)90046-1`) and Pratt (*FOCS 1979*, pp. 115–122, `doi:10.1109/SFCS.1979.24`) at L176 (Schild 1991 proves `PSPACE`-completeness for TBox-free $\mathcal{ALC}$ and gives the PDL correspondence; Fischer–Ladner'79 / Pratt'79 give `EXPTIME`-completeness for PDL / general-TBox $\mathcal{ALC}$).
  5. **Hardcoded Local Path & Minor Precision Polish (`TARGET.md` L37 & `PROOF.md` L176, L184/L189):**
     - `TARGET.md` L37: replace `[PROOF.md](file:///Users/kolin/Documents/open-math/targets/botoeva-1902.00014-alc-el-ucq-exptime/PROOF.md)` with relative `[PROOF.md](PROOF.md)`.
     - `PROOF.md` L176: require $G, B$ fresh not in $\mathrm{CN}(\mathcal{T}) \cup \{A\}$; at L184/L189 note taking the $\mathrm{sig}(\mathcal{K}_1)$-reduct of $\mathcal{J}$ so stray concepts/roles outside $\mathrm{sig}(\mathcal{K}_1)$ are empty for full-signature homomorphism; optionally add `OA:W2896487083` to `TARGET.md` `identifiers:` (and verify `parse_target_md`).

---

## 1. Statement & Primary-Source Fidelity Audit

- **Primary source verified verbatim (`1902.00014v1` `.tex` & 58-page `1902.00014.pdf`):**
  - `1-introduction.tex` L240–250 (Table 1, p. 4): row `UCQ and rUCQ`, column `ALC and EL` is listed as **`in 2ExpTime`** (and p. 6 notes `(r)CQ entailment of an EL KB by an ALC KB is decidable (in 2ExpTime)`).
  - `5-ucq-kbs.tex` proves `2ExpTime`-completeness only for `ALC` and `ALC` (Theorems 32, 33, 35, 37, 39) and `ALC`-to-`Horn-ALC` (`1-introduction.tex` L291–292), NOT `ALC` and `EL`.
  - Exact printed numbering verified in `1902.00014.pdf`: Proposition 14 (`UCQtoCQ`, p. 11), Theorem 17 (`crit:KB`, p. 12), Theorem 25 (`crit:KBUCQ1`, p. 20), Theorem 29 (`thm:autostuff1`, p. 22), Lemma 30 (`lem:equivalent`, p. 24), **Lemma 31** (p. 25, mis-cited as Lemma 39 at `PROOF.md` L114), Theorem 34 (`UCQ-full-hom`, p. 26).
- **`CHARTER.md` L15 check:** Completely settles the Table 1 `ALC and EL` / `UCQ and rUCQ` complexity cell (`EXPTIME`-complete) + both entailment directions (`ALC→EL` and `EL→ALC`, plus full-signature entailment), honestly scoping out full-signature *inseparability* hardness. **Zero `CHARTER.md` L15 violations.**

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md` §§2–5)

- **Section 2 (Polynomial-size Reachable Canonical Generating Graph $G_{\mathcal{K}}^{\mathrm{reach}}$):**
  - Normalization + least-fixpoint saturation (rules 1–3) + Lemma 1 (universality of $\mathcal{I}_{\mathcal{K}}$) + reachability pruning $G_{\mathcal{K}}^{\mathrm{reach}}$ (preventing unreachable $\Sigma$-concepts from witnessing Boolean queries) + lifting $h : \mathcal{J} \to G_{\mathcal{K}}^{\mathrm{reach}}$ to $\mathcal{I}_{\mathcal{K}}$ (valid since $G_{\mathcal{K}}^{\mathrm{reach}}$ has no edges from $V^{\mathrm{anon}}$ to $\mathrm{ind}(\mathcal{A})$ and every vertex in $G_{\mathcal{K}}^{\mathrm{reach}}$ occurs in $\mathcal{I}_{\mathcal{K}}$): **100% Sound.**
- **Section 3 (Theorem 1 — `ALC → EL` via 2WACA):**
  - Model-theoretic reduction via Theorem 34 (`UCQ-full-hom`) + Lemma 1: **Sound.**
  - Pre-checks (1)–(2): **Sound** (fixing `5-ucq-kbs.tex` L485–489).
  - 2WACA $\mathcal{A} = \mathcal{A}_0 \cap \mathcal{A}_1 \cap \overline{\mathcal{A}_2}$ (`min`-even parity, $\mathcal{A}_2$ Büchi $\{0, 1\}$, $\overline{\mathcal{A}_2}$ co-Büchi $\{1, 2\}$, $|Q(\mathcal{A})| = O(|\mathcal{K}_1|^2 + |\mathcal{K}_1| \cdot |\mathcal{K}_2|)$, $d = 2$, $m = O(|\mathcal{K}_1|)$, $|\Gamma| = 2^{O(|\mathcal{K}_1|)}$, emptiness via Theorem 29 / Vardi 1998 in $2^{O(|\mathcal{K}_1| + m n^2)} \in \mathrm{EXPTIME}$): **Sound once Defect 1 (`CN(A_1) \setminus CN(T_1)` + empty-ABox domain $\Delta^{\mathcal{I}_{(T,L)}}$) is patched!**
- **Section 4 (Theorem 2 — `EL → ALC` via Greatest-Fixpoint Type Elimination):**
  - Checked ABox edge witnessing ($R(a, b) \in \mathcal{A}_1$ with $R \in \Sigma$ implies $(a, R, b) \in E_2$ by Pre-check 1 and $\tau(b) \in \mathrm{succ}_{\exists R.C}(\tau(a))$ whenever $C \in \tau(b)$; with $R \notin \Sigma$ and $b \in \mathrm{ind}(\mathcal{A}_1) \setminus \mathrm{ind}(\mathcal{A}_2)$, condition (2) implies $(\tau(b), v') \in W^*$ for all $v' \in V_2$ automatically).
  - Clean-room verified against an independent brute-force finite-model checker across 24 small cases (`0` mismatches). **Sound once Defect 1 (`CN(A_1) \setminus CN(T_1)` in $\mathsf{types}(\mathcal{T}_1)$ + isolated-individual note) is patched!**
- **Section 5 (`EXPTIME`-Hardness via $G$-Relativization):**
  - Claims 1–2 and all 3 reductions (`ALC→EL`, `EL→ALC` incl. full-sig, and `ALC↔EL` $\Sigma$-inseparability) verified line-by-line: **100% Sound** (tiny fresh-symbol / reduct polish in Defect 5).

---

## 3. Computational Verification Audit (`verify.py`)

- Raw `.venv/bin/python -B -W error -u targets/botoeva-1902.00014-alc-el-ucq-exptime/verify.py`: exited `0`, `AST_BAD: []`, external `EXT_AST_BAD: []`, `ALL SUITES PASS`.
- `tools/gen_index.py` `parse_target_md`: clean (`status: candidate`, 3/3 IDs intact).
- **HOWEVER, direct adversarial testing exposed real bugs in `verify.py` (Defect 2 above):**
  - `alc_to_el_entails_exact` returned **`False`** on two tiny instances where the true answer is **`True`** (ABox edge $R(a, b) \in \mathcal{A}_1$ ignored during global $H$-blocking in `solve_for_H_ranked`!), plus separate vs simultaneous `H | {wp}` blocking at L989/L1114 and `w not in rank_map` at L1008.
  - `build_alc_to_el_2waba_spec` L664 omitted `CN(A_1)` from `cl1` (`cl1 = []` when `T_1 = []`).
  - `_has_sigma_hom_to_graph` (L1138–1208) is dead unused code, and `PROOF.md` L201 misnames `suite_2_el_to_alc_vs_naive` as `suite_2_el_to_alc_vs_bruteforce`.
- Clean-room fixed 2WACA solver (`/tmp/audit_cleanroom_botoeva.py`) passed both Bug A regression cases (`True`, matching `PROOF.md`'s 2WACA $\mathcal{A}_2$).

---

## 4. Blind 5-Front Literature, Novelty & Bibliography Audit

Executed via blind Flash helper `@botoeva-audit-lit` (killed after integration) + direct Pro verification of all 6 named GitHub HTML pages, HexagonMath `/api/v1/works`, and CrossRef DOIs:

- **Direct Pro-verified DOIs (CrossRef HTTP `200` + official IJCAI JSON-LD):**
  1. `10.1016/j.artint.2018.09.003` — E. Botoeva, C. Lutz, V. Ryzhikov, F. Wolter, M. Zakharyaschev, *Query inseparability for $\mathcal{ALC}$ ontologies*, *Artificial Intelligence* **272**:1–51 (July 2019; `arXiv:1902.00014v1`). Conference: *IJCAI 2016*, pp. **1001–1006** (`arXiv:1604.04164v2`).
  2. `10.1016/j.jsc.2008.10.007` — C. Lutz, F. Wolter, *Deciding inseparability and conservative extensions in the description logic $\mathcal{EL}$*, *Journal of Symbolic Computation* **45**(2):194–228 (Feb 2010).
  3. F. Baader, S. Brandt, C. Lutz, *Pushing the $\mathcal{EL}$ Envelope*, *IJCAI 2005*, pp. 364–368 (official `ijcai.org/proceedings/2005/15`).
  4. `10.1007/BFb0055090` — M. Y. Vardi, *Reasoning about the past with two-way automata*, *ICALP 1998*, LNCS **1443**:628–641 (1998).
  5. K. Schild, *A Correspondence Theory for Terminological Logics: Preliminary Report*, *IJCAI 1991*, pp. 466–470 (official `ijcai.org/proceedings/1991/70`).
  6. `10.1016/0022-0000(79)90046-1` — M. J. Fischer, R. E. Ladner, *Propositional dynamic logic of regular programs*, *J. Comput. Syst. Sci.* **18**(2):194–211 (April 1979).
  7. `10.1109/SFCS.1979.24` — V. R. Pratt, *Models of program logics*, *20th Annual Symposium on Foundations of Computer Science (FOCS 1979)*, pp. 115–122 (Oct 1979).
  8. `10.1016/j.artint.2022.103785` (Jung et al. AIJ'22), `10.1613/jair.1.12182` (Jung et al. JAIR'20), `10.1007/978-3-319-49493-7_2` (Botoeva et al. RW'16/2017).
- **Direct Pro-verified GitHub & Registry Checks (`200 OK`):**
  - `atlas-lean#28988/#29186/#61522` (explicitly undecidability Theorems 20/21/22/24/43 only; omits Theorems 32–39 and UCQs); `atlas-lean#11223`, `prolog-rlm#412/#398` (roadmaps/inventories).
  - `HexagonMath /api/v1/works`: `botoeva` (`0`), `UCQ` (`0`), `inseparability` (`1` unrelated field-theory work `2612.00949`).
  - `1337isnot1337/solved-conjectures` (`16,935` files), `LuminaBench/solved-conjectures` (`1,747` files), `Palomar` (`rev=3687`), `DataCite`, `Zenodo`, `HAL`, `Figshare`, `isitsolved`, `novelty_grep`: **0 prior solutions**.
- **Residuals logged for Gate 3 (none bypassed):**
  1. `OpenAlex filter=cites:W2896487083` HTTP `429` (`22` cited-by vs `8` enumerated via OCv2).
  2. `Semantic Scholar`: `ARXIV:1902.00014`, `ARXIV:1604.04164`, `DOI:10.1109/lics.2019.8785658`, `DOI:10.1016/j.artint.2022.103785` HTTP `429`; `DOI:10.1016/j.artint.2018.09.003` HTTP `404` (`JAIR'20` `10/10` cleared).
  3. `DBLP` API (`500`/`202` Anubis) and closed-access full texts of non-OA citers (checked via metadata/abstracts/arXiv eprints).

---

## 5. Exact Checklist for `@scout-3` (Round 2)

1. **`PROOF.md` L83, L84, L88, L114, L146, L168 & `verify.py` L664:** Add WLOG $A \sqsubseteq A \in \mathcal{T}_1$ for all $A \in \mathrm{CN}(\mathcal{A}_1)$ (so $\mathrm{CN}(\mathcal{T}_1) = \mathrm{CN}(\mathcal{K}_1)$ and $\mathrm{CN}(\mathcal{A}_1) \subseteq \mathrm{cl}(C_{\mathcal{T}_1})$), update $\Gamma$ to $\mathrm{CN}(\mathcal{K}_1)$ and `verify.py` L664 `cl1` to include `CN(A_1)`, note $\delta_1(q^\top/\bot)$, state empty-ABox domain $\Delta^{\mathcal{I}_{(T,L)}}$ via generated-submodel property at L84, and note Pre-check (1) rules out incoming $\Sigma$-ABox edges (so isolated $a \in \mathrm{ind}(\mathcal{A}_2) \setminus \mathrm{ind}(\mathcal{A}_1)$ / $\mathrm{ind}(\mathcal{A}_1) \setminus \mathrm{ind}(\mathcal{A}_2)$ have no incident $\Sigma$-roles).
2. **`verify.py` `alc_to_el_entails_exact` (L974–1130), `_has_sigma_hom_to_graph` (L1138–1208), & `PROOF.md` L201:** Fix Bug A (incorporate ABox role assertions $R(a, b) \in \mathcal{A}_1$ when checking global $H$-blocking at individuals!) and Bug B (enforce simultaneous `H | B` blocking in `solve_for_H_ranked` & L1114 + allow `wp in H` for `w not in H` at L1008); add both Bug A regression cases to `suite_3_alc_to_el_2waba`; wire `_has_sigma_hom_to_graph` into a genuine small-model brute-force cross-check in `suite_2` (or remove dead code) and sync the suite name with `PROOF.md` L201. Re-run `verify.py -B -W error -u`.
3. **`PROOF.md` L13, L67, L114, L117, L127, L139:** Fix wrong `Lemma 39` $\to$ **`Lemma 31`** (`1902.00014.pdf` p. 25), and replace all 5 raw `\ref{...}` macros with **Proposition 14**, **Theorem 29**, **Theorem 34**.
4. **`PROOF.md` `## 7. References` + L27, L176:** Add complete `## 7. References` with all verified DOIs/pages from §4; cite Baader–Brandt–Lutz (*IJCAI 2005*, pp. 364–368) alongside Lutz–Wolter (*JSC* 2010) at L27, and Fischer–Ladner (*JCSS* 1979) & Pratt (*FOCS 1979*) alongside Schild (*IJCAI 1991*) at L176.
5. **`TARGET.md` L37 & `PROOF.md` L176/L184/L189:** Replace hardcoded `file:///Users/...` link on `TARGET.md` L37 with relative `[PROOF.md](PROOF.md)`; note $G, B \notin \mathrm{CN}(\mathcal{T}) \cup \{A\}$ and $\mathrm{sig}(\mathcal{K}_1)$-reduct in §5; optionally add `OA:W2896487083` to `TARGET.md` `identifiers:`.
