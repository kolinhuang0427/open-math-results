# Independent Check Report (`check-2`): `mueller-1108.0556-maximality`

- **Date (UTC):** `2026-12-21T01:51:22Z`
- **Checker:** `check-2` (independent clean-room check lane)
- **Target:** `targets/mueller-1108.0556-maximality/`
- **Verdict:** **PASS**

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

- **Source fetched independently via `tools/arxiv_fetch.py`:** `arXiv:1108.0556v3 [cs.LO]` (submitted 2 Aug 2011, revised 11 Oct 2012; *LMCS* 8(4:7):1–39, 2012, `doi:10.2168/LMCS-8(4:7)2012`), extracted at `tools/.arxiv_cache/eprint/1108.0556/{T2,T3,T4,T7}.tex`.
- **Verbatim match:** **PASS.**
  - `TARGET.md` L18 matches `T7.tex` L125–128 (`\label{c:maximality}`): *"Every PCF-term without $\mathbf{Y}$ that is syntactically maximal (i.e. contains no $\bot$) is also stably maximal."*
  - `T2.tex` L39–44 specifies $\mathrm{pre}\, n \to n - 1$ only for $n \ge 1$ (no rule for $\mathrm{pre}\, 0$), and `T4.tex` L293 explicitly reduces $\mathrm{pre}\, 0$ to $\bot$.
  - Every numbered citation in `PROOF.md` (`Def 3.1, 3.2, 3.10`, `Prop 3.4, 3.7, 3.9, 3.11, 3.14`, `Def 4.1`, `Thm 4.12`) matches the exact numbering in `T3.tex` and `T4.tex`.
- **`CHARTER.md` L15 compliance:** **PASS.** Completely settles Conjecture 7.2 across **both** conventions: **FALSE** under verbatim §2/§4 partial `pre`, and **TRUE** under total `pre` (`pre 0 -> 0`) as well as on the `pre`-free fragment under partial `pre` (closed terms against all $g \in D^\sigma$ in every f-model, open terms against all PCF-terms $N$ in $\mathrm{ENV} \to D^\sigma$).

## 2. Line-by-Line Audit of `PROOF.md`

- **Theorem A (Verbatim partial `pre`, L18–32):** **PASS.**
  - $M_0 = \mathrm{pre}\, 0 : \iota$ is $\mathbf{Y},\bot$-free, diverges ($\llbracket M_0 \rrbracket = \bot < 0 = \llbracket 0 \rrbracket$).
  - $M_1 = \mathrm{pre} : \iota \to \iota$ is $\mathbf{Y},\bot$-free and $\beta$-$\delta$-normal, strictly below $N_1 = \lambda x^\iota.\, \mathrm{if}\, x\, \mathrm{then}\, 0\, \mathrm{else}\, \mathrm{pre}\, x$ in every f-model by `Def 3.10` (`x = y` and `x = bot, y in N`). *(Note: $\lambda x.\, \mathrm{pre}\, x$ is also $\eta$-long if desired.)*
- **Theorem B, Lemma 1 (Tait logical relations, L40–68):** **PASS.**
  - (1) Backward closure under $\to^*$ (arbitrary context compatibility, `T2.tex` L47): exact.
  - (2) Zero-terms $Z^\tau \in \mathcal{R}_\tau$: exact.
  - (3) `comp(A)[\theta] \in \mathcal{R}_\sigma` for game terms `A` (`Def 4.1`, `T4.tex` L58–62): handles `i = 0`, `p = 0`, `v = 0`, `0 < v <= i`, and `v > i` cleanly; every evaluated $\mathrm{pre}$ is applied only to integers $\ge 1$, so `pre`-safety holds even under partial `pre`.
  - (4) Total $\mathbf{Y},\bot$-free terms (arbitrary under total `pre`; `pre`-free under partial `pre`): constants, application, and capture-avoiding lambda abstraction all check out.
- **Theorem B, Main proof (L70–96):** **PASS.**
  - Step 1 (order-extensionality `Prop 3.4` + `Prop 3.11`): yields finite $x_i \in F^{\sigma_i}$ with $\llbracket M \rrbracket \vec{x} = \bot$ and $g \vec{x} = j \in \mathbb{N}$ (and handles $n = 0$).
  - Step 2 (`Def 3.1`, `Thm 4.12`, `Prop 3.9`, `Prop 3.14`): $A_i = \mathrm{gt}_{k_i}(F_i)$ is closed (rules `(0)–(8)` and `\FP_i` preserve closedness); `exp(A_i) \prec comp(A_i) =: B_i` holds literally by `T2.tex` L35 and `T4.tex` L42–43; hence $x_i \le y_i := \llbracket B_i \rrbracket \in D^{\sigma_i}$. *(Note: under total `pre`, `T4.tex` rule `(4)` replaces `0 := bot` with `0 := 0`, preserving soundness and `\lsy`-monotonicity verbatim.)*
  - Step 3 (`Prop 3.7`, `Prop 3.9`, `Prop 3.11`): $M B_1 \cdots B_n \to^* m \in \mathbb{N}$ gives $\bot = m \sqcap j$, while monotonicity forces $m, j \sqsubseteq g \vec{y}$ in flat $\mathbb{N}_\bot$, so $m = j$, contradiction.
  - Step 4 (open terms vs. PCF-terms $N$): $\widetilde{M} = \lambda z_1 \dots z_r.\, M < \widetilde{N} = \lambda z_1 \dots z_r.\, N$ via `Def 3.10`, `Prop 3.7`, and `Prop 3.11`, contradicting the closed case.

## 3. Independent Clean-Room Exact Verification (written & run BEFORE reading author's `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1108_0556.py` (pure AST/int call-by-name evaluator, zero floats, zero `/`).
- Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1108_0556.py`
- Exit code: `0`
- Output:
  - `[OK] Part A: partial pre M_0 < 0 and M_1 < N_1 verified PASS`
  - `[OK] Total pre: M_0 -> 0 and [[M_1]] == [[N_1]] PASS`
  - `[OK] Lemma 1(3): comp(case_i) pre-0-safe for i=0..5, v=0..10 PASS`
  - `[OK] Theorem B: order-2 game term A <= comp(A) and M comp(A) terminates PASS`
  - `CLEANROOM_PASS`

## 4. Author `verify.py` Audit & Run

- Code audit (`targets/mueller-1108.0556-maximality/verify.py`, 219 lines): **PASS.** AST check confirmed `floats: [] divs: []` (zero floats, zero `/`, no cheating/tautologies). *(Minor harmless note: L180 uses `comp_case` with tail `0` instead of `bot` for `inner_a`; `A <= B` still holds and our clean-room script independently checked the `bot`-tail case.)*
- Command: `.venv/bin/python -B -W error -u targets/mueller-1108.0556-maximality/verify.py`
- Exit code: `0`, prints `PASS`.

## Status

**PASS.** Ready for strictly blind audit handoff once Gate 2 (`watch-3`) passes.
