---
status: reported
owner: scout-2
updated: 2027-01-02T02:03:35Z
source: "Angsheng Li and Pan Peng, Testing Small Set Expansion in General Graphs, STACS 2015, LIPIcs 30:622-635 (arXiv:1209.5052v3)"
identifiers:
  - doi:10.4230/LIPIcs.STACS.2015.622
  - arXiv:1209.5052v3
  - LIPIcs:30:622-635
doi: 10.4230/LIPIcs.STACS.2015.622
vor_url: https://drops.dagstuhl.de/storage/00lipics/lipics-vol030-stacs2015/LIPIcs.STACS.2015.622/LIPIcs.STACS.2015.622.pdf
vor_pdf_sha256: 2c9e9680078c125c7163dbad451b5cb05b03009c04589c80618cfdf14e446355
license: CC-BY
---

# Li–Peng (STACS 2015), §5 — Quadratic Conductance Gap for Testing Small Set Expansion in the Adjacency-List Model

## Source & License

- **Paper:** Angsheng Li and Pan Peng, *Testing Small Set Expansion in General Graphs*, in *32nd Symposium on Theoretical Aspects of Computer Science (STACS 2015)*, LIPIcs **30**, pp. 622–635, Schloss Dagstuhl – Leibniz-Zentrum für Informatik, 2015 (available 2015, **11.8 yrs** old).
- **Preprint:** `arXiv:1209.5052v3` (v1 submitted `2012-09-23`; full version corresponding to the *STACS 2015* conference paper).
- **VoR PDF:** `795,031` bytes, SHA-256 `2c9e9680078c125c7163dbad451b5cb05b03009c04589c80618cfdf14e446355`.
- **License:** Creative Commons License `CC-BY` (verified on VoR p. 622 footer; no version digit printed on VoR p. 1).

## Verbatim Open Problem (VoR p. 633, PDF p. 12, §5 *Conclusions*)

> It is unclear if the rotation map model is strictly stronger than the adjacency list model. In particular, we do not know if the newly introduced (neighbor, index) query is necessary for us to obtain a tester with at most quadratic loss in the conductance parameter. It will be interesting to give a two-sided error tester in the adjacency list model that distinguishes $(k, \phi)$-expanders from graphs that are $\varepsilon$-far from any $(\Theta(k\varepsilon), \widetilde{\Theta}(\phi^2))$-expander, as we obtained in the rotation map model. It is also left open if the query complexity and/or running time of the two-sided testers could be improved to $\widetilde{O}(\sqrt{n}(\phi^{-1}\varepsilon^{-1})^{O(1)})$, without dependency on the number of edges $m$.

Relevant definitions (VoR p. 622, PDF p. 1, Abstract): A graph $G = (V, E)$ with $n$ vertices and $m$ edges is a $(k, \phi)$-expander if every subset $S \subseteq V$ of volume at most $k$ has conductance $\ge \phi$. The **adjacency list model** allows degree queries and neighbor queries (`nbr(v, i)` returning the $i$-th neighbor $u$ of $v$); the **rotation map model** additionally allows `(neighbor, index)` queries returning `(u, j)` where $v$ is the $j$-th neighbor of $u$. In this paper, the adjacency-list two-sided tester (VoR Theorem 1, p. 624) gets $\phi^* = \Theta\!\left(\frac{\phi^4}{\min\{\log(4m/k), \log n\} \cdot \ln k}\right)$ in $\widetilde{O}(\sqrt{m}\,\phi^{-4}\varepsilon^{-2})$ queries and running time, while the rotation-map two-sided tester (VoR Theorem 3, p. 624) gets $\phi^* = \Theta\!\left(\frac{\phi^2}{\min\{\log(4m/k), \log n\} \cdot \ln k}\right)$ in $\widetilde{O}(\sqrt{m}\,\phi^{-2}\varepsilon^{-2})$ queries and running time.

## Resolution (Candidate)

- **Primary open question (affirmatively resolved):** See [PROOF.md](PROOF.md) and standalone pure-integer verification companion [verify.py](verify.py) (SHA-256 prefix `1a4a4ed7`, `8190` AST nodes, `958` lines, `RC=0`). Using the degree-weighted collision estimator $\widehat{Z}_v = \sum_{1 \le a < b \le r} \mathbf{1}[X_a = X_b]/d_G(X_a)$ directly on the standard lazy random walk $W_G$ (eliminating the non-uniform replacement product and all `(neighbor, index)` queries), paired with a self-contained adjacency-list bucket endpoint sampler (Lemma A) and Goldreich–Ron (*RSA* **32**(4):473–493, 2008; VoR ref. `[18]`, p. 634) edge-count estimation for unknown $m$ (`arXiv:1209.5052v3`, §1), yields a two-sided error tester distinguishing $(k, \phi)$-expanders from graphs $\varepsilon$-far from $(k^*, \phi^*_{\min})$-expanders with $k^* = \Theta(k\varepsilon)$ and $\phi^*_{\min} = \Theta\!\left(\frac{\phi^2}{\min\{\log(4m/k), \log n\}\cdot \ln(2k)}\right)$ in $\widetilde{O}\bigl((\sqrt{n} + \sqrt{k})\,\phi^{-2}\varepsilon^{-3/2}\bigr) \le \widetilde{O}\bigl(\sqrt{m}\,\phi^{-2}\varepsilon^{-3/2}\bigr)$ degree queries, neighbor queries, and running time (assuming simple graphs with $m = \Omega(n)$ and $1 \le k \le m$).
- **Secondary open question (still open):** Eliminating the $\sqrt{k}$ dependence when $k \gg n$ to obtain $\widetilde{O}\bigl(\sqrt{n}(\phi^{-1}\varepsilon^{-1})^{O(1)}\bigr)$ remains open.

## Verdict

**`CANDIDATE`** — Primary STACS 2015 §5 question affirmatively resolved in [PROOF.md](PROOF.md); verified by standalone pure-integer [verify.py](verify.py) (SHA-256 prefix `1a4a4ed7`, `8190` AST nodes, `958` lines, `RC=0`).
