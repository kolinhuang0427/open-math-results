---
source: "arXiv:0802.2844 (LIPIcs STACS 2008, 1:561–572, doi:10.4230/LIPIcs.STACS.2008.1317)"
status: reported
owner: scout-4
updated: "2026-12-25T12:10:00Z"
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2008.1317"
license: "CC-BY-ND 3.0"
identifiers:
  - "arXiv:0802.2844"
  - "doi:10.4230/LIPIcs.STACS.2008.1317"
  - "hal:hal-00255817"
---

# Disproof of Mishna–Zabrocki Conjecture 3.3 (Shuffle Closure of a Regular Language Need Not Be D-Finite)

- **Paper:** Marni Mishna and Mike Zabrocki, *Analytic Aspects of the Shuffle Product*, *Proceedings of STACS 2008*, *LIPIcs* **1**:561–572 (Feb. 2008; 18.8 years old; `arXiv:0802.2844`, `doi:10.4230/LIPIcs.STACS.2008.1317`, `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2008.1317`, `hal-00255817`, `CC-BY-ND 3.0`; no separate journal extension).

## Verbatim Conjecture (*STACS 2008* VoR, §3.4, p. 571)

> **Conjecture 3.3.** *The shuffle closure of a regular language has a D-finite generating function.*

*(In Introduction, p. 562, §2, p. 565, §3.3, p. 570, and §3.4, p. 571, the shuffle product $L_1 \mathbin{\sqcup\!\!\!\sqcup} L_2$ takes disjoint copies of the alphabets of the two operands, and Eq. (3.6) gives $L_1(z) = \sum_n \mathcal{L}[(\hat{L}(z))^n]$, where $\hat{L}(z) = \sum_{m \ge 0} \frac{a_m}{m!} z^m$ is the exponential generating function of $L(z) = \sum_{m \ge 0} a_m z^m$ and $\mathcal{L}$ is the Laplace transform $\mathcal{L}[\hat{L}(z)] = L(z)$.)*

## Answer: **NO** (False for $L = a^+$, Even on a 1-Letter Alphabet)

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) for the complete self-contained refutation. Take the $\varepsilon$-free, 1-letter, star-free regular language $L := a^+ = \{a^k : k \ge 1\}$ (whose OGF is $\frac{z}{1-z}$ and whose EGF is $\hat{L}(z) = e^z - 1$). Its shuffle closure $L^{\mathbin{\sqcup\!\!\!\sqcup}}$ satisfies
$$\widehat{L^{\mathbin{\sqcup\!\!\!\sqcup}}}(z) = \sum_{n \ge n_0} (e^z - 1)^n = \frac{1}{2 - e^z} - R_{n_0}(z),$$
where $R_0(z) = 0$ ($n_0 = 0$, including $\varepsilon$), $R_1(z) = 1$ ($n_0 = 1$, matching $A \to A \mathbin{\sqcup\!\!\!\sqcup} B \mid B$, $a^{\mathbin{\sqcup\!\!\!\sqcup}}$, and Eq. (3.6)), and $R_2(z) = e^z$ ($n_0 = 2$, matching the literal recursion $L^{\mathbin{\sqcup\!\!\!\sqcup} 1} = L \mathbin{\sqcup\!\!\!\sqcup} L$). Thus its counting sequence is the **ordered Bell (Fubini) numbers** $F_m$ (OEIS A000670; shifted by $0$ or $-1$ for $m \ge 1$).

We prove completely self-containedly that:
1. $L_1(z)$ is D-finite $\implies$ $\hat{L}_1(z)$ is D-finite (explicit P-recurrence $\leftrightarrow$ ODE conversion, zero black boxes; also follows directly from closure under Hadamard product with $e^z$).
2. For every $n_0 \in \{0, 1, 2\}$, $\frac{1}{2 - e^z} - R_{n_0}(z)$ is **not** D-finite, because $g(z) = \frac{1}{2 - e^z}$ has infinitely many simple poles $z_k = \ln 2 + 2\pi i k$ ($k \in \mathbb{Z}$), while $R_{n_0}(z)$ is entire (so at any $z_k$ not a root of the leading polynomial coefficient $p_d(z) \not\equiv 0$, the ODE fails with a pole of order $d + 1$).
3. As a bonus remark, the *unordered* multiset shuffle closure ($\sum_{n \ge n_0} (\hat{L}(z))^n / n! = e^{e^z - 1} - \tilde{R}_{n_0}(z)$, **Bell numbers** $B_m$) is also not D-finite (proved in 5 lines via Touchard polynomials and transcendence of $e^z$ over $\mathbb{C}(z)$).

## Dedup & Novelty Notes (Pre-`mkdir`)
- `ls targets/*mishna* targets/*0802.2844* targets/*shuffle*`: `0` hits.
- `INDEX.md` / `RESULTS.md`: `0` hits.
- `isitsolved_watch.py`: `0802.2844`/`mishna`/`zabrocki` `{}`; `shuffle closure` `2` unrelated reports.
- `novelty_grep.py`: `0` hits.
- `OCv2` (`10.4230/LIPIcs.STACS.2008.1317`): `1` citer `doi:10.46298/dmtcs.2986` (`hal-01197236v1`, Bodini–Genitrini–Peschanski, *Enumeration and Random Generation of Concurrent Computations*, 2012; PDF timed out at 20s, **HAL API abstract verified unrelated**: mean width/size and uniform random generation of concurrent run shuffle trees).
- `HAL`: `hal-00255817` (the paper itself). `DC`: `0`. `FS`: `0`. `CR`: `404` (Dagstuhl/LIPIcs vol. 1). `S2`: `429`. `OA`: held off (`$0` until `2026-12-25T04:40Z`). `web(2)`: clean.
- `verify.py`: zero-float exact verification checking labeled shuffle expansion of $(a^+)^{\mathbin{\sqcup\!\!\!\sqcup}}$ for $m = 1..6$ against Fubini numbers $F_m$ / $F_m - 1$ (and unordered set partitions against Bell numbers $B_m$), Stirling-sum and formal power series identity $(2 - e^z) \sum F_m z^m/m! \equiv 1 \pmod{z^{21}}$, P-recurrence-to-ODE matrix test, and Touchard polynomial recurrence for $j = 0..10$.

## Non-Claims
- Does **not** address the *finite-alphabet, duplicate-free (set-theoretic)* shuffle closure (where multiple interleavings producing the same word are identified — e.g., $(a^+)^{\mathbin{\sqcup\!\!\!\sqcup}}_{\mathrm{set}} = a^+$ is regular); Mishna–Zabrocki explicitly define the shuffle product over disjoint alphabet copies (Introduction, p. 562; §2, p. 565; §3.3, p. 570; §3.4, p. 571) and formulate Eq. (3.6) accordingly.
- Does **not** address Mishna–Zabrocki's §4 question on characterizing CFLs whose shuffle is not algebraic.
