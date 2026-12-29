# Gate 1 Independent Check Report — `check-3` (`petrosyan-1608.00904-wdef-power2`)

- **Verdict:** **`PASS`** (strict `CHARTER.md` L15 compliant: explicit counterexample at $q = 2 \in \mathbb{Z}_+$ under both $\{0,1,2,\dots\}$ and $\{1,2,\dots\}$ conventions completely disproves the universally quantified conjecture $W_{\mathrm{def}}(K_{2^{q+1}+1}) = 3 \cdot 2^q$).

## 1. Primary-Source Statement & Citation Match

- **Fetched independently:** `tools/arxiv_fetch.py {abs,eprint} 1608.00904` → `v1` (2 Aug 2016, 208 KB), `v2` (29 Jan 2017, 206 KB); cached `1608.00904.src` (`211220` bytes, SHA-256 `7264c5db6e2e93d847c8af98e561ba0bafbcca9f23943167929523cffd610ff4` matches `TARGET.md` L12).
- **CrossRef `10.1016/j.dam.2017.04.005`:** *Further results on the deficiency of graphs*, *Discrete Applied Mathematics* **226**:117–126, Jul 2017 — exact match with `TARGET.md` L3, L12.
- **Verbatim source check (`main.tex`):**
  - `L830–834` (Conjecture) matches `TARGET.md` L14–18 **verbatim**.
  - `L191–214` (definitions of $\mathrm{def}$, $S(v,\alpha)$, $w_{\mathrm{def}}$, $W_{\mathrm{def}}$) matches `TARGET.md` L20–22 **verbatim**.
  - `L482–487` ($\mathrm{def}(K_{2n+1}) = n$, $w_{\mathrm{def}}(K_{2n+1}) = 3n$), `L495` ($q \in \mathbb{Z}_+$), and `L584–590` (`Theorem 3.1`: $\mathrm{def}(G) \ge (2|E| - (|V|-1)\Delta)/2$, giving $\mathrm{def}(K_9) \ge (72 - 64)/2 = 4$) all match.

## 2. Clean-Room Independent Verification (Written Before Reading `verify.py`)

- **Script:** `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_petrosyan.py`
- **Command:** `.venv/bin/python -B -W error -u .../clean_check_petrosyan.py` → **exit `0`**:
  `CLEAN_ROOM_PETROSYAN_PASS: K_9 proper 13-edge-coloring, def=4, colors=1..13, W_def(K_9)>=13>12`
- Independently transcribed the $9 \times 9$ symmetric matrix from `COUNTEREXAMPLE.md` L26–34 and verified symmetry, zero diagonal, 36 edges, surjectivity onto $\{1,\dots,13\}$ with exact counts `{1:1, 2:2, 3:3, 4:3, 5:4, 6:4, 7:4, 8:4, 9:4, 10:3, 11:2, 12:1, 13:1}`, properness (8 distinct colors per vertex), exact missing colors `{6}, {8}, {12}, {7}` at vertices `1, 2, 5, 6` and empty elsewhere, total deficiency $4 = \mathrm{def}(K_9)$, pendant-edge interval 13-edge-coloring, and $13 > 12 = 3 \cdot 2^2$.

## 3. Author `verify.py` Audit & Run

- **Run:** `.venv/bin/python -B -W error -u targets/petrosyan-1608.00904-wdef-power2/verify.py` → **exit `0`**, `ALL SUITES PASS: W_def(K_9) >= 13 > 12 = 3*2^2`.
- **External AST audit:** `IMPORTS: []`; only exact integer `Pow`/`FloorDiv` (`L10` `2**Q`, `L49` `n*(n-1)//2`, `L81` `2**(Q+1)`, `L83` `N*(N-1)//2`); zero floats, zero `Div`, zero unsafe builtins.

## 4. Optional Non-Blocking Nits

- `TARGET.md` L3/L12 could specify `arXiv:1608.00904v2` (`211220` bytes ≈ `206 KB`, 29 Jan 2017).
- `COUNTEREXAMPLE.md` L48 summarizes the negative controls slightly loosely (`verify.py` L117–128 tests `T+1`, `EXPECTED_DEF-1`, asymmetry, and nonzero diagonal).
