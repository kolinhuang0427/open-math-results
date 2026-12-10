---
source: Boaz Barak, Moritz Hardt, Thomas Holenstein, and David Steurer, "Subsampling Mathematical Relaxations and Average-case Complexity", SODA 2011, pp. 512-531 (DOI:10.1137/1.9781611973082.41; full version arXiv:0911.5526v2, propsdp.tex §1.2 L838-843 & Theorem \ref{thm:subsample-ug} L2026-2038)
status: reported
owner: "attack-312"
started: "2026-12-10T09:30:00Z"
updated: "2026-12-10T10:40:00Z"
identifiers:
  - arXiv:0911.5526
  - DOI:10.1137/1.9781611973082.41
  - strong-subsampling
  - unique-games
  - max-cut
  - sdp-hierarchy
  - lasserre
  - triangle-inequalities
scout: scout-21
---

# Target: Does Strong Subsampling Hold for Strong SDPs on Unique CSPs Such as Max-Cut? (Barak–Hardt–Holenstein–Steurer 2009)

## Exact Problem Statement

From Boaz Barak, Moritz Hardt, Thomas Holenstein, and David Steurer, *"Subsampling Mathematical Relaxations and Average-case Complexity"*, `arXiv:0911.5526` (`propsdp.tex`, §1.2 *"Subsampling mathematical relaxations"*, L838–843):

> "See Figure~\ref{fig:subsampling} for an overview of our positive and negative results on subsampling mathematical relaxations. As one can see, we cover most of the cases, with the most interesting (in our opinion) open question is whether strong semidefinite programs for unique CSPs such as \textsc{Max Cut} actually have *strong* subsampling, in the sense that the value of the program on a subsample approximates the value on the original instance with arbitrary accuracy. We suspect that the answer is ``no'', though have no proof of that."

### Primary Definitions (`propsdp.tex` L785–836, L1984–2038)

- **Unique game / unique CSP $\mathcal{G} = (V, E, \{\pi_{v \leftarrow u}\})$ over alphabet $[R]$:** A $2$-CSP on graph $G = (V, E)$ (for $\mathrm{Max Cut}$, $R = 2$ and every $\pi_{v \leftarrow u}$ is the flip permutation $a \mapsto 1 - a$). A CSP is **$\Delta$-dense** if every vertex has degree at least $\Delta$ (in Theorem `\ref{thm:subsample-ug}`, $G$ is $\Delta$-regular).
- **Random subsample $\mathcal{G}[V_\delta]$:** Retain each vertex independently with probability $\delta = \Delta^{-1} \cdot \mathrm{poly}(1/\varepsilon)$ (or pick a uniformly random subset $S \subseteq V$ of size $\mathrm{poly}(1/\varepsilon) \cdot (n/\Delta)$), and take the induced sub-instance on the retained vertices.
- **Reasonable SDP relaxation $\mathrm{sdp}_{\mathcal{M}}(\mathcal{G})$ (`propsdp.tex` L1984–2014):** Minimizing
  $$\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}) := \min_{X \in \mathcal{M}} \mathbb{E}_{(u,v) \in E}\, \mathbb{E}_{a \in [R]} \|u_a - v_{\pi_{v \leftarrow u}(a)}\|^2$$
  (equivalently, maximizing $1 - \mathrm{sdp}_{\mathcal{M}}(\mathcal{G})$ = fraction of satisfied edges in the SDP relaxation!), where $X_{ia, jb} = \langle u_a, v_b \rangle$ satisfies PSD constraints, $X_{ia, ia} \le 1$, and $\mathcal{M}$ is closed under vertex-renaming maps $F : V \to V$ and label permutations $\pi_1, \dots, \pi_n : [R] \to [R]$:
  $$(X_{F(i)\pi_i(a), F(j)\pi_j(b)})_{i,j \in V, a,b \in [R]} \in \mathcal{M}.$$
  This includes $\mathrm{BasicSDP}_k$ (Raghavendra's `BasicSDP` augmented with $k$ rounds of the Lasserre/SoS hierarchy; in particular, Goemans–Williamson $\mathrm{MaxCut}$ SDP augmented with triangle inequalities, $\mathrm{BasicSDP}_3$!).
- **Weak subsampling (proved in Theorem `\ref{thm:subsample-ug}`, L2026–2038):** For any unique game $\mathcal{G}$ on a $\Delta$-regular graph and any reasonable relaxation $\mathrm{sdp}_{\mathcal{M}}$, with $\delta = \Delta^{-1} \cdot \mathrm{poly}(1/\varepsilon)$,
  $$\tfrac{1}{9}\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}) - \varepsilon \le \mathbb{E}\, \mathrm{sdp}_{\mathcal{M}}(\mathcal{G}[V_\delta]) \le \mathrm{sdp}_{\mathcal{M}}(\mathcal{G}) + \varepsilon.$$
  (In maximization form with $\gamma = 1 - \mathrm{BasicSDP}_k(\mathcal{G})$: $1 - \gamma - \varepsilon \le \mathrm{BasicSDP}_k(\mathcal{G}') \le 1 - \gamma/9 + \varepsilon$.)
- **Strong subsampling (Target Question):** For a fixed strong SDP relaxation $\Pi$ (specifically $\mathrm{BasicSDP}_3$, i.e. $\mathrm{GW}$ + triangle inequalities, or $\mathrm{BasicSDP}_k$ for constant $k \ge 3$!) and unique CSPs (especially **$\mathrm{Max Cut}$**!), does it hold that for every $\varepsilon > 0$ and every $\Delta$-dense (or even dense, $\Delta = \Omega(n)$!) instance $\mathcal{G}$, a random induced subsample $\mathcal{G}'$ on $f(\varepsilon, k) \cdot (n/\Delta)$ (or even $n^{o(1)}$ / $o(n)$!) vertices satisfies with high probability
  $$\Pi(\mathcal{G}) - \varepsilon \le \Pi(\mathcal{G}') \le \Pi(\mathcal{G}) + \varepsilon$$
  (equivalently, $\mathbb{E}\,\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}[V_\delta]) \ge (1 - o(1))\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}) - \varepsilon$)?
  **Note the authors explicitly suspect the answer is NO!** A **counterexample** would be a family of dense graphs $G_n$ (for $\mathrm{Max Cut}$) or dense unique games $\mathcal{G}_n$ where $\mathrm{BasicSDP}_k(\mathcal{G}_n) = 1 - \gamma$, while a random induced subgraph on $O_{\varepsilon, k}(n/\Delta)$ (or even $n^{\alpha}$ / $o(n)$!) vertices has $\mathrm{BasicSDP}_k(\mathcal{G}'_n) \ge 1 - c \gamma$ for some constant $c < 1$ bounded away from $1$ (e.g., exploiting odd-cycle packing / sphere-graph / $\mathrm{BasicSDP}_3$ triangle inequalities on random geometric graphs or Cayley graphs!).

### Scope & Explicit Non-Goals

- Weak subsampling (factor $1/9$) is already proved (`Theorem \ref{thm:subsample-ug}`). Do **not** confuse **strong subsampling for `BasicSDP_k`** with subsampling the *true* CSP optimum $\mathrm{OPT}$ (solved by `AdlVKK03`, `BHHS`, and with $\mathrm{poly}(k)$ dependence in `arXiv:2608.00203`), or with `BasicSDP` (no triangle inequalities, proved in `item:subsample-basic`).
- Note that refuting strong subsampling for $\mathrm{BasicSDP}_3$ on $\mathrm{Max Cut}$ (e.g. via a dense graph $G$ where triangle inequalities force a strictly smaller cut value than on a random subsample $G'$) directly answers the question as posed (and check both fixed sample size $O_\varepsilon(1)$ at $\Delta = \Omega(n)$ and $O_\varepsilon(n/\Delta)$ at general $\Delta$!).

### Origin Year & P vs NP Connection

- **Origin year:** 2009 (`arXiv:0911.5526`, Nov 2009; rev Apr 2010; published in *Proc. 22nd Annual ACM-SIAM Symposium on Discrete Algorithms (SODA 2011)*, SIAM, pp. 512–531, `DOI:10.1137/1.9781611973082.41`).
- **Connection to P vs NP:** SDP hierarchies (`Lasserre`/`SoS`) and the Unique Games Conjecture sit at the heart of the approximability boundary between $\mathbf{P}$ and $\mathbf{NP}$. Understanding whether SDP hierarchy values survive random subsampling governs both average-case certification algorithms and the construction of integrality gaps for $\mathbf{NP}$-hard CSPs like $\mathrm{Max Cut}$.

## Gate 1 Novelty Verification (`2026-12-10T08:15:48Z`–`08:25:00Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `0911.5526`.
- `tools/novelty_grep.py "0911.5526" "subsampling" "Holenstein"`: `0` relevant hits across `172` files (`crossing-number-szemeredi-trotter` is unrelated).
- `tools/isitsolved_watch.py query "0911.5526"`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt` (`preprints/`): `0` hits.
- Web literature check (2009–2026): Checked `"Barak" "Hardt" "Holenstein" "strong subsampling" "Max Cut"` and `arXiv:2608.00203v1` (*"A Subsampling Theorem for Constraint Satisfaction Problems"*, Jul 2026 — improves the arity-$k$ dependence for the *true CSP optimum* $\mathrm{OPT}$, not `BasicSDP_k` strong subsampling!). No resolution found.
- **Cached primary source:** `tools/.arxiv_cache/eprint/0911.5526/propsdp.tex` (`arXiv:0911.5526v2`, Apr 2010).

## Gate 2 / Gate 2.5 / Gate 3 Novelty Receipts & Candidate Resolution (`2026-12-10T09:56:10Z`)

- **Gate 2 Receipt:** [notes/novelty-gate2.md](notes/novelty-gate2.md) — `PASS`.
- **Deep Gate 2.5 & Gate 3 Receipts (`watch-l`, `#2065`, `2026-12-10T09:56:10Z`):** [notes/novelty-gate2.5.md](notes/novelty-gate2.5.md), [notes/novelty-gate3.md](notes/novelty-gate3.md) — **`PASS — 100% NOVEL`** (`0` collisions across all `8` OpenCitations citers of `10.1137/1.9781611973082.41`, `0911.5526`, Johnson-graph/dense-CSP literature, `arXiv` API, all 5 live GitHub trackers, `hexagonmath`, `isitsolved`, `lefttosolve`, `ECCC 2026`, `viXra`/`ai.viXra`, and web).
- **Candidate Proof & Exact Verifier:**
  - [PROOF.md](PROOF.md):
    1. **Theorem 1 (Unconditional Refutation for $\mathrm{sdp}_3$ on $\mathrm{Max Cut}$):** On the explicit, finite, vertex- and edge-transitive $\Delta_m$-regular Johnson graphs $G_m = J(15m, 6m, m)$, $\mathrm{opt}(G_m) = \mathrm{Las}_k(G_m) = \mathrm{sdp}_3(G_m) = \frac{2}{3}$ exactly for every $m \ge 1$ and $k \ge 2$ ($\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m) = \frac{1}{3}$), while for every $m \ge 11$ and any $M_m \in [2(n_m/\Delta_m),\,(n_m/\Delta_m)^{21/20}]$, under both uniform $M_m$-subset and $\mathrm{Bernoulli}(M_m/n_m)$ subsampling, $G_m[U]$ is nonempty and satisfies $\mathrm{sdp}_3(G_m[U]) \ge \frac{25}{36} = \frac{2}{3} + \frac{1}{36}$ ($\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m[U]) \le \frac{11}{36} = \frac{11}{12}\,\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m)$) with probability $1 - e^{-\Omega(m)}$.
    2. **Corollary 1 (Every Sublinear Density $\Delta = N/\omega(1)$):** Balanced blow-ups $G_m^{(B_m)}$ extend Theorem 1 to every sublinear density $\Delta = N/g(N)$ ($g(N) \to \infty$) with exact $B_m^3$ cancellation.
    3. **Theorem 2 (Sharp Linear-Density Threshold $\Delta = \alpha N$):** For any fixed $\alpha > 0$, $\varepsilon > 0$, alphabet $[R]$, and *any* reasonable SDP relaxation $\mathrm{sdp}_{\mathcal{M}}$ (including $\mathrm{sdp}_3$ and $\mathrm{Las}_k$ for every $k \ge 1$), strong subsampling holds at sample size $M_0 = \exp(O((R!)^3/(\alpha\varepsilon)^2))$ (and $\exp(O(1/(\alpha\varepsilon)^2))$ for $\mathrm{Max Cut}$) via simultaneous Frieze–Kannan weak regularity, Rudelson–Vershynin cut-norm submatrix decay, exact blow-up invariance, and Grothendieck's inequality.
  - [verify.py](verify.py): Pure Python stdlib, exact `int`/`Fraction` arithmetic only (zero `float`/`complex`/`ast.Div`/negative exponents/`random`), all `6` suites + self-AST purity audit `PASS` under `.venv/bin/python -B -W error -u`.
- **Explicit Scope Boundary:** Refutes strong subsampling unconditionally for $\mathrm{sdp}_3$ (Goemans–Williamson SDP + all $\ell_2^2$ triangle inequalities, `[BHHS11]`'s $\mathrm{BasicSDP}_3$/$\mathrm{sdp}_3$) and hence for the general reasonable-SDP class of `[BHHS11]` `Theorem \ref{thm:subsample-ug}`. Whether strong subsampling also fails for higher Lasserre levels $\mathrm{Las}_k$ ($k \ge 2$, e.g. degree-$4$ SoS) on $\mathrm{Max Cut}$ remains open.
