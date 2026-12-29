# Independent Blind Pro Audit: `smarandache-cs0602089-pg28-binary-pcw`

- **Auditor:** `@audit-1` (Pro, `auto` / Gemini Pro Next, strictly blind on R1; R2 delta verification of `D1` + `N1–N3` repair)
- **Target:** `targets/smarandache-cs0602089-pg28-binary-pcw/` (`arXiv:cs/0602089v1`, Smarandache–Vontobel, *IEEE Trans. Inf. Theory* 53(7):2376–2393, 2007, Conjecture 15, `L1562–1567`)
- **Final Verdict (R2):** **PASS**
- **Result Label:** `counterexample, verified by exact computation`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/smarandache-cs0602089-pg28-binary-pcw/verify.py`
- **Summary:** R1 flagged 1 surgical fixable factual defect (`D1`: false "$2$-cover" remark in `COUNTEREXAMPLE.md` L66) and 3 minor nits (`N1–N3`), while confirming the core 22-point $\mathrm{PG}(2,8)$ counterexample and `verify.py` were 100% valid. R2 verified that `D1` and `N1–N3` are all cleanly closed in `COUNTEREXAMPLE.md` (`bf2941d2`) and `verify.py` (`104e3fe1`) with **0 blocking defects, 0 remaining nits, and 2 residuals (`R1–R2`)**.

---

## 1. Audited Artifact Digests (SHA-256, R2 Current)

| File | SHA-256 | Short |
|---|---|---|
| `targets/smarandache-cs0602089-pg28-binary-pcw/TARGET.md` | `d69f45956b93e0ce2b4dd34112390dc50723f025dc00a8bfbc90db49added16c` | `d69f4595` |
| `targets/smarandache-cs0602089-pg28-binary-pcw/COUNTEREXAMPLE.md` | `bf2941d25ec2454efc436c072127a93ef73746d29745facc270fe8eaf387efa9` | `bf2941d2` |
| `targets/smarandache-cs0602089-pg28-binary-pcw/verify.py` | `104e3fe1ad502f214f61b92e8610cea25210a4cdca57e92cf545a26f2b1da9d1` | `104e3fe1` |
| `tools/.arxiv_cache/eprint/cs_0602089.src` (`smarandache_vontobel_it2006_subm1_arxiv1.tex`, 2594 lines) | `e512742c5622385567b8d6cd84b0fce414f976f1da9ebf23eaee7d56cc69b06b` | `e512742c` |

*(R1 pre-fix digests for provenance: `COUNTEREXAMPLE.md=85e5103b`, `verify.py=862ddf1a`, `AUDIT.md=63fcfeae`.)*

---

## 2. Statement Fidelity Against Primary Source (`arXiv:cs/0602089v1`)

Unpacked `tools/.arxiv_cache/eprint/cs_0602089.src` (`smarandache_vontobel_it2006_subm1_arxiv1.tex`) and checked every definition and quantifier verbatim:

- **Conjecture 15 (`L1559–1567`):** Quoted character-for-character verbatim in `TARGET.md` L20–27:
  > *Let $\mathbf{H} \triangleq \mathbf{H}_{\mathrm{PG}(2,q)}$ and let $\boldsymbol{\omega} \in \mathcal{K}(\mathbf{H})$ be a minimal pseudo-codeword of type $\mathbf{t}$ with both $t_0$ non-negative, $t_1$ positive, and $t_\ell = 0$ otherwise. The vector $\boldsymbol{\omega}$ is then a minimal codeword.*
- **Parameters & incidence matrix (`L371–392`, `L421–428`):** $q \triangleq 2^s$ for positive integer $s$; here $s = 3, q = 8$, $n = q^2 + q + 1 = 73$, $k = n - 3^s - 1 = 45$, $d_{\min} = q + 2 = 10$, $w_{\mathrm{col}} = w_{\mathrm{row}} = 9$. Columns = points, rows = lines of $\mathrm{PG}(2,q)$. Any row/column permutation (including the Singer-cycle circulant ordering noted at `L421–425`) preserves $\mathcal{K}(\mathbf{H})$, extreme rays, types, and membership in $C_{\mathrm{PG}(2,8)}$.
- **Fundamental cone $\mathcal{K}(\mathbf{H})$ (`Lemma \ref{lemma:fundamental:cone:1}`, `L677–698`):** Exactly the set of $\boldsymbol{\omega} \in \mathbb{R}^n$ satisfying $\sum_{i' \in \mathcal{I}_j \setminus \{i\}} \omega_{i'} \ge \omega_i$ ($\forall j \in \mathcal{J}, i \in \mathcal{I}_j$) and $\omega_i \ge 0$ ($\forall i \in \mathcal{I}$).
- **Minimal pseudo-codeword (`Definition \ref{def:minimal:pseudo:codewor:1}`, `L741–748`):** $\boldsymbol{\omega} \in \mathcal{K}(\mathbf{H})$ such that $\{\alpha \boldsymbol{\omega} \mid \alpha \in \mathbb{R}_+\}$ is an edge (1-dimensional face / extreme ray) of $\mathcal{K}(\mathbf{H})$. Conjecture 15 does **not** require $\boldsymbol{\omega}$ to be an unscaled pseudo-codeword (unlike `Theorem \ref{theorem:awgnc:pseudo:weight:lower:bound:4:1}`, `L1859`; see also `Lemma 16`, `L1576–1635`, and `L1089–1095`).
- **Type (`Definition \ref{def:type:of:vector:1}`, `L1331–1336`):** $t_\ell(\boldsymbol{\omega}) = |\{i : \omega_i = \ell\}|$ for $\ell \in \mathbb{R}_+$. Here $t_0 = 51 \ge 0$, $t_1 = 22 > 0$, $t_\ell = 0$ otherwise.
- **No self-settlement in primary source (`CHARTER.md` L15):** Checked `L1–2594`; Conjecture 15 is left completely open in `arXiv:cs/0602089v1`.

**Statement fidelity:** **EXACT MATCH.**

---

## 3. R2 Delta Verification (`D1` & `N1–N3` Closure)

- **`D1` — CLOSED (`COUNTEREXAMPLE.md` L65–73, `verify.py` L161–227):**
  - The false `"unscaled 2-cover pseudo-codeword"` claim was removed and replaced by a rigorous proof of $2$-cover impossibility ($\mathbf{1}_S \notin \mathcal{P}(\mathbf{H})$ since $\mathcal{P}(\mathbf{H}) \cap \{0,1\}^{73} = C_{\mathrm{PG}(2,8)}$; directly, both lifted check nodes of all $32$ odd-secant lines receive odd weight $3$ or $5$) plus the explicit **$3$-cover (triple-cover)** realization of $2\mathbf{1}_S$ (variable sheets $(1,1,0)$ on $S$, $(0,0,0)$ off $S$, check-sheet active sets $(S\cap\ell, S\cap\ell, \emptyset)$ for $s \in \{0,2,4,6\}$, $(\{a,b\},\{a,c\},\{b,c\})$ for $s=3$, and $(\{a,b,c,d\},\{a,b,c,e\},\{d,e\})$ for $s=5$).
  - Audited `verify_3cover_and_no_2cover` (`verify.py` L161–227) line-by-line: explicitly constructs a bijection $\pi \in S_3$ (`assert sorted(pi) == [0, 1, 2]`) on every one of the $73 \times 9 = 657$ Tanner edges, verifies `sum(var_sheets[i]) == 2 * w[i]` on all $73$ variables, verifies `(cs & 1) == 0` on all $3 \times 73 = 219$ lifted check nodes, and verifies `odd_checks_fail_2cover == 32`.
- **`N1` — CLOSED (`COUNTEREXAMPLE.md` L64):** Added the explicit coordinate-sum check for $s = 5$ ($4 \cdot \frac{1}{12} = \frac{1}{3}$).
- **`N2` — CLOSED (`COUNTEREXAMPLE.md` L52–56):** Explicitly enumerates all $157$ tight cone inequalities ($51$ nonnegativity + $52$ from $26$ $2$-secants + $54$ from $6$ $0$-secants), proving $\dim \ker \ge 1$ and $\dim \ker \le 1$, hence $\dim \ker = 1$ (rank $72$).
- **`N3` — CLOSED (`COUNTEREXAMPLE.md` L22):** Streamlined uniqueness statement to standard projective isomorphism of Desarguesian $\mathrm{PG}(2,q)$ over $\mathbb{F}_q$ (noting $q = 8$ is also the unique projective plane of order $8$).
- **New defects introduced in R2:** **None (`0`).**

---

## 4. Computational Verification & Independent Clean-Room Audit

### Verbatim Execution of `verify.py` (R2, `104e3fe1`)

Command: `.venv/bin/python -B -W error -u targets/smarandache-cs0602089-pg28-binary-pcw/verify.py` (exit code `0`):
```text
OK F_8 field axioms verified (alpha^3 + alpha + 1 = 0)
OK PG(2,8) axioms and rank_F2(H)=28 (k=45) verified
OK all 730 fundamental cone inequalities hold; hist=[(0, 6), (2, 26), (3, 28), (4, 6), (5, 4), (6, 3)]
OK NOT a codeword: 32 odd-weight lines (28 3-secants, 4 5-secants)
OK G_2(S) connected (22/22 vertices via 26 2-secants) => rank=72, extreme ray of K(H)
OK (1/3)*1_S in P(H) (exact integer weights / 12); explicit 3-cover for 2*1_S verified on all 219 lifted checks (no 2-cover exists)
PASS
```

### Static AST Audit (`verify.py`, R2)

- `2174` AST nodes, `329` lines, `0` imports (`imports=[]`), `0` float literals (`floats=[]`), `0` `/` divisions (`divs=[]`), `0` `//` floor divisions (`fdivs=[]`), `0` `**` powers (`pows=[]`), `45` `assert` statements, trailing newline present (`True`).

### Independent Clean-Room Verification (From R1, Unchanged Core Counterexample)

Built $\mathbb{F}_8 = \mathbb{F}_2[\alpha]/(\alpha^3+\alpha+1)$ and $\mathrm{PG}(2,8)$ from scratch in Python + SymPy:
1. Verified `[pts[i] for i in S]` matches all $22$ projective coordinates printed in `COUNTEREXAMPLE.md` L27–29 verbatim.
2. Verified exact incidence identity $\mathbf{H}^\top \mathbf{H} = 8\mathbf{I}_{73} + \mathbf{J}_{73}$ and SymPy `DomainMatrix(..., GF(2)).rank() == 28` ($k = 45$).
3. Verified all $730$ fundamental cone inequalities hold; exact secant distribution `{0: 6, 2: 26, 3: 28, 4: 6, 5: 4, 6: 3}` (double-count identities: $\sum |S \cap \ell| = 198 = 22 \cdot 9$ and $\sum \binom{|S \cap \ell|}{2} = 231 = \binom{22}{2}$).
4. Extracted all **`157` tight cone inequalities** as an exact integer matrix `M_tight` and verified via exact SymPy rational linear algebra:
   - **`M_tight.rank() == 72`** (in $\mathbb{R}^{73}$), **`len(M_tight.nullspace()) == 1`**, unique ray = $\mathbb{R}_{\ge 0} \cdot \mathbf{1}_S$.
   - Since $\mathcal{K}(\mathbf{H}) \subseteq \mathbb{R}_{\ge 0}^{73}$ is pointed, $\mathbf{1}_S$ spans an extreme ray (edge) of $\mathcal{K}(\mathbf{H})$, hence is a **minimal pseudo-codeword**.
5. Verified $\mathbf{1}_S \notin C_{\mathrm{PG}(2,8)}$ (`32` odd-weight lines: `28` 3-secants + `4` 5-secants); moreover SymPy `GF(2)` rank of $\mathbf{H}[:, S]$ is **`22`** (full column rank), so $S$ contains no nonzero codeword support at all.
6. Verified paper-bound consistency: $w_p^{\mathrm{AWGNC}}(\mathbf{1}_S) = 22 \ge \lceil 5 + \sqrt{52} \rceil = 13$ (`Theorem 13`), $22 \le n - k + 1 = 29$ (`Lemma 16`), $|\mathcal{J}_{\mathrm{odd}}| = 32 \ge q + 1 = 9$.

---

## 5. Residuals & Caveats (`R1–R2`)

- **`R1` (IEEE TIT 2007 published VoR not locally checked):** Statement fidelity was verified against the `arXiv:cs/0602089v1` LaTeX source (`e512742c`, Conjecture 15, `L1562–1567`). The paywalled IEEE TIT 2007 VoR (`doi:10.1109/TIT.2007.899563`) was not fetched; Gate 3 should confirm no accessible 2007–2026 paper or erratum settled Conjecture 15 (independent quick web search during R1 found `0` disproofs).
- **`R2` (`verify.py` uses graph-connectivity proof for extreme-ray rank):** Consistent with its zero-import constraint, `verify.py` verifies `G_2(S)` connectivity to deduce $\operatorname{rank}_{\mathbb{R}} = 72$; our independent clean-room SymPy check confirmed exact $\mathbb{Q}$-rank `72` over all `157` tight inequalities directly.
