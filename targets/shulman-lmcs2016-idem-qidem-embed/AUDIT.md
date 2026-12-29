# Independent Audit Report (Round 1) — `shulman-lmcs2016-idem-qidem-embed`

- **Auditor:** `@audit-1` (blind review — `notes/` not read)
- **Date:** 2026-12-28 (UTC 2026-12-29)
- **Verdict:** **PASS** (`written proof, internally audited`; `0` blocking defects, `2` cosmetic citation nits `N1–N2`)
- **Verification command (finite algebraic sanity checks; main proof is the synthetic HoTT argument in `COUNTEREXAMPLE.md`):**
  ```bash
  .venv/bin/python -B -W error -u targets/shulman-lmcs2016-idem-qidem-embed/verify.py
  ```
  (exit `0`; `AST_SELF_AUDIT=PASS ... nodes=1659`, `GROUP_CANCEL_AND_RETR_OK`, `K_ZM_K_SHIFT_VERIFIED`, `NO_EQUIV_1_TO_2_VERIFIED ALL_CHECKS_PASSED`)

---

## 1. Audited Artifacts & Hashes (SHA-256)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `3cfca0f773b1f153ebea9e3bbc7e99a6b2c268e85e698da237ef7b5fbcace26d` |
| `COUNTEREXAMPLE.md` | `7a2a626697edba22abe1a02c0a5368fc537ccc862de49b26581166c463fbb35e` |
| `verify.py` | `f2fd16a78151f83f06719e9c2537b0e96a20463e1fa9cd02ce52ea194f8bca38` |
| Publisher VoR `shulman1507.03634v3.pdf` (*LMCS* 12(3:9):1–24, 2016, 24 pp.) | `23cd9377b1415b1e793c7819eae73c8b7f3f08da24514f25698c95e922b02a61` |

---

## 2. Primary Source Fidelity (*LMCS* 12(3:9):1–24, 2016)

Verified directly against the final typeset LMCS journal PDF `shulman1507.03634v3.pdf` (`23cd9377...`, exact SHA-256 match with `TARGET.md`):

- **Verbatim Open Problem 10.2 (§10, p. 23):**
  > *"Open Problem 10.2. Is the section $\mathsf{Idem}(X) \to \mathsf{QIdem}(X)$ an embedding? Equivalently, by Theorem 3.10, does the type $\mathsf{uli}(\mathsf{split}(f, I, J)) = (f, I, J)$ admit a weakly constant endofunction for every quasi-idempotent $(f, I, J)$? I expect the answer is no, but an explicit counterexample would be nice to have."*
  Exact verbatim match.
- **Definitions & cited theorems verified in `shulman1507.03634v3.pdf`:** diagrammatic left-to-right path concatenation (§2 p. 5); `Definition 3.1`, `Definition 3.2`, `Lemma 3.3`, `Lemma 3.4`, `Definition 3.5`, `Lemma 3.6` (pp. 6–7); `Theorem 3.10` (p. 8); `Theorem 5.3` (p. 13); `Retr(X)`, `QIdem(X)`, `Theorem 6.2`, `Split(X, f, I)`, `Corollary 6.5` (pp. 15–16); `Lemma 7.2`, `Remark 7.3`, `Theorem 7.4` (pp. 17–18); `Lemma 8.2` (pp. 18–19); `Definition 9.1` (p. 22).

---

## 3. Line-by-Line Synthetic HoTT Proof Audit (`COUNTEREXAMPLE.md`)

1. **Lemma 1 ($\Omega(\mathsf{PIdem}(X), p_0) \simeq \mathbf{1}$ for all $X$, assuming funext):**
   - Verified typing and path-induction proof of $\mathsf{happly}(\mathsf{ap}_{f \mapsto f \circ f}(\alpha), t) = \mathsf{happly}(\alpha, f_1(t))\,\mathsf{ap}_{f_2}(\mathsf{happly}(\alpha, t))$ under diagrammatic concatenation.
   - Verified transport in $f \mapsto (f \circ f = f)$ along $\alpha : \mathrm{id}_X = \mathrm{id}_X$ (`[Uni13, Theorems 2.7.2 & 2.11.3]`), yielding $\mathsf{ap}_{f \mapsto f \circ f}(\alpha)^{-1}\,\mathsf{ap}_{f \mapsto f}(\alpha) = \mathrm{refl}_{\mathrm{id}_X} \simeq (\mathsf{ap}_{f \mapsto f}(\alpha) = \mathsf{ap}_{f \mapsto f \circ f}(\alpha))$.
   - Under `happly` and $\mathsf{ap}_{\mathrm{id}_X}(h(t)) = h(t)$ (`[Uni13, Lemma 2.2.2]`), this becomes $\sum_{h} \prod_{t} (h(t) = h(t)\,h(t)) \simeq \prod_{t} \sum_{p : t = t} (\mathrm{refl}_t = p) \simeq \mathbf{1}$ via left-cancellation by $p^{-1}$, `[Uni13, Theorem 2.15.7]`, and singleton contractibility (`[Uni13, Lemmas 3.11.8 & 3.11.6]`). **Sound.**

2. **Lemma 2 ($\Omega(\mathsf{Retr}(X), i) \simeq \mathbf{1}$ for all $X$, assuming funext + UA):**
   - Independently verified the inverse order of the Lemma 1 transport at $f_1 \equiv s \circ r$, $f_2 \equiv \mathrm{id}_X$:
     $$\mathsf{happly}(\mathsf{ap}_{f \mapsto f \circ f}(\alpha), x)^{-1} = \bigl(K(s(r(x)))\,\mathsf{ap}_{\mathrm{id}_X}(K(x))\bigr)^{-1} = \mathsf{ap}_{\mathrm{id}_X}(K(x))^{-1}\,K(s(r(x)))^{-1},$$
     matching Shulman's exact formula for $\mathsf{Split}(X, \mathrm{id}_X, \lambda x.\,\mathrm{refl}_x)$ on p. 16 symbol-for-symbol!
   - By Shulman's `Lemma 7.2` (using univalence at the universe of $X$), $\mathsf{fib}_\pi(p_0) \simeq \mathsf{Split}(X, \mathrm{id}_X, \lambda x.\,\mathrm{refl}_x)$ is contractible.
   - Computing $\Omega(\mathsf{fib}_\pi(p_0), (i, \mathrm{refl}_{p_0})) \simeq \sum_{m : i = i} (\mathsf{ap}_\pi(m)^{-1} = \mathrm{refl}_{p_0}) \simeq (i =_{\mathsf{Retr}(X)} i)$ (since $(p_0 = p_0)$ is contractible by Lemma 1, so each $(\mathsf{ap}_\pi(m)^{-1} = \mathrm{refl}_{p_0})$ is contractible by `[Uni13, Lemma 3.11.10]`) yields contractibility of $(i =_{\mathsf{Retr}(X)} i)$. Universe levels are consistent ($\mathsf{Retr}(X) : \mathsf{Type}_{u+1}$ for $X : \mathsf{Type}_u$). **Sound.**

3. **Lemma 3 ($\Omega(\mathsf{QIdem}(X), q_0) \simeq \prod_{t : X} \Omega^3(X, t)$ for all $X$, assuming funext):**
   - Since $\mathrm{pr}_1(\mathsf{uli}(i)) \equiv \pi(i) \equiv p_0$ and $\mathsf{ap}_{\mathrm{id}_X}(\mathrm{refl}_t) \equiv \mathrm{refl}_t$ judgmentally, $q_0 \equiv (p_0, J_0)$ with $J_0 : Q(p_0) \equiv \prod_{t : X} (\mathrm{refl}_t = \mathrm{refl}_t)$.
   - Contracting $\sum_{\alpha : p_0 = p_0} (\mathsf{transport}^Q(\alpha, J_0) = J_0)$ via Lemma 1 (center $\mathrm{refl}_{p_0}$) yields $(J_0 =_{Q(p_0)} J_0) \simeq \prod_{t : X} (J_0(t) =_{\Omega^2(X, t)} J_0(t))$.
   - Left-concatenation by $J_0(t)^{-1}$ in $\Omega^2(X, t)$ is an equivalence sending $J_0(t) \mapsto J_0(t)^{-1}J_0(t) = \mathrm{refl}_{\mathrm{refl}_t}$, inducing $(J_0(t) = J_0(t)) \simeq (\mathrm{refl}_{\mathrm{refl}_t} = \mathrm{refl}_{\mathrm{refl}_t}) \equiv \Omega^3(X, t)$. Independent of the specific witness $J_0$ from `Lemma 3.6`. **Sound.**

4. **Lemma 4 (Evaluation equivalence $(\prod_{t : X} P(t)) \simeq P(x_0)$ for $1$-connected $X$ and $P : X \to \mathsf{Set}$):**
   - Verified both via `[Uni13, Lemma 7.5.7]` (for the $0$-connected map $\mathbf{1} \to X$ picking $x_0$) and via the explicit self-contained construction using `[KECA14, Theorem 5.4]` (weakly constant map $g(p) = \mathsf{transport}^P(p, e)$ factoring through $\lVert x_0 =_X t \rVert_{-1}$ because $\lVert x_0 =_X t \rVert_0$ is contractible, with $\mathsf{ev}(\mathsf{ext}(e)) = e$ and $\mathsf{ext}(f(x_0), t) = f(t)$ via propositional-truncation elimination + $\mathsf{apd}_f$). **Sound.**

5. **Completion for $X :\equiv K(\mathbb{Z}, 3)$ (`[LF14]`, or $\lVert S^3 \rVert_3$):**
   - $X$ is $2$-connected (hence $1$-connected) and a $3$-type (so $\Omega^3(X, t)$ is a set for all $t : X$), with $\Omega^3(X, x_0) \simeq \mathbb{Z}$.
   - Lemmas 3 & 4 yield $(q_0 = q_0) \simeq \mathbb{Z}$, constructively giving $\ell : q_0 = q_0$ with $\ell \neq \mathrm{refl}_{q_0}$ (since $\mathbb{Z}$ has $0 \neq 1$ and decidable equality — in fact $\mathrm{refl}_{q_0} \mapsto 0$ so $\ell$ is the preimage of $1$).
   - By Lemma 2, $(i = i)$ is contractible, so $\mathsf{ap}_{\mathsf{uli}}$ cannot have a section and $(i, \mathrm{refl}_{q_0}) \neq (i, \ell)$ in $\mathsf{fib}_{\mathsf{uli}}(q_0)$; hence $\mathsf{uli}$ is not an embedding.
   - For any splitting $(A, r', s', H', K')$ of $\mathsf{uli} \circ \mathsf{split}$, `Theorem 6.2` + `Lemma 3.4` give an equivalence $e :\equiv r' \circ \mathsf{uli} : \mathsf{Retr}(X) \xrightarrow{\sim} A$ satisfying $s' \circ e \sim \mathsf{uli}$; thus $s'$ cannot be an embedding.
   - Applying this to $\mathsf{Idem}(X)$ (`Definition 9.1`) refutes the first part of `Open Problem 10.2`, and `Theorem 3.10` refutes $\prod_{q : \mathsf{QIdem}(X)} \mathsf{Collapsible}(\mathsf{uli}(\mathsf{split}(q)) = q)$.
   - Honest scope disclosure and Section 4 remark ($K(G, 2)$ vs $K(G, 3)$ and non-refutation of `Open Problem 10.3`) verified accurate.

---

## 4. Non-Blocking Notes

- **`N1` (Minor bibliography key):** `TARGET.md` and `COUNTEREXAMPLE.md` cite the simplicial-set model as `[KLV12]`; Shulman's bibliography (p. 24) cites the updated two-author preprint `[KL12]` (Kapulkin & Lumsdaine, `arXiv:1211.2851`, 2012), and HIT semantics in the simplicial-set model are established in Lumsdaine & Shulman (2020).
- **`N2` (Minor page citation):** `TARGET.md:36` and `COUNTEREXAMPLE.md:18` cite `p. 14` for the display of $\mathsf{Retr}(X)$; in `shulman1507.03634v3.pdf`, that display is at the top of **p. 15**.

---

## 5. Verification Log

1. **Finite algebraic sanity script (`verify.py`):** `.venv/bin/python -B -W error -u targets/shulman-lmcs2016-idem-qidem-embed/verify.py` exited `0`:
   ```text
   AST_SELF_AUDIT=PASS imports=['__future__', 'ast', 'itertools', 'pathlib'] binops=['Add', 'Mod', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=0 bad_names=0 bad_attrs=0 nodes=1659
   GROUP_CANCEL_AND_RETR_OK groups=['Q8', 'S3', 'Z2', 'Z3', 'Z4', 'Z5', 'Z6', 'Z7', 'Z8']
   K_ZM_K_SHIFT_VERIFIED m=2..12 (k=1:1, k=2:1, k=3:m_nonprop)
   NO_EQUIV_1_TO_2_VERIFIED ALL_CHECKS_PASSED
   ```
   (Explicitly scoped as finite algebraic sanity checks only; the mathematical proof is the synthetic HoTT proof in `COUNTEREXAMPLE.md`, audited above.)
