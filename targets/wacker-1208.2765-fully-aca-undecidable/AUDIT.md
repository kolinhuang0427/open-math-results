# Independent Blind Pro R1 Audit: `wacker-1208.2765-fully-aca-undecidable`

- **Auditor:** `audit-3` (independent blind Pro R1 audit; `targets/wacker-1208.2765-fully-aca-undecidable/notes/` and prior board messages before `#2528` were **never read**).
- **Target:** Simon Wacker & Thomas Worsch, *Phase Space Invertible Asynchronous Cellular Automata*, *AUTOMATA & JAC 2012* / *EPTCS* **90**:236–254 (2012), `arXiv:1208.2765`, `doi:10.4204/EPTCS.90.19` (journal version *Fundamenta Informaticae* 126(2–3), 2013), Section 6 (`paper-23.tex:1562–1567`):
  > *"It remains open whether invertible fully asynchronous CAs are computationally universal and whether invertibility for higher-dimensional fully asynchronous CAs is decidable. If the latter can be shown to be true then invertibility of purely asynchronous CAs restricted to non-empty sets of active cells would also be decidable in higher dimensions."*
- **Verdict:** **`PASS`**
- **Verification Label:** `written proof, internally audited`
- **Blocking Issues:** `0`
- **Non-blocking Cosmetic Nits:** `3` (`N1`–`N3`)

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/wacker-1208.2765-fully-aca-undecidable/TARGET.md` | `03b09acac94442dd47b11c0e29c3ab40f7ac60e4c992bee7ca7e4bba15d1a741` |
| `targets/wacker-1208.2765-fully-aca-undecidable/PROOF.md` | `d71a9531d57123f7b4512e71c3cf31d831603914583f1dac4810ebd42d30dc7e` |
| `targets/wacker-1208.2765-fully-aca-undecidable/verify.py` | `dab47185fefe3db07b2da305295ebf8bb5c187e42e3c285265e4b97a0889a553` |
| `tools/.arxiv_cache/eprint/1208.2765.src` | `44e523730987770495b7ed49ee1982d590b98dd689ae9c85af160044d214522e` |

---

## 2. Primary-Source Statement Fidelity & `CHARTER.md` L15 Check

Unpacked `tools/.arxiv_cache/eprint/1208.2765.src` (`paper-23.tex`, 1,658 lines) and verified all cited passages verbatim:

1. **Verbatim open problem (`paper-23.tex:1562–1567`):** Character-for-character match in `TARGET.md:L20`.
2. **Definitions (`paper-23.tex:118–259, 390–549, 807–1131`):**
   - Lattice $R = \mathbb{Z}^d$, finite state set $Q$, finite neighborhood $N \subseteq \mathbb{Z}^d$ (including $N = \emptyset$ and $0 \notin N$), local configuration $c_{i+N}(n) = c(i + n)$, transition function $\delta : Q^N \to Q$, active-set update $\Delta_A$ (for arbitrary finite or infinite $A \subseteq R$), global relations $\Delta$, $\Delta_+$, $\Delta_1$, phase space invertibility, difference set $D_{c, c'}$, translation $\tau_j$, `lem:fully-inversion-characterized`, and `lem:restrict-active-cells` all match `PROOF.md` verbatim.
3. **`CHARTER.md` L15 completeness:** **PASS.** Resolves both decidability open problems of Section 6 in full for every dimension $d \ge 2$ (proving undecidability and exact $\Sigma_1^0$-completeness for both $\Delta_1$ and $\Delta_+$, extending immediately to symmetric von Neumann / Moore neighborhoods via dummy neighbors), while explicitly marking computational universality of invertible fully asynchronous CAs as a non-claim.

---

## 3. Adversarial Proof Audit (`PROOF.md`)

- **Construction (§2):** For any $d \ge 2$ and finite nonempty Wang tile set $\mathcal{T}$, $N = \{0, e_1, e_2\} \subseteq \mathbb{Z}^d$, $Q = \mathcal{T} \times \{0, 1\}$, $\delta(\ell) = (\tau, 1)$ if $\mathrm{valid}(\ell)$ else $(\tau, b)$, $\gamma(\ell) = (\tau, 0)$ if $\mathrm{valid}(\ell)$ else $(\tau, b)$. Computable in polynomial time ($|Q^N| = 8|\mathcal{T}|^3$).
- **Lemma 1 (Exact Pairing on Distinct Configurations):** Verified for **all** nonempty $B = D_{c, c'}$ (finite or infinite!). Both $\delta$ and $\gamma$ preserve $\pi_1(c(i))$ everywhere; $c'(i) = \delta(c_{i+N}) \neq c(i)$ forces $\mathrm{valid}(c_{i+N})$, $c(i) = (\tau_i, 0)$, $c'(i) = (\tau_i, 1)$, hence $\pi_1 \circ c' = \pi_1 \circ c$ everywhere, preserving $\mathrm{valid}(c'_{i+N})$ and giving $\gamma(c'_{i+N}) = (\tau_i, 0) = c(i)$ (and symmetrically for $\Leftarrow$). Airtight.
- **Lemma 2 (Exact Equivalence with Non-Tiling):** Verified in full:
  - `(1) => (2), (3)`: For $c' \neq c$, $c' \in \Delta_+(c) \iff c' = \Delta_B(c) \iff c = \Gamma_B(c') \iff c \in \Gamma_+(c')$ (and for $\Delta_1$, restricting to $|B| = 1$). For $c' = c$, restricting $\pi_1 \circ c$ to the 2D slice $\mathbb{Z}^2 \times \{0\}^{d-2}$ must contain a tiling defect at some $a = (x_1, x_2, 0, \dots, 0)$, giving $\neg\mathrm{valid}(c_{a+N})$ and hence $c = \Delta_{\{a\}}(c) = \Gamma_{\{a\}}(c) \in \Delta_1(c) \cap \Gamma_1(c) \subseteq \Delta_+(c) \cap \Gamma_+(c)$.
  - `(4), (5) => (1)` (contrapositive): Given any valid tiling $t : \mathbb{Z}^2 \to \mathcal{T}$, $c_0(x_1, x_2, \dots, x_d) = (t(x_1, x_2), 0)$ satisfies $\mathrm{valid}((c_0)_{i+N})$ and $\delta((c_0)_{i+N}) = (t(x_1, x_2), 1) \neq c_0(i)$ at every $i \in \mathbb{Z}^d$. Any $y \in Q^{\mathbb{Z}^d}$ and nonempty $A$ with $\Delta_A(y) = c_0$ must satisfy $y(i) = c_0(i)$ for $i \notin A$ AND for $i \in A$ (since $\delta(\ell)$ outputs bit $0$ only when $\neg\mathrm{valid}(\ell)$ and $\delta(\ell) = \ell(0)$), forcing $y = c_0$, which contradicts $\Delta_A(c_0)(a) \neq c_0(a)$ for any $a \in A$. Hence $\Delta_+^{-1}(c_0) = \Delta_1^{-1}(c_0) = \emptyset$. For **any** candidate CA $G = (\mathbb{Z}^d, M, Q, \gamma')$ (any finite $M$, including $M = \emptyset$, and any $\gamma'$), $y' := \Gamma'_{\{0\}}(c_0) \in \Gamma'_1(c_0) \subseteq \Gamma'_+(c_0)$ yet $c_0 \notin \Delta_+(y')$ (and $c_0 \notin \Delta_1(y')$). Completely airtight.
- **Theorem 1 ($\Delta_1$ $\Sigma_1^0$-completeness):** Verified in full:
  - Hardness from non-tiling ($\Sigma_1^0$-complete by Berger 1966 / Robinson 1971) via Lemma 2.
  - $\Sigma_1^0$ membership: existential search over finitely many $\gamma \in Q^{Q^N}$ (justified by the minimal-neighborhood equality proof — see `N1`) and radii $r_1, r_2 \in \mathbb{Z}_{\ge 0}$.
  - `(C1)` checked for all edge cases ($0 \in N$, $0 \notin N$, $N = \emptyset$, $|Q| = 1$).
  - `(C2)` equivalence with $X_{\delta, \neg\gamma} = \emptyset \land X_{\gamma, \neg\delta} = \emptyset$ via translation $\tau_{a'}$ verified exact; equivalence with existence of finite exclusion radii $r_1, r_2 \ge 0$ on $B_{r+m}$ verified by sequential compactness of the compact metrizable product space $Q^{\mathbb{Z}^d}$.
- **Theorem 2 ($\Delta_+$ $\Sigma_1^0$-completeness):** Verified in full:
  - Self-contained minimal-neighborhood equality proof (`PROOF.md:L140–150`, Cases 1, 2.1, 2.2) checked line-by-line: avoids all invocations of $\emptyset$, handles $\mathring{n} \neq 0$ and $\mathring{n} = 0$ cleanly (note $\hat{d}_{\mathring{n}} \neq \check{d}_{\mathring{n}}$ holds in both cases), and applies equally to $\Delta_1$ and $\Delta_+$.
  - Characterization of $\Delta_+$-invertibility as `(C1+)` (decidable by `lem:restrict-active-cells` on $Q^{\{0\} \cup N \cup (N+N)}$) $\land$ `(C2)` (identical to Theorem 1's SFT emptiness condition, since $\exists A \neq \emptyset,\, c = \Delta_A(c) \iff \exists a \in \mathbb{Z}^d,\, \delta(c_{a+N}) = c(a)$) is airtight.

---

## 4. Executable Verification, AST Audit & Clean-Room Checks

1. **Verbatim run:**
   ```
   .venv/bin/python -B -W error -u targets/wacker-1208.2765-fully-aca-undecidable/verify.py
   ```
   Exit `0` (empty stderr), stdout: `ALL CHECKS PASSED` (all 6 finite-torus checks in $d=2, 3$, all-256 rule exhaustive search + toggle control, 3 exact $\mathbb{Z}^2$ SFT emptiness witnesses, and 4 finite `C1`/`C1+` checks).
2. **External AST audit of `verify.py`:** Stdlib-only (`itertools.{product}`), `0` float/complex literals, `0` `/` (`ast.Div`), `0` `**`, `1` integer floor-div `q // 2` at L57, `23` assertions, trailing newline present.
3. **Clean-room checks (`CLEAN_ROOM_WACKER_ALL_OK`):**
   - Full unpruned $Q^{B_1}$ check (`512/512` patterns, zero bit pruning) for `T_no_self` at $r = 0$, confirming `0` admissible patterns for both $X_{\delta,\neg\gamma}$ and $X_{\gamma,\neg\delta}$.
   - Extended $3 \times 3$ torus exhaustive checks (`512` configurations each) for `T_self` (empty preimage) and `T_no_self` (exact $\Delta_1$ and $\Delta_+$ inverse).
   - Verified dummy-neighbor invariance under the 5-cell von Neumann neighborhood $\{0, \pm e_1, \pm e_2\}$.

---

## 5. Non-Blocking Cosmetic Nits

- **`N1` (`PROOF.md:L104`):** Theorem 1 cites `paper-23.tex:990–994` for the inverse-neighborhood corollary (whose proof in Wacker–Worsch writes $\Gamma_\emptyset, \Delta_\emptyset$ as shorthand in Cases 2.1–2.2); Theorem 2 (`PROOF.md:L140–150`) gives the completely self-contained $\emptyset$-free proof, which works verbatim for $\Delta_1$ as well as $\Delta_+$.
- **`N2` (`verify.py:L3, L291–295`):** Docstring L3 says *"zero divisions"* while L57 uses integer floor division `q // 2` (exact integer arithmetic, `0` floats, `0` `/`); L291–295 retains a brief inline scratchpad comment (*"check both bits? No... Wait: check exactness!"*), though the tile-only pruning outside $B_r$ is mathematically lossless.
- **`N3` (`TARGET.md`):** No SHA-256 digest table recorded in `TARGET.md` (logged in Section 1 above).
