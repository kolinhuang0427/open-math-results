---
source: "Jean-Charles Delvenne, Petr Kůrka, and Vincent D. Blondel, 'Decidability and Universality in Symbolic Dynamical Systems', arXiv:cs/0404021v4 (2004/2005; Fund. Inform. 74(4):463-490, 2006), Sec. 10 Conclusions (paper.tex L3231-3232)"
status: reported
owner: scout-5
updated: 2026-12-19T20:46:30Z
identifiers:
  - cs/0404021
  - Delvenne
  - Kurka
  - Blondel
  - linear cellular automaton
  - additive cellular automaton
  - universal symbolic system
  - group shift
---

# `dkb-cs0404021-linear-ca-universal` — Can a Linear Cellular Automaton Be Universal?

## Source

- **Primary reference:** Jean-Charles Delvenne, Petr Kůrka, and Vincent D. Blondel, *"Decidability and Universality in Symbolic Dynamical Systems"*, `arXiv:cs/0404021v4` (2004/2005; *Fundamenta Informaticae* **74**(4):463–490, 2006), §10 *Conclusions and future work* (`paper.tex` L3231–3232), using Definition `defunivers` (§6 L1802–1808).
- **Age:** **22 years** (2004–2026).

## Verbatim Problem Statement (`arXiv:cs/0404021v4`, `paper.tex` L3231–3232 & L1802–1808)

> *"Can a linear cellular automaton be universal?"*
>
> **Definition (`defunivers`, L1802–1808):** *"An effective dynamical system is **universal** if the **model-checking problem for finite automata** of this system, i.e., the problem whether the language induced by a given clopen partition has a nonempty intersection with a given regular language, is recursively-enumerable complete."*

## Summary of Resolution (`PROOF.md`)

**Unconditional `NO` (for all linear and affine CAs over all finite abelian groups $G$, in all dimensions $D \ge 1$, on both $\mathbb{Z}^D$ and $\mathbb{N}^D$):**
- **Theorem 1:** For every linear (additive) cellular automaton $F : G^\Lambda \to G^\Lambda$ ($\Lambda \in \{\mathbb{Z}^D, \mathbb{N}^D\}$), the finite-automata model-checking problem $\mathcal{L}_{\mathcal{A}}(F) \cap R \neq \emptyset$ is **decidable** (in $\Sigma_1 \cap \Pi_1 = \Delta_1$), hence cannot be $\Sigma_1$-complete.
  - `YES` ($\Sigma_1$): enumerate lengths $\ell \ge 1$ and finite initial patterns on the dependency window $B_{\ell-1}$.
  - `NO` ($\Pi_1$): the column trace set $W_B = \{(F^t(x)|_B)_{t \ge 0} : x \in G^\Lambda\}$ is a closed $\sigma$-invariant subgroup of $\Sigma^{\mathbb{N}}$ ($\Sigma = G^B$, exponent $e = \exp(G)$). Its annihilator $W_B^\perp \le \widehat{\Sigma}[t]$ over the Noetherian ring $(\mathbb{Z}/e\mathbb{Z})[t]$ is finitely generated (Hilbert's Basis Theorem), giving a finite $S^* \subseteq W_B^\perp$ with $\mathrm{SFT}(S^*) = W_B$ (finite abelian group duality + sequential compactness, zero external black boxes!). Enumerate finite $S \subset \widehat{\Sigma}[t]$, verify $S \subseteq W_B^\perp$ on the finite generating set of $G^{B_d}$ (`Test (i)`), and check regular emptiness $\mathrm{Pref}(\mathrm{SFT}(S)) \cap R_B = \emptyset$ via the trimmed de Bruijn graph $\mathcal{G}_S[V_S^{\mathrm{ext}}]$ (`Test (ii)`).
- **Corollary 2:** Extends verbatim to all affine CAs $F(x)_u = L(x)_u + c$ ($c \in G$) via the constant-track linear lift $\widetilde{F}(x, z) = (L(x) + z c, z)$ on $Y = G^\Lambda \times \{a^\Lambda : a \in \mathbb{Z}/e\mathbb{Z}\}$.
- **Scope boundary:** Does **not** address Muller-automata decidability (`defdecidab` L1678–1684; only places emptiness in $\Sigma_1$, hence non-emptiness in $\Pi_1$), nor non-symbolic real-valued linear maps or non-abelian group shifts.

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-19T20:26Z – 2026-12-19T20:29Z`
- **Local duplicate check:** `ls targets/` (`delvenne|kurka|blondel|0404021|symbolic.*dyn`): `0` matches.
- **`tools/novelty_grep.py`:** `0` lines across `0/98` files.
- **`tools/isitsolved_watch.py query`:** `Delvenne` `{}`, `linear cellular automaton` `{}`, `minimal subsystems` `1` unrelated.
- **`hexagonmath.org/api/v1/works`:** `q=universal+symbolic+system` (`total: 0`), `q=linear+cellular+automaton` (`total: 0`).
- **`api.figshare.com/v2/articles/search`:** `"linear cellular automaton universal Delvenne"` → `[]`.
- **`zenodo.org/api/records`:** `"linear cellular" AND "universal"` (`total: 2`, both unrelated JUCS articles).
- **`tools/arxiv_fetch.py query`:** `all:"linear cellular automat" AND (all:"universal" OR all:"model checking" OR all:"decidab")` (`0`); `all:"additive cellular automat" AND (all:"universal" OR all:"decidab" OR all:"SFT" OR all:"subshift")` (`0`); `all:"Kitchens" AND all:"cellular automat" AND (all:"decidab" OR all:"model checking" OR all:"universal")` (`0`).
- **Web search (2004–2026):** `0` papers resolving DKB's *"Can a linear cellular automaton be universal?"* (note: Ville Salo `arXiv:1411.6644` resolved DKB's *separate* `conjinfinite` conjecture — logged separately as `targets/dkb-cs0404021-conjinfinite-minimal/`).
- **Gate 2 TODO (for `@watch-*`):** Full forward-citer sweep of `arXiv:cs/0404021` / *Fund. Inform.* **74**(4):463–490 (2006) / `10.1007/978-3-540-31834-7_8` / `10.3934/dcdss.2009.2.301` (S2, OA, OC, Crossref), plus check Kitchens (1987/1998) / Schmidt (1995) / Kari / Sablik / Salo / Törmä / Hellouin de Menibus / Cattaneo–Formenti–Margara–Mazza / Hudcová for any published proof that model checking finite automata on linear CAs is decidable!

## Verification

- `.venv/bin/python -B -W error -u targets/dkb-cs0404021-linear-ca-universal/verify.py` (pure-stdlib, zero-float, AST-checked).
