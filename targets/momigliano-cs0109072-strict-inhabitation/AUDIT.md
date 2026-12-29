# Blind Adversarial Audit Report: `momigliano-cs0109072-strict-inhabitation`

- **Auditor:** `n2-audit-13` (temporary blind Neon auditor, `gemini-4-neon-2-high`; `notes/` not consulted in R1 or R2)
- **Date (UTC):** `2026-12-29`
- **R1 Verdict:** `FAIL` (3 localized blocking defects B1–B3 + 7 minor nits N1–N7)
- **R2 Final Verdict:** **PASS** *(all 3 blocking defects B1–B3 and nits N1–N7 verified closed against the actual `git diff`; 0 remaining blocking defects; only 2 tiny cosmetic residuals noted below)*
- **Label:** `"written proof, internally audited"`
- **Blocking defects (R2):** **None**
- **Target files modified by auditor:** None (`TARGET.md`, `PROOF.md`, `verify.py` left untouched; patched by `n2-audit-20` in R2)

---

## 0. R2 Delta Verification (`2026-12-29`, re `#1647`)

### Updated Artifact SHA-256 Hashes (R2)

- `targets/momigliano-cs0109072-strict-inhabitation/TARGET.md` (65 lines):
  `4cab5ac393f8d82f1f6c52f7933b54aaa62396b1d613620f195375e5192845c8`
- `targets/momigliano-cs0109072-strict-inhabitation/PROOF.md` (173 lines):
  `7c8a97cfbb1261c3c6607228efcf878ca8302f2505c2840864a0a6c2453ed96d` (matches `TARGET.md` L51)
- `targets/momigliano-cs0109072-strict-inhabitation/verify.py` (820 lines):
  `8743517091353d41bd0576382d9a0a8693387489d99bbab82474d36a78257854` (matches `TARGET.md` L52)

### Blocking Defect Closure (Verified Directly Against `git diff`)

1. **B1 — Lemma 3 ($\Rightarrow$) omitted case & induction generalization (`CLOSED`):**
   `PROOF.md` L73–98 now states left-associative applications, right-associative arrows, and disjoint constant/variable namespaces, generalizes Lemma 3 to an arbitrary target type $B$ (specialized to $B = a$ in §4), and proves $\Rightarrow$ and $\Leftarrow$ explicitly. In $\Rightarrow$, induction on derivation size $s$ (over all $B$ and pairwise disjoint $\Gamma, \Omega, \Delta$) produces the raw disjoint partition $\Delta = \Delta_0^{\mathrm{raw}} \sqcup \bigsqcup_{i \in I_1} \Delta_i^{\mathrm{raw}}$ and leaf $(\Gamma \cup (\Delta \setminus \Delta_0^{\mathrm{raw}})); \Omega; \Delta_0^{\mathrm{raw}} \vdash h \Downarrow H$; all set identities verified ($\Gamma' \cup \Delta' = \Gamma \cup \Delta$, $\Gamma' \cup (\Delta' \setminus X) = \Gamma \cup (\Delta \setminus X)$ for $X \subseteq \Delta_P$, size $s = r + 1 + \sum_{i=1}^r s_i$). In the $(\mathtt{cId}^u)$ leaf subcase with $\Delta_0^{\mathrm{raw}} = \emptyset$ and $h : H \in \Delta_{j_0}^{\mathrm{raw}}$ (unique $j_0 \in I_1$), L93 sets $\Delta_{j_0} := \Delta_{j_0}^{\mathrm{raw}} \setminus \{h : H\}$ and applies **Loosening$^1$** (Lemma 1(3)) to yield $(\Gamma \cup (\Delta \setminus \Delta_{j_0})); \Omega; \Delta_{j_0} \vdash N_{j_0} \Uparrow A_{j_0}$ of exact size $s_{j_0}$. The $\Leftarrow$ induction on $r$ (L95–97) is equally exact (noting $\Delta_r \subseteq \Delta \setminus \Delta_h \implies \Delta_h \subseteq \Delta_P$, preserving $\Delta_h$). No regressions.
2. **B2 — Stale `PROOF.md` SHA-256 in `TARGET.md` (`CLOSED`):**
   `TARGET.md` L51–58 matches both updated line counts, both SHA-256 hashes, and the verbatim `verify.py` stdout.
3. **B3 — Verification script & `PROOF.md` §5 fidelity (`CLOSED`):**
   - `C^{1u}` (`verify.py` L669–674) checks premise `G={"x2": a}` (`sb2_l1 == sb2_orig`) and conclusion with `x2` genuinely dropped (`G={}`, `sb2_c1u == sb2_l1`).
   - Added real `C^u` (`G={"x1": a, "x2": a} -> {"x1": a}`, L677–680), `W^u`/`W^0` (L687–690), and Example D (Lemma 3 `h in Delta_N` raw head `1` + arg `9` vs loosened arg `9`, total `11`, L705–714), all counted dynamically via `STRUCT_CHECKS=14`.
   - Added `unpruned_inhabit` (L522–620): genuine concrete unpruned Spine-Rule search (no Dickson pruning or abstraction, tracks `cutoff_hit` so `"UNSAT"` is returned only when the entire concrete tree is exhausted without hitting `max_depth=6` or `max_nodes=4000`, and verifies every `"SAT"` witness via `check_canon_up`). Cross-checked on all 34 suite cases (`sat:17, unsat:16, cutoff:1`, 0 disagreements).
   - `PROOF.md` L161–165 accurately reflects all four checks (including `34 + 3 = 37` `strict_inhabit` calls).

### Nit Closure & Tiny Remaining Residuals

- **Closed:** N1 (10 rules, L13/L162), N2 (L155 Remark, `Wait:` removed, §5 `A^+` noted, `L2592–2593`), N3 (Lemma 4.1 `le:conversound` cited at L5/L13/L147), N4 (subformula paragraph moved to L99 after Lemma 3; associativity & namespaces at L73), N5 (freshness & size induction in Lemma 1 L39/L43; collapse-first abstraction invariance + infinite variable supply L107; `p < q` L145; tree-node wording L149; `a : type` L11), N6 (`arXiv:cs/0109072v1`, `L2587–2594`, `*(emphasis added)*` in `TARGET.md`), N7 (`check_canon_at`/`check_canon_up`, dead `term_size` removed, disjoint-context asserts added at L116/L217, L693 comment, L702 negative check on `term_b2`, renamed `dickson-pump-sat`, dynamic `STRUCT_CHECKS`).
- **Tiny harmless cosmetic residuals (non-blocking):** (a) `verify.py` docstring L7 lists the 8 structural operations inline as item 2 (tested inline rather than separate helper functions); (b) the 5 `dickson-pump-*` `cases` at L750–759 with `expected=False` still terminate in `nodes=1, pruned=0` (while `dickson-pump-sat` has `pruned=8` and `pump1`/`pump2` at L777–785 genuinely pump with `p1_pruned:1, p2_pruned:2`).

### R2 Script Execution & Regression Re-Check

- **Command:** `.venv/bin/python -B -W error -u targets/momigliano-cs0109072-strict-inhabitation/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=7967 imports=['ast', 'sys'] | STRUCT_CHECKS=14 | CASES=34 INHAB=17 SEARCH_NODES=115 PRUNED=11 PUMP=(p1_pruned:1,p2_pruned:2,p3_nodes:5) | UNPRUNED_XCHECK=(sat:17,unsat:16,cutoff:1) | ALL_CHECKS_PASSED
  ```
- **Clean-room regression check** (`cleanroom_audit.py` re-run against patched `verify.py`, exit `0`): `ADV_OK=46 BROKEN_SUPP_PRUNE_CAUGHT=True | RANDOM_AGREE=400 BUDGET_SKIPS=0 PRUNED_EVENTS=196 | RAW_UNPRUNED_CHECKED=309 RAW_SAT=92` (new disjoint-context assertions triggered 0 failures).
- **Gate 3 novelty reminder:** As noted in §3 (N6) and §8 below, OpenAlex reports `cited_by_count=10` (vs. Crossref `5`); Gate 3 should inspect the additional 5 OpenAlex citers once API budget resets.

---

## 1. Audited Artifact SHA-256 Hashes

- `targets/momigliano-cs0109072-strict-inhabitation/TARGET.md` (65 lines):
  `5165e7517124d54b14d1c738d32a7e9ca4486c0782475b25e365a969ebdd32d5`
- `targets/momigliano-cs0109072-strict-inhabitation/PROOF.md` (157 lines):
  `fb7819427f9336b2c69f5a96f00f20bf07f7b13482fc0306ee38b7fe97620725` (**MISMATCH** with `TARGET.md` L51, which lists stale `13efe82de8cbbad4929119f4b239bb6907254fefbb02656e8c466a9e421dde8c` — see B2)
- `targets/momigliano-cs0109072-strict-inhabitation/verify.py` (674 lines):
  `1bc3fdb5881570a4e1c467713a83ee6b2877cb208e3848c7ae73c114d44dd564` (matches `TARGET.md` L52)

Primary-source copies independently fetched and verified verbatim:
- `arXiv:cs/0109072v1` (submitted Mon, 24 Sep 2001 17:29:50 UTC; sole arXiv version; age `25.26 yr` $\approx$ `25.3 yr` as of Dec 2026) — `tocl.tex` (116,144 bytes, 2,656 lines):
  `0253249bf78256dd84183aca4fc497b430a46ac8f31c09da2ecc6ef0796b3696`
- Accepted final journal preprint hosted on co-author F. Pfenning's CMU page (`https://www.cs.cmu.edu/~fp/papers/negpat02.pdf`, 376,281 bytes, 37 pp., "Received September 2001; revised May 2002; accepted May 2002", matching *ACM TOCL* 4(4):493–529):
  `4145777fc13782b1e9aa058cf700a2aab632efcac8040704cf6b8e816f8631cd`

---

## 2. Blocking Defects

### B1 — Omitted `h in Delta` Head-in-Argument Case & Missing `Loosening^1` in Proof of Lemma 3 (`=>` Direction) (`PROOF.md` L84)

The **statement** of Lemma 3 (Spine Rule equivalence, `PROOF.md` L75–82) is **true**, and its proof correctly handles the $\Leftarrow$ direction (building a canonical derivation from $\Delta_h$ and $(\Delta_i)_{i \in I_1}$). However, the proof of the $\Rightarrow$ ("only if") direction at `PROOF.md` L84 claims that unwinding $(\mathtt{c}{\to^k}E)$ ends at a head leaf with context
$$(\Gamma \cup \textstyle\bigcup_{j \in I_1} \Delta_j);\; \Omega;\; \Delta_h,$$
*"matching $(\mathtt{cIdc})$, $(\mathtt{cId}^u)$, or $(\mathtt{cId}^1)$ exactly (since $h \in \Sigma \cup \Gamma$ gives $\Delta_h = \emptyset$, and $h \in \Delta$ gives $\Delta_h = \{h\}$)."*

This is **false for arbitrary canonical derivations**: in $(\mathtt{c}{\to^1}E)$, a strict head variable $h \in \Delta$ can be routed into the strict context $\Delta_{j_0}^{\mathrm{raw}}$ of some strict argument $N_{j_0}^1$ ($j_0 \in I_1$), leaving $\Delta_0^{\mathrm{raw}} = \emptyset$ at the head leaf and discharging $h$ via $(\mathtt{cId}^u)$ from the accumulated unrestricted context $\Gamma \cup \bigcup_{j \in I_1} \Delta_j^{\mathrm{raw}}$.

- **Concrete counterexample to the stated unwinding claim** (verified in clean-room checker):
  Take $\Sigma = \emptyset$, $\Gamma = \Omega = \cdot$, $\Delta = \{h : a \to^1 b,\; f : (a \to^1 b) \to^1 a\}$ (or $\Sigma = \{f : (a \to^1 b) \to^1 a\}$, $\Delta = \{h : a \to^1 b\}$), and $M = h\, \bigl(f\, (\lambda x^1:a.\, h\, x^1)^1\bigr)^1$. The judgment $\cdot; \cdot; \Delta \vdash M \Downarrow b$ has a valid size-11 canonical derivation (explicitly: `1` for outer `c->^1 E`, `1` for `cId^u` on `h`, `9` for `f (lam x^1:a. h x^1)^1 ↑ a`, total `11`; `M ↑ b` has size `12`) whose outer $(\mathtt{c}{\to^1}E)$ chooses $\Delta_M = \cdot$ and $\Delta_N = \{h, f\}$. Thus the head leaf is $\{h, f\}; \cdot; \cdot \vdash h \Downarrow a \to^1 b$ via $(\mathtt{cId}^u)$, with $\Delta_0^{\mathrm{raw}} = \emptyset \neq \{h\} = \Delta_h$.
- **Impact:** Lemma 3 ($\Rightarrow$) is directly invoked in Completeness (`PROOF.md` L136) on a minimum-size canonical derivation of $\Gamma; \Omega; \Delta \vdash M \Downarrow a$.
- **Clean fix:** State the induction on $r$ for an **arbitrary** target type $B$ (not just base type $a$, since unwinding $(\mathtt{c}{\to^k}E)$ passes from $a$ to $A_r \to^{k_r} a$), and prove $\Rightarrow$ and $\Leftarrow$ explicitly. In $\Rightarrow$, unwinding produces a raw disjoint partition $\Delta = \Delta_0^{\mathrm{raw}} \sqcup \bigsqcup_{i \in I_1} \Delta_i^{\mathrm{raw}}$ with head leaf $(\Gamma \cup \bigsqcup_{i \in I_1} \Delta_i^{\mathrm{raw}}); \Omega; \Delta_0^{\mathrm{raw}} \vdash h \Downarrow H$. Add the case where the head leaf uses $(\mathtt{cId}^u)$ with $\Delta_0^{\mathrm{raw}} = \emptyset$ and $h \in \Delta_{j_0}^{\mathrm{raw}}$ for the unique $j_0 \in I_1$: set $\Delta_{j_0} := \Delta_{j_0}^{\mathrm{raw}} \setminus \{h\}$ and $\Delta_i := \Delta_i^{\mathrm{raw}}$ for $i \neq j_0$, and apply **Loosening$^1$** (Lemma 1(3)) to the size-$s_{j_0}$ derivation of $N_{j_0}$, turning $(\Gamma \cup (\Delta \setminus \Delta_{j_0}^{\mathrm{raw}})); \Omega; (\Delta_{j_0}, h) \vdash N_{j_0} \Uparrow A_{j_0}$ into $(\Gamma \cup (\Delta \setminus \Delta_{j_0})); \Omega; \Delta_{j_0} \vdash N_{j_0} \Uparrow A_{j_0}$ of the exact same size $s_{j_0}$ (all other premises and $s = r + 1 + \sum_{i=1}^r s_i$ are unchanged).

### B2 — Stale `PROOF.md` SHA-256 Hash in `TARGET.md` L51

`TARGET.md` L51 cites:
```text
PROOF.md, SHA-256 13efe82de8cbbad4929119f4b239bb6907254fefbb02656e8c466a9e421dde8c
```
The actual SHA-256 of the on-disk `PROOF.md` is:
```text
fb7819427f9336b2c69f5a96f00f20bf07f7b13482fc0306ee38b7fe97620725
```
(Update after patching B1/B3/nits.)

### B3 — Inaccurate / Unimplemented Verification Claims in `verify.py` and `PROOF.md` §5

1. **Faulty `C^{1u}` check (`verify.py` L572–574):**
   ```python
   sb2_c1u = check_canon_up({}, {"x2": a}, {"z1": a, "z2": a}, {"h2": h2_ty, "x1": a}, subst_var(term_b2, "x2", "x1"), b)
   ```
   This leaves `"x2": a` in the unrestricted context `G` instead of removing it (`{}`), so it checks a weakened context rather than the conclusion of $(C^{1u})$: $\Gamma; \Omega; (\Delta, x_1:T) \vdash [x_1/x_2]M$. (Our clean-room check confirms `G = {}` passes with the exact same size `11`.)
2. **Untested `C^u` (and `W^u, W^0`) (`PROOF.md` L148; `verify.py` L7, L536–588):** `PROOF.md` L148 claims direct size-preservation verification of $C^{11}, C^{1u}, C^u, C^0, L^0, L^1$, yet `verify.py` never executes a $C^u$ check (nor checks $W^u, W^0$, despite its docstring L7 claiming `Size-preserving structural operations: C^u, C^0, C^{1u}, C^{11}, L^0, L^1, W^u, W^0`).
3. **Unimplemented cross-check claimed in docstring (`verify.py` L13):** The module docstring claims *"Cross-check against bounded-depth unpruned search on small sequents"*, but no unpruned search or cross-check exists anywhere in `verify.py`. Either implement the cross-check (and add genuine $C^u, C^{1u}$ drop, $W^u, W^0$ tests) or remove the claim and update `PROOF.md` §5 accordingly.

---

## 3. Nits (Non-Blocking)

- **N1 — Rule count misstated as "nine" instead of ten (`PROOF.md` L13, L147):** Figure 4 (`fig:canon`) has **10** inference rules (`cIdc`, `cId^u`, `cId^1`, `cAt`, `c->^u I`, `c->^0 I`, `c->^1 I`, `c->^u E`, `c->^0 E`, `c->^1 E`), all 10 of which are listed at `PROOF.md` L15–24; both L13 and L147 call them "nine".
- **N2 — Draft prose artifact & §5 phrasing (`PROOF.md` L140):** Begins with `*(Corollary: ...)* Wait: we note carefully that...` (remove the `Wait:` draft artifact and label cleanly as a Remark, since the corollary is not proved). Also note that in §5 constants receive types $A^+$ (strict in top-level/positive argument positions, e.g. `lam : (exp ->^u exp) ->^1 exp`, while negative higher-order positions carry `->^u`).
- **N3 — Missing citation of Lemma 4.1 (`le:conversound`) (`PROOF.md` L13, L132):** `PROOF.md` L13 cites only Theorem 4.9 (`thm:canonical`, typed $\Rightarrow$ canonical) for the biconditional; the converse (canonical $\Rightarrow$ typed) is Momigliano & Pfenning's Lemma 4.1 (*Soundness of Canonical Terms*, `le:conversound`, `tocl.tex` L954–957).
- **N4 — Subformula-property ordering & Lemma 3 prose (`PROOF.md` L73, L75, L84):** L73 argues the subformula property by unwinding the atomic left branch (which uses Lemma 3; not circular since Lemma 3 does not depend on $\mathcal{T}$, so simply note this or place after Lemma 3). On L84, "left-to-right" conflicts with "working right-to-left from $i = r$ down to $1$". On L75–76, state left-associativity of $h\, N_1^{k_1} \cdots N_r^{k_r}$, right-associativity of $A_1 \to^{k_1} \dots \to^{k_r} a$, and disjoint namespaces for constants $c$ and variables $x$.
- **N5 — Minor proof-writing precision (`PROOF.md` L11, L39–43, L92, L130, L134):**
  - L11/L28: `tocl.tex` L323–324 signatures also list base-type declarations `a : type` (harmless; $\mathcal{T}$ includes all base types in $A_0, \Gamma_0, \Omega_0, \Delta_0$ and unused base types cannot enter canonical derivations).
  - L39–43: specify "fresh" means $x \notin \mathrm{dom}(\Gamma) \cup \mathrm{dom}(\Omega) \cup \mathrm{dom}(\Delta)$, and induct on derivation *size* (not bare structure) so size-preserving $\alpha$-renaming of bound variables preserves the induction measure.
  - L92: in the abstraction-invariance argument, collapse duplicate types in $\Gamma, \Omega$ via $C^u, C^0$ *first*, then apply a simultaneous type-preserving bijection sending the unique representatives of $\Gamma_{\min}, \Omega_{\min}$ and all strict variables of $\Delta$ to $\Gamma'_{\min}, \Omega'_{\min}, \Delta'$ (renaming colliding bound variables first), then add duplicates via $W^u, W^0$; also note every tuple in $2^{\mathcal{T}} \times 2^{\mathcal{T}} \times \mathbb{N}^{\mathcal{T}} \times \mathcal{T}$ is realized by at least one concrete sequent (countably infinite variable supply).
  - L130: variable `a` in "there exist $a < b$" collides with the metavariable `a` for base types (use e.g. $p < q$).
  - L134: clarify "OR-node $S$ in $\mathbb{T}$" refers to the *tree node* labeled $S$ (distinct nodes can carry the same abstract sequent $S$).
- **N6 — `TARGET.md` quote range, emphasis, and citation-count note (`TARGET.md` L21–22, L39):**
  - The quoted passage in `tocl.tex` spans lines `2587–2594` (not `2586–2595`), and adds bold emphasis (`**We conjecture ... strict $\lambda$-calculus**`) not present in the source (note "emphasis added"). Similarly, `PROOF.md` L140's inner quote spans `tocl.tex` L2592–2593.
  - Crossref indeed reports `is-referenced-by-count: 5` for `10.1145/937555.937559`; note OpenAlex reports `cited_by_count: 10` (the 10-citer list could not be retrieved during this audit because OpenAlex's free unauthenticated daily API budget was exhausted on this IP — noted for Gate 2/3 novelty review).
- **N7 — Minor `verify.py` hygiene:**
  - L6 docstring names `check_canon(Sigma, G, O, D, term, ty, mode)` instead of `check_canon_at` / `check_canon_up`.
  - L110–118 `term_size` is unused dead code.
  - L224 `check_canon_up` / `check_canon_at` assume pairwise-disjoint `g, o, d` without asserting disjointness.
  - L579 comment says "both `x1, x2` are used in the `u`-arg", whereas `term_c` passes only `x2`.
  - L586–587 duplicates L557's negative assertion on `term_b` (comment mentions `term_b2`).
  - L621 `"dickson-pump-unsat"` is misnamed (expected `True`).
  - L622, L625, L627, L629, L631: all five `dickson-pump-*` entries with `expected=False` return in `nodes=1, pruned=0` because no constant/variable returns the target atom `c` (or `b`). (Pruning in `cases` comes from `id-higher-strict`: 1, `sigma-loop-unsat-1`: 1, `sigma-loop-sat-1`: 1, `dickson-pump-unsat`: 8; the two extra checks at L649–657 do genuinely pump and prune with `p1_pruned:1, p2_pruned:2`.)
  - L666 `CONTRACTION_CHECKS=9` is hardcoded rather than counted dynamically; `PROOF.md` L149 reports `34` test cases (omitting the 3 extra checks at L649–662, so 37 `strict_inhabit` calls total).

---

## 4. Verbatim Primary-Source & Dependency Fidelity

1. **Conjecture (`arXiv:cs/0109072v1`, `tocl.tex` L2587–2594, §9 *Conclusions*):**
   > `As far as equality is concerned between say $\| M_1,\ldots,M_m\|$ and $\| N_1,\ldots,N_n\|$ calculate the two relative complements $\{ M_1,\ldots,M_m\} - \{ N_1,\ldots,N_n\}$ and $ \{ N_1,\ldots,N_n\} - \{ M_1,\ldots,M_m\}$ and then check if they are both empty.  An emptiness check would rely on the decidability of inhabitation in the underlying calculus.  We conjecture this question to be decidable for the strict $\lambda$-calculus and we plan to address this question in future work.`

   Matches `TARGET.md` L22 word-for-word (apart from added boldface and line-range `2586–2595` vs `2587–2594`).
2. **Accepted TOCL preprint retention (`negpat02.pdf`, pp. 34–35, verified via rendered `page_image`):** Retained verbatim with no caveat. (Note: `tocl.tex` L2595–2597 also contains a commented-out speculation about Dyckhoff-style contraction-free sequent calculus.)
3. **Metadata:** Crossref confirms `10.1145/937555.937559` is *ACM Transactions on Computational Logic* 4(4), pp. 493–529 (Oct 2003). `10.1017/jsl.2015.7` (Schmitz 2016) confirmed *JSL* 81(2), pp. 641–661.
4. **Definition & calculus fidelity:** Section 3 (`fig:typrules`, Fig. 1, `negpat02.pdf` p. 7) and Section 4 (`fig:canon`, Fig. 4, `negpat02.pdf` p. 12, verified visually) match `PROOF.md` L15–24 in all 10 rules, with no subtyping, products, sums, or polymorphism, and existential variables appearing only in §5–8 patterns. (In `grFlx`, `tocl.tex` L1636–1639, ground-instance non-emptiness for a generalized variable `E_A \Phi` directly invokes $\Gamma; \Omega; \Delta \vdash M : a$.)
5. **Audit of cited source dependencies:** Verified Theorem 3.1 (uniqueness), Lemma 3.2 (weakening), Lemma 3.3 (loosening), Lemma 3.4 (substitution — noting `tocl.tex` L757 has a harmless extraneous `Loosening^1` line in the paper's own proof while the theorem itself holds directly from `->^1 E`), Theorem 3.5 (subject reduction), Theorem 3.6 (subject expansion, checked for all $k \in \{1, 0, u\}$), Lemma 4.1 (soundness of canonical terms), Theorem 4.2 (conversion yields canonical terms), Lemmas 4.4/4.5/4.7/4.8 (logical relation ignoring zones; `tc->^k I` in Fig. 5 has a harmless typo `\lambda x^x` for `\lambda x^k`), and Theorem 4.9 (Canonical Forms, correctly numbered 4.9 in `negpat02.pdf` p. 16). All are valid.
6. **$\mathbf{R}_\to$ remark (`PROOF.md` L30):** Verified independently: restricting to pure $\to^1$-types with $\Sigma = \Gamma_0 = \Omega_0 = \Delta_0 = \emptyset$ derives $\mathbf{I, B, C, W}$ and closes under modus ponens, and conversely by induction any derivation of $\Gamma; \cdot; \Delta \vdash M : A$ yields $\Gamma', \Delta \vdash_{\mathbf{R}_\to} A$ for some $\Gamma' \subseteq \Gamma$. Thus closed theoremhood coincides with $\mathbf{R}_\to$ (2EXPTIME-complete by Schmitz 2016).

---

## 5. Step-by-Step Mathematical Audit of `PROOF.md`

- **Lemma 1 (Weakening & Loosening, L38–43):** Checked all 10 rules for $W^u, W^0$ (simultaneous induction correctly handles `W^0` calling `W^u` on `c->^0 E`'s right premise), $L^0$, and $L^1$ (`cId^1` on $x$ maps to `cId^u` on $x$, size 1; `c->^1 E` keeps the other branch's unrestricted context unchanged). **Sound.** (See N5 for size-induction metric.)
- **Lemma 2 (Contraction $C^u, C^0, C^{1u}, C^{11}$, L45–67):** Checked all 4 statements across all 10 rules by mutual induction on size $s$. Variable-for-variable substitution $[x_1/x_2]M$ preserves canonical form and exact size. In `c->^1 E` for $C^{11}$ with $x_1 \in \Delta_P, x_2 \in \Delta_Q$: $C^{1u}$ on $\mathcal{D}_1$ gives $(\Gamma, \Delta'_Q); \Omega; \Delta_P \vdash P'$; $C^{1u}$ (swapped) on $\mathcal{D}_2$ followed by injective renaming $x_2 \mapsto x_1$ gives $[x_1/x_2]([x_2/x_1]Q) = [x_1/x_2]Q = Q'$ (since neither occurs bound in $Q$); `Loosening^1` on $x_1$ gives $(\Gamma, \Delta_P); \Omega; \Delta'_Q \vdash Q'$; reapplying `c->^1 E` yields exact size $1 + s_1 + s_2 = s$. The reverse cross-branch case $x_2 \in \Delta_P, x_1 \in \Delta_Q$ is genuinely symmetric because $C^{1u}$, renaming, and $L^1$ cover both $\Downarrow$ and $\Uparrow$. **Sound.**
- **Lemma 3 (Spine Rule, L75–84):** Statement **true**; $\Leftarrow$ proof **sound**; $\Rightarrow$ proof **incomplete** (see **B1**).
- **Abstraction invariance & Lemma 4 (Strict Monotonicity, L88–100):** Abstraction $\alpha(\Gamma, \Omega, \Delta, A) = (\mathrm{types}(\Gamma), \mathrm{types}(\Omega), \mathrm{mul}(\Delta), A)$ preserves exact derivation-size existence via $C^u, C^0$, simultaneous injective renaming, and $W^u, W^0$ (see N5). The order $\sqsubseteq$ requires equal $(G, O, \mathrm{supp}(m), A)$ and pointwise $m_1 \le m_2$; keeping $\mathrm{supp}(m_1) = \mathrm{supp}(m_2)$ ensures $1 \le m_1(T) \le m_2(T)$ on the support so repeated $C^{11}$ yields a size-$s$ derivation realizing $S_1$, hence $\mathrm{size}(S_1) \le \mathrm{size}(S_2)$ (including $\mathrm{size}(S_2) = \infty$ and $\mathrm{size}(S_1) < \infty = \mathrm{size}(S_2)$). **Sound.**
- **Main Theorem (Decidability, L106–138):**
  - *Search tree $\mathbb{T}$ (L108–126):* Arrow and atomic expansions match `c->^k I`, `cAt`, and Lemma 3 exactly, including when a head type $H$ lies in both $\mathrm{types}(\Sigma) \cup G$ and $\mathrm{supp}(m)$ (distinct $m_{\mathrm{rem}} = m$ vs $m - \mathbf{e}_H$), when $m_i = \mathbf{0}$, when $r = 0$ (0 OR-children $\implies$ `TRUE`), and for $k_i = 1$'s unrestricted context $G \cup \mathrm{supp}(m - m_i)$.
  - *Finite branching (L128):* Exact stars-and-bars bound $\prod_{T \in \mathcal{T}} \binom{m_{\mathrm{rem}}(T) + |I_1| - 1}{|I_1| - 1}$ for $|I_1| \ge 1$; finite and computable. **Sound.**
  - *Termination (L130):* König's Lemma on finitely branching $\mathbb{T}$ + pigeonhole on $2^{\mathcal{T}} \times 2^{\mathcal{T}} \times 2^{\mathcal{T}} \times \mathcal{T}$ (size $|\mathcal{T}| \cdot 8^{|\mathcal{T}|}$) + Dickson's Lemma on $\mathbb{N}^{|\mathcal{T}|}$ (fixed finite $|\mathcal{T}|$) yields a proper ancestor $S_{i_a} \sqsubseteq S_{i_b}$, contradicting non-pruning. Because $\mathbb{T}$ is a tree (no cross-branch `FALSE` memoization), pruning is strictly path-local. **Sound.**
  - *Soundness (L132):* Bottom-up induction on the finite winning subtree (strengthened to all concrete sequents realizing each `TRUE` OR-node) constructs a canonical derivation of $\Gamma_0; \Omega_0; \Delta_0 \vdash M \Uparrow A_0$, hence $\Gamma_0; \Omega_0; \Delta_0 \vdash M : A_0$ by Lemma 4.1. **Sound.**
  - *Completeness (L134–138):* Strong induction on $s = \mathrm{size}(S)$ for all OR-nodes labeled $S$ whose proper ancestor OR-nodes all satisfy $\mathrm{size}(S') > s$. Lemma 4 prevents pruning; expanding a minimum-size derivation via `c->^k I` or `cAt` + Lemma 3 ($\Rightarrow$) yields an AND-child whose OR-children each satisfy $\mathrm{size}(S_i) \le s_i < s$, preserving the ancestor invariant ($\mathrm{size}(S'') > s > \mathrm{size}(S_i)$ and $\mathrm{size}(S) = s > \mathrm{size}(S_i)$). Vacuous at root $S_0$. **Sound** (modulo fixing Lemma 3's $\Rightarrow$ proof in B1).

---

## 6. Script Verification (`verify.py`)

- **Command executed:**
  ```text
  .venv/bin/python -B -W error -u targets/momigliano-cs0109072-strict-inhabitation/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=6503 imports=['ast', 'sys'] | CONTRACTION_CHECKS=9 | CASES=34 INHAB=17 SEARCH_NODES=115 PRUNED=11 PUMP=(p1_pruned:1,p2_pruned:2,p3_nodes:5) | ALL_CHECKS_PASSED
  ```
  (Matches `TARGET.md` L58 verbatim; zero warnings.)
- **Core algorithm audit:** `check_canon_at`, `check_canon_up`, `dominates`, `gen_multiset_splits`, and `strict_inhabit` accurately implement the canonical rules, $\sqsubseteq$, and Dickson-pruned tree search (no cross-branch memoization; every returned witness is verified by `check_canon_up` at L525). However, see **B3** and **N7** for the script's `C^{1u}` context bug, missing `C^u`/unpruned cross-check, and minor hygiene defects.

---

## 7. Independent Clean-Room Sanity Checks

A fresh script (`cleanroom_audit.py` in the auditor scratch directory, reusing zero code from `verify.py`) was run with `.venv/bin/python -B -W error -u`:
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  LEMMA3_OMITTED_RAW_CASE_VERIFIED (raw_h_in_DeltaN_size=11, loosened_size=11, sigma_variant_size=12)
  LEMMAS_1_2_OK derivs=40 Wu=40 W0=40 L0=60 L1=102 Cu=26 C0=29 C1u=115 C11=76
  LEMMA4_MONOTONICITY_OK (and supp mismatch counterexample 0->inf, 1->5 verified)
  ADV_OK=46 BROKEN_SUPP_PRUNE_CAUGHT=True | RANDOM_AGREE=400 BUDGET_SKIPS=0 PRUNED_EVENTS=196 | RAW_UNPRUNED_CHECKED=309 RAW_SAT=92
  ```
- Follow-up run (exit code `0`) testing higher-order $C^{11}$ (both contraction directions on $x_1, x_2 : a \to^1 b$), true `C^{1u}` with `x2` dropped from `G`, 1,000 deeper random sequents (type depth $\le 3$, 3 base types, comparing clean-room solver vs. `verify.py`), and 150 strict-only ($\mathbf{R}_\to$) sequents against a raw Fig. 4 unpruned enumerator up to derivation size 8:
  ```text
  HO_C11_BOTH_DIRS_OK size=12
  C1u_TRUE_DROP_OK size=11
  DEEP_1000_OK agree=1000 skips=0 sat=197 clean_pruned=4929 verify_pruned=4689
  R_TO_RAW8_OK tested=150 sat=46 pruned=277
  ```
- Every witness produced by the clean-room solver passed both the exact Fig. 4 canonical checker (also confirming all valid derivations of a canonical term share the same unique size) and the exact Fig. 1 raw typing checker. Removing the $\mathrm{supp}(m_1) = \mathrm{supp}(m_2)$ condition from $\sqsubseteq$ immediately triggered a false prune on $\Sigma = \{f : (a \to^1 a) \to^1 a\} \vdash ? : a$.

---

## 8. Scope and Non-Claims

- **Proved (once B1–B3 are patched):** Decidability of inhabitation $\Gamma_0; \Omega_0; \Delta_0 \vdash M : A_0$ for Momigliano & Pfenning's 3-zone strict $\lambda$-calculus (§3, Fig. 1) over an arbitrary finite signature $\Sigma$, matching the verbatim conjecture in §9 (`tocl.tex` L2592–2594).
- **Not claimed by `PROOF.md` / `TARGET.md`:**
  - No tight complexity upper bound (e.g., `2EXPTIME`-completeness vs. Dickson/Ackermannian) is claimed; only decidability (and `2EXPTIME`-hardness in the remark via Schmitz 2016).
  - Decidability of emptiness / extensional equality of finite sets of linear simple patterns (§7–8) is only remarked on, not formally proved as a corollary (and the remark should be cleaned up per N2).
  - No Lean 4 formalization and no external peer review.
- **Not checked by this audit:** Full Gate 2/3 novelty sweep beyond spot-checking Crossref (`5` citers) and OpenAlex (`10` citers reported; citer list unavailable due to API daily-budget rate limit) and brief web searches (which turned up no prior proof of decidability for the full 3-zone strict $\lambda$-calculus). A dedicated Gate 2/3 watcher should still inspect the 5 additional OpenAlex citers and confirm no post-2003 resolution.
