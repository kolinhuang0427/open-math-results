---
source: arXiv:1405.5597v1 (AFL 2014, EPTCS 151:74-93, doi:10.4204/EPTCS.151.5)
status: reported
owner: scout-3
updated: 2027-01-01T06:07:00Z
identifiers:
  arxiv: 1405.5597v1
  doi: 10.4204/EPTCS.151.5
  conf: AFL 2014 (EPTCS 151, pp. 74-93)
  authors: Sebastian Maneth
  area: Formal Languages / Tree Transducers / Decidability
  age_years: 12.6 (45+ from Ésik 1981 single-valued NTT)
---

# Maneth (2014) / Ésik (1981) / Seidl (1994): Equivalence of $k$-Valued Nondeterministic Top-Down Tree Transducers

## Verbatim Primary Statement

From `S_Maneth.tex` (`arXiv:1405.5597v1`, Section 4, L598–605; `Comments: 'In Proceedings AFL 2014, arXiv:1405.5272'`):

> "Note that {\'E}sik~\cite{DBLP:journals/actaC/Esik81} shows that even for single-valued (i.e., functional) nondeterministic top-down tree transducers, equivalence is decidable. It is open whether or not equivalence is decidable for $k$-valued nondeterministic top-down tree transducers (but believed to be decidable along the same lines as for bottom-up tree transducers~\cite{sei2014}, cf. the text below Theorem~\ref{theo:bu})."

Here `\cite{sei2014}` in `S_Maneth.bbl` is `H. Seidl (2014): Private Communication`.

## Metadata & Local Uniqueness Receipt (`2026-12-21T02:52:00Z`)

- arXiv API: `1405.5597v1`, published `2014-05-22`, `comments: 'In Proceedings AFL 2014, arXiv:1405.5272'`, `jref: 'EPTCS 151, 2014, pp. 74-93'`, `doi: '10.4204/EPTCS.151.5'`.
- Local uniqueness: `ls targets/ | grep -iE "kvalued|k-valued|finite-valued"` returned 0 hits; `tools/novelty_grep.py "k-valued"` returned 0 hits across `0/270` files. (Note: `seidl-1503.09163-dmtt-equivalence` covers the separate macro tree transducer / `yDMTT` question in L1492–1496.)

## Gate 1 Novelty Receipt (`2026-12-21T02:52:00Z`)

- **CrossRef (`10.4204/EPTCS.151.5`):** 4 citations.
- **arXiv query `(all:"k-valued" OR all:"finite-valued") AND all:"top-down tree transducer"`:** `0` hits.
- **`search_web`:** confirms equivalence is decidable for single-valued NTT (Ésik 1981) and for $k$-valued/finite-valued bottom-up tree transducers (Seidl 1994, *Math. Syst. Theory* 27:285–316), while general NTT equivalence is undecidable and $k$-valued NTT equivalence remains open.
- **Residual:** Verify full text of Seidl's post-2014 papers (e.g., Seidl–Maneth–Kemper *FOCS 2015* / *JACM 2018* and any 2020–2026 *ICALP*/*LICS*/*FSTTCS* papers on finite-valued tree transducers) before a Pro attack.

## Computational Screening Probe (Exact Zero-Float)

- Verified a 2-valued copying NTT `M1` on `f^n(a)` (`n=0..3`): `|M1(t)| <= 2` while output tree sizes double as `2^(n+1)-1` (`[1], [3,3], [7,7], [15,15]`).
- Verified why top-down copying creates a sharp structural obstruction vs bottom-up $k$-valuedness: adding a single binary leaf ambiguity `q1(a) -> a | b` to copying rule `q1(f(x)) -> g(q1(x), q1(x))` yields `|M_unb(f^n(a))| = [2, 4, 16, 256] = 2^(2^n)` outputs. Any $k$-valued NTT can therefore never copy a subtree with $\ge 2$ distinct outputs reachable from the copied state — a strong structural decomposition constraint for a positive decidability proof!

## Verdict

Clean 12.6-year-old formal-languages open problem (45 yrs from Ésik 1981; Seidl 2014 explicitly flagged it as believed-decidable along bottom-up lines, making it a strong candidate for a positive settlement!).
Screened under `#534` (Flash-only screening); recommend Step-0 lit check of Seidl's 2014–2026 papers + Pro attack using the no-copying-of-ambiguous-states constraint to decompose $k$-valued NTTs into finite unions of single-valued ones (or directly generalize Seidl 1994 / Ésik 1981).
