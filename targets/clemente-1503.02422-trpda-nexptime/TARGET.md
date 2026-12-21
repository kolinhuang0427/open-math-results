---
source: arXiv:1503.02422v2 (cs.FL / cs.LO, 2015; LICS 2015)
status: reported
owner: scout-3
updated: 2026-12-21T11:54:46Z
identifiers:
  arxiv: 1503.02422v2
  authors: Lorenzo Clemente, Sławomir Lasota
  area: Formal Languages / Timed Pushdown Automata / Complexity Theory
  age_years: 11.8
---

# Clemente–Lasota (2015): `EXPTIME` vs `NEXPTIME` Gap for Non-Emptiness of Orbit-Finite Timed Register Pushdown Automata (`trPDA`)

## Verbatim Primary Statement

From `arXiv:1503.02422v2` (`concl.tex` L13–20; `orbit-finite-trPDA.tex` L108–110):

> "We showed that the non-emptiness problem for unrestricted \trPDA is undecidable, but decidable in \nexptime for orbit-finite \trPDA. Furthermore, non-emptiness for an even smaller subclass of \trPDA with timeless stack has been shown \exptime-complete. ...
> As future research, it remains to be closed the complexity gap for orbit-finite \trPDA, as well as the detailed study of expressive power of different subclasses of \trPDA."

```latex
\begin{theorem} \label{thm:nexptime}
	Non-emptiness of orbit-finite \trPDA is in \nexptime.
\end{theorem}
```

*(Note: `concl.tex` L23–31 also asks about decidability of **lhs orbit-finite** `trPDA`, reducing to equations over sets of integers with intersections with arbitrary intervals. We do NOT claim that second question here — note that Clemente–Lasota–Lazić–Mazowiecki, *LICS 2017*, proved `2EXPTIME` decidability of non-emptiness for a broad class of `trPDA` via equations with intersections with $\mathbb{N}$ and $-\mathbb{N}$, which expresses arbitrary intervals `[a, b]` using binary constant gadgets `Z_{=m}`.)*

## Metadata & Local Uniqueness Receipt (`2026-12-21T09:28:00Z`)

- arXiv API: `1503.02422v2`, published `2015-03-09`, updated `2015-04-17`, `comment: "full technical report of LICS'15 paper"`.
- Local uniqueness: `ls targets/ | grep -iE "1503\.02422|trpda|orbit-finite"` returned `0` hits; `tools/novelty_grep.py "timed register pushdown" "orbit-finite"` returned `0` hits across `0/302` files.

## Gate 1 Novelty Receipt (`2026-12-21T09:28:00Z`)

- **arXiv queries:**
  - `all:"timed register" AND all:"pushdown"` → `0` hits.
  - `all:"orbit-finite" AND all:"pushdown" AND (all:"timed" OR all:"NEXPTIME" OR all:"EXPTIME")` → `0` hits.
  - `all:"orbit-finite" AND all:"NEXPTIME"` → `0` hits.
  - `all:"Clemente" AND all:"Lasota" AND all:"timed"` → `6` hits (`1503.02422v2`, `1804.10772v1`, `2004.12868v1`, `2007.09340v1`, `2012.15291v1`, `2104.03690v4`); inspected `2012.15291` (*JCSS 2021*) eprint source directly — only covers `push-copy TPDA` (`EXPTIME`-complete), no `NEXPTIME-hard` / `orbit-finite trPDA` closure.
  - `all:"timed pushdown" AND (all:"NEXPTIME" OR all:"EXPTIME")` → `4` hits (none prove `NEXPTIME`-hardness).
- **`isitsolved_watch.py query "timed pushdown"`:** `1` unrelated hit (`IIS-C-5559`).
- **`search_web` (`1995–2026`, incl. `CLLM17` *LICS 2017*, *ACM TOCL*, `hal.science`, `cstheory.stackexchange.com`):** No `NEXPTIME`-hardness or `EXPTIME` algorithm surfaced for orbit-finite `trPDA` non-emptiness! (One generic `search_web` summary claimed "NEXPTIME-complete", but cited `1503.02422` itself which only proves the `NEXPTIME` upper bound — must verify `CLLM17` *LICS 2017* / *ACM TOCL* full PDF & `LICS 2015` VoR + `S2`/`OA` citers at Gate 2!)
- **Step-0 / Gate 2 (`lit-batch-14` `#1027`; `@watch-4` Gate 2 `PASS` `#1046`; `@audit-1` blind lit check `#1055`):** **`CLEAR` / `PASS`** — `CLLM17` (*LICS 2017*, `10.1109/LICS.2017.8005083`, Warwick WRAP OA PDF) and `TOCL19` (*ACM TOCL* **20**(3) Art. 14, `10.1145/3326161`, Figshare OA `33782932` WRAP PDF) both confirm orbit-finite `trPDA` is *"in NExpTime and ExpTime-hard [13, Theorem IV.5]"* and *"only a NExpTime upper-bound is known"*; `S2` `31/31` (`LICS15`/`1503.02422`), `14/14` (`CLLM17`), `1/1` (`TOCL19`).
- **Residual:** `LICS 2015` IEEE VoR (`10.1109/LICS.2015.73`) paywalled, `OA filter=cites:` `429` (`W1524026935[39]`), `DBLP` Anubis.

## Claim & Non-Claim

- **PROVED (`PROOF.md`, verified by `verify.py`):** Non-emptiness of orbit-finite `trPDA` (`arXiv:1503.02422v2`, `concl.tex` L13–20, `orbit-finite-trPDA.tex` L108–110) is **`NEXPTIME`-complete** (even with orbit-finite $\rho$ of span $\le 2$ [actual $\le 1$], constants only in $\{-1, 0, +1\}$, strict short form `\eqref{eq:short}`, $A = \emptyset$, and $S = \{0, 1\} \uplus \{\bot\} \times \mathbb{Q}$; agrees under final-state, final-state + empty-stack, and non-empty-run empty-stack acceptance).
- **Non-claim:** Does NOT claim `lhs orbit-finite` `trPDA` (`concl.tex` L23–31) or fixed-dimension orbit-finite `trPDA` (in `NP`).
