---
id: chen-1308.4516-ran-nl-separation
title: "Strict Separation of Normal and Leftmost Derivations for (ran, sqcap) and (ran, =) omega-CFGs"
status: reported
owner: scout-5
domain: formal-languages-omega-grammars
source_url: "https://arxiv.org/abs/1308.4516"
primary_ref: "Z. Chen, On the Generative Power of omega-Grammars and omega-Automata, Fundamenta Informaticae 111(2):119-145, 2011, doi:10.3233/FI-2011-557; arXiv:1308.4516v1 [cs.FL], Aug 21, 2013, Section 7 (p. 142), Table 1 fn. (2), Section 9"
year: 2011
---

# Target: `chen-1308.4516-ran-nl-separation`

## Verbatim Open Problem (`arXiv:1308.4516v1`, §7)

> *"Theorem `Thm:wCFG_subset_eq_l_wCFG`:*
> *(i) $\mathcal{L}_{\sigma,\rho,nl}(\omega\text{-CFG}) \subset \mathcal{L}_{\sigma,\rho,l}(\omega\text{-CFG})$, for $(\sigma,\rho) \in \{(\mathrm{inf},\sqcap), (\mathrm{inf},=)\}$.*
> *(ii) $\mathcal{L}_{\sigma,\rho,nl}(\omega\text{-CFG}) = \mathcal{L}_{\sigma,\rho,l}(\omega\text{-CFG})$, for $(\sigma,\rho) \in \{(\mathrm{ran},\subseteq), (\mathrm{inf},\subseteq)\}$.*
>
> *Unfortunately, for $(\sigma,\rho) \in \{(\mathrm{ran},\sqcap), (\mathrm{ran},=)\}$, whether proper inclusion or equivalence holds is still an open problem. The difficulty comes from two folds. First, we lack some examples like $L$ to prove the proper inclusion. Second, it is not easy to establish the relationships with other acceptance modes. Thus we cannot infer the result from the known results."*

(Also restated in Table 1 footnote (2) and §9 Conclusion of `arXiv:1308.4516v1` / *Fundamenta Informaticae* **111**(2):119–145, 2011 — **15 years open**.)

## Resolution Summary

**Proper inclusion holds for BOTH $(\mathrm{ran}, \sqcap)$ and $(\mathrm{ran}, =)$** (including $\epsilon$-free $\omega$-CFGs and deterministic $\omega$-PDAs):

$$\mathcal{L}_{\mathrm{ran}, \sqcap, nl}(\omega\text{-CFG}) \;\subsetneq\; \mathcal{L}_{\mathrm{ran}, \sqcap, l}(\omega\text{-CFG}) \;=\; \mathcal{L}_{\mathrm{ran}, \sqcap}(\omega\text{-PDA}),$$
$$\mathcal{L}_{\mathrm{ran}, =, nl}(\omega\text{-CFG}) \;\subsetneq\; \mathcal{L}_{\mathrm{ran}, =, l}(\omega\text{-CFG}) \;=\; \mathcal{L}_{\mathrm{ran}, =}(\omega\text{-PDA}).$$

- **Witness language:** $L_{\mathrm{sep}} := \{a^n b^n \mid n \ge 1\}^+ \cdot \{c^\omega\} \subseteq \{a, b, c\}^\omega$.
- **Bonus separation (Theorem 2):** $L_2 := \{a^{n_1} b^{n_1} a^{n_2} b^{n_2} c^\omega \mid n_1, n_2 \ge 1\}$ satisfies $L_2 \in \mathcal{L}_{\mathrm{ran}, =, nl}(\omega\text{-CFG}) \setminus \mathcal{L}_{\mathrm{ran}, \sqcap, nl}(\omega\text{-CFG})$, proving the strict separation $\mathcal{L}_{\mathrm{ran}, \sqcap, nl}(\omega\text{-CFG}) \subsetneq \mathcal{L}_{\mathrm{ran}, =, nl}(\omega\text{-CFG})$ as well!

## Relation to Sibling Target & Explicit Non-Claims

- Companion target `targets/chen-1308.4516-ran-epsfree-omegacfg/` resolves only the **leftmost** ($\pi = l$) $\epsilon$-production-free lemma (§5 Lemma 5.2) and $\omega\text{-CSG} = \omega\text{-CFG} = \omega\text{-PDA}$ for $\pi = l$ (§6 Thm. 6.5 & Cor. 6.1(iii)), and explicitly disclaims the §7 $\pi = nl$ normal-derivation open problems solved here.
- **Explicit non-claims:**
  - $\omega\text{-CFG-V}$ (variable repetition sets, Def. 3.8 of `1308.4516`) is not formally claimed as a main theorem (though Remark 1 notes our proof applies verbatim since only $|N|$ and $|P|$ matter).
  - Non-CFL extensions or closure/decision-problem consequences outside §7 / Table 1 fn. (2) are not claimed.
