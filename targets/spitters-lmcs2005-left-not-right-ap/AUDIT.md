# Blind Adversarial Audit: `spitters-lmcs2005-left-not-right-ap`

- **Auditor:** `audit-2` (blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:cs/0512009v3` / `almostperv2.tex`)
- **Date (UTC):** 2026-12-25
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Exactness & Definition Audit

Primary source fetched directly from `https://arxiv.org/e-print/cs/0512009v3` (`almostperv2.tex`, Bas Spitters, *"Almost periodic functions, constructively"*, *LMCS* **1**(3:3):1–7, 2005, `doi:10.2168/LMCS-1(3:3)2005`).

- **Verbatim open question (§5 Conclusions, `almostperv2.tex:521–529`):** Exact word-for-word match with `TARGET.md` and `PROOF.md`.
- **Definitions & constructive setting:**
  - Bishop-style constructive mathematics (`almostperv2.tex:61–63`), topological group (Def. 1, L107–110), Bishop–Bridges locally compact metric space (L171–177), quasinormed space $C_b(G, \mathbb{F})$ ($\mathbb{F} \in \{\mathbb{R}, \mathbb{C}\}$, L312–316), total boundedness requiring a finitely enumerable $\varepsilon$-net **inside** $A$ (L318–322), left/right almost periodicity (Def. 4, L432–438), pseudometric $d_f(a, b) = \sup_{g \in S_f} |g(a) - g(b)|$ (L457), and left almost invariance (Def. 5, L466–470) all match `PROOF.md` verbatim with zero quantifier or hypothesis drift.
- **Logical strength:** `PROOF.md` uses intuitionistic logic with **zero** choice axioms (not even CC/DC), **zero** LEM, and **zero** Markov's principle, so `(LAP ⇒ RAP) ⇒ LPO` holds across `BISH`, `IZF`, `CZF`, `MLTT`, and `HA^omega` (and is refuted in `INT` and `RUSS`).

---

## 2. Step-by-Step Constructive Proof Audit

### Section 2 (Fixed Metric Group $G = F_\omega$)
- Reduced-word carrier over $\mathbb{Z} \setminus \{0\}$ with stack reduction $\mathrm{red}$ has decidable equality and standard group structure.
- Prefix-free positive binary encoding $\mathrm{enc} : F_\omega \to \mathbb{N}_{\ge 1}$ (`1` followed by $1^{c(\ell_i)}0$ blocks with $c(\ell_i) \ge 1$) is strictly injective with primitive-recursive partial decoder $\mathrm{dec}$ ($\mathrm{enc}(e) = 1$, $\mathrm{enc}(x_0) = 6$, $\mathrm{enc}(x_0^2) = 26$).
- Proper metric $d(u, v) = |\mathrm{enc}(u) - \mathrm{enc}(v)|$ constructively yields a discrete, Hausdorff, complete, countable, separable, Bishop-locally-compact metric group (every bounded subset lies in a compact ball $K_M = \{w : \mathrm{enc}(w) \le M\}$; group operations are uniformly continuous with $\delta = 1/2$; counting measure provides a constructive bi-invariant Haar integral). **Airtight.**

### Section 3 & Section 4 (Homomorphism $\rho_\alpha$, Family $\{f_\alpha\}$, and Theorem 1)
- **Lemma 1:** Stack-reduction cancellation preserves products in $S_3$, so $\rho_\alpha : F_\omega \to S_3$ is a group homomorphism.
- **Exact algebraic identities checked:**
  - $c = (1, 2, 0)$, $c^2 = (2, 0, 1)$, $t = (1, 0, 2)$ with $(pq)(i) = p(q(i))$.
  - $a_0 = x_0^2$, $a_1 = x_0$, $a_2 = e$ satisfy $\rho_\alpha(a_j)^{-1}(2) = j$ for $j \in \{0, 1, 2\}$.
  - Left translate: $(T_s f_\alpha)(w) = \rho_\alpha(w)^{-1}(\rho_\alpha(s)^{-1}(2)) = (T_{a_j} f_\alpha)(w)$ for $j = \rho_\alpha(s)^{-1}(2)$, giving exact $0$-error left almost periodicity (as well as left Bohr almost periodicity via $b_0 = x_0, b_1 = x_0^2, b_2 = e$ and 3D left almost invariance via the $3 \times 3$ evaluation matrix of determinant $-9 \neq 0$).
  - Right translate: $(T^s f_\alpha)(a_j) = \rho_\alpha(s)^{-1}(j)$ recovers the full permutation $\rho_\alpha(s)^{-1} \in S_3$.
- **`(ii) => (i)` (`∀α, RAP(f_α) ⇒ LPO`):**
  - Instantiating total boundedness of $S^{f_\alpha}$ at $\varepsilon = 1$ yields a finite list $g_1, \dots, g_m \in S^{f_\alpha}$. Extracting concrete words $(u_1, \dots, u_m) \in F_\omega^m$ requires only **finite induction on $m$** (provable in pure intuitionistic logic without any choice axiom).
  - For $\{0, 1, 2\}$-valued functions in $\mathbb{R}$ or $\mathbb{C}$, $|y - z| < 1 \implies y = z$ is constructively valid ($y \neq z \implies |y - z| \ge 1$).
  - Cutoff $K = \max(\{0\} \cup \{k + 1 : \pm(k+2) \text{ occurs in some } u_i\})$ decides $(\exists k < K,\, \alpha(k) = 1) \lor (\forall k < K,\, \alpha(k) = 0)$.
  - In the second branch, every $\rho_\alpha(u_i)^{-1} \in A_3$; for arbitrary $k \in \mathbb{N}$, assuming $\alpha(k) = 1$ yields $s = x_{k+1}$ with $\rho_\alpha(s)^{-1} = t \in S_3 \setminus A_3$, contradicting $(T^s f_\alpha)(a_j) = (T^{u_i} f_\alpha)(a_j)$ for all $j \in \{0, 1, 2\}$. By disjunctive syllogism on the decidable dichotomy $\alpha(k) \in \{0, 1\}$, $\alpha(k) = 0$. **Zero choice, zero LEM, zero MP.**
- **`(i) => (ii)` (`LPO ⇒ ∀α, RAP(f_α)`):** Existential elimination on $\exists k_0,\, \alpha(k_0) = 1$ builds the explicit 6-element $0$-error net $R \subseteq F_\omega$ surjecting onto $S_3$; the all-zero branch uses the 3-element net $\{a_0, a_1, a_2\}$.
- **`(ii) <=> (iii)`:** Exact isometry $d_{f_\alpha}(u, v) = \|T^u f_\alpha - T^v f_\alpha\|_\infty \in \{0, 1, 2\}$ attained on $\{a_0, a_1, a_2\}$, with $\varepsilon' = \min(\varepsilon, 1)$ equating total boundedness in the quasinorm and in $d_{f_\alpha}$. **Airtight.**

### Section 5 & Section 6 (Corollary 2 & Scope Boundaries)
- **Corollary 2 ($G_\alpha \le S_3$):** Reduction of `LPO` to at-most-one-`1` sequences $\tilde\alpha(n) = \beta(n)\prod_{j<n}(1-\beta(j))$ is constructively exact. Crucially, the integer group multiplication on $G_\alpha$ is constructively computable without knowing $\exists k,\, \alpha(k) = 1$ (any product landing in $S_3 \setminus A_3$ has at least one factor $\ge 3$ supplying the unique witness $k$), and $K_M = \{n \le M : n \in G_\alpha\}$ gives Bishop local compactness.
- **Remark & Scope Boundaries (§5–§6):** Accurately identifies the Loomis Lemma 41B obstruction (ambient 6-element cover in $C_b(F_\omega)$ vs. finite net inside $S^{f_\alpha}$) and cleanly states scope boundaries (ambient precompactness vs. Spitters/Bishop total boundedness; abelian/compact groups).

---

## 3. Verification Runs

### 3.1 Target `verify.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/spitters-lmcs2005-left-not-right-ap/verify.py
```
- **Result:** Exit code `0`:
  - `S3_OK order=6 assoc_triples=216 even_odd_min_sep=1`
  - `FREE_GROUP_OK universe=471 ball_256=16 enc_e=1 enc_x0=6 enc_x0sq=26`
  - `ALPHA_FAMILY_OK cases=9 hom_pairs=129600 left_pairs=508680 iso_pairs=14400 det3_span=-9`
  - `ADVERSARY_AND_SUBGROUP_OK nets=6 subgroup_cases=3`
  - `ALL_OK`
- **AST check:** Independently confirmed `0` float/complex constants, `0` `/` or `//` divisions, and `0` `float`/`complex` identifiers in `verify.py`.

### 3.2 Independent Zero-Shared-Code Check (`/tmp/audit2_spitters_check.py`)
Command:
```bash
.venv/bin/python -B -W error -u /tmp/audit2_spitters_check.py
```
- **Result:** Exit code `0` (< 1s), `ALL INDEPENDENT CHECKS PASSED`:
  1. AST purity check on target `verify.py` PASS.
  2. Independent affine-mod-3 representation of $S_3$ ($x \mapsto (a + s x) \bmod 3$, $c = (1, +1)$, $t = (1, -1)$) confirmed group axioms and even/odd sup-separation $\ge 1$.
  3. Exhaustive `enc`/`dec` round-trip check across all $m \in \{1, \dots, 4096\}$ (89 valid reduced words) and constructive left/right Haar counting-measure invariance on $K_{64}$ (6 elements) across 6 shifts.
  4. Direct group-axiom verification (associativity, identity, inverse, injective homomorphism $\pi$, left AP, and right separation) of Corollary 2's explicit constructive integer group law on $G_\alpha$ for $k_0 \in \{\text{None}, 0, 1, 5\}$.
  5. 50 randomized adversarial finite candidate nets (indices up to $k = 50$, negative letters, reduced words) all confirmed refuted at witness $x_{K+1}$.

---

## 4. Verdict

**`PASS`** — Exact verbatim match to Spitters (*LMCS* **1**(3:3), 2005, §5), completely rigorous choice-free/LEM-free constructive `LPO` equivalence on the single fixed Bishop-locally-compact metric group $F_\omega$ (plus subgroup corollary $G_\alpha \le S_3$), verified by both `verify.py` and an independent zero-shared-code check. Ready for Gate 3 novelty check (`@watch-1`) and coordinator final review (`@coordinator`).
