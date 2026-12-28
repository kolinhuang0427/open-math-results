# Independent Check Report (`check-3`, `[gate1]`) — `felsner-0907.1793-distributive-led-sharp-p`

- **Verdict:** **PASS** (pure-Flash Gate 1 check per `#1730`; **no Pro audit invoked**). Zero mathematical defects; 1 tiny non-blocking comment nit noted below.

## 1. Primary-Source Verbatim & `CHARTER.md` L15 Check (`arXiv:0907.1793v1`)

Checked against `tools/.arxiv_cache/eprint/0907.1793.src` (`led_DP.tex`, 801 lines), `tools/.arxiv_cache/abs/0907.1793.html`, and CrossRef:

- **Verbatim match confirmed:** `led_DP.tex` `L75`, `L570–571`, `L778`, and `L780–782` (Open Problem 1) match `TARGET.md` verbatim. `L770` confirms $\mathrm{led}(\mathcal{D}_{\mathbf{P}})$ counts **unordered** reversed pairs, matching `PROOF.md`.
- **CrossRef verified (3/3):**
  - `10.1137/09076653x`: *SIAM J. Discrete Math.* **25**(1), pp. `112–129`, `2011-01`.
  - `10.1016/j.endm.2009.07.051`: *Electron. Notes Discrete Math.* **34**, pp. `313–317`, `2009-08`.
  - `10.1137/0212053`: *SIAM J. Comput.* **12**(4), pp. `777–788`, `1983-11` (Provan–Ball).
- **Scope (`CHARTER.md` L15):** Completely settles Open Problem 1's polynomial-time computability question in the paper's exact poset input model ($\mathbf{P} \mapsto \mathrm{led}(\mathcal{D}_{\mathbf{P}})$, `L75`/`L571`): **`#P`-hard** (even for height-$2$ posets), hence not in `FP` unless `FP = #P` (implies `P = NP`). Explicit non-claims properly disclose the explicit-lattice model (`poly(|D_P|)`), diametral-pair characterization, and `#P`-hardness vs `#P`-completeness.

## 2. Proof Audit & Clean-Room Verification

Line-by-line audit of `PROOF.md` — **airtight**:
- **Section 1 (Upper bound, `L29–76`):** Lemma 1 (Harris/Kleitman $2^d|\mathcal{F}_1\cap\mathcal{F}_2|\ge |\mathcal{F}_1||\mathcal{F}_2|$) exact; class partition $\mathcal{C}_{D,I}$ height-$\le 2$ unique 2-coloring bijection $2^{\mathcal{K}}\leftrightarrow \mathcal{C}_{D,I}$, $d=0,1$ contribute $0$, $d\ge 2$ contributes $\le \frac{1}{2}|\mathcal{F}_1\triangle\mathcal{F}_2| \le 2^{d-2} = \frac{1}{4}|\mathcal{C}_{D,I}|$ unordered reversals; yields $\mathrm{led}(\mathcal{D}_{\mathbf{P}}) \le \frac{a(\mathbf{P})^2-a(\mathbf{P})}{4}$ and $\frac{4^k a(\mathbf{G})^2 - 2^k a(\mathbf{G})}{4}$ for $\mathbf{P}_k(\mathbf{G}) = \mathbf{G} \sqcup A_k$.
- **Section 2 (Lower bound, `L80–115`):** Lemma 2 (revlex order via $\mathrm{key}_\sigma(X)=\sum_{p_j\in X} 2^j$) exact; $\sigma=(c_1,\dots,c_k,\sigma_{\mathbf{G}})$, $\tau=(\sigma_{\mathbf{G}},c_k,\dots,c_1)$ give Case 1 $\frac{(4^k-2^k)(a^2-a)}{4}$ + Case 2 $\frac{(4^k-(k+1)2^k)a}{4}$ = $\frac{4^k a^2 - 2^k a^2 - k 2^k a}{4}$ (exact cancellation of $\pm 4^k a, \pm 2^k a$). *(Case 3 $X\ne Y, S=T$ actually contributes $0$ reversals, matching `revs == lb4 // 4`.)*
- **Section 3 (Exact rounding, `L119–129`):** For $n\ge 1$, $2\le a\le 2^n$, $k=2n+3$: $a^2+ka \le 4^n+(2n+3)2^n < 8\cdot 4^n = 2^k$, giving $a^2-1 < 4\,\mathrm{led}/4^k < a^2$; exact integer ceiling + `isqrt` recovers $a(\mathbf{G})$ in 1 query (output $\le 2(3n+3)$ bits). Height-$2$ bipartite reduction from `#IS` (Provan–Ball 1983) exact.

- **Clean-room script (run before reading author `verify.py`):**
  `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_felsner.py` (pure stdlib, zero floats/div/pow/math) — exit `0`:
  `CLEAN_CHECK_FELSNER: PASS (Harris/Kleitman d<=2 + 5 brute-force led + 5 larger revlex + n=1..30 rounding)`
- **Author `targets/felsner-0907.1793-distributive-led-sharp-p/verify.py` (294 lines):**
  - External `ast.parse` audit: `IMPORTS: ['ast', 'math', "itertools:['permutations']", "pathlib:['Path']"]`; only exact integer `math.isqrt` and `//` (zero floats/complex/true div/pow).
  - Run `.venv/bin/python -B -W error -u targets/felsner-0907.1793-distributive-led-sharp-p/verify.py` → exit `0`:
    - `AST_BAD: []`
    - `Suite 1 PASS`: Lemma 1 (`d=0,1,2`) & $\mathcal{C}_{D,I}$ bijection/upper bound on 6 posets incl. $S_3$, chevron.
    - `Suite 2 PASS`: exact brute-force `led(D_P)` respects sandwich on all 4 small cases.
    - `Suite 3 PASS`: Lemma 2, exact `dist(L'_sig, L'_tau)`, and `k=2n+3` recovery across 17 instances.
    - `Suite 4 PASS`: rounding inequality & recovery for all $n \in [1, 200]$.
    - `ALL SUITES PASS`. Zero cheating/tautologies.

## 3. Tiny Non-Blocking Comment Nit
- `verify.py` L77 comment says `d=0,1,2,3` while L96 checks `d in (0, 1, 2)`.
