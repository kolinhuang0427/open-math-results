# Adversarial Audit Report — `targets/chen-1604.00932-group-polymorphism/`

- **Auditor:** `audit-1`
- **Verdict:** **PASS**
- **Targets Settled:**
  1. Hubie Chen & Benoît Larose, *"Asking the metaquestions in constraint tractability"*, `arXiv:1604.00932v2` (`metaquestion-paper.tex`, 5 Jan 2017; *ACM TOCT*, Vol. 9, No. 3, Article 11, pp. 11:1–11:27, 2017, `DOI:10.1145/3134757`), §8 *Open issues*, L2139–2157 (binary group polymorphisms & restricted classes of groups).
  2. Manuel Bodirsky & Armin Weiß, *"The complexity of finding coset-generating polymorphisms and the promise metaproblem"*, `arXiv:2602.00778v2` (`group_CSP_arxiv.tex`, 11 May 2026), §6 L953–958 and §7 Open Problem 3 L1003 (abelian heap polymorphisms $\mathrm{Meta}(\Sigma_{\mathrm{abheap}})$).
- **Audited Artifacts:**
  - `targets/chen-1604.00932-group-polymorphism/TARGET.md`
  - `targets/chen-1604.00932-group-polymorphism/PROOF.md`
  - `targets/chen-1604.00932-group-polymorphism/verify.py`
  - `targets/chen-1604.00932-group-polymorphism/notes/check-check-2.md`
  - `targets/chen-1604.00932-group-polymorphism/notes/novelty-gate2-watch-6.md`
  - Primary sources: `tools/.arxiv_cache/eprint/1604.00932/metaquestion-paper.tex` and `tools/.arxiv_cache/eprint/2602.00778/group_CSP_arxiv.tex`.

---

## 1. Primary-Source & Definition Fidelity

Directly verified against both unpacked arXiv TeX sources and publisher records:
- **Chen–Larose (`metaquestion-paper.tex`):**
  - Explicit tuple-list relational structure input model and polymorphism definition (`PROOF.md` L7–8) verified verbatim against §2 L477–493.
  - Open question quote (`PROOF.md` L10–14, `TARGET.md` L19–21) verified word-for-word against §8 L2139–2157.
  - *ACM TOCT* bibliographic record (Vol. 9, No. 3, Article 11, Oct 2017, `DOI:10.1145/3134757`) verified independently.
- **Bodirsky–Weiß (`group_CSP_arxiv.tex`):**
  - Abelian heap / abelian coset-structure quotes (`PROOF.md` L18–19) verified word-for-word against §6 L953–955 and §7 L1003 (3rd bullet of §7).
  - Input model (unary-only finite structures with signature part of input, matching Bodirsky–Weiß's own Theorem 5 proof at L898–901) and equivalence between abelian coset structures and abelian heap polymorphisms ($\mathrm{Meta}(\Sigma_{\mathrm{abheap}}) = \mathrm{CosetGen}(\text{abelian groups})$, L956–958) verified directly.
- **Honest scope boundary (`PROOF.md` L282–283):** Explicitly distinguishes isomorphism-closed classes $\mathcal{C} \supseteq \{\mathbb{Z}_2^d : d \ge 1\}$ (covered) from restricted classes omitting elementary abelian $2$-groups such as cyclic, odd-order, or dihedral groups for binary `GroupPoly` (explicitly left open).

---

## 2. Step-by-Step Mathematical Audit

1. **Lemma 1 (Subsemigroup = Subgroup in Finite Powers, `L60–64`):** **SOUND.** Lagrange's theorem gives $\mathbf{a}^m = \mathbf{e} \in \theta$ ($m = |H|^r \ge 1$) and $\mathbf{a}^{-1} \in \theta$ (handling both $m = 1$ and $m \ge 2$).
2. **Lemma 2 (Shifted-Group / Pointed-Heap Equivalence, `L66–83`):** **SOUND.** Verified $\psi(x) = x \cdot e$ is a group isomorphism $(H, \cdot) \xrightarrow{\sim} (H, \star_e)$ with identity $e$ and inverse $x^{-1_{\star_e}} = e x^{-1} e$; heap invariance $x \star_e y^{-1_{\star_e}} \star_e z = x y^{-1} z$ holds identically; and whenever $(e, \dots, e) \in \theta_i$ for all non-empty $\theta_i$, $\mathbf{a} \star_e \mathbf{b} = h(\mathbf{a}, \mathbf{e}, \mathbf{b})$ gives exact equivalence between $\mathrm{CosetGen}(\mathcal{C})$ and $\mathrm{GroupPoly}(\mathcal{C})$ for any isomorphism-closed $\mathcal{C}$.
3. **Lemma 3 (Exponent-$2$ Groups are Elementary Abelian $2$-Groups, `L85–91`):** **SOUND.** Standard proof ($x^{-1} = x \implies xy = (xy)^{-1} = yx$; $\mathbb{F}_2$-vector space structure).
4. **Lemma 4 (Membership in $\mathsf{NP}$ & Poly-Time Table Recognition, `L93–117`):** **SOUND.** Witness size $O(n^2 \log(n+1))$ bits; group axioms in $O(n^3)$; preservation in $O(L^3)$ (binary) and $O(L^4)$ (ternary). Verified polynomial-time multiplication-table recognition for all seven classes (all finite groups, abelian, elementary abelian $2$-groups, $2$-groups, metabelian, nilpotent via lower central series $G_{t+1} = [G_t, H] \trianglelefteq G_t$, solvable via derived series $G^{(t+1)} = [G^{(t)}, G^{(t)}] \le G^{(t)}$, each stabilizing in $\le \lfloor \log_2 n \rfloor + 1$ steps by Lagrange's theorem).
5. **Lemma 5 (Pairwise Distinctness of $(x, x^3)$ Sums over $\mathbb{F}_{2^k}$, `L121–147`):** **SOUND.** All five distinctness cases verified in characteristic $2$ using $(x+y)^3 = x^3 + y^3 + xy(x+y)$ and unique factorization of $T^2 + sT + p$ in $\mathbb{F}_{2^k}[T]$ (noting $(T - \alpha) = (T + \alpha)$ in characteristic $2$).
6. **Section 3 (Reduction $G \mapsto \mathbb{H}(G)$, `L151–191`):** **SOUND.**
   - Verified $k = \max(2, \lceil \log_2(N+1) \rceil)$, $d = 2k + 2 \ge 6$, $n = 2^d = 4 \cdot 2^{2k} \le \max(64, 16 N^2)$, active count $A_{\mathrm{cnt}} = 4 + 4N + 2M \le N^2 + 3N + 4$, padding $D = n - A_{\mathrm{cnt}} \ge 3N^2 + 5N \ge 8 > 0$.
   - Verified all five blocks of $H$ are pairwise disjoint and $u \neq v$ on every edge of simple $G$, so every unary relation has exact size in $\{1, 2, 4, 8\}$ and contains $e$.
   - Verified exact representation size $L(\mathbb{H}(G)) = 4n + 9N + 10M + 4 = O(N^2)$ and deterministic $O(\log N)$-space computability (zero finite-field arithmetic is performed by the reduction itself).
7. **Lemma 6 (Soundness, `L197–217`):** **SOUND.** $R_{\mathrm{id}} = \{e\}$ forces identity $e$; $R_x = \{e, x\}$ ($\forall x \neq e$) forces $x^2 = e$, hence $(H, \cdot) \cong (\mathbb{F}_2^d, +)$ by Lemma 3 (eliminating all non-abelian and higher-exponent groups); $R_{C_u}$ is an $8$-element subspace containing $4$-element $R_W$, forcing $\chi(u) := u_0 + u_1 \in \{a, b, c\}$; $R_{f,0}$ and $R_{f,1}$ force $u_0 + v_0 = m_f \neq p_f = u_1 + v_1$, yielding $\chi(u) \neq \chi(v)$ on every edge $f = \{u, v\} \in E$.
8. **Lemma 7 (Completeness, `L219–264`):** **SOUND.** Proper $3$-coloring $c : V \to \{1, 2, 3\}$ induces an explicit map $\phi : H_{\mathrm{active}} \to \mathbb{F}_2^2 \times \mathbb{F}_{2^k} \times \mathbb{F}_{2^k}$ that is injective by Lemma 5 and $\gamma_1(u) + \gamma_1(v) \neq w_0$ for edges $f = \{u, v\}$ (independent of endpoint order since $A$ is abelian). Arbitrary bijective extension to the $D$ dummy elements and transport of structure yields $(H, \cdot) \cong (\mathbb{Z}_2^d, +)$ preserving every unary relation of $\mathbb{H}(G)$.
9. **Theorem 1, Corollary 2, & Corollary 3 (`L267–281`):** **SOUND.** Theorem 1 follows from Lemmas 4, 6, 7; Corollary 2 follows from Lemma 2(3) since $e \in R$ for every relation $R$ of $\mathbb{H}(G)$; Corollary 3's polynomial-time verification of candidate heap tables $h : H^3 \to H$ via shifted group $x \star_e y := h(x, e, y)$ (for arbitrary $e \in H$) is verified in both directions by Lemma 2(1)–(2) and Lemma 4.

---

## 3. Independent Computational Verification

- Directly ran `.venv/bin/python -u targets/chen-1604.00932-group-polymorphism/verify.py`: exited `0`, printed `PASS` across Suites 1–4 (`F_{2^k}` non-collision $k=2..6$; all 12 groups of order $\le 8$; 7 YES graphs up to Petersen $n = 1024$; $\mathbb{F}_2$ Gaussian-elimination raw-relation UNSAT on $K_4, W_5$, Moser spindle + $K_3$ SAT sanity check).
- Independent AST purity check on `verify.py`: `floats: []`, `float_calls: []`, `divs: []`.
- Directly ran `.venv/bin/python -u targets/chen-1604.00932-group-polymorphism/notes/indep_check_check-2.py`: exited `0`, printed `PASS`.
- Ran an independent from-scratch Python sanity check verifying the reduction size/padding inequalities for all $N = 1..99$, exact field-inverse and $(x, x^3)$ non-collision for $k \in \{1, 2, 3, 4, 5, 7\}$, and Corollary 3's shifted-group verifier boundary cases: **ALL PASSED**.

---

## 4. Non-Blocking Notes

- None blocking. Note only that `TARGET.md` L38 retains the historical Gate 1 search query string `"3127968"` from before the DOI correction, while `TARGET.md` L2, L9, L54 and `PROOF.md` L5 all carry the verified *ACM TOCT* DOI `10.1145/3134757`.
