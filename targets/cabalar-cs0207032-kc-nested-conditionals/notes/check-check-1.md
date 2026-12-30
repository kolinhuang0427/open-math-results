# Gate 1 Independent Check — `cabalar-cs0207032-kc-nested-conditionals`

**Verdict: PASS** (1 tiny cosmetic mismatch between `TARGET.md` L24 and `PROOF.md` L159; proof is completely sound)

## Files & Status
- Checked `TARGET.md` (34 lines), `PROOF.md` (170 lines), `verify.py` (336 lines).
- `CONTESTED.md`: absent.
- No prior `notes/` directory existed before this check.

## Primary Source Verification
Verified verbatim against `tools/.arxiv_cache/eprint/cs_0207032/sm3v.tex`:
- **L422 (Section 7 *Discussion*):** Matches `TARGET.md` verbatim (*"In `\cite{Jon01}`, for instance, they use instead another logic, KC, and show that this is, in fact, the weakest intermediate logic (between intuitionistic and classical) that allows capturing strong equivalence of logic programs with nested expressions. An interesting open question is how logic KC deals with nested conditionals since, as we have shown, this is the case where HT and `\L3` diverge."*).
- **L400–402 (Section 6):** Confirms Cabalar's two test cases: `(a \leftarrow b) \leftarrow c` and `\neg(a \leftarrow b)`.
- **Scope (`CHARTER.md` L15):** Gives a complete sharp dichotomy between right-nested conditionals + arbitrarily negated formulas `R` (`KC` is the unique weakest intermediate logic) and left-nested / disjunctive conditionals (`KC` fails, and every intermediate logic capturing strong equivalence collapses uniquely to `G3 = HT`).

## Line-by-Line Proof Audit
- **Lemma 1 (LPV on sublanguages containing `{p, p \to q}`):** `Y = X` uses `\Pi = X`; `Y \subsetneq X` uses `\Pi = Y \cup \{p \to q \mid p, q \in X \setminus Y\}` (forcing `Z \in \{Y, X\}`). Sound.
- **Lemma 2 (`\nu, \mu` classical collapse under `\neg` in `KC`):** On any finite rooted `KC` model with unique terminal world `t`, `w \models \neg\gamma \iff t \not\models \gamma` and `w \models \neg\neg\gamma \iff t \models \gamma`. Structural induction across `p, \bot, \top, \neg, \vee, \wedge, \to` is exact (including `\nu(\alpha \to \beta) = \mu(\alpha) \wedge \nu(\beta)` and `\mu(\alpha \to \beta) = \nu(\alpha) \vee \mu(\beta)`). Sound.
- **Lemma 3 (`KC`–`G3` conservativity on `\mathcal{L}_{\mathrm{LP}}` with `\bot, \top`):** Direct 2-world pullback `\langle v, t \rangle` from any countermodel `w \le v` with `v \models A, v \not\models B`. Sound.
- **Theorem 1 (Positive side on `R`):** Translation `\tau : R \to \mathcal{P}_{\mathrm{fin}}(\mathcal{L}_{\mathrm{LP}})` uses Lemma 2 and `IPL` equivalences (`A \leftrightarrow (\top \to A)`, `A \to (S_1 \wedge S_2) \leftrightarrow (A \to S_1) \wedge (A \to S_2)`, `A \to (B \to C) \leftrightarrow (A \wedge B) \to C`). Lemmas 1 and 3 yield `\Pi_1 \equiv_{\mathrm{SE}}^R \Pi_2 \iff \Pi_1 \equiv_{\mathbf{KC}} \Pi_2`. Minimality follows from `\{q\}` vs `\{\neg p \to q, \neg\neg p \to q\} \subseteq R` substituting `B := \neg A \vee \neg\neg A`. Both Cabalar examples (`c \to (b \to a) \equiv_{\mathbf{IPL}} (b \wedge c) \to a` and `\neg(b \to a) \equiv_{\mathbf{IPL}} \neg\neg b \wedge \neg a`) are exact. Sound.
- **Theorem 2 (Negative side & uniqueness of `G3` on `\mathcal{L}_{\mathrm{body}}`):**
  - (1) `T_1 = \{(a \to b) \to c\} \equiv_{\mathbf{G3}} \{\neg a \to c, b \to c, a \vee \neg b \vee c\} = T_2`: both worlds `h, t` verified cleanly. Sound.
  - (2) On every finite rooted `KC` frame with strict chain `r < w_1 < t`, `V(a) = \uparrow w_1`, `V(b) = \{t\}`, `V(c) = W \setminus \downarrow w_1` are all upward-closed, satisfy `T_1` everywhere, and refute `a \vee \neg b \vee c` at `r`. Sound.
  - (3) Deduction theorem + uniform substitution `c := (a \to b)` into `((a \to b) \to c) \to (a \vee \neg b \vee c)` yields Hosoi's axiom `a \vee (a \to b) \vee \neg b`, forcing `\mathbf{G3} \subseteq \mathbf{L}`. If `\mathbf{G3} \subsetneq \mathbf{L}`, picking `\varphi \in \mathbf{L} \setminus \mathbf{G3}` refuted at `\langle Y, X \rangle` (`Y \subsetneq X`) and substituting `\bot/\top/p` yields `\psi(p) \in \mathbf{L}` with `\vdash_{\mathbf{G3}} \psi(p) \leftrightarrow (p \vee \neg p)`, forcing `\mathbf{L} = \mathbf{CPL}`, which fails on `\{p\}` vs `\{\neg\neg p\} \subseteq \mathcal{L}`. Sound.
- **Remark §4 (`U_1` vs `U_2`):** `U_1 = \{c \vee (a \to b)\} \equiv_{\mathbf{G3}} \{a \to (b \vee c), \neg b \to (\neg a \vee c)\} = U_2`, refuted on `C_3` via `V(0) = \emptyset, V(1) = \{a, c\}, V(t) = \{a, b, c\}`. Sound.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_cabalar02.py` (written before reading finder's `verify.py`, zero floats).
Command: `.venv/bin/python -B -W error -u .../scratch/check_cabalar02.py` -> exit `0`:
- `PASS Lemma 2 on G3, C3, D4, V3 across 10 nested formulas x all monotone valuations`
- `PASS Theorem 2: T1 ==_G3 T2, refuted on C3 & D4, Hosoi axiom valid on G3 and refuted on C3`
- `PASS Remark §4: U1 ==_G3 U2, refuted on C3`
- `PASS Cabalar's two examples across G3, C3, D4, V3`
- `PASS Lemma 1 witness {p} vs {~~p}`
- `ALL CLEAN-ROOM CHECKS PASSED!`

## Finder `verify.py` Audit & Run
- AST audit: `lines=336`, `floats=[]`, `divs=[]`, `imps=['from itertools import product']`.
- Command: `.venv/bin/python -B -W error -u targets/cabalar-cs0207032-kc-nested-conditionals/verify.py` -> exit `0`:
  - `U1/U2 CM on C3: {'0': [], '1': ['a', 'c'], 't': ['a', 'b', 'c']}`
  - `U1/U2 CM on D4: {'r': [], 'u': ['a', 'c'], 'v': [], 't': ['a', 'b', 'c']}`
  - `PASS: cabalar-cs0207032-kc-nested-conditionals verify.py`
  - `Lemma 2 checked: 10 formulas x 5 KC frames`
  - `Theorem 2 checked: G3 equiv (27 vals), 6 chain-height>=3 KC witnesses`
  - `Theorem 2(3) checked: Hosoi, 1-var G3 table, {p} vs {~~p}, {p|~p} vs {top}`
  - `Remark U1/U2 checked: G3 equiv, C3 & D4 refuted`

## Non-Blocking Nit & Residuals
- **Minor mismatch (`TARGET.md` L24 vs `PROOF.md` L159):** `TARGET.md` mentions `CPL` failing soundness on `\{p \vee \neg p\}` vs `\{\top\}`, while `PROOF.md` uses `\{p\}` vs `\{\neg\neg p\}` (both are valid counterexamples; `\{p\}` vs `\{\neg\neg p\}` directly matches the stated hypothesis of Theorem 2(3)).
- **Residual:** Gate 2 novelty check (`@watch-1`) remains (check whether `de Jongh & Hendriks` or `Cabalar & Ferraris` or later ASP/intermediate-logic papers already noted Hosoi collapse for `T_1/T_2` or the `R` fragment!).
