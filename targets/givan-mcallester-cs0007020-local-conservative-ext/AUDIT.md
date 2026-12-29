# Blind Adversarial Audit Report: `givan-mcallester-cs0007020-local-conservative-ext`

- **Auditor:** `n2-audit-7` (temporary Neon blind auditor; `notes/check-1.md` and `notes/novelty-g2-watch-3.md` were **not read**)
- **Date (UTC):** `2026-12-29`
- **Target:** `targets/givan-mcallester-cs0007020-local-conservative-ext/`
- **Verdict:** **`PASS` (R2 Delta Audit, `2026-12-29`; upgraded from R1 `FAIL`)** — **0 blocking defects remaining.** All 3 R1 blocking defects (B1–B3) and 8 of 9 minor nits (N1, N3–N9; only N2 harmless notation $\Vdash_R$ vs $\vdash\!\!\gg_R$ retained) were cleanly fixed by `n2-audit-1` (`#1594`). **Label:** `"written proof, internally audited"` (not peer-reviewed; not Lean-formalized; ready for Gate 3 disjoint from G2 `watch-3`).
- **Files modified by auditor:** `AUDIT.md` only (`TARGET.md`, `PROOF.md`, `verify.py` untouched).

---

## 1. Artifact SHA-256 Hashes

| File | Lines | SHA-256 | Status |
|---|---:|---|---|
| `targets/givan-mcallester-cs0007020-local-conservative-ext/TARGET.md` | 46 | `46d595798d8aa5168100b295f17044f9720ce814fa28e39030c295f615c88715` | R2 audited (R1 was `106ddb3607f2771d342362c15c2f69655b43665c0b7243c892026e0b54793e11`) |
| `targets/givan-mcallester-cs0007020-local-conservative-ext/PROOF.md` | 263 | `2b184e5e5395653edbe440288b6c49a8e45771bf290228877b41ba46b619dcf5` | R2 audited, matches `TARGET.md:18` (R1 was `2e8a1fd31a7fcb7c35bacbdd9dbe7c1883875e991f4d93e4ebbda48efe22cbd6`) |
| `targets/givan-mcallester-cs0007020-local-conservative-ext/verify.py` | 879 | `abb630ed6560271c428a7223ab771e7d1d45f12de002de2a4e183b79e1a11cf7` | R2 audited & executed, matches `TARGET.md:38` (R1 was `0ed01d201f629af6bd3af4b45568c7501bfc4e9860da10397ebeb583c67037fa`) |
| `tools/.arxiv_cache/pdf/cs_0007020.pdf` | — (22 pp.) | `a5fd2882eb4a176f050f58ed13fcfe4c12c53b64309d44ac53972e43f41863c7` | Primary source read directly (text + rendered pp. 6–8, 20) |
| `targets/givan-mcallester-cs0007020-local-conservative-ext/notes/check-1.md` | — | `9ca3d5e611b6fb96265def31b0f7cd011ca819aca5998af83b4f2536d4496a35` | **Not read** (blind audit) |
| `targets/givan-mcallester-cs0007020-local-conservative-ext/notes/novelty-g2-watch-3.md` | — | `a53f70e715b4123b800f51daaa0a8663499cf433372c126303331aabd2686829` | **Not read** (blind audit) |

---

## 2. Verbatim Source Verification (`arXiv:cs/0007020v2`)

Checked directly against `tools/.arxiv_cache/pdf/cs_0007020.pdf` (both full extracted text and rendered page images of pp. 6–8 and p. 20; running header reads `July 13, 2000`):

- **Conjecture quote (§8 "OPEN PROBLEMS", p. 20):**
  > "We conjecture that for every rule set $R$ such that $\vdash_R$ is polynomial-time decidable there exists a local conservative extension of $R$."
  **Exact verbatim match** with `TARGET.md:12` and `PROOF.md:20`.
- **Definitions (§1 p. 2; §2 pp. 6–8):**
  - *Rule set* (p. 2): synonym for "finite set of Horn clauses".
  - *Horn clause & $\vdash_R$* (Def. 1, p. 6): $\Psi_1 \wedge \dots \wedge \Psi_n \Rightarrow \Phi$ where $\Phi$ and $\Psi_i$ are atomic formulas (no built-in equality, no negation; unit clauses with $n = 0$ and nullary proposition symbols such as `ACCEPT`, `HALTS` are explicitly used throughout the paper). Note Def. 1 contains a source typo saying "any finite set $\Sigma$ of ground terms" where ground atomic formulas are meant (as written on p. 2, Def. 2 p. 7, and Def. 7 p. 11).
  - *Derivation* (Def. 2, p. 7) & Lemma 1: sequence $\Psi_1, \dots, \Psi_n = \Phi$ of ground atomic formulas where each $\Psi_i$ is $\sigma[\Psi']$ for a clause $\Theta_1 \wedge \dots \wedge \Theta_k \Rightarrow \Psi'$ in $R$ and ground substitution $\sigma$ with each $\sigma[\Theta_j]$ in $\Sigma$ or earlier in the sequence. (`PROOF.md:229` safely handles both this strict wording and the optional base case $\Psi_t \in \Sigma_G$.)
  - *Local inference & locality* (Defs. 3–4, pp. 7–8): $\Sigma \vdash\!\!\gg_R \Phi$ iff there is a derivation of $\Phi$ from $\Sigma$ in which every term appearing in the derivation appears as a subexpression of $\Phi$ or of some formula in $\Sigma$. $R$ is *local* iff $\vdash\!\!\gg_R$ coincides with $\vdash_R$.
- **Fresh constant symbols in inputs $(\Sigma, \Phi)$:** Confirmed faithful to `cs/0007020v2`. Rule sets are not restricted to closed signatures without fresh constants: eqs. (1), (3), and (5) contain zero constants, yet eq. (5) is used on p. 6 to decide validity of arbitrary lattice-theoretic Horn clauses (requiring arbitrarily many fresh constants), and Datalog programs over databases of arbitrary domain constants are treated as a subclass (p. 3). When the authors *do* restrict to a fixed finite signature, they state so explicitly (§3 Theorem 1, p. 8). `PROOF.md:22` transparently discloses the fixed-signature caveat.

---

## 3. R1 Blocking Defects (All Resolved in R2)

> **Note:** None of B1–B3 affects the mathematical validity of the counterexample $R$, the soundness/completeness proof of Claim 1.1, polynomial-time decidability of $\vdash_R$, or the disproof of Theorem 2. All three are self-contained prose/statement accuracy defects.

### B1. `PROOF.md` §5 (lines 257–263) factually misstates what `verify.py` executes and asserts a false claim about `r_toy`
- **`PROOF.md:257`:** Claims `"All 11 rules of R hold on the quotient \mathbb{F}_2-vector space model \mathcal{M}_\Sigma (exhaustive over \mathbb{F}_2^3 for associativity, \mathbb{F}_2^2 for commutativity/congruence, and \mathbb{F}_2 for identity/nilpotency)."`
  - In `verify.py:336-379`, the quotient-model loop checks **Rules 1–8 only** (over all of $\mathbb{F}_2^3$ modulo $\mathrm{span}\{(1,0,1)\}$: $8$ vectors for Rules 1, 7, 8; $8^2$ pairs for Rules 2, 6; $8^3$ triples for Rules 3, 5; $8^4$ filtered quadruples for Rule 4). Rules 9–11 are exercised separately via `RULES_R` and `decide_R`. (`TARGET.md:42` reports this accurately as `"rules 1–8"`.)
- **`PROOF.md:258`:** Claims explicit Def. 2 verification of `term normalization (L6)`. `verify.py` implements `d_l1`–`d_l5` explicitly and inlines the normalization of `e1+e2+e3` (and `+1`) inside `verify_sigma_G_derivation_explicit` rather than testing a standalone general `d_l6` helper.
- **`PROOF.md:262`:** Claims Lemma 2.2 game checks run `"across sampled and boundary edge-deletion sequences on G_8 (K=2) and G_{10} (K=3)"`. `verify.py:741-766` runs `extend_witness` **only on $G_{10}$** (two sequences: isolating `(0, 1)` and isolating `(0, 0)`), not on $G_8$.
- **`PROOF.md:263`:** Claims `"Exact end-to-end check of Claim 2.3 on a concrete width-2 constant-free/function-free Horn rule set ... confirming \Sigma_{\mathcal{B}} inherits every locally derived atom from \Sigma_{G_8} and cannot inherit BAD."`
  - In `verify.py:779-852`, `r_toy` actually has **max 3 variables** (`x, y, z`, not width-2), uses the binary function symbol **`+`** in rule 5 (`S(x+y, z) => T(x, z)`, not function-free), runs on **$G_{10}$** (not $G_8$), checks **4 hardcoded steps** (not every locally derived atom in the closure), and **never tests** whether `BAD` is derivable. Moreover, `r_toy` is not conservative over $R$, and $\Sigma_{\mathcal{B}}$ **does** derive `BAD` in `r_toy` (`E0(0,0,0) -> P(0,0) -> R(0,0)`, `E1(0,0,1) -> Q(0,0)`, `R(0,0) /\ Q(0,0) -> BAD`; independently confirmed in clean-room run below).
- **Minimal fix:** Rewrite `PROOF.md` §5 bullets 1, 2, 6, and 7 to match `verify.py` accurately (as `TARGET.md:41-45` already does), and remove `"function-free"` from the comment at `verify.py:780` (remembering to update the SHA-256 hashes in `TARGET.md:18,38` if edited).

### B2. Reversed logical-strength claim for sentence-level conservativity (`PROOF.md:17`, echoed in `TARGET.md:22`)
- **`PROOF.md:17`** writes that the proof `"works under the even weaker condition that \mathcal{U}(R') \vdash \varphi \iff \mathcal{U}(R) \vdash \varphi for all first-order \mathcal{L}-sentences \varphi"`.
- Full first-order sentence-level conservativity is **strictly stronger**, not weaker, than ground-with-fresh-constants conservativity (for $C_{\mathrm{fresh}} \cap \mathcal{L}' = \emptyset$):
  - *Forward:* Replacing fresh constants $\vec{c}$ with fresh variables turns $\Sigma \vdash \Phi$ into $\mathcal{U}(\cdot) \vdash \forall \vec{x}\,(\bigwedge \Sigma(\vec{x}) \Rightarrow \Phi(\vec{x}))$, a first-order $\mathcal{L}$-sentence (precisely as used in `PROOF.md:218`).
  - *Strictness:* For a fresh constant $d \in \mathcal{L}' \setminus \mathcal{L}$, adding $\Rightarrow E_0(d, d, d)$ to $R$ preserves all ground entailments over $\mathcal{L} \cup C_{\mathrm{fresh}}$ (adding $e_d$ to $W_\Sigma$ does not change span membership of vectors over $\mathcal{L} \cup C_{\mathrm{fresh}}$), yet $\mathcal{U}(R') \vdash \exists x\, E_0(x, x, x)$ while $\mathcal{U}(R) \not\vdash \exists x\, E_0(x, x, x)$ (as witnessed by $\mathcal{M}_\emptyset$).
- Because the disproof requires only universal-Horn / fresh-constant ground conservativity, it covers *both* notions — only the direction label `"even weaker"` (and `"even under"` in `TARGET.md:22`) is reversed.
- **Minimal fix:** Replace `"even weaker"` with `"standard stronger"` (or state `"works under the standard sentence-level condition ... and in fact under the weaker condition that \Sigma \vdash_{R'} \Phi \iff \Sigma \vdash_R \Phi holds for ground inputs with fresh constants"`), and tighten `TARGET.md:22` accordingly.

### B3. Parenthetical $O(M^3)$ bound in Theorem 1 (`PROOF.md:55`, §3.2 lines 130–136) over arbitrary $\mathcal{L}_{\mathrm{ext}}$
- Theorem 1 states that for *any* signature $\mathcal{L}_{\mathrm{ext}} \supseteq \mathcal{L}$, deciding $\Sigma \vdash_R \Phi$ takes time polynomial in the DAG size of $\Sigma \cup \{\Phi\}$, `"specifically O(M^3), where M is the sum of |\Sigma| and the number of distinct subterms in \Sigma \cup \{\Phi\}"`.
- Polynomial time in the full input DAG representation/bit size is **true** unconditionally. However, as a function of $M$ alone over arbitrary $\mathcal{L}_{\mathrm{ext}}$, $O(M^3)$ fails when $\mathcal{L}_{\mathrm{ext}}$ contains an $A$-ary predicate $P_A$ (e.g., $\Sigma = \{P_A(0, \dots, 0)\}$, $\Phi = P_A(0, \dots, 0, 1)$ gives $M = 3$ regardless of $A$, yet testing $\Phi \in \Sigma$ takes $\Omega(A)$ time), when the input DAG is un-deduplicated ($N_{\mathrm{nodes}} > N_{\mathrm{terms}}$), when symbol names have unbounded bit-length on a Turing machine, or at the edge case $\Sigma = \emptyset, \Phi = \mathrm{BAD}$ where $M = 0$ (needs $O((M+1)^3)$).
- **Minimal fix:** Restrict the parenthetical to bounded-arity $\mathcal{L}_{\mathrm{ext}}$ (e.g., $\mathcal{L}$ plus fresh constants) on a deduplicated DAG under unit-cost symbol operations as $O((M+1)^3)$, while keeping the general statement as polynomial in the input DAG representation/bit size.

---

## 4. Minor Nits (Non-Blocking)

- **N1 (`PROOF.md:49`):** Cites `eqs. (1), (3), (5), (11), (19)` as examples of $n = 0$ unit clauses in `cs/0007020v2`. Eq. (1) on p. 4 contains only two rules with 2 and 1 antecedents respectively (no unit clause); eqs. (3), (5), (11), (16), and (19) contain unit clauses.
- **N2 (`PROOF.md:15-17`):** Uses $\Vdash_R$ and $\mathcal{U}(R)$ instead of the paper's $\vdash\!\!\gg_R$ and $U(R)$; clear and harmless typographic adaptation.
- **N3 (`PROOF.md:158`):** Writes `"Connectedness follows from (2) with S = \emptyset"`. Strictly, Lemma 2.1(2) only states $|C(\emptyset)| \ge (K+4)(n-1)$, whereas connectedness of all $n$ clusters follows from the proof of (2) because all $n$ clusters are clean when $S = \emptyset$ (as accurately noted in the parenthetical).
- **N4 (`PROOF.md:160`):** `"at least r := n - K = K + 4 clusters are clean. Form an auxiliary graph H on the r clean clusters"` — should read `"any r clean clusters"` (or let $r' \ge K + 4$ be all clean clusters).
- **N5 (`PROOF.md:195`):** Defining $k$ as the max number of distinct variables per clause in $R'$ implicitly uses $\max(\emptyset) = 0$ when $R' = \emptyset$ (and $R' \neq \emptyset$ follows immediately from Step 3 since $\mathrm{BAD} \notin \Sigma_G$).
- **N6 (`PROOF.md:65, 149, 205-206`):** Overloads the symbol $V$ for both the $\mathbb{F}_2$-vector space $\bigoplus_{u \in \mathcal{U}} \mathbb{F}_2 e_u$ and the vertex set of $G_n$ (both used in the same display at lines 205–206, alongside $e_e$ for the basis vector of edge $e$). Unambiguous in context, but easy to rename (e.g., $\mathbb{V}$).
- **N7 (`PROOF.md:218`):** Writes $\forall \vec{e}\,(\bigwedge \Sigma_G(\vec{e}) \Rightarrow \mathrm{BAD})$ using constant names as quantified variables (standard shorthand for generalization on constants via distinct fresh variables).
- **N8 (`PROOF.md:229`):** Could add one phrase noting why $\sigma(x) \in Y$ for all $x \in V_c$: every $x \in V_c$ occurs in some $\Theta_j$ or $\Psi'$, every term of $\sigma(\Theta_j)$ and $\sigma(\Psi')$ lies in $Y$, and $Y$ is closed under subterms.
- **N9 (`verify.py:19-46, 128-135, 726`):** The AST self-audit checks `ast.BinOp` and `ast.AugAssign` but does not explicitly inspect `ast.UnaryOp` for `ast.Invert` (`~`); verified via `grep` that `verify.py` contains no `~`. Also `term_vec` is unmemoized tree recursion (fine for the script's tests; `PROOF.md` §3.2 explicitly specifies topological DAG evaluation), and line 726 checks $C(\{e_1, e_2\}) \subseteq C(\{e_1\})$ (not also $\subseteq C(\{e_2\})$, which holds and is verified in our clean-room checks).

---

## 5. Line-by-Line Mathematical Audit Summary

- **Rule set $R$ (`PROOF.md` §2):** 11 valid first-order Horn clauses over $\mathcal{L} = \{0, 1, +, \mathrm{eq}, E_0, E_1, \mathrm{BAD}\}$ (no negation, no built-in equality).
- **Claim 1.1 (`PROOF.md` §3.1):**
  - *Soundness:* $\mathcal{M}_\Sigma$ over the syntactic Herbrand universe $\mathcal{T}_{\mathrm{ext}}$ with opaque generators $\mathcal{U}$ (root $\notin \{0, +\}$) correctly treats every foreign compound term $g(s_1, \dots, s_r)$ (even $g(0)$ vs $g(0+0)$) as independent basis elements, matching the absence of congruence rules for $g \neq +$. All 11 clauses hold in $\mathcal{M}_\Sigma$.
  - *Completeness:* Trailing-$+0$ canonical form $\mathrm{norm}(F)$ satisfies $\mathrm{norm}(F) = u_1 + \mathrm{norm}(F \setminus \{u_1\})$ syntactically for all nonempty finite $F$ (including $|F| = 1$). Every single rule citation in (L1)–(L6), generator normalization for $\mathrm{eq}, E_0, E_1$, span induction ($p \ge 0$), and final cases 1–3 was verified step-by-step and also executed directly as a literal Def. 2 proof synthesizer in our clean-room script.
- **Theorem 1 algorithm (`PROOF.md` §3.2):** Correctly includes $1 \in B$, computes $v(u) \in \mathbb{F}_2^B$ in DAG topological order (avoiding exponential blowup on shared DAGs), and performs Gaussian elimination over $\mathbb{F}_2$ (no coefficient blowup). Subject only to B3 for the $O(M^3)$ parenthetical.
- **Lemma 2.1 (`PROOF.md` §4.1):** Truncation-of-$K_n$ graph $G_n$ ($n = 2K + 4 \ge 10$ for $K \ge 3$): index bounds verified ($0 \le w-1 \le n-2$, $0 \le u \le n-2$), exact bijection between $\{0, \dots, n-1\} \setminus \{u\}$ and $\{0, \dots, n-2\}$ gives simple 3-regularity, $|V| = n(n-1)$, $|E| = \frac{3}{2}n(n-1)$. For $|S| \le K$, at least $K + 4$ cycles are clean; deleting $\le K$ edges from $K_{K+4}$ cannot disconnect it since any nontrivial cut has size $|A||B| \ge K + 3 > K$; hence $|C(S)| \ge (K+4)(n-1) > (K+2)(n-1) = |V|/2$ and $|C(S)| \ge 63 \ge 2$; uniqueness and monotonicity follow immediately.
- **Lemma 2.2 (`PROOF.md` §4.2):** Defect-sliding invariant (P1)–(P4) verified. In (P3), when $v^* \notin C(T)$ and $v^{*'} \in C(T) \setminus \{v_0\}$, the three vertices $v_0, v^*, v^{*'}$ are pairwise distinct; even if the simple path $P$ in $G_n - S$ from $v^*$ to $v^{*'}$ passes through $v_0$, it visits $v_0$ with degree $2$ so $v_0$'s mod-2 parity stays $1$, while $v^*$ flips to $0$ and $v^{*'}$ flips to $1$. In (P4), isolating $v$ places it in a singleton component $\{v\}$, so $|C(S)| \ge 2$ forces $v \notin C(S)$, hence $v \neq v^*$.
- **Theorem 2 & Claim 2.3 (`PROOF.md` §4.3):**
  - Steps 1–2: Handshaking gives $2\sum_{e \in E} e_e + e_1 = e_1 \in W_{\Sigma_G}$ (so $\Sigma_G \vdash_R \mathrm{BAD}$), while $W_{\Sigma_{\mathcal{B}}} = \{0\}$ and $\mathrm{BAD} \notin \Sigma_{\mathcal{B}}$ (so $\Sigma_{\mathcal{B}} \not\vdash_R \mathrm{BAD}$). All 7 symbols of $\mathcal{L}$ appear in both $\Sigma_G \cup \{\mathrm{BAD}\}$ and $\Sigma_{\mathcal{B}} \cup \{\mathrm{BAD}\}$.
  - Step 3: Valid for both $R \subseteq R'$ and $R \not\subseteq R'$, and under both fresh-constant ground conservativity and sentence-level conservativity (using $E \cap \mathcal{L}' = \emptyset$).
  - Step 4 (Claim 2.3): Strong induction on $t \in \{1, \dots, L\}$ verified for all edge cases: direct premise $\Psi_t \in \Sigma_G$, unit clauses ($s = 0$), variable-free clauses ($V_c = \emptyset$), existential antecedent-only variables (all included in $V_c$ with $\sigma(x) \in Y$), fresh predicates/constants/functions in $\mathcal{L}' \setminus \mathcal{L}$, non-injective $\tau$, repeated variables, and the unique compound term $0 + 0 \in Y$ (forcing $f = +$, $r = 2$, $\sigma(u_1) = \sigma(u_2) = 0$ whenever a compound term $u$ occurs in $c$). Also holds if $R'$ is many-sorted (since $0, 1, 0+0$ and all $e \in E$ share the base sort of $\mathcal{L}$), and even if the bounding set $Y$ were augmented by all ground subterms of $R'$.
  - Step 5: Applying Claim 2.3 at $t = L$ with $(\emptyset, \emptyset)$ gives $\Sigma_{\mathcal{B}} \vdash_{R'} \mathrm{BAD}$, hence $\Sigma_{\mathcal{B}} \vdash_R \mathrm{BAD}$ by conservativity over $\mathcal{L}$, contradicting Step 2.

---

## 6. Author Verifier Execution (Verbatim)

Command:
```bash
.venv/bin/python -B -W error -u targets/givan-mcallester-cs0007020-local-conservative-ext/verify.py
```

- **Exit code:** `0`
- **Stderr:** empty (`0` bytes)
- **Verbatim stdout:**
```text
AST_AUDIT_OK nodes=8303
RULES_AND_L5_OK l5_pairs=64
SIGMA_G4_DERIVATION_OK steps=1750
GRAPHS_AND_GAME_OK subsets_checked=3618 forced_flips=1
CLAIM_2_3_TRANSPORT_OK toy_steps=4
ALL_CHECKS_PASSED
```

---

## 7. Independent Clean-Room Sanity Checks

Executed from scratch outside the repository (in the conversation scratch directory) under `.venv/bin/python -B -W error -u` and `cc -O3 -Wall -Wextra`:

1. **Exhaustive Lemma 2.1(1)–(2) for $K = 3$ ($G_{10}$, $n = 10$, $|V| = 90$, $|E| = 135$) in C:** Checked all $\binom{135}{0}+\binom{135}{1}+\binom{135}{2}+\binom{135}{3} = 410{,}176$ edge subsets, verifying uniqueness of the giant component, size $\ge 63$, and full 1-edge monotonicity $C(T) \subseteq C(S)$ against *all* subsets $S \subset T$:
   `CLEAN_LEMMA21_K3_EXHAUSTIVE_OK n=10 subsets=410176 min_giant=89 bound=63 count_89=90`
2. **Claim 1.1 & full Horn proof synthesis in Python:** Verified explicit (L6) derivations on 200 random deep terms (including uninterpreted $g$); checked all 11 rules of $R$ on explicit quotient Herbrand models (both inconsistent with `BAD=True` and consistent with `BAD=False`, confirming $\mathrm{eq}(g(0), g(0+0))$ is not derivable); tested 150 random $(\Sigma, \Phi)$ instances, synthesizing and Def. 2-verifying a literal ground Horn derivation for every positive answer (`13/150` positive, all verified), plus $(\emptyset, \mathrm{BAD}) \mapsto \mathrm{False}$:
   `CLEAN_CLAIM_1_1_OK l6_checked=200 random_true_certified=13/150`
3. **Explicit Def. 2 derivations of $\Sigma_{G_n} \vdash_R \mathrm{BAD}$ and exhaustive $K \in \{0, 1, 2\}$ (all monotonicity directions):**
   `CLEAN_SIGMA_G4_CERTIFIED_OK steps=2085`
   `CLEAN_SIGMA_G6_CERTIFIED_OK steps=7542`
   `CLEAN_LEMMA21_K0_OK n=4 subsets=1 min_giant=12 bound=12`
   `CLEAN_LEMMA21_K1_OK n=6 subsets=46 min_giant=30 bound=25`
   `CLEAN_LEMMA21_K2_OK n=8 subsets=3571 min_giant=56 bound=42`
4. **Existential $K$-pebble game stress tests (P1)–(P4):** Randomized restrict/extend walks plus deterministic vertex isolations forcing defect-sliding flips on $G_{10}$ ($K=3$) and $G_{12}$ ($K=4$):
   `CLEAN_GAME_K3_OK trials=4000 flips=35`
   `CLEAN_GAME_K4_OK trials=1000 flips=8`
5. **Full local-closure transport checks (Claim 2.3):**
   - $K = 2$ on $G_8$ with a 10-rule set exercising reflexivity, unit clauses, compound `+`, fresh constant `d_fresh`, fresh function `f_fresh`, nullary predicate, and $0+0$ matching:
     `CLEAN_TRANSPORT_K2_FULL_OK derived=351 checks=687`
   - $K = 3$ on $G_{10}$ with a 3-variable rule set exercising $E_0, E_1$, all triple permutations, contradiction rule `BAD`, `eq(x+y, z)`, and repeated variables:
     `CLEAN_TRANSPORT_K3_FULL_OK derived=540 checks=2160`
6. **Confirmation of B1 (`r_toy` on $\Sigma_{\mathcal{B}}$) and closed-signature non-claim:**
   - `CLEAN_RTOY_SIGMA_B_DERIVES_BAD=True` (confirming `verify.py`'s `r_toy` derives `BAD` from $\Sigma_{\mathcal{B}}$).
   - `CLEAN_CLOSED_SIG_LOCAL_EXT_OK trials=100` (confirming that over the closed Herbrand universe $\mathcal{T}(\mathcal{L})$ with *no* fresh constants, a simple `Is0`/`Is1`/`INCON` local rule set matches $\vdash_R$ on all 100 random queries).

---

## 8. Non-Claims & Scope Caveats

1. **Not external peer review; not formally verified:** This is an internal blind audit supported by finite sanity checks. No part of `PROOF.md` is formalized in Lean 4 or another proof assistant.
2. **Primary-source edition checked:** The conjecture and definitions were verified directly in `arXiv:cs/0007020v2` (`tools/.arxiv_cache/pdf/cs_0007020.pdf`). Neither the paywalled *ACM TOCL* 3(4):521–541 (Oct 2002) print PDF nor the *KR 1992* proceedings PDF was inspected directly.
3. **Novelty not exhaustively certified by this audit:** Bounded `search_web` queries for prior disproofs of Givan–McAllester's conjecture (including checks on Givan, McAllester, Ganzinger, Basin–Ganzinger, Sofronie-Stokkermans, Feder–Vardi, Tseitin/3-LIN, and abelian groups) returned no prior disproof. However, `notes/novelty-g2-watch-3.md` was intentionally left unread to preserve blindness, and `TARGET.md:33` notes Gate 2 API residuals (OpenAlex/Semantic Scholar HTTP 429, Hexagon DNS error); this audit does not certify Gate 2/3 novelty.
4. **Closed-signature restriction (no fresh constants):** The counterexample $R$ refutes the conjecture in its standard `cs/0007020v2` formulation (where inputs $(\Sigma, \Phi)$ permit arbitrary fresh constant symbols). If inputs were artificially restricted to the closed Herbrand universe $\mathcal{T}(\mathcal{L})$ with *no* fresh constants, every term evaluates in $\mathbb{F}_2$ and this specific $R$ admits a trivial local extension (verified above). Whether the conjecture holds under a fixed-signature-without-fresh-constants restriction is neither proved nor disproved here.
5. **Clean-room scripts:** The auditor's C and Python clean-room scripts were stored only in the conversation scratch directory and were not added to the repository.

---

## 9. R2 Delta Audit (`2026-12-29`, re `#1594`)

- **Diff inspected:** Full `git diff` across `PROOF.md`, `TARGET.md`, and `verify.py` reviewed line-by-line (`notes/` still unread; auditor touched only `AUDIT.md`).
- **Resolution check:**
  - **B1 (`PROOF.md` §5, `verify.py:230,789-790`):** Resolved — all 7 bullets match `verify.py` accurately (Rules 1–8 quotient check; `d_l1`–`d_l5` + inlined normalization in `SIGMA_G4`; `decide_R` cases; `G_4,G_6,G_8,G_10` connectedness; both-direction monotonicity on `G_8`; `G_10` two 3-edge game sequences; 6-rule `r_toy` max 3 vars with `+`, 4 hardcoded steps, non-conservative, no `BAD` underivability claim).
  - **B2 (`PROOF.md:17`, `TARGET.md:22`):** Resolved — correctly states fresh-constant ground conservativity is weaker than full FO sentence-level conservativity, so the proof covers both.
  - **B3 (`PROOF.md:55`, §3.2, `TARGET.md:21`):** Resolved — $O((M+1)^3)$ is scoped to bounded-arity $\mathcal{L}_{\mathrm{ext}}$ on a deduplicated DAG under unit-cost symbol operations (handling $M = 0$), while general Theorem 1 states polynomial time in the full input DAG representation/bit size.
  - **Nits N1, N3–N9:** Resolved (`eqs. (3), (5), (11), (16), (19)`; proof-of-(2) connectedness; `any r clean clusters`; `k := 0` for $R' = \emptyset$; vector space renamed $V \to \mathbb{V}$; $\vec{e}$ shorthand explained; $\sigma(x) \in Y$ subterm-closure note; `ast.Invert` check, both-direction `g2.issubset`, and `|C(\emptyset)| == |V|` added in `verify.py`). Only N2 (harmless $\Vdash_R$ vs $\vdash\!\!\gg_R$) remains (plus harmless historical timestamp `2026-12-28T19:10:44Z` on `TARGET.md:35`).
- **R2 Verifier re-run (verbatim):**
  - Command: `.venv/bin/python -B -W error -u targets/givan-mcallester-cs0007020-local-conservative-ext/verify.py`
  - Exit code: `0`, stderr: `0` bytes
  ```text
  AST_AUDIT_OK nodes=8424
  RULES_AND_L5_OK l5_pairs=64
  SIGMA_G4_DERIVATION_OK steps=1750
  GRAPHS_AND_GAME_OK subsets_checked=3618 forced_flips=1
  CLAIM_2_3_TRANSPORT_OK toy_steps=4
  ALL_CHECKS_PASSED
  ```
- **Final R2 Verdict:** **`PASS`** (0 blocking defects; ready for Gate 3 novelty check disjoint from G2 `watch-3`).
