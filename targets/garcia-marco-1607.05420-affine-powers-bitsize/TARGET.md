---
source: "Ignacio García-Marco, Pascal Koiran, and Timothée Pecatte (2016/2017/2020), 'Reconstruction Algorithms for Sums of Affine Powers', arXiv:1607.05420v3 (v1 2016-07-19, v3 2017-10-24; main.tex, §1.3 Future work, Question 1.7 / label questinputoutput, lines 386–404; ISSAC 2017, DOI: 10.1145/3087604.3087605; J. Symbolic Comput. 98, 2020, DOI: 10.1016/j.jsc.2019.07.015)"
status: reported
owner: scout-4
updated: 2026-12-04T17:42:00Z
identifiers:
  - "arXiv:1607.05420"
  - "DOI:10.1145/3087604.3087605"
  - "DOI:10.1016/j.jsc.2019.07.015"
  - "Garcia-Marco-Koiran-Pecatte-2016-Question-1.7"
  - "sums-of-affine-powers-bit-complexity"
---

# Bit Complexity of Sums of Affine Powers (`garcia-marco-1607.05420-affine-powers-bitsize`)

## Exact Verbatim Statement

From Ignacio García-Marco, Pascal Koiran, and Timothée Pecatte (`tools/.arxiv_cache/eprint/1607.05420/main.tex`, §1.3 Future work, lines 386–404; `Question \ref{questinputoutput}`):

```latex
\begin{question}\label{questinputoutput}
We define the dense size of a polynomial $f = \sum_{i=0}^d f_ix^i \in \ZZ[X]$
as $\sum_{i=0}^d [1+\log_2(1+|f_i|)]$.
Assume that $f$ can be written as 	
$$f = \sum_{i = 1}^s \alpha_i (x - a_i)^{e_i}$$ 
with $a_i \in \ZZ$, $\alpha_i \in \ZZ \setminus \{0\}$, 
and that this decomposition satisfies the conditions of Theorem~\ref{diffnodesintro}:  the constants $a_i$ are all distinct, and $n_i \leq  (3i/4)^{1/3} - 1$ for all 
$i \geq 2$, where $n_i$ denotes the number of indices $j$ such that
 $e_j \leq i$.

Is it possible to bound the bit size of the constants $\alpha_i, a_i$ by
a polynomial function of the dense size of $f$ ?
\end{question}
{  As explained at the end of Section~\ref{modcomp}, 
under the same conditions we have a decomposition algorithm that runs 
in time polynomial in the bit size of the {\em output}. It follows that the above question has a positive answer if and only if 
there is a decomposition algorithm that runs in time polynomial 
in the bit size of the input 
(i.e., in time polynomial in the dense size of $f$).}
```

Output bit size is defined in `main.tex` lines 1432–1433 as:
$$\sum_{i=1}^s \bigl[1 + \log_2(1 + |a_i|) + \log_2(1 + |\alpha_i|) + e_i\bigr].$$

## Origin Year & P-vs-NP Connection

- **Origin year:** 2016 (`arXiv:1607.05420v1` submitted 2016-07-19; *ISSAC 2017*, *J. Symbolic Comput.* 98 (2020)).
- **Connection to P vs. NP / VP vs. VNP:** Sums of affine powers $\sum_{i=1}^s \alpha_i (x - a_i)^{e_i}$ form a canonical shallow algebraic circuit / $\Sigma\Lambda\Sigma$ powering model unifying Waring rank and Sparsest Shift reconstruction (cf. Kayal 2012, Giesbrecht–Kaltofen–Lee 2003), used directly via projection lifting in multivariate algebraic circuit reconstruction (§6 of `1607.05420`). While García-Marco–Koiran–Pecatte obtained polynomial bit-complexity when all $e_i > 5s^2/2$ (`Proposition \ref{runningtimebitsizeoperation}`), their general distinct-node reconstruction algorithm (`Theorem \ref{diffnodesimproved}`) proceeds iteratively (`h = f - \tilde{f}`) and was only proven to run in time polynomial in the *output* bit size (`Proposition \ref{polyoutput}`), leaving open whether `h` or $(\alpha_i, a_i)$ can suffer superpolynomial coefficient blowup relative to the *input* dense size of $f$.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-02T08:55Z` – `2026-12-02T11:06Z`
- **Local snapshots (`tools/novelty_grep.py`):** Queried `"1607.05420"`, `"affine powers"`, `"affpow"`, `"Pecatte"`, `"Koiran"`, `"dense size"` across `2,521` files -> `0` entries touching `1607.05420` or `Question \ref{questinputoutput}`.
- **isitsolved (`tools/isitsolved_watch.py query`):** Queried `"1607.05420"`, `"Koiran"`, `"affine"` -> `0` matching claims on `1607.05420`.
- **Literature & citing papers (2016–2026):** Checked *ISSAC 2017* VoR (`10.1145/3087604.3087605`), *J. Symbolic Comput.* 2020 VoR (`10.1016/j.jsc.2019.07.015`), OpenCitations / Crossref / OpenAlex / Semantic Scholar / web search including García-Marco–Koiran–Pecatte (*ISSAC 2018* `10.1145/3208976.3208993`, *J. Complexity* 2018 `10.1016/j.jco.2017.11.002`), Pecatte's 2018 ENS Lyon PhD thesis, and Koiran–Saha (*Comput. Complex.* 2023 `10.1007/s00037-023-00239-8`). None resolve `Question \ref{questinputoutput}`.
- **Not covered:** Unpublished manuscripts not indexed on arXiv/Crossref/OpenCitations/web search as of `2026-12-02T11:06Z`.

## Resolution Summary (Settled: YES)

**YES** — we prove unconditionally in [`PROOF.md`](PROOF.md) that for every polynomial $f \in \ZZ[x]$ satisfying the hypotheses of `Question \ref{questinputoutput}`, the bit size of every $\alpha_i, a_i$ (and the total output bit size) is polynomially bounded in the dense size $S := \operatorname{size}(f)$: specifically,
$$\max_{1 \le i \le s} \log_2(1 + |a_i|), \; \max_{1 \le i \le s} \log_2(1 + |\alpha_i|) \le 2^{40} \cdot S^{18}.$$
By `Proposition \ref{polyoutput}` of `1607.05420`, this immediately resolves the computational complexity equivalence in lines 399–404 affirmatively as well: the distinct-node reconstruction algorithm of `Theorem \ref{diffnodesimproved}` runs in deterministic polynomial time in the dense input bit size of $f$.

## Verification & Audit Receipts

- **Verification scripts:**
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/garcia-marco-1607.05420-affine-powers-bitsize/verify.py` (`553` lines) -> `exit 0`, Suites `0–2` (`PASS: all verification suites succeeded (Suites 0-2).`).
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/garcia-marco-1607.05420-affine-powers-bitsize/notes/indep_check_check-1.py` (`499` lines) -> `exit 0`, `[1/4]–[4/4]` (`ALL INDEPENDENT CHECKS PASSED (5075699375 ns)`).
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/garcia-marco-1607.05420-affine-powers-bitsize/notes/indep_check_check-3.py` (`667` lines) -> `exit 0`, Suites `0–2` (`INDEP_CHECK_3_GARCIA_MARCO_1607_BITSIZE_PASS (2243 ms)`).
- **Audits:**
  - Prior-art & VoR audit (`notes/watch-4-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-1` (`notes/check-check-1.md`), `check-3` (`notes/check-check-3.md`), and blind Pro Gate 3 Pass-2 audit (`notes/audit-attack-5.md`, `attack-5`, `PASS`, `0` blockers, `0` nits) all PASS.
- **Non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed.
