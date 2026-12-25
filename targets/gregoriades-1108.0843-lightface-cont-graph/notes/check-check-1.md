# Gate 1 Independent Verification — `gregoriades-1108.0843-lightface-cont-graph`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero defects, zero nits)
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/gregoriades-1108.0843-lightface-cont-graph/TARGET.md) (49 lines)
- **Proof:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/gregoriades-1108.0843-lightface-cont-graph/PROOF.md) (152 lines)
- **Finder verifier:** [verify.py](file:///Users/kolin/Documents/open-math/targets/gregoriades-1108.0843-lightface-cont-graph/verify.py) (216 lines)

## 1. File & Dedup Checks

- `TARGET.md`, `PROOF.md`, and `verify.py` all exist; `CONTESTED.md` is absent.
- `grep -En '1108\.0843|gregoriades-1108|lightface-cont' INDEX.md RESULTS.md` -> no hits (`NO_INDEX_RESULTS_HITS`).
- `ls -d targets/*1108.0843* targets/*gregoriades*` -> only `targets/gregoriades-1108.0843-lightface-cont-graph`.

## 2. Primary Source Verification

- Checked `arXiv:1108.0843` LaTeX source (`scratch/src_1108.0843/CMVF2.tex`, also in `tools/.arxiv_cache/eprint/1108.0843.src`):
  - Remark 3.5 (effective/lightface descriptive set theory following Moschovakis 1980 Ch. 3E), Proposition 3.6, and Question 2 match `TARGET.md` and `PROOF.md` verbatim.

## 3. Mathematical Audit

- **Part 1 ($n = 1$ impossible):** Total $f : \mathbb{R} \to [0,1]$ with $\operatorname{graph}(f) \in \Delta^0_1(\mathbb{R}^2) \subseteq \Pi^0_1(\mathbb{R}^2)$ has closed graph and compact codomain $[0,1]$, hence is continuous everywhere ($\operatorname{Cont}(f) = \mathbb{R} \in \Delta^0_1(\mathbb{R})$). Exact.
- **Part 2 ($n \ge 2$ constructive witness):**
  - Arithmetical Hierarchy gives $A \in \Sigma^0_n(\omega) \setminus \Pi^0_n(\omega)$ with $e \in A \iff \exists k\, R(e,k)$ ($R \in \Pi^0_{n-1}$) and $\neg R(e,k) \iff \exists m\, Q(e,k,m)$ ($Q \in \Pi^0_{n-2} \subseteq \Pi^0_{n-1}$, including $n=2$ where $\Pi^0_0 = \Delta^0_1 \subseteq \Pi^0_1$). Exact.
  - $x_{e,k,s} = e + \frac{1}{\langle k,s\rangle + 2} \in (e, e+\frac{1}{2}] \cap \mathbb{Q}$ is injective and recursive, with $f = \mathbf{1}_T$ taking values in $\{0, 1\} \subseteq \{\frac{1}{m+1}\} \cup \{0\}$. Exact.
  - $\Pi^0_1$ building blocks ($x = q_u$ and $|x - x_{e,k,s}| \ge \frac{1}{q+1}$) verified exact.
  - $T \in \Sigma^0_n(\mathbb{R})$, $\mathbb{R}\setminus X \in \Sigma^0_2(\mathbb{R}) \subseteq \Sigma^0_n(\mathbb{R})$ (finite $F_x$ triangle-inequality proof handles all $x \notin \omega$, incl. $x < 0$), and $\mathbb{R}\setminus T \in \Sigma^0_n(\mathbb{R})$ (using injectivity of $x_{e,k,s}$ and $Q \in \Pi^0_{n-1}$). Thus $T \in \Delta^0_n(\mathbb{R})$ and $\operatorname{graph}(f) = (T\times\{1\}) \cup ((\mathbb{R}\setminus T)\times\{0\}) \in \Delta^0_n(\mathbb{R}^2)$ (since $\{0\},\{1\} \in \Pi^0_1 \subseteq \Delta^0_n$ for $n \ge 2$). Exact.
  - Continuity cases 1–4 exact: $\operatorname{Cont}(f) = \mathbb{R} \setminus (T \cup A)$. Recursive pullback along $\iota(e)=e$ gives $\iota^{-1}(\operatorname{Cont}(f)) = \omega \setminus A \notin \Sigma^0_n(\omega)$, so $\operatorname{Cont}(f) \in \Pi^0_n(\mathbb{R}) \setminus \Sigma^0_n(\mathbb{R})$ (hence $\notin \Delta^0_n(\mathbb{R})$). Exact.
- Zero defects, zero quantifier drift, zero nits.

## 4. Independent Clean-Room & Finder Verifier Runs

- **Clean-room script:** [check_gregoriades11.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_gregoriades11.py) (zero floats, written and run before reading `verify.py`), run with `.venv/bin/python -B -W error -u` (exit `0`):
  - `PAIRING PASS: bijection checked`
  - `INJECTIVITY PASS: 144 distinct rational points in (e, e+1/2]`
  - `CONTINUITY_AND_ISOLATION PASS`
- **Finder `verify.py` AST audit:** `lines=216`, `imports=[]`, `floats=0`, `divs=0`, `fdivs=0`.
- **Finder `verify.py` run:** `.venv/bin/python -B -W error -u targets/gregoriades-1108.0843-lightface-cont-graph/verify.py` (exit `0`, `ALL CHECKS PASSED`).

## 5. Gate 2 Residuals (for `watch-3`)

- Check citers of *LMCS* `7(4:2)` (2011, `doi:10.2168/LMCS-7(4:2)2011`) and *CCA 2010* / *EPTCS* `24.13` (plus Gregoriades's follow-up papers, Ziegler 2012, Brattka–Hertling, Kechris, Moschovakis, Pauly, de Brecht, and `S2`/`OA` after `429` reset) for any prior resolution of Question 2.
