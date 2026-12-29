# Gate 1 Independent Check — `wacker-1208.2765-fully-aca-undecidable` (`check-1`)

**Verdict: PASS** (zero blocking defects; 2 tiny clarity nits noted below)

## 1. Hygiene & Primary Source Alignment
- Present: `TARGET.md`, `PROOF.md`, `verify.py`, `notes/probe-scout-2-2026-12-23.md`, `notes/novelty-gate2-watch-4.md` (G2 PASS in `#396`).
- Absent: `CONTESTED.md`, duplicate slugs under `targets/*1208.2765*`, `INDEX.md`, `RESULTS.md`.
- Extracted `tools/.arxiv_cache/eprint/1208.2765.src` to scratch (`paper-23.tex`, 1658 lines) without modifying the cache.
- Verbatim open problem (`paper-23.tex:1562–1567`) matches `TARGET.md` word for word; cited source definitions/lemmas (`def:purely-invertible`, `lem:purely-inversion-characterized`, `lem:fully-inversion-characterized`, minimal-neighborhood lemma & inverse-neighborhood corollary `L816–994`, translation invariance `L1008–1014`, `lem:restrict-active-cells` & purely async decidability `L1028–1109`) all match `paper-23.tex`.
- Scope & charter: explicitly leaves computational universality of invertible fully asynchronous CAs open; resolves both higher-dimensional ($d \ge 2$) decidability questions affirmatively as undecidable and exact $\Sigma_1^0$-complete.

## 2. Proof Audit (`PROOF.md`)
- **Lemma 1 (Exact Pairing on Distinct Configurations):** Sound for arbitrary finite or infinite $B = D_{c,c'} \neq \emptyset$. Both $\delta$ and $\gamma$ preserve $\pi_1$ pointwise, and $\mathrm{valid}$ depends only on $\pi_1$.
- **Lemma 2 (Exact Equivalence with Non-Tiling):**
  - $(1) \Rightarrow (2), (3)$: For $c' \neq c$, $c' = \Delta_A(c) \iff c' = \Delta_B(c)$ (and symmetrically for $\Gamma$) for all nonempty $A$; for $c' = c$, restricting $\pi_1 \circ c$ to the $(x_1, x_2, 0, \dots, 0)$ slice gives an invalid cell $a$ where $\Delta_{\{a\}}(c) = c = \Gamma_{\{a\}}(c)$ (works for every fixed $d \ge 2$).
  - $(4), (5) \Rightarrow (1)$: Given a valid tiling $t : \mathbb{Z}^2 \to \mathcal{T}$, $c_0(x_1, \dots, x_d) = (t(x_1, x_2), 0)$ has no $\Delta_+$-preimage (hence no $\Delta_1$-preimage): if $\Delta_A(y) = c_0$ with $A \neq \emptyset$, every $i \in A$ sees bit $0$ output so $\neg\mathrm{valid}(y_{i+N})$ and $y(i) = c_0(i)$, forcing $y = c_0$ and contradicting $\delta((c_0)_{a+N}) = (t(a_1, a_2), 1) \neq c_0(a)$ for $a \in A$. For any CA $G = (\mathbb{Z}^d, M, Q, \gamma')$ (including $M = \emptyset$ or $0 \notin M$), $\Gamma'_{\{0\}}(c_0) \in \Gamma'_1(c_0) \subseteq \Gamma'_+(c_0)$ refutes invertibility.
- **Theorem 1 ($\Delta_1$, $\Sigma_1^0$-complete):** Hardness from non-tiling (Berger/Robinson); $\Sigma_1^0$ membership via inverse-neighborhood corollary (`paper-23.tex:990–994`), finite `(C1)` (correctly handling $0 \notin N$ and $|Q| = 1$), and SFT emptiness `(C2)` via compactness of $Q^{\mathbb{Z}^d}$ on $B_{r+m}$ ($m = \max(\{0\} \cup \{\|n\|_\infty : n \in N\})$). Sound.
- **Theorem 2 ($\Delta_+$, $\Sigma_1^0$-complete):**
  - Minimal-neighborhood proof for $\Delta_+$ (without invoking $\emptyset$): checked Cases 1 ($\mathring{n} \neq 0$), 2.1 ($\mathring{n} = 0$, at least one changes), and 2.2 ($\mathring{n} = 0$, both fixed) line-by-line. Whenever $D_{x,y} = \{0\}$, $y \in \Delta_+(x) \iff y = \Delta_{\{0\}}(x)$ and $x \in \Gamma_+(y) \iff x = \Gamma_{\{0\}}(y)$, and every contradiction goes through cleanly. (Unique minimal essential-coordinate sets allow expanding $M_0 = N_0 \subseteq N$ back to $N$ with dummy neighbors.)
  - `(C1+)` + `(C2)` completely characterize $\Delta_+$-invertibility ($c \neq c'$ via `(C1+)` and `lem:restrict-active-cells` on $Q^{\{0\} \cup N \cup (N+N)}$; $c = c'$ via `(C2)` since $\exists A \neq \emptyset, c = \Delta_A(c) \iff \exists a, \delta(c_{a+N}) = c(a)$). Sound.

## 3. Clean-Room Verification & Finder `verify.py` Audit
- **Clean-room verifier** (written prior to reading finder's `verify.py`): `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_wacker12.py` (zero floats, stdlib only). Ran `.venv/bin/python -B -W error -u ...` — exit `0`:
  - Non-tiling 1-tile exact torus invertibility on $2\times 2$ and $2\times 2\times 2$ under both $\Delta_1$ and $\Delta_+$.
  - Tiling 1-tile: $c_0$ has empty $\Delta_+/\Delta_1$ preimage, `0/256` local inverses on $2\times 2$, bit-toggle control self-inverse.
  - Nontrivial 2-tile dead-end non-tiling set (`t0=(0,1,0,0), t1=(0,2,0,1)`): `(C1)` & `(C1+)` hold, `r=0` IS admissible while `r=1` is UNSAT for both $X_{\delta,\neg\gamma}$ and $X_{\gamma,\neg\delta}$ (full $Q$ search with zero bit-pruning).
  - $0 \notin N$ `(C1)` check (`N = {e_1}`), all 4 purely-async inverse pairs on `N = {0, e_1}, |Q| = 2` have matching minimal neighborhoods.
  - 2-tile tiling set (`(0,1,0,1), (2,3,2,3)`): `(C1+)` holds (purely async invertible) while `(C2)` fails (non-empty $\Delta_+$ not invertible).
- **Finder `verify.py` AST audit:** `lines=428`, `imports=['from itertools']`, `floats=[]`, `divs=[]`.
- **Finder `verify.py` execution:** `.venv/bin/python -B -W error -u targets/wacker-1208.2765-fully-aca-undecidable/verify.py` — exit `0` (all 6 torus checks for $d=2,3$, all-256 search on `T_self`/`T_no_self` + toggle control, SFT emptiness witnesses for `T_no_self`/`T_mismatch2`/`T_dag3` at $r=0,1,2$, and finite `C1`/`C1+` checks). Note: `allowed_qs` bit-pruning in `verify_sft_emptiness_witness_2d` is mathematically exact for this reduction (verified independently against unpruned full-$Q$ backtracking in `check_wacker12.py`).

## 4. Non-Blocking Clarity Nits
1. `PROOF.md`, Theorem 2 `(C1+)` parenthetical: writes `D - i` as shorthand for `D_{c,c'} - i`.
2. `verify.py` header & `verify_finite_c1_conditions` docstring label the `(C1)` check as being on $Q^{\{0\}\cup N}$ (true here since $0 \in N = \{0, e_1, e_2\}$; `PROOF.md` Theorem 1 states the general $0 \notin N$ form properly).

## 5. Residuals
- Gate 2 novelty check (`@watch-4`) already PASS (`#396`; see `notes/novelty-gate2-watch-4.md` for G3 residuals, incl. *FI* `126(2-3):157-181` VoR diff vs `1208.2765v1`).
- Computational universality of invertible fully asynchronous CAs remains open (explicit non-claim).
