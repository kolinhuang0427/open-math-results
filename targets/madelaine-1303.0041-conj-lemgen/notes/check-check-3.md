# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/madelaine-1303.0041-conj-lemgen/`  
**Verdict:** **PASS** (zero gaps, zero typos found)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim Check (`tools/.arxiv_cache/eprint/1303.0041/`)

- **Conjecture `lem:gen` (`CSRcycles_final-ext.tex` L351–354):** Exact verbatim match.
- **Definition of `\mathcal{E}_m` (`CSRcycles_final-ext.tex` L193):** Exact match.
- **Figures inspected visually (`surhomcref4.pdf`, `surhomcref56.pdf`):** Confirmed verbatim:
  - `\mathcal{E}_4` (`17` vertices): 4 copies of reflexive `C_4`, `y = 3` (0-idx `2 = q`), `x` at path length `1` (`m/2 - 1`) from `1` (0-idx `0`), inter-copy edges `k -> {k, k+1}` mod 4.
  - `\mathcal{E}_5` (`27` vertices): 5-cycle, `y = 4` (0-idx `3 = q+1`), `p_0` makes triangle with `1, 2` (0-idx `0, 1`), `x` at path length `1` (`(m-3)/2`) from `p_0`.
  - `\mathcal{E}_6` (`38` vertices): 6-cycle, `y = 4` (0-idx `3 = q`), `x` at path length `2` (`m/2 - 1`) from `1` (0-idx `0`).
- **Orientation remark (`PROOF.md` L14):** Verified exact automorphisms `k -> -k (mod m)` (even `m`, fixing `0` and `q`) and `k -> 1 - k (mod m)` (odd `m`, fixing `{0, 1}` and `q + 1`) mapping `k -> {k, k-1}` onto `k -> {k, k+1}`.
- **Coverage note:** Verified locally against `arXiv:1303.0041v1` (`CSRcycles_final-ext.tex` + embedded PDFs); LNCS *CSR 2013* proceedings PDF not inspected here.

## 2. Independent Zero-Float Script (`notes/check-check-3.py`)

Written strictly from `CSRcycles_final-ext.tex` and `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int` arithmetic (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

1. **Vertex counts vs figures:** Confirmed `|V(E_4)|=17`, `|V(E_5)|=27`, `|V(E_6)|=38`.
2. **Exhaustive checks (`m = 4, 5, 6`, both inter-copy orientations `shift_dir = +1, -1`, all non-surjective homomorphisms and all `(i, j) in [m]^2`):**
   - `m = 4`: `76` non-surj homs -> `2,432` exact extensions verified (**PASS**).
   - `m = 5`: `255` non-surj homs -> `12,750` exact extensions verified (**PASS**).
   - `m = 6`: `846` non-surj homs -> `60,912` exact extensions verified (**PASS**).
   - (Total exhaustive: **`76,094`** exact extensions; every edge, self-loop, copy `m-1` label, `x`, and `y` checked.)
3. **Stress checks (`m = 7, 8, 9, 10, 11, 12, 13, 14, 15, 20, 21`, both orientations, 17 extremal + random non-surj homs x 6 adversarial/random `(i, j)` pairs = `204` each):**
   - `m = 7..11`: `1,020` exact extensions verified (**PASS**).
   - `m = 12..15, 20, 21`: `1,224` exact extensions verified (**PASS**).
   - (**Total independent exact extensions verified: `78,338`** — zero failures.)
   *(Note: initial full run of `check-check-3.py` completed `m=4..11` in ~60s and was stopped/finished cleanly on `m=12..21` using the exact same module functions.)*

## 3. Line-by-Line Audit of `PROOF.md`

- **L23–27 (lifting notation & `g \prec h`):** Sound (`|\tilde{u}-\tilde{v}| \le 1` implies `\pi(\tilde{u}) \sim \pi(\tilde{v})`; self-loops automatic).
- **L29–41 (Lemma 1 clamping step):** Sound. Clamp preserves `t <= t' <= t+1`, and all 3 cases (`\ell <= h(k) <= u`, `h(k) = \ell-1`, `h(k) = u+1`) verify `g \prec h`.
- **L43–50 (Lemma 2 collapsing to constant):** Sound (`s=0` forces `\mu=M=c`; `s>=1` checks `u-(s-1) <= c <= \ell+(s-1)` identically).
- **L52–58 (Lemma 3 expanding from constant):** Sound (`w_r(k) = z_{t-r}(-k)` correctly maps `z_{t-r-1} \prec z_{t-r}` at `k'=-k-1` to `|w_r(k)-w_{r+1}(k+1)| \le 1`).
- **L60–91 (Main construction):**
  - Step 1 (`I_a` size `m-1`, `|u-v| <= m-2 < m-1` since `m >= 4`): exact.
  - Step 2 (`s = ceil((M-\mu)/2) <= floor((m-1)/2)`, `t = m-1-s >= q >= 2`, `M-s <= c <= \mu+s` for integer `c = floor((\mu+M)/2)`): exact.
  - Step 3 (`|J| = 2q+1 >= m`; Case 1 even `m=2q >= 4`: `\tilde{i}' in J` avoids `i+q` so `d <= q-1`, path `p_0..p_{q-1}` valid; Case 2 odd `m=2q+1 >= 5`: `g_0 \equiv \tilde{j}`, diam `q` gives `d <= q`, `p_0` adjacent to `j` so triangle `(p_0, 0, 1)` valid, `p_{q-1} = i`): exact.
  - Step 4 (concatenation `w_0 \prec ... \prec w_t = z_0 \prec ... \prec z_s`, length `t+s+1 = m`, handles `s=0` seamlessly): exact.

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/madelaine-1303.0041-conj-lemgen/verify.py` -> **exit 0, `PASS (83762 exact graph-homomorphism extensions verified)`**.  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`.
