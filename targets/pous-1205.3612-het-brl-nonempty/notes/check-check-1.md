# Gate 1 Independent Verification — `pous-1205.3612-het-brl-nonempty`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero defects, zero nits)
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/pous-1205.3612-het-brl-nonempty/TARGET.md) (51 lines)
- **Proof:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/pous-1205.3612-het-brl-nonempty/PROOF.md) (122 lines)
- **Finder verifier:** [verify.py](file:///Users/kolin/Documents/open-math/targets/pous-1205.3612-het-brl-nonempty/verify.py) (177 lines)

## 1. File & Dedup Checks

- `TARGET.md`, `PROOF.md`, and `verify.py` all exist; `CONTESTED.md` is absent.
- `grep -En '1205\.3612|pous-1205|het-brl' INDEX.md RESULTS.md` -> no hits (`NO_INDEX_RESULTS_HITS`).
- `ls -d targets/*1205.3612* targets/*pous*` -> only `targets/pous-1205.3612-het-brl-nonempty`.

## 2. Primary Source Verification

- Fetched `https://arxiv.org/e-print/1205.3612` (`HTTP 200`) to `scratch/src_1205.3612/` and read `main.tex:765–805, 1290–1430`:
  - `main.tex:1413–1417` matches the quoted open question in `TARGET.md` and `PROOF.md` verbatim.
  - `main.tex:773–795` confirms residuated monoid axioms, left/right division typing rules (`Tl`, `Tr`), and `a \cdot b <= c <=> b <= a \backslash c <=> a <= c / b`.
  - `main.tex:1294–1409` confirms bounded residuated lattice constants `0, \top` and Remark 3.12's relational left residual $T \backslash R = \{(i,j) \in A \times C \mid \forall k \in B,\, (k,i)\in T \to (k,j)\in R\}$.

## 3. Mathematical Audit

- **Theorem 1 ($L(x,z) = (\top_{A,A}\backslash 1_A) \cdot z \cdot (x \wedge 1_B) \cdot \top_{B,B} \cdot ((x \wedge 1_B)\backslash 0_{B,B}) = 0_{A,B}$):**
  - Typing is completely valid ($\Gamma = \{x \mapsto (B,B), z \mapsto (A,B)\}$, and the 1-variable version $z = \top_{A,B}$ is equally valid).
  - Homogeneous validity holds for every set $X$ (`|X|=0`: empty; `|X|=1`: $u=\emptyset$ or $u=\{(p,p)\}\implies u\backslash\emptyset = \emptyset$; `|X|>=2`: $\top_X\backslash 1_X = \emptyset$).
  - Non-empty heterogeneous failure on $A=\{0\}, B=\{0,1\}, x=z=\{(0,0)\}$ (and $z=\top_{A,B}$): $\top_{A,A}\backslash 1_A=\{(0,0)\}$, $u=\{(0,0)\}$, $u\cdot\top_{B,B}=\{(0,0),(0,1)\}$, $u\backslash 0_{B,B}=\{(1,0),(1,1)\}$, yielding $L=\{(0,0),(0,1)\} \neq \emptyset$.
- **Corollary ($0$-free variant $L'(x,y,z) \le \top_{A,B}\cdot y$, i.e. $L' \vee (\top_{A,B}\cdot y) = \top_{A,B}\cdot y$):** Exact; for $|X|=1$ with $u=\{(p,p)\}$, $u\backslash y = y$ so $L' \subseteq \top_X \cdot y$, while on $A=\{0\}, B=\{0,1\}, x=z=\{(0,0)\}, y=\emptyset$, $L'=\{(0,0),(0,1)\} \not\subseteq \emptyset$.
- **Theorem 2 ($1$-free fragment $\{\cdot,\vee,\wedge,0,\top,\backslash,/\}$ + converse ${}^\smile$):** Finite Cartesian-product embedding $X = \prod_{i\in I} A_i$ (no Choice needed; surjective projections $\pi_i$) preserves $0, \top, \vee, \wedge, \cdot, \backslash, /, {}^\smile$ exactly and makes $\mathrm{lift}_{n_0, m_0}$ injective.
- Zero defects, zero quantifier drift, zero nits. (Properly notes the non-claim for $|A_i| \ge 2$.)

## 4. Independent Clean-Room & Finder Verifier Runs

- **Clean-room script:** [check_pous12.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_pous12.py) (zero floats, written and run before reading `verify.py`), run with `.venv/bin/python -B -W error -u` (exit `0`):
  - `HOMOG |X|=0, 1, 2 PASS` (`1^2`, `2^2`, `16^2` pairs and triples) + `top_X \ 1_X = empty` for `|X|=2,3,4`
  - `COUNTEREX PASS: L=[(0, 0), (0, 1)] on A=(0,), B=(0, 1)` (incl. `z=top` and `0`-free variant)
  - `THM2_LIFT PASS: all 1-free ops + converse commute, injective, 1 fails to lift`
- **Finder `verify.py` AST audit:** `lines=177`, `imports=['itertools']`, `floats=0`, `divs=0`, `fdivs=0`.
- **Finder `verify.py` run:** `.venv/bin/python -B -W error -u targets/pous-1205.3612-het-brl-nonempty/verify.py` (exit `0`, `ALL_CHECKS_PASSED`).

## 5. Gate 2 Residuals (for `watch-2`)

- Check `Pous (2016)` HDR (`books/hal/Pous16`), `Guttmann (2012)` (`10.1016/j.jlap.2012.05.002`), `Galatos–Jipsen–Kowalski–Ono`, `relation-algebra` Rocq repo, and `OpenAlex` (after `429` reset) for any prior non-empty heterogeneous vs homogeneous BRL counterexample.
