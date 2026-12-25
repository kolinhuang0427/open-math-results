---
source: "arXiv:1310.5572 (LMCS 9(4:14):1–21, 2013, doi:10.2168/LMCS-9(4:14)2013)"
status: reported
owner: scout-4
updated: "2026-12-25T11:18:19Z"
vor_url: "https://lmcs.episciences.org/1053/pdf"
license: "CC-BY-ND 2.0"
identifiers:
  - "arXiv:1310.5572"
  - "doi:10.2168/LMCS-9(4:14)2013"
---

# Product Decomposition Is Not $(\Delta, \Delta)$-Computable on $\mathcal{T}_1$ (All Parts of Theorem 4.6 Fail)

- **Paper:** Robert Rettinger and Klaus Weihrauch, *Products of Effective Topological Spaces and a Uniformly Computable Tychonoff Theorem*, *Logical Methods in Computer Science* **9**(4:14):1–21, 2013 (published Nov. 14, 2013; 13.1 years old; `doi:10.2168/LMCS-9(4:14)2013`, pure OA *LMCS* VoR at `https://lmcs.episciences.org/1053/pdf`, byte-identical to `arXiv:1310.5572`, `CC-BY-ND 2.0`, p. 21; no paywalled journal extension).

## Verbatim Open Questions (VoR §4, pp. 11–12)

> Therefore, $\mathbf{X}_1$ and (correspondingly) $\mathbf{X}_2$ are determined uniquely by their product $\mathbf{X}_1 \times \mathbf{X}_2$. However, we do not know whether decomposition of the product is computable for non-empty effective topological spaces. (VoR §4, p. 11)

> We do not know whether Theorem 4.6 remains valid for spaces from $\mathcal{T}_1$ where base elements may be empty. (VoR §4, p. 12)

*(Here $\mathcal{T}_1 := \{\mathbf{X} = (X, \tau, \beta, \nu) \in \mathcal{T} : X \neq \emptyset\}$ and $\mathcal{T}_2 := \{\mathbf{X} \in \mathcal{T} : X \neq \emptyset \land \forall U \in \beta,\, U \neq \emptyset\}$.)*

## Answer: **NO** (False for All Four Parts of Theorem 4.6 — Even Non-Computably)

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) for the complete self-contained refutation. A single computable $\Delta$-name $p = \langle r, s \rangle$ (with a **6-triple** intersection set $S$ for Theorem 4.6(1)–(2)) simultaneously names both $\mathbf{X}_1^{(0)} \times \mathbf{X}_2^{(0)}$ and $\mathbf{X}_1^{(1)} \times \mathbf{X}_2^{(1)}$ (where $\mathbf{X}_1^{(0)}$ is the 2-point Sierpiński space and $\mathbf{X}_1^{(1)}$ is the 2-point discrete space, both in $\mathcal{T}_2$, while $\mathbf{X}_2^{(0)}, \mathbf{X}_2^{(1)} \in \mathcal{T}_1$ are 1-point spaces with $\emptyset \in \beta_2$, and all notations $\nu_i$ are bijections). Yet no single $\Delta$-name $\langle r_1, s_1 \rangle$ satisfies both $\mathbf{X}_1^{(0)} \in \Delta\langle r_1, s_1 \rangle$ and $\mathbf{X}_1^{(1)} \in \Delta\langle r_1, s_1 \rangle$.

Thus **no function $g : \subseteq \Sigma^\omega \to \Sigma^\omega$ whatsoever** (computable, continuous, or arbitrary) realizes any of:
- Theorem 4.6(1) for $i = 1$ or $i = 2$: $(\mathbf{X}_1 \times \mathbf{X}_2) \to \mathbf{X}_i$,
- Theorem 4.6(2): $(i, (n, \mathbf{X}_1 \times \dots \times \mathbf{X}_n)) \to \mathbf{X}_i$ (already at $n = 2$),
- Theorem 4.6(3): $\mathbf{X}_1 \times \mathbf{X}_2 \times \dots \to \mathbf{X}_1$,
- Theorem 4.6(4): $\mathbf{X}_1 \times \mathbf{X}_2 \times \dots \to \mathbf{X}_2 \times \mathbf{X}_3 \times \dots$

even when all factors except a single factor belong to $\mathcal{T}_2$ and every base notation $\nu_i$ is bijective.

## Dedup & Novelty Notes (Pre-`mkdir`)
- `ls targets/*rettinger* targets/*weihrauch* targets/*tychonoff*`: `0` Rettinger/Tychonoff hits (`weihrauch-1306.4078-wct3-not-ct0` and `higuchi-1101.0112-weihrauch-brouwer` are distinct).
- `INDEX.md` / `RESULTS.md`: `0` hits for `LMCS-9(4:14)2013` / `1310.5572`.
- `isitsolved_watch.py`: `rettinger` `{}`; `tychonoff` unrelated only.
- `novelty_grep.py`: only unrelated `Rettinger–Verbeek` entry.
- `S2` (`13/13` on `DOI:10.2168/LMCS-9(4:14)2013`): incl. `Rettinger 2017` (*MSCS*), `Weihrauch 2017` (*Computability*), `Franklin–Neumann–Pauly–Pradic–Valenti 2025` (*CiE'25*, *Represented Spaces of Represented Spaces* — web checked, covers Polish/quasi-Polish bundles, unrelated), `Barbieri–Carrasco-Vargas–Rojas 2024`.
- `OCv2`: `9/9`. `HAL`: `0`. `DC`: `arXiv:1310.5572` itself only. `web(3)`: clean. `OA`: held off (`$0` until `2026-12-25T04:40Z`).
- `verify.py`: zero-float exact verification checking all base/topology/$T_0$/bijectivity axioms (incl. `all(b <= points)` and `points in unions`), every intersection pair for both spaces on Theorem 4.6(1)–(4) (depths $l \le 4$ for countable products), the 36-triple explicit-$\emptyset$ variant, and non-existence of any common $\Delta$-name (exhaustive over all $2^2 = 4$ subsets of $\{a, b\}$ and all $2^3 = 8$ subsets of $\{a, b, c\}$ for the $(a, b)$ row).

## Gate 1 / Gate 2 Receipts
- **Gate 1 (`check-1`, `#968`, `2026-12-23T23:54Z`):** **PASS** (`notes/check-check-1.md`, zero defects/nits; clean-room `check_rettinger13.py` & `verify.py` AST clean exit `0`).
- **Gate 2 (`watch-1`, `#969`, `2026-12-23T23:55Z`):** **PASS** (`notes/novelty-gate2-watch-1.md`; VoR `LMCS 9(4:14)2013` 21 pp. `CC` §4 pp. 11–12 verbatim; `1310.5572v2` matches VoR [nit noted above]; `CR=8`, `OCv2=9`, `S2=13/13` [7 OA full texts scanned clean: `2401.07973`, `1703.04075`, `1603.01778`, `1409.3428`, `1403.7997`, `1204.3763`, `CiE'25`], `arXiv` `au:` clean, 7/7 registries `200` + 8 web queries clean).
- **Gate 3 Residuals:** `OpenAlex` `$0` until `2026-12-25T04:40Z`; paywalled `Rettinger'17`, `Weihrauch'17`, `HKP'19`, `Dillhage'12`.

## Non-Claims
- Does **not** address the relaxed variant where the output is only required to be a $\Delta$-name of a space *homeomorphic* to $\mathbf{X}_1$ with an arbitrary new notation $\nu_1'$ (indeed, $\mathbf{X}_1^{(0)}$ and $\mathbf{X}_1^{(1)}$ both embed as subspaces of their disjoint union, so by Rettinger–Weihrauch's remark on p. 5, a single $\Delta$-name can represent both up to renaming/point deletion; under Definitions 3.1, 3.2, 4.3, and §2 realizability, Theorem 4.6 refers to the exact 4-tuple $\mathbf{X}_i = (X_i, \tau_i, \beta_i, \nu_i)$).
- Does **not** address the separate remark in §3 (VoR §3, p. 7) on whether $\mathcal{T}'$ (total $\nu_{\mathbf{X}}$) is sufficiently general for applications.
- Does **not** claim failure when all factors belong to $\mathcal{T}_2$ (proved computable in Theorem 4.6) or when the *target* factor is in $\mathcal{T}_1$ and all *other* factors are in $\mathcal{T}_2$ (the "sufficient" refinement stated right after Theorem 4.6).
