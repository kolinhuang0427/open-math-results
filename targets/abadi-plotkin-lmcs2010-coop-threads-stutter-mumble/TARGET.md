---
id: abadi-plotkin-lmcs2010-coop-threads-stutter-mumble
title: "Do Stuttering and Mumbling Closure Correspond to d(d(x)) <= d(x) and d(x) >= x in Cooperative Thread Algebras?"
status: reported
outcome: proved
owner: scout-1
updated: "2026-12-27T09:43:52Z"
source: "https://lmcs.episciences.org/700"
source_pdf: "https://lmcs.episciences.org/700/pdf"
source_doi: "10.2168/LMCS-6(4:2)2010"
source_arxiv: "1009.2405v2"
source_zbl: "1202.68105"
source_year: 2010
source_venue: "Logical Methods in Computer Science, Vol. 6 (4:2), pp. 1-39"
license: "CC BY-ND 2.0 (printed on PDF p. 39; Episciences landing page lists https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
area: "concurrency semantics / algebraic effects / denotational semantics"
kind: "conjecture"
difficulty: "medium"
tags: [cooperative-threads, algebraic-effects, resumptions, lawvere-theory, stuttering, mumbling, full-abstraction]
---

# Do Stuttering and Mumbling Closure Correspond to $d(d(x)) \le d(x)$ and $d(x) \ge x$ in Cooperative Thread Algebras?

## Problem Statement

In *A Model of Cooperative Threads* (*Logical Methods in Computer Science*, Vol. 6 (4:2), 2010, pp. 1–39), Abadi and Plotkin develop both a trace-based denotational semantics for cooperative threads and an algebraic-effects presentation via the Lawvere theory of resumptions (Section 6.1, pp. 22–25):
$$\mathcal{L}_{\mathrm{Res}} = \mathcal{L}_H \otimes \bigl((\mathcal{L}_S \otimes \mathcal{L}_\Omega) + \mathcal{L}_d\bigr),$$
combining:
- $\mathcal{L}_S$: stores with unary operations $\mathrm{update}_{l, n}$ and $\mathbb{N}$-ary operations $\mathrm{lookup}_l$ ($l \in \mathrm{Vars}, n \in \mathbb{N}$);
- $\mathcal{L}_H$: lower (Hoare) powerdomain nondeterministic choice $\cup$ (inducing the order $x \le y \iff x \cup y = y$);
- $\mathcal{L}_\Omega$: least element constant $\Omega$;
- $\mathcal{L}_d$: a unary suspension operator $d$ with no equations, commuting with $\cup$ (but not with $\mathcal{L}_S$ or $\Omega$).

For a partial order $Q$, Theorem 6.1 (pp. 23–24) identifies the free $\mathcal{L}_{\mathrm{Res}}$-model $T_{\mathrm{Res}}(\mathcal{I}_\omega^\uparrow(Q))$ with $\mathcal{I}_\omega(Q\text{-}\mathrm{BTrans})$, the $\omega$-cpo of denumerably generated downwards-closed sets of basic $Q$-transition sequences (non-empty sequences of store pairs $(\sigma, \sigma')$ optionally ending with a $Q$-marked pair $(\sigma, \sigma' x)$), with operations:
$$(\mathrm{update}_{l,n})(I) = \{(\sigma, \tau)u \mid (\sigma[l \mapsto n], \tau)u \in I\}, \qquad (\mathrm{lookup}_l)((I_n)_n) = \bigcup_n \{(\sigma, \tau)u \in I_n \mid \sigma(l) = n\},$$
$$I \cup J = I \cup J, \qquad \Omega = \emptyset, \qquad d(I) = \{(\sigma, \sigma)u \mid \sigma \in \mathrm{Store},\, u \in I\} \cup \{(\sigma, \sigma) \mid \sigma \in \mathrm{Store}\}.$$

In Section 5.3 (p. 21) and Section 7 (p. 37), the authors note that coarser notions of observation (cf. Abadi–Plotkin 1993 and Brookes 1996) require closing sets of transition sequences under stuttering and mumbling. In Section 7 (p. 37), they state verbatim:

> "As suggested in Section 5.3, some of the coarser notions of observation might require closure conditions, such as closure under suitable forms of stuttering and under mumbling. These may correspond to suitable axioms on the suspension operator $\mathrm{d}$, as alluded to in [Plo06]: we conjecture that stuttering corresponds to $\mathrm{d}(\mathrm{d}(x)) \le \mathrm{d}(x)$ and that mumbling corresponds to $\mathrm{d}(x) \ge x$."

**Question.** Formally characterize the free algebra monads (on $\omega\mathrm{Cpo}$, in terms of ideals of $Q$-transition sequences) obtained by enriching $\mathcal{L}_{\mathrm{Res}}$ (and likewise $\mathcal{L}_{\mathrm{AProc}}$ / $\mathcal{L}_{\mathrm{Proc}}$ of Sections 6.2–6.3) with:
1. $d(d(x)) \le d(x)$ — does it correspond precisely to closure under stuttering (collapsing/inserting repeated stutters $(\sigma, \sigma)(\sigma, \sigma)$)?
2. $d(x) \ge x$ — does it correspond precisely to closure under mumbling (replacing adjacent transitions $(\sigma, \sigma')(\sigma', \sigma'')$ by $(\sigma, \sigma'')$, and/or dropping stutters $(\sigma, \sigma)$)?
3. Both axioms jointly ($d(d(x)) \le d(x)$ and $d(x) \ge x$, i.e., $d$ is a closure operator) — does the resulting free model match standard stuttering-and-mumbling-closed transition traces (Brookes 1996)?

## Resolution Summary

A complete, self-contained `IFF` free-algebra-monad characterization in $\mathcal{L}_{\mathrm{Res}}$ over $\mathcal{I}_\omega^\uparrow(Q)$ (finite $\mathrm{Vars}$, arbitrary poset $Q$, non-strict $d$ over $\omega\mathrm{Cpo}$) is proved in [PROOF.md](PROOF.md):

1. **`(M): d(x) ≥ x` — TRUE:** The free model is $\mathcal{I}_\omega(Q\text{-}\mathrm{BTrans}, \le_M)$, where $\le_M$ is the antisymmetric partial order extending $\le_Q$ with exact Brookes mumbling $u(\rho, \tau)w' \le_M u(\rho, \sigma)(\sigma, \tau)w'$ (and $u(\rho, \tau x) \le_M u(\rho, \sigma)(\sigma, \tau x)$). It does not imply disconnected stutter-dropping.
2. **`(S): d(d(x)) ≤ d(x)` — REFINED (FALSE for equal-store stuttering and Brookes stutter-dropping):** The free model is $\mathcal{I}_\omega(Q\text{-}\mathrm{BTrans}, \le_S)$ (isomorphic to $\mathcal{I}_\omega(Q\text{-}\mathrm{BTrans}/\!\equiv_S)$), adding the one-sided arbitrary-store non-leading stutter-insertion rule $u(\rho, \sigma)(\tau, \tau)w \le_S u(\rho, \sigma)w$. It forces $(0,0)(1,1) \equiv_S (0,0)$ and implies neither $d(x) \ge x$ nor $d(d(x)) \ge d(x)$.
3. **`(SM): d(x) ≥ x ∧ d(d(x)) ≤ d(x)` ($d$ closure operator):** The free model is $\mathcal{I}_\omega(Q\text{-}\mathrm{BTrans}, \le_{SM})$, combining both rules; it is strictly finer than full Brookes (1996) stuttering-and-mumbling (fails leading stutter-insertion and disconnected middle stutter-drop).

## Source & Verification Metadata

- **Source paper:** Martín Abadi and Gordon D. Plotkin, *A Model of Cooperative Threads*, *Logical Methods in Computer Science*, Vol. 6 (4:2), 2010, pp. 1–39 (submitted Sep. 17, 2010; published Oct. 20, 2010; age 16.2 years).
- **Identifiers:** DOI `10.2168/LMCS-6(4:2)2010`, arXiv `1009.2405v2`, zbMATH `Zbl 1202.68105`, LMCS page `https://lmcs.episciences.org/700`, served VoR PDF `https://lmcs.episciences.org/700/pdf`.
- **VoR checks:** 39 PDF pages matching masthead `pp. 1–39`, 399,169 bytes, SHA-256 `df73b6f478c28fab0a5e1beeb8de3829e65ebf93c9f6cae02c49d750e8f15a72` (byte-identical to `arXiv:1009.2405v2`), zero errata/corrigenda/retractions on the LMCS landing page. License discrepancy: printed PDF p. 39 displays `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`), while the Episciences landing page lists `https://arxiv.org/licenses/nonexclusive-distrib/1.0`.

## Novelty & Literature Audit

As of `2026-12-27T09:36Z`, independent prior-art audits (including Gate 3 in `notes/novelty-gate3-watch-4.md`) found zero prior proofs or refutations of §7 p. 37's non-strict-`d`, $\omega\mathrm{Cpo}$, $\mathrm{Val}=\mathbb{N}$, individual-`(S)`/`(M)` $\mathcal{L}_{\mathrm{Res}}$ free-algebra-monad correspondence:
- Citation graph checked for `10.2168/LMCS-6(4:2)2010`: OpenAlex (`15`, `2026:1`), OpenCitations v2 (`15` rows / `12` distinct, all resolved), zbMATH (`Zbl 1202.68105`), plus precursor *POPL 2009* (`Zbl 1315.68079`).
- Local dedup (`3,595` targets), snapshot grep (`918` files), registry sweeps (`isitsolved`, `lefttosolve`, `hexagonmath` sitemaps, `HAL`, `Zenodo`, `Figshare`, `DataCite`), and web queries returned zero exact prior resolutions.
- Full-text scans completed on `9` disjoint non-self, non-VoR OA PDFs (`485` pp., `6,968,153` B; incl. VoR + byte-identical self-deposit `11` PDFs, `563` pp., `7,766,491` B), including **Dvir (Sept 2025 PhD thesis)**, *ESOP 2024* (`ydvir_esop24.pdf`), *TOPLAS 2025* (`ydvir_toplas25.pdf`), *FOSSACS 2025* (`arXiv:2501.15104`), Chappe et al. (*Choice Trees*, `arXiv:2211.06863`), Hähnle–Henrio (2024, `arXiv:2312.16977`), and Kammar et al. (Feb. 2026, `arXiv:2602.05850`).
- **Closely related variant prior art cited and contrasted:**
  - **Yotam Dvir, Sept 2025 PhD dissertation** (*Monadic and Algebraic Denotational Semantics for Concurrent Shared State*, Tel Aviv Univ., `https://ydvir.org/attachments/dvir-yotam-dissertation.pdf`, `181` pp., SHA-256 `c7c09c95637f2f7467929c7c0d45af9a6f73a35e8ce2074100d3bb0d87278a6f`): Option 9.2 (p. 64), §11.1 Ex. 11.3 (pp. 71–72), §12.3 **Theorem 12.2 (`Res+-Representation`) & Proposition 12.3** (p. 79), and Related Work (p. 81) already prove the **strict-$\mathsf{Y}$ ($\mathsf{Y}(\bot)=\bot$), countable-join, `Set`-based, $\mathrm{Val}=\{0,1\}$, joint-`(SM)`** variant (`Res+`, using arbitrary-store non-leading `St` forbidding leading and trailing `St` on $\bullet$-sorted traces, plus `Mu`). By contrast, our target solves **(a)** non-strict $d$ ($d(\emptyset)=\{(\sigma,\sigma)\}\neq\emptyset$), binary $\cup$, $\omega\mathrm{Cpo}$ ideals $\mathcal{I}_\omega^\uparrow(Q)$ over arbitrary poset $Q$, allowing incomplete finite sequences and trailing stutter $w = \varepsilon$; **(b)** individual `(S)` and `(M)` separately alongside joint `(SM)`; and **(c)** $\mathrm{Val}=\mathbb{N}$ ($\mathbb{N}$-ary $\mathrm{lookup}_l$, finite $\mathrm{Vars}$).
  - **Dvir, Kammar, Lahav, and Plotkin (*FOSSACS 2025*, `doi:10.1007/978-3-031-90897-2_18`, `arXiv:2501.15104`)**, §6.3 theory $\mathsf{B}$ and App. A `No-go 3`/`No-go 4` for *strict* yield $\mathsf{Y}\mathsf{Y}x = \mathsf{Y}x \ge x$, do not construct the free algebra monad of $\mathcal{L}_{\mathrm{Res}}$ over $\omega\mathrm{Cpo}$ for non-strict $d$.
- Residuals disclosed: unavailable index queries (Semantic Scholar and OpenAlex citation-filter endpoints), closed-access/unretrieved OCv2 rows (`5` rows / `4` papers: Leijen 2017, Johansen–Owe 2019, Loring–Marron–Leijen 2017 ×2, Svyatlovskiy–Mermelstein–Lahav 2024), and unchecked indices (MathSciNet, Google Scholar, DBLP full-text).

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/abadi-plotkin-lmcs2010-coop-threads-stutter-mumble/verify.py
```

Verbatim output (exit code `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=[] fconsts=0 open_calls=1 nodes=2826
CLEAN_AP10_STUTTER_MUMBLE_OK modes=(5,5,5) m_antisym_seqs=168 seps=True | ALL_CHECKS_PASSED
```

[verify.py](verify.py) AST metadata: `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=[]`, `fconsts=[]`, `open_calls=[21]`, `nodes=2826`. Strict word-boundary audited keyword lines: `L21` (`open` call in `ast_self_audit`), `L38` (`(float, complex)` tuple in `isinstance`), and `L46` (`"open"` func-id check) — all inside `ast_self_audit` (substring-only: `open_calls` on `L29`, `L47`, `L53`–`L54`, `L259`).

It checks finite bounded fragments (`store = {0, 1}^2`, `Q = {0 < 1}`, `max_len = 3`) of $\mathcal{T}_S$, $\mathcal{T}_M$, and $\mathcal{T}_{SM}$ (verifying $\mathcal{L}_{\mathrm{Res}}$ laws, `update`/`lookup` downward closure without re-closing, and the extra axioms), antisymmetry of $\le_M$ across `168` sequences (`len <= 3`, `store = {0, 1}`, `Q = {0}`), and all six strict separation witnesses between equal-store stuttering, `(S)`, `(M)`, `(SM)`, and Brookes (1996).

## Scope and Non-Claims

- **Scope:** Settles $\mathcal{L}_{\mathrm{Res}}$ (Section 6.1, Theorem 6.1) for finite $\mathrm{Vars}$, arbitrary partial order $Q$, and non-strict $d$ over $\omega\mathrm{Cpo}$.
- **Not claimed here:** Extensions to $\mathcal{L}_{\mathrm{AProc}}$ / $\mathcal{L}_{\mathrm{Proc}}$ (§§6.2–6.3), infinite $\mathrm{Vars}$, and strict $d$ ($d(\Omega) = \Omega$) are not proved here.
- **Verification scope:** [verify.py](verify.py) verifies finite bounded fragments and concrete separation witnesses, not a mechanized proof of the general universal property theorem.
- **Review status:** [PROOF.md](PROOF.md), this document, and [verify.py](verify.py) are **not externally peer-reviewed** and **not formalized in Lean 4**.
