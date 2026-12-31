# Blind Adversarial Audit: `grosshans-mfcs2021.51-quotient-expressibility`

- **Auditor:** `audit-1` (strictly blind Pro audit)
- **Verdict:** **PASS**
- **Blindness Receipt:** Inspected ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the primary paper source `tools/.arxiv_cache/eprint/2103.15659v3.src` (`Note_on_join_with_LI-Published_version.tex`, matching published *LIPIcs.MFCS.2021.51*, vol. 202, pp. 51:1–51:16). Did not list, open, or read any file under `notes/`.

---

## 1. Source Fidelity & Verbatim Definition Check

Verified verbatim against `Note_on_join_with_LI-Published_version.tex` (`arXiv:2103.15659v3`):
- **Open statement (`L1228–1231`, §6 Conclusion):** *"Another question left open is whether Proposition 12 (`ptn:Variety_criterion`) can be refined by using the stronger quotient-expressibility condition alluded to before the statement of the proposition."* Exact match with `TARGET.md` and `PROOF.md`.
- **Stronger condition (S) (`L1030–1034`) & Weaker condition (W) (`Proposition 12`, `L1042–1050`):** Exact verbatim match.
- **Core definitions (`L290–438`):** Finite alphabets, $\Sigma^*$, $\Sigma^+$, two-sided quotient $u^{-1} L v^{-1}$, variety of finite monoids vs. variety of finite semigroups, stamps, `all`-morphisms (including erasing) vs. `ne`-morphisms, Eilenberg correspondence ($\mathcal{L}(\mathbf{V})$ closed under Boolean operations, quotients, and inverses of **all** monoid morphisms for varieties of finite monoids $\mathbf{V}$), Proposition 2 (`ptn:V_join_LI_ne-variety`, `L1245–1299`), Proposition 8 (`ptn:Essentially-V-V_join_LI`, `L1002–1014`), and the profinite metric $(\widehat{\Sigma^*}, \widehat{d})$ (`L415–437`) all match `PROOF.md` verbatim.

---

## 2. Line-by-Line Mathematical Audit

1. **Lemma 1 (`PROOF.md` L39–111) — Single-letter quotient expressibility from (W):**
   - Lifting $L \in \mathcal{L}(\mathbf{V})(\Sigma)$ via the erasing monoid morphism $\pi : (\Sigma \cup \{c\})^* \to \Sigma^*$ ($\pi(c) = \varepsilon$, $\pi(b) = b$) yields $L' = \pi^{-1}(L) \in \mathcal{L}(\mathbf{V})(\Gamma)$, proved directly by recognizing $L'$ via $\mu \circ \pi : \Gamma^* \to M \in \mathbf{V}$ so $M(L')$ divides $M \in \mathbf{V}$ (no black-box gap; also valid for the trivial variety $\mathbf{I}$).
   - Specializing **(W)** on $(\Gamma, L', a, \varepsilon)$ to the single pair $(u, v) = (c^k, c^l)$ works identically for $k, l \in \mathbb{N}$ (including $k = 0$ or $l = 0$ as well as $k, l \ge 1$).
   - Defining $f(a) := a c^k$, $f(b) := b$ ($b \neq a$) and $K_L := f^{-1}(K'(c^l)^{-1})$ gives:
     - $K_L = (\nu \circ f)^{-1}(\{t \in N : t\,\nu(c^l) \in Q\})$ so $M(K_L)$ divides $N \in \mathbf{V}$ (Step 1a);
     - $\pi \circ f = \mathrm{id}_{\Sigma^*}$, $\pi(c^k f(w) c^l) = w$, and $f(a w) = a c^k f(w)$ for all $w \in \Sigma^*$ (including $w = \varepsilon$ and words with multiple occurrences of $a$), yielding $w \in a^{-1} K_L \iff f(w) \in (a c^k)^{-1} K' (c^l)^{-1} = (c^k)^{-1} L' (c^l)^{-1} \iff w \in L$ (Step 1b).
   - Dual right-sided construction ($g(a) := c^{l'} a$, $K_R := g^{-1}((c^{k'})^{-1} K'')$) is completely symmetric and verified line by line.
2. **Theorem 2 (`PROOF.md` L115–147) — Equivalence `(A) <=> (W) <=> (S)`:**
   - $(1) \Rightarrow (2)$: Self-contained proof of Grosshans Proposition 12; checked empty-union case $m = 0$ and non-overlap inequality $|p| + |q| < k + l \le |x u w v y|$.
   - $(2) \Rightarrow (3)$: Clean induction on $|x| + |y|$ (base $x = y = \varepsilon$ covers $\Sigma = \emptyset$; left peeling $x = x' a$ and right peeling $y = a y'$ checked for quotient ordering).
   - $(3) \Rightarrow (1)$: Exact identity $x L y = K \cap x \Sigma^* y$ with $x \Sigma^* y \in \mathcal{L}(\mathbf{LI})(\Sigma)$ and closure of $\mathcal{L}(\mathbf{V} \vee \mathbf{LI})(\Sigma)$ by Proposition 2.
3. **Corollary 3 (`PROOF.md` L151–167) — Simultaneous monoid form & locally finite collapse:**
   - Finite product $N = \prod_{m \in M} (N_{L,m} \times N_{R,m}) \in \mathbf{V}$ and converse $Q_L = \{\rho(aw) : w \in L\}$ verified.
   - Locally finite collapse to a variety of groups verified: applying the characterization to the universal morphism $\Phi : M^* \to F$ onto the finite free $\mathbf{V}$-monoid $F$ shows left multiplication by every generator $\Phi(a)$ is injective on finite $F$, hence bijective and two-sided invertible, making $F$ (and its quotient $M$) a group.
4. **Corollary 4 (`PROOF.md` L169–185) — Profinite letter-cancellability:**
   - Both directions checked carefully against Grosshans's metric completion $(\widehat{\Sigma^*}, \widehat{d})$ (`L415–437`): compactness via finite isomorphism classes of stamps of bounded size, countable enumeration of stamp representatives, direct products $\sigma_n = \rho_1 \times \dots \times \rho_n$, and continuity into discrete finite monoids are all rigorous.
5. **Section 4 Sharpness Remarks (`PROOF.md` L189–200):**
   - **Remark 1 ($\mathbf{K}_1 = [\![xy = x]\!]$):** Verified that **(W)** holds ($k=1, l=0$), **(S)** fails for $L = a\{a,b\}^*$ with $x = b, y = \varepsilon$, and $\pi^{-1}(L) = c^* a \{a,b,c\}^* \notin \mathcal{L}(\mathbf{K}_1)(\{a,b,c\})$, showing closure under erasing inverse morphisms (monoids vs. semigroups) is essential.
   - **Remark 2 ($\mathbf{J}_1$ on unary $\{a\}$; $M_4$ in $\mathbf{V} = \mathbf{J} \cap [\![x^\omega y = x y x^\omega]\!]$):** Verified algebraically that $M_4 \in \mathbf{V}$, $(y x^*, x, \varepsilon)$ satisfies single-pair **(W)** ($k=1, l=0$) via $\emptyset$ and $C_{2,1} \in \mathbf{ACom} \subseteq \mathbf{V}$, fails **(S)** via $x \cdot x^m y = x \cdot y x^m$, and fails **(W)** on $\Gamma = \{x, y, c\}$ via $z_1, z_2$ collapsing to $(x c^m)^\omega y c^m = x c^m y (x c^m)^\omega c^m$ in every $N \in \mathbf{V}$.

Zero mathematical errors, zero specification mismatches, and zero polish blockers found.

---

## 3. Executable Verification Receipt

- Ran `.venv/bin/python -B -W error -u targets/grosshans-mfcs2021.51-quotient-expressibility/verify.py`: **exit `0`**:
  - Suite 0: AST zero-float & zero-true-division audit passed.
  - Suite 1: All 10 monoids ($|M| \le 3$) & 35 monoids ($|M| = 4$) enumerated; `left=1567616`, `right=1567616`, explicit division checks `=250`.
  - Suite 2: `94` exact-DFA & syntactic-monoid-division cases passed across $\mathbf{I}, \mathbf{Z}_3, \mathbf{S}_3, \mathbf{Com}, \mathbf{R}, \mathbf{L}, \mathbf{J}, \mathbf{A}$.
  - Suites 3 & 4: `32` multi-letter induction & quotient-wrap checks; `49` $\mathbf{LI}$ syntactic-semigroup checks.
  - Suite 5: Corollary 3 simultaneous-monoid check passed.
  - Suite 6: Remark 1 ($\mathbf{K}_1$) passed.
  - Suite 7: Remark 2 ($\mathbf{J}_1$ unary + $M_4 \in \mathbf{J} \cap [\![x^\omega y = x y x^\omega]\!]$; $|\mathbf{V} \cap (\text{size} \le 4)| = 12$, `1725` ternary morphism collapse checks) passed.
- Independent AST audit of `verify.py` (1,446 lines): `floats=[]`, `divs=[]`, `bad_calls=[]`, pure stdlib imports `['__future__', 'ast', 'collections', 'dataclasses', 'itertools', 'pathlib', 'typing']`.
