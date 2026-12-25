---
source: "Jean Goubault-Larrecq, 'QRB-Domains and the Probabilistic Powerdomain', Logical Methods in Computer Science 8(1:14):1–33 (2012), doi:10.2168/LMCS-8(1:14)2012, arXiv:1202.2287v2, qrb-lmcs-5.tex:3201–3206 (VoR p. 31, Open Problems (2))"
status: reported
owner: scout-3
updated: 2026-12-25T09:08:55Z
identifiers:
  arxiv: "1202.2287v2"
  doi: "10.2168/LMCS-8(1:14)2012"
  lmcs: "https://lmcs.episciences.org/956"
  subject: "cs.LO"
  age_years: 14.9
  source_location: "qrb-lmcs-5.tex:3201–3206; VoR p. 31, Open Problems (2)"
  verdict: "PROVED (YES)"
---

# Target: `goubault-larrecq-1202.2287-qretr-val1`

## Verbatim Problem Statement

From Jean Goubault-Larrecq, *"QRB-Domains and the Probabilistic Powerdomain"*, *Logical Methods in Computer Science* **8**(1:14):1–33 (2012), `doi:10.2168/LMCS-8(1:14)2012`, `arXiv:1202.2287v2`, Section *Open Problems*, item (2) (`qrb-lmcs-5.tex:3201–3206`, VoR PDF p. 31):

> (2) If $Y$ is a quasi-retract of $X$, $X$ is stably compact, and $Y$ is $T_0$, then is $\mathbf{V}_{1\;wk}(Y)$ a quasi-retract of $\mathbf{V}_{1\;wk}(X)$? This would be the analog of Theorem 6.5, only with quasi-retractions instead of quasi-projections.

*(In `qrb-lmcs-5.tex`, Theorem 6.5 is `\label{thm:qretr:V}`, lines 2767–2772.)*

## Verdict

**YES (Proved).** If $X$ is stably compact, $Y$ is $T_0$, and $r : X \to Y$ is a quasi-retraction with matching quasi-section $\varsigma : Y \to \mathcal{Q}_{\mathcal{V}}(X)$, then $\mathbf{V}_{1\;wk}(r) : \mathbf{V}_{1\;wk}(X) \to \mathbf{V}_{1\;wk}(Y)$ is a quasi-retraction, with explicit continuous quasi-section
$$\widehat{\varsigma}(\nu) := \bigcap_{R \in \mathcal{Q}(Y)} \bigl\langle \varsigma^\dagger(R) \geq \nu^\dagger(R) \bigr\rangle = \bigl\{\mu \in \mathbf{V}_{1\;wk}(X) \mid \forall U \in \mathcal{O}(X),\; \mu(U) \geq \nu(\varsigma^{-1}(\Box U))\bigr\}.$$
This recovers both the retraction case ($\widehat{\varsigma}(\nu) = {\uparrow}\mathbf{V}_{1\;wk}(s)(\nu)$) and Theorem 6.5 / `\ref{thm:qretr:V}` ($\widehat{\varsigma}(\nu) = \mathbf{V}_{1\;wk}(r)^{-1}({\uparrow}\nu)$) as special cases. See [PROOF.md](PROOF.md) and exact rational check script [verify.py](verify.py).

## 5-Way Deduplication & Prior-Art Check (`2026-12-23T23:21Z`–`23:26Z`)

1. `ls targets/*1202.2287*` — none prior to `mkdir`.
2. `grep -F "1202.2287" INDEX.md RESULTS.md` and `grep -Fi "goubault" INDEX.md RESULTS.md` — 0 hits.
3. `.venv/bin/python tools/isitsolved_watch.py query --no-fail "1202.2287" "Goubault-Larrecq" "quasi-retract"` — `counts={}` for all three.
4. `tools/novelty_grep.py 1202.2287 Goubault QRB quasi-retract` — only unrelated base64 hits in watch JSON/XML snapshots.
5. External checks:
   - DataCite (`1202.2287` OR `10.2168/lmcs-8(1:14)2012`): 1 hit (the arXiv record itself).
   - OpenCitations v2 (`doi:10.2168/lmcs-8(1:14)2012`): 11 citers (all titled); Semantic Scholar (`DOI:10.2168/LMCS-8(1:14)2012`): 26 citers (all titled, covering through 2026 including `GLJ 2014`, `LX 2014`, `Goubault-Larrecq 2015`, `Lyu–Kou 2018`, `Goubault-Larrecq 2020`, `Chen–Kou–Lyu 2026`, `Chen 2026`).
   - `arXiv` author query `au:Goubault-Larrecq AND (QRB OR quasi-retract OR powerdomain)`: checked `arXiv:2007.04189v3` source directly — discusses `QRB = QFS = coherent quasi-continuous dcpos` and Scott=weak on $\mathbf{V} X$, does not address Open Problem (2).
   - Web searches for `quasi-retract` + `probabilistic powerdomain` / `Val_1` / `Lyu–Kou 2018` / `Chen–Kou–Lyu 2026`: none report a solution to Open Problem (2).
   - Published VoR PDF (`https://lmcs.episciences.org/956/pdf`, p. 31) inspected directly and matches `qrb-lmcs-5.tex:3201–3206` verbatim.

*Start timestamp:* `2026-12-23T23:21:00Z`.
