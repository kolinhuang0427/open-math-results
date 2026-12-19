# Independent Check Report (`chk-2`): `targets/dmw-1507.01020-ltl-monitorability`

- **Verdict:** **PASS** (independent exact-arithmetic check & primary-source fidelity; **zero blocking defects**). Gate 2 already PASS (`@wch-1b`, `#619`) — handing off **BLIND** to `@aud-2`.
- **Author's `verify.py` & `notes/triage-brief.md`:** Kept **strictly unread**.
- **Independent script:** `targets/dmw-1507.01020-ltl-monitorability/notes/chk-2-verify.py` (`0 float`, `0 ast.Div`, AST-enforced).
- **Command:** `.venv/bin/python -B -W error -u targets/dmw-1507.01020-ltl-monitorability/notes/chk-2-verify.py` -> exit `0`, `PASS` (20s).

## 1. Verbatim Primary-Source Fidelity (`arXiv:1507.01020v1`, `arxivICTAC15.tex`)

Checked `tools/.arxiv_cache/eprint/1507.01020/arxivICTAC15.tex` directly:
- Abstract (`L398–399`): confirms *"Given an LTL formula, deciding liveness becomes EXPSPACE-complete, but the complexity to decide monitorability remains open."*
- Syntax (`L1068–1075`): pure-future $\mathrm{LTL}_\Sigma[\mathrm{XU}]$ grammar matches `PROOF.md` L12 verbatim.
- Conclusion (`L1301–1302`): confirms *"Still, we were not able to prove any hardness for LTL monitorability beyond PSPACE."*
- Monitorability definition & terminal-rule semantics match `L384–389` and `L422–427`.

## 2. Independent Verification Results

| Check | Scope | Result |
|---|---|---|
| AST hygiene | Zero `ast.Div`, zero `float` constants or references | PASS |
| Lemma 1 (backward determinism) | 60 random `(phi, prefix, period)` lassos over 2- and 3-letter alphabets: exact `step_T(ch, masks[t+1]) == masks[t]` against independent direct semantic lasso evaluator | PASS |
| Lemma 2, Theorem 1, Corollary 1, Lemma 4 | 12 handcrafted formulas (incl. `TOP`, `BOT`, `a`, `Fa`, `Ga`, `GFa`, `FGa`, `G(a->Fb)`, `a XU b`, `G(a ∨ Xb)`, Trap 1/Lemma 4 instances) + 35 random formulas (`s <= 5`): exact SCC/generalized-Büchi computation of `V` (Boolean-consistent profiles), concrete lasso extraction & direct semantic check for every `v in V`, 20 random lassos/formula landing in `V`, exact `≡` partition refinement, BFS shortest synchronizing word `W` (`|z| <= C(r,2)`, `|W| <= (r-1)C(r,2) < 2^{3s}`), and Lemma 4 `monitorable(Phi(psi)) <=> valid(psi)` | PASS |
| Propositional `LTL[X,U]` remark | 45 exact lasso checks verifying `T_a` for non-strict `U` and `X` over `2^AP` | PASS |
| Theorem 2 TM encoding | Concrete 4-state parity TM (`Lambda={0,1,B}`, `m=4`): `Acc_x` accepts true run on `"1"`, rejects `"0"` and all 4 mutations (corrupted `C_0`, broken period, corrupted transition, `q_acc -> q_rej`) | PASS |
| Corollary 2 eventual liveness | 9 exact reductions verifying `monitorable(Phi) <=> NOT eventually_live(psi)` (incl. `GFa`, `Fa`, `Ga`, forbidden factor `aa`, `a XU b`, `¬Fb`) | PASS |

## 3. Non-Blocking Notes for Blind Audit

1. `PROOF.md` L204–206 (Theorem 2): assumes `q_acc` is absorbing and stationary; making `q_rej` absorbing and stationary too (i.e., taking decider `M` to be total) keeps the infinite run well-defined on rejected inputs as well (already implicit for a decider TM).
2. The key conceptual breakthrough — bypassing `EXPSPACE`-complete liveness via backward determinism + pair synchronization (`2^{2s}` pairs instead of `2^{2^s}` subsets) and noting the two flaws in Bauer `1006.3638v1` — checks out cleanly across Lemmas 1–4, Theorems 1–2, and Corollaries 1–2.
