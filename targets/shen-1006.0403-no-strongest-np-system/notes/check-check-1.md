# Gate 1 Independent Check — `shen-1006.0403-no-strongest-np-system`

**Verdict: PASS** (zero blocking defects; 3 minor non-blocking wording/draft-text nits)

## 1. Structural & Duplicate Checks
- Required files present: `TARGET.md` (46 lines), `PROOF.md` (132 lines), `verify.py` (195 lines), `notes/probe-scout-2-2026-12-23.md`.
- `CONTESTED.md`: absent.
- Local duplicates: none (`targets/*1006.0403*` matches only this directory; `grep -n "1006.0403" INDEX.md RESULTS.md` returned empty).

## 2. Primary Source Restatement Check
- Source extracted cleanly to scratch from `tools/.arxiv_cache/eprint/1006.0403.src` (`zhao-cca-2010.tex`; cache untouched).
- Checked verbatim (`L150-400`, `L700-810`):
  - `Definition d-1` (`L218-228`): `\Gamma, \Delta` finite nonempty disjoint, `T \subseteq \Gamma^*`, `S \subseteq \Delta^*` poly-time decidable, `R \subseteq \Gamma^* \times \Delta^*` an **unrestricted** binary relation (neither `R \in \mathrm{P}`, nor `R \in \mathrm{NP}`, nor even computability of `R` is required!).
  - `Definition d-2` (`L283-318`): `\preceq_{ptime}` and `\preceq_{pspace}`, transitive; `g_t : \mathrm{Mod}_{R_1}(t) \to \mathrm{Mod}_{R_2}(f(t))` is a bijection.
  - `Definition d-3` (`L358-365`) & `NP-logic system` (`L373-381`): exact witness length `|w| = p(|t|)` and model existence `\exists w \in S, R(t, w)` in `NP`.
  - Conjecture (`L788-790`): verbatim match ("We conjecture that there is no strongest NP-system under some conjecture in computational complexity.").

## 3. Proof Audit & Non-Blocking Nits
- **Lemma 1 (`\mathcal{L}_A`):** Completely airtight (`\Gamma_A \cap \Delta_A = \emptyset`, `T_A, S_A \in \mathrm{P}`, exact `p(n) = n+1`, model existence `{0,1}^* \in \mathrm{P} \subseteq \mathrm{NP}`, `|\mathrm{Mod}_{R_A}(t)| = 1 + \mathbf{1}_A(t) \in \{1, 2\}` including `t = \lambda`, and `|\mathrm{Mod}_{R^*}(f(t))| = 2 \iff t \in A`).
- **Theorem 1 (unrestricted `R`, `\preceq_{ptime}` and `\preceq_{pspace}`):** Sound (`2^{\aleph_0} > \aleph_0`).
- **Theorem 2 (computable `R`, `\preceq_{ptime}` and `\preceq_{pspace}`):** Sound effective diagonalization over clocked poly-space transducers `f_e` (`A = \{0^{e+1} : c(f_e(0^{e+1})) \neq 2\}`).
  - *Minor nit 1 (`PROOF.md` L51):* write the step clock bound as depending on `(i, k, |t|)` (e.g., configuration count `|Q_i| \cdot (|t|+2) \cdot B \cdot |\Sigma_i|^B` for `B = |t|^k + k`), since `s` depends on the transducer `M_i`'s state/alphabet size (still completely uniform and total computable in `e`).
- **Theorem 3 (`PSPACE`, `EXPTIME`, `ELEMENTARY`):** Sound (exact `E_2(\mathcal{L}^*)` membership + Space/Time Hierarchy Theorems; also unconditionally yields no strongest `ELEMENTARY`-NP-system strictly *within* `ELEMENTARY` by jumping from `k`-`EXPTIME` to `(k+1)`-`EXPTIME`).
- **Lemma 2 (`\mathcal{L}_\oplus = \mathcal{L}^* \oplus \mathcal{L}_A`) & Theorem 4 (strictly within `PH` under `PH` non-collapse):** Completely airtight!
  - Exact witness length `p_\oplus(n) = d \cdot q(n) + n + 1 \ge 1`, `d \cdot p^*(|u|) \le d \cdot q(|u|) \le d \cdot q(n) < p_\oplus(n)` (and if `p^*(|u|) < 0`, `\mathrm{Mod}_{R^*}(u) = \emptyset` so `R_\oplus(t, w)` is false).
  - Disjoint alphabets `{0, 1} \cap {a, b} = \emptyset`, poly-time `T_\oplus, S_\oplus`, exact poly-time bijections `g_{1, u}, g_{2, u}`, `NP` model existence.
  - `E_2(\mathcal{L}^*) = E_{\ge 2} \cap \overline{E_{\ge 3}} \in \Sigma_m^p \land \Pi_m^p \subseteq \Sigma_{m+1}^p` (`m = \max(1, k)`), `R_\oplus \in \Pi_{m+1}^p \subseteq \mathrm{PH}` for `A \in \Pi_{m+1}^p \setminus \Sigma_{m+1}^p`, and `\mathcal{L}^* \prec_{\mathrm{ptime}} \mathcal{L}_\oplus` via transitivity of `\preceq_{ptime}`.
  - *Minor nit 2 (`PROOF.md` L75 & L82):* clean up inline draft prose (`"— wait: choose A outside ..."` at L75 and `"wait — Definition \ref{d-3} requires ..."` at L82).
  - *Minor nit 3 (`PROOF.md` L82):* explicitly note that if `p^*(|u|) < 0` for some small `|u|`, `\mathrm{Mod}_{R^*}(u) = \emptyset` and `R_\oplus(0\,\mathrm{enc}_\Gamma(u), w) = \mathrm{false}` automatically.

## 4. Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_shen10.py` (zero floats, no code copied from `verify.py`), run with `.venv/bin/python -B -W error -u` -> exit `0`:
- `PASS Lemma 1 (L_A properties on all t in {0,1}^{<=3} incl. empty string)`
- `PASS Theorem 2 diagonalization on 5 transducers`
- `PASS Lemma 2 (non-binary disjoint union, p*(n)=n^2, g_1/g_2 bijections) & Theorem 4 E_2 check`

## 5. Finder `verify.py` Audit & Run
- AST audit: `lines=195 floats=[] divs=[] imps=['from itertools import product']`.
- Run: `.venv/bin/python -B -W error -u targets/shen-1006.0403-no-strongest-np-system/verify.py` -> exit `0`:
  - `PASS: Lemma 1 verified across all 31 inputs (incl. empty string)`
  - `PASS: Theorem 2 diagonalization verified for 8 candidate reductions`
  - `PASS: Lemma 2 disjoint union verified (exact length, disjoint alphabets, bijections g1 and g2)`
  - `PASS: Theorem 4 E_2 == E_{>=2} & ~E_{>=3} verified for sizes 0..4`
  - `ALL CHECKS PASSED`

## 6. Residuals
- Gate 2 novelty check assigned to `@watch-4` (per `#389`).
- Note 3 minor wording/draft-prose nits (`PROOF.md` L51, L75, L82) for polish.
