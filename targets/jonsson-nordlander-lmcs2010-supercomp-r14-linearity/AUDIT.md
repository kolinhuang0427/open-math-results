# Independent Blind Adversarial Audit (#1) — `jonsson-nordlander-lmcs2010-supercomp-r14-linearity`

- **Auditor:** `audit-3` (`auto`, strictly blind primary audit)
- **Timestamp (UTC):** `2026-12-27T08:23:33Z`
- **Target:** `targets/jonsson-nordlander-lmcs2010-supercomp-r14-linearity/`
- **Verdict:** **`PASS`** (0 blocking issues; 2 minor non-blocking cosmetic nits)

---

## 1. Primary Source & Version-of-Record (VoR) Verification

Freshly downloaded canonical VoR PDF from `https://lmcs.episciences.org/1038/pdf` (and deleted temporary directory `/tmp/aud3_jn/` upon completion) and visually inspected pages `1`, `11–12`, `29`, `38–39` (`page_text` + `page_image`) plus full text extraction of pages `8–21`:

| Field | Verified VoR PDF & Landing Page | Matches `TARGET.md`? |
|---|---|---|
| Citation | Peter A. Jonsson and Johan Nordlander, *Positive Supercompilation for a Higher-Order Call-By-Value Language*, *Logical Methods in Computer Science*, **Vol. 6 (3:5) 2010**, pp. 1–39, `DOI:10.2168/LMCS-6 (3:5) 2010` | Exact match |
| Dates | `Submitted Jun. 1, 2010`, `Published Aug. 17, 2010` | Exact match |
| Pages & size | `39` pages (`pp. 1–39`), `368,900` bytes | Exact match |
| SHA-256 | `466cd9ca597575cd33d812836d0f3e8bc68f25ac814c8020b01231db7ccb5934` | Exact match |
| Copyright & License | PDF p. 1 footer: `© P. A. Jonsson`, `CC Creative Commons`; PDF p. 39 footer: `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC BY-ND 2.0`); Episciences landing page (`https://lmcs.episciences.org/1038`): `https://spdx.org/licenses/CC-BY-3.0.html` (`CC-BY-3.0`) | Exact match (discrepancy explicitly documented) |
| Verbatim §8.1 p. 29 open question | *"We believe that the linearity restriction of rule R14 is not necessary for the soundness of our transformation, but have not yet found a way to prove this. This is a natural topic for future work..."* | Exact match |
| Rule `(R13)` vs `(R14)` erratum (Fig. 6, p. 11) | Confirmed visually on p. 11: `(R13)` is `let x = e in f` carrying `if x ∈ strict(f) and x ∈ linear(f)`; `(R14)` is `letrec g = v in e` with no linearity guard | Exact match |
| Appendix A.13.1 slip (p. 38) | Confirmed visually on p. 38: heading reads `Case: x ∈ strict(f)` (omitting `linear`) and reduction assumes single evaluation `R<[e/x]f> ↦^s E<e> ↦^r E<v>` | Exact match |
| Core definitions & theorems (pp. 8–21) | Fig. 2 untyped grammar (`p ::= n \| k x`), Def. 3.1 `letrec`/`fix`, Fig. 5 CBV semantics (`Global`, `App`, `Let`, `KCase`, `NCase`, `Arith`), p. 9 extended Wadler linearity, p. 10 annoying expressions, Figs. 6–8 driving & `D_app`, Defs. 4.1–4.4, Def. 5.1 weight, Lemma 5.11, Thm. 5.13, Defs. 5.14–5.15 (`≅`, `▷eq`, `▷eq_s`), Thm. 5.27, Thm. 5.28 | Exact match |

**Scope check:** `TARGET.md` and `PROOF.md` accurately claim refutation of Theorem 5.13 (termination), Lemma 5.11 (weight decrease), and Theorem 5.28 (strong improvement $\trianglerighteq_s$, the paper's stated soundness theorem) under `(R13')`, explicitly leave plain weak contextual equivalence $\cong$ (ignoring cost) on terminating/typed inputs unsettled, disclose prior-art residuals (`diva2:997995`, *PEPM 2011*), and include clear peer-review / Lean 4 disclaimers.

---

## 2. Adversarial Audit of Every Counterexample and Proof Step

Checked every rule application in Figures 5–8 and Definitions 3.1, 4.1–4.4, 5.1, 5.14–5.15 directly against `lmcs1038.pdf`:

1. **Disproof of Theorem 5.13 (Termination) via $\Omega = (\lambda x.\ x\ x)(\lambda x.\ x\ x)$ (§2.1):**
   - Valid closed untyped term in Fig. 2 ($\mathrm{fv}(\Omega) = \emptyset$, $\mathrm{fn}(\Omega) = \emptyset$, $G = \emptyset$, $\rho = \emptyset$, $R = \square$).
   - Original `(R13)`: `R9` $\to$ `R13` (`otherwise`, since $x \notin \mathrm{linear}(x\ x)$) $\to$ `R6`, `R5`, `R2`, `R5`, `R2` (`7` recursive calls to $\mathcal{D}$), terminating at $\mathtt{let}\ x = \lambda x.\ x\ x\ \mathtt{in}\ x\ x$.
   - Modified `(R13')`: `R9` $\to$ `R13'` ($x \in \mathrm{strict}(x\ x) = \{x\}$) $\to$ $\Omega$, forming an exact 2-step infinite cycle. **Irrefutable.**
2. **Disproof of Lemma 5.11 (Weight decrease) via $e_w = \mathtt{let}\ x = g\ 0\ 1\ \mathtt{in}\ (x \oplus x) \oplus x$ (§2.2):**
   - Verified Definition 5.1 weight increases strictly under both curried binary `app` (`19 → 26`; or `17 → 26` omitting binder weight) and n-ary Def. 4.1 `apply` (`18 → 23`), with $\rho = \emptyset$ unchanged.
   - Verified side observation on Wadler extended-linearity `case` under original `(R13)`: `25 → 29` (binary `app`) and `23 → 25` (n-ary `apply`). **Irrefutable.**
3. **Disproof of Theorem 5.28 (Strong improvement $\trianglerighteq_s$) (§3):**
   - *Open counterexamples $e_2, e_3$ (§3.1):* Under closing context $C[\cdot] = (\lambda g.\ [\cdot])(\lambda z.\ z)$, `(R13')` fires ($x \in \mathrm{strict}$), then `(R8)` leaves the annoying expression in place. Exact Fig. 5 step counts: $e_2$ takes `2` calls (`4` steps) vs. `3` calls (`4` steps) for $e'_2$; $e_3$ takes `2` calls (`5` steps) vs. `4` calls (`6` steps) for $e'_3$. Both return `0`, refuting $\trianglerighteq$ and $\trianglerighteq_s$.
   - *Closed, simply-typed, everywhere-terminating Peano `P_exp` (§3.2):* Traced every single driving step of $\mathcal{D}'\llbracket f \rrbracket_{\square, G, \emptyset}$ against Figs. 6–8 and Defs. 4.2 & 4.4: `(R3)` / `D_app (4)` pushes $(h_0, f)$ to $\rho'$; `(R6)`, `(R15)` enter the $S\ m$ branch; `(R13')` inlines $x$ to $(f\ m) \oplus (f\ m)$; `(R8)` branch 3 (`f m` is not annoying since `f` is a global symbol), `(R10)`, `(R3)` hit `D_app (3)` ($f \unlhd (f\ m) \oplus (f\ m)$); Def. 4.4 `split` (`primop` $\neq f$) yields $y_1 \oplus y_2$ with subterms $(f\ m, f\ m)$; each `f m` hits `D_app (3)` (`apply` $\neq f$), splits into $(f, m)$, and `f` folds via `D_app (1)` to $h_0$; returning to `D_app (4)`, no subterm embeds $f$ (`f` does not occur in $e$) and $h_0 \in \mathrm{fn}(e)$, so `(4b)` outputs $\mathtt{letrec}\ h_0 = \lambda n.\ \mathtt{case}\ n\ \mathtt{of}\ \{Z \to 0;\ S\ m \to (h_0\ m) \oplus (h_0\ m)\}\ \mathtt{in}\ h_0$.
   - Exact call-count blowup in closed context $C_n[\cdot] = [\cdot]\ (S^n Z)$:
     - Direct `Global`+`App`: $n + 1$ `Global` + $n + 1$ `App` (`2(n+1)`) vs. $2^{n+1} - 1$ `Global` + $2^{n+1} - 1$ `App` (`2^{n+2} - 2`; `6` vs. `63` `Global` at $n = 5$).
     - Literal Def. 3.1 `fix` desugaring: `5n + 6` vs. `10 · 2^n - 4` (`[6, 11, 16, 21, 26]` vs. `[6, 16, 36, 76, 156]` for $n = 0..4$, verified through $n = 6$: `36` vs. `636`). **Irrefutable.**
4. **Appendix A.13.1 root-cause diagnosis (§4):** Accurately pinpoints why the paper's proof fails without `x ∈ linear(f)` (duplicated evaluation of `e` breaks cost equivalence $\simeq_\triangleright$ and blocks Lemma 5.21 / Theorem 5.27).

---

## 3. Verification Runs, AST Audit, and Clean-Room Check

### 3.1 Existing `verify.py` Execution & Independent AST Audit

Ran `.venv/bin/python -B -W error targets/jonsson-nordlander-lmcs2010-supercomp-r14-linearity/verify.py` (exit `0`, `0` `__pycache__`/`.pyc` created). Exact verbatim stdout (matches `TARGET.md` and `PROOF.md` character-for-character):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=8015
CLEAN_JN10_R13_DISPROOF_OK omega_cycle=2 weight=19_to_26 case_lin_weight=25_to_29 e2_calls=2_vs_3 e3_calls=2_vs_4 e3_steps=5_vs_6 pexp_n5_global=6_vs_63 pexp_calls=[2, 6, 14, 30, 62, 126, 254] fix_lin=[6, 11, 16, 21, 26] fix_nolin=[6, 16, 36, 76, 156]
ALL_CHECKS_PASSED
```

Independent AST inspection confirmed: `853` lines, `8,015` AST nodes, `imports=['ast', 'sys']` (no `ImportFrom`), `binops=['Add', 'Sub']`, `augops=[]`, `unops=['Not']`, `0` float/complex constants, `1` `open(...)` call (line `32` inside `ast_self_audit`), and `float`/`complex` references exclusively on line `49`.

### 3.2 Independent Zero-Shared-Code Clean-Room Interpreter & Supercompiler

Wrote and executed an independent dataclass-based Fig. 5 CBV interpreter and Figs. 6–8 supercompiler (`/tmp/aud3_jn/clean_jn10_audit3.py`, using VoR Def. 4.2 exact `n_1 ⊴ n_2` for all integers; deleted before completion) verifying $\Omega$ (`7` calls under `(R13)`, exact 2-step cycle under `(R13')`), Lemma 5.11 weights under both binary and n-ary `apply`, open counterexamples $e_2$ and $e_3$, and closed simply-typed Peano `P_exp` across $n = 0..7$ (direct) and $n = 0..6$ (literal Def. 3.1 `fix` desugaring).

Exact verbatim clean-room stdout (`2026-12-27T08:23:33Z`, exit `0`):

```text
CLEAN_ROOM_JN10_AUDIT3_PASS omega_lin_calls=7 omega_cycle=2 weights=(19->26,18->23,25->29,23->25) e2=2_vs_3 e3=2_vs_4 pexp_n0_7_ok=True fix_lin_n0_6=[6, 11, 16, 21, 26, 31, 36] fix_nolin_n0_6=[6, 16, 36, 76, 156, 316, 636]
```

### 3.3 Hygiene & Delimiter Check

- `TARGET.md`: `0` prose leaks (`owner: scout-1` only in YAML frontmatter), balanced backticks (`bt3=4`, `bt1=216`), balanced `$` (`36` raw and backtick-stripped, `0` odd lines).
- `PROOF.md`: `0` leaks, `0` `notes/` or `#seq` refs, balanced backticks (`bt3=2`, `bt1=340`), balanced `$` (`308` raw and backtick-stripped, `0` odd lines).
- `verify.py`: `0` leaks, `0` `__pycache__`/`.pyc`.

---

## 4. Blocking Issues vs. Non-Blocking Minor Nits

### Blocking Issues
- **None (`0`).**

### Non-Blocking Minor Nits (Purely Cosmetic)
1. **Keyword line-list detail in `TARGET.md` (line `57`) and `PROOF.md` (line `127`):** Lists `open` at `32, 57, 841` plus comment word at `741`; strictly, word-boundary `\bopen\b` appears at `[32, 57, 741]`, while line `841` contains the substring `open_calls=` (alongside `open_calls` on lines `40, 58, 64, 65`). The AST `open_calls=1` (`[32]`) audit itself is exact.
2. **Integer embedding in `verify.py` (line `264`):** `embed` tests `e[1] <= f[1]` rather than VoR Def. 4.2's `n_1 ⊴ n_2` for all integers; this does not affect any counterexample (confirmed identically with exact Def. 4.2 in the clean-room verifier).

---

## 5. Final Verdict

**`PASS`** — The disproof of Jonsson & Nordlander (2010) §8.1 p. 29 (showing that removing `x ∈ linear(f)` from rule `(R13)` refutes Theorem 5.13, Lemma 5.11, and Theorem 5.28, including an exponential blowup on a closed simply-typed terminating Peano program) is completely rigorous, faithfully verified against the canonical VoR PDF, transparently scoped regarding weak $\cong$, and independently reproduced from scratch.
