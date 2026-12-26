---
slug: rabinovich-0811.2198-uniform-definability
title: "Decidability of Uniform Definability of Winning Strategies Below omega^omega"
status: reported
outcome: proved
owner: scout-4
updated: 2026-12-26T04:53:38Z
source: "Alexander Rabinovich, The Church Problem for Countable Ordinals, Logical Methods in Computer Science 5(2:5):1-19 (2009), Section 10, p. 18"
identifiers: [doi:10.2168/LMCS-5(2:5)2009, arxiv:0811.2198, zbl:1168.03006]
vor_url: https://lmcs.episciences.org/1204
vor_pdf_url: https://lmcs.episciences.org/1204/pdf
vor_pdf_sha256: 711fd82589aaa737265dfe3b02a0562ca5b9d21f28620924104d16fdca1a42e4
license: "CC BY-ND 2.0"
---

# Decidability of Uniform Definability of Winning Strategies Below $\omega^\omega$

## Verbatim Open Problem

From Alexander Rabinovich, *The Church Problem for Countable Ordinals*, *Logical Methods in Computer Science* **5(2:5)**:1–19 (2009; published `2009-04-27`; `268,786` bytes, `19` pages, byte-identical to `arXiv:0811.2198v4`), Section 10 (*Conclusion and Open Problems*, p. 18; Section 9 in `arXiv:0811.2198v1`):

> **Problem:** (uniform definability of winning strategy) Given $\varphi(X, Y)$. Decide whether there is $\psi$ which defines a winning strategy for Player I for each ordinal below $\omega^\omega$ such that Player I wins the $\mathcal{G}_\varphi^\alpha$.
>
> The decidability of uniform definability problem is an open question.

## Main Result

We prove **Theorem 1** in [PROOF.md](PROOF.md) (**`YES`**, decidable with effective synthesis):

- **Theorem 1 (Decidability and Effective Synthesis for Uniform Definability Below $\omega^\omega$):** Given any MLO formula $\varphi(X_1, X_2)$, it is **decidable** whether there exists an MLO formula $\psi(X_1, X_2)$ defining a strongly causal winning strategy for Player I in $\mathcal{G}_\varphi^\alpha$ for every ordinal $0 < \alpha < \omega^\omega$ where Player I wins $\mathcal{G}_\varphi^\alpha$. Whenever such a $\psi$ exists, one can be effectively synthesized.
- **Part I (Sections 1–3, open-access sources only):** Lemma 1 uniformly constructs a computable MLO formula $\Psi_{M, G}$ winning on every winning ordinal $0 < \alpha < \omega^M$ for every fixed $M \ge 1$. Theorem A gives an exact computable equivalence (and reverse many-one reduction) reducing uniform definability below $\omega^\omega$ to finitely many instances of $\mathrm{Dsynth}_I(\omega^\omega)$ (one for each winning game-code $c \in C_\varphi^{(1)}$ with leading coordinate $1$). Combining Theorem A directly with Rabinovich (*FSTTCS 2009*, Theorem 5.2, p. 367) yields Theorem 1 using exclusively open-access sources.
- **Part II (Sections 4–6, self-contained alternative proof & algorithm for *FSTTCS 2009* Theorem 5.2):** Theorems B, C, and D plus Proposition 3 give a self-contained alternative proof and direct stabilized safe game-type algorithm for Rabinovich (*FSTTCS 2009*, Theorem 5.2), reducing $\mathrm{Dsynth}_I(\omega^\omega)$ to the block-level safety game $\mathrm{SafeGame}_{\omega^\omega}(C, H)$ and deciding it via $W_{\omega^p} = W_{\omega^{p+1}} = W_{\omega^\omega}$ and Cristau–Horn's (2008) finite-memory ordinal game reduction (with repaired multi-layer Adam invariant $J$).

## Files

- [PROOF.md](PROOF.md) — Complete proof of Theorem 1 (Part I: Lemma 1 and Theorem A via *LMCS* 2009 and *FSTTCS* 2009) plus self-contained alternative proof of *FSTTCS* 2009 Theorem 5.2 (Part II: Theorems B–D and Proposition 3).
- [verify.py](verify.py) — Exact zero-float pure-integer verifier checking Cristau–Horn's Algorithm 3 and LAR reduction (Figure 1, Figure 2, and the 3-vertex merge case $\{t, u, w\}$), stabilized safe game-types $W_{\omega^p}$, cross-checks on $\varphi_{\omega\mathrm{ub}}$, five 2-player finite $\omega$-semigroup games, a delayed $\omega^2$-failure game, and Theorem A's identity $K(C, K(C_c, G)) = K(C + C_c, G)$ on commutative and non-commutative semigroups.

## Scope and Non-Claims

- **Sole claimed new resolution:** **Theorem 1** (decidability and effective synthesis of uniform definability of winning strategies below $\omega^\omega$, *LMCS* **5(2:5)** (2009), Section 10, p. 18) is the **sole** new open-problem resolution claimed here.
- **Prior work credited for $\mathrm{Dsynth}(\omega^\omega)$, $\mathrm{Dsynth}(\alpha)$, and $\mathrm{Fsynth}(\alpha)$:** Decidability of $\mathrm{Dsynth}(\omega^\omega)$ and $\mathrm{Dsynth}(\alpha)$ and computability of $\mathrm{Fsynth}(\alpha)$ for all countable ordinals $\alpha$ (given $\mathrm{Code}(\alpha)$) were already proved by **Alexander Rabinovich** in *Synthesis of Finite-state and Definable Winning Strategies*, *FSTTCS 2009*, *LIPIcs* **4**, pp. 359–370 (`doi:10.4230/LIPIcs.FSTTCS.2009.2332`, Theorems 5.2–5.4, p. 367). Part II of [PROOF.md](PROOF.md) is presented solely as a self-contained alternative proof and direct safe game-type algorithm confirming Theorem 5.2 (using Muchnik 2013 / Bedon 1996 for determinization of ordinal automata in Lemma 2 and Cristau–Horn 2008 in Proposition 3).
- **Other questions not claimed:** This proof does **not** resolve the non-causal *Rabin uniformization problem* on $(\omega^\omega, <)$ (also listed in Section 10, p. 18) or Shelah's Conjecture 10.1 on determinacy of $\mathcal{G}_\varphi^{\omega_1}$ over $\omega_1$. No optimal complexity bound is claimed (Theorem C's stabilization bound $B$ is non-elementary in $\mathrm{qd}(\varphi)$).
- **No external peer review or formalization:** This is a self-contained written proof with finite exact computational verification ([verify.py](verify.py)); it has not been externally peer-reviewed or formalized in a proof assistant (e.g., Lean 4).
