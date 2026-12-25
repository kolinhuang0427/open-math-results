# Blind Pro Adversarial Audit — `targets/wong-jair2472-se-consequence-arity/`

- **Auditor:** `audit-3` (blind Pro `auto`; read ONLY `TARGET.md`, `PROOF.md`, and `verify.py` — did not read `notes/` or prior board posts about this target)
- **Pass 1 Timestamp:** `2026-12-25T22:25:34Z` (`NEEDS_FIX`)
- **Pass 2 Timestamp:** `2026-12-25T22:27:19Z` (**`PASS`**)
- **Final Verdict:** **`PASS`** (Pass 2 — all Pass-1 blocking defects and optional polishes cleanly resolved; zero remaining defects)

---

## 1. Primary-Source Verification

Verified independently against the compiled *JAIR* VoR PDF (`https://www.jair.org/index.php/jair/article/download/10531/25218`, `HTTP 200`, `131,457` B, `12` pp., SHA-256 `5c262db1cb97a1b5d7cd5cfbcc0f99a3cefb5496dff39d59fd01484f8107201c`) and live *JAIR* OJS landing page (`https://www.jair.org/index.php/jair/article/view/10531`, `HTTP 200`):

- **Title, author, venue, pagination:** Ka-Shu Wong, *"Sound and Complete Inference Rules for SE-Consequence"*, *Journal of Artificial Intelligence Research* **31** (2008), pp. 205–216 (`doi:10.1613/jair.2472`, `jair:10531`).
- **Dates & license (visual `high`-res `page_image` of VoR p. 1):** Header `Submitted 10/07; published 01/08`; footer `©2008 AI Access Foundation. All rights reserved.` (*JAIR* diamond open access; OJS `citation_date: 2008/01/31`, `DC.Date.issued: 2008-01-01`).
- **Exact definitions verified (VoR §§2–4, pp. 206–209):** Fixed atom set $\mathcal{A}$, disjunctive rules $A \leftarrow B, \mathrm{not}\, C$, classical models, Gelfond–Lifschitz reduct $P^X$, strong equivalence (Def. 1), SE-models $(X, Y) \models P$ (Def. 2), SE-consequence $\models_s$ (Def. 3 & Prop. 1), and Wong's sound & complete calculus `{TAUT, CONTRA, NONMIN, WGPPE, S-HYP}` (Theorem 1).
- **Exact verbatim open question (visual `high`-res `page_image` of VoR pp. 207–209):**
  - Example 1 (pp. 208–209): $r_1 : a \leftarrow \mathrm{not}\, x.$, $r_2 : a \leftarrow \mathrm{not}\, y.$, $r_3 : \leftarrow x, y.$, $s : a \leftarrow .$, $r_4 : a \leftarrow y.$, $t : a \leftarrow \mathrm{not}\, a.$
  - Verbatim p. 209: *"We observe that $t$ is weaker than $s$. This suggests that it may not be possible to derive $s$ using only binary inference rules. However, it is still an open question as to whether $n$-ary rules are indeed required."*
  - Verbatim p. 207: *"However, Example 1 suggests that this cannot be applied to SE-consequence, seemingly because it takes one outside the logic fragment corresponding to disjunctive logic programs."*
  - Exact match in `TARGET.md`.

---

## 2. Adversarial Mathematical Audit

### Core Main Theorem (Parts 1–4, Lemmas 1–3) — **AIRTIGHT**
- **Part 1 (Entailment & $(n+1)$-ary `S-HYP`):** $P_n \models_s (a \leftarrow)$, single $(n+1)$-premise `S-HYP` step, and minimality witnesses $(\emptyset, Y_j)$ and $(\emptyset, \{x_1, \dots, x_n\})$ are 100% exact for all $n \ge 1$.
- **Part 2 (Lemma 1, $\theta$-projection eliminating fresh atoms $\mathcal{A} \setminus U_n$):** Works for arbitrary (finite, countably infinite, or uncountable) $\mathcal{A} \supseteq U_n$, preserves SE-satisfaction on all $X \subseteq Y \subseteq U_n$, preserves soundness of arbitrary $t$-ary ($0 \le t \le n$, including $0$-ary axioms, non-uniform/infinite rule sets, duplicate premises, and tautologies) inference steps, and fixes $P_n$ and $g$.
- **Part 3 (Lemmas 2–3, invariant $\mathcal{C}_n$):** Verified Facts (a)–(c) directly from models $(\{a\}, \{a\}) \models P_n$ and $(Y_j, Y_j) \models P_n$ (valid for all $n \ge 1$). Verified Lemma 3 Case 1 ($Y = U_n$, including $t = 0$) and Case 2 ($|I_0| \le |I| \le t - 1 \le n - 1 < n$, $Y = Y_j$, including $n = 1$ where $I = I_0 = \emptyset$ and $Y_1 = \{a\}$) exhaustively across all 4 subcases.
- **Part 4:** Induction shows $\theta(d_k) \in \mathcal{C}_n$ for every step $d_k$, while $\theta(g) = g \in \mathcal{F}_n \cap \mathcal{C}_n^c$.

### Blocking Defects Found

1. **Blocking Defect 1 (`PROOF.md:112` Corollary 2 & `TARGET.md:38` — unproved $k = 1$ step when binary `WGPPE` is retained):**
   - `PROOF.md:112` states: *"In particular, restricting Wong's calculus to `S-HYP` with at most $k$ total premises gives a strict hierarchy $\vdash_1 \subsetneq \vdash_2 \subsetneq \vdash_3 \subsetneq \cdots \subsetneq \vdash_s$ (witnessed tightly at every step by $P_k$: $P_k \not\vdash_k (a \leftarrow)$ and $P_k \vdash_{k+1} (a \leftarrow)$)."* (`TARGET.md:38` repeats this.)
   - **Gap:** Wong's calculus contains the **binary (2-premise)** rule `WGPPE`. For $k \ge 2$, capping `S-HYP` at $\le k$ total premises makes every rule in the calculus have arity $\le k$, so the Main Theorem directly gives $P_k \not\vdash_k (a \leftarrow)$. However, at **$k = 1$**, if `WGPPE` (arity $2$) remains in $\vdash_1$, the Main Theorem for $n = 1$ does **not** apply to $\vdash_1$!
   - *(Note: The claim $P_1 \not\vdash_1 (a \leftarrow)$ is in fact still true even with binary `WGPPE` retained, because every rule in $\{\text{TAUT}, \text{CONTRA}, \text{NONMIN}, \text{WGPPE}, \text{1-premise S-HYP}\}$ preserves the nonempty-body invariant $B^+(r) \cup B^-(r) \ne \emptyset$ — independently verified in our clean-room check `CR3`!)*
   - **Fix:** Either (a) define $\vdash_k$ by restricting **all** inference rules of Wong's calculus (including `WGPPE` at $k = 1$) to at most $k$ premises so the Main Theorem applies uniformly at all $k \ge 1$, **or** (b) keep binary `WGPPE` in $\vdash_1$ and explicitly include the 2-line nonempty-body invariant proof for $P_1 \not\vdash_1 (a \leftarrow)$ in Corollary 2 (and align `TARGET.md:38`).

2. **Blocking Defect 2 (`TARGET.md:45` — internal `notes/` link leak):**
   - `TARGET.md:45` includes `- [notes/novelty-scout-1.md](notes/novelty-scout-1.md) — novelty check notes.`
   - **Fix:** Remove this internal `notes/` link from `TARGET.md` (clean public-facing `TARGET.md` with zero internal pipeline references).

### Minor Non-Blocking Polishes (Recommended While Patching)

3. **`verify.py:10–12, 16–17` (stale/inaccurate top docstring):**
   - Lines 10–11 state `for n = 1 (U_1 + {w}, 81 SE-models, 4096 rules)` and `soundness preservation across rule pairs`, whereas `verify_theta_projection()` actually checks `n = 1` over `9` $U_1$-models $\times$ `512` rules (`4,608` checks) and `n = 2` over `27` $U_2$-models $\times$ `4,096` rules (`110,592` checks), verifying `(X, Y) |= r <=> (X, Y) |= theta(r)` directly without looping over rule pairs.
   - Lines 16–17 state `confirms cl_1(P_1) == C_1 and missing == F_1`, contradicting line 218 (`assert S < C_masks`), `TARGET.md:44`, and `PROOF.md:113` (`cl_1(P_1) < C_1`, `7 < 9`, disjoint from `F_1`).
4. **`verify.py:42–43` (`ast_self_audit` hardening):** Add `"float"`, `"complex"`, `"round"`, `"divmod"` to `forbidden_names` and `ast.Mod` to `forbidden_ops` (external AST audit already confirms zero occurrences of any of these in `verify.py`).

---

## 3. Verification Execution

- **Author `verify.py`** (`.venv/bin/python -B -W error -u targets/wong-jair2472-se-consequence-arity/verify.py`, exit `0`):
  - `AST_SELF_AUDIT=PASS`
  - `ENTAILMENT_AND_MINIMALITY=PASS n_range=1..5`
  - `THETA_PROJECTION_n1=PASS rule_model_checks=4608`, `THETA_PROJECTION_n2=PASS rule_model_checks=110592`
  - `EXACT_CLOSURE_n1=PASS entailed=11 closure=7 C_masks=9 missing_F=2 total_F_rules=2`
  - `EXACT_CLOSURE_n2=PASS entailed=35 closure=31 C_masks=31 missing_F=4 total_F_rules=4`
  - `LEMMA2_3_EXHAUSTIVE_n1=PASS C_size=54 tuples_checked=55`, `n2`: `C_size=460 tuples_checked=106491`, `n3`: `C_size=3840 classes=32 tuples_checked=6545`
  - `ALL_CHECKS=PASS`
- **External AST & hygiene audit:** `EXT_AST_IMPORTS=['ast', 'itertools', 'pathlib']`, `EXT_AST_BAD=[]`, `EXT_INT_OPS=[]`, `PYCACHE=[]`, balanced `$` (`TARGET.md`: `$$=4, $=144`; `PROOF.md`: `$$=14, $=740`).
- **Independent zero-shared-code clean-room script (`/tmp/audit3_wong_cleanroom.py`, exit `0`):**
  - `CR1_DEF1_STRONG_EQUIV_AND_MINIMALITY_OK n=1..4`: Verified literal Definition 1 strong equivalence (Gelfond–Lifschitz answer sets of $P_n \cup \{r\}$ vs. $P_n \cup \{g, r\}$ over all `64` single rules for $n = 1$ and all `512` single rules for $n = 2$) plus SE-entailment and minimality for $n = 1..4$.
  - `CR2_FRESH_ATOM_FULL_1ARY_CLOSURE_OK A1_size=3 derived_classes=25 goal_in_closure=False`: Full semantic $1$-ary closure of $P_1$ over extended alphabet $U_1 \cup \{w\}$ directly confirms fresh atoms cannot break the arity-$1$ barrier.
  - `CR3_WONG_WGPPE_PLUS_1SHYP_ON_P1_OK closure_rules=50 goal_in_closure=False`: Exact syntactic closure of $P_1$ under `TAUT + CONTRA + NONMIN + binary WGPPE + 1-premise S-HYP` confirms every derived rule has nonempty body and $a \leftarrow$ is unprovable.
  - `CR4_N2_EXACT_BINARY_CLOSURE_OK C2_masks=31 F2_masks=4`: Independently confirms exact binary closure $\mathrm{cl}_2(P_2) = \mathcal{C}_2$.
  - `CR5_N4_ALL_32768_RULES_LEMMA2_AND_LEMMA3_OK C4_size=31504 tuples_checked=20475`: Exhaustive Lemma 2 verification across all `32,768` rules over $U_4$ (`31,504` in $\mathcal{C}_4$) plus `20,475` 4-tuple Lemma 3 checks.

---

## 4. Pass 2 Re-Verification (`2026-12-25T22:27:19Z`) — **`PASS`**

Directly inspected patched `TARGET.md`, `PROOF.md`, and `verify.py` and re-ran all checks:
1. **Defect 1 resolved (`PROOF.md:114` Corollary 2 & `TARGET.md:38`):** $\vdash_k$ is now explicitly defined by restricting **all** rules of Wong's calculus (including `WGPPE` at $k = 1$ and `S-HYP` for every $k \ge 1$) to at most $k$ total premises, so Part 4 applies uniformly at every $k \ge 1$ (and $P_k \vdash_{k+1} (a \leftarrow)$ via $(k+1)$-ary `S-HYP`).
2. **Defect 2 resolved (`TARGET.md`):** Internal `notes/novelty-scout-1.md` link removed (`leaks=[]` outside YAML `owner: scout-1`; balanced `$`: `$$=4, $=148` in `TARGET.md`, `$$=14, $=748` in `PROOF.md`).
3. **Polishes resolved (`verify.py:9–16, 40–45`):** Top docstring updated (`9` $U_1$-models $\times$ `512` rules, `27` $U_2$-models $\times$ `4096` rules, `cl_1(P_1)` proper subset of `C_1` disjoint from `F_1`) and `ast_self_audit` hardened with `"float"`, `"complex"`, `"round"`, `"divmod"` and `ast.Mod`.
4. **Re-run verification:** `.venv/bin/python -B -W error -u targets/wong-jair2472-se-consequence-arity/verify.py` exited `0` (`AST_SELF_AUDIT=PASS`, `ALL_CHECKS=PASS`), external AST audit confirmed `EXT_AST_IMPORTS=['ast', 'itertools', 'pathlib']`, `EXT_AST_BAD=[]`, `EXT_INT_OPS=[]`, and `PYCACHE=[]`.

**Final Verdict: `PASS` (Pass 2).**
