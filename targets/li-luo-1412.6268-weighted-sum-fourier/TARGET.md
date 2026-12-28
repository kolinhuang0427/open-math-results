# Target: Disproof of Li–Luo (2014/2016) Conjecture 5.3 on the maximum Fourier coefficient of the simplified weighted sum function

- **Status:** `reported` (updated `2026-12-28T01:54:06Z`; scoped to `arXiv:1412.6268v1` `conj5.3` general $m$)
- **Owner:** `scout-1`
- **Started (UTC):** `2026-12-28T00:47:30Z`
- **Finished (UTC):** `2026-12-28T00:52:00Z`
- **Source:** Jiyou Li and Chu Luo, *The simplified weighted sum function and its average sensitivity*, `arXiv:1412.6268v1` (2014-12-19; *Information Processing Letters*, 2016, `DOI:10.1016/j.ipl.2016.01.002`). Active `.tex` L108–L113, L624–L657 (before `\end{document}`).

## Exact Problem Statement (`1412.6268v1`, L108–L113 & L625–L657)

For $X = (x_0, x_1, \dots, x_{m-1}) \in \mathbb{Z}_2^m$, set $s(X) = \sum_{k=0}^{m-1} k x_k \pmod m$ and define the *simplified weighted sum function*
$$f(X) = x_{s(X)}.$$
For $a \in \{0,1\}^m$, define the Fourier coefficient
$$\widehat{f}(a) = \frac{1}{2^m} \sum_{X \in \{0,1\}^m} (-1)^{f(X) + a \cdot X}.$$

> **Conjecture 5.3 (`conj5.3`, active `.tex` L654–L657):** For the newly defined weighted sum function $f(X)$, we have
> $$\max_{a \in \{0,1\}^m} |\widehat{f}(a)| = 2^{(-\rho + o(1))m},$$
> where $\rho = \frac{4}{\pi \ln 2} \mathcal{L}(\pi/4)$ and $\mathcal{L}(x) = -\int_0^x \ln\cos\theta\, d\theta$ ($\rho \approx 0.15873306$).

*(Table 1 in `1412.6268v1` computes $\max_a |\widehat{f}(a)|$ for all $0 < m < 22$, including composite $m$ such as $15, 18, 21$.)*

## Result

**DISPROVED** (written proof + exact zero-float `verify.py` printing `PASS`):
For every integer $r \ge 6$ and $m = 3r$, the explicit vector $a \in \{0,1\}^m$ defined by $a_k = 1$ if $3 \nmid k$ and $a_k = 0$ if $3 \mid k$ satisfies
$$\widehat{f}(a) \ge \frac{1}{3}\left(\frac{3}{4}\right)^{m/3} = \frac{1}{3} \cdot 2^{-\alpha m}, \qquad \alpha = \frac{1}{3}\log_2\!\left(\frac{4}{3}\right) < \frac{5}{36} < \frac{14}{100} < \rho,$$
(in fact $\widehat{f}(a) = \left(\frac{2}{3} + o(1)\right)\left(\frac{3}{4}\right)^{m/3}$). Hence $\max_{a \in \{0,1\}^m} |\widehat{f}(a)|$ exceeds $2^{(-\rho + o(1))m}$ by an exponential factor $2^{\Omega(m)}$ along the infinite family $m = 3r$.

## What Is Not Established

- Does not determine the true asymptotic exponent for prime $m = p$ (where $f = g$, the original Savický–Žák weighted sum function; empirically $a_k = \mathbf{1}[p/4 < k < 3p/4]$ yields $\frac{1}{p}\log_2|\widehat{f}(a)| \approx -0.1865$ at $p=251$, approaching $-\rho$, strongly contradicting Shparlinski's $-1/2$ conjecture, which we do not formally prove here).
- Does not determine whether $\frac{1}{3}\log_2(4/3)$ is the *maximum* possible exponent over all composite $m$ and all $a \in \{0,1\}^m$.
- Not externally peer-reviewed or Lean-formalized.

## Gate 1 Receipt (UTC `2026-12-28T00:47–00:52Z`)

- `targets/` dedupe: `0` matching targets (`luo-2605.30389-conj1` and `savicky-kucera-jair4989` unrelated).
- `tools/novelty_grep.py "1412.6268" "weighted sum function"`: `0` lines across `1026` files.
- `tools/isitsolved_watch.py query "weighted sum"` / `"Shparlinski"`: `0` relevant hits.
- Live `tools/arxiv_fetch.py query 'all:"weighted sum function" AND (all:sensitivity OR all:Shparlinski OR all:Fourier)'`: `total=2` (`1412.6268v1` and `1505.00887v2`, which studies min/max sensitivity only).
- Crossref (`10.1016/j.ipl.2016.01.002`): `cited-by: 2` (Jiyou Li, Chu Luo, *IPL* 2016).
- HexagonMath (`q=weighted sum function`): `0` hits. Zenodo (`simplified weighted sum function`): `0` relevant hits.
- `search_web`: `0` resolving papers found. (OpenAlex unauthenticated IP budget exhausted until 04:40 UTC.)
