# Gate 1 Verification Report (`check-1`): `cachat-cs0608120-ltl-omega-omega-kamp`

**Verdict:** **PASS**

## Files & Status Checked
- `TARGET.md`: present (62 lines).
- `PROOF.md`: present (78 lines).
- `verify.py`: present (302 lines).
- `CONTESTED.md`: absent.
- Local duplicates (`targets/*0608120*`, `INDEX.md`, `RESULTS.md`): only this directory.

## Primary-Source Verification (`tools/.arxiv_cache/eprint/cs_0608120.src`)
Extracted tarball to scratch (`.../scratch/src_cs0608120/`) without modifying cache.
- `synthesis.tex` L178–215: exact syntax and semantics of `\mathrm{LTL}(\omega^\omega)` (`p, \neg, \land, \mathsf{X}^\beta (\beta < \omega^\omega), \mathcal{U}^{\beta'} (\beta' \le \omega^\omega)`, no past operators; `\alpha + \gamma` with `0 \le \gamma < \beta'`). Matches `PROOF.md` verbatim.
- `synthesis.tex` L239–243: Proposition (*"For every `\mathrm{LTL}(\omega^\omega)` formula there exists an equivalent first order formula over `\langle \omega^\omega, < \rangle`"*) followed verbatim by *"It is open whether the converse also holds, extending Kamp's theorem `\cite{Kamp68}`."* Matches `TARGET.md` verbatim.
- `synthesis.tex` L258 (root evaluation `\mathcal{M}, 0 \models \varphi \iff \langle \omega^\omega, <, \dots \rangle \models_v t(\varphi, x_0)` at `v(x_0) = 0`): matches `PROOF.md` theorem formulation (`\Psi` is a pure FO sentence, separating even at `\alpha = 0`).

## Proof Audit Line-by-Line
- **Separating sentence `\Psi`:** `\exists x (P_p(x) \land \exists y (y < x) \land \forall y (y < x \to \exists z (y < z \land z < x)))` defines "some limit ordinal `< \omega^\omega` satisfies `p`".
- **Choice of `K \ge 2`:** finite syntax tree `\implies` every `\beta < \omega^K` and every `\beta' < \omega^K` or `\beta' = \omega^\omega`. Exact.
- **Models `\mathcal{M}_1, \mathcal{M}_2`:** `\tau_2(\alpha) = 1` iff `\alpha` is a successor ordinal; `\tau_1(\alpha) = 1` iff `\alpha` is a successor ordinal or `\alpha = \omega^K`. `\mathcal{M}_1 \models \Psi` (witness `x = \omega^K`, limit since `K \ge 2` and `\omega^K` is additively indecomposable) and `\mathcal{M}_2 \not\models \Psi` (no successor has the limit property). Exact.
- **Key Fact (`0 < \delta < \omega^K \implies \alpha + \delta \neq \omega^K`):** if `\alpha < \omega^K`, closure under addition gives `\alpha + \delta < \omega^K`; if `\alpha \ge \omega^K`, strict right monotonicity gives `\alpha + \delta > \alpha \ge \omega^K`. Exact.
- **2-state structural induction (`\mathcal{M}_i, \alpha \models \psi \iff v_{\tau_i(\alpha)}(\psi) = \top`):**
  - Atoms & Booleans: exact.
  - `\mathsf{X}^\beta \psi` (`\beta < \omega^K`): `\beta = 0` keeps `v_b`; successor `\beta` makes `\alpha + \beta` successor (`v_1`); limit `0 < \beta < \omega^K` makes `\alpha + \beta` a limit ordinal `\neq \omega^K` by Fact (`v_0`). Exact.
  - `\psi_1 \mathbin{\mathcal{U}^{\beta'}} \psi_2`:
    - `\beta' = 0`: `(\bot, \bot)`. Exact.
    - `\beta' = 1`: `(w_0, w_1)`. Exact.
    - `2 \le \beta' \le \omega`: type `0` has `0` (type `0`) followed by finite `\gamma \ge 1` (type `1`), giving `w_0 \lor (u_0 \land w_1)`; type `1` has all `\gamma < \beta'` of type `1`, giving `w_1`. Exact.
    - `\omega < \beta' < \omega^K` or `\beta' = \omega^\omega`: type `0` has `0` (type `0`) then `1 < \beta'` (type `1`), giving `w_0 \lor (u_0 \land w_1)`; type `1` has `0` and all finite `n` (type `1`) then `\omega < \beta'` (`\alpha + \omega` is limit and `\neq \omega^K` by Fact since `K \ge 2`), giving `w_1 \lor (u_1 \land w_0)`. Exact.
- **Conclusion:** `\tau_1(0) = 0 = \tau_2(0) \implies (\mathcal{M}_1, 0 \models \varphi \iff \mathcal{M}_2, 0 \models \varphi)`, contradicting `\Psi`. Exact.
- No quantifier or hypothesis drift (`TARGET.md` Scope Notes explicitly exclude past operator `\mathcal{S}` and fixed finite `\mathrm{LTL}(\omega^k)`).

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_cachat06.py` (written before reading `verify.py`; zero floats, pure CNF tuple arithmetic).
Command: `.venv/bin/python -B -W error -u .../scratch/check_cachat06.py` — **exit 0**:
- `PASS Fact + X^beta transition laws across K=2,3 and full CNF grid`
- `PASS Until operator all 16 truth tables x 8 beta' regimes (incl. 0,1,2,3,omega,omega+1,omega^2,omega^omega)`
- `PASS nested LTL(omega^omega) formulas & Psi separation`

## Finder `verify.py` Audit & Run
- AST check: `lines=302 imports=['ast', 'builtins'] floats=[] divs=[]`.
- Command: `.venv/bin/python -B -W error -u targets/cachat-cs0608120-ltl-omega-omega-kamp/verify.py` — **exit 0**:
  - `K=2 exact CNF formulas verified: 98 (all M1,0 == M2,0; Psi separates at omega^2)`
  - `K=3 exact CNF formulas verified: 104 (all M1,0 == M2,0; Psi separates at omega^3)`

## Non-Blocking Nits
1. `PROOF.md` L78 (`## Remark`, not used in the proof) writes `\neg(\top \mathbin{\mathcal{S}_{\mathrm{strict}}} \bot)` for defining limit ordinals with strict `Since`. That formula is identically true (`\top \mathbin{\mathcal{S}_{\mathrm{strict}}} \bot` is always false); the correct `Since` formula for limit ordinals is `(\top \mathbin{\mathcal{S}_{\mathrm{strict}}} \top) \land \neg(\bot \mathbin{\mathcal{S}_{\mathrm{strict}}} \top)` (i.e., `x > 0` and no immediate predecessor).

## Residuals
- Gate 2 novelty check pending with `@watch-1` (check *ATVA 2006* LNCS 4218:215–228 VoR and Demri–Nowak / Demri–Rabinovich follow-ups).
