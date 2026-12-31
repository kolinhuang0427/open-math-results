---
slug: praveen-1106.2122-1safe-ctl-vc
title: "CTL model checking on 1-safe Petri nets parameterized by (vc, |phi|): XP automorphism quotient and EX zero-test obstruction"
source: "M. Praveen & Kamal Lodaya, 'Parameterized complexity results for 1-safe Petri nets', arXiv:1106.2122v1 (CONCUR 2011, LNCS 6901, pp. 358-372, doi:10.1007/978-3-642-23217-6_24), concl.tex:4-6"
status: reported
verdict: resolved
owner: scout-4
updated: 2026-12-31T06:29:00Z
identifiers:
  - "arXiv:1106.2122"
  - "doi:10.1007/978-3-642-23217-6_24"
  - "cs.LO"
  - "cs.CC"
---

# CTL Model Checking on 1-Safe Petri Nets Parameterized by `(vc, |φ|)` (`arXiv:1106.2122v1`, `status: reported`)

## Verbatim Open Problem (`concl.tex:4–6`, 15.56 yrs old, `cs.LO`/`cs.CC`)
> "The main idea behind the FPT upper bound for MSO/LTL model checking is the fact that the problem can be reduced to graph reachability and hence to ILP. It remains to be seen if such techniques or others can be applied for branching time logics such as CTL."

(Also `concl.tex:13–21`: extending the FPT upper bound to communication-free nets, and tightening `W[1]`-hardness for treewidth/benefit depth toward `paraNP`/`XP`.)

## Resolution Summary ([`PROOF.md`](PROOF.md), [`verify.py`](verify.py))
- **Theorem 1 (Compression, `XNL` Upper Bound, & `vc = 0` `PSPACE`-Completeness):** Under both contact-free 1-safe (`vc.tex:Prop 2`) and contact-inhibiting 1-bounded semantics, every instance $(N, M_0, \varphi)$ compresses in time $O(f(k, \ell) \cdot |N|)$ to a strongly bisimilar counter system on $\mathcal{S} = C \cup P_\varphi$ of bit-length $\le g(k, \ell) + 2 T_k \log_2(|P| + 1)$ ($T_k \le 4^{2^{2k}}$), placing `CTL-MC(vc, |φ|)` in **`XNL`** $\subseteq \mathbf{XP}$. When $|\varphi|$ is unparameterized, CTL model checking on contact-free 1-safe Petri nets is **`PSPACE`-complete already at `vc(G(N)) = 0`** (edgeless flow graph).
- **Theorem 2 (Conditional Non-`FPT` under Praveen–Lodaya's Exact Contact-Free 1-Safe Semantics):** Let $\mathbf{SUBE} := \bigcap_{\varepsilon > 0} \mathbf{DTIME}(2^{\varepsilon N})$ and $\mathbf{LH} = \mathbf{RUD} := \bigcup_{d \ge 1} \mathbf{\Sigma}_d\text{-}\mathrm{TIME}(O(N))$.
  - **(2a)** There is a single fixed constant-size CTL formula $\varphi_0$ such that `CTL-MC_{1-safe}` of $\varphi_0$ parameterized by $\mathrm{vc}(G(N))$ is in `FPT` $\implies \mathbf{NTIME}(O(N)) \subseteq \mathbf{SUBE}$.
  - **(2b)** `CTL-MC_{1-safe}(vc, |φ|)` is in `FPT` (already for $|\varphi_d| = O(d)$) $\implies \mathbf{LH} = \mathbf{RUD} \subseteq \mathbf{SUBE}$.
  - **(2c)** Every bounded first-order arithmetic sentence in relational prenex form over $(\{0, \dots, n-1\}, +, \times, <, \mathrm{BIT})$ compiles in time $O((r + k + |\Phi|) \cdot n)$ into contact-free 1-safe CTL with $\mathrm{vc} = O(r + k + |\Phi|)$ and $|\varphi| = O(k + |\Phi|)$ (using fresh scratch operand copies to handle variable aliasing and nested `in_sub`/`at_sub_z` multiplication verification).
- **Theorem 3 (Sharp Equivalence under Contact-Inhibiting 1-Bounded Semantics):** Already for the fixed 5-symbol CTL formula $\varphi_{\mathrm{rev}} = \mathsf{E}[(\neg \mathsf{EX}\,\mathrm{fail}) \mathbin{\mathsf{U}} \mathrm{acc}]$, `CTL-MC_{1-bounded}(vc, |φ|) ∈ FPT_nu` $\iff \mathbf{NSPACE}(O(N)) \subseteq \mathbf{SUBE}$, with matching uniform equivalence via the padded universal language $L_{\mathrm{univ}}$ in $\mathbf{NSPACE}(O(M'))$.
- **Literature & Verification:** All `7/7` OpenAlex citers of `W1556034484` (`doi:10.1007/978-3-642-23217-6_24`, `2012–2022`, `0` in `2023–2026`) enumerated and cleared. Standalone zero-float stdlib verifier [`verify.py`](verify.py) passes `.venv/bin/python -B -W error -u` with `ALL_CHECKS_PASSED`.
