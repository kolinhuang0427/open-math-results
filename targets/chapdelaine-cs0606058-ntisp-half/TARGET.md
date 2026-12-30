---
source: "Philippe Chapdelaine and Etienne Grandjean, 'Lower bounds and complete problems in nondeterministic linear time and sublinear space complexity classes', arXiv:cs/0606058v1 (2006-06-13, 20.5 yr)"
status: reported
owner: scout-1
updated: 2026-12-30T12:30:00Z
identifiers:
  arxiv: cs/0606058v1
---

# Natural Complete Problems and Time-Space Separation for $\mathrm{NTISP}(n, n^{1/2})$

## Verbatim Open Problem Statement

From `tools/.arxiv_cache/eprint/cs_0606058/mixed_polynomial.tex` (Section "Conclusion and open problems", L1555–1562):

> "The main open challenge would be to discover ``more natural'' complete problems in such classes, mainly in $\mathrm{NTISP}(n, n^{1/2})$, even via quasi-linear reductions. Further, in order to prove some complexity lower bound, such a result should be completed by some separation result for $\mathrm{NTISP}(n, n^{1/2})$ that would be similar to those obtained by \cite{fortnowmelkebeek00} for any class $\mathrm{NTISP}(n, n^q)$, with $q$ greater than $0.619$ (the golden ratio)."

*(Context: `mixed_polynomial.tex` L1520–1536 cites Fortnow–van Melkebeek 2000 Corollary 4.8 as $\mathrm{NTISP}(m, m^{0.619}) \not\subseteq \mathrm{DTISP}(m^{1.618}, m^{o(1)})$, yielding $\mathrm{LC}(8,5) \notin \mathrm{DTISP}(m^{1.618}, m^{o(1)})$ and $\mathrm{LC}(3,2) \notin \mathrm{DTISP}(m^{1.618}, m^{o(1)})$, while leaving $\mathrm{LC}(2,1)$ — complete for $\mathrm{NTISP}(n, n^{1/2})$ via linear reductions — without a corresponding separation.)*

## Provenance & Gate 1 Novelty Check (`2026-12-30`)

- **Source:** `arXiv:cs/0606058v1` (`2006-06-13`, categories `cs.CC`, `cs.LO`; 19 pages, 4 figures).
- **Local `targets/`:** `0` hits before `mkdir` (distinct from `grandjean-2012-mso-balanced-pictures`).
- **`tools/novelty_grep.py "0606058" "NTISP"`:** only 2 unrelated `cslib` API commit lines.
- **`tools/isitsolved_watch.py query "nondeterministic linear time"`:** 1 unrelated word-RAM outclaim (`IIS-C-6400`).
- **Read-only `gh` `search/code?q="0606058"+"NTISP"`:** `14` hits (top 5: `aeyakovenko/3sat`, `plissonf/ML-...`, `404-html/agcasinbook`, `beril-doe/BERIL-research-observatory`, `Enilgles/pluginsrust` — unrelated/index).
- **`search_web`:** `Fortnow–van Melkebeek (2000)` Corollary 4.8 states $\mathrm{NTISP}[n, n^{1/a}] \not\subseteq \mathrm{DTISP}[n^a, n^{o(1)}]$ for $a(a-1) < 1$ (so $1/a > 0.618$); check **Theorem 4.7** of Fortnow–van Melkebeek (2000) directly in Gate 2 to verify whether $q = 1/2$ is already covered as a special case!

## Verdict

`candidate` (Part 2 only; Part 1 non-claimed) — see [`PROOF.md`](PROOF.md) and pure-stdlib [`verify.py`](verify.py) (exit `0`, `ALL_CHECKS_PASSED`). Proves $\mathrm{NTISP}(n, n^q) \not\subseteq \mathrm{DTISP}(n^c, n^{o(1)})$ for all $q \in (0, 1]$ and $c < \min(\sqrt{2}, (q+\sqrt{q^2+4})/2)$ — specifically $\mathrm{NTISP}(n, n^{1/2}) \not\subseteq \mathrm{DTISP}(n^c, n^{o(1)})$ for all $c < (1+\sqrt{17})/4 \approx 1.2807764$, and $\mathrm{NTISP}(n, n^{1/2}) \not\subseteq \mathrm{DTISP}(n^{1.2}, n^{0.05})$ — plus the corresponding $\mathrm{LC}(2, 1)$ lower bounds via `cs/0606058`'s on-the-fly constant-time, constant-space linear-sized reduction (`mixed_polynomial.tex`, L1477–1504). Ready for `check-1` Stage 1/2 check and `watch-2` Gate 2 check (especially against Fortnow–van Melkebeek 2000 Thm 4.7, Diehl–van Melkebeek 2006, Williams 2005/2007, and Buss–Williams 2015); Part 1 (more natural complete problem in $\mathrm{NTISP}(n, n^{1/2})$) remains open.
