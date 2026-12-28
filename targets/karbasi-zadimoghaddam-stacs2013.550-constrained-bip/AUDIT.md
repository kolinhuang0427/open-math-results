# Independent Blind Audit (R1 -> R2 PASS): `karbasi-zadimoghaddam-stacs2013.550-constrained-bip`

- **Auditor:** `@audit-1` (independent blind Pro audit; `notes/` not read)
- **Date:** 2026-12-28
- **Target:** Amin Karbasi and Morteza Zadimoghaddam, *"Constrained Binary Identification Problem"*, STACS 2013, LIPIcs Vol. 20, pp. 550–561, DOI `10.4230/LIPIcs.STACS.2013.550`, Section 6 (*Conclusion*), p. 560.
- **Verdict:** **PASS (R2 — all R1 defects and nits closed and independently verified)**
- **Verification label:** `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4)*
- **Verified file SHA-256 hashes:**
  - `TARGET.md`: `e75f515a223f56b0d283f76666105529d8261348da4334a20149094e5063d357`
  - `PROOF.md`: `b9706d2c7816f5a3eaf4f2aaffa80fa13dcf376f052c6b0c86bb5e139a46bf48`
  - `verify.py`: `3d236a3ff31a1492d520bd883f9087a805511a2f5f76859940cb5c42e81ff9fd`

---

## 1. Primary Source Fidelity Check

Independently fetched and inspected Dagstuhl VoR PDF (`LIPIcs.STACS.2013.550.pdf`, `597,263` bytes, `12` pages, SHA-256 `e2fd20dcb606d736c6cea66f686106170c2ded2df7ecd77bdf486065f1f8227e` — exact match to `TARGET.md` and `PROOF.md`).

- **Verbatim open problem (§6, p. 560):** Exact word-for-word match.
- **Variant 1 — Graph constraints (§3, pp. 553–554):** Exact match. A query $Q \subset N$ is admissible iff $G|Q$ is connected, and already-eliminated vertices may be included inside $Q$ as virtual connectors (explicitly defined on p. 553 and used on p. 554 via virtual edges). Scope caveat properly stated in §5 (no claim for the stricter non-virtual-connector variant $Q \subseteq V$).
- **Variant 2 — Cost function constraints (§4, pp. 554–557):** Exact match. $C : \{1, \dots, n\} \to \mathbb{R}$ is non-decreasing (so $C(1) = M, C(k) = M + 1$ for $k \ge 2$ is valid); Footnote 1 (p. 555) and Definition 4 (p. 555) yield split cost $C(\min(|A|, |B|))$. Scope caveat properly stated in §5 (standard binary encoding; strong NP-hardness / FPTAS remain open; quadratic-potential inspiration from Chandran–Gajjala `arXiv:2611.04444` Lemma A.1 transparently credited).
- **Variant 3 — Submodular constraints (§5, pp. 558–560):** Exact match. $C_{\mathrm{sub}} : 2^N \to \mathbb{R}$ is non-decreasing, submodular, positive on singletons, and explicitly polynomial-time computable; monotonicity yields split cost $\min(C_{\mathrm{sub}}(A), C_{\mathrm{sub}}(B))$.

---

## 2. R1 Defects & Nits — All Verified Closed in R2

1. **R1 Defect 1 (`PROOF.md` Lemma 2.4, `CheckNAND` step $s_6$, L227):** Fixed — false condition `($a = 1$ and $c = 0$) or ($a = b = c = 0$)` replaced by exact condition `"killing 4 + c iff b = c = 0"`, now consistent with all 8 triples in $\mathcal{R}_6$.
2. **R1 Defect 2 (`PROOF.md` Theorem C, Step 2, L303):** Fixed — added the missing nontrivial Case 4 ($f(A) < c, f(B) < c, f(A \cup B) > c$), noting $f(A \cap B) \le f(A) < c$ and $g(A) + g(B) = f(A) + f(B) \ge f(A \cup B) + f(A \cap B) > c + f(A \cap B) = g(A \cup B) + g(A \cap B)$.
3. **R1 Nit 1 (`PROOF.md` Theorem A, Step 2, L70):** Fixed — `$2^B < 2 e_2$` changed to `$2^B \le 2 e_2$` (holding at $e_2 = 1$).
4. **R1 Nit 2 (`PROOF.md` Theorem B, Step 4, `PassRight`, L250):** Fixed — explicitly states that $r_i$ in `EnsureGapAfter(i + 1, r_i + 5)` denotes the updated post-loop base (when $r_{i+1} = r_i + 1$) and that `EnsureGapAfter` modifies only indices $\ge i + 2$ while $\max I_i = r_i < r_i + 1 = \min I_{i+1}$ preserves strict separation of all bystander intervals.
5. **R1 Nit 3 (`verify.py` L989):** Fixed — comment corrected from `8` to `4` non-isomorphic graphs on 3 vertices.

---

## 3. Section-by-Section Proof Verification Summary

- **Preliminaries & Lemma 1:** NP membership, non-redundancy, `min(cost(A), cost(B))`, and dyadic Kraft/Gibbs rigidity all checked line-by-line — sound.
- **Theorem A — Graph-Constrained BIP (strongly NP-complete, from Vertex Cover):** Normalization (`s = max(0, n_0 - 2k_0)`, $K_3$/$K_2$/isolated padding to $m = 2^A - 2, k = 2^{A-1} - 1$, $Y$ padding to $2^B$), weight sum $W = 2^{A+B+3}$, `Bisect` hub routine, exact leaf depths ($d_{h_i}=2, d_{g_i}=3, d_x=A+2, d_{r_i}=d_d=A+3, d_y=A+B+3$), and reverse Cases 1–3 mod $2^{B+1}$ all verified — sound.
- **Theorem B — Cost-Function-Constrained BIP (NP-complete, from 3-SAT, $C(1)=M, C(k\ge 2)=M+1$):**
  - Eq. (1)–(2), Lemma 2.1 exact coefficients ($\alpha_s$, $C_{\mathrm{const}}$), and Lemma 2.2 bounds ($W_0, M, K, B^*, K_z, W_{\mathrm{tot}} > \frac{1}{2} W_0 2^H$, including $H = 1$) independently verified — sound.
  - Lemma 2.3 (all 4 bystander cases) and Lemma 2.4 (all 9 primitive gadgets, `b_max` pre-step window bounds, and all 8 `CheckNAND` outcomes) verified analytically and computationally — sound.
  - Step 4 (`EnsureGapAfter` shift bound $T_j - r_j \le (\mathrm{target} - r_{\mathrm{idx}+1}) + 2p$, all macro-ops, 3-SAT clause indexing, peak register count $p \le n_0 + 10 \le n_0 + 12$ and $I_t \le n_0 + 11 \le n_0 + 13$, polynomial bounds $R_{\max} = O(m_0 n_0^3)$, $H = O(m_0^2 n_0^5)$, $N = O(m_0^2 n_0^6)$) all verified — sound.
- **Theorem C — Submodular-Constrained BIP (strongly NP-complete, from Partition into Triangles, uniform $P$, explicit $C_{\mathrm{sub}}$):** Monotonicity and submodularity (now with all 4 cases of truncation proved), $g$-values on $|S| \in \{0,1,2,3,\ge 4\}$, forward tree cost $= K$, and reverse Step 3(1)–(3) ($3rn + 5\cdot 2^r < n^2$ for all $r \ge 1$, $c = a$, size-4 forced $(2,2)$ split, $S_L = 2rn + 5\cdot 2^r + 4a$, disjoint triangle extraction) all verified — sound.

---

## 4. Exact Verification Command and Raw Output

- **Command:** `.venv/bin/python -B -W error -u targets/karbasi-zadimoghaddam-stacs2013.550-constrained-bip/verify.py`
- **Exit status:** `0`
- **Raw stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=12565 floats=0 divs=0
  V1_OK(dp_n11=PASS,raw_A3B3=5,padded_trees=20)
  V2_OK(gadgets=9,bystanders=PASS,brute_dp=4,id_trials=100,sat_compiled=4,total_steps=57996)
  V3_OK(dp_n6=4,submod_n12=5000,tree_n12=PASS,size_dp_r1_4=PASS)
  PASS | ALL_CHECKS_PASSED
  ```
- **Independent adversarial checks executed by `@audit-1`:**
  - Verified exact `CheckNAND` $s_6$ condition (`ok == (b == 0 and c == 0)`) and max pre-step elements across all 9 gadgets (`Inc:2, IncK:1, Del:1, Assert1:1, Copy:4<=5, CopyK:3<=4, Choose:3<=4, Pass:3<=4, CheckNAND:6<=6`).
  - Compiled and exhaustively simulated 3-variable 3-SAT instances (`SAT-3var`: `H=20227, max_p=13<=15, max_I=14<=16, sat=True`; `UNSAT-3var`: `H=45987, max_p=13<=15, max_I=14<=16, sat=False`).
  - Reconstructed explicit witness tree on compiled 1-var SAT profile (`H=4703, N=42189, bitlen(M)=9466`) confirming exact `cost_tree == K` and all Lemma 2.2 inequalities in exact integer arithmetic.
