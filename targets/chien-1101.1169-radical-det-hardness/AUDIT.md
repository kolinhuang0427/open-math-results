# Blind Adversarial Audit: `chien-1101.1169-radical-det-hardness`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T04:45Z
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary sources: `tools/.arxiv_cache/eprint/1101.1169/smalldet.tex` (CHSS *STOC 2011*, §6 ll. 850–875 & Appendix B ll. 968–1031) and `/tmp/TR12-142.txt` (Bläser `ECCC TR12-142` / *ICALP 2013*, Abstract, §1 ll. 142–171, Thm. 5, Thm. 7 & §6)
  - Target & Proof: `targets/chien-1101.1169-radical-det-hardness/{TARGET.md,PROOF.md}`
  - Independent checker & Gate 2 artifacts: `notes/check-1-report.md`, `notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`), `notes/novelty-gate2.md`

---

## 1. Primary-Source Statement & Prior-Art Scoping Fidelity (`CHARTER.md` L15)

- **Verbatim match (`smalldet.tex` ll. 866–874 & 968–1031):** Exact match for the input-algebra radical problem.
- **Prior-art contrast (`TR12-142` / *ICALP 2013* & `TR14-105` / *CCC 2014*):** Verified directly against `/tmp/TR12-142.txt` ll. 151–171 & 936–943 that `TARGET.md` and `PROOF.md` accurately and transparently credit Bläser `TR12-142` Theorem 5 (linear/padded-$\Theta(n^\epsilon)$ `#P`/`Mod_p P`-hardness in $\mathrm{nil}(\mathrm{com}(A))$) and Theorem 7 ($n^{O(r)}$ over perfect fields for a larger complete ideal $J$), and clearly identify the genuinely new contributions: **Theorem 1** (closing Bläser `TR12-142` §6 over *arbitrary* fields without Wedderburn–Malcev or $J$, separated via $W_d(\mathbb{F})$ in Cor. 1.3(2)), **Theorem 2** (`#W[1]`, **`W[1]`/`NP` decision $\det_A(M') \neq 0$**, and $(n D)^{\Omega(k/\log k)}$ ETH bound), **Theorem 3** (elementary $M_2$-chain framework across 3 local families complementing Bläser Thm. 5), and **Theorem 4** (self-contained all-`$+1$`-sign `#k-CLIQUE`/`#PartHom` full-algebra identity). Fixed-dimension $\mathbb{Q}$-dichotomy, Godsil–Gutman estimators, and intermediate families lacking both chains are explicitly disclaimed.

---

## 2. Line-by-Line Adversarial Verification

- **Section 1 (Preliminaries & Prop. 1.2, `PROOF.md` ll. 16–38):** Unitization preserves $I(\tilde A) = I(A)$ and $\det_{\tilde A}(M) = \det_A(M)$; $k(A) < \infty \iff A/R(A)$ commutative; $k(A) \le d(A)$; exact $O(D^5)$ computation of $I(A)$ and $k(A)$ (Bareiss/Edmonds bit-polynomial over $\mathbb{Q}$). Exact.
- **Section 2 (Lemma 1.1, Theorem 1.2, Corollary 1.3, ll. 41–111):**
  - Lemma 1.1: Exact left-to-right telescoping $T_{j-1} - T_j = E(p, j) P(j+1, n)$ for *any* $\mathbb{F}$-linear section $\iota : C \to \tilde A$ with $\iota(1_C) = 1_{\tilde A}$; $k$-fold iteration kills the remainder since $I^k = 0$ (checked edge cases $k = 1$ and $j_r = n$). Exact.
  - Theorem 1.2: Verified permutation sign factorization $\mathrm{sgn}(\sigma_\tau) = \mathrm{sgn}(\sigma_{\mathrm{id}}) \mathrm{sgn}(\tau)$, tensor-power determinant over commutative unital $R_t = C^{\otimes(t+1)}$ (including empty $B_q$ and $t = n$), operation count $O(k n^{2k+2} (D+1)^{2k})$, and division-free Berkowitz bit-length $O(n \cdot \mathrm{poly}(D, b))$ over $\mathbb{Q}$. Completely airtight.
  - Corollary 1.3(1): Verified $I(A) R(A) = R(A) I(A) = 0 \implies k(A) \le 2$ over perfect fields (Wedderburn–Malcev) and verified associativity/centrality of $x^p - u, y^p - v$ in the imperfect char-$p$ counterexample $\mathbb{F}_p(u, v)\langle x, y, z\rangle/(x^p-u, y^p-v, [x,y]-z, [x,z], [y,z], z^d)$ ($k(A) = d$). Exact.
  - Corollary 1.3(2): Verified associativity of $W_d(\mathbb{F})$ in every characteristic for all $d \ge 2$ ($x, y$ commute in total degree $\ge 3$, so $x^d, y^d$ are central!), exact center $Z(W_d) = \mathrm{span}\{1, z\} \oplus \mathrm{span}\{x^a y^b : a + b \ge 2\}$, lower bound $\mathrm{nil}(J) \ge d$ for every Bläser complete ideal $J$ (coeff $1$ on $x^{d-1}$ in $u^{d-1}$), and $I(W_d) = \mathbb{F} \cdot z \implies k(W_d) = 2 \implies O(n^6 d^8)$ via Theorem 1.2. Completely airtight!
- **Section 3 (Lemma 2.2, Lemma 2.3, Theorem 2.4, ll. 114–174):** Verified all 4 concrete distinguished/annihilated radical chain families, exact 2-cycle decomposition and lex ordering bijection in Lemma 2.3 yielding $\lambda(\det_{\tilde A}(M)) = (-1)^m \#\mathrm{PartOcc}(\pi, \sigma, \{S_t\})$ and full-algebra identity for $M' = \mathrm{diag}(r_0, M, r_{2m+1})$, and ETH/`#W[1]`/`W[1]`/`NP` + 2-generator $n^{\Omega(\log n / (\log\log n)^2)}$ bounds via Berendsohn–Kozma–Marx (2021) and Bose–Buss–Lubiw (1998). Exact.
- **Section 4 (Lemma 3.2 & Theorem 3.3, ll. 177–214):** Verified subquotient lifting, exact $M_2$-chains, and commutator-ideal nilpotency indices for $L_{m+1}$ (checking $(\mathfrak{sl}_2)^2 = M_2$ in every characteristic, $k = \lfloor m/2 \rfloor + 1$), $\tilde U_{2m+2}$ ($k = m + 1$), and $Q_{m+1}$ ($\mathrm{char} \neq 2$, Pauli homomorphism before degree $m + 1$, $k = m + 1$). Exact.
- **Section 5 (Theorem 4.1, ll. 217–245):** Verified $k$ disjoint selector components, constant sign $\prod_t (-1)^{\delta_t} = (-1)^{2m} = +1$, and exact row-order telescoping to $\det_{A_{m, N}}(M) = \#\mathrm{PartHom}(H, G) \cdot E_{F_0, F_m}$ (zero in all other entries). Completely airtight!

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-1`, strictly independent of Gate 2 `@watch-2`/`@watch-3`), `TARGET.md` $\to$ `audited` (`@attack-2`), and Gate 5 verification (`@coordinator`).
