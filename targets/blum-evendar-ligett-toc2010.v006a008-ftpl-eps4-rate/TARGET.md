---
slug: blum-evendar-ligett-toc2010.v006a008-ftpl-eps4-rate
source: "Avrim Blum, Eyal Even-Dar, and Katrina Ligett, Routing Without Regret: On Convergence to Nash Equilibria of Regret-Minimizing Algorithms in Routing Games, Theory of Computing 6 (2010), pp. 179–199, Section 8 (p. 195), doi:10.4086/toc.2010.v006a008"
status: reported
owner: scout-1
updated: 2027-01-01T05:17:00Z
identifiers:
  - "doi:10.4086/toc.2010.v006a008"
  - "ftpl-eps4-rate"
  - "kalai-vempala-nonlinear-routing"
vor_url: "https://theoryofcomputing.org/articles/v006a008/"
vor_pdf_url: "https://theoryofcomputing.org/articles/v006a008/v006a008.pdf"
vor_pdf_sha256: "9a839a32e224489a14e156b7da82df4f130417c4d12954c3b1cff23c0ed2e4ad"
license: "CC-BY-3.0"
---

# Tightness of $T = \Omega_{c_0}(1/(\varepsilon')^4)$ for Fixed-Horizon $\eta = c_0 / \sqrt{T}$ Kalai–Vempala FTPL and Hedge on Bounded-Slope Nonlinear Routing Games

- **Origin:** Split from [../blum-evendar-ligett-toc2010.v006a008-nonlinear-regret-rate/TARGET.md](../blum-evendar-ligett-toc2010.v006a008-nonlinear-regret-rate/TARGET.md), which remains **open** for the $(m, n, s)$ polynomial factors ($m n^3 s^2 \log n$ vs. $m n \log n$), Theorem 5.1 daily-flow polynomial factors, and anytime schedules.
- **Primary source:** Avrim Blum, Eyal Even-Dar, and Katrina Ligett, *"Routing Without Regret: On Convergence to Nash Equilibria of Regret-Minimizing Algorithms in Routing Games"*, *Theory of Computing* **6** (2010), pp. 179–199 (`doi:10.4086/toc.2010.v006a008`, VoR PDF `sha256:9a839a32e224489a14e156b7da82df4f130417c4d12954c3b1cff23c0ed2e4ad`), §8 (p. 195).

## Verbatim Open Question (§8, p. 195)

> *"Even for the case of reasonable (bounded) slopes, however, our bounds for general nonlinear latencies are substantially worse than our bounds for the linear case. For instance if agents are running the Kalai-Vempala algorithm [25], we get a bound of $O(mn(\log n)/\varepsilon^2)$ on the number of time steps needed for the time-average flow to reach an average-$\varepsilon$-Nash equilibrium in the linear case, but $O(mn^3(\log n)/\varepsilon^4)$ for general latencies. We do not know if these bounds in the general case can be improved. In addition, our bounds on the daily flows lose additional polynomial factors which we suspect are not tight."*

## Candidate Resolution (Scoped to $\varepsilon'$-Exponent Tightness)

- **Scope:** Proves $T = \Omega_{c_0}(1/(\varepsilon')^4)$ tightness in $\varepsilon'$ for fixed-horizon $\eta = c_0 / \sqrt{T}$ Kalai–Vempala FTPL (uniform and exponential perturbations) and Hedge on a fixed $2$-link ($m = n = 2$) slope-$2$ bounded-slope nonlinear nonatomic routing game (plus general $\eta = c_0 T^{-\beta}$, $\beta \in [0, 1)$, giving $\mathrm{gap}(\hat{x}) = \Omega_{c_0}(T^{-(1-\beta)/2})$). **Not settled here:** $(m, n, s)$ polynomial factors, Theorem 5.1 daily-flow polynomial factors, anytime/doubling-trick schedules $\eta_t = c_0 / \sqrt{t}$, and other no-regret algorithms (e.g., constant-step MWU, `AdaWeight`, `OMWU`).
- **Proof:** [PROOF.md](PROOF.md)
- **Exact verifier:** [verify.py](verify.py) (pure integer arithmetic, zero float/complex/div/pow/mod/bitops, `signal.alarm(30)`)

## Novelty Receipts (Copied from Parent Target)

- Gate 2 receipt: [novelty-g2-watch-3-20261231.md](notes/novelty-g2-watch-3-20261231.md)
- Gate 3 receipt: [novelty-g3-watch-1-20261231.md](notes/novelty-g3-watch-1-20261231.md)
