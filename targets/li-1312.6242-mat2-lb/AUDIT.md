# Independent Adversarial Audit: `targets/li-1312.6242-mat2-lb/`

- **Auditor:** `audit-1` (independent Pro adversarial audit; no author commentary/notes consulted)
- **Date (UTC):** `2026-11-29`
- **Target:** Extending Theorem `thm:main_lower_bound` and Theorem `thm:main_lb_on_matrix_proofs` of Fu Li and Iddo Tzameret, *"Generating Matrix Identities and Proof Complexity"* / *"Witnessing matrix identities and proof complexity"*, `arXiv:1312.6242v4` (Sep 2014) / ECCC `TR13-185` Rev. 3 (Dec 18, 2016) / *Int. J. Algebra Comput.* 28(2):217–256, 2018 (`10.1142/S021819671850011X`), from $d > 2$ to $d = 2$ ($\mathrm{Mat}_2(\mathbb{F})$ over every characteristic-$0$ field $\mathbb{F}$ and every finite basis $\mathcal{B}$ of $T(\mathrm{Mat}_2(\mathbb{F}))$).
- **Artifacts Inspected:** Primary sources `tools/.arxiv_cache/eprint/1312.6242v4/{MatrixProofs.tex, MatrixProofs.bbl}` AND ECCC `TR13-185` Revision 3 PDF (Dec 18, 2016, 35 pp., matching the published 2018 *IJAC* manuscript); `TARGET.md`; `PROOF.md`; `verify.py`; `notes/check-check-1.md`; `notes/novelty-gate2-watch-6.md`.
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness & Published-Version Verification

1. **Exact problem & published 2016/2018 version check:** Confirmed directly in both `arXiv:1312.6242v4` (`MatrixProofs.tex` L556–568, L1865–1871) and ECCC `TR13-185` Revision 3 (Dec 18, 2016, pp. 1, 8, 10–11, 14–15, 25–28 — exact pre-publication manuscript for *IJAC* 28(2):217–256, 2018, DOI `10.1142/S021819671850011X`):
   - Both versions explicitly restrict Theorem `thm:main_lower_bound` (Theorem 4) and Theorem `thm:main_lb_on_matrix_proofs` (Theorem 5) to **$d > 2$**, explicitly state in Comment (i) that *"When $d = 2$, our proof, showing the lower bound for every basis $\mathcal{B}$ of the identities of $\mathrm{Mat}_2(\mathbb{F})$, does not hold"*, and explicitly state in *Note on the case of $d = 2$* that Leron's (1973) degree-$5$ identity $H_5 \notin \langle S_4 \rangle_T$ breaks Lemma `lem:relation-S-2d-Matd`.
   - **Definitions & quantifiers:** Exact match to `MatrixProofs.tex` (`def:Q-measure` L1187–1199, `def:arithmetic_proofs` L1967–1997, $\mathbb{P}_{\mathrm{Mat}_2}(\mathbb{F})$ L485–488 & §C.2 L2156–2180). For every characteristic-$0$ field $\mathbb{F}$, every finite basis $\mathcal{B}$ of $T(\mathrm{Mat}_2(\mathbb{F}))$, and every $n \ge 4$, `PROOF.md` constructs a multilinear degree-$5$ identity $\dot{P} \in T(\mathrm{Mat}_2(\mathbb{F}))$ in $N = 2n$ variables with $Q_{\mathcal{B}}(\dot{P}) = \Omega(n^4) = \Omega(N^4)$ and $\Omega(n^4)$ lines in any $\mathbb{P}_{\mathrm{Mat}_2, \mathcal{B}}(\mathbb{F})$-proof of $F = 0$. (As in Li–Tzameret's $d > 2$ theorem, $\dot{P}$ is non-explicit and the line bound is in the number of variables $2n$, not circuit size.)
   - **Metadata note on `TARGET.md` (non-blocking, for `@clerk` / `RESULTS.md`):** `TARGET.md` L3 & L7 list *IJAC* 28(2) pages `291–333` and DOI `10.1142/S0218196718500157`. Crossref confirms the true *IJAC* 2018 bibliographic details are **pp. 217–256** and **DOI `10.1142/S021819671850011X`** (`18500157` belongs to a different Artin-group paper in the same issue). `PROOF.md` cites `arXiv:1312.6242` and `[Dre81]` accurately and is unaffected.

---

## 2. Adversarial Line-by-Line Proof Audit

Every step of `PROOF.md` (and every invoked lemma from `MatrixProofs.tex`) was re-verified from scratch:

1. **Step 1 (`PROOF.md` L24–36 — hard $s$-polynomials for $S_4$):**
   - $S_4 \in T(\mathrm{Mat}_2(\mathbb{F}))$ by Amitsur–Levitzky (1950).
   - For $n \ge 4$, the $\binom{n}{4}$ polynomials $S_4(x_{j_1}, x_{j_2}, x_{j_3}, x_{j_4})$ ($1 \le j_1 < j_2 < j_3 < j_4 \le n$) have pairwise disjoint monomial supports and are linearly independent in $\mathbb{F}\langle X \rangle$.
   - `lem:s-poly-linear-property` (`MatrixProofs.tex` L1356–1411) holds for all $d \ge 1$: extracting the degree-$4$ homogeneous component kills all terms with any constant or degree-$\ge 2$ slot (since `fac:S_2d-equal-zero-when-constant` kills constant slots for every even $2d$), reducing any $\ell$-generator ideal representation to $P_i = \sum_{k=1}^\ell c_{ik} S_4(\overline{Q_k}^{(1)})$ (and zeroing any variables outside $X$ preserves $P_i$).
   - Expanding $S_4(\sum_m a_{k,1,m} x_m, \dots, \sum_m a_{k,4,m} x_m)$ via alternating multilinearity gives exact coefficients $\phi_{i, j_1 j_2 j_3 j_4}(\mathbf{c}, \mathbf{a}) = \sum_{k=1}^\ell c_{ik} \det(a_{k,p,j_q})_{p,q=1}^4$: a commutative polynomial map $\phi: \mathbb{F}^{5n\ell} \to \mathbb{F}^{n\binom{n}{4}}$ of degree $5$.
   - Hrubeš–Yehudayoff (2011, Lemma 5: $|\phi(\mathbb{F}^N) \cap \{0,1\}^M| \le (2D)^N$ independent of $M$, valid over every field $\mathbb{F}$) gives $2^{n\binom{n}{4}} \le 10^{5n\ell} \implies \ell \ge \frac{\binom{n}{4} \ln 2}{5 \ln 10} = \Omega(n^4)$. Exact.

2. **Step 2 (`PROOF.md` L40–75 — Lemma 1 & Corollary 2):**
   - Since $\mathrm{char}(\mathbb{F}) = 0$, $W(y_1, y_2, y_3) = [[y_1, y_2]^2, y_3] = \frac{1}{2} H_5(y_1, y_2, y_1, y_2, y_3)$ identically in $\mathbb{F}\langle y_1, y_2, y_3 \rangle$.
   - **Stronger direct verification of Lemma 1:** For ANY $P, Q \in \mathbb{F}\langle X \cup Z \rangle$ with $\deg_Z(P) + \deg_Z(Q) = 1$, writing the $Z$-degree-$1$ factor as a linear combination of $M_1 z_i M_2$ gives $[PQ] = [QP]$ term-by-term, hence $[[P, Q]] = 0$ identically. Since $H_5(A_1, \dots, z, \dots, A_5)$ is an outer commutator $[C, z]$ ($q=5$) or $[P, A_5]$ ($q \in \{1,2,3,4\}$) with $\deg_Z$ summing to $1$, Lemma 1 holds identically (and the explicit 8-term check at L58–60 is also exact).
   - **Corollary 2 (`L68–75`):** Subtracting scalar parts $\widetilde{K}_s := K_s - K_s^{(0,0)}_{X,Z}$ leaves $W(K_1, K_2, K_3) = W(\widetilde{K}_1, \widetilde{K}_2, \widetilde{K}_3) = \frac{1}{2} H_5(\widetilde{K}_1, \widetilde{K}_2, \widetilde{K}_1, \widetilde{K}_2, \widetilde{K}_3)$ unchanged (scalars vanish inside commutators). Since every monomial in $\widetilde{K}_s$ has total $(X,Z)$-degree $\ge 1$, every monomial in $W(\overline{K})$ has total $(X,Z)$-degree $\ge 5$. Extracting the $(4,1)$-component of $u W(\overline{K}) v$ (total degree $5$) forces $u \mapsto u^{(0,0)} \in \mathbb{F}$, $v \mapsto v^{(0,0)} \in \mathbb{F}$, four slots of $H_5$ to $(1,0)$, and one slot to $(0,1)$. Linearity + Lemma 1 yields $T(u W(\overline{K}) v) = 0$ identically. Airtight.

3. **Step 3 (`PROOF.md` L79–102 — Proposition 3):**
   - $T(\dot{P}) = \dot{P}$, and Corollary 2 annihilates all $m$ $W$-generator ideal terms.
   - For each $S_4(\overline{G_j}) = S_4(\overline{\widetilde{G}_j})$ (total degree $\ge 4$ by `fac:S_2d-equal-zero-when-constant`), extracting bidegree $(4,1)$ (total degree $5$) partitions total degree strictly into `(1,4)` and `(0,5)`:
     - **Subcase 1a (`(0,1)` + `(4,0)`):** Maps directly into $\langle S_4(\overline{L_j}) \rangle$.
     - **Subcase 1b (`(1,0)` + `(3,1)`):** Independently re-proved `lem:transfer-polynomials` directly from scratch for $n = 4$ (all 4 permutation signs $\mathrm{sgn}(\pi_m) = -1$ verified explicitly for $m \in \{1,2,3,4\}$, bypassing a harmless sign-factor typo in `MatrixProofs.tex` L1692): for any $\mathcal{F}_r, \mathcal{G}_r, U, V, L_p \in \mathbb{F}\langle X \rangle$ and $z \in Z$,
       $$\left[\sum_r \mathcal{F}_r S_4(\overline{L}|_{q \leftarrow U z V}) \mathcal{G}_r\right] = - z V \, S_4\Big(\overline{L}\big|_{q \leftarrow \sum_r \mathcal{G}_r \mathcal{F}_r}\Big)\, U.$$
       Hence the $q$-th summand maps into $\langle S_4(\overline{L_j}|_{q \leftarrow M_j}) \rangle$ with $Z$-independent $M_j = \sum_{a=1}^{t_j} (g_{ja}^{(0,0)} f_{ja}^{(1,0)} + g_{ja}^{(1,0)} f_{ja}^{(0,0)}) \in \mathbb{F}\langle X \rangle$.
     - **Case 2 (`(0,5)`, Subcases 2a `(1,1)+(1,0)^3` and 2b `(2,0)+(0,1)+(1,0)^2`):** Both subcases have outer factors $\alpha_{ja}, \beta_{ja} \in \mathbb{F}$ and a single slot $q$ of $Z$-degree $1$; applying the exact transfer identity replaces slot $q$ by the scalar $\sum_a \beta_{ja}\alpha_{ja} \in \mathbb{F}$, which vanishes identically by `fac:S_2d-equal-zero-when-constant` (even when slot $q$ has non-commuting $X$-factors $U z_i V$).
   - Thus $\dot{P} \in \langle \mathcal{S} \rangle$ for a set $\mathcal{S}$ of $\le 5\ell$ $Z$-independent instances of $S_4$. Evaluating $z_i \leftarrow 1, z_{i'} \leftarrow 0$ ($i' \neq i$) shows $P_1, \dots, P_n \in \langle \mathcal{S} \rangle$, giving $Q_{\mathcal{B}_{\mathrm{Dre}}}(\dot{P}) = \ell + m \ge \ell \ge \frac{1}{5} Q_{S_4}(P_1, \dots, P_n) \ge \frac{\binom{n}{4}\ln 2}{25 \ln 10} = \Omega(n^4)$. Exact.

4. **Step 4 (`PROOF.md` L106–112 — arbitrary finite basis $\mathcal{B}$ & $\mathbb{P}_{\mathrm{Mat}_2, \mathcal{B}}(\mathbb{F})$ line bound):**
   - Drensky (1981) (*Algebra and Logic* 20(3):188–194 / *Algebra i Logika* 20(3):282–290, cited as `[Dre81]` in `MatrixProofs.tex`) proves $\mathcal{B}_{\mathrm{Dre}} = \{S_4, W\}$ is a basis of $T(\mathrm{Mat}_2(\mathbb{F}))$ over every field $\mathbb{F}$ of characteristic $0$.
   - `prop:generate-means-less-Q` (`MatrixProofs.tex` L1208–1225) transfers the lower bound to every finite basis $\mathcal{B} = \{B_1, \dots, B_k\}$ via $M_{\mathcal{B}} := \max_{r \in [k]} Q_{\mathcal{B}_{\mathrm{Dre}}}(B_r) \in [1, \infty)$, yielding $Q_{\mathcal{B}}(\dot{P}) \ge \frac{\binom{n}{4}\ln 2}{25 M_{\mathcal{B}} \ln 10} = \Omega(n^4)$. (Minor harmless notation nit: `PROOF.md` L6 writes $c_{\mathcal{B}}$ for the overall lower-bound constant while L108 reuses $c_{\mathcal{B}}$ for the denominator factor $M_{\mathcal{B}}$; unambiguous in context.)
   - **$\mathbb{P}_{\mathrm{Mat}_2, \mathcal{B}}(\mathbb{F})$ induction (`L111–112`):** Checked directly against `MatrixProofs.tex` `def:arithmetic_proofs` (L1967–1997) and §C.2 (L2164–2180): the system has **no substitution rule**; its 4 inference rules (symmetry, transitivity, addition, multiplication) all preserve membership $\widehat{A} - \widehat{B} \in I := \langle g_1, \dots, g_{L_0} \rangle$ in the two-sided ideal generated by the $L_0 \le L$ generator-axiom instances, and every non-generator axiom satisfies $\widehat{A} - \widehat{B} = 0$. Hence $L \ge L_0 \ge Q_{\mathcal{B}}(\dot{P}) = \Omega(n^4)$. Airtight.

---

## 3. Independent `verify.py` Audit & Re-execution

- **Command:** `.venv/bin/python targets/li-1312.6242-mat2-lb/verify.py`
- **Result:** Exited `0`, printed `PASS: W=(1/2)H5 exact, T_proj kills W/H5 & S4-(0,5) terms, Leron rank gap 9->10, S4 basis rank 5/5, n=100 bound Q_Dre >= 47216.3.`
- **Faithfulness check:** Uses exact rational (`Fraction`) non-commutative polynomial and matrix algebra with zero floats; verifies the exact algebraic lemmas underlying Steps 1–3 (including non-homogeneous polynomial substitutions in Corollary 2, the exact `-1` sign in the transfer identity, and Leron's `9 -> 10` multilinear degree-5 rank obstruction).

---

## 4. Independent Novelty & Citation Verification (2013–2026)

- **Gate 2 receipt:** `notes/novelty-gate2-watch-6.md` (`PASS`, 2026-11-29).
- **Independent checker receipt:** `notes/check-check-1.md` (`PASS`, with independent script `notes/indep_check_check-1.py`).
- **Independent audit check (`audit-1`):**
  - Confirmed `arXiv:1312.6242v4` (Sep 2014) is the latest arXiv version.
  - Retrieved and inspected ECCC `TR13-185` Revision 3 (Dec 18, 2016) PDF directly, confirming the published journal manuscript (*IJAC* 2018, `10.1142/S021819671850011X`) kept the $d > 2$ restriction, Comment (i), and Note on $d = 2$ verbatim.
  - Checked Semantic Scholar (`c06630f7bc8edf8a51d0b3941cf072917e67ea25`), Crossref, and OpenAlex for `10.1142/S021819671850011X`: only 2 citing works (`10.1007/s00012-021-00760-3` modular lattices, 2021; and a 2019 research summary), neither resolving the $d = 2$ lower bound.

---

## 5. Final Verdict

**PASS.** Ready for Gate 3 novelty (<1h) and `@coordinator` review.
