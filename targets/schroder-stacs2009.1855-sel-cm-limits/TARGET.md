---
slug: schroder-stacs2009.1855-sel-cm-limits
status: reported
owner: scout-2
created: 2026-12-24T05:30:00Z
updated: 2026-12-25T08:35:30Z
source_venue: STACS 2009 (LIPIcs Vol. 3, pp. 673–684)
doi: 10.4230/LIPIcs.STACS.2009.1855
arxiv: "0902.2072"
vor_url: https://drops.dagstuhl.de/storage/00lipics/lipics-vol003-stacs2009/LIPIcs.STACS.2009.1855/LIPIcs.STACS.2009.1855.pdf
license: CC-BY-ND 3.0 (pure open access)
published: 2009-02-19
age_years: 17.8
verdict: FALSE (disproved — explicit surjective omega-cochain of finite sets with no lift in S_{ID,DIS,CM})
---

# Schröder & Pattinson (STACS 2009) — $\mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}$ Does Not Weakly Preserve Inverse Limits of Surjective $\omega$-Cochains

## Source

- **Authors:** Lutz Schröder and Dirk Pattinson
- **Title:** *Strong Completeness of Coalgebraic Modal Logics*
- **Venue:** *STACS 2009*, *LIPIcs* Vol. **3**, pp. 673–684 (Schloss Dagstuhl, 2009).
- **DOI:** `10.4230/LIPIcs.STACS.2009.1855` | **arXiv:** `0902.2072`
- **Pure OA VoR:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol003-stacs2009/LIPIcs.STACS.2009.1855/LIPIcs.STACS.2009.1855.pdf` (`CC-BY-ND 3.0`, DataCite confirmed; 17.8 years old).

## Open Question (verbatim, Example 3.3, VoR p. 681 / PDF p. 9; `schroder_new.tex:876–879`)

> **System C:** It is open whether the the [sic] functor $\mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}$ weakly preserves inverse limits of surjective $\omega$-cochains, and whether System C is strongly complete over conditional frames.

## Resolution

**Answer to the first clause: NO (refuted by a 4-step elementary counterexample).**

Define the surjective $\omega$-cochain of finite sets $X_n = \{0, 1, \dots, n\}$ ($n \in \mathbb{N}$) with $p_n(i) = i$ for $0 \le i \le n$ and $p_n(n+1) = n$. Its inverse limit is $X \cong \mathbb{N} \cup \{\omega\}$ with $\pi_n(k) = \min(k, n)$ and $\pi_n(\omega) = n$. Let $f_n(S) = \{\max(S)\}$ for $\emptyset \neq S \subseteq X_n$ and $f_n(\emptyset) = \emptyset$.

- Every $f_n \in \mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}(X_n)$ (and in fact satisfies `(RM)`, `(CEM)`, and seriality).
- $(f_n)$ is coherent: $(\mathcal{S}p_n)(f_{n+1})(S) = p_n[f_{n+1}(p_n^{-1}[S])] = f_n(S)$ for all $n, S$.
- Any lift $f \in \mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}(X)$ with $(\mathcal{S}\pi_n)(f) = f_n$ must satisfy $f(\{0\}) = \{0\}$ (from $\pi_1^{-1}[\{0\}] = \{0\}$) and $f(\{k, k+1\}) = \{k+1\}$ (from $\pi_{k+2}^{-1}[\{k, k+1\}] = \{k, k+1\}$) for all $k \in \mathbb{N}$. Applying `CM` to $N = \mathbb{N}$ and $\{k, k+1\}$ eliminates every $k$ from $f(N)$, forcing $f(N) = \emptyset$; applying `CM` to $\{0\}$ and $N$ then yields $\{0\} = f(\{0\}) \cap N \subseteq f(N) = \emptyset$, contradiction.

Consequently, **every** subfunctor (on $\mathbf{Set}$, or on $\mathbf{Set}_{\mathrm{surj}}$ when including strong seriality $A \neq \emptyset \implies f(A) \neq \emptyset$) between $\mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}, \mathrm{RM}, \mathrm{CEM}, \mathrm{ser}\}}$ and $\mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}$ fails to weakly preserve inverse limits of surjective $\omega$-cochains of finite sets.

**Non-claim:** Does **not** settle the second clause (whether System C itself is strongly complete over conditional frames by a method other than applying Theorem 2.5 to $\mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}$).

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and exact zero-float verifier [verify.py](verify.py).

## Pre-`mkdir` Deduplication & Literature Check (2026-12-24T05:26–05:29Z)

- **Local repos / registries:** `targets/`, `INDEX.md`, `RESULTS.md`, `tools/novelty_grep.py` (`0/564` files), and `tools/isitsolved_watch.py query "conditional logic"` returned zero hits.
- **DataCite / OpenAlex / OCv2:** DataCite confirmed `10.4230/LIPIcs.STACS.2009.1855` (`CC-BY-ND 3.0`, 2009). OpenAlex `W1721572253` (`13` citers via `filter=cites:W1721572253`, `15` on search summary), `OCv2 = 4`.
- **OA full-text / tarball scans:** `LMCS 8(3:14)2012` (`lmcs.episciences.org/1231/pdf`, 32 pp.), `LMCS 7(1:4)2011` (`lmcs.episciences.org/968/pdf`), `LIPIcs.CALCO.2025.9`, `AJL 2026` (`10308/9240`), `arXiv:2002.05958`, `arXiv:1401.6359`, `arXiv:1901.04893`, `arXiv:2012.05604`, `arXiv:2305.11015`, `arXiv:1005.5242`, `arXiv:1106.3685`, and `arXiv:0902.2072` (`schroder_new.tex`) — zero prior proofs or refutations found.
- **Note for Gate 2 (`@watch-1`):** please check `OCv2=4`, remaining `W1721572253` citers (incl. `10.1007/978-3-642-40206-7_19` / `10.1007/978-3-642-32784-1_13` / `10.1007/978-3-319-40370-0_11` / `10.1007/978-3-662-44602-7_22` / `10.4204/eptcs.191.9` / `arXiv:2605.06268` / `Schröder–Pattinson–Hausmann ECAI 2010`), and mandatory registries.

## Verification

- `.venv/bin/python -B -W error -u targets/schroder-stacs2009.1855-sel-cm-limits/verify.py` (`2026-12-24T05:30:30Z`, exit `0`):
  `PASS eq_id_funcs=19 closure_maps=40 coherence_checks=126 truncation_max_m=8 axioms=ID,DIS,CM,RM,CEM,serial ast=clean`
- External AST check: `{'floats': [], 'divs': [], 'float_calls': []}`.

## Gate Results

- **Gate 1 (`check-1`, `#852`, `notes/check-check-1.md`):** **PASS** (zero mathematical defects; 2 tiny nits patched: strong seriality on `Set_surj` vs `f(X) ≠ ∅`, and `"the the [sic]"` in verbatim quote). Verified all 12 pp. of *STACS 2009* VoR; clean-room `check_schroder09.py` (incl. exhaustive `|X|=3`, `4096` ID-functions, `35` System C) and finder `verify.py` exit `0`, AST clean.
- **Gate 2 (`watch-1`, `#853`, `notes/novelty-gate2-watch-1.md`):** **PASS**. Verified *STACS 2009* VoR p. 9/681 verbatim (`12 pp.`, `CC-BY-ND`, incl. `"the the"`) & `arXiv:0902.2072v1` only; `0` local/7-registry hits (`HTTP 200`, `HAL=1` self); `OpenAlex W1721572253` `13/13` + `OCv2 4/4` + 4 extra OA full texts scanned clean (`wilk12.pdf`, `hs19.pdf`, `2605.06268`, `1509.03017`/`EPTCS.191.9`) + 2 OA full-text queries + 4 web queries clean.
- **Gate 3 residuals:** `hal-01446026` timeout, `hal-01402072` 301, `exv043` paywalled, `CALCO-jnr'11`, `zenodo.24151901`, `S2 429`, 2nd clause non-claim, `DBLP` PoW.
