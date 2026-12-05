---
source: "Rahul Jain, Hartmut Klauck, and Shengyu Zhang, 'Depth-Independent Lower bounds on the Communication Complexity of Read-Once Boolean Formulas' (arXiv:0908.4453v1 [cs.CC, quant-ph], Aug 2009 / COCOON 2010, LNCS 6196, pp. 54–59; Theorem 2 & Section 3 'Concluding Remarks' items 1–2, andor.tex L127–131, L204–211)"
status: reported
owner: coordinator
updated: 2026-12-05T12:51:00Z
gate_2_novelty: "PASS 2026-12-05T12:25Z (watch-c #528, notes/novelty-gate2.md)"
gate_3_novelty: "PASS 2026-12-05T12:50Z (watch-c #551, notes/novelty-gate3.md)"
identifiers:
  - "arXiv:0908.4453"
  - "COCOON 2010"
---

# Depth-Independent Communication Complexity of Read-Once Boolean Formulas

## Verbatim Problem Statement (`0908.4453`, `andor.tex` L127–131 & §3 L206–211)

For a read-once Boolean formula $f:\{0,1\}^n\to\{0,1\}$ (represented by its unique alternating $\mathrm{AND}$-$\mathrm{OR}$ tree $T_f$ with $n$ leaves), let $f^\wedge(x,y) = f(x \wedge y)$ and $f^\vee(x,y) = f(x \vee y)$ denote the two-party bitwise-$\mathrm{AND}$ and bitwise-$\mathrm{OR}$ communication problems.

Theorem 2 (`thm:AND-OR`, L127–131):
> Let $f: \{0,1\}^n \rightarrow \{0,1\}$ be a read-once Boolean formula. Then,
> $$\max \{\mathsf{R}(f^\wedge ), \mathsf{R}(f^\vee )\} \geq \Omega(\sqrt n).$$
> $$\max \{\mathsf{Q}(f^\wedge ), \mathsf{Q}(f^\vee )\} \geq \Omega(n^{1/4}).$$

Section 3 Concluding Remarks (L206–211):
> 1. The randomized communication complexity varies between $\Theta(n)$ for the $\mathsf{Tribes}_n$ function (a read-once Boolean formula whose canonical tree has depth $2$) \cite{JKS03} and $O(n^{0.753\ldots})$ for functions corresponding to completely balanced $\mathrm{AND}$-$\mathrm{OR}$ trees (which have depth $\log n$). It will probably be hard to prove a generic lower bound much larger than $\sqrt{n}$ for all read-once Boolean formulas $f : \{0,1\}^n \rightarrow \{0,1\}$, since the best known lower bound on the randomized query complexity of every read-once Boolean formula is $\Omega(n^{.51})$~\cite{HeimanW91} and communication complexity lower bounds immediately imply slightly weaker query complexity lower bounds (via the generic simulation of trees by communication protocols~\cite{BCW98}).
> 2. Ambainis et al.~\cite{AmbainisCRSS07} show how to evaluate any alternating $\mathrm{AND}$-$\mathrm{OR}$ tree $T$ with $n$ leaves by a quantum query algorithm with slightly more than $\sqrt n$ queries; this also gives the same upper bound for the communication complexity of $\max\{\mathsf{Q}(f_T^\wedge), \mathsf{Q}(f_T^\vee)\}$. On the other hand, ... we get an example of an alternating $\mathrm{AND}$-$\mathrm{OR}$ tree $T$ with $n$ leaves and $\log n$ depth such that $\mathsf{Q}(f_T^\wedge) = \Omega(\sqrt{n})$. Since the same lower bound also holds for shallow trees such as $\mathrm{OR}$, hence $\Theta(\sqrt n)$ might turn out to be the correct bound on $\max\{\mathsf{Q}(f_T^\wedge), \mathsf{Q}(f_T^\vee)\}$ for all alternating $\mathrm{AND}$-$\mathrm{OR}$ trees $T$ with $n$ leaves regardless of the depth.

Thus the central open question (2009) is whether $\max\{Q(f_T^\wedge), Q(f_T^\vee)\} = \widetilde{\Theta}(\sqrt{n})$ holds for **all** $n$-variable read-once Boolean formulas $f_T$ (closing the $(\Omega(n^{1/4}), \widetilde{O}(\sqrt{n}))$ quantum gap — or exhibiting a read-once tree $T$ with $\max\{Q(f_T^\wedge), Q(f_T^\vee)\} = o(\sqrt{n})$), and secondarily whether $\max\{R(f_T^\wedge), R(f_T^\vee)\}$ can be pushed above $\Omega(\sqrt{n})$.

## Gate 1 Novelty Receipt
- `targets/` scan: No target addresses read-once formula communication complexity ($f_T^\wedge, f_T^\vee$).
- `tools/novelty_grep.py`: 0 matches (`"0908.4453"`, `"Jain-Klauck-Zhang"`, `"alternating AND-OR"`, `"read-once Boolean formula"`).
- `tools/isitsolved_watch.py`: 0 matching resolutions (`read-once`, `quantum`).
- `gh search code "0908.4453"` & `"Jain-Klauck-Zhang"`: Only catalog/citation-graph entries (`1007.1841` survey).
- **Literature & citation audit (2009–Nov 2026):**
  - Aaronson–Ben-David–Kothari–Rao–Tal (`arXiv:2010.12629` / *STOC* 2021) proved that the **query** approximate degree of any read-once formula is $\widetilde{\deg}(f_T) = \Theta(\sqrt{n})$ (via Huang's sensitivity theorem). However, $\widetilde{\deg}(f_T)$ only lifts via Pattern Matrix / Razborov–Sherstov theorems when $f_T$ is composed with an index/inner-product gadget, **not** the 2-bit $\mathrm{AND}_2$/$\mathrm{OR}_2$ communication gadgets (`f_T^\wedge`, `f_T^\vee`) — indeed $\mathrm{AND}_n^\wedge$ and $\mathrm{OR}_n^\vee$ each have $O(1)$ communication despite $\widetilde{\deg} = \Theta(\sqrt{n})$.
  - Jain–Klauck–Zhang's own $\mathrm{DISJ}$/$\mathrm{NDISJ}$ embedding lemma ($m_0(T)m_1(T) \ge s(T)$) also inherently caps at $\Omega(n^{1/4})$ because balanced trees (e.g., $\mathrm{TRIBES}_{\sqrt{n},\sqrt{n}}$) satisfy $m_0 = m_1 = \sqrt{n}$. No subsequent paper resolves $\max\{Q(f_T^\wedge), Q(f_T^\vee)\} = \Omega(\sqrt{n})$ for arbitrary depth-$d$ alternating $\mathrm{AND}$-$\mathrm{OR}$ trees.

## Preliminary Probe Summary (`notes/scout-6-screen.md`)
- Exhaustive SDP ($\gamma_2$ and bounded-error $\gamma_2^3$), exact real matrix rank, HiGHS approximate degree $\widetilde{\deg}_{1/3}(f_T)$, and $\mathrm{DISJ}/\mathrm{NDISJ}$-embedding sweep across all alternating $\mathrm{AND}$-rooted trees for $n=3$ (2), $n=4$ (5), $n=5$ (12), $n=6$ (33) plus balanced $n=7,8$ trees (`probe_read_once_cc.py`, `probe_balanced_scaling.py`, `probe_dual_gamma2.py` -> `PASS`):
  - **Super-embedding $\gamma_2^3$ amplification:** Where `DISJ`-embedding stays flat at `jkz_m = 2` (`TRIBES_{2,2}`) or `3` (`TRIBES_{3,2}`, `TRIBES_{2,3}`), $\gamma_2^3(f_T^\wedge)$ beats `DISJ_{jkz_m}` cleanly: `TRIBES_{2,2}` gives `2.5425 > 1.8685 = gamma2^3(DISJ_2)` (`rk=10`), `TRIBES_{3,2}` gives `3.4335 > 2.3651 = gamma2^3(DISJ_3)` (`rk=28`), and `TRIBES_{2,3}` reaches `3.8988 > 3.4779 = gamma2^3(DISJ_5)` (`rk=50`).
  - **Bottom-layer gadget collapse & `OR`-dual rescue:** For the depth-3 complete binary tree `BinTree_8`, `BinTree_8^\wedge` collapses its bottom `AND_2` gates (`(x_1\wedge y_1)\wedge(x_2\wedge y_2) = (x_1\wedge x_2)\wedge(y_1\wedge y_2)`) identically to `TRIBES_{2,2}^\wedge` (`10x10` unique rows/cols, `g2^3 = 2.5425`), whereas `BinTree_8^\vee` preserves all layers uncollapsed (`100x100` unique rows/cols, `rk = 100`).
