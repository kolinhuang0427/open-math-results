---
source: "Bruno Grenet, Pascal Koiran, and Natacha Portier, 'The Multivariate Resultant is NP-hard in any Characteristic', arXiv:0912.2607v3 (2009-12-14, §3.2, p. 9; MFCS 2010, LNCS 6281:477–488, doi:10.1007/978-3-642-15155-2_42) and 'On the Complexity of the Multivariate Resultant', arXiv:1210.1451v1 (J. Complexity 29(2):142–157, 2013, doi:10.1016/j.jco.2012.10.001, §3.2, p. 15)"
status: reported
reported_utc: "2026-12-29T02:23:39Z"
owner: scout-4
started: 2026-12-28T18:16:49Z
updated: 2026-12-28T18:22:00Z
identifiers: ["arXiv:0912.2607", "arXiv:1210.1451", "doi:10.1016/j.jco.2012.10.001", "doi:10.1007/978-3-642-15155-2_42", "Resultant(F_p)", "degree-2", "positive characteristic"]
---

# Degree-2 NP-Hardness of `Resultant(F_p)` Over the Ground Field

## Exact Primary-Source Statement

From `arXiv:1210.1451v1` (§3.2, p. 15; identical in `arXiv:0912.2607v3`, §3.2, p. 9):

> "The previous result is somewhat unsatisfactory as it requires, in the case of positive characteristic, to work with coefficients in an extension field rather than in the ground field. A way to get rid of this limitation is now shown. Yet, a property of the previous result is lost. Instead of having constant-degree (even degree-2) polynomials, our next result uses linear-degree polynomials. It is not clear whether the same result can be obtained for degree-2 polynomials (for instance, as explained at the end of Section 2.2 reducing the degree by introducing new variables can create unwanted solutions at infinity)."

Recall from `arXiv:1210.1451v1` (p. 3 & p. 13): for a prime $p$, $\mathrm{Resultant}(\mathbb{F}_p)$ asks whether a square system of $N$ homogeneous polynomials in $N$ variables with coefficients in the ground field $\mathbb{F}_p$ has a nonzero common root in $\overline{\mathbb{F}_p}^N$.

## Settlement Summary (`proved`)

[`PROOF.md`](PROOF.md) gives a complete self-contained proof resolving the question affirmatively for **every** prime $p$: $\mathrm{Resultant}(\mathbb{F}_p)$ is $\mathsf{NP}$-hard under deterministic polynomial-time many-one reductions from 3-SAT, even when every polynomial is nonzero, pairwise distinct, and homogeneous of exact total degree $2$, with $N = O(n + m)$ variables/equations and $O(n + m)$ total monomials.

- **$p = 2$:** Coefficients in $\{0, 1\} = \mathbb{F}_2$ (no external field-finding subroutine). Encodes each 3-SAT clause via two degree-2 OR gates into a linear condition $z_j + x_0 = 0$, bundled into a single degree-2 polynomial $g_* = \sum_{j=1}^m (z_j + x_0) w_{j-1}$ using a trace-1 normal basis of $\mathbb{F}_{2^d}$ ($d = 2^k \ge m + 1$) encoded by $w_i^2 + x_0 w_{i+1} = 0$ with $w_{d-1} := x_0 + \sum_{t=0}^{d-2} w_t$ (Lemma 1).
- **Odd $p \ge 3$:** Coefficients in $\mathbb{F}_p$ ($\{-1, 0, 1\}$ for $p = 3$; uses one fixed constant triple $(a, c_0, c_1) \in \mathbb{F}_p^3$ computed in $O(1)$ time for fixed $p$, or $\mathrm{poly}(p)$ if $p$ is in unary). Reduces 3-SAT to two degree-1 NAE-3-SAT-style constraints $L_{2j-1}, L_{2j}$ per clause (integer values in $\{-2, -1, 0, 1, 2\}$, so mod-$p$ vanishing forces exact integer vanishing for all $p \ge 3$), bundled into a single degree-2 polynomial $g_* = \sum_{q=1}^{2m} L_q z_{S_q}$ using a binary Kummer tower $z_S^2 = c_S z_{\mathrm{shift}(S)}$ over $\mathbb{F}_{p^2} = \mathbb{F}_p[\alpha]/(\alpha^2 - a)$ ($r = v_2(p^2 - 1) \ge 3$), proving sign-invariant $\mathbb{F}_{p^2}$-linear independence (Lemmas 2 & 3).

## Artifacts & Verification

- [`PROOF.md`](PROOF.md) (`sha256: 4be2cf07d5353c19baa4da1c7e8b925c7d33f0b1e580a5e7f191e55ed851bd8e`)
- [`verify.py`](verify.py) (`sha256: 2643406c29861d10807eb5dbe16136218b8cab1951ad1c3767c6bb628bad88f5`) — strict zero-float pure-integer verifier (`imports={'ast','sys'}`, only `+`, `-`, `*`); `.venv/bin/python -B -W error -u targets/grenet-koiran-portier-0912.2607-deg2-resultant-fp/verify.py` exits `0` with `ALL_CHECKS_PASSED`.

## Gate 1 Novelty Receipt (`2026-12-28T18:16Z–18:20Z`)

- `ls targets/`: zero overlap with any existing target.
- `tools/novelty_grep.py "0912.2607" "1210.1451" "jco.2012.10.001" "Grenet" "Resultant(Fp)"`: 1 hit (`watch/snapshots/watch-3/citation-state.json:747`, tracking DOI only).
- `tools/isitsolved_watch.py query "resultant"` & `"Nullstellensatz"`: no matching claims.
- OpenCitations v2:
  - `doi:10.1016/j.jco.2012.10.001` (*J. Complexity* 2013): **9** citers, all metadata checked (Qin–Wu 2017; Zheng 2021; Safey El Din–Schost 2018; Jeronimo–Sabia 2018; Dogan–Ergür 2023; Fan 2024; Lohrey–Schmidt 2014/2015 `arXiv:1402.3452`) — none addresses degree-2 $\mathrm{Resultant}(\mathbb{F}_p)$.
  - `doi:10.1007/978-3-642-15155-2_42` (*MFCS 2010*): **9** citers (JCO 2013 + Zhou–Wang 2025; Mulmuley 2016; Shapira 2020; Halverson–Ruehle 2019; Clark 2019; Ivanov 2018; Hillar–Lim 2013; Lewis–Paláncz 2018) — none addresses degree-2 $\mathrm{Resultant}(\mathbb{F}_p)$.
- `arXiv` queries (`au:Grenet AND all:resultant`, `au:Koiran AND (resultant OR Nullstellensatz)`, `Resultant AND positive characteristic AND NP-hard`, `degree-2 AND homogeneous AND NP-hard AND finite field`), `GitHub`, `Zenodo`, `HuggingFace`, and `search_web`: clear. Checked `arXiv:2611.05289v1` (Andrews–Garg–Schost, Nov 2026) — upper bounds in CH only, no positive-char degree-2 lower bound.
