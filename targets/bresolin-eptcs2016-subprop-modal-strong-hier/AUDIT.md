# Blind Pass-1 Adversarial Audit: `bresolin-eptcs2016-subprop-modal-strong-hier`

- **Verdict:** `PASS` (`0` blockers, `4` minor non-blocking nits)
- **Audited Artifacts & Exact SHA-256 Digests:**
  - [TARGET.md](TARGET.md): `8823dac0` (`8823dac070e18f1b0786539582f4b47ab6e81b4a46ca83b420129ef6f3627bf8`, `37` lines, `3,901` B)
  - [PROOF.md](PROOF.md): `7cb4e92d` (`7cb4e92d349adccb59264d30df32aa99c45a636bd23d332f4e8291d0210f47e6`, `209` lines, `38,988` B)
  - [verify.py](verify.py): `e8fc3fde` (`e8fc3fde4625c19eb4397cfb7812d643d59e0b6cd17431fc972710a25bfc70ce`, `658` lines, `23,216` B)
- **Primary & Journal Published Sources Verified (Compiled PDFs):**
  - **Conference VoR:** Davide Bresolin, Emilio Muñoz-Velasco, and Guido Sciavicco, *"On the Expressive Power of Sub-Propositional Fragments of Modal Logic"*, *GandALF 2016*, *EPTCS* **226**, pp. 91–104 (2016), `doi:10.4204/EPTCS.226.7`, `arXiv:1609.04091` (`14` pages, compiled PDF SHA-256 `d822544f00f1fe1cc0d0a095a015ed28e92c6ee759db7233e7281b15aa929d26`, matching [TARGET.md](TARGET.md) L10 bit-for-bit).
  - **Journal Version:** Davide Bresolin, Emilio Muñoz-Velasco, and Guido Sciavicco, *"On Sub-Propositional Fragments of Modal Logic"*, *Logical Methods in Computer Science* **14**(2:16), pp. 1–35 (2018), `doi:10.23638/LMCS-14(2:16)2018`, `arXiv:1611.08800v4` (`35` pages, compiled PDF SHA-256 `b6f937a2c4deb553272aed9706c3b725bbf3f5823d90b4cfc484eeb546319ae0`).

---

## Executive Summary

An extra-adversarial blind audit of [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), and [verify.py](verify.py) against both the *EPTCS* **226** (2016) VoR PDF and the *LMCS* **14**(2:16) (2018) journal version confirms **complete mathematical soundness (`0` blockers)** for Part 1 (strong expressivity hierarchy):

1. **Main Theorem 1 (Lemma 2.1 + Theorem 2.2):** Rigorously resolves all four remaining unresolved dashed strong-hierarchy arrows ($\mathbf{L}^{\mathrm{Krom}} \prec^s \mathbf{L}^{\mathrm{Bool}}$, $\mathbf{L}^{\mathrm{core}} \prec^s \mathbf{L}^{\mathrm{Horn}}$, $\mathbf{L}^{\mathrm{core},\Diamond} \prec^s \mathbf{L}^{\mathrm{Horn},\Diamond}$, $\mathbf{L}^{\mathrm{core},\Box} \prec^s \mathbf{L}^{\mathrm{Horn},\Box}$) across $\mathbf{L} \in \{\mathbf{K}_N, \mathbf{K}, \mathbf{T}, \mathbf{K4}, \mathbf{S4}, \mathbf{S5}\}$ (with or without universal modality $[U]$) via one-world literal collapse and coordinatewise majority polymorphism.
2. **Main Theorem 2 (Theorem 3.1 + Section 3.3):** Every claimed flaw in the *EPTCS* **226** (Theorems 8–9, pp. 99–101) and *LMCS* **14**(2:16) (Theorems 3.10–3.11, pp. 13–15) Krom-equivalence proofs was independently confirmed verbatim in both compiled PDFs. The two-step translation `(F1)/(F2) + (B1)/(B2)/(D1)/(D2)` is completely sound, complete, polynomial-time, and $O(|\varphi|^2)$-symbol across every class of multi-modal Kripke frames $\mathcal{C}$.
3. **Scope Honesty & Verifier Integrity:** Both [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) honestly scope the resolution to Part 1 only, explicitly noting the two remaining reflexive $\mathbf{T}/\mathbf{S4}$ arrows and the open Part 2 complexity fragments. [verify.py](verify.py) is completely independent, uses genuine unmasked Kripke semantics, has `0` `//` ops, passes hardened `ast_self_audit()`, and runs deterministically with `RC=0` under `-u -B -W error`.

Four minor, non-blocking editorial/documentation nits (N1–N4) are recorded below.

---

## 1. Primary Source, Journal Version, and Prior-Art Verification

All 14 pages of *EPTCS* **226** (`1609.04091`, inspected visually and textually on pp. 91–104) and all 35 pages of *LMCS* **14**(2:16) (`1611.08800v4`, with visual inspection of p. 6 definitions and p. 18 Figure 3) were checked against [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md):

- **Metadata & License ([TARGET.md](TARGET.md)):** Exact match on title, authors and order (Davide Bresolin, Emilio Muñoz-Velasco, Guido Sciavicco), venue (*GandALF 2016*, *EPTCS* **226**, pp. 91–104, `doi:10.4204/EPTCS.226.7`), VoR PDF SHA-256 (`d822544f...`), and CC-BY license (p. 1 footer).
- **Verbatim Problem Statement ([TARGET.md](TARGET.md) L30 vs. *EPTCS* **226** p. 103, Section 5 Conclusions):** Exact character-for-character verbatim match (preserving the original *"do not seem"*).
- **Diagram Accounting (Verified Visually):**
  - *EPTCS* **226** Figure 1 (p. 103) displays **exact 8 dashed arrows**: `Bool -> Krom`, `Bool -> Horn`, `Krom -> Krom,Box` (inside red $\equiv$-box), `Krom -> Krom,Dia` (inside red $\equiv$-box), `Krom -> core`, `Horn -> core`, `Horn,Box -> core,Box`, `Horn,Dia -> core,Dia`.
  - *LMCS* **14**(2:16) Figure 3 (p. 18) upgrades `Bool -> Horn` and `Krom -> core` to solid red ($\prec^s$, Theorem 3.2), leaves the **4 arrows resolved here** dashed in both the $\mathbf{K}/\mathbf{K4}$ and $\mathbf{T}/\mathbf{S4}$ diagrams (alongside the 2 dashed $\prec^w$ arrows inside the $\equiv^e$-box), and additionally leaves `Horn -> Horn,Dia` and `core -> core,Dia` dashed in the reflexive $\mathbf{T}/\mathbf{S4}$ diagram (Fact 3.9).
- **Source Proof Gaps Claimed in [PROOF.md](PROOF.md) Section 3.3 (Verified Verbatim in Both PDFs):**
  1. *Shared-successor Case 1 conflict:* Verified verbatim in *EPTCS* **226** pp. 99, 101 and *LMCS* **14**(2:16) pp. 13, 15 (per-world $v \in W_i$ assignment sets $p$ true on successors when $M, v \Vdash \lambda_2^i$ and $\neg p$ on witness successor(s) when $M, v \Vdash \Diamond\lambda$ or $\Box\lambda$, conflicting on shared successor $t = 3$).
  2. *Invalid Case 2 extension:* Verified verbatim in *EPTCS* **226** pp. 99–101 and *LMCS* **14**(2:16) pp. 13, 15 (*"identical to the above one"* places $p$ true on successors where $\lambda$ holds, falsifying $\nabla_i\Box_\alpha(\neg p \vee \neg\lambda)$).
  3. *Missing outer-modality flattening:* Verified in both papers — neither flattens nested mixed literals such as $\Box_\alpha \Diamond_\alpha p$ or $\Diamond_\alpha \Box_\alpha p$.
  4. *Typo & wording:* Verified `M, v |= Box lambda_1^i` in *EPTCS* **226** p. 101 and *LMCS* **14**(2:16) p. 15, and *"equi-satisfiable"* wording in *EPTCS* **226** pp. 99–101.
- **Prior-Art Check:** Web searches confirmed Wałęga (*JELIA 2019*, *LNCS* 11468, `doi:10.1007/978-3-030-19570-0_48`) settled $\mathbf{T}^{\mathrm{core},\Box}$, $\mathbf{K4}^{\mathrm{core},\Box}$, and $\mathbf{S4}^{\mathrm{core},\Box}$ as $\mathrm{NL}$-complete (accurately cited in [TARGET.md](TARGET.md) L37 and [PROOF.md](PROOF.md) L29). No 2018–2026 publication resolving the four remaining strong-hierarchy separations or repairing the *EPTCS* **226** / *LMCS* **14**(2:16) Krom-equivalence proofs was found.

---

## 2. Adversarial Mathematical Audit of [PROOF.md](PROOF.md) (`7cb4e92d`)

1. **Definitions & Grammar (Section 1):** Positive literal grammar (Eq. (2) of *EPTCS* **226**, Eq. (2.2) of *LMCS* **14**(2:16)), clausal grammar with box prefix $\nabla = \Box_{\alpha_1}\cdots\Box_{\alpha_s}$ permitted in all fragments including diamond fragments, optional universal modality $R_U = W \times W$, and model-extending reducibility $\preceq^s$ (fixing the frame $\mathcal{F}$ and extending only the valuation to a finite $\mathcal{P}' \supseteq \mathcal{P}$) match both papers exactly. Transitivity of $\preceq^s$ (L71–L74) is exact.
2. **Lemma 2.1 (One-World Collapse and Majority Closure):**
   - Structural induction on $\lambda$ shows uniform equivalence on $\mathcal{F} = (\{w\}, (R_\alpha))$ ($R_\alpha \in \{\emptyset, \{(w, w)\}\}$) to a valuation-independent $e(\lambda) \in \{\top, \bot\} \cup \mathcal{P}'$.
   - Prefix $\nabla$: if any $R_{\alpha_j} = \emptyset$, the first empty relation makes $\nabla D$ vacuously true for every valuation; otherwise $\nabla D \equiv D$ at $w$.
   - Binary disjunction $D^*$ over $\{\top, \bot\} \cup \{x, \neg x \mid x \in \mathcal{P}'\}$: handled cleanly across $\top$, $0$-, $1$-, and $2$-literal reductions via pigeonhole principle ($|I_1| + |I_2| \ge 4 > 3$). Airtight.
3. **Theorem 2.2 (Four Remaining Strong Separations):**
   - The one-world reflexive frame $R_\alpha = \{(w, w)\}$ (and $R_U = \{(w, w)\}$) is reflexive, transitive, symmetric, and Euclidean, belonging to every logic $\mathbf{L} \in \{\mathbf{K}_N, \mathbf{K}, \mathbf{T}, \mathbf{K4}, \mathbf{S4}, \mathbf{S5}\}$.
   - Because model-extending extensions keep the frame $\mathcal{F}$ fixed and coordinatewise majority commutes with restriction to $\mathcal{P}$, Lemma 2.1 rules out any $\mathbf{L}^{\mathrm{Krom}}$ model-extending equivalent for any formula falsified by majority of three models.
   - Witness $\psi_1 = p \vee q \vee r \in \mathbf{L}^{\mathrm{Bool}}$ ($V_1 = \{p\}, V_2 = \{q\}, V_3 = \{r\} \mapsto \mathrm{maj} = \emptyset$) and witness $\psi_2 = \neg p \vee \neg q \vee r \in \mathbf{L}^{\mathrm{Horn}} \cap \mathbf{L}^{\mathrm{Horn},\Diamond} \cap \mathbf{L}^{\mathrm{Horn},\Box}$ ($V_1 = \{p\}, V_2 = \{q\}, V_3 = \{p, q, r\} \mapsto \mathrm{maj} = \{p, q\}$) are valid clauses and immediately separate all four arrows. Airtight.
4. **Theorem 3.1 (Two-Step Translation `(F1)/(F2) + (B1)/(B2)/(D1)/(D2)`):**
   - **Syntax & Termination:** Step 1 strictly decreases $\sum_\ell \max(0, \mathrm{md}(\ell) - 1)$ by $1$ per step while maintaining $\le 2$ literals per clause, ending at modal depth $\le 1$. Step 2 eliminates one forbidden depth-$1$ literal per step without introducing forbidden literals (boxes in `(D1)/(D2)` appear only in the allowed outer prefix $\nabla\Box_\alpha$; when $a = \top$, $\neg a = \neg\top = \bot$ is a valid negative literal).
   - **Soundness & Completeness (Every Frame Class $\mathcal{C}$):** Global witness definitions $V'(p) := \{t \in W \mid M, t \Vdash \lambda\}$ (Step 1) and $V'(p) := \{t \in W \mid M, t \not\Vdash a\}$ (Step 2) preserve the frame $\mathcal{F} \in \mathcal{C}$ unchanged and hold universally at every $t \in W$, immune to shared successors, cycles, self-loops, dead ends, and multi-modal interactions. Reverse implications verified across all 6 rules, unary clauses ($\ell_2 = \bot$), empty clauses $\nabla(\bot)$, $a = \top$, empty $W_\nabla$, and dead-end worlds.
   - **Asymptotic Size & Complexity Bound:** From clause $C_k$, Step 1 yields $O(|C_k|)$ clauses of size $O(|C_k|)$ and $O(|C_k|)$ fresh variables; Step 2 spawns at most $2$ auxiliary clauses per Step 1 clause (see **Nit N1** regarding the parenthetical `"at most doubling"` on L186), yielding $O(|\varphi|)$ clauses, $O(|\varphi|)$ fresh variables, $O(|\varphi|^2)$ symbol occurrences, and $O(|\varphi|^2 \log |\varphi|)$ bit-length in polynomial time.

---

## 3. Verifier Audit ([verify.py](verify.py), SHA-256 `e8fc3fde`)

- **Execution & Determinism:** Executed `.venv/bin/python -u -B -W error targets/bresolin-eptcs2016-subprop-modal-strong-hier/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`:
  - `RC1=0`, `RC2=0`, empty stderr, stdout **byte-identical** across both seeds, `0` `__pycache__` directories created:
    - `SUITE1_MAJ=PASS psi1_psi2_fail=OK clauses=252 core=180`
    - `SUITE2_BUGS=PASS shared_succ=OK case2_bad=OK outer_flat=OK`
    - `SUITE3_TRANS=PASS models_2w=256 single=10 e2e=9 mm_box_dia=OK`
    - `SUITE4_NEG=PASS nc1_3lit=OK nc2_horn_3lit=OK nc3_forb_dia=OK nc4_drop_aux=OK`
    - `AST_AUDIT=PASS imports=ast,signal,sys nodes=5165 div=0 pow=0 float=0 cli=0`
    - `OVERALL=PASS`
- **Independent AST & Safety Audit:** `5,165` AST nodes; imports strictly `ast`, `signal`, `sys` (zero `ImportFrom`, zero aliases); **zero** `ast.Div` (`/`), **zero** `ast.FloorDiv` (`//`, matching the `0` `//` disclosures in [TARGET.md](TARGET.md) L36 and [PROOF.md](PROOF.md) L5), **zero** `ast.Pow` (`**`), **zero** `float`/`complex` constants, **zero** `argv`; exactly `1` `open(__file__)` call (L22); active `signal.alarm(30)` (L646, cleared L652) verified at runtime and inside `ast_self_audit()`.
- **Semantic Independence (No Masked Rules):** `eval_pl`, `eval_lit`, `reach_prefix`, `eval_clause`, `eval_formula` (L203–L262) implement direct, unmasked multi-modal Kripke semantics; `check_single_rewrite_equiv` and `check_full_equiv_2w` exhaustively quantify over all $256 \times 2 = 512$ `(M, w)` pairs and all $2^{2 \cdot |\text{fresh}|}$ valuation extensions.
- **Additional Adversarial Edge-Case Verification (Run Independently During Audit):** Independently tested `translate_full` on two-forbidden-literal clauses ($\Diamond_0 p \vee \Diamond_0 q$, $\Diamond_0 p \vee \neg\Diamond_0 q$, $\Box_0 p \vee \neg\Box_0 q$) across all 512 2-world `(M, w)` pairs, on the empty clause $\Box_0(\bot)$, and on a two-deep-literal clause ($\Box_0\Diamond_0 p \vee \Diamond_0\Box_0 q$ with 4 fresh variables / 256 extensions across 32 diverse 2-world models): all passed with exact model-extending equivalence.

---

## 4. Hygiene Audit

- **Paths & Links:** Relative paths only; zero absolute user paths, zero file-URI links, zero at-mentions.
- **Pipeline / Telemetry Hygiene:** Zero worker handles, zero pipeline/audit telemetry, zero raw LaTeX label keys, zero HTTP status codes, and zero body `candidate` echoes outside the exempt repository-index YAML keys (`status:` at L4, `owner:` at L5 of [TARGET.md](TARGET.md)). Note that `B1`/`B2` in [PROOF.md](PROOF.md) and [verify.py](verify.py) are standard mathematical rewrite-rule names (`(F1)/(F2)`, `(B1)/(B2)`, `(D1)/(D2)`), not audit telemetry.
- **Math Delimiters:** Balanced across all markdown files ([TARGET.md](TARGET.md): `0` `$$`, `28` `$`; [PROOF.md](PROOF.md): `20` `$$`, `1,504` `$`).

---

## 5. Findings

### Blockers (`0`)

None.

### Minor Non-Blocking Nits (`4`)

- **N1 — Parenthetical constant factor in [PROOF.md](PROOF.md) L186 (`at most doubling` vs. `at most tripling`):** In the size-bound proof of Theorem 3.1, L186 states *"spawning one auxiliary clause ... (at most doubling the clause count per clause $C_k$ and adding at most $2$ fresh variables per Step 1 clause)"*. On a 1-clause Step 1 output containing two forbidden depth-1 literals such as $C_k = \Diamond_\alpha p \vee \Diamond_\beta q$, Step 2 spawns $2$ auxiliary clauses and produces $3$ clauses total (tripling $1 \to 3$, consistent with the immediately following *"adding at most $2$ fresh variables"*). All asymptotic bounds ($O(|\varphi|)$ clauses, $O(|\varphi|)$ fresh variables, $O(|\varphi|^2)$ symbols) remain completely valid.
- **N2 — Notation proximity of $\equiv_p$ ([PROOF.md](PROOF.md) L24, L159; [TARGET.md](TARGET.md) L35) to *LMCS* **14**(2:16) $\equiv^p$:** *LMCS* **14**(2:16) Section 3 (p. 6) uses superscript $\equiv^p$ for *model-preserving equivalence* (which does not hold between $\mathbf{L}^{\mathrm{Krom}}$ and $\mathbf{L}^{\mathrm{Krom},\Box}$ / $\mathbf{L}^{\mathrm{Krom},\Diamond}$), whereas [PROOF.md](PROOF.md) uses subscript $\equiv_p$ for polynomial-time satisfiability equivalence (explicitly qualified *"for satisfiability complexity"* in [PROOF.md](PROOF.md), though written as `(and \equiv_p)` without inline definition in [TARGET.md](TARGET.md) L35). Spelling out *"polytime equisatisfiability"* in [TARGET.md](TARGET.md) L35 (or using $\equiv^p_{\mathrm{sat}}$) would prevent any visual confusion with *LMCS* **14**(2:16)'s $\equiv^p$.
- **N3 — Brief background attribution in [PROOF.md](PROOF.md) L15:** Summarizing *LMCS* **14**(2:16) Theorem 3.2 (pp. 7–8) as *"using $\psi = p \vee q$ and intersection closure"* accurately describes the $\mathbf{K}, \mathbf{K4}$ case, while the $\mathbf{T}, \mathbf{S4}$ case in *LMCS* **14**(2:16) uses Nguyen's least-model Lemma 3.1 (background context only; does not affect any proof here).
- **N4 — Optional additional test cases in [verify.py](verify.py):** Adding a two-forbidden-literal clause (e.g., $\Diamond_0 p \vee \Diamond_0 q$) to `e2e_tests` in `suite3_translation` (L578–L588) and asserting in `suite2_source_bugs` Bug 1 (L458–L472) that setting `pv1 = 1 << 3` falsifies `phi_b1_box` at world 2 would slightly tighten executable coverage (both independently verified during this audit).
