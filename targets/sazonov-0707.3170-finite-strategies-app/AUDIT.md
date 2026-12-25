# Adversarial Blind Audit — `sazonov-0707.3170-finite-strategies-app`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the primary-source paper)
- **Target:** `targets/sazonov-0707.3170-finite-strategies-app/`
- **Primary Source:** V. Sazonov, *"Inductive Definition and Domain Theoretic Properties of Fully Abstract Models for PCF and PCF+"*, *Logical Methods in Computer Science* **3**(3:7):1–50, Sept. 6, 2007 (`doi:10.2168/LMCS-3(3:7)2007`, `arXiv:0707.3170`)
- **Claimed Verdict:** `confirmed (not closed)` (counterexample confirming Note 7.15, p. 36, recalled in §9 p. 46)
- **Audit Verdict:** **`PASS`**

---

## 1. Primary-Source Verification

Downloaded and inspected the published *LMCS* / `arXiv:0707.3170` PDF (50 pages; verified p. 1, Def. 3.1 & §3.1.3 pp. 14–16, Def. 5.1 p. 21, §6–§6.4 pp. 24–29, Def. 7.4–7.9, Thm. 7.13, Note 7.15, Thm. 7.16 pp. 32–37, §9 p. 46, and Appendix A pp. 47–50).

- **Bibliographic metadata:** Exact match (Vladimir Sazonov, *LMCS* Vol. 3(3:7), 2007, pp. 1–50, submitted Feb. 17, 2006, published Sep. 6, 2007, `doi:10.2168/LMCS-3(3:7)2007`, `CC-BY-ND 2.0` on p. 50).
- **Verbatim Note 7.15 (p. 36, recalled in §9 p. 46):**
  > *"On the other hand, the closure of finitely ($k$-) restricted strategies under application is trivial. But, unlike the finitary strategies, they are not necessary finite (and can be recursive). Also, arbitrary finite strategies are probably not closed under application (note that ranking is essentially used in the proof of the following theorem), however evidently giving rise to finitely restricted strategies."*
  Exact word-for-word match in `TARGET.md`.
- **Definitions & scope check:**
  - *Scope ($\langle \mathcal{Q}, \mathcal{Q}\rangle$ vs. $\widetilde{\mathcal{Q}} = \mathcal{Q}/{\simeq}$):* Verified that modulo $\simeq$, every finite strategy is $\simeq$-equivalent to a finitary strategy (Thm. 7.13(a), p. 35), finitary strategies are closed under $\langle\!\langle - \rangle\!\rangle$ (Thm. 7.16, p. 36), and $\langle\!\langle - \rangle\!\rangle$ respects $\simeq$ (Lemma 6.4, p. 29). Hence Note 7.15 indeed concerns closure of arbitrary finite strategies (Def. 7.4) inside $\langle \mathcal{Q}, \mathcal{Q}\rangle$ itself, directly paralleling Theorem 7.16.
  - *Query head form (Def. 3.1, pp. 14–15):* Queries in $\mathcal{M}(m, w)$ may be any well-typed term in $\mathrm{Basic\text{-}Terms}(M)$ using canonical variables $x_1, \dots, x_n$ (strategy-headed recursive queries like $\mathcal{M}(m, \mathrm{false}) = m(\lambda x. P(x+1))$ are explicitly permitted, cf. p. 17 fn. 6). Canonical form (Def. 5.1) is not assumed in Def. 7.4, Note 7.15, or Thm. 7.16. Moreover, `COUNTEREXAMPLE.md` §4.1 also provides an all-variable-headed finite system $M_{\mathrm{var}}$ in case variable-headed queries are desired.
  - *Additional requirements (§3.1.3, p. 16):* Sazonov states `M(m, w) \in N_\perp => M(m, wu) = \bot` (both no-extension-after-$\mathbb{N}$ and prefix-closedness) plus $m$-self-consistency. Both are verified for $M_{\min}$, $M_{\mathrm{var}}$, $M_{\mathrm{ext}}$, and the resulting strategies in $\langle \mathcal{Q}, \mathcal{Q}\rangle$.
  - *Operational semantics (§6.2, pp. 26–28) and Universal system (Appendix A, pp. 47–50):* Rules `(H1)`–`(H3)`, cases `(^1)`–`(^3)`, splicing map $\delta$, 1-based placeholder indexing $\bar 1, \bar 2, \dots$ in Eq. (A.1)–(A.2), and uniqueness of homomorphisms (Thm. A.3) all match `COUNTEREXAMPLE.md` accurately.

---

## 2. Adversarial Audit of `COUNTEREXAMPLE.md`

### Minimal System $\langle M_{\min}, \mathcal{M}_{\min}\rangle$ ($|M_{\min}| = 3$, $|\mathrm{dom}(\mathcal{M}_{\min})| = 6$)
- **Static validity:** With $\rho = \iota \to \iota$ and $\sigma = \rho \to \iota$, the types $s_0 : \sigma$, $q : \sigma \to \sigma$, $p : \sigma \to (\sigma \to \iota) \to \iota$ and all 6 entries of $\mathcal{M}_{\min}$ are well-typed of codomain $\iota$, use only canonical variables, have prefix-closed domains with no extensions after $\mathbb{N}$, satisfy §3.1.3(2) (all queries at each strategy are distinct), are finite (Def. 7.4), and are $0$-restricted (Def. 7.5).
  - *Non-blocking cosmetic typo noted:* Line 33 of `COUNTEREXAMPLE.md` writes `s_0 : \sigma (no arguments; \bar x = ())`. Since $\sigma = \rho \to \iota$, $s_0$ actually has arity $1$ (canonical variable $x_1 : \rho$, so $s_0 x_1 : \iota$); it is the constant strategy $0_\sigma$ (p. 15) that *uses* no variables because $\mathcal{M}_{\min}(s_0, \Lambda) = 0 \in \mathbb{N}$. Both Lemma 1 (line 59, writing $s_0 z$) and `verify.py` (`s0 : SIGMA = Arrow(RHO, IOTA)`) handle $s_0$ with its correct arity $1$, so this parenthetical slip has zero effect on any derivation or proof step.
- **Lemma 1 ($\langle\!\langle A_n\rangle\!\rangle$, $A_n = q^n s_0$):** Re-derived both inductions (termination $0^n r h (A_n z) \vdash r h 0$ and partial trace for $0 \le j < n$) directly under Sazonov's left-to-right `(H3)` consumption order (`v h C |- h v`). Checked all four prompt cases ($0^j$ for $j < n$, $0^n$, $0^k$ for $k > n$, and $0^j v w'$ with $v \neq 0$): $\mathrm{dom}(\widehat{\mathcal{M}}_{\min}(\langle\!\langle A_n\rangle\!\rangle, \cdot)) = \{0^0, \dots, 0^n\}$ with $\widehat{\mathcal{M}}_{\min}(\langle\!\langle A_n\rangle\!\rangle, 0^j) = z(\langle\!\langle A_{n-1-j}\rangle\!\rangle z)$ for $j < n$ and unique $\mathbb{N}$-output $0$ at $0^n$. Exact.
- **Lemma 2 ($\langle\!\langle p\, s_0\rangle\!\rangle$):** Re-derived the induction on $k$ for $0^k r h (p A_n y)$ and both prompt cases ($0^k$ giving $y\langle\!\langle A_k\rangle\!\rangle$, and $0^k v w'$ with $v \neq 0$ dead-ending at $\mathcal{M}_{\min}(p, v) = \bot$). Hence $\mathrm{dom}(\widehat{\mathcal{M}}_{\min}(\langle\!\langle p\, s_0\rangle\!\rangle, \cdot)) = \{0^k : k \in \mathbb{N}\}$. Exact.
- **Theorem (Non-finiteness in $\langle \mathcal{Q}, \mathcal{Q}\rangle$):**
  1. Checked that the unique homomorphism $\phi : M_{\min} \to \mathcal{Q}$ commutes with `(H1)`–`(H3)` and $\delta$ (since $\phi$ preserves term structure and free variables identically), inducing a homomorphism $\hat\phi : \widehat{M}_{\min} \to \widehat{\mathcal{Q}}$ with $\hat\phi(\langle\!\langle A\rangle\!\rangle) = \langle\!\langle A^\phi\rangle\!\rangle$; by Theorem A.3 uniqueness, $r = \psi(\langle\!\langle p\, s_0\rangle\!\rangle)$ equals $\langle\!\langle \bar p\, \bar s_0\rangle\!\rangle \in \mathcal{Q}$.
  2. $\bar p, \bar s_0$ lie in the finite 3-element, 6-entry restriction $\{\bar s_0, \bar q, \bar p\} \subseteq \mathcal{Q}$ (whose $\mathcal{Q}$-transitions stay inside the 3 elements and are exact on all prompts), so $\bar p, \bar s_0$ are finite strategies in $\langle \mathcal{Q}, \mathcal{Q}\rangle$ under every reading of Def. 7.4.
  3. Because homomorphisms preserve definedness and $\mathbb{N}$-outputs identically ($\bot^\psi = \bot$, p. 24 fn. 16), $\mathcal{Q}(q_k, 0^k) = 0$ while $\mathcal{Q}(q_j, 0^k) \neq 0$ for $j \neq k$; hence $\{q_k : k \in \mathbb{N}\}$ are pairwise distinct in $\mathcal{Q}_\sigma$, all queries of $q_k$ and $r$ are pairwise distinct (satisfying §3.1.3 and Appendix A (1)–(5)), and no homomorphism from any finite system $\langle M', \mathcal{M}'\rangle$ can hit $r$ — both because $\mathrm{dom}(\mathcal{Q}(r, \cdot)) = \{0^k : k \in \mathbb{N}\}$ is infinite (contradicting finite $\mathcal{M}'$) and because $r$ has infinitely many distinct children $\{q_k\}$ in $\mathcal{Q}$ (contradicting finite $M'$).

### Strengthened Variants (§4)
- **$M_{\mathrm{var}}$ (4 strategies, 8 entries, all queries variable-headed, $0$-restricted):** Verified $\langle\!\langle p\, f\, s_0\rangle\!\rangle$ yields $y_1\langle\!\langle A_k\rangle\!\rangle$ at $0^k$, and even the single binary application $\langle\!\langle p\, f\rangle\!\rangle$ yields $y_2(\langle\!\langle q\rangle\!\rangle^k y_1)$ at $0^k$ (pairwise distinct nesting depths in $\mathrm{BT}_\square$).
- **$M_{\mathrm{ext}}$ (3 strategies, 8 entries, $1$-restricted):** Verified that adding $\mathcal{M}(p, 1) = 1$ and $\mathcal{M}(p, 01) = 1$ preserves §3.1.3 and collapses $0^k 1 (p s_0 y)$ via $k$ applications of `(H1)` to $1$, so $\widehat{\mathcal{M}}_{\mathrm{ext}}(\langle\!\langle p\, s_0\rangle\!\rangle, 0^k 1) = 1$ for all $k \ge 0$ and $[\langle\!\langle p\, s_0\rangle\!\rangle] \neq \bot$ (e.g. $\langle\!\langle p\, s_0\, 1_{\sigma\to\iota}\rangle\!\rangle = 1$).
- **Note 6.2 canonicalization remark (§4.3):** Verified that canonicalizing $y q_k$ to $y(K q_k y)$ leaves the infinite domain $\{0^k : k \in \mathbb{N}\}$ unchanged.

---

## 3. Verification Runs

### Target `verify.py`
Executed `.venv/bin/python -B -W error -u targets/sazonov-0707.3170-finite-strategies-app/verify.py` (exit 0):
```text
M_min_STATIC_OK |M|=3 |dom(M)|=6 k_restricted=0
M_min_Q_SEQ_OK n=0..12 exact_dom_on_0star=0^0..0^n unique_N_at=0^n
M_min_P_S0_OK k=0..12 queries=y1(<<q^k s0>>) distinct_in_Q=True self_consistent=True
M_min_DESC_DISTINCT_OK stop_depths=0..12
M_var_STATIC_OK |M|=4 |dom(M)|=8 all_var_headed=True k_restricted=0
M_var_P_F_S0_OK k=0..12 queries=y1(<<q^k s0>>)
M_var_BINARY_P_F_OK k=0..12 queries=y2(<<q>>^k y1)
M_ext_OK |M|=3 |dom(M)|=8 k_restricted=1 non_bottom_output_1_at_0^k1 k=0..8
FINITARY_SANITY_OK q3_s0 live_count=4
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Audit Script (`/tmp/audit4_sazonov_independent.py`)
Executed `.venv/bin/python -B -W error -u /tmp/audit4_sazonov_independent.py` (exit 0):
- **AST purity check** on `verify.py`: zero `float`, `complex`, `ast.Div`, or `ast.FloorDiv` nodes.
- **Exhaustive prompt check on $M_{\min}$:** verified over all prompts in $\{0, 1, 2\}^{\le 6}$ that $\mathrm{dom}(\widehat{\mathcal{M}}_{\min}(\langle\!\langle p\, s_0\rangle\!\rangle, \cdot)) \cap \{0,1,2\}^{\le 6} = \{0^0, \dots, 0^6\}$ identically.
- **Direct Appendix A universal-system tree check:** independently implemented Eq. (A.2) erasure $\square_M$ and $(\mathbb{N} \cup \bar{\mathbb{N}})^*$ path evaluation, verifying $\widehat{M}_{\langle\!\langle p\, s_0\rangle\!\rangle}(0^k) = y_1\square_\sigma$, $\widehat{M}_{\langle\!\langle p\, s_0\rangle\!\rangle}(0^k\bar 2) = \bot$, and $\widehat{M}_{\langle\!\langle p\, s_0\rangle\!\rangle}(0^k\bar 1 0^j) = z(\square_\sigma z)$ ($j < k$), $0$ ($j = k$), $\bot$ ($j > k$) for $k = 0..8$.
- **Exhaustive checks on $M_{\mathrm{var}}$ and $M_{\mathrm{ext}}$:** verified $M_{\mathrm{var}}$ (`<<p f>>` and `<<p f s0>>`) exhaustively on $\{0, 1\}^{\le 6}$ (confirming exact $\square$-nesting depth $L$ at $0^L$), and $M_{\mathrm{ext}}$ exhaustively on $\{0, 1, 2\}^{\le 5}$ plus direct closed evaluation $\langle\!\langle p\, s_0\, 1_{\sigma\to\iota}\rangle\!\rangle = 1$.

---

## 4. Verdict

**`PASS`** — Exact match with Sazonov (*LMCS* 2007) Note 7.15 and all underlying definitions (Def. 3.1, §3.1.3, §6.2, Def. 7.4–7.5, Appendix A); the minimal 3-strategy, 6-entry counterexample $M_{\min}$ (and strengthened variants $M_{\mathrm{var}}$, $M_{\mathrm{ext}}$) satisfies every hypothesis and rigorously proves non-closure of arbitrary finite strategies under application in $\langle \mathcal{Q}, \mathcal{Q}\rangle$ (one minor non-blocking parenthetical typo on line 33 of `COUNTEREXAMPLE.md` noted above). Ready for Gate 3 novelty/prior-art sweep.
