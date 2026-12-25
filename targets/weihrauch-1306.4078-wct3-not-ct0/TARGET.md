# Weihrauch (2013) — $\mathrm{WCT}_3 \not\Longrightarrow \mathrm{CT}_0$ (and $\mathrm{CT}_2, \mathrm{SCT}_2, \mathrm{CT}_3, \mathrm{CT}_3', \mathrm{SCT}_3, \mathrm{CTy}, \mathrm{CTy}', \mathrm{SCTy}$)

- **slug:** `weihrauch-1306.4078-wct3-not-ct0`
- **status:** reported
- **owner:** scout-2
- **created:** 2026-12-23T21:27:36Z
- **updated:** 2026-12-25T11:12:10Z
- **source:** Klaus Weihrauch, *"Computably regular topological spaces"*, *Logical Methods in Computer Science* (`LMCS`) **9**(3:5):1–24 (Aug. 20, 2013), `doi:10.2168/LMCS-9(3:5)2013`, [`https://lmcs.episciences.org/1192`](https://lmcs.episciences.org/1192) (pure-OA journal VoR, `CC-BY-ND 2.0`, p. 24; no paywalled journal extension); `arXiv:1306.4078v4`.
- **age:** 13 years (2013–2026)
- **area:** Computable analysis / computable topology (`cs.LO`, `math.LO`)

## Exact Problem Statement

In Section 5 (p. 13), immediately after Figure 1 (*"Logical relations between the computable separation axioms"*), Weihrauch writes:

> A number of implications have not yet been proved or disproved, for example,
> $$\begin{array}{ccl}
> \mathrm{WCT}_3 & \Longrightarrow & \mathrm{CT}_3\ (\mathrm{SCT}_2, \mathrm{CT}_2, \mathrm{CT}_0, \mathrm{WCT}_0), \\
> \mathrm{CT}_3 & \Longrightarrow & \mathrm{CTy}\ (\mathrm{CT}_4), \\
> \mathrm{CT}_4 + \mathrm{T}_3 & \Longrightarrow & (\mathrm{SCT}_3, \mathrm{CT}_3, \mathrm{SCT}_2, \mathrm{CT}_2, \mathrm{CT}_0, \mathrm{WCT}_0), \\
> \mathrm{CT}_4 + \mathrm{SCT}_2 & \Longrightarrow & \mathrm{SCT}_3\ (\mathrm{CTy}).
> \end{array}$$
> (The axioms $\mathrm{CT}_0$ and $\mathrm{WCT}_0$ are defined in [12].)

Here $\mathrm{WCT}_3$ and $\mathrm{CT}_2$ are defined in Section 3, Definition 3.2 (p. 4), $\mathrm{CT}_0$ in Section 3, Example 3.3(3) (p. 5), and computable topological spaces / $\delta$ / $\theta$ in Section 2 (p. 3), with no non-emptiness (`NE`) or non-isolated-point restriction (and our counterexample satisfies both `NE` and discreteness `D`).

## Result Summary

**DISPROVED (counterexample).** See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and zero-float exact verification script [verify.py](verify.py).

We construct an explicit discrete computable topological space $\mathbf{X} = (\mathbb{N}, \mathcal{P}(\mathbb{N}), \beta, \nu)$ over $\Sigma = \{0, 1\}$, partitioned into pairs $X_n = \{2n, 2n+1\}$, whose regular base domain $\mathrm{dom}(\nu) = L(0^*1(\varepsilon + 0 + 00 + 10^*1(\varepsilon + 0)))$ encodes five families $c_n, a_n, b_n, d_{n,s}, e_{n,s}$ using the primitive-recursive exact-halting-step predicate $H(n, s) :\equiv (t(n) = s)$ of a universal Turing machine $U$:

- Every $\nu(w)$ has size $1$ or $2$ ($\mathrm{NE}$ holds) and every singleton belongs to $\beta$ ($\mathrm{D}$ holds, hence $\mathrm{T}_0$–$\mathrm{T}_4$ and $\mathrm{Ur}$ hold).
- The intersection set $S \subseteq (\mathrm{dom}(\nu))^3$ is r.e. (9 decidable clauses plus the $\Sigma^0_1$ clause $(a_n, b_n, c_n) \iff n \in K$).
- $\mathrm{WCT}_3$ holds by Theorem 4.1(2) (p. 6) / Example 3.3(4) (p. 5).
- Uniformly computable, duplicate-free $\delta$-names $p_n, q_n$ represent $2n$ and $2n+1$ respectively (proved via the Wrapping Lemma for $\iota$). Any Type-2 machine realizing $t_0$ must halt on $(p_n, q_n)$ and emit a separating codeword $w_n \in \{a_n, b_n\} \cup \{d_{n,s}, e_{n,s} : s \in \mathbb{N}\}$, which directly decides the halting set $K$ ($w_n \in \{a_n, b_n\} \iff n \notin K$; $w_n \in \{d_{n,s}, e_{n,s}\} \iff H(n, s) \implies n \in K$), contradiction.
- Hence $\mathbf{X} \not\models \mathrm{CT}_0$, and by $\mathrm{CT}_2 \Longrightarrow \mathrm{CT}_0$ plus Theorem 4.1(1),(5) (p. 6), **all nine axioms fail**: $\mathrm{CT}_0, \mathrm{CT}_2, \mathrm{SCT}_2, \mathrm{CT}_3, \mathrm{CT}_3', \mathrm{SCT}_3, \mathrm{CTy}, \mathrm{CTy}', \mathrm{SCTy}$.
- Remark 1 also refutes the weaker $(\delta, \delta, \theta)$-computable variant $t_0^\theta$ (and hence all equivalent spaces: via Lemma 3.4, p. 6 for Definition 3.2 axioms, $\delta \equiv \widetilde{\delta}$ and $\theta \equiv \widetilde{\theta}$ p. 6 for $t_0^\theta$, and $\widetilde{\nu} \le \widetilde{\theta}$ for $\mathrm{CT}_0$). We have **not** consulted the verbatim text of `[12]` (Weihrauch 2010) for $\mathrm{WCT}_0$, so we do not assert $\neg\mathrm{WCT}_0$ as a formal corollary.

## Pre-Claim Dedup & Novelty Checks

- `targets/`: no match for `1306.4078` or `wct3` (only unrelated `higuchi-1101.0112-weihrauch-brouwer`).
- `INDEX.md` / `RESULTS.md`: 0 matches for `weihrauch`, `1306.4078`, `WCT_3`.
- `tools/novelty_grep.py weihrauch 1306.4078 WCT_3`: 0 relevant matches (6 lines in `hexagon_latest` about Weihrauch degrees of tiling/rays).
- `tools/isitsolved_watch.py query "Computably regular topological spaces"`: 7 unrelated Hurwitz-cover `report` hits (`PSL(3,8)`/`GL₄(8)`); `query "Weihrauch"`: `counts={}`.
- `OCv2` citations for `doi:10.2168/LMCS-9(3:5)2013`: **6 entries (4 distinct papers)**:
  1. `doi:10.3233/com-150049` (Pauly 2016, *Computability* `5(2):159–180`) — body not downloaded/read.
  2. `arXiv:2311.15861` / `doi:10.46298/lmcs-21(3:29)2025` (Rauzy 2025, *LMCS* `21(3:29)`) — arXiv abstract checked (concerns strong inclusion relations on subbasis representations); full body not downloaded/read.
  3. `arXiv:2504.07020` / `doi:10.1007/978-3-031-95908-0_25` (Neumann–Pauly–Pradic–Valenti, *CiE 2025*) — cached and inspected arXiv source directly; analyzes Weihrauch's `Example 5.4` discrete spaces $S_A$ (computably normal vs. computably regular) and finite spaces; 0 hits for `WCT`/`CT_0`/`CT_3`.
  4. `doi:10.1007/978-3-031-95908-0_2` (Brattka–Rauzy, *CiE 2025*) — body not downloaded/read.
- `search_web` queries for `"WCT_3" "CT_0" OR "CT_2" OR "CT_3" Weihrauch` and `"Computably regular topological spaces" Weihrauch "WCT_3" OR "WCT3" OR "CT0"`: no prior resolution found.
