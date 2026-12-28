---
title: "Unique-Solution Modification of Probabilistic Pushdown Automata Equation Systems"
status: reported
outcome: proved
owner: scout-5
updated: "2026-12-28T04:00:57Z"
source: "Javier Esparza, Antonín Kučera, and Richard Mayr, Model Checking Probabilistic Pushdown Automata, Logical Methods in Computer Science 2(1:2), 2006, pp. 1–31 (submitted 2004-12-09, published 2006-03-06; 31 PDF pp., 404,910 B), §3 p. 9 and Example 3.6 p. 11"
identifiers: ["doi:10.2168/LMCS-2(1:2)2006", "arXiv:cs/0508003v5", "lmcs:2256", "Zbl 1126.68053"]
doi: "10.2168/LMCS-2(1:2)2006"
vor_url: "https://lmcs.episciences.org/2256"
vor_pdf_url: "https://lmcs.episciences.org/2256/pdf"
vor_pdf_sha256: "810a1a5f868de049b74091354a6af5e3f420f5d6ffe49b9d7eb6408cb30fb793"
license: "CC BY-ND 2.0 (http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 31; Episciences landing page and Crossref metadata list https://arxiv.org/licenses/assumed-1991-2003)"
published: "2006-03-06"
area: "Probabilistic verification / pushdown automata / monotone polynomial systems"
problem_type: "YES/NO / construction (modifying pPDA quadratic equation systems to admit a unique solution)"
---

# Unique-Solution Modification of Probabilistic Pushdown Automata Equation Systems

> **Status note:** **Reported** — Theorems A and C (novel; Theorem B(1) explicitly credited as prior art to `[EY12]` Theorem 18 / Lemma 35) proved in [`PROOF.md`](PROOF.md) (`written proof, internally audited`, `check-1-r2`, G2 `watch-2`, blind Pro R2 `audit-1`, G3 `watch-3`). Theorem A is over $\mathbb{Q}_{\ge 0}$ (not $\mathbb{R}_{\ge 0}$); whether every clean pPDA lfp admits an auxiliary-variable monotone quadratic system remains open. Not externally peer-reviewed; not formalized in Lean 4.

## Problem Statement (Verbatim)

Source: Javier Esparza, Antonín Kučera, and Richard Mayr, *Model Checking Probabilistic Pushdown Automata*, *Logical Methods in Computer Science* **2**(1:2), 2006, pp. 1–31 (`doi:10.2168/LMCS-2(1:2)2006`, `lmcs:2256`, `arXiv:cs/0508003v5`, `Zbl 1126.68053`; submitted `2004-12-09`, published `2006-03-06` [Crossref `2006-03-07`]; served VoR PDF `404,910` B, `31` pp. == `pp. 1–31`, `0` errata, SHA-256 `810a1a5f868de049b74091354a6af5e3f420f5d6ffe49b9d7eb6408cb30fb793`; `arXiv:cs/0508003v5` PDF is byte-identical to VoR; license discrepancy: PDF p. 31 prints `CC BY-ND 2.0`, while landing HTML and Crossref metadata list `https://arxiv.org/licenses/assumed-1991-2003`).

For a probabilistic pushdown automaton (pPDA) $\Delta = (Q, \Gamma, \delta, \mathrm{Prob})$ with transitions $|{\alpha}| \le 2$ and regular sets $\mathcal{C}_1, \mathcal{C}_2$, the paper shows (Theorem 3.5, p. 10) that the probabilities $[pXq]$ and $[pX\bullet]$ form the **least fixed point** of an effectively constructible system of monotone quadratic equations over variables $\mathcal{V} = \{\langle pXq \rangle, \langle pX\bullet \rangle : p, q \in Q, X \in \Gamma\}$ (p. 9).

**Open question (§3, p. 9, verbatim):**

> *"In the finite-state case, the equations are linear and can be further modified so that they have a unique solution (which is then computable, e.g., by Gauss elimination). In the case of pPDA, the equations are not linear and cannot be generally solved by analytical methods. The question whether the equations can be further modified so that they have a unique solution is left open; we just note that the method used for finite-state systems is insufficient (this is demonstrated by Example 3.6)."*

## Resolution Summary

Full self-contained proofs are given in [PROOF.md](PROOF.md):

- **Theorem A (NO — exact Theorem 3.5 same-variable monotone quadratic format, *novel*):** For the 1-state, 2-symbol supercritical pBPA $\Delta_0$ ($X \xrightarrow{2/3} YY \mid \frac{1}{3}\varepsilon$, $Y \xrightarrow{3/4} XX \mid \frac{1}{4}\varepsilon$; least fixed point $(x^*, y^*) \in (0, 1)^2$ of $x = \frac{2}{3} y^2 + \frac{1}{3},\; y = \frac{3}{4} x^2 + \frac{1}{4}$), **no** pair $Q_1, Q_2 \in \mathbb{Q}_{\ge 0}[x, y]$ of total degree $\le 2$ makes $(x^*, y^*)$ the unique solution of $x = Q_1(x, y),\; y = Q_2(x, y)$ in $[0, 1]^2$ (without requiring $Q_i(1, 1) \le 1$). Proved via exact ideal basis $\{g_1, g_2, g_3\}$, $\mathbb{Q}$-irreducibility, zero common roots at infinity, Bézout count $4$, and exact ellipse/sum-of-squares identities trapping the fourth real root in $[0, 1]^2$. Lifts identically to the full 4-variable system retaining $\langle X, \bullet\rangle = \langle Y, \bullet\rangle = 0$.
- **Theorem B (Row-sum uniqueness and relaxed fixes — `[EY12]` prior art credited):**
  - **B(1)** (prior art: **Etessami & Yannakakis**, *ACM Trans. Comput. Log.* **13**(2), Article 12, 2012, `doi:10.1145/2159531.2159534`, **Theorem 18 ("Unique Fixed Point Theorem")** and **Lemma 35**; cited via Pontiggia–Bartocci–Chiari, *ACM TOCL* **27**(4), Article 24, Sept. 2026, `arXiv:2404.03515`, p. 26 — **not** claimed novel): after eliminating $0$-variables, every fixed point $y \in \mathcal{D} \setminus \{x^*\}$ on a topologically minimal SCC $S$ has $S$ nonlinear, $y|_S > x^*|_S$, and $R_{pX}(y) = 1$ (hence $R_{pX}(x^*) < 1$) on every row touching $S$.
  - **B(2)(i)** (YES, unconditional for all pPDAs, outside Theorem 3.5 format): pre-eliminating $0$-variables, adding $R_{pX}(x) + \sigma_{pX} = 1$ ($\sigma_{pX} \in [0, 1]$) on every remaining row, and shifting by computable $q_{pX} \in (0, 1 - R_{pX}(x^*)) \cap \mathbb{Q}$ (via Theorem 3.7 / $\mathrm{ExTh}(\mathbb{R})$) on rows touching nonlinear SCCs with $R_{pX}(x^*) < 1$ forces a unique solution in $[0, 1]^{|\mathcal{V}'|+m}$.
  - **B(2)(ii)** (YES, dropping monotonicity): letting $h(x) := \prod_{(p,X) \in \mathcal{R}_{\mathrm{nl}}^{<1}} (1 - R_{pX}(x))$ over remaining rows touching a nonlinear SCC with $R_{pX}(x^*) < 1$ (empty product $h := 1$, so $h(x^*) > 0$), ideal saturation $J := \langle P(x) - x \rangle : h(x)^\infty$ removes every boundary fixed point $y \in V(P(x) - x) \cap \mathcal{D} \setminus \{x^*\}$ whenever every irreducible component of $V_{\mathbb{C}}(P(x) - x)$ containing $y$ lies inside $V_{\mathbb{C}}(h)$ (in particular, whenever $V_{\mathbb{C}}(P(x) - x)$ is $0$-dimensional); explicitly on $\Delta_0$, $g_1 = g_3 = 0$ has $(x^*, y^*)$ as its unique real solution in $\mathbb{R}^2$.
- **Theorem C (Auxiliary-variable monotone quadratic system for $\Delta_0$, *novel*):** Adding three auxiliary variables $(z_2, z_4, z_5)$ yields the 5-variable monotone quadratic system $y = (22 + 36y + 17z_2 + 21z_4 + z_5)/100$, $z_2 = y^2$, $z_4 = z_2^2$, $z_5 = yz_4$, $x = (2z_2 + 1)/3$, which has $(y^*, y^{*2}, y^{*4}, y^{*5}, x^*)$ as its unique fixed point in $[0, 1]^5$ (proved by strict convexity of $q(y) - y$; note $Q_y(\mathbf{1}) = 97/100 < 1$ while the other four rows sum to $1$, so it is not a contraction mapping).

## Novelty & Literature Audit

Gate 2 prior-art scan (`2026-12-27T10:04Z`–`10:08Z`, see [notes/novelty-g2-watch-2.md](notes/novelty-g2-watch-2.md)): **`G2_PASS`** with mandatory `[EY12]` Theorem 18 attribution for Theorem B:
- `0` prior art found for **Theorem A** or **Theorem C** across `32` full-text scanned PDFs (`30` disjoint non-self, `963` pp., `18,655,713` B; incl. VoR+self `1,025` pp., `19,465,533` B), `Crossref` (`28`), `OpenAlex` (`80`, `2026:3`, `filter=cites:` skipped), `S2` (`100/199`, `429` at `offset=100`, stopped), `OCv2` (`37/37`), `Zbl 1126.68053`, `HAL`, `Zenodo`, `DataCite`, `Figshare`, `GitHub`, `isitsolved`, `lefttosolve`, `hexagonmath.org` (`11,029` URLs), `6` arXiv API queries, `13` web queries, `5`-way dedup (`3,595` targets, `0` siblings), and `24` `novelty_grep.py` keywords.
- Mandatory attribution flagged and applied: `[EY12]` Theorem 18 / Lemma 35 (direct prior art for Theorem B(1)'s row-sum uniqueness; ACM-paywalled, verified via `arXiv:2404.03515` p. 26). Other residuals disclosed in the Gate 2 receipt (`www7.in.tum.de` timeout for EKL10, `EY09` ACM closed, `arXiv:2506.18439` `404`, `S2` `99` older citers, closed publisher citers).

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/esparza-lmcs2006-ppda-unique-eq/verify.py
```

Verbatim output (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=2763 | EXAMPLE_3_6_OK bullet_inf_sols_tested=6 b2_reg=True | THM_A_OK id_checks=81 ell_checks=121 sub_checks=36 corners=(0,0),(3/8,1/4),(1/9,7/27) | THM_C_OK q_checks=9 qy_1=97/100 | ALL_CHECKS_PASSED
```

[verify.py](verify.py) (`235` lines) AST metadata: `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=[]`, `open_calls=[7]`, `nodes=2763`. Strict word-boundary audited keyword lines: `L7` (`open` call), `L13`–`L21` (`banned` string set: `float`, `complex`, `pow`, `round`, `eval`, `exec`, `compile`, `divmod`, `__import__`), `L33` (`(float, complex)` tuple in `isinstance`), `L40` (`"open"` attribute check), and `L43` (`"open"` func-id check) — all inside `ast_self_audit` (substring-only: `L23`/`L44`–`L45` `open_calls`).

It verifies:
1. AST self-audit of [verify.py](verify.py);
2. Example 3.6 (p. 11) exact rational solutions for $x \in \{2/3, 1/3, 1/2\}$, Lemma 3.4, and the Theorem B(2)(i) regression check showing why $0$-variable pre-elimination is mandatory;
3. All exact polynomial identities of Theorem A (`81` ideal checks, `121` ellipse/SoS checks, `36` Subcase D1 checks, Case A identities, rational root test, $3p'(y) = (3y+1)^2+5$, sharp corner $(0, 0)$, and boundary corners $(3/8, 1/4)$ and $(1/9, 7/27)$);
4. Exact degree-5 factorization, $Q_y(\mathbf{1}) = 97/100 < 1$, and strict convexity of $q(y) - y$ for Theorem C.

## Scope and Non-Claims

- **Rational vs. real coefficients:** Theorem A applies to $Q_i \in \mathbb{Q}_{\ge 0}[x, y]$ (matching rational pPDA equations); over $\mathbb{R}_{\ge 0}[x, y]$, constant equations $Q_1 = x^*, Q_2 = y^*$ trivially work.
- **Open follow-up:** Whether **every** clean pPDA lfp $x^* \in (0, 1)^n$ admits an auxiliary-variable monotone quadratic system $w = Q(w)$ ($Q_i \in \mathbb{Q}_{\ge 0}[w]$, $\deg \le 2$) with a unique solution in $[0, 1]^{n+m}$ projecting to $x^*$ remains open (see the $1/\sqrt{2}$ remark in [PROOF.md](PROOF.md)).
- **Prior-art credit:** Theorem B(1) is prior art due to `[EY12]` Theorem 18 (not claimed novel). Direct ACM PDFs for `[EY12]` and `[EY09]` are paywalled.
- **Review status:** [PROOF.md](PROOF.md), this document, and [verify.py](verify.py) are **not externally peer-reviewed** and **not formalized in Lean 4**.
