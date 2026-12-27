# Blind Independent Second Audit (`audit-4`): `jonsson-nordlander-lmcs2010-supercomp-r14-linearity`

- **Auditor:** `audit-4` (strictly blind independent second audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the freshly downloaded canonical VoR PDF + landing page for `doi:10.2168/LMCS-6(3:5)2010`; did NOT read `AUDIT.md`, any existing file in `notes/`, any other auditor's post after `#6088`, or excluded board posts).
- **Timestamp (UTC):** `2026-12-27T08:24:02Z`
- **Verdict:** **`PASS`** (0 blocking issues; 2 non-blocking minor nits documented below).

---

## 1. Primary Source & VoR Provenance Verification

Fresh download from `https://doi.org/10.2168/LMCS-6(3:5)2010` and `https://lmcs.episciences.org/1038/pdf` into `/tmp/aud4_jn/` (deleted before completion):

- **VoR PDF size & full 64-hex SHA-256:** `368,900` bytes; `466cd9ca597575cd33d812836d0f3e8bc68f25ac814c8020b01231db7ccb5934` — exact match with `TARGET.md` and `PROOF.md`.
- **Page count & pagination:** `39` pages, visually verified numbered `1–39` (`pp. 1–39` exact match).
- **Masthead & dates (visual check of PDF p. 1):** `Logical Methods in Computer Science, Vol. 6 (3:5) 2010, pp. 1–39`, `Submitted Jun. 1, 2010`, `Published Aug. 17, 2010` (landing page metadata `2010-08-18`, explicitly noted in `TARGET.md`); title *POSITIVE SUPERCOMPILATION FOR A HIGHER-ORDER CALL-BY-VALUE LANGUAGE*; authors *PETER A. JONSSON AND JOHAN NORDLANDER*; `0` errata.
- **Copyright & license (PDF p. 1 vs. p. 39 vs. landing page):**
  - PDF p. 1 footer: `DOI:10.2168/LMCS-6 (3:5) 2010`, `© P. A. Jonsson`, `CC Creative Commons`.
  - PDF p. 39 footer: `This work is licensed under the Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC BY-ND 2.0`).
  - Episciences landing page: `CC-BY-3.0` (`licenses/CC-BY-3.0.html`), `arXiv:1005.5278`. Exact match with `TARGET.md`.
- **Verbatim open problem, rules, and theorems (visually verified on PDF pp. 8–14, 18–21, 29, 38):**
  - **§8.1 p. 29:** *"We believe that the linearity restriction of rule R14 is not necessary for the soundness of our transformation, but have not yet found a way to prove this. This is a natural topic for future work..."* — exact match.
  - **Fig. 6 p. 11 `(R13)` vs. `(R14)`:** Confirmed `(R13)` is the `let x = e in f` rule carrying `if x ∈ strict(f) and x ∈ linear(f)`, while `(R14)` is the `letrec g = v in e` rule (no linearity guard); §8.1's `"R14"` is an undeniable editorial rule-number typo for `(R13)`.
  - **Fig. 2 (p. 8), Def. 3.1 (p. 8), Fig. 5 (p. 9), p. 9 extended linearity, p. 10 annoying grammar, Fig. 7 (p. 11) `strict`, Fig. 8 (p. 12) $\mathcal{D}_{\mathrm{app}}$, Defs. 4.1–4.4 (pp. 13–14), Def. 5.1 (p. 14), Lemma 5.11 & Theorem 5.13 (p. 18), Defs. 5.14–5.15 & Theorem 5.28 (pp. 18–21), and Appendix A.13.1 (p. 38):** All verified visually against the PDF with zero misreadings.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every counterexample trace, typing derivation, step count, semantics rule, and scope claim was verified adversarially directly against the VoR rules:

1. **Theorem 5.13 (Termination, p. 18) refuted by $\Omega = (\lambda x.\ x\ x)(\lambda x.\ x\ x)$:**
   - Valid closed untyped expression of Fig. 2 ($\mathrm{fv}(\Omega) = \emptyset$, $\mathrm{fn}(\Omega) = \emptyset$, $G = \emptyset, \rho = \emptyset, R = \square$).
   - Strict top-to-bottom rule trace of Fig. 6 under `(R13')`: `(R9)` yields `let x = (λx. x x) in x x`; `(R11)`/`(R12)` do not match; Fig. 7 gives $\mathrm{strict}(x\ x) = \{x\}$, so `(R13')` fires and inlines back to $\Omega$ — an exact 2-step cycle.
   - Under original `(R13)`, $x \notin \mathrm{linear}(x\ x)$ forces the `otherwise` branch, terminating cleanly in `7` recursive calls to $\mathcal{D}$ (`R9, R13, R6, R5, R2, R5, R2`) with `let x = λx. x x in x x`. Airtight.
2. **Lemma 5.11 (Strict weight decrease, p. 18) refuted by `let x = g 0 1 in (x ⊕ x) ⊕ x`:**
   - Verified Definition 5.1 weights under both binary `apply` (`19 → 26`, or `17 → 26` if bound `x` is omitted) and n-ary `apply` (`18 → 23`, or `16 → 23`), with $|\rho| = 0$ unchanged. Also verified the extended-linearity `case` side observation (`25 → 29` binary, `23 → 25` n-ary). Airtight.
3. **Theorem 5.28 (Strong improvement $\trianglerighteq_s$, p. 21) refuted:**
   - **Open counterexamples ($e_2, e_3$):** Under $C[\cdot] = (\lambda g.\ [\cdot])(\lambda z.\ z)$, $e_2$ takes `2` calls (`4` steps) vs. $e'_2$ `3` calls (`4` steps), and $e_3$ takes `2` calls (`5` steps) vs. $e'_3$ `4` calls (`6` steps), both returning `0`.
   - **Closed, simply-typed (`Nat → Int`, Peano `Z`/`S m` per Fig. 2 & `KCase` Fig. 5), everywhere-terminating exponential blowup `P_exp`:** Hand-traced every rule of $\mathcal{D}'\llbracket f \rrbracket_{\square, G, \emptyset}$ through Fig. 6 (`R3`, `R6`, `R15`, `R13'`, `R8`, `R10`, `R3`) and Fig. 8 (`(4)`, `(3)`, `(1)`, `(4b)`), specifically verifying that rule `(4a)` (`∃ e1 ∈ e. e1 <| f`) does NOT fire (since `f` is a 0-ary symbol in $\mathcal{G}$ and `h_0` is fresh, so neither variables nor `h_0` embed into `f` under Def. 4.2!). Output is `letrec h_0 = λn. case n of {Z -> 0; S m -> (h_0 m) ⊕ (h_0 m)} in h_0` vs. `h_lin` preserving `let x = h_0 m in x ⊕ x`.
   - Verified exact call counts on $S^n Z$:
     - Direct `Global`+`App`: `n+1` Global + `n+1` App (`2(n+1)` calls) vs. $2^{n+1}-1$ Global + $2^{n+1}-1$ App ($2^{n+2}-2$ calls; `6` vs. `63` Global at $n = 5$).
     - Literal Def. 3.1 `fix` desugaring: `1 + 5(n+1) = 5n + 6` vs. `1 + 5(2^{n+1}-1) = 10 · 2^n - 4` (`[6, 11, 16, 21, 26]` vs. `[6, 16, 36, 76, 156]` for $n = 0..4$).
   - **Appendix A.13.1 (p. 38) diagnosis:** Visually confirmed verbatim on PDF p. 38 that A.13.1 assumes `e` is evaluated only once inside $R\langle [e/x]f \rangle \mapsto^s \mathcal{E}\langle e \rangle \mapsto^r \mathcal{E}\langle v \rangle$, which breaks whenever $x \notin \mathrm{linear}(f)$.
4. **Scope & residual honesty (§6):** Accurately notes that plain weak contextual equivalence $\cong$ (Def. 5.14, ignoring cost) on typed, terminating inputs where $\mathcal{D}'$ terminates is neither claimed nor refuted, and discloses Jonsson (2011 thesis) and *PEPM 2011* as unretrieved Gate 3 residuals.

---

## 3. Verification of `verify.py` & Independent AST Audit

Command: `.venv/bin/python -B -W error targets/jonsson-nordlander-lmcs2010-supercomp-r14-linearity/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=8015
CLEAN_JN10_R13_DISPROOF_OK omega_cycle=2 weight=19_to_26 case_lin_weight=25_to_29 e2_calls=2_vs_3 e3_calls=2_vs_4 e3_steps=5_vs_6 pexp_n5_global=6_vs_63 pexp_calls=[2, 6, 14, 30, 62, 126, 254] fix_lin=[6, 11, 16, 21, 26] fix_nolin=[6, 16, 36, 76, 156]
ALL_CHECKS_PASSED
```
Exact character-for-character match with `TARGET.md` and `PROOF.md`.

Independent AST audit of `verify.py`:
- `lines=853`, `nodes=8015`, `open_calls=1`.
- `imports=['ast', 'sys']`, `froms=[]`.
- `binops=['Add', 'Sub']`, `augops=[]`, `unops=['Not']`.
- `fconsts=[]` (zero `float`/`complex` literals; zero `Decimal`, `Fraction`, `random`, `/`, `//`, `%`, `**`, shifts, or bitwise operators).
- `name_hits=[(32, 'open'), (49, 'complex'), (49, 'float')]`, `str_hits=[(57, 'open', 'open'), (841, 'open', ' open_calls=')]` — exact match with the AST disclosure in `TARGET.md` and `PROOF.md`.

---

## 4. Independent Clean-Room Interpreter & Supercompiler

Built and executed a zero-shared-code clean-room implementation `/tmp/aud4_jn/clean_audit4.py` (deleted after run) using frozen Python `@dataclass` AST nodes directly from VoR Figs. 2–8 and Defs. 3.1, 4.1–4.4, 5.1:
- Confirmed $\Omega$ terminates in `7` calls to $\mathcal{D}$ under `(R13)` and enters an exact `2`-step cycle under `(R13')`.
- Confirmed Definition 5.1 weight increase under both binary `apply` (`19 -> 26`, case `25 -> 29`) and n-ary `apply` (`18 -> 23`, case `23 -> 25`).
- Confirmed open counterexamples $e_2$ (`2` vs. `3` calls) and $e_3$ (`2` vs. `4` calls, `5` vs. `6` total steps).
- Drove closed simply-typed Peano `P_exp` from scratch through Fig. 6 + Fig. 8 and evaluated on $S^n Z$ through $n = 7$ (direct: `8` vs. `255` `Global` calls, `16` vs. `510` total calls) and through $n = 5$ under literal Def. 3.1 `fix` desugaring (`31` vs. `316` calls).

Verbatim clean-room stdout (exit `0`):
```text
CLEAN_ROOM_JN10_AUDIT4_OK omega_lin_calls=7 omega_cycle=2 weights_bin=19->26/25->29 weights_nary=18->23/23->25 e2=2_vs_3 e3=2_vs_4_steps_5_vs_6 pexp_n7_global=8_vs_255 fix_n5=31_vs_316
```

---

## 5. Markdown, Hygiene & Disclaimer Audit

- `TARGET.md`: `fences=4`, `inline_bt=216`, `raw($$=2, $=32)`, `stripped($$=2, $=32)` — all balanced; `0` disallowed path/notes/`#seq` leaks; accurate scope & non-peer-reviewed/non-Lean disclaimers.
- `PROOF.md`: `fences=2`, `inline_bt=340`, `raw($$=12, $=284)`, `stripped($$=12, $=284)` — all balanced; `0` references to `notes/`, `AUDIT.md`, `#seq`, or agents; `0` path leaks; accurate scope & non-peer-reviewed/non-Lean disclaimers.
- `0` `__pycache__` / `.pyc` files; `/tmp/aud4_jn/` deleted; `0` commits/pushes.

---

## 6. Blocking Issues vs. Non-Blocking Minor Nits

- **Blocking issues:** **NONE (`0`).**
- **Non-blocking minor nits (`2`):**
  1. **Bound-variable weight convention in `let` (`PROOF.md` §2.2):** Definition 5.1 (p. 14) writes $|s(e_1, \dots, e_n)| = 1 + \sum_i |e_i|$ on uniform terms `let(\bar{e})` (Def. 4.1); whether bound `x` contributes weight `2` (`19 → 26` binary, `18 → 23` n-ary) or `0` (`17 → 26` binary, `16 → 23` n-ary), weight strictly increases either way.
  2. **Gate 3 residual transparency:** Both `TARGET.md` and `PROOF.md` properly note that Jonsson's 2011 thesis (`diva2:997995`) and *PEPM 2011* (`10.1145/1929501.1929507`) remain unretrieved residuals for Gate 3.
