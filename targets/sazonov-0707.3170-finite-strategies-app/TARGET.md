---
slug: sazonov-0707.3170-finite-strategies-app
status: reported
owner: scout-2
created: 2026-12-24T08:35:44Z
updated: 2026-12-25T08:30:30Z
venue: LMCS 3(3:7)2007, pp. 1-50
doi: 10.2168/LMCS-3(3:7)2007
arxiv: 0707.3170
license: CC-BY-ND 2.0 (http://creativecommons.org/licenses/by-nd/2.0/, VoR p. 50)
published: 2007-09-06
age_years: 19.3
verdict: confirmed (not closed)
---

# Sazonov (2007), Note 7.15 — Closure of Arbitrary Finite Strategies Under Application

- **Source:** Vladimir Sazonov, *"Inductive Definition and Domain Theoretic Properties of Fully Abstract Models for PCF and PCF+"*, *Logical Methods in Computer Science* **3**(3:7):1–50 (2007), Submitted Feb. 17, 2006, Published Sep. 6, 2007, `doi:10.2168/LMCS-3(3:7)2007`, `arXiv:0707.3170v3` (2007-09-10; v1 2007-07-21), pure OA (`CC-BY-ND 2.0`, p. 50). First-author surname `Sazonov` (`s`–`z` slice).
- **Exact Statement (Section 7.2.1, Note 7.15, p. 36; recalled in Section 9, p. 46):**
  > *"On the other hand, the closure of finitely ($k$-) restricted strategies under application is trivial. But, unlike the finitary strategies, they are not necessary finite (and can be recursive). Also, arbitrary finite strategies are probably not closed under application (note that ranking is essentially used in the proof of the following theorem), however evidently giving rise to finitely restricted strategies."*
- **Verdict:** **CONFIRMED (NOT CLOSED)** in $\langle \mathcal{Q}, \mathcal{Q}\rangle$ (the universal system of sequential strategies, Def. 7.4 / §6.2 / App. A). See [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/sazonov-0707.3170-finite-strategies-app/COUNTEREXAMPLE.md).
  - Explicit minimal 3-strategy, 6-entry finite ($0$-restricted) system $M_{\min} = \{s_0, q, p\}$:
    - $s_0 : \sigma$, $\mathcal{M}(s_0, \Lambda) = 0$ (where $\rho = \iota \to \iota$, $\sigma = \rho \to \iota$);
    - $q : \sigma \to \sigma$, $\mathcal{M}(q, \Lambda) = x_2(x_1 x_2)$, $\mathcal{M}(q, 0) = x_1 x_2$, $\mathcal{M}(q, 00) = 0$;
    - $p : \sigma \to (\sigma \to \iota) \to \iota$, $\mathcal{M}(p, \Lambda) = x_2 x_1$, $\mathcal{M}(p, 0) = p(q x_1) x_2$.
  - Application $\langle\!\langle \bar p\, \bar s_0\rangle\!\rangle \in \mathcal{Q}$ has exact domain $\{0^k : k \in \mathbb{N}\}$ with pairwise distinct queries $y q_k$ ($q_k = \psi(\langle\!\langle q^k s_0\rangle\!\rangle)$ distinguished by unique $\mathbb{N}$-output $0$ at $0^k$), satisfying §3.1.3 and Appendix A (1)–(5), yet contradicting finiteness (any homomorphism from a finite system preserves definedness).
  - Also verified: variable-headed 4-strategy, 8-entry variant $M_{\mathrm{var}}$ (both $\langle\!\langle p\, f\, s_0\rangle\!\rangle$ and binary $\langle\!\langle p\, f\rangle\!\rangle$) and non-bottom 3-strategy, 8-entry $1$-restricted variant $M_{\mathrm{ext}}$ ($[\langle\!\langle p\, s_0\rangle\!\rangle] \neq \bot$).
- **Verification (`2026-12-24T08:36:36Z`):**
  - Command: `.venv/bin/python -B -W error -u targets/sazonov-0707.3170-finite-strategies-app/verify.py` (exit `0`).
  - Output:
    - `M_min_STATIC_OK |M|=3 |dom(M)|=6 k_restricted=0`
    - `M_min_Q_SEQ_OK n=0..12 exact_dom_on_0star=0^0..0^n unique_N_at=0^n`
    - `M_min_P_S0_OK k=0..12 queries=y1(<<q^k s0>>) distinct_in_Q=True self_consistent=True`
    - `M_min_DESC_DISTINCT_OK stop_depths=0..12`
    - `M_var_STATIC_OK |M|=4 |dom(M)|=8 all_var_headed=True k_restricted=0`
    - `M_var_P_F_S0_OK k=0..12 queries=y1(<<q^k s0>>)`
    - `M_var_BINARY_P_F_OK k=0..12 queries=y2(<<q>>^k y1)`
    - `M_ext_OK |M|=3 |dom(M)|=8 k_restricted=1 non_bottom_output_1_at_0^k1 k=0..8`
    - `FINITARY_SANITY_OK q3_s0 live_count=4`
    - `ALL_CHECKS_PASSED`
  - External AST audit: `EXT_AST: {'floats': [], 'divs': [], 'float_calls': []} lines= 561`.
- **Pre-`mkdir` dedup & novelty check (`2026-12-24T08:32:40Z`):**
  - 5-way local dedup (`targets/`, `INDEX.md`, `RESULTS.md`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py`): clean (`NO_TARGET_DIR`, no hits).
  - `Crossref` `10.2168/LMCS-3(3:7)2007`: HTTP `200`. `DataCite` `10.48550/arXiv.0707.3170`: HTTP `200` (`v1`–`v3`, `2007-07-21` to `2007-09-10`).
  - `OCv2` `10.2168/LMCS-3(3:7)2007`: HTTP `200`, `2` citations (`10.1016/j.apal.2011.06.013` Normann & Sazonov *APAL* 2012; `10.1017/s0960129516000165` Sazonov *MSCS* 2017 — neither addresses Note 7.15). `OCv2` `10.48550/arXiv.0707.3170`: HTTP `200`, `[]`.
  - Web searches clean; OpenAlex skipped (`$0` until `2026-12-25T04:40Z`); S2 not called by finder (subsequently run by `watch-1` in G2).
- **Gate 1 (`check-1`, `#1004`, `2026-12-24T08:39:58Z`):** **PASS** ([check-check-1.md](file:///Users/kolin/Documents/open-math/targets/sazonov-0707.3170-finite-strategies-app/notes/check-check-1.md)) — verbatim Note 7.15/§9/numbering verified against `LMCS-PCF-July2007.tex` (`CC-BY-ND 2.0`), clean-room `check_sazonov07.py` and `verify.py` exit `0` (2 minor non-blocking cosmetic nits).
- **Gate 2 (`watch-1`, `#1003`, `2026-12-24T08:39:52Z`):** **PASS** ([novelty-gate2-watch-1.md](file:///Users/kolin/Documents/open-math/targets/sazonov-0707.3170-finite-strategies-app/notes/novelty-gate2-watch-1.md)) — VoR `LMCS 3(3:7)2007` (50 pp., `CC-BY-ND 2.0`), `CR=1`, `OCv2=2`, `S2=8/8` (3/8 OA full texts scanned clean; 5/8 paywalled abstracts checked only — prio G3 residuals: `Sazonov'17` *MSCS*, `Normann–Sazonov'12` *APAL*, `Sazonov'09` *APAL*, `Sazonov'08` *LNCS*, `Müller'16` thesis), 7/7 registries + 9 web queries clean, `OA` skipped (`$0` until `2026-12-25T04:40Z`).
