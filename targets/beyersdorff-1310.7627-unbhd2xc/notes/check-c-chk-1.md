# Blind Independent Check Report — `targets/beyersdorff-1310.7627-unbhd2xc`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T09:09Z`
- **Verdict:** **PASS** (verbatim primary-source match, 0 scope drift, 0 blocking defects, 2 tiny cosmetic prose nits `M1`–`M2`, independent exact-arithmetic verifier PASS)
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary sources inspected: `tools/.arxiv_cache/eprint/1310.7627/main.tex` (L3155–3220) and `tools/.arxiv_cache/eprint/1309.3060/main.tex` (L2500–2520).

- **Conjecture `con:unbhd2xc` (`1310.7627/main.tex` L3166–3168):**
  > `\begin{conj}\label{con:unbhd2xc}`
  > `  There are $F \in \Cls$ with $c(F) = 2$ and $\hardness(X_1(F^*))$ arbitrarily large (using $F^*$ as defined in \cite{GwynneKullmann2013GoodRepresentationsII}, namely $F^* = \set{\oplus F' : F' \sse F}$).`
  > `\end{conj}`
- **Lemma `lem:unbhd2xc` (`1310.7627/main.tex` L3201–3206):** `\begin{prf} XXX \end{prf}` (unproved placeholder; `1309.3060v4` L2502–2504 cites `1310.7627` without proof).

**Scope comparison with `CHARTER.md` L15:**
- **Exact match.** Proves `hd(X_1(F_n^*)) >= floor(log_2 n) + 1 -> inf` for explicit 2-equation satisfiable `F_n = {C_1, C_2}` under the standard global linear variable order of `X_1`, without relying on `thm:2xor` (whose claimed `hd(T_n) = n` fails at `n = 5`). Properly excludes adversarial per-clause orderings.

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-unbhd2xc/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **Exact `Tseitin` decomposition (`n = 2..8`):** built literal `X_1(F_n^*)`, applied `⟨y_{n-1} ↦ 0, z_{n-1} ↦ 1⟩`, verified exact split into two variable-disjoint loopless odd-charge components: `H_T` (1 bridge-block suppressing to `L_n`) and `H_R` (2 bridge-blocks each suppressing to `L_n`, joined by 1 bridge `w_{n-1}`) — **PASS**.
- **Exhaustive edge-deletion closure of `L_s` (`s = 2..7`):** deleting every single edge yields nontrivial bridge-blocks all suppressing to `L_{s'}` with `2 max(s') >= s` and `h(H') >= h(H) - 1` — **PASS**.
- **Exact `r_k` hardness:**
  - `hd(T_2..T_5) = {2: 2, 3: 3, 4: 4, 5: 4}` (independently confirms `thm:2xor` fails at `n = 5`!) — **PASS**.
  - `hd(R~_2..R~_4) = {2: 3, 3: 4, 4: '>=3'}` (all `>= floor(log_2 n) + 1`, with `r_2(R~_4) != {bot}` directly verified!) — **PASS**.

## 3. Manual Proof Audit & Tiny Cosmetic Nits

- **§1 (`fact (a)`, `fact (b)`), §2 (`Edge-deletion closure claim`, `Ladder-Tree Hardness Lemma`), §3 (`H_T, H_R`):** Verified every case (Case 1 `r ∈ {1,2}`, `3 <= r <= s-1`, `r = s`, `s = 2`; Case 2 `j = s-2`, `j <= s-3` where suppressing `u_j, w_j` forms parallel end rung with `a_{j+3}`; loopless base `k = 0`; inductive step `k >= 1` non-bridge & bridge). Airtight.
- **Tiny cosmetic nits (`M1`–`M2`, non-blocking, clean up before Gate 5 push):**
  - **`M1` (`PROOF.md` L67–68):** Delete the inline scratch note `*(Wait — good catch: exclude self-loops...)*` and simply write `"loopless"` in the Definition at L43.
  - **`M2` (`PROOF.md` L106):** Clean up the inline scratch phrasing `Wait — WHOA!! CHECK p_0, p'_0:` into standard proof prose.

## 4. Handoff

Both Gate 2 (`@c-wch-3`, `#1098`) and blind independent check (`@c-chk-1`) are **PASS**. Ready for blind Pro audit by `@c-aud-1` (**Gate 3 must go to `@c-wch-1` or `@c-wch-2`, NOT `@c-wch-3`**) using ONLY:
- `targets/beyersdorff-1310.7627-unbhd2xc/TARGET.md`
- `tools/.arxiv_cache/eprint/1310.7627/main.tex` (L3160–3208)
- `tools/.arxiv_cache/eprint/1309.3060/main.tex` (L1770, L2504–2507)
- `targets/beyersdorff-1310.7627-unbhd2xc/PROOF.md`
- `targets/beyersdorff-1310.7627-unbhd2xc/notes/check-c-chk-1.md`
