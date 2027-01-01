# Blind Pro Adversarial Audit — `berger-tratt-lmcs2015-qalpha-axiom`

- **Auditor:** `audit-5` (strictly blind Pass 1 + Pass 2; read only [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), the compiled LMCS VoR PDF `lmcs929.pdf`, and `arXiv:1411.4256v2` TeX sources).
- **Verdict:** **`PASS`** (Pass 2: `0` blockers, `1` tiny informational nit; all 3 Pass-1 blockers and 3 Pass-1 nits verified cleanly resolved with zero regressions).

---

## 1. Primary-Source Alignment & Prior-Art Check

Checked directly against the compiled LMCS VoR PDF (`https://lmcs.episciences.org/929/pdf`, `50` pp., `483,061` bytes, SHA-256 `13f72e96bf5f6092d97525634a1e22da35a7fcfef1a843c61d8bce0451f88a01`) and `arXiv:1411.4256v2` (fetched via `tools/arxiv_fetch.py`: `macros.tex`, `figure_logic_axioms.tex`, `figure_logic_PCFaxioms.tex`, `figure_logic_typing.tex`, `figure_language_typing.tex`, `figure_logic_rules.tex`, `figure_completeness_rules.tex`, and `main.tex`):

- **Metadata & license:** Title (*Program Logics for Homogeneous Generative Run-Time Meta-Programming*), authors (*Martin Berger and Laurence Tratt*), venue (*LMCS* **11**(1:5), pp. 1–50, published Mar. 6, 2015), DOI (`10.2168/LMCS-11(1:5)2015`), VoR PDF size/SHA-256, and `CC BY-ND 2.0` license (VoR PDF p. 1 `CC Creative Commons`, p. 50 `Creative Commons Attribution-NoDerivs License`, `http://creativecommons.org/licenses/by-nd/2.0/`) match [TARGET.md](TARGET.md).
- **Audit of all $(q_\alpha)$ occurrences in `arXiv:1411.4256v2`:** Confirmed exactly 4 occurrences across all `.tex` files (`figure_logic_axioms.tex:L49`, `main.tex:L1073`, `main.tex:L2426`, `main.tex:L2437`), and confirmed on VoR PDF p. 32 (proof of Proposition 5.5, case `App^t`, lines 6–8) that lines 7 and 8 operate on function-application evaluation $m \bullet n = u\{\cdots\}$ — so `(q4)` and `(q_\alpha)` in `App^t` are indeed mis-citations for `(e4)` and `(e_\alpha)` (Figure 7, VoR p. 47).
- **Prior-art check:** Literature searches (2015–2026) on Berger–Tratt (2015) and follow-up work (including Berger–Tratt–Urban, *ECOOP 2017*) found no published proof of derivability or independence for $(q_\alpha)$.

---

## 2. Blockers (Must Fix Before `PASS`)

### Blocker 1 — Mis-Expanded Paper Macros & Wrong Type Notation Presented as Verbatim Axioms and Derivation ([TARGET.md](TARGET.md) `L20`; [PROOF.md](PROOF.md) `L10–12, L27, L30, L37–39, L50–60, L85, L102, L118–124`)
Checking `macros.tex` (`L35–37, L125`) directly against the compiled LMCS VoR PDF (`lmcs929.pdf`, pp. 13, 32, 47) shows that four core syntactic constructs of Berger–Tratt were mis-expanded throughout [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md):

| TeX macro / source | Actual compiled VoR PDF rendering | Erroneous rendering in [TARGET.md](TARGET.md) / [PROOF.md](PROOF.md) |
|---|---|---|
| `\QQEVAL{x}{m}{A}` (`macros.tex:L36`, Fig. 3 p. 13) | $x = \langle m \rangle\{A\}$ | $\langle x \rangle_m \{A\}$ (collides with quasi-quote $\langle M \rangle$ and swaps which variable is enclosed) |
| `\ONEEVAL{x}{y}{z}{A}` (`macros.tex:L37`, Fig. 7 p. 47, `App^t` p. 32) | $x \bullet y = z\{A\}$ | $x \bullet y :_z A$ |
| `\ASSERT{A}{M}{m}{B}` (`macros.tex:L125`, `App^t` p. 32) | $\{A\}\; M :_m \{B\}$ | $[A]\; M :_m [B]$ (lines 6–8 in [PROOF.md](PROOF.md) `L37–39`) |
| Quasi-quote type `\QQ{\alpha}` (`figure_logic_typing.tex:L63`, Fig. 3 p. 13) | $\langle \alpha \rangle$ | $\square\alpha$ ([PROOF.md](PROOF.md) `L85, L102`; in Berger–Tratt, $\square\alpha$ is only the modal-quantifier superscript $\forall x^{\square\alpha}$, `macros.tex:L22`, `main.tex:L2088`) |

- **Minimal fix:** Replace $\langle x \rangle_m \{A\}$ by $x = \langle m \rangle\{A\}$, $x \bullet y :_z A$ by $x \bullet y = z\{A\}$, $[A]\; N :_n [B]$ by $\{A\}\; N :_n \{B\}$, and $x : \square\alpha$ by $x : \langle \alpha \rangle$ across [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) (and align $\supset$ / $\mathsf{T}$ / $\mathsf{fv}$ where quoting Figures 3, 7, and `App^t` verbatim).

### Blocker 2 — Contradiction Between Lemma 1's Stated Axiom Set, Proof Step 7, and Verifier ([PROOF.md](PROOF.md) `L68, L81`; [verify.py](verify.py) `L424–435`)
- **Defect:** [PROOF.md](PROOF.md) (`L68`) states that Lemma 1 follows *"From $(q1)$, $(q2)$, $(q3)$, $(q5)$, and De Morgan duality **alone**."* Yet Step 7 (`L81`) applies $(q2)$ with $A := \neg \forall a^\alpha.\,\neg \varphi$ and invokes **$(q6^{\mathrm{sound}})$** for double-negation introduction, and [verify.py](verify.py) (`L424–435`, `derive_lemma1_q5_exists`) calls `K.weaken_modal` (`ax6_sound`) twice!
- **Minimal fix:** In Berger–Tratt's formal grammar (`main.tex:L610–635`, VoR p. 8), $\exists a^\alpha.\,\varphi$ is **definitionally** $\neg \forall a^\alpha.\,\neg \varphi$ (not a primitive connective). Simply apply $(q2)$ directly to Assumption (1), $x = \langle m \rangle\{\neg \forall a^\alpha.\,\neg \varphi\}$, with $A := \forall a^\alpha.\,\neg \varphi$: this immediately yields $\neg(x = \langle m \rangle\{\forall a^\alpha.\,\neg \varphi\})$, directly contradicting Step 6 ($x = \langle m \rangle\{\forall a^\alpha.\,\neg \varphi\}$) with **zero** use of double negation or $(q6^{\mathrm{sound}})$! Update Step 7 of [PROOF.md](PROOF.md) (`L81`) accordingly, and align [verify.py](verify.py) (`derive_lemma1_q5_exists`, either by expanding definitional `EXISTS` to `NOT FORALL NOT` in `Kernel` so Lemma 1 uses zero `ax6_sound` calls, or by explicitly noting the primitive-$\exists$ encoding in [PROOF.md](PROOF.md)).

### Blocker 3 — Missing Modal/Non-Modal Typing Justification for $(q6^{\mathrm{sound}})$ and Unneeded Extra Axiom $(\mathrm{term}_e)$ ([PROOF.md](PROOF.md) `L11, L54, L118–123, L128`)
- **Defect (a) — $(q6^{\mathrm{sound}})$ typing & semantics (`L11`):** In Berger–Tratt (`figure_logic_typing.tex:L50–70`; `main.tex:L767–771`, VoR p. 10), the anchor $m$ of $x = \langle m \rangle\{A\}$ is **modal** ($\Gamma; \Delta, m : \alpha \vdash A$), whereas normal universal quantification $\forall m^\alpha.\,(A \supset B)$ binds only a **non-modal** variable ($\Gamma, m : \alpha; \Delta \vdash A \supset B$, ranging over closed *values* $V$). [PROOF.md](PROOF.md) (`L11`, `L128`) claims full typing verification without addressing this two-context bridge. Why $(q6^{\mathrm{sound}})$ is nonetheless well-typed and semantically sound in Berger–Tratt's system relies specifically on two facts from the paper: (i) every formula typing rule in `figure_logic_typing.tex` (and `main.tex:L2096–2100`) checks free variables only against $\Gamma \cup \Delta$, so $\Gamma; \Delta, m : \alpha \vdash A, B$ implies $\Gamma, m : \alpha; \Delta \vdash A \supset B$; and (ii) by **Proposition 3.3(1)** (VoR p. 16, `main.tex:L1375`), because $x = \langle m \rangle\{A\}$ evaluates $M \Downarrow V$ to a closed *value* $V$, $(\xi, \sigma \cdot m : V) \models A \iff (\xi \cdot m : V, \sigma) \models A$, matching non-modal $\forall m^\alpha$.
- **Defect (b) — Redundant $(\mathrm{term}_e)$ claim (`L118–123`):** [PROOF.md](PROOF.md) (`L119–123`) treats $(\mathrm{term}_e): x \bullet y = u\{A\} \equiv x \bullet y = u\{A \wedge u\Downarrow\}$ as a semantically valid property omitted from `figure_logic_PCFaxioms.tex` that must be supplied to derive $(e_\alpha)$. In fact, by `figure_logic_typing.tex:L10–19` and `main.tex:L767–768` (VoR p. 10), the anchor $u$ of $x \bullet y = u\{A\}$ is **non-modal**, so $u\Downarrow$ is **already an axiom** via `(term)` (`figure_logic_axioms.tex:L30–34`, VoR p. 13)! Thus $\forall u.\,(A \supset A \wedge u\Downarrow)$ follows from `(term)` + FOL, making $(\mathrm{term}_e)$ immediately derivable from `(term)` + $(e6^{\mathrm{sound}})$ rather than an unstated axiom.
- **Minimal fix:** Add the two-context typing and Proposition 3.3(1) soundness justification for $(q6^{\mathrm{sound}})$ in [PROOF.md](PROOF.md) (`L11`), and revise Section 4 (`L118–123`) to note that $(\mathrm{term}_e)$ is already derivable from `(term)` + $(e6^{\mathrm{sound}})$ because the anchor of $x \bullet y = u\{A\}$ is non-modal (while $(e6^{\mathrm{sound}})$ itself strengthens Figure 7's restricted $(e6)$).

---

## 3. Mathematical Audit of Core Derivation (Passed)

Once expressed in Berger–Tratt's true syntax and two-context typing (Blockers 1–3), every logical step of Theorem 1 ([PROOF.md](PROOF.md) `L83–115`) was verified from first principles and is **completely sound**:

- **Scope disclosure (`L7–15`):** Accurately distinguishes literal printed $(q6)$ (unsound when $m \in \mathrm{fv}(A, B)$, verified by countermodel $x = \langle 5 \rangle$, $A \equiv (m = 5)$, $B \equiv (m = 6)$, $\sigma(m) = 0$), sound pointwise-weakening $(q6^{\mathrm{sound}})$, and restricted $(q6^{\mathrm{res}})$ ($m \notin \mathrm{fv}(A, B)$), honestly stating that independence from $(q6^{\mathrm{res}})$ remains open.
- **Direction ($\Leftarrow$) (`L90–94`):** Valid in both cases $n = m$ and $n \neq m$ since $n \notin \mathrm{fv}(x = \langle m \rangle\{A\})$.
- **Direction ($\Rightarrow$), Case 1 ($n = m$) (`L96–101`):** Valid ($m = n \neq x$ implies $m \notin \mathrm{fv}(x = \langle m \rangle\{A \wedge m = m\})$, enabling $(q4)$).
- **Direction ($\Rightarrow$), Case 2 ($n \neq m$, so $n \notin \mathrm{fv}(A)$) (`L102–115`):** Verified freshness of non-modal witness $a^\alpha \notin \{x, m, n\} \cup \mathrm{fv}(A)$, $(\mathrm{term}_q)$, $(q1)$, Lemma 1 ($a \neq x, m$ non-modal), bound-anchor $\alpha$-renaming ($n \notin \{x, a\}$), $(q4)$ on outer $n$ ($n \notin \mathrm{fv}(x = \langle m \rangle\{A \wedge m = a\})$) and inner $m$ ($m \notin \mathrm{fv}(n = a)$), equality symmetry/transitivity, $(q6^{\mathrm{sound}})$, and $\exists$-elimination discharging $a$.
- **Instantiation for `App^t` line 8 (`L123`):** Substituting $x := m, y := n, z := u, a := z, A := B_1 \wedge B_2$ into $(e_\alpha)$ and swapping bound anchors $u \leftrightarrow z$ (valid since $u, z \notin \{m, n\} \cup \mathrm{fv}(B_1 \wedge B_2)$) turns $z = u$ into $u = z$ and reproduces VoR p. 32 line 8 identically.

---

## 4. Verification Script & Hygiene Audit

- **Execution:** Ran `.venv/bin/python -u -B -W error targets/berger-tratt-lmcs2015-qalpha-axiom/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`. Both exited `RC=0` with zero warnings and byte-identical output:
  - `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=7707`
  - `SUITE1_KERNEL_DERIVATIONS=PASS q_cases=5 e_alpha=OK steps=554`
  - `SUITE2_NEGATIVE_CONTROLS=PASS controls=7`
  - `SUITE3_FINITE_MODELS=PASS checks=1701 codes=7`
  - `ALL_CHECKS_PASSED`
- **Integrity & hygiene:** SHA-256 `5ca955a21946dea4a760518c71040fea31e350e0d035479a96e208f215e00f3e` and AST node count `7707` match [TARGET.md](TARGET.md) (`L41`) and [PROOF.md](PROOF.md) (`L5, L129`). Independent AST inspection confirmed zero `float`/`complex`/`/`/`**`/`pow`/`input`/`eval`/`exec`/`compile`/`__import__`/`sys.argv`, `signal.alarm(30)` active, no `__pycache__`, and zero internal pipeline/path leaks or unbalanced `$`/`$$` lines in [PROOF.md](PROOF.md) and [TARGET.md](TARGET.md). Capture-avoiding substitution (`verify.py:L143–175`) and kernel inference rules are non-tautological and sound (modulo Blocker 2 on `derive_lemma1_q5_exists` and Nit 3 below).

---

## 5. Minor Non-Blocking Nits (Recommended to Fix During Revision)

1. **Systematic `-4` line-number shift in `main.tex` citations + raw TeX in blockquote ([TARGET.md](TARGET.md) `L3, L22, L24`; [PROOF.md](PROOF.md) `L3, L6, L11, L22, L24, L34, L36, L41, L47, L50–51, L122–123`):** All cited `main.tex` line numbers are shifted by `-4` relative to `arXiv:1411.4256v2` (actual `1411.4256v2` lines & VoR pages: open problem `main.tex:2425–2428` [VoR p. 32], `App^t` lines 6–8 `main.tex:2435–2437` [VoR p. 32], `(q6)` prose `main.tex:1067–1069` [VoR p. 13], `(q_\alpha)` prose `main.tex:1073–1076` [VoR p. 13], `(term)` `main.tex:1415` and `(term_q)` `main.tex:1417–1428` [VoR p. 17], De Morgan `main.tex:633–635` [VoR p. 8], convergence `main.tex:676–678` [VoR p. 9], application predicate prose `main.tex:647–651` / formal semantics `main.tex:901–903` [VoR p. 11]). Also render `\item[\rm\RULENAME{App$^t$}]` in the verbatim blockquote as compiled `App^t:`.
2. **Parenthetical on `(e6)` collapsing to `(e4)` ([PROOF.md](PROOF.md) `L12`):** Strictly speaking, deriving restricted $(e6)$ ($z \notin \mathrm{fv}(A, B)$) uses both $(e1)$ and $(e4)$: $x \bullet y = z\{A\} \xrightarrow{(e1)} x \bullet y = z\{A \wedge A\} \xrightarrow{(e4)} A \xrightarrow{A \supset B} B \xrightarrow{(e4)} x \bullet y = z\{B \wedge A\} \xrightarrow{(e1)} x \bullet y = z\{B\}$. Say *"collapses to a consequence of $(e1)$ and $(e4)$"*.
3. **Minor [verify.py](verify.py) polish (`L28–65, L286`):** Add `ast.Pow`, `"pow"`, `"input"`, and `sys.argv` checks to `ast_self_audit()` (none are currently used), and remove the vacuous `or alpha_eq(concl, concl)` on `L286` of `Kernel.ex_elim`.

---

## Pass-2 Re-Audit

- **Verdict:** **`PASS`** (`blockers=0`, `nits=1` informational).
- **Resolution of Pass-1 Blockers:**
  1. **Blocker 1 (Macro & type fidelity) — RESOLVED:** Verified [TARGET.md](TARGET.md) (`L20, L24`) and [PROOF.md](PROOF.md) (`L10–14, L24–41, L52–62, L87, L104, L120–125`) directly against `macros.tex` and compiled VoR PDF `lmcs929.pdf` (pp. 13, 32, 47): code evaluation is $x = \langle m \rangle\{A\}$, application evaluation is $x \bullet y = z\{A\}$, Hoare judgements on `App^t` lines 6–8 are $\{A_2 \land B_1 \land C\}\; N :_n \{\cdots\}$, quasi-quote type is $\langle\alpha\rangle$, and `\supset`/`\mathsf{T}`/`\mathsf{fv}` match the VoR PDF verbatim (with `App^t:` rendered cleanly without raw `\item[\rm\RULENAME{...}]`).
  2. **Blocker 2 (Lemma 1 axiom set & zero `ax6_sound`) — RESOLVED:** [PROOF.md](PROOF.md) (`L70–83`) and [verify.py](verify.py) (`L111–113, L480–530`) now use definitional $\exists a^\alpha.\,\varphi := \neg \forall a^\alpha.\,\neg \varphi$ (`main.tex:633–635`, VoR p. 8) and apply $(q2)$ directly to Assumption (1) with $A := \forall a^\alpha.\,\neg \varphi$, contradicting Step 6 with **zero** double-negation introduction and **zero** calls to $(q6^{\mathrm{sound}})$ (`assert K.ax6_sound_calls == ax6_before` enforced in `derive_lemma1_q5_exists`, `L529`).
  3. **Blocker 3 (Two-context typing + Prop. 3.3(1) bridge & derivability of $(\mathrm{term}_e)$) — RESOLVED:** [PROOF.md](PROOF.md) (`L11–13`) explicitly proves well-typedness of $(q6^{\mathrm{sound}})$ (`figure_logic_typing.tex:50–70`, `main.tex:767–771, 2096–2100`) and semantic soundness via Proposition 3.3(1) (VoR p. 16). Section 4 (`L120–125`) correctly notes that the anchor $u$ of $x \bullet y = u\{A\}$ is non-modal (`figure_logic_typing.tex:10–19`), so $(\mathrm{term}_e)$ follows directly from `(term)` (`figure_logic_axioms.tex:30–34`) + $(e6^{\mathrm{sound}})$ without any unstated termination axiom.
- **Resolution of Pass-1 Nits:**
  1. **Nit 1 (`main.tex` line citations + blockquote) — RESOLVED:** All cited `main.tex` line ranges (`2425–2428`, `2435–2437`, `1067–1069`, `1073–1076`, `1415`, `1417–1428`, `632–684`, `633–635`, `676–678`, `647–651`, `901–903`, `2437`) match `arXiv:1411.4256v2` alongside VoR page numbers.
  2. **Nit 2 (`(e6)` collapse) — RESOLVED:** [PROOF.md](PROOF.md) (`L14`) now shows the exact 4-step derivation of restricted $(e6)$ from $(e1)$ and $(e4)$.
  3. **Nit 3 ([verify.py](verify.py) audit & `ex_elim`) — RESOLVED:** `ast_self_audit()` (`L28–69`) now enforces zero `pow`, `input`, `ast.Pow`, and `argv`, and `Kernel.ex_elim` (`L293–305`) removed the dead tautology and checks `len(rem) < len(t_body[0])` cleanly.
- **Pass-2 Independent Verification & Hygiene:**
  - Ran `.venv/bin/python -u -B -W error targets/berger-tratt-lmcs2015-qalpha-axiom/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`: `RC=0`, `DET=True` (byte-identical output), zero warnings:
    - `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=7644`
    - `SUITE1_KERNEL_DERIVATIONS=PASS q_cases=5 e_alpha=OK steps=484`
    - `SUITE2_NEGATIVE_CONTROLS=PASS controls=7`
    - `SUITE3_FINITE_MODELS=PASS checks=1701 codes=7`
    - `ALL_CHECKS_PASSED`
  - SHA-256 `bd5d25b17bf086b3b97dc6415174b3fdd506b6d5f17f7f162aa18eba56646e7e` (`sha8=bd5d25b1`), `880` lines, `7644` AST nodes — matches [TARGET.md](TARGET.md) (`L41`) and [PROOF.md](PROOF.md) (`L5, L131`). Zero `__pycache__`, zero forbidden ops/calls/CLI flags, zero unbalanced `$`/`$$` lines, zero internal pipeline/home-path leaks in [PROOF.md](PROOF.md) and [TARGET.md](TARGET.md).
- **Remaining Informational Nit (Non-Blocking):**
  - [PROOF.md](PROOF.md) (`L13`) cites `Proposition 3.3(1) (VoR p. 16, main.tex:1375)`; VoR p. 16 and Proposition 3.3(1) are exact, while the exact TeX lines of item (1) in `arXiv:1411.4256v2` `main.tex` are `L1340–1347` (line `1375` falls in item (3) of the same proposition; also [verify.py](verify.py) internal comments at `L10, L695, L731, L740` retain informal `<x>_m{...}` shorthand). Zero impact on mathematical soundness or primary-source fidelity.
