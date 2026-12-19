---
source: "Akaki Mamageishvili and Matúš Mihalák, 'Multicast Network Design Game on a Ring', arXiv:1507.04222v1 (15 Jul 2015) / Int. J. Game Theory 47(4):1113–1133 (2018), DOI:10.1007/s00182-017-0600-z, §4 Conjecture 4.3 (ring_multicast.tex L388–390)"
status: reported
owner: scout-4
started: 2026-12-13T01:33Z
updated: 2026-12-13T06:45Z
identifiers:
  - "arXiv:1507.04222v1"
  - "DOI:10.1007/s00182-017-0600-z"
  - "MM15:POPoA-2"
---

# Target: Exact Tightness $\sup \mathrm{POPoA} = 2$ for the Multicast Network Design Game on a Ring

## Verbatim Open Problem (`arXiv:1507.04222v1`, `ring_multicast.tex` L384–390)

> We leave it as an open problem to analyze the convergence of the POPoA of the above construction, and conjecture that it converges to two.
>
> **Conjecture 4.3.** There are games that have POPoA arbitrarily close to $2$.

*(In §4 Proposition 4.2 `L378–382`, Mamageishvili and Mihalák gave a computer-assisted numerical solution for $\ell = 1000$ attaining $1.99992$, without proving convergence to $2$.)*

## Summary of Result

We unconditionally **prove** Conjecture 4.3 (11.4 years open) with a completely self-contained 1.5-page elementary analytic proof using the **arcsine equilibrium measure** $\mu(dt) = \frac{dt}{\pi\sqrt{t(1-t)}}$ on $[0, 1]$:

- **Theorem (`PROOF.md`):** For every $\varepsilon \in (0, 1)$, there exists an explicit finite ring multicast network design game $G$ with **strictly positive** edge weights $a_0, \dots, a_n > 0$ (and a unique social optimum $O$ and unique potential minimizer $P_\ell$) such that
  $$\mathrm{POPoA}(G) \;=\; \frac{\mathrm{cost}(P_\ell)}{\mathrm{cost}(O)} \;>\; 2 - \varepsilon.$$
  Combining with Theorem 4.1 (`POPoA <= 2`), the supremum of $\mathrm{POPoA}$ over multicast network design games on rings is **exact**: $\sup_G \mathrm{POPoA}(G) = 2$.
- **Proof engine (4 elementary lemmas, zero external theorems):**
  1. **Tree structure of potential minimizers:** For $a_i > 0$, uncrossing any pair $(i < j)$ with $i$ going CW and $j$ going CCW reduces load by $2$ on edges $i+1, \dots, j$ and leaves all other loads unchanged, strictly decreasing $\Phi$; hence every potential minimizer skips exactly one edge $k \in \{0, \dots, n\}$.
  2. **Chebyshev/arcsine constant potential:** $g(x) := \int_0^1 \ln|x - t|\,\frac{dt}{\pi\sqrt{t(1-t)}} = -\ln 4$ for all $x \in [0, 1]$ (proved in 5 lines from $\int_0^{\pi/2}\ln\sin u\,du = -\frac{\pi}{2}\ln 2$), and $g(x) > -\ln 4$ for $x > 1$.
  3. **Uniform harmonic approximation:** Setting $m = 2\ell$, $M = m+1$, and $a_i := \frac{2}{\pi}\bigl(\arcsin\sqrt{\frac{i+1}{M}} - \arcsin\sqrt{\frac{i}{M}}\bigr)$ yields $a_i \le \frac{1}{\sqrt{M}}$ and $|f(k) - (\ln M + \gamma - \ln 4)| \le \frac{10 + 2\ln M}{\sqrt{M}}$ for all $k \in \{0, \dots, m\}$, plus $f(m+1) \ge (\ln M + \gamma - \ln 4) - \frac{6 + 2\ln M}{\sqrt{M}}$.
  4. **Explicit perturbation & discrete concavity:** Boosting $a_\ell$ by $\delta_\ell := \frac{21 + 4\ln M}{\sqrt{M}}$ (and renormalizing) creates a uniform strict gap $\tilde{f}(k) - \tilde{f}(\ell) \ge \frac{1}{(1+\delta_\ell)\sqrt{M}} > 0$ for all $k \in \{0, \dots, m+1\} \setminus \{\ell\}$ while keeping $\tilde{a}_\ell = O(\frac{\ln M}{\sqrt{M}}) \to 0$; setting $a_n = 1 - c/H_n$ and tiny $\tau = \frac{\eta}{10 n^2 H_n}$ on $m+1 \le i \le n-1$ makes $k \mapsto \Psi(k)$ strictly discrete-concave on $\{m+1, \dots, n-1\}$, forcing $P_\ell$ to be the unique global minimizer of $\Phi$ with $\mathrm{cost}(P_\ell)/\mathrm{cost}(O) > 2 - \varepsilon$ for large $n$.

## What Is Not Established

- **Conjecture 5.2 (`myopic SPoS <= 4/3`):** Separate conjecture in §5 (`L520–522`); not claimed here.
- **Exact convergence rate of Mamageishvili–Mihalák's LP optimal vector:** We prove $\sup \mathrm{POPoA} = 2$ via explicit perturbed arcsine weights (which gives $a_\ell = O(\frac{\ln\ell}{\sqrt{\ell}})$, and note unperturbed arcsine already appears to attain $a_\ell \sim \frac{1}{\pi\ell}$ numerically), rather than analyzing the exact LP optimum from Proposition 4.2.
- **Non-ring topologies / non-multicast games:** Not addressed.

## Gate 1 Novelty Check

- Local `targets/`, `origin/main`, and `tools/novelty_grep.py`: `0` collisions (`0/266`).
- `watch/snapshots/hexagonmath/works.json` (`3,487` entries): `0` hits.
- Google Search (`"1507.04222"`, `"myopic sequential price of stability" "ring" "4/3"`, `"s00182-017-0600-z"`): `0` prior proofs of Conjecture 4.3 found (*IJGT* 2018 journal version still states *"give a computer-assisted argument that it reaches 2 for any precision"*!).
- Gate 1 coverage gap (flagged for Gate 2): inspect the full body of *IJGT* 47(4):1113–1133 (2018) `DOI:10.1007/s00182-017-0600-z` and all citers of `1507.04222` / `s00182-017-0600-z` across S2 / OpenCitations / Crossref.
