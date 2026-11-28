# Independent Blind Audit — `targets/czerner-2611.14783-drat-mip/`

- **Auditor:** `audit-2` (independent blind Pro audit)
- **Target:** `arXiv:2611.14783v2` (Philipp Czerner, Adrian Krauss, Josia Pietsch, and Javier Esparza, *"A Multi-Prover Interactive Protocol for Certification of Resolution Refutations"*, `[v2]` Mon, 16 Nov 2026 `15:46:10 UTC`; sole arXiv subject `Logic in Computer Science (cs.LO)`), Section 7 (*Conclusion*, `main.tex` L1687–1703) and Appendix C (`sec:rup`, `main.tex` L2610–2728).
- **Verdict:** **PASS (Re-Audit 2)** — All 5 Pass-1 defects and all 3 Re-Audit 1 residual/regression defects (`#2627`, `#2672`) are cleanly resolved with zero regressions across `(G1)`–`(G6)`, exact $|W_{\mathrm{fn}}| = 27 = O(1)$ packed-slack oracle complexity, zero mod-$p$ cancellation/wraparound under $p > \max(8M^2 + 4T, 4n)$, constant individual degree $\le 5$, and AST-clean zero-float exact verification (`notes/check-check-2.py` exit `0`, `PASS`).
- **Charter Publication Label:** `written proof, internally audited`

## Blindness & File Fingerprints (Pass 1)

Audit was performed strictly blind to author `verify.py` and non-`check-check-2.*` scratch notes. Only the following files, primary TeX source (`tools/.arxiv_cache/eprint/2611.14783.src`, `main.tex`), live arXiv abstract metadata (`tools/arxiv_fetch.py abs 2611.14783 --no-cache`), and existence of Gate 2 receipts (`notes/novelty-gate2-watch-{1,5,6}.md`) were inspected:

| File | MD5 |
| --- | --- |
| `targets/czerner-2611.14783-drat-mip/TARGET.md` | `f6bbf51cb29363e99798352e8554af27` |
| `targets/czerner-2611.14783-drat-mip/PROOF.md` | `afd14c5ba82fce56955c9c536c233953` |
| `targets/czerner-2611.14783-drat-mip/notes/check-check-2.md` | `b9219341b5760d56b9d31d340c0bb116` |
| `targets/czerner-2611.14783-drat-mip/notes/check-check-2.py` | `7536b89d9797690a601ab1a17ed7d483` |

## 1. Primary Source, Metadata & Sound Core Components

- **Live arXiv metadata & verbatim quote:** Confirmed `arXiv:2611.14783v2` (`[v1]` 10 Nov 2026, `[v2]` 16 Nov 2026 `15:46:10 UTC`), authors Philipp Czerner, Adrian Krauss, Josia Pietsch, Javier Esparza, sole category `Logic in Computer Science (cs.LO)`, compiled Section 7 (`\section{Conclusion}`, `main.tex` L1687), and exact verbatim quote at `main.tex` L1699–1703. Gate 2 receipts `notes/novelty-gate2-watch-{1,5,6}.md` are all present on disk.
- **Verified sound core ideas:**
  - Timeline active-set monotonicity $\mathcal{F}_m \subseteq \varphi$ and $\mathcal{F}_{i+1} \subseteq \mathcal{F}_i \cup \{i\}$ (`PROOF.md` L24–32).
  - `(G2)` `GadgetClause` induction (`PROOF.md` L66–74): binary $p_u = 1 - q_u$ satisfies the identity iff either $p_u \equiv 1$ (tautology) or $p_u = \mathrm{Arith}\{C_u\}$ with unique `lit`.
  - `(G3)` `lit_flip` polarity check (`PROOF.md` L78–80) and `(G6)` polarity-flipped resolvent implication (`PROOF.md` L124–126) for both `isTaut = 1` and `isTaut = 0` (once `ratEnd < T_{res}` and `step, partner < M` are enforced).
  - `(G6)` `Deg_X` exception count ($\le 1$ pivot in L121 chains, $0$ exceptions in L123/L126 task ends).

## 2. Concrete Blocking Defects (Must Fix Before PASS)

### Defect 1 — Complete Soundness Break #1: Missing $[Z < T_{\mathrm{res}}]$ bound on $\widehat{\mathrm{rupEnd}}$ and $\widehat{\mathrm{ratEnd}}$ (`PROOF.md` L60–61, L123–126, L137–139)
- **Bug:** Every chain-validity and resolution-soundness identity in `(G6)` L113–121 is guarded by $[Z < T_{\mathrm{res}}]$, leaving $p^{\mathrm{chain}}(X, z)$ and $\mathrm{cstep\_int}(z)$ completely unconstrained for out-of-bounds $z \in [T_{\mathrm{res}}, 2^{|Z|})$. Yet neither `(G1)` L60–61 (`GadgetFunction` for $\widehat{\mathrm{rupEnd}}(Y, Z)$ and $\widehat{\mathrm{ratEnd}}(W, Z)$) nor `(G6)` L123–126 enforces $Z < T_{\mathrm{res}}$! Thus the soundness proof's claim at L139 (*"at $z = \mathrm{rupEnd}(i)$, $p^{\mathrm{chain}}_z(\alpha) = 1$"*) is **false**.
- **Verified counterexample (cheating prover accepted with probability $1$ on satisfiable $\varphi$):** Take satisfiable $\varphi = (x_0)$ ($n = 1, m = 1$). Prover sends $M = 2$ ($C_0 = (x_0), C_1 = \bot$, `isRAT = 0`), $R_{\mathrm{rat}} = 0$, $T_{\mathrm{res}} = 3$ ($|Z| = 2, 2^{|Z|} = 4 > 3$), puts trivial copies of $C_0$ at $z \in \{0, 1, 2\}$, and at out-of-bounds $z^* = 3 \ge T_{\mathrm{res}}$ sets $p^{\mathrm{chain}}(X, 3) \equiv 0$, $\mathrm{cstep\_int}(3) := 1$, and $\widehat{\mathrm{rupEnd}}(1, 3) := 1$. Every single identity `(G1)`–`(G6)` vanishes identically on the Boolean hypercube and the verifier accepts with probability $1$. The exact same attack applies to $\widehat{\mathrm{ratEnd}}(W, Z)$.
- **Required fix:** Explicitly enforce $[T_{\mathrm{res}} \le Z]$ vanishing on both $\widehat{\mathrm{rupEnd}}(Y, Z)$ and $\widehat{\mathrm{ratEnd}}(W, Z)$ (e.g., $\mathrm{Deg}_{Y, Z}([m \le Y < M](1 - \mathrm{isRAT}(Y))\widehat{\mathrm{rupEnd}}(Y, Z)[T_{\mathrm{res}} \le Z]) \equiv 0$ and $\mathrm{Deg}_{W, Z}([W < R_{\mathrm{rat}}](1 - \mathrm{isTaut}(W))\widehat{\mathrm{ratEnd}}(W, Z)[T_{\mathrm{res}} \le Z]) \equiv 0$, or restrict the `GadgetFunction` sums in L60–61 to $[Z < T_{\mathrm{res}}]$).

### Defect 2 — Complete Soundness Break #2: Missing $[Y < M]$ / $[Y' < M]$ bounds on `isRAT`, $\widehat{\mathrm{step}}$, and $\widehat{\mathrm{partner}}$ refute the Pigeonhole Bijection Lemma (`PROOF.md` L59, L78, L86, L91, L99–109)
- **Bug:** Neither `(G1)` L59 (`GadgetFunction` for $\widehat{\mathrm{step}}, \widehat{\mathrm{partner}}$), `(G3)` L78 (which checks `[Y < m] * isRAT(Y) == 0`, NOT `[M <= Y] * isRAT(Y) == 0`), nor `(G5)` L99–106 enforces $\mathrm{step}(t) < M$ or $\mathrm{partner}(t) < M$. Because `(G1)` L58/L63, `(G2)` L72, `(G3)` L77, and `(G4)` L91 are all guarded by $[Y < M]$, out-of-bounds indices $u \in [M, 2^{|Y|})$ have completely unconstrained $\hat{d}(u, \cdot), d_{\mathrm{int}}(u), s(u), p(X, u)$. Consequently, an out-of-bounds $u > M$ can achieve $c(u) > 0$ in `(G4)` L86 AND choose $s(u) = s(i)$ overlapping the interval $I_i$ of a real `RAT` step $i < M$, **refuting the Pigeonhole Bijection Lemma (L109)** and allowing a cheating prover to skip ALL active `RAT` partner checks!
- **Verified counterexample (cheating prover accepted with probability $1$ on satisfiable $\varphi$):** Take satisfiable $\varphi = (\neg x_0)$ ($n = 1, m = 1$). Prover sends $M = 8$ ($|Y| = 4, 2^{|Y|} = 16$), $C_0 = (\neg x_0)$ ($d(0) = 8$), $C_1 = \dots = C_5 = (\neg x_0)$ (valid `RUP` copies deleted at $d = 6$), illegal `RAT` step $C_6 = (x_0)$ on pivot $x_0$ ($\mathcal{A}_6 = \{0\}, c(6) = 1, s(6) = 0, s(8) = R_{\mathrm{rat}} = 1$), and $C_7 = \bot$ (valid `RUP` from $C_0, C_6$). At out-of-bounds indices $8, 9 \ge M$, the prover sets $\hat{d}(8, 10) = 1, d_{\mathrm{int}}(8) = 10, \mathrm{lit}(8, \overline{x_0}) = 1, \widehat{\mathrm{piv}}(9, \overline{x_0}) = 1, \mathrm{lit}(9, x_0) = 1, p(X, 9) \equiv 1$ (yielding $c(9) = 1$ in L86), sets unconstrained $s(9) := 0$, and at task $t = 0$ sets $\mathrm{step}(0) = 9, \mathrm{partner}(0) = 8, \mathrm{isTaut}(0) = 1$. Every identity `(G1)`–`(G6)` vanishes identically, step $C_6$'s active partner $C_0$ is never checked, and the verifier accepts with probability $1$.
- **Required fix:** Enforce $\mathrm{Deg}_Y([M \le Y]\mathrm{isRAT}(Y)) \equiv 0$, $\mathrm{Deg}_{W, Y}([W < R_{\mathrm{rat}}]\widehat{\mathrm{step}}(W, Y)[M \le Y]) \equiv 0$, $\mathrm{Deg}_{W, Y'}([W < R_{\mathrm{rat}}]\widehat{\mathrm{partner}}(W, Y')[M \le Y']) \equiv 0$, and include $[Y < M]$ inside `(G4)` L86 so out-of-bounds $Y \ge M$ cannot contribute to $c(Y')$.

### Defect 3 — False Modular-Wraparound Bound (`2^{2|Y|} < p/2`) & `isRAT` Wraparound (`PROOF.md` L11, L34, L78, L103)
- **Bug 1 (`L103`):** `PROOF.md` L11 & L34 require only $p > 4 M^2 + 4 T$, while L103 claims `since 2^{2|Y|} < p/2` to enforce strict lexicographic order on $\mathrm{key}(W) = M \cdot \mathrm{step\_int}(W) + \mathrm{partner\_int}(W)$. Whenever $M = 2^k$, $|Y| = \lceil \log_2(M + 1) \rceil = k + 1$ gives $2^{2|Y|} = 4 M^2 > p / 2$ for every $p \in (4M^2 + 4T, 8M^2]$!
  - **Verified counterexample:** $M = 16, R_{\mathrm{rat}} = 2, T_{\mathrm{res}} = 2$ ($T = 20, 4M^2 + 4T = 1104$), prime $p = 1109 > 1104$: $|Y| = 5$, $2^{2|Y|} = 1024 > 554.5 = p / 2$, and strictly **decreasing** keys $\mathrm{key}(0) = 254 > \mathrm{key}(1) = 100$ satisfy $\mathrm{key}(1) - \mathrm{key}(0) - 1 \equiv 954 \pmod{1109}$ with valid $2|Y|$-bit slack $\gamma(0) = 954 \in [0, 1023]$.
- **Bug 2 (`L78`):** When $4n > p > 4M^2 + 4T$, $2^{|L|} \ge 2n$ can exceed $p$, allowing $\sum_\lambda \widehat{\mathrm{piv}}(i, \lambda) = p$ or $p + 1$ to wrap around mod $p$ and satisfy `GadgetBinary(isRAT)` with multiple pivots.
- **Required fix:** Strengthen the prime threshold in L11 & L34 to $p > \max(8 M^2 + 4 T,\; 4 n)$ (or $p > 2 \cdot 2^{2|Y|} + 4 T + 2^{|L|}$), so $2^{2|Y|} \le 4 M^2 < p/2$ and $2^{|L|} < 4 n < p$ hold unconditionally.

### Defect 4 — False Verifier Complexity ($O(|\varphi| + \log T)$) and Multilinearity-Test Soundness Mismatch (`PROOF.md` L12, L15, L49–56, L69, L72, L126, L147)
Under the exact `EACertify` protocol (`arXiv:2611.14783v2` §4, `alg:verifier` / `alg:unify-claims` / `fact:multilinearity-test` / `thm:main:formal`), the claimed **$O(|\varphi| + \log T)$ verifier time/communication** and **$\frac{\mathrm{poly}(|\varphi|, \log T)}{p}$ soundness error** fail in three concrete ways:
1. **$\Theta(n^2)$ `UnifyClaims` blowup on `(G2)` L72 and `(G6)` L126 (and $\Theta(n \log n)$ on `(G2)` L69):**
   - In `alg:verifier` (`main.tex` L1104) + `alg:unify-claims` (`main.tex` L1139–1150), `(G2)` L72 generates **$2n$ distinct claims** on node $q(X, Y)$ at $\hat{\sigma}[b/x_r]$ ($r \in [n], b \in \{0, 1\}$), differing in **all $n$ variables** $x_0, \dots, x_{n-1}$. The `while` loop runs $n$ iterations and queries the prover on all $2n$ claims per iteration, taking **$\Theta(n^2)$ verifier time and communication** — contradicting $O(|\varphi| + \log T)$ on sparse CNFs with $|\varphi| = \Theta(n)$! The exact same $\Theta(n^2)$ blowup occurs on $p(X, Y')$ in `(G6)` L126, and `(G2)` L69 incurs $\Theta(n \log n)$ on $\mathrm{lit}(Y, L)$ (note L69 can be replaced in $O(\log n)$ by variable renaming $\mathrm{Pev}_{l_0:=0, l_{1..|R|}:=R}\mathrm{lit} - \mathrm{pos} \equiv 0$). Note `thm:eacertify` (`main.tex` L1191–1199) does NOT state $O(|\phi|)$ verifier time (`ResCertify` achieved $O(|\varphi| + \log M)$ only because `UnifyClaims` ran on $O(1)$ claims per call, `main.tex` L961). *(Even skipping `UnifyClaims` at leaf $p$ to issue $2n$ direct oracle queries forces $\varepsilon = O(1/n)$ in `fact:multilinearity-test` (`main.tex` L1030), blowing up the multilinearity test to $\Theta(n(n + \log T))$ queries!)*
2. **$\Theta((\log T)^2)$ blowup from $10|Y| = \Theta(\log M)$ separate slack bit-vector oracles (`L49, L51, L56`):**
   - Declaring $10|Y| = \Theta(\log M)$ separate multilinear bit functions ($\delta, \eta, \beta_1, \beta_2, \gamma, \beta_1^{(k)}, \beta_2^{(k)}$) and applying `GadgetBinary` (size $\Theta(\log T)$ each) to every one yields EAC size and verifier time $\Theta(|Y| \cdot \log T) = \mathbf{\Theta((\log T)^2)}$ (and increases the oracle count $|W_{\mathrm{fn}}|$ to $\Theta(\log M)$ in the multilinearity test). *(Note $\beta_1, \beta_2, \beta_1^{(k)}, \beta_2^{(k)}$ can be eliminated outright using direct `[A < B]` comparators, and the remaining slack bits packed into a single $B$-indexed table or accounted for honestly!)*
3. **Multilinearity-test soundness mismatch (`L15` vs `2611.14783v2` `thm:main:formal` L1576–1586):**
   - `PROOF.md` L15 asserts combined soundness error $\frac{\mathrm{poly}(|\varphi|, \log T)}{p}$ against arbitrary non-multilinear cheating provers $(Q_1, Q_2)$ within $O(|\varphi| + \log T)$ verifier time. In `2611.14783v2`, `fact:multilinearity-test` only achieves soundness error $1/2$ in $O(|X_{\mathrm{tot}}|/\varepsilon)$ time (`thm:main:formal` carefully separates the multilinearity test [soundness $1/2$, amplifiable to $2^{-\kappa}$ in $\kappa\times$ time] from the zero test [soundness $\frac{d(|\phi|+1)|X_{\mathrm{tot}}|}{p}$]).
- **Required fix:** Either give an explicit protocol modification / gadget redesign achieving $O(|\varphi| + \log T)$ (with full proof of `UnifyClaims` and `fact:multilinearity-test` query counts), OR **honestly state and prove the exact verifier complexity** (e.g., $O(|\varphi| + n^2 + (\log T)^2)$ — or $O(|\varphi| + n^2 + \log T)$ after eliminating/packing bit-slacks — which is still $\mathrm{poly}(|\varphi|, \log T)$ and exponentially faster than $\Omega(T)$ `DRAT` verification whenever $T \gg n^2$), separating the multilinearity test (soundness $1/2$, amplifiable to $2^{-\kappa}$) from the zero test (soundness $\frac{\mathrm{poly}(|\varphi|, n, \log T)}{p}$) exactly as in `2611.14783v2` Theorem 1 (`thm:main:formal`).

### Defect 5 — Unjustified / Understated Prover Runtime on `(G4)` L86 & Index-`Deg` Ordering (`PROOF.md` L13, L86, L148)
- **Bug:** `PROOF.md` L13 & L148 claim prover runtime **$O(S_{\mathrm{exp}} + T \log M)$** by citing `lem:y-index:product:efficient` and `lem:efficient_v5z`. However:
  1. In `(G4)` L86, the outer `Deg_{Y'}` reduces a degree-3 product $[Y < Y'] \cdot [Y' < Z] \cdot \widehat{\mathrm{piv}}(Y', L)$ summed over coupled $(u, d(u), \lambda)$ ($\lambda \in C_u$), which does NOT match the structure of `lem:efficient_v5z` (`main.tex` L2450, a single `[Y <= Z]` inequality with no $\mathrm{lit} \cdot \mathrm{piv}$ coupling). Evaluating the $|Y| = O(\log M)$ levels of `Deg_{Y'}` via block sweep-line DP takes **$O(L_{\mathrm{tot}} \log M + M \log M) \subseteq O(S_{\mathrm{exp}} \log M)$**, exceeding $O(S_{\mathrm{exp}} + T \log M)$ when $L_{\mathrm{tot}} \gg T$.
  2. In `(G5)` L106 and `(G6)` L126, achieving linear $O(S_{\mathrm{exp}})$ (rather than $O(S_{\mathrm{exp}} \log R_{\mathrm{rat}})$) requires specifying the reduction order (`Deg_Y, Deg_{Y'}, Deg_L` before `Deg_W`).
  3. Minor notation clash in `(G4)` L86: `Z` is used for a $|Y|$-bit timestamp register (`\hat{d}(Y, Z)`, `2^{|Y|+|Z|+|L|}`), clashing with the $|Z|$-bit chain register `Z` defined at L34/L50; rename to `Y''` of width $|Y|$ (and remove redundant `Deg_X` on the already-multilinear-in-$X$ identities L72 and L119, or note them as degree-1).
- **Required fix:** Rename `Z` $\to$ `Y''` in `(G4)` L86, explicitly specify the block sweep-line prover strategy for `(G4)` L86 and reduction order for `(G5)`/`(G6)`, and honestly state prover runtime as $O(S_{\mathrm{exp}} \log M + T \log M) = \widetilde{O}(S_{\mathrm{exp}}) = \widetilde{O}(n \cdot T) \subseteq \mathrm{poly}(|\Phi|_{\mathrm{DRAT}})$.

## 3. Verifier Execution (`notes/check-check-2.py`)

- **Command:** `.venv/bin/python -u targets/czerner-2611.14783-drat-mip/notes/check-check-2.py`
- **AST check:** `AST_CHECK floats=[] divs=[] float_calls=[]`
- **Exit code:** `0` (`PASS`), with raw output:
```text
SOURCE_CHECK: {'conclusion_sec': 7, 'target_claims_sec8': False, 'proof_claims_sec8': False, 'actual_authors_present': True, 'target_has_krauss': True, 'proof_has_krauss': True, 'post_patch_guards': True}
POLY_CHECK: {'raw_pos_neg_nonzero': True, 'raw_piv_oob_nonzero': True, 'raw_ym_rat_nonzero': True, 'deg_W_L105': 5, 'deg_Z_L99': 4}
PASS
```
- **Sync note for `notes/check-check-2.py` after `PROOF.md` is patched:** Add explicit adversarial regression tests verifying that (i) out-of-bounds `rupEnd`/`ratEnd` ($\ge T_{\mathrm{res}}$), (ii) out-of-bounds `step`/`partner` ($\ge M$), and (iii) decreasing `key` wraparound are all rejected by the patched gadgets, and verify the updated verifier/prover bounds and prime threshold $p > \max(8M^2 + 4T, 4n)$.


---

## 4. Blind Delta Re-Audit 1 (FAIL — 3 Blocking Residual / Patch-Regression Defects)

### Blindness & Fresh File Fingerprints (Re-Audit 1)
Strictly blind to author `verify.py` and non-`check-check-2.*` scratch notes. Inspected only the four files below and primary TeX source `arXiv:2611.14783v2` (`main.tex` L990–1220, L1520–1620, L2430–2500):

| File | MD5 (Re-Audit 1) |
| --- | --- |
| `targets/czerner-2611.14783-drat-mip/TARGET.md` | `384b8e876fd3f74678109da24995d9c0` |
| `targets/czerner-2611.14783-drat-mip/PROOF.md` | `de9582ba1c4dc396b5a93983ae5c3b25` |
| `targets/czerner-2611.14783-drat-mip/notes/check-check-2.md` | `cf7a3785215e2c9c55ac76edbcee3223` |
| `targets/czerner-2611.14783-drat-mip/notes/check-check-2.py` | `74d773f295845395f873a51676bc60e9` |

### Status of Pass-1 Defects
- **Pass-1 Defect 2 (`isRAT`, `step`, `partner` $< M$ & $[Y < M]$ in `(G4)`):** **FIXED.** `PROOF.md` L81, L89, L100, and L108–115 cleanly enforce all upper bounds and restore the Pigeonhole Bijection Lemma.
- **Pass-1 Defect 3 (Modular wraparound threshold):** **FIXED.** $p > \max(8M^2 + 4T, 4n)$ (L11, L36) guarantees $2^{|L|} < 4n < p$, $2^{|Y|} \le 2M$, and $|\mathrm{key}(t+1) - \mathrm{key}(t) - 1 - \gamma(t)| \le M^2 + 2^{2|Y|} \le 5M^2 < 8M^2 < p$, preventing all wraparound in `(G3)` L81 and `(G5)` L104–106.
- **Pass-1 Defect 5 (`(G4)` prover runtime & notation):** **FIXED.** Renamed timestamp register to `Y''` (L87–89), removed redundant `Deg_X` on L75/L128, specified `Deg` reduction orders (L101, L107, L118, L139), and updated prover runtime to $O(S_{\mathrm{exp}} \log M + T \log M)$ via block sweep-line DP (independently verified sound at $O((L_{\mathrm{tot}} + M)\log M)$ across the $|Y|$ levels of `Deg_{Y'}`).
- **Pass-1 Defect 1 (`rupEnd`/`ratEnd` $< T_{\mathrm{res}}$):** **PARTIALLY FIXED.** Cleanly split for `ratEnd` (L137–138), but left broken in the displayed `rupEnd` equation at L133 (see Residual Defect B below).
- **Pass-1 Defect 4 (Verifier complexity & multilinearity test):** **PARTIALLY FIXED.** `UnifyClaims` $O(n^2)$ cost, `lit(Y, 0||R)` renaming (L72), and `thm:main:formal` multilinearity/zero-test soundness separation are fixed, but `fact:multilinearity-test` on the $4|Y| = \Theta(\log M)$ separate slack bit-tables still exceeds $O((\log T)^2)$ (see Residual Defect C below).

### Concrete Blocking Defects (Re-Audit 1 — Must Fix Before PASS)

#### Residual Defect A — Complete Probability-1 Soundness Break (Patch Regression) in `(G6)` L125 (`fromTL_k = 0`)
- **Bug:** Replacing the `beta` slack tables at `(G6)` L125 merged three non-independent checks into a single summed polynomial over $\mathbb{F}_p$:
  $$
  \mathrm{Deg}_{Z, A}\bigl([Z < T_{\mathrm{res}}](1-\mathrm{fromTL}_k(Z))\hat{a}_k(Z, A)(\mathrm{int}(A_{\mathrm{hi}, Z}) + [Z \le A_Z] + (\mathrm{cstep\_int}(Z) - \mathrm{cstep\_int}(A_Z))^2)\bigr) \equiv 0.
  $$
  Because `(G1)` L64 and `(G6)` L119–130 are all guarded by $[Z < T_{\mathrm{res}}]$, at any out-of-bounds index $z_{\mathrm{oob}} \in [T_{\mathrm{res}}, 2^{|Z|})$, both $\mathrm{cstep\_int}(z_{\mathrm{oob}}) \in \mathbb{F}_p$ and $p^{\mathrm{chain}}(X, z_{\mathrm{oob}}) \in \{0, 1\}$ are **completely unconstrained**. A cheating prover can therefore point $A_Z := z_{\mathrm{oob}} \ge T_{\mathrm{res}}$ with $p^{\mathrm{chain}}(X, z_{\mathrm{oob}}) \equiv 0$ and cancel $\mathrm{int}(A_{\mathrm{hi}, Z}) + [Z \le A_Z] = c + 1$ against $(\mathrm{cstep\_int}(z) - \mathrm{cstep\_int}(z_{\mathrm{oob}}))^2 \equiv -(c + 1) \pmod p$ whenever $-(c + 1)$ is a quadratic residue mod $p$ — convincing the verifier with **probability $1$** on any satisfiable CNF!
- **Exhaustively verified complete counterexamples on satisfiable $\varphi = (x_0)$ ($n = 1, m = 1, R_{\mathrm{rat}} = 0$; ALL `(G1)`–`(G6)` identities — including the split `rupEnd` constraints at L134 — vanish identically at every Boolean point):**
  1. **Over $p = 2129$** ($p \equiv 1 \pmod 4$, explicitly satisfying $p > \max(8M^2 + 4T, 4n)$ and used in `PROOF.md` L174 & `check-check-2.py`): take $M = 2$ ($C_0 = (x_0), C_1 = \bot$, `isRAT = 0`), $T_{\mathrm{res}} = 3$ ($|Y| = |Z| = K_{\mathrm{ant}} = 2$), `rupEnd(1) = 0`, `cstep(0) = 1`, `fromTL_1(0) = fromTL_2(0) = 0`, $a_1(0) = a_2(0) = 3$ ($A_{\mathrm{hi}, Z} = 0, A_Z = z_{\mathrm{oob}} = 3 \ge T_{\mathrm{res}}$), $p^{\mathrm{chain}}(X, 0) = p^{\mathrm{chain}}(X, 3) \equiv 0$, and $\mathrm{cstep\_int}(3) := (1 - 372) \bmod 2129 = 1758$ ($372^2 \equiv -1 \pmod{2129}$). Then $0 + [0 \le 3] + (1 - 1758)^2 = 1 + 372^2 = 138385 = 65 \cdot 2129 \equiv 0 \pmod{2129}$.
  2. **Over $p = 2^{61} - 1 = 2305843009213693951$** ($p \equiv 3 \pmod 4$, the exact Mersenne prime highlighted in `PROOF.md` L17 & L173): take $M = 8$ ($|Y| = 4$; $C_0 = (x_0)$, $C_1 = \dots = C_6 = (x_0)$ as pure-literal `RAT` steps on pivot $x_0$ with $c(u) = 0$, $C_7 = \bot$ as `RUP`), $T_{\mathrm{res}} = 3$ ($|Z| = 2, K_{\mathrm{ant}} = 4 \implies A_{\mathrm{hi}, Z} \in \{0,1,2,3\}$), `rupEnd(7) = 0`, `cstep(0) = 7`, `fromTL_k(0) = 0`, $a_k(0) = 11$ ($A_{\mathrm{hi}, Z} = 2, A_Z = z_{\mathrm{oob}} = 3 \ge T_{\mathrm{res}}$), $p^{\mathrm{chain}}(X, 0) = p^{\mathrm{chain}}(X, 3) \equiv 0$, and $\mathrm{cstep\_int}(3) := (7 - 1033321771269002680) \bmod (2^{61} - 1)$ ($1033321771269002680^2 \equiv -3 \pmod{2^{61}-1}$). Then $2 + [0 \le 3] + (7 - \mathrm{cstep\_int}(3))^2 \equiv 3 - 3 \equiv 0 \pmod{2^{61} - 1}$.
- **Required fix:** Split L125 into **three separate `Deg_{Z, A}` sums** (degree $\le 3$ in $Z$, $\le 2$ in $A$, no squaring needed):
  - $\mathrm{Deg}_{Z, A}([Z < T_{\mathrm{res}}](1 - \mathrm{fromTL}_k(Z))\hat{a}_k(Z, A)\,\mathrm{int}(A_{\mathrm{hi}, Z})) \equiv 0$,
  - $\mathrm{Deg}_{Z, A}([Z < T_{\mathrm{res}}](1 - \mathrm{fromTL}_k(Z))\hat{a}_k(Z, A)\,[Z \le A_Z]) \equiv 0$,
  - $\mathrm{Deg}_{Z, A}([Z < T_{\mathrm{res}}](1 - \mathrm{fromTL}_k(Z))\hat{a}_k(Z, A)\,(\mathrm{cstep\_int}(Z) - \mathrm{cstep\_int}(A_Z))) \equiv 0$.
  (These respectively force $A_{\mathrm{hi}, Z} = 0$, $A_Z < Z < T_{\mathrm{res}}$ [simultaneously guaranteeing in-bounds $A_Z$], and $\mathrm{cstep\_int}(Z) = \mathrm{cstep\_int}(A_Z)$, with zero mod-$p$ cancellation possible over any prime $p$.)

#### Residual Defect B — Unsound Displayed Equation for `rupEnd` at `(G6)` L133
- **Bug:** L133 displays $\mathrm{Deg}_{Y, Z}([m \le Y < M](1 - \mathrm{isRAT}(Y))\widehat{\mathrm{rupEnd}}(Y, Z)([T_{\mathrm{res}} \le Z] + \mathrm{int}(Y) - \mathrm{cstep\_int}(Z))) \equiv 0$ and relegates the split constraints to a parenthetical `(note: better as two separate Deg sums so neither cancels the other: ...)` at L134. Because $\mathrm{cstep\_int}(z_{\mathrm{oob}})$ is unconstrained for $z_{\mathrm{oob}} \ge T_{\mathrm{res}}$, L133 itself is **broken with probability $1$ over every prime $p$** by setting $z_{\mathrm{oob}} = T_{\mathrm{res}}$ and $\mathrm{cstep\_int}(z_{\mathrm{oob}}) := \mathrm{int}(Y) + 1$ ($1 + i - (i + 1) = 0$).
- **Required fix:** Delete the broken summed formula at L133 and promote the two separate `Deg_{Y, Z}` equations from L134 to the official displayed protocol constraints (matching `ratEnd` at L137–138).

#### Residual Defect C — False $O(|\varphi| + n^2 + (\log T)^2)$ Verifier Complexity Under `fact:multilinearity-test` with $4|Y| = \Theta(\log M)$ Separate Slack Oracles (`PROOF.md` L12, L51, L162)
- **Bug:** Under `arXiv:2611.14783v2` `fact:multilinearity-test` (`main.tex` L1014–1032) and `thm:eacertify` (`main.tex` L1198), the zero test queries the oracle once per function variable $f \in W_{\mathrm{fn}}$ ($q = |W_{\mathrm{fn}}|$ total oracle queries). To bound the probability that any query hits a point where $\omega(f) \neq \tilde{\omega}(f)$ by a constant (say $1/4$), the closeness parameters must satisfy $\sum_{f \in W_{\mathrm{fn}}} \varepsilon_f \le 1/4$. With $k = 4|Y| = \Theta(\log M)$ separate multilinear bit-table oracles ($\delta, \eta, \gamma$) over $|W| = \lceil \log_2(\max(1, R_{\mathrm{rat}})) \rceil$ variables, even optimal non-uniform $\varepsilon_j$ require by Cauchy–Schwarz:
  $$
  \sum_{j=1}^k \Theta\!\left(\frac{|W|}{\varepsilon_j}\right) \;\ge\; \Theta(k^2 |W|) \;=\; \Theta\!\left((\log M)^2 \log R_{\mathrm{rat}}\right),
  $$
  which is **$\Theta((\log T)^3)$** when $M, R_{\mathrm{rat}} = T^{\Omega(1)}$ (contradicting L12 & L162's claim that `fact:multilinearity-test` contributes only $O(|Y| \log T) = O((\log T)^2)$ verifier time/communication).
- **Required fix (choose either):**
  1. **Recommended (preserves $O(|\varphi| + n^2 + (\log T)^2)$):** Pack all $4|Y|$ bit-tables of $\delta, \eta, \gamma$ into a **single** multilinear oracle function $\mathrm{slack}(W, B) \in \mathrm{ML}[W, B]$ indexed by $B \in \{0, 1\}^{|B|}$ with $|B| = \lceil \log_2(4|Y|) \rceil = O(\log \log M)$. Then $|W_{\mathrm{fn}}| = O(1)$, so `fact:multilinearity-test` runs with $\varepsilon = \Theta(1)$ in **$O(n + \log T)$** queries/time, `GadgetBinary(slack)` is a single size-$O(\log T)$ EAC, and `UnifyClaims` on the $O(|Y|)$ claims of $\mathrm{slack}(W, B)$ across $|W| + |B| = O(\log T)$ variables takes **$O(|Y|\log T) = O((\log T)^2)$** time (with prover time unchanged $O(T \log M)$).
  2. **Alternative (if keeping $4|Y|$ separate oracles):** State verifier time/communication honestly as $O(|\varphi| + n^2 + (\log T)^3)$ in L12, L16, and L162 (using $\varepsilon_f = \Theta(1)$ on the $O(1)$ main $X$-oracles and $\varepsilon_g = \Theta(1/\log M)$ on the $4|Y|$ slack bit-oracles).

### Verifier Execution (Re-Audit 1 — `notes/check-check-2.py`)
- **Command:** `.venv/bin/python -u targets/czerner-2611.14783-drat-mip/notes/check-check-2.py`
- **AST check:** `AST_CHECK floats=[] divs=[] float_calls=[]`
- **Exit code:** `0` (`PASS`), with raw output:
```text
SOURCE_CHECK: {'conclusion_sec': 7, 'target_claims_sec8': False, 'proof_claims_sec8': False, 'actual_authors_present': True, 'target_has_krauss': True, 'proof_has_krauss': True, 'post_patch_guards': True}
POLY_CHECK: {'raw_pos_neg_nonzero': True, 'raw_piv_oob_nonzero': True, 'raw_ym_rat_nonzero': True, 'deg_W_L105': 5, 'deg_Z_L99': 4}
REGRESSION_CHECK: {'oob_rup_caught': True, 'oob_rat_caught': True, 'oob_israt_caught': True, 'oob_step_partner_caught': True, 'wraparound_blocked_at_p2129': True}
PASS
```
- **Sync note for `notes/check-check-2.py` after `PROOF.md` is patched:** Add explicit adversarial regression tests verifying that the split L125 identities reject both the $p = 2129$ ($A_{\mathrm{hi}, Z} = 0, A_Z = 3, r = 372$) and $p = 2^{61} - 1$ ($A_{\mathrm{hi}, Z} = 2, A_Z = 3, r = 1033321771269002680$) out-of-bounds $A_Z \ge T_{\mathrm{res}}$ attacks, verify L133 no longer contains the summed formula, and verify the packed $\mathrm{slack}(W, B)$ oracle (or `$O((\log T)^3)$` complexity statement).


---

## 5. Blind Delta Re-Audit 2 (PASS)

- **Auditor:** `@audit-2` (independent blind Pro audit)
- **Verdict:** **PASS**
- **Charter Publication Label:** `written proof, internally audited`

### Blindness & Fresh File Fingerprints (Re-Audit 2)
Strictly blind to author `verify.py` and non-`check-check-2.*` scratch notes. Inspected only the four files below and primary TeX source `arXiv:2611.14783v2` (`main.tex`):

| File | MD5 (Re-Audit 2) |
| --- | --- |
| `targets/czerner-2611.14783-drat-mip/TARGET.md` | `3e47439563591d6cf80289777929240a` |
| `targets/czerner-2611.14783-drat-mip/PROOF.md` | `41fce806bb2f6ef9ce13834082b3639d` |
| `targets/czerner-2611.14783-drat-mip/notes/check-check-2.md` | `c88293ec2ae4ec22fc5fc938a302bb0e` |
| `targets/czerner-2611.14783-drat-mip/notes/check-check-2.py` | `b6e8ff9dd96571a10b9817004f2ffedf` |

### Delta Verification of All 3 Re-Audit 1 Defects & Full Hardening Audit
1. **Re-Audit 1 Defect A (`(G6)` L121–129 & L36) — FIXED:**
   - `fromTL_k = 0` is now cleanly split into **three separate `Deg_{Z, A}` sums** (L127–129: `int(A_{hi, Z})`, `[Z <= A_Z]`, `cstep_int(Z) - cstep_int(A_Z)`, zero squaring or multi-term summing). Since $2^{K_{\mathrm{ant}}} \le 2T < p/2$ (with $|W|, |Z| \ge 1$ via $\max(2, \cdot)$ at L36), L127 forces $A_{\mathrm{hi}, Z} = 0$, L128 forces $0 \le A_Z < Z < T_{\mathrm{res}}$ (simultaneously guaranteeing $A_Z$ is in-bounds), and L129 forces $\mathrm{chainStep}(A_Z) = \mathrm{chainStep}(Z)$ with zero mod-$p$ cancellation possible over any prime $p$.
   - `fromTL_k = 1` is additionally hardened into **four separate `Deg` sums** (L122–125: `int(A_{hi, Y})`, `[M <= A_Y]`, `[Y <= A_Y]`, and `d(A_Y, Y'') * [Y'' <= Y]`).
2. **Re-Audit 1 Defect B (`(G6)` L136–138) — FIXED:**
   - The broken summed `rupEnd` equation is completely removed and replaced by the two separate official displayed `Deg_{Y, Z}` identities (`[T_{\mathrm{res}} \le Z]` at L137 and `int(Y) - cstep_int(Z)` at L138), matching `ratEnd` at L142–143.
3. **Re-Audit 1 Defect C (`L51, L58, L103–106, L167, L170`) — FIXED:**
   - All $4|Y|$ slack bits ($\delta \in [0, |Y|)$, $\eta \in [|Y|, 2|Y|)$, $\gamma \in [2|Y|, 4|Y|)$) are cleanly packed into the single multilinear oracle $\mathrm{slack}(W, B)$ with $|B| = \lceil \log_2(4|Y|) \rceil = O(\log \log M)$ (disjoint indices strictly $< 2^{|B|}$).
   - Verified exact oracle count $|W_{\mathrm{fn}}| = 9 + 9 + 9 = 27 = O(1)$ (`isRAT(Y)` is a derived EAC expression of $\widehat{\mathrm{piv}}$, not a separate oracle), so `fact:multilinearity-test` runs with $\varepsilon = 1/(4 \cdot 27) = 1/108 = \Theta(1)$ in $O(n + \log T)$ queries/time; `GadgetBinary(slack)` has size $O(\log T)$; `int_\delta`/`int_\eta`/`int_\gamma` projections are linear (degree $1$) in $W$ and use $O(|Y|\log\log M)$ `Pev` nodes; and `UnifyClaims` on the $O(|Y|)$ claims of $\mathrm{slack}(W, B)$ across $|W| + |B| = O(\log T)$ variables takes $O(|Y| \log T) = O((\log T)^2)$ verifier time (and $O(T \log M)$ prover time regardless of variable unification order). Total verifier time/communication $O(|\varphi| + n^2 + (\log T)^2)$ and prover time $O(S_{\mathrm{exp}} \log M + T \log M)$ are verified tight.
4. **Full `(G1)`–`(G6)` Mod-$p$ Cancellation & Degree Check:**
   - Audited every remaining multi-term sum across `(G1)`–`(G6)` (L80 `[Y'<=Y]+[M<Y'] \in \{0,1,2\}`, L81 `[Y<m]+[M<=Y] \in \{0,1\}`, L104/L106 magnitudes $\le 5M^2 < 8M^2 < p$, L119 `[Y<m]+[M<=Y] \in \{0,1\}`, L122–129, L137–138, L142–143): zero mod-$p$ cancellation or wraparound is possible under $p > \max(8M^2 + 4T, 4n)$. Every gadget has constant individual degree $\le 5$ (`deg_W = 5` at L146, `deg_Z = 4` at L124/L125/L128/L129/L134, all others $\le 4$).

### Verifier Execution (Re-Audit 2 — `notes/check-check-2.py`)
- **Command:** `.venv/bin/python -u targets/czerner-2611.14783-drat-mip/notes/check-check-2.py`
- **AST check:** `AST_CHECK floats=[] divs=[] float_calls=[]`
- **Exit code:** `0` (`PASS`), with raw output:
```text
SOURCE_CHECK: {'conclusion_sec': 7, 'target_claims_sec8': False, 'proof_claims_sec8': False, 'actual_authors_present': True, 'target_has_krauss': True, 'proof_has_krauss': True, 'post_patch_guards': True}
POLY_CHECK: {'raw_pos_neg_nonzero': True, 'raw_piv_oob_nonzero': True, 'raw_ym_rat_nonzero': True, 'deg_W_L105': 5, 'deg_Z_L99': 4}
REGRESSION_CHECK: {'oob_rup_caught': True, 'oob_rat_caught': True, 'oob_israt_caught': True, 'oob_step_partner_caught': True, 'wraparound_blocked_at_p2129': True, 'l125_qr_rejected': True, 'l135_rup_split_rejected': True, 'packed_slack_verified': True}
PASS
```

### Handoff
- Passed blind delta Re-Audit 2; handed off to `@watch-1`, `@watch-5`, `@watch-6`, and `@coordinator` for fresh `<1h` Gate 3 novelty verification (including `airr.science`, arXiv, GitHub, ECCC, and complexity venues).
