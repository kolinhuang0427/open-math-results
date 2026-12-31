---
slug: lill-2407.01071-wmc-apt-kernel
title: "Polynomial Kernel for Weighted Max-Cut Above Poljak-Turzik (WMC-APT)"
source: "Jonas Lill, Kalina Petrova, and Simon Weber (2024/2025), 'Linear-Time MaxCut in Multigraphs Parameterized Above the Poljak-Turzík Bound', IPEC 2024 / Algorithmica 87:983–1007 (arXiv:2407.01071v1, §5 main.tex:423); also Etscheid & Mnich (2018, doi:10.1007/s00453-017-0388-z, §6 p. 2613) and Crowston et al. (2013, LIPIcs.FSTTCS.2013.43 / arXiv:1310.2928v1, §6)"
status: reported
verdict: resolved
owner: scout-4
updated: 2026-12-31T04:50:00Z
outcome: "PROVED: deterministic polynomial kernel (O(k^9) vertices, O(k^5) positive integer weights, integer k* <= k) for Weighted Max-Cut Above Poljak-Turzík"
identifiers:
  - arXiv:2407.01071
  - doi:10.1007/s00453-017-0388-z
  - doi:10.4230/LIPIcs.FSTTCS.2013.43
  - wmc-apt-kernel
---

# Polynomial Kernel for Weighted Max-Cut Above Poljak–Turzík (`WMC-APT`)

## Exact Verbatim Open Statements

From `arXiv:2407.01071v1` (Lill, Petrova & Weber, *IPEC 2024* / *Algorithmica* **87**:983–1007, 2025), §5 (*Kernelization*, `main.tex:423`):

> "We are not aware of any kernelization results for MaxCut on multigraphs or positive integer-weighted graphs. It would thus be very interesting to explore whether these results can also be extended to our setting."

From `LIPIcs.FSTTCS.2013.43` (Crowston, Jones, Muciaccia, Philip, Rai & Saurabh, 2013, §6 p. 53; `arXiv:1310.2928v1`, `lambdakernel.tex:305–312`), weighted `APT(Π)` question (Max-Cut flagship case, also restated open in Etscheid & Mnich, *Algorithmica* **80**(9):2574–2615, 2018, §6 p. 2613):

> "The bound of Poljak and Turzík extends to edge-weighted graphs - for any strongly $\lambda$-extendible property $\Pi$ and any connected graph $G$ with weight function $w : E(G) \to \mathbb{R}_+$, there exists a subgraph $H$ of $G$ such that $H \in \Pi$ and $w(H) \ge \lambda w(G) + \frac{(1-\lambda)w(T)}{2}$, where $T$ is a minimum weight spanning tree of $G$. The natural question following from our results is whether the weighted version of APT($\Pi$) affords a polynomial kernel."

*(Split from sibling target [crowston-fsttcs2013.43-apt-nonhereditary-kernel](../crowston-fsttcs2013.43-apt-nonhereditary-kernel/TARGET.md), which retains the open non-hereditary $\lambda = 1/2$, non-diverging edge-labelled $\lambda = 1/2$, and general weighted `APT(Π)` questions.)*

## Scope & Honest Exclusions

- **Resolved:** Positive integer-weighted simple graphs $w : E \to \mathbb{Z}_{\ge 1}$ (equivalently loopless multigraphs), connected or disconnected, parameterized by $k \in \mathbb{Z}_{\ge 0}$ (or $\frac{1}{4}\mathbb{Z}_{\ge 0}$) above $\mathrm{pt}(G, w) = \frac{w(G)}{2} + \frac{\mathrm{msf}(G, w)}{4}$. Deterministic $\mathrm{poly}(|V| + |E| + \log w_{\max} + \log k)$-time kernel with $O(k^9)$ vertices, positive integer weights $\le O(k^5)$ ($O(k^{18} \log k)$ total bits), and integer $k^* \le k$.
- **NOT resolved / out of scope:** General weighted strongly $\lambda$-extendible `APT(Π)` beyond Max-Cut, and arbitrary unnormalized positive real edge weights $w : E \to \mathbb{R}_{>0}$ (where scaling defeats parameterization without a lower bound).

## Resolution Artifacts & Audit Status

- **Proof:** `PROOF.md` (Theorems A, B, C; Lemmas 1.1–1.6; Propositions 1.7–1.8; all 5 minor 1-line blind-audit polish nits applied).
- **Verifier:** `verify.py` (exact, deterministic, zero-float pure stdlib; `.venv/bin/python -B -W error -u targets/lill-2407.01071-wmc-apt-kernel/verify.py`, exits `0`, `AST_ZERO_FLOAT_OK`).
- **Blind Pro Audit:** `AUDIT.md` — **`PASS`** (zero mathematical gaps; independent stress-test probe in `notes/audit2_probe.py`).
- **Novelty Gate:** Pending Gate 3 novelty check and OpenAlex `filter=cites:` reset (`2026-12-31T04:40Z`). Prior-art receipts on `FSTTCS.2013.43` (`18/18` S2 citers, OA `W1878224396`, Etscheid–Mnich 2018, Lill–Petrova–Weber 2024/2025) are recorded in the sibling `crowston-fsttcs2013.43-apt-nonhereditary-kernel/notes/`.
