# Independent Check Report (`check-3`, `[gate1]`) — `karandikar-1406.0690-interior-fixed-alpha`

- **Verdict:** **PASS** (pure-Flash Gate 1 check per `#1721`; **no Pro audit invoked**). Zero mathematical defects; 1 tiny optional precision nit noted below.

## 1. Primary-Source Verbatim & `CHARTER.md` L15 Check (`arXiv:1406.0690v4`)

Checked against `tools/.arxiv_cache/eprint/1406.0690.src` (`sec-interior.tex`, `sec-basics.tex`, `table-results.tex`), `tools/.arxiv_cache/abs/1406.0690.html` (`v1`: `2014-06-03`, `v4`: `2015-12-01`), and CrossRef:

- **Verbatim match confirmed:** `sec-interior.tex` `L241–245` (open question) & `L283–291` (AFA duality), `sec-basics.tex` `L80–82` & `L106–107`, and `table-results.tex` `L18–24` match `TARGET.md` verbatim.
- **CrossRef verified (2/2):**
  - `10.1016/j.tcs.2015.09.028`: *Theoretical Computer Science* **610**, pp. `91–107`, `2016-01`.
  - `10.1007/978-3-319-09704-6_21`: *DCFS 2014* (*LNCS*), pp. `234–245`, `2014`.
- **Scope (`CHARTER.md` L15):** Completely settles the fixed-alphabet downward-interior half of `L241–245` (`YES`, doubly-exponential $2^{2^{\lfloor\sqrt{n/10}\rfloor-2}}$ for all $n \ge 262{,}440$ and $2^{2^{\Omega(\sqrt{n\ln n})}}$ via Chebyshev over fixed $|\Sigma|=3$), plus the `nAFA(↑L')` corollary (`table-results.tex`), with explicit non-claims for `upint`, `nAFA(↓L)`, `|\Sigma|=2`, and linear inner exponent.

## 2. Proof Audit & Clean-Room Verification

Line-by-line audit of `PROOF.md` — **airtight**:
- **Section 1 (CRT NFA $\mathcal{A}_r$, `L32–85`):** Single accepting initial state $q_0$ with no incoming transitions, $\varepsilon$-free; Components 0 (`6`), 1 (`3`), `2,t` (`2p_t`), `3,t` (`2p_t`), `4,t` (`p_t`) + shared $z_{\mathrm{acc}}$ (`1`, only $a,b$-loops so cannot accept any $w \in B_r$); total $11 + 5\sum_{t=1}^r p_t$ ($=26$ for $r=1$). Exact complement $\Sigma^* \setminus B_r$.
- **Section 2 (Lemmas 1–2 & Fooling Set, `L89–137`):** `aabb` vs `baba` prefix counts $(|p|_a, |p|_b)$ exact (unique odd integer $2t+1$); single-$c$ alignment + modular bounds $1\le i_1,i_2\le M_r-1$, $1\le j_1,j_2\le M_r$ yield exact $u_S c u_{\overline{T}} \in \mathrm{downint}\, L^{(r)} \iff S \subseteq T$; splicing works even with multiple initial states, giving $|Q| \ge 2^{K_r} = 2^{(M_r-1)/2}$.
- **Section 3 (Explicit & Chebyshev bounds, `L141–175`):** State bound $10m^2-10m+11 \le 10m^2 \le n$ ($m\ge 2$); binomial/Legendre bound ($p=2$ absorbed since $s\ge 2$); induction claim $(s+1)^{4(s+1)}\le 2^{s^2}$ ($s\ge 18$), aux $(s+2)^4\le 2^{2s-6}$, $(1+1/k)^k<3$, $n\ge 262{,}440\implies m\ge 162\implies s\ge 18\implies M_r\ge 2^m\implies K_r\ge 2^{m-2}$ all exact. Chebyshev sharpening exact.
- **Section 4 (AFA corollary, `L179–184`):** $\Sigma^* \setminus {\uparrow}(\Sigma^* \setminus L_n) = \mathrm{downint}\, L_n$ exact; zero-state AFA complementation + $2^\ell$ powerset gives $\ell \ge K_r$.

- **Clean-room script (run before reading author `verify.py`):**
  `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_karandikar.py` (pure stdlib, zero floats/div/pow/math) — exit `0`:
  `CLEAN_CHECK_KARANDIKAR: PASS (r=1,2 NFA exact + Lem1/2 + claim s=18..40 + n=262440 M_r=432-bit >= 2^162)`
- **Author `targets/karandikar-1406.0690-interior-fixed-alpha/verify.py` (406 lines):**
  - External `ast.parse` audit: `IMPORTS: ['ast', 'math', "itertools:['combinations', 'product']", "pathlib:['Path']"]`; only exact integer `math.prod`, `math.isqrt`, `math.comb`, `//`, and integer `**` (zero floats/complex/true div).
  - Run `.venv/bin/python -B -W error -u targets/karandikar-1406.0690-interior-fixed-alpha/verify.py` → exit `0`:
    - `AST_BAD: []`
    - `Suite 1 PASS`: `r=1` exhaustive `9841` + `2241` structured; `r=2` `4002` words; `r=3` (`n=86, M=105`) exact.
    - `Suite 2 PASS`: Lemma 1 & 2 exhaustive `M=3,5,7,9` + full `r=2` (`M=15, K=7, 16384` pairs).
    - `Suite 3 PASS`: exact pure-integer inequalities, Legendre bound, `m >= 162 (n >= 262440)`.
    - `Suite 4 PASS`: duality & AFA corollary sanity (`3280` words up to length 7).
    - `ALL SUITES PASS`. Zero cheating/tautologies.

## 3. Optional Non-Blocking Precision Nit
- `PROOF.md` L133: optionally add a 1-clause note that $\varepsilon$-NFAs convert to equal-state-count $\varepsilon$-free NFAs (so $|Q| \ge 2^{K_r}$ covers $\varepsilon$-NFAs too).
