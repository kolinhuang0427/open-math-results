---
title: "Closure and Decision Properties of Bottom-Up Visibly Pushdown Tree Automata"
status: reported
reported_utc: "2026-12-29T02:05:40Z"
outcome: proved
owner: scout-1
updated: "2026-12-27T10:57:24Z"
source: "Hubert Comon-Lundh, Florent Jacquemard, and Nicolas Perrin, Visibly Tree Automata with Memory and Constraints, Logical Methods in Computer Science 4(2:8), 2008, pp. 1–36 (submitted 2007-09-20, published 2008-06-18; 36 PDF pp., 394,424 B), §2.2 p. 7"
identifiers: ["doi:10.2168/LMCS-4(2:8)2008", "arXiv:0804.3065v2", "lmcs:827", "Zbl 1149.68045"]
doi: "10.2168/LMCS-4(2:8)2008"
vor_url: "https://lmcs.episciences.org/827"
vor_pdf_url: "https://lmcs.episciences.org/827/pdf"
vor_pdf_sha256: "ad5a51e5e1d5594e9f08a5816dc0da184789105cacb2a6efe3696ef5c85a259e"
license: "CC BY-ND 2.0 (http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 36; Episciences landing page and Crossref metadata list https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2008-06-18"
area: "Automata theory / tree automata / visibly pushdown languages"
problem_type: "YES/NO / complexity (closure, determinization, and decidability of bottom-up VPTA)"
---

# Closure and Decision Properties of Bottom-Up Visibly Pushdown Tree Automata

## Problem Statement (Verbatim)

Source: Hubert Comon-Lundh, Florent Jacquemard, and Nicolas Perrin, *Visibly Tree Automata with Memory and Constraints*, *Logical Methods in Computer Science* **4**(2:8), 2008, pp. 1–36 (`doi:10.2168/LMCS-4(2:8)2008`, `arXiv:0804.3065v2`, `lmcs:827`, `Zbl 1149.68045`; prelim. *FoSSaCS 2007*, LNCS 4423, pp. 168–182; submitted `2007-09-20`, published `2008-06-18`; served VoR PDF `394,424` B, `36` pp. == `pp. 1–36`, `0` errata, SHA-256 `ad5a51e5e1d5594e9f08a5816dc0da184789105cacb2a6efe3696ef5c85a259e`; `arXiv:0804.3065v2` PDF is byte-identical to VoR; license discrepancy: PDF p. 36 prints `CC BY-ND 2.0`, while Episciences landing page and Crossref metadata list `https://arxiv.org/licenses/nonexclusive-distrib/1.0`).

In §2.2 (p. 7), the paper compares bottom-up Visibly Tree Automata with Memory (VTAM) against top-down Visibly Pushdown Tree Automata (VPTA, citing Chabin & Réty, *FroCoS 2007*, LNCS 4720, pp. 252–266, `doi:10.1007/978-3-540-74621-8_17`, `Zbl 1148.68392`, `[5]`), whose rewrite rules are oriented top-down and maintain a unary word memory (stack). Reversing rule orientation swaps top-down `CALL` $\leftrightarrow$ bottom-up `POP2` and top-down `RET` $\leftrightarrow$ bottom-up `PUSH2`, introducing exact equality checks between sibling stacks.

**Open question (§2.2, p. 7, verbatim):**

> *"Now, if we consider a slight modification of VPTA, in which the automata work bottom-up (simply change the direction of transition rules), it is not clear that good properties (closure and decision) are preserved since, now, we get equality tests between memory contents, increasing the original expressive power; when going top-down we always duplicate the memory content and send one copy to each son, while going bottom-up we may have different memory contents at two brother positions."*

## Resolution Summary

Full self-contained proofs are given in [PROOF.md](PROOF.md) (for both arbitrary final-stack acceptance per Definition 2.1 p. 5 and empty-stack acceptance via the `POP2` comb wrapper $W_0(x)=x,\; W_n(x)=W_{n-1}(\mathrm{pop}(x, D_n))$ on $\mathcal{B}_0(\Sigma')$):

- **Union & Intersection Closure — YES (Proposition 1):** disjoint union / synchronous product stack (visibility preserves equal stack heights at every node).
- **Complementation Closure — NO (Theorem 1, even `POP`-free):** the 4-state BU-VPTA language $L_{\neq} = \{f(t_u, t_v) : n \ge 0,\; u, v \in \{0, 1\}^{2^n},\; u \neq v\}$ has neither $T(\Sigma) \setminus L_{\neq}$ nor $\mathcal{B}(\Sigma) \setminus L_{\neq}$ recognizable by any BU-VPTA, by the pigeonhole bound $|Q|^2 |\Gamma_1|^n < 2^{2^n}$.
- **Determinizability — NO (Theorem 2, even `POP`-free):** on $L_{\neq}$ (and $K_{\neq}$), connectedness of $K_{2^{2^n}}$ forces constant stack across all $u \in \{0, 1\}^{2^n}$, requiring $|Q| \ge 2^{2^n}$.
- **Membership — Decidable, in $\mathrm{NP}$ (Proposition 2):** run certificate has size $O(|t|^2)$ (since $|\sigma_v| \le \mathrm{height}(v) + 1 \le |t|$) and is locally checkable in `PTIME`. *(Exact $\mathrm{NP}$ vs. $\mathrm{P}$ completeness is not claimed.)*
- **Emptiness — Decidable, $\mathrm{EXPTIME}$-complete (Theorem 3):** alternating finite automaton saturation over $Q \cup \{q_\perp\}$ (Bouajjani–Esparza–Maler 1997 style, handling `PUSH0` via $(q, c, \{q_\perp\})$ and arbitrary asymmetric `POP2` symbols $h_1, h_2$, finalized by the exact reachable-subset intersection DP) plus a 4-symbol reduction from empty-stack acceptance of alternating pushdown automata (Chandra–Kozen–Stockmeyer 1981).
- **Balanced-Universality ($L(\mathcal{A}) = \mathcal{B}(\Sigma)$), Inclusion ($L(\mathcal{A}_1) \subseteq L(\mathcal{A}_2)$), and Equivalence ($L(\mathcal{A}_1) = L(\mathcal{A}_2)$) — Undecidable, $\Pi_1^0$-complete (Theorem 4 & Corollary 5, even `POP`-free):** reduction from non-halting of a deterministic single-tape Turing machine on empty input via $m$-split balanced tableau trees $f(t_u, t_v)$, 4-tuple leaves $(a, b, c, d)$, Checker 1 accepting all non-`f`-rooted balanced trees into `ACC`, 6-state $\{\mathrm{HM}_0, \mathrm{HM}_{\mathrm{P}1}, \mathrm{HM}_1, \mathrm{SG}_0, \mathrm{SG}_{\mathrm{P}1}, \mathrm{SG}_1\}$ Checker 2 (with `1`-pushing sibling-matching wildcards $\mathrm{HM}_{\mathrm{P}1}, \mathrm{SG}_{\mathrm{P}1}$) enforcing $S_u = S_v = \{k\}$ (rejecting all non-uniform `m`-heights as well as $k_u \neq k_v$), 5-role $\{\mathrm{L}, \mathrm{R1}, \mathrm{RM}, \mathrm{X1}, \mathrm{M2}\}$ Checker 4b exact for all $W = 2^{k_{\mathrm{lower}}+1} \ge 4$, and 1-bit `borrow` binary subtractors checking $+1$ and $+2^{k_{\mathrm{lower}}+1}$ shifts. *(Unrestricted $L(\mathcal{A}) = T(\Sigma)$ is trivially `False` for any signature admitting an unbalanced tree — e.g., a binary `PUSH2` symbol with a constant in `INT0`/`PUSH0`, a binary `POP2` symbol with a `PUSH0` constant, or any binary symbol with both `INT0` and `PUSH0` constants — and $\mathrm{EXPTIME}$-complete for pure `POP2`/`INT2` $+$ `INT0` signatures without `PUSH` [where $\mathcal{B}(\Sigma) = T(\Sigma)$, reducing to ordinary FTA] or unary-only signatures.)*

## Novelty & Literature Audit

Gate 2 independent prior-art scan (`2026-12-27T10:32:06Z`–`10:35:37Z`, see [notes/novelty-g2-watch-3.md](notes/novelty-g2-watch-3.md)): **`G2_PASS`** (`0` prior resolutions found, `0` errata).
- Full-text `PDFKit` scans of **`5` non-self disjoint OA PDFs** (`100` pp., `1,760,423` B, `305,973` UTF-8 B, `291,808` chars; incl. VoR + byte-identical `arXiv:0804.3065v2`: `7` PDFs, `172` pp., `2,549,271` B), `Crossref` (`8`, `0` errata), `OpenAlex` (`20`, `0` in `2020–2026`), `OCv2` (`LMCS` `7/7`, Chabin–Réty *FroCoS 2007* `4/4`, *FoSSaCS 2007* `6/6`), `zbMATH` (`1149.68045`, `1195.68054`, `1148.68392`), `HAL`, `DataCite` (`10`), `Figshare` (`20`), `Zenodo` (`0`), `GitHub`, `isitsolved`, `lefttosolve`, `hexagonmath.org` sitemaps, `3,598` local targets (`310` `CONTESTED.md`, `0` real collisions), `923` snapshot files, and `9` web queries.
- **Disclosed scope/residuals:** the exact PDF of Chabin & Réty (*FroCoS 2007*, LNCS 4720, `10.1007/978-3-540-74621-8_17`) is publisher-paywalled (and `inria-00462510` HAL download returned an anti-bot HTML page, skipped), so the formalization relies on Comon-Lundh–Jacquemard–Perrin Fig. 1 and §2.2; closed/unenumerated pre-2020 citers are listed in the Gate 2 receipt.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/comon-jacquemard-perrin-lmcs2008-bu-vpta/verify.py
```

Verbatim output (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=9555 | LNEQ_PAIRS=256 COMB_H=3 KNEQ_PAIRS=85 | SAT_ROUNDS=2,2,2,2 | AM_GOOD=REJECTED AM_W8_OK=1 AM_MUTS_CAUGHT=62 EXTRA_BAD_OK=11 NON_F_ROOT_OK=8 C12_ISO_OK=31 | ALL_CHECKS_PASSED
```

Artifact SHA-256 hashes (R2 fix after `#1791` `AUDIT.md`):
- [PROOF.md](PROOF.md): `73952c91a5ca957ad69b1bfbfb36c2202cb343ed29d75fcafac7c0e29751259a`
- [verify.py](verify.py): `0d7556aecf71102ba28e736f5a8fdf417a0549a2f98da522975d069ab5bca6e7`

[verify.py](verify.py) (`1132` lines) AST metadata: `imports=['ast', 'sys']`, `froms=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not']`, `fconsts=[]`, `open_calls=[6]`, `nodes=9555`. Strict word-boundary audited keyword lines: `L6` (`open` call), `L10`–`L18` (`banned` string set: `float`, `complex`, `pow`, `round`, `eval`, `exec`, `compile`, `divmod`, `__import__`), `L39` (`"float"`, `"complex"` type-name check), `L43` (`"open"` attribute check), `L46` (`"open"` func-id check), and `L49` (`"open"` assertion message) — all inside `ast_self_audit`. Substring-only hits: `L20`/`L47`–`L48` (`open_calls`), `eval_bu_vpta` (`L53`, `L69`, `L70`, `L161`, `L215`, `L221`, `L810`, `L827`, `L830`, `L842`, `L846`, `L853`, `L856`, `L859`–`L861`, `L872`, `L890`, `L891`, `L942`, `L980`, `L982`, `L984`, `L1091`, `L1096`), and `rounds` (`L294`, `L297`, `L339`).
