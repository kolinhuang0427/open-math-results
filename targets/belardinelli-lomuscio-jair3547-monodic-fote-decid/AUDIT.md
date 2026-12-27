# Blind Primary Audit (Audit #1): `belardinelli-lomuscio-jair3547-monodic-fote-decid`

- **Auditor:** `audit-3` (strictly blind primary audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, freshly downloaded publisher VoR PDF, JAIR landing page, and `arXiv:1401.5849v1` self-deposit; did NOT list or read `notes/` or any forbidden/other-auditor board posts)
- **Timestamp (UTC):** `2026-12-27T09:42:29Z`
- **Target:** `targets/belardinelli-lomuscio-jair3547-monodic-fote-decid/`
- **Verdict:** **`PASS`** (zero blocking mathematical, source-fidelity, or verification issues; 5 minor non-blocking nits documented in §6)

---

## 1. Primary Source & Bibliographic Verification (VoR PDF & Landing Page)

Freshly downloaded canonical publisher VoR PDF from `https://www.jair.org/index.php/jair/article/download/10777/25734` to `/tmp/aud3_bl12/jair3547.pdf` (visually inspected pp. `1`, `7`, `41` as page images and extracted text on pp. `1`, `4–13`, `17`, `37–41`), plus publisher landing page `https://www.jair.org/index.php/jair/article/view/10777` and self-deposit `https://arxiv.org/pdf/1401.5849v1`:

| Check | Verified Value | Match vs `TARGET.md` |
|---|---|---|
| Title & Authors | *Interactions between Knowledge and Time in a First-Order Logic for Multi-Agent Systems: Completeness Results* — F. Belardinelli, A. Lomuscio (Imperial College London) | Exact match |
| Venue & Pagination | *Journal of Artificial Intelligence Research* **45** (2012) `1-45`; PDF `page_count = 45` | Exact match (`45` pp.) |
| Dates | PDF p. 1 masthead: `Submitted 11/11; published 9/12`; JAIR landing page: `Published: Sep 10, 2012` (age `14.29` years as of Dec 27, 2026; `TARGET.md` conservatively notes `14.2` years) | Match |
| VoR Size & SHA-256 | `377,213` bytes; `80eeb90e14b5644ef99fc68ad3f569280fd9593a08ee459f509aaa56bf884e32` | Exact 64-hex match |
| `arXiv:1401.5849v1` | `377,213` bytes; `80eeb90e14b5644ef99fc68ad3f569280fd9593a08ee459f509aaa56bf884e32` | Confirmed byte-identical |
| Copyright / License | PDF p. 1 footer verbatim: `©2012 AI Access Foundation. All rights reserved.`; landing page: AI Access Foundation diamond OA (`© Copyright 1993-2025 AI Access Foundation, Inc.`), zero errata/corrigenda/retractions | Exact match |
| Verbatim §6 Quote (p. 41) | Visually verified word-for-word against PDF p. 41 ¶4 (including original typos `Hodkinson at al., 2000` and `Wolter & Zakharyaschev 2001`) | Exact match |
| Definitions 1–7, Table 1–2, Theorems 1–2 & 7–11 | Verified verbatim on PDF pp. `4–10`, `37–41` (including confirming Theorem 11's printed typo `QKT^{1,4}_m` on p. 41 for §5.8's `QKT^{1,4,5}_m`) | Exact match |

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

### 2.1 Semantic & Syntactic Alignment with VoR (Definitions 1–5, pp. 4–7)
- **Language $\mathcal{L}_m, \mathcal{LC}_m$ (Def. 1, p. 4):** Primitives `P^k(t_1,...,t_k)`, `¬`, `→`, `∀x`, `○`, `U`, `K_i` (plus `C` in $\mathcal{LC}_m$), with no function symbols and no equality. Standard abbreviations `∧, ∨, ↔, ∃, G, F, K̄_i`. Replacing `⊤` in `F ψ := ⊤ U ψ` and `G ψ := ¬(⊤ U ¬ψ)` by the closed unary formula `∀x(E(x) → E(x))` keeps every modal/temporal subformula strictly within variable `x` and unary predicates `{E, I, J} ∪ {T_a : a ∈ T}`.
- **Non-strict Until (Def. 4, p. 6):** `(P^σ, r, n) |= ψ U ψ'` iff `∃ n' ≥ n` with `ψ'` at `n'` and `ψ` on `[n, n')`. Hence `F` and `G` are reflexive (`n' ≥ n`), and `○ G ¬E(x)` at `(r, n)` means `∀ n' ≥ n + 1, ¬E(x)` — matching every step of `PROOF.md` exactly.
- **Satisfiability convention (Def. 4, p. 6):** Satisfiable at *some* point `(r, n)` (validity = true at *every* point). Using `○φ_T` satisfies BOTH Def. 4 ("some point", via `(r_0, 0)`) AND the stricter initial-time convention ("at `(r_0, 0)`") even under `uis`, whereas `φ_T` alone cannot hold at `n = 0` under `uis + sync` (verified explicitly in our clean-room script: `(P6)` under `uis + sync` forces `I(I, r(0)) = D`, then `(C3)+(P3)` forces `I(E, r(0)) = D`, and `(C1)` empties `E` at `n = 1`, contradicting `(C3)`).
- **Monodicity (Def. 5, p. 7):** Every subformula of `○φ_T` headed by `K_1`, `○`, or `U` (after full expansion of `G, F, K̄_1, ∃, ∧, ∨, ↔`, including the dead-tile contradiction `T_a(x) ∧ ¬T_a(x)` and empty pairwise conjunction when `|T| = 1`) has at most `1` free variable (`x`), `0` binary predicates, `0` equality symbols, and `0` constants. Formula size is `O(|T|^2)`, polynomial-time computable from `T`.

### 2.2 Soundness of $(\Rightarrow)$: Tiling $\implies$ Satisfiability in $\mathsf{QIS}^{\mathrm{nl,pr,sync,uis}}_m$
- Construction: $D = \mathbb{N}$, $R = \{r_k : k \in \mathbb{N}\}$, $r_k(0) = \langle \bot, 0, \dots, 0\rangle$, $r_k(n) = \langle (k, n), n, \dots, n\rangle$ ($n \ge 1$).
- **Well-definedness of $I$ on global states (Def. 2, p. 5):** Because the environment component is $\bot$ at $n = 0$ and $(k, n)$ at $n \ge 1$, every global state $r_k(n)$ ($n \ge 1$) is distinct from all others and from $r_k(0)$, and $I(\cdot, r_k(0)) = \emptyset$ is uniform across all $k$. Thus $I(P, r_k(n))$ is a well-defined function of the global state $r_k(n)$ alone.
- **Interaction properties (Def. 3, p. 5):** Since $r_k(n)_i = n$ for every agent $i \in \{1,\dots,m\}$ and all $n \ge 0$, we have $(r_k, n) \sim_i (r_{k'}, n') \iff n = n'$, directly satisfying `sync`, `pr` (taking $k_0 = n - 1$), `nl` (taking $k_0 = n + 1$), and `uis` ($r_k(0) = r_{k'}(0)$).
- **Satisfaction of all 17 schemas at $(\mathcal{P}, r_0, 1)$ (hence $\bigcirc\varphi_{\mathbf{T}}$ at $(\mathcal{P}, r_0, 0)$):** Checked axiom-by-axiom and confirmed directly by our primitive-connective semantic evaluator.

### 2.3 Soundness of $(\Leftarrow)$: Satisfiability in $\mathsf{QIS}^{\mathrm{nl}}_1$ $\implies$ Tiling
- Forgetting agents $2, \dots, m$ (folding $(l_2, \dots, l_m)$ into $L_e$ so global states remain distinct and $I$ stays well-defined) yields a model in $\mathsf{QIS}^{\mathrm{nl}}_1$ with $(\mathcal{P}, r_0, n_0) \models \varphi_{\mathbf{T}}$ ($n_0 \ge 1$). Let $S_0 = \{(r, s) : (r_0, n_0) \sim_1 (r, s)\}$; note $(r_0, n_0) \in S_0$ by reflexivity, so all $K_1$-prefixed schemas hold at both $(r_0, n_0)$ and every $(r, s) \in S_0$.
- **Step 1 (`nl` synchronization):** Induction on $j \in \mathbb{N}$ proving $(r_0, n_0 + j) \sim_1 (r, s + j)$ uses ONLY Def. 3 `nl` for agent `1` and `(C1), (C3), (C4)`:
  - Case 1 (`(r_0, n_0 + j + 1) ~_1 (r, s + j)`): pick $d$ via `(C3)` at `(r_0, n_0 + j)`; `(C4)` + symmetry of `~_1` gives `(r_0, n_0 + j + 1) |= E(d)`, contradicting `(C1)` at `(r_0, n_0 + j)`.
  - Case 2 (`k > s + j + 1`): taking $k' = s + j + 1 \in [s + j, k)$ gives `(r_0, n_0 + j) ~_1 (r, s + j + 1)` as well as `(r_0, n_0 + j) ~_1 (r, s + j)`; `(C3)+(C4)` gives `E(d)` at both `(r, s + j)` and `(r, s + j + 1)`, contradicting `(C1)` at `(r, s + j)`.
  - Hence $k = s + j + 1$. **Airtight.**
- **Step 2 (Surjective run-independent clock $t : D \to \mathbb{N}$):** `(C2)+(C1)` give unique $t_{r,s}(d) \in \mathbb{N}$; Step 1 + `(C4)` make $t_{r,s}(d) = t(d)$ independent of $(r, s) \in S_0$; `(C3)` at `(r_0, n_0 + j)` makes $t$ surjective. **Airtight.**
- **Step 3 (Saturated consecutive columns):** `(P1)+(P3)+(P3')` force $I$ on $(r, s + j)$ to equal the full fiber $t^{-1}(i(r, s))$ for all $j \ge 0$; `(P2)+(P4)+(P4')` force $J$ to equal $t^{-1}(j(r, s))$; the $G$-conjunct of `(P5)` at $j = i(r, s)$ forces $j(r, s) = i(r, s) + 1$; `(P6)` + surjectivity of $t$ produce $(r_i, s_i) \in S_0$ with $i(r_i, s_i) = i$ for every $i \in \mathbb{N}$. **Airtight.**
- **Step 4 (Tiling extraction):** `(T3)` assigns a unique tile to $(d, j)$; `(T1)+(T2)` on $(r_i, s_i + j)$ make $\tau(i, j)$ independent of the choice of $d \in t^{-1}(i)$; `(T4)` enforces vertical matching; `(T5)` on $(r_i, s_i + j)$ plus `(T1)` and Step 1 enforces horizontal matching (with dead-tile contradictions impossible to satisfy). **Airtight.**

### 2.4 Complexity, Table 1 Row Coverage, & Scope
- **$\Pi_1^0$-hardness / $\Sigma_1^0$-hardness:** $\mathbb{N} \times \mathbb{N}$ Wang tiling is $\Pi_1^0$-complete (Berger 1966 / König's lemma); $\mathbf{T} \mapsto \bigcirc\varphi_{\mathbf{T}}$ is a polynomial-time many-one reduction to satisfiability on every `nl`-bearing class in Table 1 (p. 7), covering all 7 `nl`-bearing rows for $\mathcal{L}^1_1$, $\mathcal{L}^1_m$, and $\mathcal{LC}^1_m$. Negation yields $\Sigma_1^0$-hardness of validity.
- **Exact completeness:** Verified directly on PDF pp. `8–10` (Defs. 6–7, Table 2, Theorem 2) and pp. `37–41` (Theorems 7–11) that all axiomatized `nl`-bearing systems (`QKT^3_m, QKT^4_m, QKT^{2,3}_m, QKT^{1,4}_m, QKT^{2,3}_1, QKT^{1,4,5}_m, QKTC^{1,4,5}_m`) use exclusively recursive axiom schemes and finitary inference rules (`MP, Gen, Nec, T3, C2`). Thus validity is $\Sigma_1^0$-complete and satisfiability is $\Pi_1^0$-complete for every recursively axiomatizable `nl`-bearing class in Table 1, while unaxiomatized rows (`QIS^{nl,uis}_m, QIS^{nl,pr,uis}_m` over $\mathcal{L}^1_m$ with $m \ge 2$, and the 6 `✗` `nl`-rows over $\mathcal{LC}^1_m$ with $m \ge 2$) properly claim hardness only.
- **Scope & non-claims:** Accurately excludes `pr`-without-`nl`, interaction-free classes, finite-domain model checking, and branching-time/explicit-knowledge extensions; transparently discloses the uninspected paywalled prior-work residual (Gabbay–Kurucz–Wolter–Zakharyaschev 2003 Ch. 13.2; Gabelaia et al. 2005).

---

## 3. Execution & Independent AST Audit of `verify.py`

Executed `.venv/bin/python -B -W error -u targets/belardinelli-lomuscio-jair3547-monodic-fote-decid/verify.py`:
- **Exit code:** `0`
- **Verbatim stdout** (exact character-for-character match to `TARGET.md` and `PROOF.md`):
```text
AST_SELF_AUDIT=PASS nodes=2271 imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not', 'USub'] | AXIOMS=17 MAX_FV=1 QIS_TILING_OK=(True,False,False) NL_SHIFTS=[(3, 4, 5)] | ALL_CHECKS_PASSED
```
- **Independent AST audit of `verify.py`:** `253` lines, `2,271` AST nodes, `imports=['ast', 'sys']`, `ImportFrom=[]`, `binops=['Add', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `float/complex constants=[]`, `open` calls strictly `[line 22]` (inside `ast_self_audit`), no `eval`/`exec`/`pow`/`divmod`/`round`, strictly deterministic pure-integer arithmetic.

---

## 4. Independent Zero-Shared-Code Clean-Room Verification

Wrote and ran an independent script `/tmp/aud3_bl12/clean_bl12_audit3.py` (deleted before completion) directly from Definitions 1–5 of Belardinelli & Lomuscio (2012):
1. Expanded all 17 schemas of $\varphi_{\mathbf{T}}$ and $\bigcirc\varphi_{\mathbf{T}}$ into primitive Definition 1 connectives (`PRED, NOT, IMP, ALL, X, U, K`) across 5 concrete tile sets (`1x1`, `2x2`, `3x3`, vertical dead-tile `dead_v`, horizontal dead-tile `dead_h`), verifying closedness, strict monodicity (`MAX_FV=1`), single variable `{'x'}`, single agent `{1}`, unary-only predicates, zero equality, zero constants.
2. Directly evaluated all 17 primitive AST schemas on the Proof's `QIS^{nl,pr,sync,uis}_2` model (`uis` at `n = 0`, distinct global states at `n >= 1`, exact Def. 3 verification of `uis, sync, pr, nl`, evaluation of `X(ax)` at `(r_0, 0)`):
   - All 17 schemas satisfied for valid `1x1`, `2x2`, and `3x3` tilings;
   - Pure vertical shift defect fails **only** `['T4']`; pure horizontal shift defect fails **only** `['T5']`;
   - Dead vertical tile set fails `['T4']`; dead horizontal tile set fails `['T5']`.
3. Directly simulated Step 1 on concrete asynchronous 2-run `QIS_1` models with `(r_0, 1) ~_1 (r_1, 3)` across all `4^4 = 256` local-state trajectories on `r_1`, checking Def. 3 `nl` + `(C1)+(C3)+(C4)` directly via predicate `E`: unique surviving shift is `[(3, 4, 5)]`.
4. Directly verified exhaustively that $\varphi_{\mathbf{T}}$ without outer $\bigcirc$ is unsatisfiable at `n = 0` under `uis + sync`.

**Verbatim clean-room stdout (`exit 0`):**
```text
CLEAN_ROOM_AUDIT3=PASS PRIMITIVE_MONODIC_CASES=5 MAX_FV=1 VARS={'x'} AGENTS={1} VALID_TILINGS=(1x1:True,2x2:True,3x3:True) PURE_DEFECTS=(vert:['T4'],horiz:['T5']) DEAD_TILES=(vert:['T4'],horiz:['T5']) ASYNC_NL_CHECKED=256 VALID_SHIFTS=[(3, 4, 5)] UIS_N0_WITHOUT_X_SAT=False
```

---

## 5. Formatting, Balance, & Hygiene Check

- **`PROOF.md` (`144` lines):** fenced backticks `4` (even), inline backticks `100` (even), raw unescaped `$` = `766` (even), code-stripped `$` = `766` (even), `0` odd-`$` lines, **`0` leaks** (`0` `notes/`, `0` `#seq`, `0` swarm agent handles or gate labels), accurate disclaimers present.
- **`TARGET.md` (`57` lines):** fenced backticks `4` (even), inline backticks `48` (even), raw unescaped `$` = `66` (even), code-stripped `$` = `66` (even), `0` odd-`$` lines, accurate disclaimers present. (Internal strings found: standard YAML frontmatter `owner: scout-3` on line 6, and line 21 prior-art receipt `[notes/novelty-g2-watch-3.md](notes/novelty-g2-watch-3.md) (G2_PASS, ...)` — see Nit 5 below.)

---

## 6. Minor Non-Blocking Nits (Informational Only)

1. **`PROOF.md` line 72 prose slip:** Writes *"For every $(r_k, 1 + j) \sim_1 (r_0, 1)$ ($j \ge 0$)"*; since $(r_k, n) \sim_1 (r_{k'}, n') \iff n = n'$ in $\mathcal{P}$, this should read *"For every $(r_k, 1) \sim_1 (r_0, 1)$ and every $j \ge 0$"* (with $(r_k, 1 + j) \sim_1 (r_{k'}, 1 + j)$ for `(C4)`). Does not affect the model definition or validity.
2. **`PROOF.md` line 125 numbering slip:** Parenthetical says *"check 2 verifies the algebraic step rule rather than simulating predicates `E, C1, C3, C4`"* — that clause describes **check 3** (`NL_SHIFTS`), whereas the second clause (*"its vertical/horizontal defect checks mutate single cells"*) describes check 2.
3. **`PROOF.md` $(\Rightarrow)$ constant interpretation:** Definition 2 (p. 5) formally assigns a fixed $I(c) \in D$ to every individual constant $c$; fixing $I(c) := 0 \in \mathbb{N}$ trivially completes Definition 2 (irrelevant to the constant-free sentence $\bigcirc\varphi_{\mathbf{T}}$).
4. **Theorem 7 reference:** `PROOF.md` §1 and `TARGET.md` list `§5.5–§5.8` / `Theorems 8–11 (pp. 39–41)` without explicitly naming `§5.4` / `Theorem 7 (p. 37)` (which axiomatizes $\mathsf{QIS}^{\mathrm{nl}}_m$ via $\mathsf{QKT}^3_m$, already included in Table 1 p. 7 & Theorem 2 p. 10 and covered by "including").
5. **`TARGET.md` line 21 internal receipt reference:** `PROOF.md` has strictly `0` leaks and `0` `notes/`/`#seq` references; `TARGET.md` line 21 includes a link to `[notes/novelty-g2-watch-3.md](notes/novelty-g2-watch-3.md)` (`G2_PASS`, mentioning `watch-3` in the filename). Flagged transparently in case `TARGET.md` is intended to strip internal receipt/gate names before external export.
