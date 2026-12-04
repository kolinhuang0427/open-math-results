# Gate 1 + Gate 2 Check Report — `targets/garcia-marco-1607.05420-affine-powers-bitsize/` (`check-1`)

**Verdict: PASS** (`0` blocking mathematical, primary-source, or verifier defects; `2` tiny non-blocking exposition nits `N1–N2`).

## 1. Gate 1 — Primary Source Audit
Verified verbatim against `tools/.arxiv_cache/eprint/1607.05420/main.tex` (Ignacio García-Marco, Pascal Koiran, Timothée Pecatte, *Reconstruction Algorithms for Sums of Affine Powers*, `arXiv:1607.05420v3`, §1.3 `L386–404` `Question \ref{questinputoutput}`, and §3 `L1432–1464` `Proposition \ref{polyoutput}`; *ISSAC 2017* `DOI:10.1145/3087604.3087605`; *J. Symbolic Comput.* 98, 2020, `DOI:10.1016/j.jsc.2019.07.015`):
- **Verbatim question & output bit size (`L386–404, L1432–1433`):** Exact match to [`TARGET.md`](../TARGET.md).
- **Computational equivalence (`L399–404` & `Proposition \ref{polyoutput}` `L1442–1464`):** Affirmative polynomial bound on $\max_i (1 + \log_2(1+|a_i|))$ and $\max_i (1 + \log_2(1+|\alpha_i|))$ in dense size $S$ directly implies polynomial-time complexity in input size for `Theorem \ref{diffnodesimproved}`.
- **Gate 1 novelty receipt (`TARGET.md L50–56`):** Documents `novelty_grep.py`, `isitsolved_watch.py`, *ISSAC 2017* / *JSC 2020* VoR checks, OpenCitations / Crossref / OpenAlex / Semantic Scholar / Pecatte 2018 PhD / Koiran–Saha 2023, and discloses unindexed unpublished manuscripts.

## 2. Gate 2 — Mathematical Proof Audit (`PROOF.md` `L1–165`)
- **Lemma 1 (`L17–24`, Wronskian nonvanishing & multiplicity):** Induction over $\CC(x)$ + column-1 addition bound $\mult{a}{f} \le n - 1 + \mult{a}{\Wr}$ is sound.
- **Lemma 2 (`L26–38`, Factorized Wronskian & degree gap):**
  - Part (1): factoring $(x - b_j)^{d_j - p + 1}$ with $\deg(R_{i,j}) \le \deg(R_j)$ leaves $\deg(H) \le \sum (\deg(R_j) + p - 1) - \binom{p}{2}$; sound.
  - Part (2): Cramer's rule + multiplicity comparison at $a_1 \ne a_2$ yields $k + l > \sqrt{2(d + 1)}$. *(Non-blocking nit `N1`, `L36–37`: when $d < p - 1$, $(x - a_2)^{d - (p - 1)}$ is not a polynomial factor, though the target inequality $d \le \binom{p}{2} + p - 1$ holds trivially since $d < p - 1 \le \binom{p}{2} + p - 1$.)*
- **Lemma 3 (`L40–55`, SDE dimension, existence, large-exponent capture):** Dimension $\le k$ via evaluation at $x_0$ (`L47`), existence via $(D+1) \times N$ linear system of rank $\le 2t^2 < t(2t+1) = N$ (`L49`), and large-exponent capture for $e_i \ge \lceil 5t^2/2 \rceil$ via Lemma 2(1) bound $\frac{5t^2 - 3t - 2}{2} < \frac{5t^2}{2}$ (`L51–55`) are sound.
- **Lemma 4 (`L57–70`, Degree, term-count, exponent bounds):** $n_i = 0$ for $i \le 10$ ($e_s \ge 11$), $(3(e+1)/4)^{1/3} \le ((e+1)/2)^{1/2} \iff e + 1 \ge 9/2$, sub-sum linear independence, $e_1 < d + s^2/2$, $d > s^3 \ge 11$, $e_1 < 2d$, and $S \ge d + 1 \ge 12$ all hold.
- **Lemma 5 (`L78–96`, Node bound via SDE & Hadamard):** Hadamard bound on $r \times r$ minor + root-bound on $h_u(a_i) = 0$ gives $1 + |a_i| \le 2^{A_{\exp}}$ for $e_i \ge L$ ($A_{\exp} = NB + 3Nt\lambda + 6N\lambda$).
- **Lemma 6 (`L98–135`, Greedy additive block peeling):** Gap identity `16(m+1)^3 - m(m+1)(2m+1) = 14(m+1)^3 + (m+1)(3m+2)` guarantees block peel above $L$, full column rank of $W_u$ via Lemma 2(2), Hadamard $|\alpha_i|$ and $1 + C_U \le 2^{B'}$, and termination bounds $t' < 1.3 t^{2/3}$ ($t'=0$ for $t \in \{1,2\}$), $E' < 3t^2$, $B' \le 100 t^4 E B$.
- **Main Theorem (`L141–165`, $O(\log \log s)$ stage contraction):** $T \le 2 + \frac{\ln \ln s_0}{\ln(3/2)}$, $\prod_{k=1}^T 900 s_{k-1}^{14/3} \le 36000^T s_0^{14}$, and $B_{T+1} \le 2.6 \times 10^{11} d^{17} B_0 < 2^{39} \cdot \frac{13}{12} S^{18} < 2^{40} S^{18}$. *(Non-blocking nit `N2`, `L165`: `1 + \log_2(1 + |\alpha_i|) \le 1 + B_{T+1} < 2^{40} S^{18}` holds directly from $2.6 \times 10^{11} < 2^{38} \implies B_{T+1} < \frac{13}{12} \cdot 2^{38} S^{18} < 2^{39} S^{18}$, without needing $A_{\exp,k} \le B_{k+1} - 1$ for $\alpha_i$.)*

## 3. Independent Blind Verification (`notes/indep_check_check-1.py`)
Written and executed BEFORE reading `verify.py` (`PYTHONDONTWRITEBYTECODE=1`):
- Command: `PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/garcia-marco-1607.05420-affine-powers-bitsize/notes/indep_check_check-1.py`
- Output:
  - `[1/4]` `Lemmas 1, 2, 3, 5 verified on all concrete integer polynomials PASS` (exact `Fraction` RREF nullspace, Wronskian det, SDE identity, large-exponent capture, Hadamard bound)
  - `[2/4]` `Concrete & cancellation Lemma 6 peeling PASS` (greedy block peeling, $W_u$ recovery, multi-stage `s=3,4`, and top-degree cancellation `deg(f)=169 < 170=e_1`)
  - `[3/4]` `All exact integer bounds & stage recurrences verified across 10004 values of s_0 PASS` (all Lemma 4–6 & Section 3 cross-multiplied integer inequalities + exact stage simulation for $s_0 \in [1..10000] \cup \{5\cdot 10^4, 10^5, 5\cdot 10^5, 10^6\}$)
  - `[4/4]` `Output bit-size bound O(S^19) PASS`
  - `ALL INDEPENDENT CHECKS PASSED (8551108041 ns)` (`8.75 real`, `20,594,688` B max RSS, exit `0`)
- AST check: `lines= 499 floats= [] divs= [] random= []`

## 4. Target Verifier Audit (`verify.py`)
- Read [`verify.py`](../verify.py) (`L1–520`). Pure exact-integer Bareiss/Cramer verifier (`Suite 0` integer inequalities `s, e in [1..2000]`, `Suite 1` 6 end-to-end instances including cancellation & multi-stage `s=3`, `Suite 2` AST check).
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/garcia-marco-1607.05420-affine-powers-bitsize/verify.py`
- Output:
  - `Suite 0 PASS: exact integer inequalities verified across s in [1,2000], e in [11,2000].`
  - `Suite 1 PASS: all end-to-end exact SDE + peeling + bound checks succeeded.` (`6` instances, `1–2` stages)
  - `Suite 2 PASS: AST clean (floats=[], divs=[], float_calls=[], random=[]).`
  - `PASS: all verification suites succeeded (Suites 0-2).` (`0.97 real`, `23,937,024` B max RSS, exit `0`)
- AST check: `lines= 520 floats= [] divs= [] random= []`
