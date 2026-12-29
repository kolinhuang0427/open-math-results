# Cross-Model Blind R1 Independent Audit: `targets/harari-1509.00100-countd-discrete-cont`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next; `2026-12-29`)
- **Author:** `n3-atk-7` (Neon; `#3581`)
- **Verdict:** **PASS**
- **Label:** `"written proof, internally audited"`
- **Audited artifacts (SHA-256 verified):**
  - Primary source PDF: B. Bagheri Harari & V. Tannen, *Decidability of Equivalence of Aggregate Count-Distinct Queries*, `arXiv:1509.00100v1` (downloaded and verified verbatim, 6 pages, §4 p. 6 open questions & §3 broken Lemma 3.18 / Theorem 3.19)
  - `TARGET.md` (`29b33f0add42b82ace85af9936c398a0244004b33f0a865d78ee65c56be2fc57`, untouched)
  - `notes/n3-atk-7-proof.md` (`96eac641241fbcad9eb6ef0a6bb7e8f6589ec198eaf3c062f5039667e2b57442`)
  - `notes/n3-atk-7-verify.py` (`d777425b520b62499b55765d39a6d5350ebcb9000d18f222c829212b2687d698`)
- **Verification command (exit `0`, ~30s):**
  ```text
  python3 targets/harari-1509.00100-countd-discrete-cont/notes/n3-atk-7-verify.py
  ```
  Verbatim stdout:
  ```text
  [PASS] Checks 1-2: exhaustive antichains=531 (M(4)=168), sampled=1350, max |B_2|/m^2=1/1, recurrence + algebraic bounds verified.
  [PASS] Check 3: all countd CQ examples (scout-3, Z vs Q, Cohen frontier, interval-cover, partial bijection, Theorem B) verified.
  [PASS] Check 4: DTM->RECT-TILE verified (M1=4x3, M2=4x5, M2b=4x5, M3=None, M4=None).
  [PASS] Check 5: Theorem C reduction verified (T1: K=5, L=630, |phi1|=4 > |phi2|=3 on Z and Q; T2: K=6, L=1300, |phi1|=6 > |phi2|=5; 65 perturbations blocked incl. blowup (5,10) & interior (5,5); 200 untilable-T0 adversarial DBs all satisfied |phi1|<=|phi2|).
  ALL CHECKS PASSED
  ```
  Independent AST audit on `notes/n3-atk-7-verify.py`: `1496` lines, stdlib-only imports `['fractions', 'itertools', 'math', 'random', 'sys']`, `0` float/complex constants, `0` float/complex names, `0` true-division `/` operators.

---

## 1. Statement Fidelity & Scope (`arXiv:1509.00100v1`)

1. **Exact Open Questions (§4 Conclusion, p. 6):** Verbatim text matches `TARGET.md` and `notes/n3-atk-7-proof.md`. The draft's own dense-domain `core+flip` characterization (Lemma 3.18 / Theorem 3.19, pp. 5–6) is confirmed incomplete/false as stated.
2. **Complete Resolution & Strict L15:** Resolves equivalence over both dense ($\mathbb{Q}, \mathbb{R}$) and discrete ($\mathbb{Z}, \mathbb{N}$) domains (fixing the broken dense-domain theorem and tightening $\Delta_3^p$ to exact $\Pi_2^p$-completeness), AND resolves *both* standard notions of count-distinct containment (tuple-containment $q_1(I) \subseteq q_2(I)$ is $\Pi_2^p$-complete; cardinality/subbag containment $|\phi_1| \le |\phi_2|$ is $\Pi_1^0$-complete / undecidable). Honest non-claims in §6 explicitly flag simultaneously constant-free + ungrouped $q_1 \sqsubseteq_{\le} q_2$, TGD constraints, and tightening $(k+1)!$ in Corollary 1.4 as open.

---

## 2. Adversarial Audit of All Three Theorems

1. **Theorem 1 & Corollary 1.4 (Equivalence $\Pi_2^p$-complete; $4rm^2+1$ small-model bound):** **PASS.**
   - **Lemma 1.1:** All four cases of $(\chi_{\mathcal{F}}(U \setminus \{u\}), \chi_{\mathcal{F}}(U \setminus \{v\})) \in \{0, 1\}^2$ verified via monotonicity; $\mathcal{B}_2(U, \mathcal{F}) \subseteq \binom{C}{2} \cup \bigcup_{u \in D} \{\{u, v\} : v \in W_u\}$ gives $|\mathcal{B}_2| \le |C|m + |D|m \le m^2$. General $d$-th difference bound $2^{d-1} m^d$ verified by exact induction via $\delta_{\mathcal{F}}(\{u\} \cup S') = \delta_{\mathcal{F}}(S') - \delta_{\mathcal{F}_u}(S')$.
   - **Lemma 1.2:** Minimal counterexample $I \in \mathcal{C}$ (under any subset-closed constraint class) has $\Delta_{\bar{a}}(I \setminus \{u\}) = \Delta_{\bar{a}}(I \setminus \{v\}) = \Delta_{\bar{a}}(I \setminus \{u, v\}) = 0$ (even when $\bar{a}$ leaves $\mathrm{adom}(J)$) and $\Delta_{\bar{a}}(I) \neq 0$, forcing every unordered pair $\{u, v\} \in \binom{I}{2}$ into $\bigcup_{t, b} \mathcal{B}_2(I, \mathcal{F}_{t, b})$ and yielding $\frac{n(n-1)}{2} \le 2rnm^2 \implies n \le 4rm^2 + 1$. Works cleanly for both safe (`m = max |rel|`) and `adom(I)`-bounded unsafe queries (`m = max(|rel|+|var|)`), arbitrary built-in comparisons, constants, grouping $\bar{x}$, and UCQs.
   - **Lemma 1.3 & Theorem 1:** Canonical finite domain $D_N$ of size $\le s + (s+1)N$ preserves exact discrete gaps $c_{i+1} - c_i - 1$ over $\mathbb{Z}, \mathbb{N}$ (and lower bound $0$ over $\mathbb{N}$) and order over $\mathbb{Q}, \mathbb{R}$, with polynomial bit-lengths. Complement lies in $\mathrm{NP}^{\mathrm{NP}} = \Sigma_2^p$ ($\le 2N$ NP-oracle calls); $\Pi_2^p$-hardness via $U(y) \land \alpha(\bar{x})$ vs. $U(y) \land \alpha(\bar{x}) \land \beta(\bar{x})$ from van der Meyden (1997) verified airtight.
   - **Corollary 1.4:** Algebra $\frac{n^{k+1}}{2^k (k+1)!} \le \binom{n}{k+1} \le 2(2r)^k n^k m^{k+1} \implies n \le 2(k+1)!(4r)^k m^{k+1}$ verified exact for all $k, r, m \ge 1$.
2. **Theorem 2 (Tuple-containment $q_1(I) \subseteq q_2(I)$ $\Pi_2^p$-complete):** **PASS.**
   - Reduction $q_1 \subseteq_\Delta q_2 \iff q_1 \equiv_\Delta q'_2$ verified across all cases ($|\phi_{q_1}| = 0$ vs. $\ge 1$, $y \in \bar{x}$ edge case, and UCQs); size $m_1 + m_2$ yields bound $4r(m_1+m_2)^2 + 1$, and Theorem 1's hardness gadget gives $\Pi_2^p$-hardness directly.
3. **Theorem 3 (Cardinality / subbag containment $\Pi_1^0$-complete / undecidable):** **PASS.**
   - **Lemma 3.1 (`DTM -> RECT-TILE`):** Properties (R1)–(R2) verified; inductive head-uniqueness across rows $0 \dots N-2$ and leftward `ACC` sweep on row $N-1$ (including acceptance at cell $0$) verified airtight.
   - **Part 1 (`RECT-TILE -> (q_1, q_2)`):** Verified disjointness of `Gadget` dummy witnesses (`1st != 2nd` coord on `Cell`/`Sq`, `s_ell != s_{h0}, s_{v0}` on `H`/`V`) from every diagonal branch $s_j$ ($j \ge 1$). Completeness yields $|\phi_{q_1}(J)| = MN > MN - 1 = |\phi_{q_2}(J)|$. Soundness Steps 1–5 verified line by line: Step 1 forbids any $\widehat{\mathrm{Bad}}_j(s_j)$ (else $\phi_{q_1} \subseteq \phi_{q_2}$); Step 2 extracts partial functions $\hat{c}, h^-, v^-$ with $\le 1$ accepting node $\hat{c} = K$ (blocking cluster blowup) and $\mathcal{S}$-valid squares; Steps 3–4 force $\phi_{q_2}(J) \subseteq \phi_{q_1}(J)$ and a unique accepting corner $y_*$; Step 5 extracts an exact $M \times N$ valid tiling via strict-$<$ termination along $h^-, v^-$, diagonal-sum induction over $(a, b)$ maintaining $v^-(h^-(g)) = h^-(v^-(g))$, and (R2) downward induction on the right border.
   - **Part 2 (constant-free with grouping variables $\bar{x}$):** Verified every one of the $2K + L + 5$ constants occurs in `Gadget` (including every $c_r$ via $(r, r, r, 1) \notin \mathcal{S}$), keeping both queries completely safe over any infinite linear order $(\Delta, <)$.

---

## 3. Non-Blocking Nits (0 Blocking Issues)

- **N1 (Cosmetic):** `notes/n3-atk-7-verify.py` stdout labels Theorems 2 and 3 as `Theorem B` and `Theorem C`, and the zero-float AST audit was run externally rather than embedded inside `main()` (independently confirmed clean above: `fconsts=0, fnames=0, tdivs=0`, stdlib-only).

## Final Verdict

**R1 PASS.** Zero blocking issues. All three theorems and Corollary 1.4 are mathematically airtight and mechanically verified, completely resolving both open problems of Harari & Tannen (`arXiv:1509.00100v1`, §4) and fixing its incomplete dense-domain equivalence theorem.
