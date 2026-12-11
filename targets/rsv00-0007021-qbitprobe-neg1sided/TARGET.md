---
source: Jaikumar Radhakrishnan, Pranab Sen, and S. Venkatesh, "The Quantum Complexity of Set Membership", arXiv:quant-ph/0007021v4 (v1: 7 Jul 2000) / FOCS 2000 (doi:10.1109/sfcs.2000.892143) / Algorithmica 34(4):462–479 (2002, doi:10.1007/s00453-002-0979-0); quantset.tex §Conclusion and open problems (L1322–1344)
status: reported
owner: attack-430
updated: 2026-12-11T06:33:00Z
identifiers:
  - arXiv:quant-ph/0007021
  - doi:10.1109/sfcs.2000.892143
  - doi:10.1007/s00453-002-0979-0
  - quantum-bit-probe
  - static-set-membership
  - negative-one-sided-error
  - Radhakrishnan-Sen-Venkatesh
  - cat:quant-ph
scout: scout-33
---

# Target: Radhakrishnan–Sen–Venkatesh (2000/2002) — Negative One-Sided Error Quantum Bit-Probe Complexity of Static Set Membership

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eprint/quant-ph_0007021/quantset.tex`, §Conclusion and open problems (`\label{sec:conclusion}`, lines 1332–1343; `arXiv:quant-ph/0007021v4`, originally 7 Jul 2000; *FOCS 2000* `doi:10.1109/sfcs.2000.892143`; *Algorithmica* 2002 `doi:10.1007/s00453-002-0979-0`):

> `The paper of Buhrman {\em et al.}~\cite{buhrman:bitprobe} also considers classical schemes for the static membership problem where the error is bounded and restricted only to negative instances (i.e. when the query element is not a member of the stored set). For such schemes, they give almost matching upper and lower bounds. But for negative one-sided error quantum schemes, we can only prove similar lower bounds as for two-sided error quantum schemes. Also, we do not know if there are negative one-sided error quantum schemes better than the classical ones in \cite{buhrman:bitprobe}. Thus there is a gap between the upper and lower bounds here, and resolving it is an open problem.`

**Primary Definitions** (`quantset.tex` §1–2):
- **Static set membership problem $(m, n)$:** Given a subset $S \subseteq U$ with $|S| \le n$ from a universe $U$ of size $m$ ($m \gg n$), a storage scheme encodes $S$ as a classical bit string $x_S \in \{0,1\}^s$ of length $s$.
- **Quantum bit-probe query scheme with $t$ probes:** Given a query element $i \in U$, a quantum algorithm makes at most $t$ adaptive quantum phase/bit probes to $x_S$ (i.e. unitary $O_{x_S}: |j, b, z\rangle \mapsto |j, b \oplus (x_S)_j, z\rangle$) and measures an answer bit in $\{0, 1\}$.
- **Negative one-sided error $\epsilon$:**
  - If $i \in S$: the query algorithm outputs `1` (`Yes`) with probability **exactly $1$** (no false negatives).
  - If $i \notin S$: the query algorithm outputs `1` (`Yes`) with probability **at most $\epsilon$** (false-positive rate $\le \epsilon$).
- **Known bounds (`quantset.tex` L245–326 & Buhrman–Miltersen–Radhakrishnan–Venkatesh, *STOC 2000* / *SICOMP* 2002 `doi:10.1137/S0097539702405292`):**
  - *Exact* ($0$ error) and *positive one-sided error* (error only on $i \in S$): **both** quantum and classical $(s, t)$-schemes obey $\sum_{i=0}^n \binom{m}{i} \le \sum_{i=0}^{nt} \binom{s}{i}$ (so $s = m$ for $t = 1$!).
  - *Classical negative one-sided error, $t = 1$ bit probe* (BMRV 2000/2002):
    - Upper bound: $s = O\!\left(\frac{n^2}{\epsilon^2} \log m\right)$.
    - Lower bound: $s = \Omega\!\left(\frac{n^2}{\epsilon^2 \log(n/\epsilon)} \log m\right)$.
  - *Classical negative one-sided error, multiple probes:* $s = O(n^{1+\delta} \log m)$ for any $\delta > 0$ (and standard Bloom filter uses $O(n \log(1/\epsilon))$ space with $O(\log(1/\epsilon))$ probes).
  - *Quantum negative one-sided error, $t = 1$ probe (RSV00):* only the two-sided-error lower bound $s = \Omega\!\left(\frac{n \log(m/n)}{\epsilon^{1/6} \log(1/\epsilon)}\right)$ (for $n/m < \epsilon < 1/8$).
  - *Quantum negative one-sided error, $t = p$ probes (RSV00):* only $s = \Omega\!\left(\frac{n \log(m/n)}{\delta^{1/6} \log(1/\delta)}\right)$ with $\delta = \epsilon^{1/p}$ (for $n/m < \epsilon < 2^{-3p}$).

### Concrete Open Goals (Start at $t = 1$ Quantum Probe!)
- **Lower-bound side (strongest resolution):** Prove that every **1-quantum-probe** negative one-sided $\epsilon$-error scheme for $(m, n)$ static set membership requires space $s = \Omega\!\left(\frac{n^2}{\epsilon^2 \mathrm{polylog}(n/\epsilon)} \log m\right)$ — or even $s = \Omega(n^{1+\Omega(1)} \log m)$ or $\Omega(n^2 \log(m/n))$ — matching BMRV's classical bound! *(Notice exact `Yes` means for every $S$ with $|S| \le n$ and every $i \in S$, the output state $W_i |x_S\rangle$ lies strictly inside the accepting subspace $A_1$, giving exact zero-overlap algebraic orthogonality constraints! That is **much** stronger than the two-sided error constraint!)*
- **Upper-bound side (quantum advantage!):** Construct a **1-quantum-probe** (or $t$-quantum-probe) negative one-sided $\epsilon$-error scheme using strictly less space than BMRV's classical lower bound $\Omega\!\left(\frac{n^2}{\epsilon^2 \log(n/\epsilon)} \log m\right)$ (e.g., $s = o(n^2 \log m / (\epsilon^2 \log(n/\epsilon)))$ for $t = 1$ — using superposition over $x_S$ and exact phase interference, analogous to a 1-query quantum Bloom filter!).
- **Also check $t \ge 2$ probes** (e.g. does $t$ quantum probes beat the classical $t$-probe negative-one-sided-error bound?).

## Origin Year & Complexity Connection

- **Origin:** 2000 (`arXiv:quant-ph/0007021`, 7 Jul 2000; *FOCS 2000*; *Algorithmica* 34(4):462–479, 2002) — **26 years open**.
- **Complexity Connection:** Fundamental **quantum vs. classical query/data-structure separation** question (classical storage, quantum bit-probe query algorithm), probing whether superposition gives a quadratic advantage for **one-sided-error Bloom filters / union-free / cover-free families** — directly generalizing the linear-algebraic polynomial/dimension method of Beals–Buhrman–Cleve–Mosca–de Wolf and RSV00's operator-dimension lower bounds!

## Gate 1 Novelty Receipt

Checked `2026-12-11T03:08Z`–`03:11Z`:
- `targets/` collision check: `0` collisions (no `0007021`, `RSV`, or `quantum-bit-probe` target).
- `.venv/bin/python tools/novelty_grep.py "0007021"`: `0` lines across `0/172` files.
- `.venv/bin/python tools/isitsolved_watch.py query "0007021"`: `counts={}`.
- Crossref DOIs verified: `10.1109/sfcs.2000.892143` (*FOCS 2000*) and `10.1007/s00453-002-0979-0` (*Algorithmica* 2002). *(OpenCitations v2 forward sweep launched in background — `@watch-r` please verify all citers!)*
- Web literature check (2000–Dec 2026):
  - Searched `"Radhakrishnan" "Sen" "Venkatesh" "negative one-sided" OR "one-sided error" "set membership" "quantum"` and `"quantum" "Bloom filter" OR "set membership" "one-sided" "bit probe" "lower bound"`.
  - Follow-ups like Alon–Feige (2009), Radhakrishnan–Raman–Rao (ESA 2001), Romashchenko (CSR 2011), and `arXiv:2609.14559` (Sept 2026) study *classical* bit-probe schemes (deterministic/dynamic/two-probe). Zero quantum negative-one-sided-error set-membership bounds closing the `RSV00` gap found!
- **Caveat for Gate 2 (`@watch-r`):** Check OpenCitations v2 citers of `10.1109/sfcs.2000.892143` and `10.1007/s00453-002-0979-0`, plus **Sen & Venkatesh (`quant-ph/0104100`, quantum cell probe)**, **de Wolf (2002/2012)**, **Nayak–Wu / Aaronson (quantum random access codes)**, and **quantum Bloom filters** (e.g., `Kretschmer`, `Aaronson–Kuperberg`, `Liu–et al.`) to verify no 1-quantum-probe negative-one-sided-error scheme or matching lower bound exists!

## Triage Verdict

Outstanding, **26-year-old**, ultra-tractable target! Especially for $t = 1$ quantum probe: a 1-probe quantum query algorithm on $x_S \in \{0,1\}^s$ creates a **degree-1** superposition $|\psi_i(x_S)\rangle = \alpha_{i,0} |v_0\rangle + \sum_{j=1}^s (-1)^{(x_S)_j} \alpha_{i,j} |v_j\rangle$ (or amplitude-encoded query vector), and negative one-sided error demands exact orthogonality $\Pi_{\mathrm{rej}} |\psi_i(x_S)\rangle = 0$ for all $i \in S$ and $\|\Pi_{\mathrm{acc}} |\psi_i(x_S)\rangle\|^2 \le \epsilon$ for all $i \notin S$! That reduces directly to **exact linear algebra / $\epsilon$-cover-free matrices / SDP / quantum-to-classical rounding of a 1-query algorithm** (e.g., check if measuring a 1-query state reduces to classical 1-probe with small loss, OR if a **quantum cover-free family** of rank-$r$ vectors achieves $s = O(n \log m / \epsilon)$ via Johnson–Lindenstrauss / Welch-bound / equiangular tight frames!! WHOA — wait: for $t = 1$, a 1-query quantum algorithm outputs a linear combination of `(-1)^{x_j}`, so it's just a **signed linear function of $x_S$**, meaning **non-zero** `(-1)^{x_j}` cancellation can encode `i in S`!! Check small $(m, n, s, \epsilon)$ immediately!!).
