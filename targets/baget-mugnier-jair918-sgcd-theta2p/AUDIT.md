# Adversarial Audit Report — `baget-mugnier-jair918-sgcd-theta2p`

- **Auditor:** `audit-3` (strictly blind Pro audit, `auto` — Pass 1 & Pass 2)
- **Target:** `targets/baget-mugnier-jair918-sgcd-theta2p/`
- **Files audited (read-only):** `TARGET.md` (`47` lines), `PROOF.md` (`206` lines), `verify.py` (`672` lines)
- **Strict blindness preserved:** Did not read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts `#3674`–`#3712`; did not edit any author file.
- **Pass 1 audit (UTC):** `2026-12-26T03:20:31Z` – `2026-12-26T03:27:58Z` (`NEEDS_FIX`)
- **Pass 2 audit (UTC):** `2026-12-26T03:32:22Z` – `2026-12-26T03:32:58Z` (**`PASS`**)
- **Final Verdict:** **`PASS`**

---

## Pass 2 Verification (`2026-12-26T03:32:22Z` – `2026-12-26T03:32:58Z`)

Re-read the complete patched `PROOF.md` (`206` lines) and verified both Pass 1 items:

1. **Required Fix (`PROOF.md:159–174`, §5 & §5.1) — RESOLVED:** Removed the invalid `([\mathsf{unsat}], [\mathsf{unsat}])` padding and support mutation completely. For $|\mathcal{C}| = m \le k$, $v(x) = (a_1, b_1, \dots, a_k, b_k) \in \{0, 1\}^{2k}$ now sets $a_j = b_j = 0$ directly for $m < j \le k$ (so $f(v(x)) = \bigwedge_{j=1}^m (\neg a_j \lor b_j)$ identically, including the boundary case $m = 0$), and §5.1 property 1 explicitly rejects any chain endpoint $v_t$ having a $1$ in coordinates $> 2m$ while querying $\mathrm{Reach}_{\mathcal{R}^{rr}}$ for the remaining coordinates $\le 2m$.
2. **Optional Polish (`PROOF.md:115–134`, §4.2) — RESOLVED:** $U, W \in \mathrm{NP}$ are now stated cleanly as two single uniform $\mathrm{NP}$ languages of pairs $(x, s)$ (with $(x, s) \notin U$ whenever $s > q$), making the uniform polynomial-time Cook–Levin invocation explicit and preserving all boundary cases ($q = 0$, $c^*(x) = 0$, $c^*(x) = q$).

Re-ran `.venv/bin/python -B -W error -u targets/baget-mugnier-jair918-sgcd-theta2p/verify.py` (exit `0`, verbatim output identical to §4.1), `tools/gen_index.parse_target_md` (clean), dollar-sign parity (`TARGET.md`: `47` lines, `0` display / `154` inline / `154` raw; `PROOF.md`: `206` lines, `32` display / `1376` inline / `1440` raw — all even), leakage scan (`notes/` absent, `## Literature Check` absent), and `__pycache__` check (none). **All checks pass — Verdict: `PASS`.**

---

## Pass 1 Summary & Resolution History

The core mathematics of **Theorem A** ($\Theta_2^P$-completeness of $\mathcal{SGC}^d$-CONSISTENCY, $\mathcal{SGC}^d$-DEDUCTION, $\mathcal{SR}^{rr}\mathcal{C}^d$-CONSISTENCY, and $\mathcal{SR}^{rr}\mathcal{C}^d$-DEDUCTION under bounded arity, with fixed constant-support hardness), **Corollary C** (diagnosis and correction of the single-constraint flaw in Theorem 15 bullets 1–2, p. 457 / Table 1, p. 459), and **Theorem B** (exact fixed-$k$ $\mathrm{coBH}_{2k}$ / $\mathrm{BH}_{2k+1}$ classification), together with primary-source provenance, `TARGET.md` metadata/hygiene, and `verify.py`, are **mathematically sound and verified**.

However, **one concrete formalism defect** in `PROOF.md:159` requires a surgical fix before `PASS`:

1. **[Required Fix] `PROOF.md:159` — SG type/syntax error and set-vs-multiset / unnecessary support mutation in Theorem B setup:**
   - Current text: *"By padding $\mathcal{C}$ with $k - |\mathcal{C}|$ trivial disconnected constraints $C = ([\mathsf{unsat}], [\mathsf{unsat}])$ (which are never violated since $\mathsf{unsat}$ is a fresh unary relation type absent from $\mathcal{G}, \mathcal{R}, Q$; or adding a dummy fresh type to $\mathcal{S}$), assume $|\mathcal{C}| = k$ without loss of generality."*
   - **Defect A (SG syntax/type mismatch):** In Baget & Mugnier (Definition 2, pp. 427–428), square brackets `[t]` denote a *concept node* labeled from $T_C \times (\mathcal{I} \cup \{*\})$, whereas a *unary relation node* `(r)` labeled from $T_R^1$ must be incident to a concept node (`|{(r, i, c) \in U}| = 1`). Calling `\mathsf{unsat}` a *"fresh unary relation type"* while writing `[\mathsf{unsat}]` is an invalid SG expression.
   - **Defect B (set cardinality & unnecessary support mutation):** In Definitions 11 and 13 (pp. 442, 446), $\mathcal{C}$ is a *set* of constraints, so adding $k - |\mathcal{C}|$ identical copies of a single constraint $C$ does not yield $|\mathcal{C}| = k$; nor is modifying the input support $\mathcal{S}$ needed at all.
   - **Minimal clean fix:** In `PROOF.md:159` and `PROOF.md:163–171`, do not pad $\mathcal{C}$ or modify $\mathcal{S}$. Let $m = |\mathcal{C}| \le k$ with $\mathcal{C} = \{C_1, \dots, C_m\}$, and define $v(x) = (a_1, b_1, \dots, a_k, b_k) \in \{0, 1\}^{2k}$ by setting $a_j = \mathbf{1}[C_{j,(0)} \to \mathcal{G}^{\mathcal{R}}]$ and $b_j = \mathbf{1}[C_{j,(1)} \to \mathcal{G}^{\mathcal{R}}]$ for $1 \le j \le m$, and $a_j = b_j = 0$ for $m < j \le k$. Then $f(v(x)) = \bigwedge_{j=1}^k (\neg a_j \lor b_j) = \bigwedge_{j=1}^m (\neg a_j \lor b_j)$ holds identically (since $\neg 0 \lor 0 = 1$), and checking $v_t \le v(x)$ in property 1 simply rejects whenever $v_t$ has a $1$ in any coordinate $> 2m$ and checks $\mathrm{Reach}_{\mathcal{R}^{rr}}$ for the remaining coordinates $\le 2m$.

2. **[Optional Polish] `PROOF.md:115–117` — Explicit single uniform $\mathrm{NP}$ languages $U, W$:**
   - Defining $U = \{(x, s) : 0 \le s \le q(|x|) \land \exists S \subseteq [q(|x|)], |S| \ge s, \forall t \in S\, y_t \in A\}$ and $W = \{(x, s) : 0 \le s \le q(|x|) \land ((x, s+1) \in U \lor \exists S \subseteq [q(|x|)], |S| = s, \forall t \in S\, y_t \in A \land F(x, \mathbf{1}_S) = 1)\}$ as two single uniform $\mathrm{NP}$ languages (with slices $U_s, W_s$ at parameter $s$) makes the uniform polynomial-time Cook–Levin invocation on `PROOF.md:134` completely explicit.

---

## 1. Primary-Source VoR PDF & Metadata Verification

Directly downloaded the compiled *JAIR* Version of Record PDF from `https://www.jair.org/index.php/jair/article/download/10301/24586` to `/tmp/jair918_vor.pdf`:

- **HTTP status:** `HTTP/2 200` (both `vor_url` `https://www.jair.org/index.php/jair/article/view/10301` and `vor_pdf_url`).
- **File size & pages:** `580,061` bytes, `41` pages (journal pp. `425`–`465`; PDF page = journal page $- 424$).
- **SHA-256:** `c18739d82d00d2a610f18e046d3f20688e078ca3694cd801397a6186dedc2c0b` — **exact match** to `TARGET.md` `vor_pdf_sha256`.
- **Cross-registry checks:**
  - Crossref (`doi:10.1613/jair.918`, HTTP 200): *Journal of Artificial Intelligence Research* **16** (2002), pp. 425–465, `published-online: 2002-06-01`, `ISSN: 1076-9757`, `resource.primary.URL: https://www.jair.org/index.php/jair/article/view/10301`, `is-referenced-by-count: 76`, zero `update-to` / `updated-by` errata.
  - arXiv (`1106.1800v1`): exact *JAIR* 16 journal mirror.
  - zbMATH Open API (HTTP 200): `Zbl 1032.68115` (`id=1946846`), final *JAIR* 16 article, zero errata or subsequent journal version.
  - Web search: zero published errata for Theorem 15 or Section 7.3.
- **Header & license (verified from rendered image of PDF p. 1 = journal p. 425):**
  - `Submitted 06/01; published 06/02`.
  - `©2002 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.` (JAIR diamond open access). Matches `TARGET.md`.
- **Verbatim check via rendered PDF page images** (required because this 2002 `dvips` PDF uses custom font encoding making raw text extraction garbled):
  - **Open problem quote (PDF p. 34 = journal p. 458, line 29):** Matches `TARGET.md:19` word-for-word and symbol-for-symbol, including the exact baseline Roman glyph `$\Delta_2\mathrm{P}$` on line 29 (in contrast to `$\Delta_2^P$` on line 25).
  - **Theorem 15 bullets 1–2 (PDF p. 33 = journal p. 457):** Matches `TARGET.md:23–26` verbatim.
  - **Theorem 15 proof flaw (PDF p. 34 = journal p. 458):** Verified verbatim: *"$\mathcal{SGC}$-INCONSISTENCY belongs to DP, since we must prove that for one constraint there is a projection of its trigger and no projection of its obligation"* and *"$\mathcal{SRC}$-INCONSISTENCY belongs to DP: we must prove that the trigger of the constraint can be deduced from $(\mathcal{G}, \mathcal{R})$, but not its obligation, and these problems belong respectively to NP and co-NP."* This overlooks that $\mathcal{C}$ is a set of constraints (Definitions 11 & 13) and $\mathrm{DP}$ is not closed under polynomial disjunction.
  - **Table 1 (PDF p. 35 = journal p. 459):** Column `$\mathcal{R}\&\mathcal{E}$ r.r., $\mathcal{C}^d$` contains `co-DP-C` for `$\mathcal{SGC}$-CONS.` and `$\mathcal{SRC}$-CONS.`, and `?` for `$\mathcal{SGC}$-DED.` and `$\mathcal{SRC}$-DED.`. Matches `TARGET.md:21`.
  - **All cited definitions, properties, and theorems verified directly from PDF images:** Defs 1–3 (pp. 427–428), §2.3 normal form & disjoint-union conflation (p. 431), Thm 2 (p. 431), Thm 3 (p. 432), Def 5 (p. 437), Defs 6–9 & Thm 4 (p. 439), Def 10 & Fig. 11 (p. 441), Def 11 (p. 442), Thm 8 (p. 444), Def 13 (p. 446), Def 15 & Prop 8 (p. 449), §7.2 & Prop 11 (pp. 451–452), Prop 12 & standing bounded-arity assumption & Thm 12 (p. 453), Thm 13 (p. 455), Prop 13 & Thm 15 (p. 457).
  - **External complexity references (`PROOF.md:201–206`):** Verified exact bibliographic metadata for Cai et al. (*SIAM J. Comput.* 17(6), 1988, 1232–1252), Kadin (*SIAM J. Comput.* 17(6), 1988, 1263–1282), Wagner (*SIAM J. Comput.* 19(5), 1990, 833–846), and Wechsung (*FCT 1985*, *LNCS* 199, 485–493).

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

- **Lemma 1 (`PROOF.md:40–44`) — PASS:** Because $C_{(0)}$ and $C_{(1)}$ share no nodes or edges, extending $\pi : C_{(0)} \to \mathrm{irr}(G)$ to $C \to \mathrm{irr}(G)$ is independent of $\pi$ and equivalent to $C_{(1)} \to \mathrm{irr}(G)$, which by Theorem 3 equivalence ($X \to \mathrm{irr}(G) \iff X \to G$) yields $G \text{ satisfies } C \iff (C_{(0)} \not\to G) \lor (C_{(1)} \to G)$. Holds even when $C_{(0)}$ or $C_{(1)}$ is empty, and even if an individual marker appeared in both halves of $C$ (since $\mathrm{irr}(G)$ is in normal form).
- **Lemma 2 (`PROOF.md:46–58`) & $\Theta_2^P$ Membership (`PROOF.md:60–72`) — PASS:** Under Baget & Mugnier's standing bounded-arity assumption (§7.2, p. 453) and normal-form convention (§2.3, p. 431), Property 11's bound $L \le N + M$ is polynomial in $|(\mathcal{S}, G, \mathcal{R})|$ (Property 12). Every $\mathcal{R}$-derivation of length $L \le N + M$ keeps $|G_t|$ polynomially bounded; soundness follows from fullness of $G^{\mathcal{R}}$ ($G_L \to G^{\mathcal{R}}$), and completeness follows from $G^{\mathcal{R}} = \mathrm{irr}(G_L) \subseteq G_L$. Both single-SG $\mathcal{G}$ ($2m$ / $2m+1$ parallel $\mathrm{NP}$ queries) and separate-SG $\mathcal{G} = \{G_1, \dots, G_s\}$ ($s(2m+1)$ queries) place all four problems in $\mathrm{P}^{\mathrm{NP}}_{\parallel} = \Theta_2^P$.
- **Section 4.1 & Lemma 3 (`PROOF.md:76–105`) — PASS:** Fixed support $\mathcal{S}_0$ has $|T_C| = 1$, $|T_R| = 7$ (max arity $3$), $\mathcal{I} = \emptyset$, discrete partial orders. Multiset edge incidences in Definition 2 permit padding 1- and 2-literal clauses to 3 literals. Verified node/relation counts $|V_C(G)| = N(L + 3)$, $|V_R(G)| = N(L + 12)$, boundary cases ($N = 1 \Rightarrow L = 1$, $0$-variable/$0$-clause SAT, empty-clause UNSAT, repeated literals), and strict component isolation via unique $\mathsf{root}$ + $L$-bit $\mathsf{bit}_0/\mathsf{bit}_1$ paths + loop-free $\mathsf{neg}$.
- **Section 4.2 & Corollary C (`PROOF.md:107–151`) — PASS:** Direct reduction from any $L \in \mathrm{P}^{\mathrm{NP}}_{\parallel}$ via uniform $\mathrm{NP}$ languages $U, W$ ($0 \le s \le q$) is exact across all $c^*(x) \in \{0, \dots, q\}$, including boundary case $q = 0$ ($m = 1$, $N = 2$, $c^* = 0$). Since $m = q + 1 \ge 1$, $\mathcal{G}$ is nonempty so $Q = [\top] \to \mathcal{G}$ always holds, giving simultaneous $\Theta_2^P$-hardness of all four problems. Corollary C's implication ($\Theta_2^P \subseteq \mathrm{coDP} \implies \mathrm{DP} = \mathrm{coDP} \implies \mathrm{BH} = \mathrm{DP}$ and $\mathrm{PH} \subseteq \Sigma_3^P$ by Kadin 1988) is valid and cleanly scoped to Theorem 15 bullets 1–2.
- **Section 5 / Theorem B (`PROOF.md:155–199`) — PASS (after Pass 2 fix on lines 159–174):**
  - Pass 1 flagged line 159's SG syntax/type error (`[\mathsf{unsat}]` called a *"unary relation type"*) and set-padding / support-mutation issue; Pass 2 verified clean resolution via direct zero-padding of coordinates $m < j \le k$ in $v(x) \in \{0, 1\}^{2k}$ with no modification to $\mathcal{C}$ or $\mathcal{S}$.
  - Lines 161–199 (alternating-chain proof via $A_t$, $|B(v_{2s})| \ge s$ bound yielding $A_{2k+1} = \emptyset$, exact parity for consistency in $\mathrm{coBH}_{2k}$ and deduction via $A'_1, \dots, A'_{2k+1}$ in $\mathrm{BH}_{2k+1}$, and constant-support hardness via nested chains $L_1 \supseteq \dots \supseteq L_{2k}$ / $L_{2k+1}$ with pairwise distinct tag paths) are mathematically airtight.
- **Scope and Non-Claims (`TARGET.md:41–47`) — PASS:** Accurately states bounded-arity scope, single-SG vs. separate-SG distinction, unresolved sibling problems ($\mathcal{SGC}^{rr}$-DEDUCTION, $\mathcal{SR}^{rr}\mathcal{C}^{rr}$-DEDUCTION), and non-formalization / Kadin (1988) reliance.

---

## 3. Metadata, Formatting, and Hygiene Checks

- `tools/gen_index.parse_target_md("targets/baget-mugnier-jair918-sgcd-theta2p/TARGET.md")`: clean (`slug='baget-mugnier-jair918-sgcd-theta2p'`, `status='candidate'`, `outcome='proved'`, `owner='scout-4'`, flat `source:` with `0` escaped quotes `\"`, flat list `identifiers=['doi:10.1613/jair.918', 'jair:10301', 'arxiv:1106.1800']`).
- `CONTESTED.md`: absent.
- Dollar-sign parity & leakage scan:
  - `TARGET.md`: `47` lines, display-math double-dollar tokens `0`, inline dollar tokens `154` (`154` raw, even), zero `## Literature Check`, zero `notes/` links, zero internal telemetry.
  - `PROOF.md`: `206` lines, display-math double-dollar tokens `32`, inline dollar tokens `1376` (`1440` raw, even; Pass 1 pre-patch was `32` display / `1352` inline / `1416` raw), zero `## Literature Check`, zero `notes/` links, zero internal telemetry.
- `__pycache__`: none present under `targets/baget-mugnier-jair918-sgcd-theta2p/`.

---

## 4. Computational Verification

### 4.1 Author Verifier (`verify.py`) and External AST Audit

Command: `.venv/bin/python -B -W error -u targets/baget-mugnier-jair918-sgcd-theta2p/verify.py` (exit code `0`):

```text
AST_SELF_AUDIT=PASS nodes=4981
GADGET_ISOLATION_OK formulas=6 tag_len=3 support_ctypes=1 support_rtypes=7 muts_rejected=3
PNP_PARALLEL_REDUCTION_OK cases=144
RR_CLOSURE_OK steps=3 repair_and_trigger_verified=True
BH_ALTERNATION_OK cases=[(1, 4, 2, 3), (2, 16, 4, 5), (3, 64, 6, 7)]
ALL_CHECKS_PASSED
```

External AST audit of `verify.py` (`672` lines, inspecting both `BinOp` and `AugAssign`, `Call`, `Name`/`Attribute`, `Constant`, `Import`/`ImportFrom`):
- `imports`: `['ast', 'sys']`, `from_imports`: `[]`
- Forbidden arithmetic/bitwise ops (`/`, `//`, `%`, `**`, `<<`, `>>`, `&`, `|`, `^`, `~`): **none** (`{}`)
- Forbidden names/attrs (`divmod`, `pow`, `round`, `float`, `complex`, `eval`, `exec`, etc.): **none** (`{}`)
- Float/complex literals: **none** (`[]`)
- (Benign note: local variable `rule_trans` at `verify.py:471` is defined and unused; no effect on verification.)

### 4.2 Independent Zero-Shared-Code Clean-Room Script (`/tmp/audit3_baget_cleanroom.py`)

Independently implemented from Baget & Mugnier (2002) definitions (pure integer arithmetic, zero floats/division/modulo/bitwise ops) testing:
1. Lemma 1 vs. Baget & Mugnier Fig. 11 (p. 441): confirmed redundant graph $H = G \sqcup C_{(0)}$ separates connected positive constraints from irredundant $G$ while giving identical truth values for all disconnected constraints (including empty trigger/obligation).
2. Lemma 3 constant-support $\mathcal{S}_0$ gadget & isolation on boundary $N = 1$ ($L = 1$) and full $N = 8$ ($L = 3$, all 8 binary tags `000`–`111`, covering 0-var/0-clause SAT, empty-clause UNSAT, triple-multiset-edge 1-literal clause, tautology, 1-var UNSAT, padded 2-CNF SAT/UNSAT, and 3-CNF SAT).
3. Exhaustive $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ parallel-query reduction verification across **all** Boolean functions for $q = 0, 1, 2, 3$ (`2 + 8 + 64 + 2048 = 2122` cases, including boundary $q = 0$ and all $256$ 3-input Boolean functions at $q = 3$), verifying monotonicity, exact max-index formula $2c^*(x) + 2$ vs. $2c^*(x) + 1$, conjunction equivalence, and end-to-end $\mathcal{S}_0$ SG realization at $q = 0$.
4. Full range-restricted rule saturation with **individual concept markers, normal-form merging, and non-discrete concept/relation subtype partial orders**, verifying Property 11's $L \le N + M$ bound and Property 8 repair/trigger behavior.
5. Theorem B fixed-$k$ verification for $k = 0, 1, 2, 3$: both alternating-chain membership (including direct check of $|B(v_{2s})| \ge s$) and end-to-end $\mathcal{S}_0$ SG hardness across every nested chain level $r_0 \in \{0, \dots, 2k\}$ and $r_1 \in \{0, \dots, 2k+1\}$.

Command: `.venv/bin/python -B -W error -u /tmp/audit3_baget_cleanroom.py` (exit code `0`):

```text
CLEANROOM_AST=PASS
CLEANROOM_LEMMA1_FIG11=PASS
CLEANROOM_LEMMA3=PASS N_boundary=1 N_full=8 L=3
CLEANROOM_PNP_EXHAUSTIVE=PASS q=0..3 total_cases=2122
CLEANROOM_RR_INDIVIDUAL_POS=PASS steps=5 vc=3 vr=5
CLEANROOM_THEOREM_B=PASS summary=[(1, 2, 3), (2, 4, 5), (3, 6, 7)]
CLEANROOM_ALL_PASSED
```
