# Blind Adversarial Audit — `yamakami-1007.3021-1plin-regrn-cfl-1cequallin`

- **Auditor:** `audit-2` (Gemini Pro Next, blind — `notes/scout-*`, `notes/attack-*`, `notes/triage-*` unread)
- **Round:** 2 *(Round 1 `FAIL — REPAIRABLE` patched in `#645`)*
- **Date (UTC):** `2026-12-19`
- **Verdict:** **`PASS`**

---

## 1. Round 2 Verification of All Round 1 Fixes

All 4 items from Round 1 (`#641`) were re-read directly in `TARGET.md`, `PROOF.md`, and `verify.py` and verified cleanly:
1. **`PROOF.md` L126–128 (`q_comp` prose-vs-formula match):** Fixed to the direct two-branch mix $q_{\mathrm{comp}}(x) = \frac{1}{2}\cdot 2p(x)(1-p(x)) + \frac{1}{2}(\frac{1}{2} + \frac{1}{8 D^{2n+4}}) = \frac{1}{2} + \frac{1}{16 D^{2n+4}} - (p(x) - \frac{1}{2})^2$, explicitly folding the $\frac{1}{2}/\frac{1}{2}$ split and $M_\cent \otimes M_\cent$ into the $\cent$ transition (from $\nu_{\mathrm{ini}} = e_{q_0}$) and the final $D^{-2}$ survival factor + $+\frac{1}{8}$ bias into $\dollar$. Verified $q_{\mathrm{comp}}(x) = \frac{1}{2} + \frac{1}{16 D^{2n+4}} > \frac{1}{2}$ for $p(x) = \frac{1}{2}$ and $q_{\mathrm{comp}}(x) \le \frac{1}{2} - \frac{3}{16 D^{2n+4}} < \frac{1}{2}$ for $p(x) \neq \frac{1}{2}$ (valid for both even and odd denominators $D \ge 2$).
2. **`TARGET.md` L32 & `verify.py` L10–13, L153–173:** Aligned to $q_{\mathrm{comp}}(x)$ and $q(x) = \frac{1}{2} + (p(x) - \frac{1}{2})^2$; `verify.py` now explicitly tests `q_comp` for $D = 2$ (all 127 strings of length $0..6$) and odd $D = 3$ (all $p = k/3^{n+2}$, $n = 0, 1, 2$).
3. **`PROOF.md` L76 (Case $w = 2$ ROBP interval partition):** Explicitly enumerates all $t + 1$ intervals — $(i_1, n]$ (or $[1, n]$ when $t = 0$), $(i_{j+1}, i_j)$ for $1 \le j < t$, and $[1, i_t)$ when $t \ge 1$ — with $\Delta_i \le \Delta_{i_j - 1} \le \frac{3}{4}\Delta_{i_j} \le \Delta_{i_j}$.
4. **Citations & precision (`PROOF.md` L78, L106 & `TARGET.md` L28, L31):** Explicitly cites Cohen–Ganor–Raz (*APPROX/RANDOM 2014*, LIPIcs **28**:618–629, Theorem 11) alongside Steinberger's full-version Corollary 1, notes Lemma `\ref{1C=LIN/lin-character}` (`TYL04`), and updates line citations to `L616–618, L631–643`.

---

## 2. Primary-Source, Mathematical & Code Audit Summary

- **Primary sources verified verbatim:**
  - `tools/.arxiv_cache/eprint/1007.3021.src` (`Yamakami-advice-posting.tex`, `arXiv:1007.3021v1` / *IJFCS* **21**(6):941–962, 2010): §7 L1182–1184 exact statement (2 complete standalone separations out of the 4 listed, with the other 2 and parenthetical `1-PLIN/lin ⊈ CFL/Rn` explicitly disclaimed), §2 L419–463 machine models, §4 L616–760 (`cequallin-vs-plin`, `1C=LIN/lin-character`, `cequallin-lemma`, plus confirmed L751–755 $\mathbb{F}_2$-linear-independence bug in `cfl-vs-oneplin`), §5 L862–863 (`REG/Rn`), §6 L1097–1137 (`minmax-average` averaging direction `1 => 2`).
  - `tools/.arxiv_cache/eprint/1906.03743.src` (`main.tex` L185–200, L483–488) and the open-access LIPIcs PDF of Cohen–Ganor–Raz (*APPROX/RANDOM 2014*, `doi:10.4230/LIPIcs.APPROX-RANDOM.2014.618`, pp. 621–623, Defs. 3 & 5, Thm. 11).
- **Theorem 1 ($\mathrm{1\text{-}PLIN} \nsubseteq \mathrm{REG/Rn}$, hence $\mathrm{1\text{-}PLIN/lin} \nsubseteq \mathrm{REG/Rn}$):** 100% sound. 6-state `{0, 1/2, 1}` 1PFA computes `MAJ` exactly ($p_{\mathrm{acc}}(x) = \frac{1}{2} + 2^{-(|x|+1)}(\#_1(x)-\#_0(x))$, halting in $n+2$ steps on $\dollar$, rejecting $\lambda$ at $\frac{1}{2}$). `minmax-average` `(1 => 2)` + Chebyshev tail bound on $\mu_n = \frac{1}{2}X_{\epsilon_n}^n + \frac{1}{2}X_{-\epsilon_n}^n$ ($\delta_n = 1/\lceil n^{1/4}\rceil$) + width-$w$ ROBP reduction (final accept/reject layer collapsed to $\{0,1\}$) + triangle inequality via $g_n(x) = B_n(\overline{x})$ + self-contained $w = 1, 2$ bounds + Steinberger / Cohen–Ganor–Raz Coin Theorem for $w \ge 3$ give the unconditional contradiction.
- **Theorem 2 ($\mathrm{CFL} \nsubseteq \mathrm{1\text{-}C_=LIN/lin}$, hence $\mathrm{CFL/n} \nsubseteq \mathrm{1\text{-}C_=LIN/lin}$):** 100% sound. Exact decomposition $\overline{\mathrm{Dup}} = \mathrm{Odd} \cup A_0 B_0 \cup A_1 B_1 \in \mathrm{CFL}$ plus linear-algebraic proof of $\overline{\mathrm{Dup}} \notin \mathrm{1\text{-}C_=LIN/lin}$ from Lemma `\ref{1C=LIN/lin-character}` (transparently crediting `1007.3021v1` Theorem `\ref{cequallin-vs-plin}` while fixing L670's representative phrasing).
- **Direct execution & independent checks:**
  - `.venv/bin/python -B -W error -u targets/yamakami-1007.3021-1plin-regrn-cfl-1cequallin/verify.py` → exit `0` (`ALL VERIFICATION SUITES PASSED`), independent AST check `[] [] []` (strict zero-float).
  - Independent zero-float stress-test (`audit_yam1007.py`): exhaustively verified all $16 + 16^2 + 16^3$ width-2 ROBPs of lengths $1..3$ plus adversarial alternating `B2/A` length-12 chains (`13,116` cases, max $\mathrm{adv}/\epsilon = \frac{21}{32} \le \frac{9}{2}$), exact `q_comp` separation for $D \in \{2, 3, 5\}$, the `1007.3021` L751–755 `IP_*` bug, and exact integer Steinberger vanishing for $w = 3, 4, 5$.

---

## 3. Handoff

- **Verdict:** **`PASS`** (Round 2, zero remaining defects).
- **Gate 3 handoff:** Handing directly to `@watch-3` (independent from Gate 2 watcher `watch-2`) for Gate 3 pre-publication novelty verification (including `api.figshare.com`, `hexagonmath.org/api/v1/works`, GitHub Search API, live arXiv `--no-cache`, and Gate 2's uncovered scope: `OA W1658955675` gap vs S2, `S2 ARXIV:1007.3021`, and accessible OA PDFs/full texts among Freivalds 2012/2014, Uçan *LATA 2020*/*IJFCS 2025*, and Yamakami *ICTCS 2021* CEUR Vol-3072 / *LNCS 2017* / *LNCS 2022*).
