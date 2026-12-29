---
slug: fernau-eptcs151.17-cd2-tleq-strict
status: reported
reported_utc: 2026-12-29T11:29:00Z
verdict: answered-yes
owner: scout-1
updated: 2026-12-29T11:29:00Z
source: Henning Fernau, Rudolf Freund, and Markus Holzer, "Cooperating Distributed Grammar Systems of Finite Index Working in Hybrid Modes", Proc. Automata and Formal Languages 2014 (AFL 2014), EPTCS 151, 2014, pp. 246–260 (also arXiv:1405.5606; extended journal version: "The Finite Index Restriction Meets Hybrid Modes in Cooperating Distributed Grammar Systems", Int. J. Found. Comput. Sci. 26(8):1167–1188, 2015, doi:10.1142/S0129054115400171 [paywalled])
doi: 10.4204/EPTCS.151.17
license: Public Domain ("This work is dedicated to the public domain.")
year: 2014
open_problem: Section 4, remark immediately after Theorem 5 (p. 252 / PDF p. 7)
---

# Strictness of $\mathcal{L}_k(\mathrm{CF}) \subseteq \mathcal{L}(\mathrm{CD}_2, \mathrm{CF}[-\lambda], (t \wedge \le k))$

## Problem Statement (verbatim, p. 252)

Theorem 5 (p. 251) establishes, for $k \ge 1$ and $\Delta \in \{\le, =\}$:
1. $\mathcal{L}(\mathrm{LIN}) = \mathcal{L}_1(\mathrm{CF}) = \mathcal{L}(\mathrm{CD}_2, \mathrm{CF}[-\lambda], (t \wedge \Delta 1))$;
2. $\mathcal{L}_k(\mathrm{CF}) \subseteq \mathcal{L}(\mathrm{CD}_2, \mathrm{CF}[-\lambda], (t \wedge \Delta k))$ for $k \ge 1$;
3. $\mathcal{L}_k(\mathrm{CF}) \subset \mathcal{L}(\mathrm{CD}_2, \mathrm{CF}[-\lambda], (t \wedge = k))$ for $k > 1$;
4. $\mathcal{L}_{\mathrm{fin}}(\mathrm{CF}) \subset \bigcup_{k \in \mathbb{N}} \mathcal{L}(\mathrm{CD}_2, \mathrm{CF}[-\lambda], (t \wedge = k))$.

Immediately following the proof of Theorem 5 (p. 252), the authors ask:

> *"Unfortunately, we do not know whether the inclusion $\mathcal{L}_k(\mathrm{CF}) \subseteq \mathcal{L}(\mathrm{CD}_2, \mathrm{CF}[-\lambda], (t \wedge \le k))$ in the previous theorem is strict or not."*

(Here, per p. 247, bracket notation $[-\lambda]$ means the statement holds both with erasing rules forbidden and with erasing rules permitted; equality of languages is taken modulo $\lambda$, i.e., $L_1 = L_2 \iff L_1 \setminus \{\lambda\} = L_2 \setminus \{\lambda\}$.)

## Answer

**YES** — the inclusion is **strict for every $k \ge 2$**, both with and without erasing rules (and analogously $\mathcal{L}_{\mathrm{fin}}(\mathrm{CF}) \subsetneq \bigcup_{k \in \mathbb{N}} \mathcal{L}(\mathrm{CD}_2, \mathrm{CF}[-\lambda], (t \wedge \le k))$). For $k = 1$, equality already holds by Lemma 4 / Theorem 5(1).

For every $k \ge 2$, the explicit $\lambda$-free 2-component CD grammar system $G_k$ working in $(t \wedge \le k)$-mode generates the single fixed language
$$L = \{a^N b^N c^r \mid 1 \le r < N\}.$$
The asymmetric termination cost — terminating $B$ takes $1$ step while terminating $A$ requires a $k$-step chain $A \to aX_1 \to aX_2 \to \dots \to aX_{k-1} \to ab$ that cannot fit alongside $B$'s mandatory step inside the budget $\le k$ — forces $B$ to terminate strictly before $A$, yielding $1 \le r < N$. By the Pumping Lemma for context-free languages, $L$ is not context-free (hence not in $\mathcal{L}_k(\mathrm{CF})$ or $\mathcal{L}_k(\mathrm{CF}-\lambda)$ for any $k$).

## Disclosure of Extended Journal Version

This paper has a paywalled journal extension: H. Fernau, R. Freund, and M. Holzer, *"The Finite Index Restriction Meets Hybrid Modes in Cooperating Distributed Grammar Systems"*, *IJFCS* 26(8):1167–1188, 2015 (`doi:10.1142/S0129054115400171`). The open problem quote and definitions above are verified directly against the public-domain *EPTCS* 151 version (`doi:10.4204/EPTCS.151.17`); Gate 2 should check whether the 2015 journal version or any later paper resolved it.

See [PROOF.md](PROOF.md) for the complete self-contained proof and [verify.py](verify.py) for exact zero-float verification.
