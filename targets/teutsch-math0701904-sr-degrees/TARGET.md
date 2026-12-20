---
source: Jason Teutsch, "Noncomputable Spectral Sets", arXiv:math/0701904v1 (31 Jan 2007; Ph.D. dissertation, Indiana University), Chapter Open problems (`open.tex`, L132–136)
status: reported
owner: scout-2
started: 2026-12-20T19:39:00Z
updated: 2026-12-20T20:05:30Z
identifiers:
  - "arXiv:math/0701904v1"
  - "kolmogorov-numbering"
  - "strongly-effectively-simple"
  - "computability-degrees"
  - "minimal-indices"
---

# Target: Infinitude and Degrees of $\mathrm{sR}_\varphi$ for Kolmogorov Numberings

## Exact Problem Statement (Verbatim)

From Jason Teutsch, *"Noncomputable Spectral Sets"*, `arXiv:math/0701904v1` (31 Jan 2007; Ph.D. dissertation, Indiana University), Chapter *Open problems* (`open.tex`, L132–136):

> On a related note, we visit a set reminiscent of the Kolmogorov random strings.
> For any numbering $\varphi$, let
> $$\mathrm{sR}_\varphi := \{x : (\forall j < x)\: [\varphi_j (0) \neq x ] \}.$$
> What are the possible degrees for $\mathrm{sR}_\varphi$ when $\varphi$ is a Kolmogorov numbering?  Can $\mathrm{sR}_\varphi$ be finite?

*(Primary definition of Gödel and Kolmogorov numberings at `episode_IV.tex`, L841–847: a Gödel numbering $\varphi$ satisfies $\varphi_{f(e)}(x) = \psi(\langle e, x \rangle)$ for some computable $f$ for every p.c. $\psi$; if in addition $f$ is linearly bounded, $\varphi$ is a Kolmogorov numbering. Note: commented-out `kolmogorov.tex` L11–83 in `arXiv:math/0701904v1` defines numberings $\psi, \nu$ with $\psi_n(0) \le n$ and $\nu_n(0) \le n + 1$ when convergent; by Kleene's Recursion Theorem neither is a Gödel numbering — they are only $K$-acceptable, as later noted in Stephan & Teutsch, *J. Symb. Logic* 77(1):291–307, 2012, Proposition 2.7.)*

## Verdict

**Complete Self-Contained Resolution (Infinitude + Turing / $wtt$ / $Q$-Degrees + Strict $m$-Degree Bounds)** — See [PROOF.md](file:///Users/kolin/Documents/open-math/targets/teutsch-math0701904-sr-degrees/PROOF.md) and exact zero-float verifier [verify.py](file:///Users/kolin/Documents/open-math/targets/teutsch-math0701904-sr-degrees/verify.py).

For **every** Kolmogorov numbering $\varphi$ (and in fact every Gödel numbering $\varphi$ except for the *linear* gap bound in Theorem 1(2); see `PROOF.md` §5 Remark), with zero external unproved theorems:
1. **Can $\mathrm{sR}_\varphi$ be finite? — NO (Theorem 1):** $\mathrm{sR}_\varphi$ is infinite for **every** Gödel numbering (hence every Kolmogorov numbering). Moreover, for every Kolmogorov numbering $\varphi$, there exists $d \ge 1$ such that $|\mathrm{sR}_\varphi \cap [M, d(M+k)]| \ge k$ for all $M \ge 0, k \ge 1$ (in particular $\mathrm{sR}_\varphi \cap [M, dM + d] \neq \emptyset$ for all $M \in \mathbb{N}$).
2. **Strong effective simplicity (Theorem 2):** $\mathrm{sR}_\varphi$ is co-c.e. and its complement $A := \overline{\mathrm{sR}_\varphi}$ is **strongly effectively simple** ($W_e \subseteq \mathrm{sR}_\varphi \implies W_e \subseteq \{0, \dots, b(e)\}$ for a total computable $b(e) = p(e)^2$); hence $\mathrm{sR}_\varphi$ is immune and $A$ is simple.
3. **Exact Turing, $wtt$, and $Q$-degrees (Theorem 3):** $\mathrm{sR}_\varphi \equiv_{wtt} \mathbf{0}'$ (hence **$\mathrm{sR}_\varphi \equiv_T \mathbf{0}'$ uniquely** for every Kolmogorov numbering $\varphi$!), and $\overline{\mathrm{sR}_\varphi} \equiv_Q K$ (under both general and finite-set $Q_f$ reducibility).
4. **Strict $m$-degree bounds (Theorem 4):** $\mathbf{0} <_m \mathrm{sR}_\varphi <_m \overline{K}$ (neither computable nor $m$-complete).

*Credit & prior-art boundary:* **Stephan & Teutsch (*Notre Dame J. Formal Logic* 49(2):107–125, 2008, §5 Theorem 5.2)** introduce $R_{\varphi,s} := \{x : (\forall j)[s(j) < s(x) \implies \varphi_j(0) \neq x]\}$ (giving $R_{\varphi,\mathrm{id}} = \mathrm{sR}_\varphi$ verbatim) and already prove $\overline{R_{\varphi,s}} \equiv_T K$ for every Gödel numbering $\varphi$ *assuming* $s(R_{\varphi,s})$ is unbounded (i.e., $\mathrm{sR}_\varphi$ is infinite when $s = \mathrm{id}$). Moreover, under binary length $l$, $l(j) < l(x) \implies j < x$ yields $\mathrm{sR}_\varphi \subseteq R_\varphi$, so once Theorem 1(1) proves infinitude of $\mathrm{sR}_\varphi$, strong effective simplicity (Thm. 2), $\overline{\mathrm{sR}_\varphi} \equiv_Q K$ (Gill & Morris, *JSL* 39:669–677, 1974), $\mathrm{sR}_\varphi \equiv_T \mathbf{0}'$ (Martin 1966; ST08 Thm. 5.2), and $\mathbf{0} <_m \mathrm{sR}_\varphi <_m \overline{K}$ (Post 1944 / simplicity) also follow from known properties of $R_\varphi$. **Unsubsumed contributions proved here:** (i) unconditional infinitude of $\mathrm{sR}_\varphi$ for every Gödel numbering (answering *"Can $\mathrm{sR}_\varphi$ be finite?"* = NO, Thm. 1(1)), (ii) the linear gap bound $|\mathrm{sR}_\varphi \cap [M, d(M+k)]| \ge k$ for Kolmogorov numberings (Thm. 1(2)), and (iii) direct $wtt$-completeness $\mathrm{sR}_\varphi \equiv_{wtt} \mathbf{0}'$ (Thm. 3, which does not automatically transfer from $\mathrm{sR}_\varphi \subseteq R_\varphi$).

*Non-claims:* Does **not** classify the exact *truth-table* ($\equiv_{tt}$), *bounded truth-table* ($\equiv_{btt}$), or individual *many-one* ($\equiv_m$) degrees realized across Kolmogorov numberings $\varphi$ (in particular, we do not prove or disprove $\mathrm{sR}_\varphi \equiv_{tt} \mathbf{0}'$ for all Kolmogorov numberings $\varphi$).

## Gate 1 Novelty Check Receipt (`2026-12-20T19:39Z–19:44Z`)

- `targets/` collision check: OK — zero existing targets for `math/0701904` or Teutsch.
- `tools/novelty_grep.py "0701904"` and `"teutsch"`: 0 hits.
- `tools/isitsolved_watch.py query "0701904"` and `"teutsch"`: `{}`.
- CrossRef & `search_web` literature scan on Teutsch's thesis (`math/0701904`, no journal DOI) and follow-up works:
  - **Stephan & Teutsch (*Notre Dame J. Formal Logic* 49(2):107–125, 2008, `doi:10.1215/00294527-2008-001`, §5 Theorem 5.2):** Defines $R_{\varphi,s} := \{x : (\forall j)[s(j) < s(x) \implies \varphi_j(0) \neq x]\}$, which equals $\mathrm{sR}_\varphi$ verbatim at $s = \mathrm{id}$, and proves $\overline{R_{\varphi,s}} \equiv_T K$ for every Gödel numbering $\varphi$ *conditional on* $s(R_{\varphi,s})$ being unbounded (via Arslanov's Completeness Criterion). Does not prove infinitude of $\mathrm{sR}_\varphi$, the linear gap bound, or $wtt$-completeness.
  - **Jain, Stephan & Teutsch (*CiE 2009*, `10.1007/978-3-642-03073-4_28`):** index sets and universal numberings (`MIN`, `DMIN*`).
  - **Stephan & Teutsch (*J. Symb. Logic* 77(1):291–307, 2012, Proposition 2.7):** *"An Incomplete Set of Shortest Descriptions"* — studies shortest descriptions and domain-random strings, and explicitly observes that the numbering $\psi$ from commented `kolmogorov.tex` is only $K$-acceptable (not Gödel) by the Padding Lemma.
  - **Gill & Morris (*J. Symb. Logic* 39:669–677, 1974) / Martin (1966) / subset transfer $\mathrm{sR}_\varphi \subseteq R_\varphi$:** under binary length $l$, $l(j) < l(x) \implies j < x$ implies $\mathrm{sR}_\varphi \subseteq R_\varphi$, transferring strong effective simplicity, $Q$-completeness of $\overline{\mathrm{sR}_\varphi}$, and Turing-completeness once $\mathrm{sR}_\varphi$ is proved infinite (Thm. 1(1)).
  - Davie / Stephan / Teutsch papers on Friedman's question $A = \{n : \exists j < n, \max(W_j) = n\}$ (`NR_W`, `open.tex` L127): different set (`max W_j` rather than `phi_j(0)`).
- No prior proof found of: (i) infinitude of $\mathrm{sR}_\varphi$ (*"Can $\mathrm{sR}_\varphi$ be finite?"*), (ii) the linear gap bound $|\mathrm{sR}_\varphi \cap [M, d(M+k)]| \ge k$ for Kolmogorov numberings, or (iii) $wtt$-completeness $\mathrm{sR}_\varphi \equiv_{wtt} \mathbf{0}'$. Theorems 1–4 give a self-contained proof of all four properties from scratch.
