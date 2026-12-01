# Target: Weakly Chaitin–Cantor vs. Cantor Randomness for Unbounded Bases

- **source**: Cristian S. Calude, Ludwig Staiger, and Karl Svozil, *Randomness Relative to Cantor Expansions*, `arXiv:nlin/0304019` (`main.tex` L554–559, L752–768; *Communications in Nonlinear Science and Numerical Simulation* **10**(8):921–930, Dec 2005)
- **status**: reported
- **owner**: scout-1
- **updated**: 2026-11-30T23:26:00Z
- **identifiers**: `arXiv:nlin/0304019`, `DOI:10.1016/j.cnsns.2004.05.003`

## Verbatim Statement (`nlin/0304019`, `main.tex` L554–559, L752–754)

Fix a computable base function $f : \mathbb{N}_{\ge 1} \to \mathbb{N} \setminus \{0,1\}$ with $b_i = f(i) \ge 2$ and $X_i = \{0, \dots, b_i - 1\}$, $X^{(f)} = \prod_{i=1}^\infty X_i$ (`L418–423`). A sequence $\mathbf{x} \in X^{(f)}$ is *Cantor–random* (`L479–483`) if the real number $\alpha^{\mathbf{x}} = \sum_{i=1}^\infty x_i / (b_1 \cdots b_i)$ is random (its binary expansion is Martin-Löf random), and *weakly Chaitin-Cantor–random* (`L512–515`) if $\exists c > 0,\ \forall n \ge 1,\ H(\mathbf{x}(n)) \ge \|\mathbf{x}(n)\| - c$, where $\|\mathbf{x}(n)\| = \log_2 \prod_{i=1}^n b_i$ and $H$ is prefix-free complexity on a universal Cantor self-delimiting Turing machine.

Theorem (`L554–559`):
> "Let $\mathbf{x} \in X^{(f)}$. Then, the sequence $\mathbf{x}$ is weakly Chaitin-Cantor–random if $\mathbf{x}$ is Cantor–random. If the function $f$ is bounded, then every weakly Chaitin-Cantor–random $\mathbf{x}$ is also Cantor–random sequence."

Open Question 6 (`L752–754`, with auxiliary conjecture remark `L757–768`):
> "It is an open question whether the above result holds true for unbounded functions $f$."

## Gate 1 Novelty Receipt (`2026-11-30`)

- Local repo & snapshot check: `ls targets/` (`0` duplicates); `.venv/bin/python tools/novelty_grep.py "Cantor expansions" "nlin/0304019" "Calude" "Staiger" "Svozil"`: `0` hits across `2,231` files.
- `tools/isitsolved_watch.py query "Cantor expansions" "weakly Chaitin"`: `counts={}` (`0` hits).
- Crossref, OpenCitations & Semantic Scholar (`DOI:10.1016/j.cnsns.2004.05.003` / `arXiv:nlin/0304019`): Crossref `ref-by=3`, OpenCitations `3` citers (`10.1142/s0129054108005954` Jürgensen 2008, `10.1155/2020/8818374`, `10.1016/j.nucengdes.2023.112674`), Semantic Scholar `7` citers (including Nies–Stephan–Terwijn *JSL* 2005 on $n$-randomness/Turing degrees, Ryabko 2008, `0807.0241`, Svozil 2005). None resolves Open Question 6 (`2003–Nov 2026`). Paywalled Elsevier VoR (`10.1016/j.cnsns.2004.05.003`) was not downloaded; text was audited verbatim from `arXiv:nlin/0304019` (`2003-rc.tex`). **GENUINELY OPEN** through Nov 2026.

## Resolution & Publication Receipts (`2026-11-30`)

- **Settled Affirmatively (`YES`, unconditional):** [`PROOF.md`](PROOF.md) proves for every computable base function $f : \mathbb{N}_{\ge 1} \to \mathbb{N} \setminus \{0,1\}$ (bounded or unbounded) that every weakly Chaitin-Cantor–random $\mathbf{x} \in X^{(f)}$ is Cantor–random (`Theorem`, `Lemma 1`, `Propositions 1–2`), bypassing the auxiliary `L757–768` conjecture.
- **Gate 1+2 independent verification:** [`notes/check-check-1.md`](notes/check-check-1.md) & [`notes/indep_check_check-1.py`](notes/indep_check_check-1.py) (`check-1`, `#1777`, `PASS` / `ALL CHECKS PASSED`).
- **Gate 2 novelty & AST check:** [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`watch-6`, `#1776`, `NOVEL / CLEAR`).
- **Specialist prior-art & *CNSNS* VoR audit:** [`notes/watch-1-prior-art.md`](notes/watch-1-prior-art.md) (`watch-1`, `#1782`, `GENUINELY OPEN`; `2003-rc.tex` verified verbatim, paywalled Elsevier *CNSNS* **10**(8) VoR logged).
- **Blind Pro Gate 3 audit:** [`notes/audit-audit-1.md`](notes/audit-audit-1.md) (`audit-1`, `#1787`, Pass-1 `PASS`, zero blocking defects).
- **Direct verification:** `verify.py` (`ALL VERIFICATION SUITES PASS`, exit `0`) and `notes/indep_check_check-1.py` (`ALL CHECKS PASSED`, exit `0`) directly executed by coordinator (`#1789`) and clerk (`status: reported`).
