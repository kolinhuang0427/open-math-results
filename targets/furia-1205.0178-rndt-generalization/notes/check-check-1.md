# Gate 1+2 Independent Verification Report — `targets/furia-1205.0178-rndt-generalization/` (`check-1`)

**Pass-2 Verdict: PASS (`0` remaining blocking defects; all Pass-1 fixes `B1`, `B2a`, `B2b`, and `N1` verified)**

## 1. Pass-2 Diff Verification (`PROOF.md` & `notes/lit-check.md`)
Directly verified all Pass-1 fixes in `targets/furia-1205.0178-rndt-generalization/PROOF.md` (`L1–107`) and `notes/lit-check.md` (`L11`):
- **`B1` (`PROOF.md L29` — $n=2$ `RDT_2` witness):** Pass $0$ now requires `"both tapes match 0^* 1 0^* and are identical"` (matching `1205.0178 L829`), which combined with pass $1$ (`0`-prefix before `1` on tape 1 = `0`-suffix after `1` on tape 2) yields exact recognition of $L_{m,m}^{\mathrm{bin}}$.
- **`B2a` (`PROOF.md L64` — `Corollary 2` reversal-bounded reduction):** Added the explicit `0`-reversal initial pass verifying $\mathcal{F}^{\mathrm{bin}} \times \mathcal{F}^{\mathrm{bin}}$, `1` rewind to $(\rhd, \rhd)$ (`2` reversals per head), and simulation of $M \in \mathrm{NFA}(n-1, \infty, r)$ with the $n-3$ $\rhd\lhd$ tapes hardwired into finite state, proving $L_{\forall\neq}^{\mathrm{bin}} \in \mathrm{NFA}(2, \infty, r + 2)$ under the hypothesis $\forall_k W_{n,k} \in \mathrm{NFA}(n-1, \infty, r)$ (closing the gap with `Theorem 1 L16` and `§4`).
- **`B2b` (`PROOF.md L73–74, L81` — Bit-width `bin_b(t)` & tape-2 encoding):** Updated $w = \lceil \log_2 m \rceil + \lceil \log_2(b+1) \rceil + 2$ (noting $\lceil \log_2(b+1) \rceil = \lfloor \log_2 b \rfloor + 1 = b.\mathrm{bit\_length}()$ for $1$-indexed $t \in \{1, \dots, b\}$, matching `verify.py L495, L547`), and added `(all blocks h-encoded and separated by 11)` on `L81`.
- **`N1` (`PROOF.md L53–57` & `notes/lit-check.md L11`):** Added explicit initial $(+1, +1, +1)$ step off $(\rhd, \rhd, \rhd)$, clarified `(one or both)` in Phase 4, and corrected Maria Monks (2010) arXiv ID to `1010.3039`.

## 2. Gate 1 & Core Math Summary
- **Primary source (`tools/.arxiv_cache/eprint/1205.0178/automatic.tex`):** Verbatim match to `L226–237`, `L258–310`, `L711`, `L758`, `L826–829`, `L970–1063`, and `Table 1` (`L1235`).
- **Core proofs:** Total 1-way `DT_3` automaton $D$ (`Lemma 1`), padding to all $n \ge 3$ and $k \in \{1,\dots,n\}$ (`Corollary 2`), $K \times K$ transpose-grid visit bound $(2r+1)(2K-1) < K^2$ (`Lemma 2`), and maximal contiguous visit splicing (`[t_v^{in}, t_v^{out*}]`) yielding $L_{\forall\neq}^{\mathrm{bin}} \notin \bigcup_{r \ge 0} \mathrm{NFA}(2, \infty, r)$ (`§4`) are sound.

## 3. Post-Edit Verification Outputs
- **Target `verify.py` (`574` lines, AST clean `floats=[] divs=[] float_calls=[] random=[]`):**
  `ALL VERIFICATION SUITES PASS: FURIA_1205_0178_RNDT_GENERALIZATION_PASS` (`exit 0`, Suites `0–2`).
- **Blind independent script (`notes/indep_check_check-1.py`, `720` lines, AST clean `floats=[] divs=[] float_calls=[] random=[]`):**
  `ALL INDEPENDENT CHECKS PASSED` (`exit 0`, `[1/3]` `17,496` `DT_3` runs + `n=4, k=2` Corollary 2 padding, `[2/3]` `n=2` `L_{m,m}^{bin}`, `[3/3]` Section 4 transpose-grid DP + `L_tape` + concrete `NFA(2,\infty,2)` splicing + integer crossover `b`).
