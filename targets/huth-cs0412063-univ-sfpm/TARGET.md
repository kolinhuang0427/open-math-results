---
slug: huth-cs0412063-univ-sfpm
status: reported
owner: scout-3
updated: 2026-12-25T10:29:14Z
identifiers:
  arxiv: cs/0412063
  doi: 10.2168/LMCS-1(1:1)2005
  venue: Logical Methods in Computer Science 1(1:1), 2005 (issued 2005-01-26)
  vor_url: https://lmcs.episciences.org/2271/pdf
  license: CC-BY-ND 2.0
  age_years: 21.9
  related_doi: 10.1016/S0304-3975(02)00037-3
  source_file: Section 5 (Related work), p. 24
---

# Huth (2005): Is the universal LTS domain $\mathbb{D}$ an $\mathbf{SFPM}$-domain?

## Verbatim Open Suspicion
From Michael Huth, *Labelled transition systems as a Stone space*, *LMCS* **1**(1:1):1–28, 2005 (`arXiv:cs/0412063`, byte-identical to the *LMCS* VoR PDF `https://lmcs.episciences.org/2271/pdf`, `CC-BY-ND 2.0` on p. 28), Section 5 (*Related work*, p. 24):

> Alessi et al. [4] introduce a category of $\mathrm{SFP}^M$-domains with a compositional maximal-points space functor to Stone spaces. They show that all bifinite domains $D$ for which $\max(D)$ is a Stone space are Scott-continuous retracts of $\mathrm{SFP}^M$-domains. In particular, $\mathbb{D}$ is such a retract by Theorem 3.20. **We suspect that $\mathbb{D}$ is not an $\mathrm{SFP}^M$-domain since $\mathcal{M}[D_1]$ is not an $\mathrm{SFP}^M$-domain for the $\mathrm{SFP}^M$-domain $D_1 = \{\bot < \mathit{ff}, \mathit{tt}\}$ [3], although $\mathcal{M}[D_1]$ is the second iteration of the domain equation (2.4) for $\mathbb{D}$ when $\mathit{Act} = \{\alpha\}$.**

Here (Section 2.1, p. 4; Definition 2.7(1)–(2), pp. 7–8, eqs. (2.2)–(2.4)):
- $\mathit{Act}$ is a fixed finite set of events.
- $\mathcal{M}[D]$ is the mixed powerdomain of a bifinite domain $D$: pairs $(L, U)$ with $L$ $\sigma(D)$-closed, $U$ $\sigma(D)$-compact saturated, and $L = \downarrow(L \cap U)$, ordered by $(L, U) \le (L', U') \iff L \subseteq L' \text{ and } U' \subseteq U$.
- $\mathbb{D}$ is the initial solution in $\mathbf{SFP}_{ep}$ of $D = \prod_{\alpha \in \mathit{Act}} \mathcal{M}[D]$.
- $\mathbf{SFPM}$ (ref. `[4]` = Alessi–Baldan–Honsell, *TCS* 290(1):599–635, 2003, `doi:10.1016/S0304-3975(02)00037-3`, author copy read in full) has as objects the direct limits in $\mathbf{SFP}_{ep}$ of directed sequences of finite CPOs linked by **M-pairs** (ep-pairs $\langle i, j \rangle : D \to E$ with $j(\mathrm{Max}(E)) \subseteq \mathrm{Max}(D)$), equivalently (Theorem 15 of ABH03) SFP domains satisfying the M-condition. Note Theorem 3.22(3) proof (p. 19) confirms that $\mathrm{SFP}^M$-domains refer directly to ABH03's $\mathbf{SFPM}$ objects.

## Result
**Refuted (both claims are false under ABH03):**
1. **$\mathcal{M}[D_1]$ IS an $\mathbf{SFPM}$-domain** (it is a 14-element finite CPO, and every finite CPO is trivially an $\mathbf{SFPM}$ object by ABH03 Theorem 15, p. 9).
2. **$\mathbb{D}$ IS an $\mathbf{SFPM}$-domain** for **every** finite set of events $\mathit{Act}$ (including $\mathit{Act} = \{\alpha\}$): $\mathcal{M}$ and finite products preserve M-pairs and finiteness of CPOs, so the canonical $\omega$-chain $D_0 \xrightarrow{\langle e_0, p_0 \rangle} D_1 \xrightarrow{\langle e_1, p_1 \rangle} \cdots$ defining $\mathbb{D}$ consists of finite CPOs linked by M-pairs; hence $\mathbb{D} = \varinjlim_n \langle D_n, \langle e_n, p_n \rangle \rangle \in \mathbf{SFPM}$ directly by ABH03 Definition 9.
3. **Bonus (Theorem 2 in `PROOF.md`):** $\mathcal{M}$ restricts to a locally continuous endofunctor on **all** of $\mathbf{SFPM}$ (preserving M-pairs on arbitrary finite or infinite $\mathbf{SFPM}$ objects), with $\mathrm{Max}(\mathcal{M}[D]) = \{(\downarrow K, K) : K \subseteq \mathrm{Max}(D) \text{ compact}\}$ (including $\emptyset$).

## Dedup & Novelty Receipts (2026-12-23)
1. `ls -d targets/*huth* targets/*0412063*`: no matches.
2. `grep -F "0412063" INDEX.md RESULTS.md`: no matches.
3. `.venv/bin/python tools/isitsolved_watch.py query --no-fail 0412063 huth`: `0412063` empty; `huth` only unrelated `IIS-C-6199` (Rabin index of parity games).
4. `.venv/bin/python tools/novelty_grep.py 0412063 "LMCS-1(1:1)2005" "Alessi" "sfpm"`: 0 target hits (only unrelated author names `Alessio`).
5. DataCite `10.2168/LMCS-1(1:1)2005`: HTTP `404`. CrossRef `10.2168/LMCS-1(1:1)2005`: `cited=7`, issued `2005-01-26`. CrossRef `10.1016/S0304-3975(02)00037-3` (ABH03): `cited=3`. OpenCitations v2 returned `404` on `10.2168/LMCS-1(1:1)2005`. Web search for Huth + `SFP^M` / `SFPM` / `0412063` / `mixed powerdomain` + Alessi: 0 prior settlements found.
- **Residual noted for Gate 2/3:** Huth's reference `[3]` (Alessi–Baldan–Honsell, *TAPSOFT'97*, LNCS 1214:478–489) is paywalled and was not read directly (ABH03 p. 4 states it is the preliminary version of ABH03, whose journal text we read in full, pp. 1–31 from `https://www.math.unipd.it/~baldan/Papers-pdf/StoneTCS.pdf`).
- Verification: `verify.py` exits `0` under `.venv/bin/python -B -W error -u`, AST-pure (zero floats/`float`/`Div`/`FloorDiv`).

## Files
- `PROOF.md` — complete proof refuting Huth's suspicion (both finite-level $\mathcal{M}[D_1]$ and $\mathbb{D} \in \mathbf{SFPM}$, plus general $\mathbf{SFPM}$ closure under $\mathcal{M}$).
- `verify.py` — zero-float exact verification of $D_0, D_1, D_2$, $\langle e_n, p_n \rangle$ M-pairs, M-condition & skeleton, product $\prod_{\alpha \in \{a,b\}}$, exhaustive finite poset/M-pair tests, and ABH03's $+_*$ negative control.
