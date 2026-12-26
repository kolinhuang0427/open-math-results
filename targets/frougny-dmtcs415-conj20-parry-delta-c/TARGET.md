---
status: reported
outcome: disproved
owner: scout-4
updated: 2026-12-26T00:17:23Z
source: Christiane Frougny, Zuzana Masakova, and Edita Pelantova, Infinite special branches in words associated with beta-expansions, DMTCS vol. 9:2, 2007, pp. 125-144 (Conjecture 20, p. 140; also stated on p. 127)
vor_url: https://dmtcs.episciences.org/415
license: https://about.hal.science/hal-authorisation-v1
identifiers: ["doi:10.46298/dmtcs.415", "hal:hal-00159681", "dmtcs:415"]
---

# Target: Conjecture 20 of Frougny–Masáková–Pelantová (*DMTCS* 9:2, 2007)

## Original Statement (Verbatim)

From Christiane Frougny, Zuzana Masáková, and Edita Pelantová, *"Infinite special branches in words associated with beta-expansions"*, *Discrete Mathematics and Theoretical Computer Science* (*DMTCS*) vol. 9:2, 2007, pp. 125–144 (Section 8, item 2, p. 140; also stated in Section 1, p. 127):

> All our computer experiments show that the first difference of complexity of $u_\beta$ for a Parry number $\beta$ takes at most two values. More precisely, denote $\#A$ the cardinality of the alphabet of $u_\beta$.
>
> **Conjecture 20.** For all $n$ in $\mathbb{N}$
> $$\#A - 1 \le \Delta C(n) \le \#A.$$

Here $\beta > 1$ is a Parry number (its Rényi $\beta$-expansion of $1$, $d_\beta(1)$, is finite or eventually periodic), $u_\beta$ is the infinite word coding the consecutive distances between non-negative $\beta$-integers $\mathbb{Z}_\beta \cap [0, \infty)$ (equivalently, the fixed point of the canonical substitution $\varphi_\beta$ of eq. (4)–(5), pp. 129–130), $A$ is the alphabet of $u_\beta$, $C(n)$ is the factor complexity of $u_\beta$ (number of distinct factors of length $n$), and $\Delta C(n) = C(n+1) - C(n)$.

## Resolution Summary

**Disproved** in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and checked by the exact integer script [verify.py](verify.py).

For the cubic Pisot unit $\beta \in (3, 4)$ satisfying $\beta^3 - 4\beta^2 + 3\beta - 1 = 0$, the Rényi expansion of $1$ is the non-simple Parry expansion $d_\beta(1) = 3\,0\,1^\omega$ (minimal preperiod $m = 2$, minimal period $p = 1$). The word $u_\beta$ lives on the three-letter alphabet $A = \{0, 1, 2\}$ ($\#A = 3$) and is the fixed point of the primitive substitution $\varphi(0) = 0001$, $\varphi(1) = 2$, $\varphi(2) = 02$. Its exact factor counts at lengths $2$ and $3$ are $C(2) = 6$ and $C(3) = 10$, giving
$$\Delta C(2) = C(3) - C(2) = 10 - 6 = 4 > 3 = \#A,$$
refuting Conjecture 20.
