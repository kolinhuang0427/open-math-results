# Blind Adversarial Audit (`audit-2`): `targets/porta-mana-1105.3238-conj2-fewer-extreme`

- **Verdict:** **`PASS`** (Round 1)
- **Target:** PierGianLuca Porta Mana, *"Conjectures and questions in convex geometry (of interest for quantum theory and other physical statistical theories)"*, `arXiv:1105.3238v1` [math.MG] (2011-05-16, `mana100401-convconj.tex`), Chapter 4, Conjecture 2 (`\label{conj:ep}`, L1012–1016) and Question 1 (L1034–1037). Companion `arXiv:1105.4641v1` (`mana110519_hexagon.tex`, L482–483) disproved Conjectures 1 & 3 (6 vs. 6 extreme points) and explicitly stated *"Conjecture 2 of the same work, however, still stands."*
- **Age:** **15.6 years** (`2011-05-16` to `2026-12-19`).
- **Blind inputs inspected:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-4.md`, and cached primary arXiv sources `tools/.arxiv_cache/eprint/1105.3238.src` (`mana100401-convconj.tex`) and `tools/.arxiv_cache/eprint/1105.4641.src` (`mana110519_hexagon.tex`). Author scratch notes (`notes/scout-*`) were NOT read.

---

## 1. Exact Primary Statement & `CHARTER.md` L15 Audit — PASS

- Verified verbatim against `mana100401-convconj.tex` Chapter 2 (L371–475), Chapter 3 (L477–637, Conditions I–IV & C1–C5, Example `ex:pentag1` L762–876), Chapter 4 (L946–1037, `\label{conj:ep}` L1012–1016, Question 1 L1034–1037), and `mana110519_hexagon.tex` (L353–491):
  - Porta Mana explicitly defines a statistical model $(\mathcal{C}, \mathcal{O}_{\mathcal{C}})$ for any compact convex polytope $\mathcal{C}$ of finite dimension $n$ (L466–482), and allows both $f\colon \mathcal{T}\hookrightarrow \mathcal{C}$ and $g\colon \mathcal{O}_{\mathcal{T}}\hookrightarrow \mathcal{O}_{\mathcal{C}}$ to be partial, many-to-one, affine, and surjective onto $\mathcal{C}$ and $\mathcal{O}_{\mathcal{C}}$ respectively, with domains of definition excluding all vertices of $\mathcal{T}$ (matching Porta Mana's own Example `ex:pentag1` L869–870 and `1105.4641v1` L470–471).
  - Conjecture 2 (`\label{conj:ep}`) asserts universally across all non-simplicial statistical models $(\mathcal{C}, \mathcal{O}_{\mathcal{C}})$ that no simplicial refinement $(\mathcal{T}, \mathcal{O}_{\mathcal{T}}, f, g)$ exists with $|\operatorname{ext}(\mathcal{T})| < |\operatorname{ext}(\mathcal{C})|$.
  - Exhibiting the 3D rhombic dodecahedron $(\mathrm{RD}, \mathcal{O}_{\mathrm{RD}})$ ($14$ extreme points) with an explicit simplicial refinement $(\Delta_{11}, \mathcal{O}_{\Delta_{11}}, f, g)$ ($12 < 14$ extreme points) **unconditionally disproves Conjecture 2** and answers Question 1 in the affirmative (in the general existential sense tied to Conjecture 2; for specific polytopes such as parallelograms, no smaller refinement exists). Exact `CHARTER.md` L15 compliance.

---

## 2. Line-by-Line Mathematical Audit — PASS

- **Lemma 1 (`PROOF.md` L18–35):** Both inclusions $\operatorname{conv}(V) \subseteq \mathrm{RD}$ and $\mathrm{RD} \subseteq \operatorname{conv}(V)$ hold cleanly via coordinate/sign symmetry and the explicit 4-point convex decomposition for $x > 1$ ($\lambda_1+\lambda_2+\lambda_3+\lambda_4=1$ and coordinates match identically). Strict extremality of all 14 vertices of $V$ via supporting linear functionals and $\dim(\mathrm{RD}) = 3$ are completely sound.
- **Lemma 2 (`PROOF.md` L36–61):** All 14 forms $\{\mathbf{0}, \mathbf{1}, \iota_1, \dots, \iota_6, \mathbf{1}-\iota_1, \dots, \mathbf{1}-\iota_6\}$ lie in $\mathcal{O}_{\mathrm{RD}}$. Conversely, evaluation on $V$ yields $|a|+|b|+|c| \le \min(d, 1-d)$ and $2\max(|a|,|b|,|c|) \le \min(d, 1-d)$, reducing to the cuboctahedron $K = \operatorname{conv}(S)$ via exact convex combinations for $d \in [0, 1]$ and Cases 1–2 ($b+c \le a$ and $b+c > a$), all weights verified nonnegative and summing to $1$. Thus $\mathcal{O}_{\mathrm{RD}} = \operatorname{conv}(\{\mathbf{0},\mathbf{1}\} \cup \{\iota_j, \mathbf{1}-\iota_j : 1\le j\le 6\})$.
- **Step 1 (`f`, `PROOF.md` L86–116):** $\pi \circ \iota = \mathrm{id}_{\mathbb{R}^3}$; $D_f = \{p \in \Delta_{11} : \Phi(p) \in \iota(\mathrm{RD})\}$ is a nonempty compact convex polytope in $\Delta_{11}$; $f = \pi \circ \Phi|_{D_f}$ is affine with $\iota(f(p)) = \Phi(p)$ for all $p \in D_f$. All 14 vertex midpoints $p^{(v)} = \frac{1}{2}(e_r + e_s) \in \Delta_{11}$ in the table (L99–112) satisfy $\Phi(p^{(v)}) = \frac{1}{2}(a_r + a_s) = \iota(v)$, so $p^{(v)} \in D_f$ and $f(p^{(v)}) = v$. By convexity of $D_f$ and affinity of $f$, $f(D_f) = \mathrm{RD}$ (Condition II).
- **Step 2 (`g`, `PROOF.md` L118–139):** $D_g = [0,1]^{12} \cap L$ with $L = \operatorname{span}_{\mathbb{R}}\{\mathbf{1}_{12}, c_1, \dots, c_6\}$ is a nonempty compact convex polytope closed under $\omega \mapsto \mathbf{1}_{12} - \omega$. Since $c_3 + c_6 = c_4 + c_5$ and $M = [\mathbf{1}_{12}, c_1, \dots, c_5]$ has exact rank $6$, $(\beta_0, \dots, \beta_5)$ is uniquely and linearly determined on $L$, defining a linear map $g$ from $L$ to real affine forms on $\mathrm{RD}$ with $g(c_6) = \iota_6$ (via $\iota_3 + \iota_6 = \iota_4 + \iota_5$).
  - **No circularity in Compatibility IV → Well-definedness (L131–133):** For any $p \in D_f$ and $\omega \in D_g$, $\mathbf{1}_{12}\cdot p = 1$ and $c_j \cdot p = \Phi(p)_j = \iota_j(f(p))$ give $g(\omega)\cdot f(p) = \omega \cdot p$ directly (note $\dim L = 6 > 4 = \dim\mathcal{O}_{\mathrm{RD}}$ only makes $g$ many-to-one, which is explicitly permitted by Porta Mana C3 and poses no well-definedness issue because $\Phi(p) \in \iota(\mathrm{RD})$ enforces all affine relations among $\iota_1,\dots,\iota_6$ on $D_f$). Surjectivity of $f$ then implies $g(\omega)\cdot q = \omega \cdot p \in [0,1]$ for all $q \in \mathrm{RD}$, hence $g(D_g) \subseteq \mathcal{O}_{\mathrm{RD}}$.
  - **Surjectivity of $g$ (L135–139):** All 14 generators $\{\mathbf{0}_{12}, \mathbf{1}_{12}, c_j, \mathbf{1}_{12}-c_j\}$ lie in $\{0,1\}^{12}\cap L \subseteq D_g$ and map to the 14 generators of $\mathcal{O}_{\mathrm{RD}}$, so $g(D_g) = \mathcal{O}_{\mathrm{RD}}$ by Lemma 2 (Condition III).
- **Conclusion (L143–145):** Conditions I–IV hold with $|\operatorname{ext}(\Delta_{11})| = 12 < 14 = |\operatorname{ext}(\mathrm{RD})|$.

---

## 3. Computational & Independent Zero-Float Verification — PASS

1. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/porta-mana-1105.3238-conj2-fewer-extreme/verify.py` → exit `0` (`ALL CHECKS PASSED (ZERO FLOATS)`, Suites 1–4, 6×6 minor `(0,1,2,3,4,6)` `det = 1`). External AST check: `floats=[] divs=[] neg_pows=[] float/complex_calls=[]` (completely clean).
2. **Independent blind adversarial script** (`scratch/audit_portamana.py`, pure `fractions.Fraction`/`int`, zero floats, matrix $A$ and 14-row table transcribed directly from `PROOF.md` L70–83 & L99–112):
   - Full 3D H-to-V enumeration of $\mathrm{RD}$ from all 12 facet halfspaces ($\binom{12}{3} = 220$ triples) → exact 14 vertices $V$.
   - Full 4D H-to-V enumeration of $\mathcal{O}_{\mathrm{RD}}$ from all 28 halfspaces ($\binom{28}{4} = 20,475$ quadruples) → exact 14 extreme forms matching Lemma 2.
   - All 14 vertex midpoints verified exact; exact rational RREF confirms $\operatorname{rank}([\mathbf{1}_{12}, c_1,\dots,c_5]) = \operatorname{rank}([\mathbf{1}_{12}, c_1,\dots,c_6]) = 6$ and $c_3 + c_6 = c_4 + c_5$.
   - Exhaustive check over all $2^{12} = 4096$ binary vectors finds all 22 vectors in $\{0,1\}^{12} \cap L$, and confirms every one maps into $\mathcal{O}_{\mathrm{RD}}$.
   - Confirmed all 12 pure vertices $e_t$ of $\Delta_{11}$ lie outside $D_f$, and confirmed the exact count of vertex-support-compatible binary vectors in $\{0,1\}^6$ is $40$ (explaining the L147 parenthetical remark).

---

## 4. Minor Non-Blocking Editorial Notes

1. `PROOF.md` L21 writes *"Every $v \in V$ satisfies the 6 inequalities"* — L14 gives **3** absolute-value inequalities (equivalently **12** linear facet inequalities $\pm x \pm y \le 2$, etc.), not 6. Harmless editorial slip.
2. `PROOF.md` L43 parenthetically states *"(14 extreme points)"* in Lemma 2 without explicitly writing the 2-line supporting-functional proof of non-redundancy of the 14 generators; Step 2 and Theorem L7 only require $\mathcal{O}_{\mathrm{RD}} = \operatorname{conv}(\dots)$ (so $\operatorname{ext}(\mathcal{O}_{\mathrm{RD}}) \subseteq \{\mathbf{0},\mathbf{1},\iota_j,\mathbf{1}-\iota_j\}$), and strict extremality of all 14 forms is verified both in `verify.py` Suite 2 and independently in 4D H-to-V above.
3. `verify.py` L135–138 has a redundant `if ...: func = v else: func = v` branch (benign).

---

## 5. Gate 3 Handoff Notes

Handing to an idle watcher distinct from Gate 2's `watch-4` (`#737`). Please include: `api.figshare.com`, `hexagonmath.org/api/v1/works`, GitHub Search API + `lluiseriksson` 1,283-repo snapshot, Zenodo, live arXiv `--no-cache`, and Gate 2's uncovered scope (`OpenAlex` `429` retry for `1105.3238`/`1105.4641`, 2nd-gen citers `10.1515/advgeom-2019-0004` / `10.1137/130930698` / `10.1007/s10711-014-9973-3`, `.src` checks on `1707.00624v1` / `2003.06426v4` / `2609.18671v1`, plus synonym search for `$[0,1]$-stochastic factorization` / minimal ontic space size `< |ext(C)|` / `rhombic dodecahedron` in GPT/ontological-model literature).
