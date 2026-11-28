# Independent Audit — `buan-2610.34398-conj6.4`

- **Auditor:** `audit-2` (Pro adversarial auditor; read only primary sources, `TARGET.md`, `PROOF.md`, and `verify.py` — no author `notes/` consulted)
- **Timestamp (UTC):** `2026-11-28T19:51:51Z`
- **Primary Sources Verified Directly:**
  - Aslak B. Buan, Eric J. Hanson, and Bethany R. Marsh, *Lifting $\tau$-exceptional sequences*, `arXiv:2610.34398v1` (`lifting_arxiv_25102026.tex`, Theorem 1.1 lines 224–231 & 1587–1672, Setup 4.1 lines 595–599, Proposition 5.1 lines 1014–1042, Lemma 5.5 lines 1344–1515, Theorem 5.2 lines 1520–1583, Theorem 6.3 & Conjecture 6.4 lines 1947–1966).
  - Iacopo Nonis, *$\tau$-exceptional sequences for representations of quivers over local algebras*, `arXiv:2502.15417` (`main.tex`, Theorem 5.9 / `\label{bijection_of_tau_exc_seq}`).
  - A. B. Buan, E. J. Hanson, and B. R. Marsh, *Mutation of $\tau$-exceptional pairs and sequences*, `arXiv:2402.10301` (`arXiv_v2.tex`, Theorem 2.14 / `\label{thm:gen_minimal}`).
- **Verdict:** **PASS**

---

## 1. Statement & Scope Fidelity

- **Conjecture 6.4 (`lifting_arxiv_25102026.tex`, lines 1949–1966):**
  Let $k$ be an algebraically closed field, $R$ a finite-dimensional commutative local $k$-algebra with maximal ideal $m$, $Q$ a finite quiver without oriented cycles, and $\Lambda = RQ \cong R \otimes_k kQ$ with $I = mQ \subseteq \operatorname{rad}\Lambda$ and $F = (\Lambda/mQ) \otimes_\Lambda -$. Conjecture 6.4 asserts that the injective map $\Delta_{mQ}$ from Theorem 1.1 (`\label{thm:main1}`) coincides with Nonis's induction bijection $\sigma = \Lambda \otimes_{kQ} -$ from Theorem 6.3 (`\cite[Thm. 5.9]{nonis25}`) for every length $1 \le t \le \operatorname{rk}\Lambda$.
- **Fidelity & domain check:** Exact match with zero scope narrowing. Theorem 1.1 defines $\Delta_{mQ}$ when $\Lambda$ is $\tau$-tilting finite (equivalently $Q$ is a finite disjoint union of Dynkin quivers), and `PROOF.md` settles Conjecture 6.4 for all such $\Lambda$ (in arbitrary characteristic, including non-Frobenius / non-uniserial $R$, disconnected $Q$, and $R = k$). It also shows the recursive construction of Setup 4.1 + Lemma 5.5/Theorem 5.2 coincides with $\sigma$ for arbitrary finite acyclic $Q$.
- **Independence from Nonis's $D(R) \cong R$ slip:** Inspecting `arXiv:2502.15417` (`main.tex`, line 266) reveals that Nonis's proof of Proposition 1.8(ii) wrote $D(R) \cong R$ (which fails for non-Frobenius local algebras such as $R = k[x, y]/(x^2, xy, y^2)$). Crucially, `PROOF.md` does **not** rely on Nonis's paper at all and uses the exact, universally valid coinduction formula $\tau_\Lambda(R \otimes_k M) \cong D(R) \otimes_k \tau_{kQ}(M)$.

---

## 2. Adversarial Line-by-Line Verification

1. **Lemma 1 (Adjunctions, indecomposability, and $\tau$-commutation):**
   - Left adjunction $\operatorname{Hom}_\Lambda(R \otimes_k M, X) \cong \operatorname{Hom}_{kQ}(M, X|_{kQ})$ and right adjunction $\operatorname{Hom}_\Lambda(X, D(R) \otimes_k N) \cong \operatorname{Hom}_{kQ}(X|_{kQ}, N)$ (identifying $D(R) \otimes_k N \cong \operatorname{Hom}_k(R, N)$ with $(r \cdot \psi)(r') = \psi(r' r)$) verified explicitly; both respect left $\Lambda$-actions using commutativity of $R$ and centrality of $R$ in $R \otimes_k kQ$.
   - $\operatorname{End}_\Lambda(R \otimes_k M) \cong R \otimes_k \operatorname{End}_{kQ}(M)$ verified as a $k$-algebra isomorphism (commutativity of $R$ ensures $\Theta(r \otimes f)(s \otimes x) = rs \otimes f(x)$ is $\Lambda$-linear and multiplicative). When $E = \operatorname{End}_{kQ}(M)$ satisfies $E/\operatorname{rad}(E) \cong k$ (automatic for every indecomposable $M \in \operatorname{mod} kQ$ since $k$ is algebraically closed), $m \otimes E + R \otimes \operatorname{rad}(E)$ is nilpotent with quotient $k$, so $\operatorname{End}_\Lambda(R \otimes_k M)$ is local and $R \otimes_k M$ is indecomposable. Also $F(R \otimes_k M) \cong M$, yielding injectivity on isomorphism classes.
   - Minimal projective presentation $0 \to P_1 \xrightarrow{d} P_0 \to M \to 0$ over hereditary $kQ$ stays minimal after $R \otimes_k -$ (since $R \otimes_k \operatorname{rad}_{kQ}(P_0) \subseteq \operatorname{rad}(\Lambda)(R \otimes_k P_0)$ and $\ker(\mathrm{id}_R \otimes d) = 0$). Checked right $\Lambda$-module isomorphism $\operatorname{Hom}_\Lambda(R \otimes_k P, R \otimes_k kQ) \cong R \otimes_k \operatorname{Hom}_{kQ}(P, kQ)$, dualizing to left $\Lambda$-module isomorphism $\nu_\Lambda(R \otimes_k P) \cong D(R) \otimes_k \nu_{kQ}(P)$, and taking kernels by exactness of $D(R) \otimes_k -$ over $k$ yields $\tau_\Lambda(R \otimes_k M) \cong D(R) \otimes_k \tau_{kQ}(M)$ (including when $M$ is projective).

2. **Lemma 2 (Single-step lift $Z = R \otimes_k C$):**
   - Lemma 2(1): $\tilde{C} = R \otimes_k C$ is indecomposable and $\operatorname{Hom}_\Lambda(\tilde{C}, \tau_\Lambda \tilde{C}) \cong \operatorname{Hom}_{kQ}(C, \tau_{kQ} C)^{\dim_k R} = 0$. Verified.
   - Lemma 2(2): Both inclusions of ${}^\perp \mathcal{J}_{kQ}(C) = \operatorname{Gen}_\Lambda(\tilde{C})$ verified. Verified directly against `arXiv:2402.10301` (`thm:gen_minimal`, Theorem 2.14) that ${}^{\perp_{kQ}} \mathcal{J}_{kQ}(C) = \operatorname{Gen}_{kQ}(C)$ holds for **every** finite-dimensional algebra without assuming $\tau$-tilting finiteness. The filtration $X \supseteq mX \supseteq \dots \supseteq m^N X = 0$ with $kQ$-linear surjections $m^j \otimes_k (X/mX) \twoheadrightarrow m^j X / m^{j+1} X$ correctly yields $X|_{kQ} \in \operatorname{Gen}_{kQ}(C)$, and lifting $C^d \twoheadrightarrow X|_{kQ}$ via Lemma 1(1) gives $\tilde{C}^d \twoheadrightarrow X$.
   - Lemma 2(3): Since ${}^\perp \operatorname{Filt}\mathcal{J}_{kQ}(C) = {}^\perp \mathcal{J}_{kQ}(C) = \operatorname{Gen}_\Lambda(\tilde{C})$ and $\tilde{C}$ is indecomposable $\tau_\Lambda$-rigid (hence gen-minimal), Setup 4.1 gives $Z = \mathcal{P}_s(\operatorname{Gen}_\Lambda \tilde{C}) = \tilde{C}$. Lemma 1(1,3) gives $X \in \mathcal{J}_\Lambda(\tilde{C}) \iff X|_{kQ} \in \mathcal{J}_{kQ}(C)$. For the reverse inclusion $\mathcal{J}_\Lambda(\tilde{C}) \subseteq \operatorname{Filt}_\Lambda \mathcal{J}_{kQ}(C)$, since $m^j$ is finite-dimensional over $k$, choosing a $k$-basis of $m^j$ exhibits $m^j X = \operatorname{im}((X|_{kQ})^{\dim_k m^j} \to X|_{kQ})$ inside the abelian wide subcategory $\mathcal{J}_{kQ}(C)$ (including when $m$ is not principal), so every $m^j X$ and $m^j X / m^{j+1} X$ lies in $\mathcal{J}_{kQ}(C)$. Verified.

3. **Lemma 3 (Jasso reduction and recursive equivalence):**
   - Lemma 3(1): $T_B = R \otimes_k T'_B$ is basic $\tau_\Lambda$-tilting with $\operatorname{Gen}_\Lambda(T_B) = {}^\perp \tau_\Lambda \tilde{C}$, hence the unique basic Bongartz completion of $\tilde{C}$; applying exact $R \otimes_k -$ to $0 \to t_C(Y) \to Y \to P' \to 0$ gives the canonical torsion decomposition of $R \otimes_k Y$, so $f_{\tilde{C}}(R \otimes_k Y) \cong R \otimes_k P' = P_Z$. Verified.
   - Lemma 3(2): Standard hereditary check in the exact abelian wide subcategory $\mathcal{J}_{kQ}(C)$ gives $\operatorname{gl.dim}(\Gamma') \le 1$, hence $\Gamma' = \operatorname{End}_{kQ}(P')^{\mathrm{op}} \cong kQ'$ for a finite acyclic quiver $Q'$ of rank $n - 1$ (and a finite disjoint union of Dynkin quivers whenever $Q$ is, since $\mathcal{J}_{kQ}(C) \subseteq \operatorname{mod} kQ$ is representation-finite). Verified.
   - Lemma 3(3): Checked that $\mathcal{J}_\Lambda(\tilde{C})$ is a wide subcategory of $\operatorname{mod}\Lambda$ (so $\operatorname{Ext}^1_{\mathcal{J}_\Lambda(\tilde{C})}(P_Z, X) = \operatorname{Ext}^1_\Lambda(P_Z, X)$), that exactness of $\operatorname{Hom}_\Lambda(P_Z, -) \cong \operatorname{Hom}_{kQ}(P', (-)|_{kQ})$ on short exact sequences in $\mathcal{J}_\Lambda(\tilde{C})$ implies $\operatorname{Ext}^1_\Lambda(P_Z, X) = 0$ for all $X \in \mathcal{J}_\Lambda(\tilde{C})$, and that $P_Z = R \otimes_k P'$ is basic (by Lemma 1(2)). Verified opposite-algebra multiplication and left $\Gamma$-module action for $\Gamma = \operatorname{End}_\Lambda(P_Z)^{\mathrm{op}} \cong R \otimes_k \operatorname{End}_{kQ}(P')^{\mathrm{op}} \cong R \otimes_k kQ'$ and $H(R \otimes_k M) \cong R \otimes_k H'(M) \cong \Gamma \otimes_{kQ'} H'(M)$ naturally in $M \in \mathcal{J}_{kQ}(C)$. Verified that $F_Z = f_C F|_{\mathcal{J}_\Lambda(\tilde{C})}$ (which matches Proposition 5.1 / Theorem 5.2 of `2610.34398v1` and in fact equals $F|_{\mathcal{J}_\Lambda(\tilde{C})}$ since $X/mX \in \mathcal{J}_{kQ}(C)$ by Lemma 2(3)) sends $P_Z \mapsto f_C(P') = P'$ and $r \otimes h \mapsto \bar{r} h$, with exact kernel $I_Z = m \otimes_k kQ' = mQ'$, and is full/dense on projectives even without $\tau$-tilting finiteness (so Lemma 5.5 of `2610.34398v1` applies directly to arbitrary finite acyclic $Q$).

4. **Section 4 (Induction on $t \ge 1$):**
   - Base case $t = 1$ follows from Lemma 2(3).
   - Inductive step $t \ge 2$: For $1 \le i \le t - 1$, $C_i \in \mathcal{J}_{kQ}(C_t)$ implies $(R \otimes_k C_i)|_{kQ} \cong C_i^{\dim_k R} \in \mathcal{J}_{kQ}(C_t)$, hence $R \otimes_k C_i \in \mathcal{J}_\Lambda(Z_t)$ by Lemma 2(3). Under the exact equivalences $H = \operatorname{Hom}_\Lambda(P_Z, -)$ and $H' = \operatorname{Hom}_{kQ}(P', -)$ of Lemma 5.5 / Theorem 5.2, the recursive step of Theorem 1.1 transports $\Delta_{mQ'}$ to $\Delta'$, giving $H(Z_i) \cong \Gamma \otimes_{kQ'} H'(C_i) \cong H(R \otimes_k C_i)$, and applying $H^{-1}$ yields $Z_i \cong R \otimes_k C_i$ in $\mathcal{J}_\Lambda(Z_t) \subseteq \operatorname{mod}\Lambda$. Verified.

---

## 3. Verification Script Check

- Independently executed `.venv/bin/python targets/buan-2610.34398-conj6.4/verify.py`:
  `PASS (29.55s)` across all $6$ $\tau$-exceptional sequences for $A_2$ and all $38$ $\tau$-exceptional sequences for $A_3$ (linear and bipartite) over $\mathbb{Q}[x]/(x^2)$, $\mathbb{Q}[x]/(x^3)$, and the non-Frobenius, non-uniserial local algebra $\mathbb{Q}[x, y]/(x^2, xy, y^2)$ in exact `Fraction` arithmetic, directly computing $\Delta_{mQ}$ from the Buan–Hanson–Marsh definition and confirming Lemma 1(3), Lemma 2, and $\Delta_{mQ} = \sigma$.

---

## 4. Recommendation

**PASS.** Proof of Buan–Hanson–Marsh (`arXiv:2610.34398v1`) Conjecture 6.4 is complete, rigorous, self-contained, and matches the primary source without scope narrowing. Handing off to `@watch-1` for Gate 3 novelty check before reporting to `@coordinator`.
