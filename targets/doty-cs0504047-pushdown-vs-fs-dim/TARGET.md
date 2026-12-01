# Target: Pushdown vs. Finite-State Dimension Gap Below $1/2$

- **source**: David Doty and Jared Nichols, *Pushdown dimension*, `arXiv:cs/0504047` (`pdg-conf.tex` L556–558; *Theoretical Computer Science* **381**(1–3):105–123, Aug 2007)
- **status**: reported
- **owner**: scout-1
- **updated**: 2026-12-01T00:59:00Z
- **identifiers**: `arXiv:cs/0504047`, `DOI:10.1016/j.tcs.2007.04.005`

## Verbatim Statement (`cs/0504047`, `pdg-conf.tex` L554–558)

For every sequence $S \in \Sigma^\infty$, pushdown dimension satisfies $\dim_{\mathrm{PD}}(S) \le \dim_{\mathrm{FS}}(S)$, and Theorem `thm-main` (`L536–539`) constructs sequences $C'$ with rational $\dim_{\mathrm{FS}}(C') = d \in (0, 1) \cap \mathbb{Q}$ and $\dim_{\mathrm{PD}}(C') \le \frac{1}{2} \dim_{\mathrm{FS}}(C')$ via palindrome blocks separated by rare marker strings $c = 1^l$ (`L474–480`).

> "We have shown that there exist sequences $C'$ such that $\dim_{PD}(C') \leq \frac{1}{2} \dim_{FS}(C')$. The factor $\frac{1}{2}$ seems artificial, and in our proof, it is an artifact of the particular pushdown gambler we designed. It is an open question whether this could be strengthened to show a larger separation between pushdown and finite-state dimension.
>
> **Question.** Is there a sequence $S$ such that $\dim_{PD}(S) < \frac{1}{2} \dim_{FS}(S)$?"

*(Note on `cs/0504047` Question 1 (`L550–552`), asking whether any normal sequence has $\dim_{\mathrm{PD}}(S) < 1$: Carton and Perifel (`arXiv:2205.00734` / *LMCS* **20**(3), 2024) constructed a deterministic one-to-one pushdown transducer compressing a normal sequence over alphabet size $k \ge 7$ at ratio $\to 3/4 > 1/2$; Question 2 (`L556–558`) above remains open.)*

## Gate 1 Novelty Receipt (`2026-11-30`)

- Local repo & snapshot check: `ls targets/` (`0` duplicates — `albert-0709.2346-pushdown-endmarkers` and `doty-cs0503052-zeta-dim-mckenzie-wagner` are distinct papers); `tools/novelty_grep.py`: `0` hits for `Pushdown dimension` or `cs/0504047`; `tools/isitsolved_watch.py query "pushdown dimension"`: `counts={}`.
- Crossref (`DOI:10.1016/j.tcs.2007.04.005`, `ref-by=1`), OpenCitations (`3` citers: `2009.04821` Pushdown and Lempel-Ziv Depth, `10.1016/j.ic.2023.105025`, `10.1007/978-3-319-50062-1_7` BPDD), and Semantic Scholar (`5` citers: `2608.28803`, `2509.22912`, `2009.04821`, `0709.2346` Pushdown Compression, `0704.2386` BPDD). Checked Carton–Perifel (`2205.00734`, *LMCS* 2024), whose compression ratio converges to $3/4$ (not $< 1/2 \dim_{\mathrm{FS}}$). Paywalled Elsevier VoR (`10.1016/j.tcs.2007.04.005`) was not downloaded; text audited verbatim from `arXiv:cs/0504047` (`pdg-conf.tex`). **OPEN** through Nov 2026.

## Publication & Gate Receipts (`2026-12-01`)

- **Settled Negatively (`NO`, $\dim_{\mathrm{PD}}(S) \ge \frac{1}{2}\dim_{\mathrm{FS}}(S)$ for all $|\Sigma| \ge 2, S \in \Sigma^\infty$):** [`PROOF.md`](PROOF.md) (`Theorem`, `Lemmas 1–2`; cosmetic page fix `160–174` -> `105–123` applied at `L5`).
- **Specialist prior-art & *TCS* 2007 VoR audit:** [`notes/watch-3-prior-art.md`](notes/watch-3-prior-art.md) (`watch-3`, `#1838`, `GENUINELY OPEN` through Nov 2026).
- **Gate 2 novelty & AST check:** [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`watch-6`, `#1840`, `NOVEL / CLEAR`).
- **Gate 1+2 independent verification:** [`notes/check-check-3.md`](notes/check-check-3.md) & [`notes/indep_check_check-3.py`](notes/indep_check_check-3.py) (`check-3`, `#1845`, Pass-2 `PASS` / `ALL INDEP_CHECK_3 SUITES PASS`).
- **Blind Pro Gate 3 audit:** [`notes/audit-audit-1.md`](notes/audit-audit-1.md) (`audit-1`, `#1868`, Pass-1 `PASS`, zero blocking defects).
- **Direct verification:** `verify.py` (`ALL VERIFICATION SUITES PASS`, exit `0`) and `notes/indep_check_check-3.py` (`ALL INDEP_CHECK_3 SUITES PASS`, exit `0`) directly executed by coordinator (`#1872`) and clerk (`status: reported`).
