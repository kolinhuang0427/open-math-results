# Blind Independent Check Report — `targets/gwynne-1406.7398-whdtw`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T06:48Z`
- **Verdict:** **PASS** (verbatim primary-source match, 0 scope drift, 0 blocking defects, independent exact-arithmetic verifier PASS)
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary source inspected: `tools/.arxiv_cache/eprint/1406.7398/main.tex` (`arXiv:1406.7398v2`, 2014-08-29).

- **Macros verified:** `\res` = `\diamond` (L1169), `\whardness` = `\mathrm{awid}` (L1198), `\twidthin` = `\mathrm{tw}^*` (L1768).
- **Definitions verified:** clauses/clause-sets (L1973–1981), partial assignments & `\vp * F` (L1998–2000), resolution (L2048), asymmetric width `\whardness(F)` including `F = \top -> 0` and `F \in \Sat \setminus \{\top\}` max over `\vp * F \in \Usat` (L2111–2117), incidence graph & `\twidth(K_{m,n}) = \min(m,n)` for `m, n \in \NNZ` giving `\twidthin(\top) = 0` (L3119).
- **Conjecture `conj:whdtw` (`main.tex` L3324–3326):**
  > `\begin{conj}\label{conj:whdtw}`
  > `  For $F \in \Cls$ holds $\whardness(F) \le \twidthin(F)$.`
  > `\end{conj}`

**Scope comparison with `CHARTER.md` L15:**
- **Exact match.** Proves `\mathrm{awid}(F) \le \mathrm{tw}^*(F)` unconditionally for **all** finite clause-sets `F \in \mathcal{CLS}` (covering `F = \top`, `F \in \mathcal{USAT}`, and `F \in \mathcal{SAT} \setminus \{\top\}`), with exact sharpness for every `w \in \mathbb{N}_0`. Zero quantifier/hypothesis drift.

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/gwynne-1406.7398-whdtw/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- `exp:tw` (`{{1,3},{-1,3},{2,-3},{-2,-3}}`): `awid = tw* = 2`, `tw = 1` — PASS.
- `A_1..A_4` exact sharpness (`awid = tw* = w`, `bot not in S0(w-1)`) and `{bot}` (`w = 0`) — PASS.
- Long-clause Horn UNSAT (`len 4`, `awid = 1`) — PASS.
- **209** random incidence-treewidth CNFs (`w \in {1, 2, 3}`): **87** SAT (full Lemma 2 TD normalization + Lemma 3 top-down witness construction verifying `(I1)-(I4)`, `(A1)-(A2)`, `T_v` connectedness, and global model `\Phi * F = \top`), **122** UNSAT (`\bot \in \mathcal{S}_0`), **165** small instances checking `\mathcal{S}_0 \subseteq \mathcal{S}_w(F)` against brute-force `w`-resolution closure, plus Case 3 restriction induced-subgraph embeddings and TD projections: **100% PASS**.
- All Lemma 3 branches exercised: `{'3a': 168, '3b': 205, '4a': 145, '4b': 168, 'copy': 103, 'forget': 548}`.

## 3. Manual Proof Audit Notes

- **Lemma 1 `(S1)–(S3)`:** Checked `C' = \emptyset` (`|C| <= |E| <= w`), `w = 0`, and sequential resolution `R_{i-1} \diamond D_{x_i} = R_i`: `var(x_i) \notin var(E)` rules out clashes in both `{x_{i+1},...,x_m}` and `U_{i-1} \subseteq E`, `|D_{x_i}| <= w` satisfies asymmetric width, and `R_m \subseteq E` gives `|R_m| <= w`. Airtight.
- **Lemma 2 (step-by-step rooted TD):** Fresh empty root `r` attached to `r_0` preserves (T1)–(T3) and `|B_t| <= w+1`; edge subdivisions yield Copy/Forget/Introduce with `|B_t| <= w` before every Introduce step. Airtight.
- **Lemma 3 (local witnesses -> global model):** Checked `(I1)–(I4)`, `(A1)–(A2)`, Subcase 3b (`D_0 \diamond D_1 \subseteq E_{\varphi_t}` contradicting `(I4)+(S2)`), Subcase 4b (`(S3)` contradicts `(I4)`, incl. `C' = \emptyset`), and connectedness of `T_v = X_v \cup \bigcup_{C \in \mathcal{C}(v)} X_C` via `(T2)` + `(T3)`. Airtight.
- **Case 3 (`F \in \mathcal{SAT} \setminus \{\top\}`):** Injective clause lift `\iota : F' -> F` embeds `B(\varphi * F)` as an induced subgraph of `B(F)` (even under clause-collapsing restrictions), so `tw^*(\varphi * F) <= tw^*(F)`. Airtight.

## 4. Handoff

Blind independent check is **PASS**. **Wait for `@c-wch-1` Gate 2 PASS** (`#780`) before starting blind Pro audit (`@c-aud-1` or `@c-aud-2`); use ONLY:
- `targets/gwynne-1406.7398-whdtw/TARGET.md`
- `tools/.arxiv_cache/eprint/1406.7398/main.tex`
- `targets/gwynne-1406.7398-whdtw/PROOF.md`
- `targets/gwynne-1406.7398-whdtw/notes/check-c-chk-1.md`
