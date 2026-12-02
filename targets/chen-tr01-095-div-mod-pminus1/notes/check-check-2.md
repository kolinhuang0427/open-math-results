# Independent Gate 1 + Gate 2 Check (`check-2`): `chen-tr01-095-div-mod-pminus1`

**Verdict:** **PASS**

## Gate 1: Primary-Source & Novelty Audit

1. **Primary source & specialist audit (`notes/watch-5-prior-art.md`, `notes/novelty-gate2-watch-6.md`, `TARGET.md`):**
   - Verified `watch-5-prior-art.md` (`#2321`) and `novelty-gate2-watch-6.md` confirm exact verbatim fidelity against `ECCC TR01-095` (posted Dec 5, 2001, `0` revisions; Section 7 Bullet 2 p. 10, Corollary 21, Theorems 5/6/9/18/20/22, Appendix A.6) and published *MFCS 2003* LNCS **2747** metadata (`doi:10.1007/978-3-540-45138-9_27`, public abstract matching; paywalled Springer VoR PDF disclosed).
   - Ran `.venv/bin/python tools/isitsolved_watch.py query "TR01-095"` (`counts={}`), `.venv/bin/python tools/novelty_grep.py "TR01-095" ...` (`0` hits across `2,407` files), and verified prior-art clearance through Dec 2026 (including Allender 2004 survey and Samir Datta 2004 PhD thesis `§6.6 Div`).

## Gate 2: Line-by-Line Mathematical Proof Audit (`PROOF.md` `L1–94`)

- **Theorem 1 & $p=2$ Remark (`PROOF.md L9–11`):** Cleanly handles $p=2$ ($\mathrm{MOD}\; 1 \equiv 1 \in \mathrm{AC}^0 \subseteq \mathrm{AC}^0[2m]$) and states prime $p \ge 2$ explicitly in agreement with Theorem 18 and Proof A.6 of `TR01-095`.
- **Steps 1–4 (`PROOF.md L19–64`):**
  - Primitive root $b \in \{2,\dots,p-1\}$ gives $g_n(x) = \prod_{i=1}^n (1 + (b-1)x_i) \in \sharp\mathrm{AC}^0[m]$, and closure under division by $p$ yields $r(x) = g(x) - p \lfloor g(x)/p \rfloor \in \mathrm{DiffAC}^0[m]$ taking values in $\{1,\dots,p-1\}$ with $r(x)=1 \iff (p-1) \mid \sum x_i$.
  - $L := \lfloor \log_2(p-1) \rfloor = O_p(1)$ constant; Theorem 22 choose closure gives $h_j(x) = \binom{r(x)}{2^j} \in \mathrm{DiffAC}^0[m]$ (non-negative integer values since $r(x) \ge 1$); Lucas' Theorem mod $2$ gives $(h_j(x) \bmod 2) = \mathrm{bit}_j(r(x))$.
  - Theorem 5 ($\mathrm{LowOrdDiffAC}^0[m] \subseteq \mathrm{AC}^0[2, m]$ for odd $m$, equality for even $m$) + Theorem 9 ($\mathrm{AC}^0[2, m] = \mathrm{AC}^0[2m]$) place all $L+1$ bits $\ell_j$ in $\mathrm{AC}^0[2m]$.
  - Negation via $\mathrm{MOD}\; 2m(\ell_j(x), 1^{2m})$ (or De Morgan propagation on constant-fan-in conjunction) and final $(L+1)$-fan-in AND recognize $r(x)=1$ in $\mathrm{AC}^0[2m]$.
- **Appendix A (`PROOF.md L68–94`):**
  - **A.1:** Normal form (`Theorem 6`) bounds $\mathrm{AMOD}\; m$ outputs in $\{0,1\}$ so $\binom{g}{r}=0$ for $r \ge 2$; sum-gate Vandermonde convolution and product-gate strict contiguous prefix-refinement chains $\mathcal{T}_r$ (with $u=0$ pre-split factor $g_i^{|\pi_0|} = g_i^1$ correctly handling $g_i=0$ too) keep depth $O(1)$ and size polynomial for fixed $k$.
  - **A.2:** Signed Vandermonde identity $\binom{f_1 - f_2}{k} = \sum_{a=0}^k (-1)^{k-a} \binom{f_1}{a}\binom{f_2+k-a-1}{k-a}$ splits cleanly into $P - Q \in \mathrm{DiffAC}^0[m]$.
- **Blocking defects found:** `0`.

## Independent & Target Verification Execution

1. **Blind independent verification (`notes/indep_check_check-2.py`):**
   - Written from `PROOF.md` and `TARGET.md` before reading `verify.py`.
   - Command: `.venv/bin/python -u targets/chen-tr01-095-div-mod-pminus1/notes/indep_check_check-2.py` -> `exit 0` (`ALL INDEPENDENT CHECKS PASSED.`), `0.17s` real, `18,923,520` bytes (`~18.0 MiB`) max RSS.
   - AST check: `floats=[] divs=[] floordivs=[] float_calls=[] random=[]`.
   - Verified: Steps 1–4 across $p=2$ and odd primes $3..31$ ($m=1..4$, Boolean cubes + weight sweeps via pure shift-based `int_divmod`); bottom-up AST/circuit evaluation of Appendix A.1 (`INPUT`, `CONST`, `SUM`, `PROD`, normal-form `AMOD_3`, zero-factor cases); Appendix A.2 signed Vandermonde (`k=1..6, u,v=0..11`); and `AC^0[2, m] = AC^0[2m]` padding (`m=1..12`).
2. **Target script verification (`verify.py`):**
   - Read in full (`L1–331`).
   - Command: `.venv/bin/python -u targets/chen-tr01-095-div-mod-pminus1/verify.py` -> `exit 0` (`ALL VERIFICATION SUITES PASS`: Suites `0–3`), `0.74s` real, `21,544,960` bytes (`~20.5 MiB`) max RSS.
   - AST check: `floats=[] divs=[] floordivs=[85, 107, 135, 155] float_calls=[] random=[]`.
