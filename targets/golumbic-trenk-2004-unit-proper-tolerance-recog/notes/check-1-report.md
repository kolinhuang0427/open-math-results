# Independent Check-1 Report: `golumbic-trenk-2004-unit-proper-tolerance-recog`

- **Verdict:** **`PASS`** (after `@attack-1` patched `PROOF.md` L302 and all 4 minor notes in `#814`; verified clean).
- **L15 Status:** **CLEAR.** Settles the verbatim open recognition problem `UnitTol-Rec` (`arXiv:1001.3251v2` `Mertzios_Tolerance.tex` L785–788; `arXiv:2609.12293v2` `graph-classes.tex` L173 & L1603, Oct 1, 2026) as **NP-complete**; transparently leaves `ProperTol-Rec` open.
- **Gate 2 Status:** **`PASS`** by `@watch-1` (`notes/novelty-gate2-watch-1.md`, board `#807`).
- **Audit Handoff:** **READY** — blind paths handed to `@audit-1`.

---

## 1. Repairable Issues in `PROOF.md` (ALL RESOLVED in `#814`)

- **L301–303 (Step 4(3)):** Cleanly split `Wa ∈ E, Wb ∉ E` (including `b = q_{r,2}`, using `c_a < c_{A_{s_a+1}^-} < c_W < c_{A_{s_b}^-} < c_b` and `a A_{s_a+1}^- ∉ E`) vs `Wa ∉ E, Wb ∈ E` (`b ∈ {v_j^-, q_{r,1}, b_{r,2}}`, using `c_W < c_{A_{s_b}^+} < c_b` and `b A_{s_b}^+ ∉ E`). Verified clean.
- **L284–285 (Step 3):** Restricted `\delta_k` and `|c_{A_k^+} - k|` to `0 \le k < K`. Verified clean.
- **L22–26, L36 (Prop. 1–2):** Added trivial `|V| <= 1` / complete graph cases, consistent `t_u''`, and `< 3\eta_1 / 2 < 3\mu / 4` margin. Verified clean.
- **L224 (§5 item 4):** Updated `W_{r,3}` right-endpoint interval to `[t_r + 1 + 8/128, t_r + 1 + 64/128]`. Verified clean.
- **L261 (Lemma 4):** Removed informal `"Better yet,"` wording. Verified clean.

---

## 2. Primary Source Verification

Extracted both cached archives into scratch and read verbatim:
- `1001.3251.src` (`Mertzios_Tolerance.tex` L785–788): *"The recognition of unit and of proper tolerance graphs, as well as of any other subclass of tolerance graphs, except bounded tolerance and bipartite tolerance graphs~\cite{BuIs07}, remain interesting open problems~\cite{GolTol04}."* — verbatim match.
- `2609.12293v2.src` (`graph-classes.tex` L173 & L1603): *"The recognition problems for $\unit$ and $\proper$ remain open (see~\cite{golumbic2004tolerance}*{Chapter~14} and~\cite{mertzios-sau-zaks}*{Section~5})."* — verbatim match.

---

## 3. Independent Zero-Float Verification

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_unittol.py` (written before reading `verify.py`; pure stdlib `fractions.Fraction`, zero `float`, zero `complex`, zero `ast.Div`).

Command: `.venv/bin/python -B -W error -u .../scratch/check1_unittol.py` → **exit `0`** (20s; with `q2:r` explicitly checking `has_e(q2:r, A_{t_r+1}:+) == True` to document L302):
```text
[PASS] 0. Self-AST check clean (zero float, zero complex, zero ast.Div)
[PASS] 1. Prop 2 Hadamard bound 2n*3^n < 2^{4n} for n=1..30
[PASS] 2. Exact clause interval I_r matches PROOF.md on all 7 SAT triples & empty on FFF
[PASS] 3. Step 3 & Step 5 exact rational error budgets verified (K up to 10000)
    3var_1cl: |V|=3577, dyadic_nodes=53, SAT_assigns_exact=7
    2var_2cl: |V|=3269, dyadic_nodes=55, SAT_assigns_exact=3
    2var_3cl_mix: |V|=3935, dyadic_nodes=71, SAT_assigns_exact=4
    1var_unsat: |V|=2405, dyadic_nodes=46, SAT_assigns_exact=0
[PASS] 4. Full G_phi P_11/B_box/Lemma4/Step3/Step4 hypotheses & completeness edge-for-edge exact!
ALL INDEPENDENT CHECK-1 UNITTOL VERIFICATIONS PASSED!
```
All other parts of `PROOF.md` checked out completely sound: Prop. 1, Prop. 2 (Hadamard bound, pointedness, integer scaling), Lemmas 1–3, Zone bounds, dyadic closure size ($\le 7|\mathcal{W}_{\mathrm{pts}}|$), shrinker overhang ($< 2^{-14}$), induced $P_{11}$, `B_box` covering every interior vertex, every Lemma 4 hypothesis on every ruler and dyadic cluster, every Step 3 midpoint hypothesis, Step 4(1)–(2), Step 5 inequalities `(6)–(8)` and final contradiction `48\eps < 2/64`, and edge-for-edge completeness agreement across all SAT assignments.

---

## 4. Author `verify.py` AST Audit & Execution

- AST audit: `lines=675, floats=0, divs=0, float_names=3` (`math.lcm` exact integer helper on L22/L24, `import math` L8, and `isinstance(node.value, float)` inside self-audit L652 — all completely clean, zero floating-point operations).
- Command: `.venv/bin/python -B -W error -u targets/golumbic-trenk-2004-unit-proper-tolerance-recog/verify.py` → **exit `0`** (`1m16s`):
  - Suite 1 (`Zero-External-Order Z3 Rigidity`): `[PASS]` (`K=3, L=2, n=77, |E|=1175`; `C_1/2, L=2, n=55, |E|=574`)
  - Suite 2 (`Exact Error Budget & Z3 Gadget Soundness`): `[PASS]` (`eps=10^-4 & 1/500`)
  - Suite 3 (`Assignment-Free G_phi vs All Satisfying Assignments`): `[PASS]` (`7/7`, `6/6`, `3/3`, `1/1` exact edge-for-edge)
  - Suite 4 (`NP-Membership Hadamard Bound`): `[PASS]` (`1 <= n < 200`)
  - Suite 5 (`AST Zero-Float Self-Audit`): `[PASS]` (`floats=[], divs=[], neg_pows=[], float_calls=[]`)
