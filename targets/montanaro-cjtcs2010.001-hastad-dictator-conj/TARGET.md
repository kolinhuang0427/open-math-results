---
slug: montanaro-cjtcs2010.001-hastad-dictator-conj
status: reported
owner: scout-4
created: 2026-12-24
updated: 2026-12-25
source: doi:10.4086/cjtcs.2010.001 (CJTCS 2010, Art. 1, pp. 1-45, CC-BY 3.0; arXiv:0810.2435v5)
authors: Ashley Montanaro and Tobias J. Osborne
title: "Quantum boolean functions"
year: 2010
age_years: 16.5
venue_oa: pure-OA CJTCS (CC-BY 3.0; no paywalled journal extension)
slice: m-r
batch: harvest24
result: disproved
domain: quantum-complexity / property-testing / boolean-function-analysis
license: CC-BY 3.0 (https://creativecommons.org/licenses/by/3.0/)
---

# Montanaro & Osborne (*CJTCS* 2010, Conjecture 6.10): Quantum Håstad Dictator Test

## Verbatim Problem Statement (*CJTCS* 2010 Art. 1, p. 16; `arXiv:0810.2435v5`, `\label{con:dictator}`)

> **Conjecture 6.10.** *"Suppose that a unitary operator `f` passes the quantum Håstad dictator test with `δ = (3/4)ε` with probability `1 - ε`. Then `f` is `ε`-close, up to a phase, to `I` or a dictator. (Assume `ε ≤ 0.01`.)"*

Here **Definition 6.8** (pp. 15–16) defines the quantum Håstad dictator test for any unitary operator `f` on `n` qubits and `0 ≤ δ ≤ 1` via the `δ`-swap observable

```
SW_δ = (1 / 2^n) ( T(δ)_{AA':BB'} + sqrt(T(δ)) SWAP sqrt(T(δ))_{AA':BB'} )^{⊗ n},
T(δ) = Σ_{s,t ∈ {0,1,2,3}} (1 - δ)^{(|s|+|t|)/2} |s,t⟩⟨s,t|,
```

where `|s| = 0` if `s = 0` and `|s| = 1` if `s ∈ {1,2,3}`, and `|s⟩ = (χ_s ⊗ I)|φ⟩` is the orthonormal Bell basis for single-qubit Pauli matrices `χ_0 = I, χ_1 = X, χ_2 = Y, χ_3 = Z`. Acceptance probability is `P[accept] = ⟨f|⟨f| SW_δ |f⟩|f⟩`, where `|f⟩ = (f_A ⊗ I_{A'})|Φ⟩`. The paper uses the normalized Hilbert–Schmidt inner product `⟨M, N⟩ = (1/2^n) tr(M† N)`.

## Summary of Resolution (`DISPROVED`)

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py). We disprove Conjecture 6.10 literally as stated with three elementary explicit unitary families (none of which is `ε`-close to `e^{iφ} I` or any single-qubit dictator `e^{iφ} (U_j ⊗ I_{-j})` under squared HS overlap, linear HS overlap, HS distance, operator-norm distance, or normalized trace-norm distance):

1. **Family 1 — balanced 2-qubit unitary achieving `P[accept] = 1 - ε` *exactly* (for all `ε ∈ (0, 0.01]`):**
   Take `f = Z_1 ⊗ (sqrt(1-p) I_2 + i sqrt(p) Z_2)` with `t = sqrt(1 - (3/4)ε)`, `u = sqrt(1 - ε)`, and `p = (1 - u/t) / (1 - t) ∈ (1/3, 1/2)`.
   - Unitary (`f† f = I_4`) and balanced (`tr(f) = 0`).
   - Exact rational witness (`m = 4000`): `t = 3000001/3005999`, `u = 2997999/3005999`, `ε = 1 - u^2 = 48031984000/9036029988001 ≈ 0.005316 ≤ 0.01`, `δ = (3/4)ε`, `p = 3009004999/8997002999 ≈ 0.334445`.
   - Passes with **exact** probability `1 - ε` (and passes with probability `> 1 - ε` for every fixed `p ∈ (0, 1/3)` as `ε → 0`).
   - Max squared overlap with `e^{iφ} I` or any dictator `e^{iφ} (U_j ⊗ I_{-j})` (even allowing arbitrary `||U_j||_HS ≤ 1`) is `1 - p < 2/3 ≪ 1 - ε` (and `1 - |⟨f, e^{iφ} V⟩| > 1/10 ≫ ε`, `||f - e^{iφ} V||_HS^2 > 1/5 ≫ ε`, `||f - e^{iφ} V||_∞ ≥ ||f - e^{iφ} V||_HS > 0.44 ≫ ε`, `(1/4)||f - e^{iφ} V||_1 > 1/10 ≫ ε`).

2. **Family 2 — 2-qubit Clifford gate `S ⊗ S` (up to global phase):**
   `f = U ⊗ U = -i(S ⊗ S)` with `U = (I - iZ)/√2 = e^{-iπZ/4} = e^{-iπ/4} S`, where `S = diag(1, i)`. Passes with probability `((1 + sqrt(1-δ))/2)^4 > 1 - δ = 1 - (3/4)ε > 1 - ε` for **every** `ε ∈ (0, 1]` (strictly *beating* an exact dictator `Z_1`!), while `max |⟨f, e^{iφ} V⟩|^2 = 1/2`.

3. **Family 3 — `n`-qubit product `U_n^{⊗ n}` (`n ≥ 2`, `p = 1/n`):**
   Passes with probability `(1 - (1 - sqrt(1-δ))/n)^{2n} > 1 - δ = 1 - (3/4)ε > 1 - ε` for all `n ≥ 2` and `ε ∈ (0, 1]` (by weighted AM–GM; see `COUNTEREXAMPLE.md`), while `max |⟨f, e^{iφ} V⟩|^2 = (1 - 1/n)^{n-1} → e^{-1} ≈ 0.368`.

**Scope remark (honest disclosure):** Conjecture 6.10, Definition 6.8, and Proposition 6.9 all explicitly quantify over *"a unitary operator `f`"* (not restricted to involutions `f^2 = I`), and Section 6 opens by stating the tests target arbitrary unitary operators. All three counterexample families above are non-involution unitaries (`f^2 ≠ I`); whether Conjecture 6.10 holds when additionally restricted to *quantum boolean functions* (`f^2 = I`, `f† = f`) is **not** settled here.

## Dedup & Novelty Log (UTC `2026-12-24T12:11Z`)

- `ls targets | grep -iE 'montanaro|osborne|cjtcs2010\.001|0810\.2435'`: only unrelated `montanaro-0712.1446-wuc-vs-wuq` and `montanaro-0909.3392-fourier-folding` (`0` hits on `cjtcs.2010.001` / `0810.2435`).
- `grep` `INDEX.md` / `RESULTS.md` for `0810.2435` / `cjtcs.2010.001`: `0` hits.
- `tools/isitsolved_watch.py query --no-fail`: `cjtcs.2010.001={}`, `0810.2435={}`, `Montanaro={}`, `Osborne={}`, `dictator` unrelated (`IIS-C-1743`).
- `tools/novelty_grep.py`: `0` relevant hits (`trureturing` mentions state verification; unrelated Osborne entry).
- `OCv2` (`10.4086/cjtcs.2010.001`, `10.48550/arXiv.0810.2435`): `404`. `HAL`: `0` relevant hits. `arXiv API`: `0` hits on `all:"delta-swap" OR all:"quantum Hastad" OR (all:"0810.2435" AND all:dictator)`. `search_web` (4 queries): `0` prior disproofs.
- API limits at harvest time (disclosed for Gate 2/3): `S2` returned `HTTP 429`, `OpenAlex` `$0` until `2026-12-25T04:40Z`, `DataCite` timed out (15s), `Crossref` skipped (intermittent `429`).
- Both `cj10-01-1.pdf` VoR (p. 16) and `arXiv:0810.2435v5` (`qboolean_arxiv_resubmit.tex:1040-1045`) verified verbatim.
- **Gate 1 (`check-1`, `#1128`):** **PASS** (`notes/check-check-1.md`; `#1123` HOLD items + nits patched, `verify.py` exit `0`, `ALL_CHECKS_PASSED`).
- **Gate 2 (`watch-2`, `#1124` — excluded from Gate 3):** **PASS** (`notes/novelty-gate2-watch-2.md`; `S2=100`, `OCv2=200`, `CR=36`, `DC=0`, `15` OA citers scanned clean, `1310.2035` & `2207.05898` confirm unproved).
