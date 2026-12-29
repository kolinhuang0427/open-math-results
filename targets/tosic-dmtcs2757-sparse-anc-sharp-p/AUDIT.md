# Blind Adversarial Audit Report: `tosic-dmtcs2757-sparse-anc-sharp-p`

- **Auditor:** `n2-audit-3` (temporary blind Neon auditor, `gemini-4-neon-2-high`; `notes/` not consulted)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** *(0 blocking defects; both Theorem A and Theorem B are mathematically sound and independently verified, with 9 minor non-blocking nits and an ECCC-503 age-verification residual flagged clearly below for Gate 3.)*
- **Label:** `"written proof, internally audited"`
- **Blocking defects:** **None**

---

## 1. Audited Artifact SHA-256 Hashes

- `targets/tosic-dmtcs2757-sparse-anc-sharp-p/TARGET.md` (41 lines):
  `d238eafb45d25d13447f45c1371586194f13a15e58b68461396604ca6b24bc35`
- `targets/tosic-dmtcs2757-sparse-anc-sharp-p/PROOF.md` (356 lines):
  `a9e5de128b55b1e25884ce6078946099e9768f0b11081997a699415d81d5496e`
- `targets/tosic-dmtcs2757-sparse-anc-sharp-p/verify.py` (939 lines):
  `e30a908f97f565a5c64e03a762b6f35e019621cfa625a57b128171a63c3b79b7`

Primary source independently fetched to scratch and verified verbatim (all 20 pages inspected as rendered `page_image` + `page_text`):
- `DMTCS proc. AL` (*Automata 2010*, pp. 125–144, `https://dmtcs.episciences.org/2757/pdf`, `DOI:10.46298/dmtcs.2757`, 20 pp.):
  `96e0fdfec0783613757de4bb9f9d902b265412f98b0d43395e77eff78aafe624`
- `ECCC TR06-159` (`https://eccc.weizmann.ac.il/report/2006/159/`): **HTTP 503** during this audit (*"Temporarily unavailable"*); could not be downloaded or inspected directly (see §6 Nit 1 and §7).

---

## 2. Verbatim Primary-Source & Definition Fidelity

1. **Open problem (`DMTCS proc. AL`, 2010, printed p. 139 / PDF p. 15):**
   Exact verbatim match with `PROOF.md` L10–12 and `TARGET.md` L19:
   > *"In fact, the results in [8] imply that, given two arbitrary configurations $\mathcal{C}$ and $\mathcal{C}'$ of a monotone Boolean SDS or SyDS, determining whether $\mathcal{C}'$ is an ancestor of $\mathcal{C}$ (alternatively, whether $\mathcal{C}$ is reachable from $\mathcal{C}'$) is, in general, **PSPACE**-complete.*
   >
   > *The implication of the results in [8] for the complexity of counting ancestors of an arbitrary configuration of a monotone Boolean S(y)DS or a discrete Hopfield network with a nonnegative and symmetric weight matrix is that the problem `#ANC` need not be in the class **#P**. In particular, it is an open problem whether `#ANC` $\in$ **#P** under the sparseness restrictions as in our three main results earlier in this paper. Therefore, all we can offer at this stage is a more conservative characterization of the complexity of `#ANC` in comparison to the complexity of `#FP` and `#PRED` – hence the **#P**-hardness, rather than **#P**-completeness, statements about the problem `#ANC` in Corollaries 4.1 and 4.2."*
2. **Definitions & cited theorems:**
   - **Def. 2.1–2.3** (pp. 126–127), **Def. 2.4–2.10** (pp. 128–129): SDS $(G, F, \Pi)$ on connected undirected simple graph $G$, SyDS $(G, F)$, DHN on $\{-1, +1\}^n$ with $\mathrm{sgn}(0) = +1$, ancestor ($t \ge 1$ with $F_S^t(C') = C$), and `#P` match `PROOF.md` §1 accurately.
   - **Theorem 4.2** (p. 134): All five bullets match `PROOF.md` L15. Confirmed symmetry $w_{ij} = w_{ji}$ is **not** listed in Theorem 4.2's bullets (whereas Tošić remarks via eq. (3), p. 135, that his reduction can be made symmetric). Confirmed Tošić's own proof (pp. 135–136) uses `AND` with 1, 2, or 3 neighbors (before noting Greenhill [27] gives 3-regularity) and counts it together with eq. (2) as *"only two different monotone linear threshold functions"*.
   - **Theorem 4.3** (p. 137) and **Theorem 4.4** (p. 138): Match `PROOF.md` L16–17 verbatim.
   - **Corollaries 4.1 & 4.2** (pp. 137, 139): Match, except Corollary 4.2 is explicitly stated/proved for **parallel** simple DHNs (see §6 Nit 2).
   - **Crossref check (`10.46298/dmtcs.2757`):** Confirms title, journal *DMTCS*, online year `2010`, `is-referenced-by-count: 7`.

---

## 3. Independent Mathematical Audit

### 3.1 Theorem A (`#ANC ∈ #P`, `#P`-complete for symmetric classes — §3) — **VALID**
- **§3.1 Exact integerization:** For symmetric $w_{ij} \in \{0, 1, 2\}$ and $h_i \in \mathbb{R}$, $\sigma_i(x) \in \mathbb{Z} \cap [-S_{\max}, S_{\max}]$ satisfies $\sigma_i(x) \ge h_i \iff \sigma_i(x) \ge \lceil h_i \rceil \iff 2\sigma_i(x) - (2\lceil h_i \rceil - 1) > 0$. Setting $\tilde{w}_{ij} = 2w_{ij}$ and $\tilde{h}_i = \mathrm{clamp}(2\lceil h_i \rceil - 1, \pm H_{\max})$ with $H_{\max} = 2S_{\max} + 1$ preserves the exact threshold function on $\{-1, +1\}^n$ (both clamping regimes checked) and makes $s_i(x) = \sum_j \tilde{w}_{ij} x_j - \tilde{h}_i$ odd, hence $|s_i(x)| \ge 1$.
- **§3.2 Parallel bound:** With $E_{\mathrm{par}}(x, y) = -\sum_{i,j} \tilde{w}_{ij} x_i y_j + \sum_i \tilde{h}_i(x_i + y_i)$ and $\tilde{w}_{ij} = \tilde{w}_{ji}$, index swap yields $E_{\mathrm{par}}(x^{t+1}, x^{t+2}) - E_{\mathrm{par}}(x^t, x^{t+1}) = -\sum_i (x_i^{t+2} - x_i^t) s_i(x^{t+1}) \le -2$ whenever $x^{t+2} \neq x^t$. Since $|E_{\mathrm{par}}| \le (2S_{\max} + 2H_{\max})n =: T_{\mathrm{par}}(n)$, there exists $t^* \le T_{\mathrm{par}}(n)$ with $x^{t^*+2} = x^{t^*}$. Verified $\{x^t : t \ge 1\} = \{x^1, \dots, x^{T_{\mathrm{par}}(n)+1}\}$ including the edge case $t^* = 0$ (since $n \ge 1 \implies T_{\mathrm{par}}(n) \ge 2 \implies x^2$ is included). Constants: $S_{\max} \le 7 \implies H_{\max} = 15 \implies 44n$ (Thm. 4.3); $S_{\max} \le 8 \implies H_{\max} = 17 \implies 50n$ (Thm. 4.4). **Airtight.**
- **§3.3 Fixed-permutation SDS bound:** With $E_{\mathrm{seq}}(x) = -\sum_{i,j} \tilde{w}_{ij} x_i x_j + 2\sum_i \tilde{h}_i x_i$, flipping $i$ gives $\Delta E_{\mathrm{seq}} = -4|s_i(x)| - 4\tilde{w}_{ii} \le -4$ (for both $w_{ii} = 1$ and $w_{ii} = 0$). Since $|E_{\mathrm{seq}}| \le 2(S_{\max} + H_{\max})n$, at most $T_{\mathrm{seq}}(n) = (S_{\max} + H_{\max})n$ non-stationary sweeps occur ($22n$ for Thm. 4.3, $25n$ for Thm. 4.4), so $\{F_S^t(x^0) : t \ge 1\} = \{x^1, \dots, x^{T_{\mathrm{seq}}(n)+1}\}$. **Airtight.**
- **§3.4 Symmetric Theorem 4.2 (binary-encoded weights):** With $w_{ii} = 1$, $\le 2$ positive integer weights per rule, and $\le 2$ rules, all positive weights lie in $\{1, a, b\}$ ($1 \le a \le b$). The finite arrangement $\mathcal{H} = \{k_0 + k_1 a + k_2 b = 0 : k_r \in \{-4, \dots, 4\}\}$ cuts $\{1 \le a \le b\}$ into $O(1)$ sign-vector cells; picking a minimum-sum positive integer pair $(a', b')$ per integer-populated cell yields $W_0 = O(1)$ preserving all subset-sum comparisons of size $\le 4$ and symmetry, hence identical Boolean functions via $T'_i$ and $\{0,1\} \to \{-1,+1\}$ conversion (and even if each vertex chose its own distinct weight $a_i > 1$, every connected component of weight-$>1$ edges shares a single $a_t$ since $w_{ii}=1$, so replacing $a_t$ by $\min(a_t, 5)$ works too). **Airtight.**
- **§3.5 `#P` membership & `#P`-completeness:** Guessing $C'$ and simulating $T(n) + 1 = O(n)$ steps places `#ANC ∈ #P` (for standard finitely encoded rational/comparable thresholds, per L68). Combined with Corollaries 4.1–4.2 (noting Thm. 4.4 fixed-perm SDS hardness holds with $\Pi = (C_1, \dots, C_m, x_1, \dots, x_n)$), `#ANC` is `#P`-complete.

### 3.2 Theorem B (`PSPACE`/`FPSPACE`-completeness for non-symmetric Theorem 4.2 — §4) — **VALID**
- **§4.1 Rules & degree bounds:** Both `OR` ($T=2$, $|\mathrm{in}| \in \{1, 2\}$) and `AND` ($T=4$, $|\mathrm{in}| = 2$) have $w_{ii} = 1$, active neighbor weight $2$, outgoing neighbor weight $0$, and correctly compute `COPY`/`OR`/`AND` independently of $s_i \in \{0, 1\}$. Positive integer weights are $\{1, 2\}$.
- **§4.2 Lemma 1 (zero-leak dual-rail `Toffoli` & `CNOT`):** Every backward step $f_4^{-1}, (f_4 \circ f_3)^{-1}, (f_4 \circ f_3 \circ f_2)^{-1}, (f_4 \circ f_3 \circ f_2 \circ f_1)^{-1}$ verified by hand and exhaustively over $\{0,1\}^4 / \{0,1\}^6 / \{0,1\}^8$ (including all invalid pairs $(0,0), (1,1)$): exact sizes `[3, 2, 2, 1]` for both `Toffoli` and `CNOT`, with unique valid dual-rail $L_0$ preimage matching the inverse gate. `NOT`/`SWAP`/`COPY` are layerwise bijections (`[1, 1, 1, 1]`). **Airtight.**
- **§4.3 Reversible `QBF` circuit $C_\Phi$:** Induction on $m - j$ confirms Step 1 cleanly XORs $\mathrm{val}(\Phi)$ into `b` and restores `a[1..m] = b_arr[1..m] = 0^m` over $\tau = 0, \dots, 8^m - 1$ (no-op at $\tau = 8^m - 1$). Step 2's 5 pre-conditions $e_1, \dots, e_5$ and 5 post-conditions $p_1, \dots, p_5$ are pairwise disjoint and each $e_i$-region maps bijectively onto the $p_i$-region, leaving the two remaining regions fixed and uncomputing `work` back to $0$ on all states. Exact orbit lengths of $u_0 = (0, 0, 1, 0, 0^m, 0^m, 0)$: $8^m + 1$ when $\mathrm{val}(\Phi) = 0$, and $2 \cdot 8^m + 2^k + 1 = 10 \cdot 8^m + 1$ when $\mathrm{val}(\Phi) = 1$ (with $k = 3m + 3$), and $u_1 = (0, 1, 0, 1, 0^m, 0^m, 0)$ lies on $u_0$'s orbit iff $\mathrm{val}(\Phi) = 1$ (with explicit polytime-computable inverses $C_\Phi^{-1}(u_0) = (0,0,1,1,0^m,0^m,0)$ and $C_\Phi^{-1}(u_1) = (0,0,0,1,0^m,0^m,0)$). Every `Toffoli`/`CNOT` connects both rails of all participating wires, and $D = 4(2R_0 + 1) \ge 12 \ge 3$ ensures the wrapped graph is simple and connected (with no unallocated `work` wires and $m \ge 1$). **Airtight.**
- **§4.4 Case 1 (`SDS`, $\Pi = (L_0, \dots, L_{D-1})$):** Interleaving `COPY` rounds ensures $\deg_G \le 3$ at every boundary and $g_{R-1} = h_{R-1} = 0$. Since layers are independent sets, internal ordering of each $L_r$ in $\Pi$ is immaterial. Exact cycle length $|\mathcal{C}| = L_{\mathrm{cyc}}(\Phi)$; for each $u \in \mathcal{C}$, $F_S^{-1}(u) = \{0,1\}^{|L_0|+\dots+|L_{D-2}|} \times f_D^{-1}(x_0)$ has size $2^{|L_0|+\dots+|L_{D-2}|}$; every $y \in F_S^{-1}(u) \setminus \mathcal{C}$ is a Garden of Eden by repeated Lemma 1. Hence $\#\mathrm{ANC} = L_{\mathrm{cyc}}(\Phi) \cdot 2^{|L_0|+\dots+|L_{D-2}|}$. **Airtight.**
- **§4.4 Case 2 (`SYDS` + $D$-node `COPY` tag ring):** Coherent trajectory $x_r(t) = L_r(u^{(\lfloor (t-r)/D \rfloor)})$ satisfies $f_r(x_{r-1}(t)) = x_r(t+1)$ for all $r$ and has exact cycle length $D \cdot L_{\mathrm{cyc}}(\Phi)$ (enforced by the tag ring). For any $u \in \mathcal{C}$ and $t \ge 4$, tracing $x_r$ ($r = 4j + s_{\text{end}}$) back $s_{\text{end}} \le 3$ steps to $L_{4j}$ yields a unique valid state because the preimage is contained in the singleton $(f_4 \circ \dots \circ f_1)^{-1}(f_4 \circ \dots \circ f_{s_{\text{end}}+1}(x_r))$; full rounds preserve uniqueness by Lemma 1; the bijection $r \mapsto (r - t) \bmod D = 4j' + s$ hits every $(j', s) \in \{0,\dots,R-1\} \times \{0,1,2,3\}$ once, yielding $|F^{-t}(u)| = 12^{G_{\mathrm{tot}} + H_{\mathrm{tot}}}$ for all $t \ge 4$. Telescoping gives $|\mathrm{First}(u, t)| = 0$ for $t \ge 5$ and $\#\mathrm{ANC} = D \cdot L_{\mathrm{cyc}}(\Phi) \cdot 12^{G_{\mathrm{tot}} + H_{\mathrm{tot}}}$. **Airtight.**
- **§4.5 Complexity consequences:** $A(\Phi) = (8^m + 1)K(\Phi)$, $B(\Phi) = 9 \cdot 8^m \cdot K(\Phi) > 0$. Verified `ANC` is `PSPACE`-complete, `#ANC ∈ FPSPACE`, `FP^{#ANC} = FPSPACE` (Cook/Turing completeness), `#ANC ≥ M` is `PSPACE`-complete, and `#ANC ∈ #P` implies $g(\Phi) = \#\mathrm{ANC}(S_\Phi, C_0) - A(\Phi) \in \mathrm{GapP}$ with $g(\Phi) = 0 \iff \Phi \notin \mathrm{QBF}$, giving $\mathrm{PSPACE} = \mathrm{coPSPACE} \subseteq \mathrm{C_=P} \cap \mathrm{coC_=P} \subseteq \mathrm{PP} \subseteq \mathrm{PSPACE}$. **Airtight.**

---

## 4. Script Verification (`verify.py`)

- **Command executed:**
  ```
  .venv/bin/python -B -W error -u targets/tosic-dmtcs2757-sparse-anc-sharp-p/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```
  ALL_CHECKS_PASSED
  ```

---

## 5. Independent Clean-Room Sanity Checks

A fresh script (`scratch/audit_tosic_cleanroom.py`, zero code reused from `verify.py`) was run with `.venv/bin/python -B -W error -u`:
- **Exit code:** `0`
- **Verbatim stdout:**
  ```
  EXT_AST_AUDIT: {'nodes': 9010, 'imports': ['ast', 'sys'], 'augassigns': [], 'banned_calls': [], 'bad_consts': [], 'unused_funcs': ['cnot_l4', 'double_pow2', 'f_sds', 'f_syds', 'int_to_bits']}
  THEOREM_A_CLEAN_OK (S_max=7,8, n=1, 300 random nets, len_forms=309, cells_le29=80)
  LEMMA1_AND_TOF_CNOT_OK (L322 uniqueness + Toffoli+CNOT R=2 D=8 prod=144 for t=4..10)
  FULL_BRUTEFORCE_SDS_SYDS_TAGRING_OK (16384 SDS + 131072 SYDS states)
  GATE_LEVEL_C_PHI_M1_OK (all 8 QBFs x 1024 states, zero dirty ancilla, exact bijections & cycles)
  QBF_M3_REVERSIBLE_OK (80 random 3-var QBFs)
  ALL_TOSIC_CLEANROOM_PASSED
  ```
- **Notes on clean-room coverage:**
  - External AST audit confirms `imports == ['ast', 'sys']`, zero `AugAssign`, zero `float`/`complex` constants, and zero banned calls (`cnot_l4`, `f_sds`, `f_syds` are passed as first-class function values; only `double_pow2` and `int_to_bits` are genuinely unused).
  - Tested tight $S_{\max} = 7$ ($K_4$ with $w_{ii}=1$, off-diag $2$), tight $S_{\max} = 8$ ($K_5$ with $w_{ii}=0$, off-diag $2$), $n = 1$ edge cases, and 300 random Thm. 4.3/4.4 networks with rational/tie/clamped thresholds, confirming exact equality between bounded orbits $\{x^1, \dots, x^{T(n)+1}\}$ and full true orbits.
  - Verified the §3.2/§3.4 subset-sum arrangement on 309 distinct forms, 80 integer cells up to $b \le 29$, 200 random huge-weight pairs up to $10^{40}$, and the single-component $\min(a, 5)$ equivalence.
  - Verified `PROOF.md` L322 intermediate-layer uniqueness for `Toffoli` and the `R = 2, D = 8` `Toffoli + CNOT(2, 0)` lane-level telescoping sum (`prod == 144` for $t = 4..10$).
  - Verified full-state brute-force `#ANC` on a 3-layer dual-rail `CNOT` + `COPY` system for `SDS` ($2^{14} = 16{,}384$ states) and `SYDS` with a 3-node `COPY` tag ring ($2^{17} = 131{,}072$ states).
  - Synthesized a literal `Toffoli + CNOT + NOT` gate-level circuit for $m = 1$ $C_\Phi$ (with clean `0`-ancilla `work` bits and interleaved carry uncomputation), checking all $8 \times 1{,}024 = 8{,}192$ `(QBF, state)` pairs: zero dirty ancillas, exact bijection on all $1{,}024$ states, exact cycle lengths ($9$ vs. $25$), reachability of $u_1$, and exact preimages $C_\Phi^{-1}(u_0), C_\Phi^{-1}(u_1)$.

---

## 6. Minor Non-Blocking Nits

1. **ECCC `TR06-159` relationship & availability (`TARGET.md` L16):** `TARGET.md` says `DMTCS proc. AL` (2010) is *"expanding ECCC TR06-159"*, whereas `DMTCS` 2010 p. 140 refers to `TR06-159` [63] as *"the extended technical report [63]"* (so `DMTCS` 2010 is the workshop companion of the extended 2006 report). Also, because `eccc.weizmann.ac.il` returned HTTP 503 during this audit, the presence of the exact `#ANC ∈ #P` open-problem sentence in `TR06-159` (Oct 3, 2006, 20.2 yr) could not be confirmed directly (only in `DMTCS` 2010, ~16.5 yr). Gate 3 should confirm `TR06-159` when ECCC recovers if the 20.2 yr age is cited.
2. **Corollary 4.2 SDS `#P`-hardness (`PROOF.md` L32, L354):** `DMTCS` 2010 Corollary 4.2 (p. 139) is proved only for *parallel* simple DHNs. `#P`-hardness for *fixed-permutation SDS* under Theorem 4.4 is indeed true (by taking $\Pi = (C_1, \dots, C_m, x_1, \dots, x_n)$ in the Theorem 4.4 construction, so only $\{(x_{\mathrm{sat}}, (+1)^m)\}$ reach $(+1)^{n+m}$), and deserves a 1-sentence note.
3. **`verify.py` docstring mismatch (L27–28):** States *"2-round (R=2, D=8) lane-level telescoping sum for Toffoli+Toffoli and Toffoli+CNOT confirming |F^{-t}(u)| = 144 for t = 4..8"*, whereas L863–923 actually checks `Toffoli+Toffoli` (`R=2, D=8`) and 1-round `CNOT` (`R=1, D=4`), not `Toffoli+CNOT` (confirmed in our clean-room script above). (`PROOF.md` does not repeat this docstring claim.)
4. **`verify.py` comment state-count typos (L523, L584):** L523 writes `(1024 states)` for $8 \cdot 8 \cdot 2 \cdot 2 = 256$ states; L584 writes `2048 states` for $2^3 \cdot 2 \cdot 2 \cdot 2^3 \cdot 2 \cdot 2 = 1024$ states.
5. **`verify.py` minor hygiene:** Unused helpers `double_pow2` (L70–74) and `int_to_bits` (L77–91); `ast_self_audit` omits `AugAssign`, `complex`, and `eval/exec/compile/__import__` and uses an import denylist (externally verified clean); stdout prints only `ALL_CHECKS_PASSED` with no check/node counts; `W43`/`W44` test graphs have max row sums $6$ and $7$ rather than tight $S_{\max} = 7, 8$ (verified in clean-room script); `TARGET.md` omits `PROOF.md`/`verify.py` SHA-256 hashes and verification receipt.
6. **Controlled-increment uncomputation wording (`PROOF.md` L247):** Writing *"uses standard ripple-carry prefix `Toffoli`s into `work`, flips $x_i$ from high to low, and uncomputes `work`"* is slightly imprecise: carry $d_i$ must be uncomputed before flipping $x_{i-1}$ (interleaved high-to-low) or conditioned on $\neg x_{i-1}$ afterward.
7. **Polytime $u^{(-1)}$ & minor index/justification ellipses (`PROOF.md` L307, L311, L320, L322):** Note explicitly that $u^{(-1)} = C_\Phi^{-1}(u_0) = (0,0,1,1,0^m,0^m,0)$ and $C_\Phi^{-1}(u_1) = (0,0,0,1,0^m,0^m,0)$ are computable in polynomial time (making $C_0, C_1$ polytime constructible); note $f_0 := f_D$ in L320; in L322, state the 1-line subset-of-singleton justification $(f_s \circ \dots \circ f_1)^{-1}(x_r) \subseteq (f_4 \circ \dots \circ f_1)^{-1}(y)$ ($|{\cdot}| = 1$). Also explicitly assume $m \ge 1$ (padding a dummy quantifier if $m = 0$) and allocate no unused `work` wires.
8. **`verify.py` L492–627 coverage vs. gate level:** `verify.py` tests `m=2` `eval_qbf_reversible` and `m=1` coupled step at the functional level (not literal `Toffoli`/`CNOT` gates; covered in our clean-room script).
9. **Dedicated Non-Claims section:** Neither `PROOF.md` nor `TARGET.md` has a standalone Non-Claims block (summarized in §7 below).

---

## 7. Scope, Non-Claims & Residuals

- **Theorem B rule & edge conventions:**
  - *Variable-arity rule family:* Matches Tošić's Theorem 4.2 proof convention (pp. 135–136) by counting 1-input `OR` (`COPY`) and 2-input `OR` as one parameterized rule alongside 2-input `AND`. Under a stricter convention counting distinct fixed-arity Boolean functions (up to dummy zero-weight inputs), Theorem B uses **three** functions (`COPY`, `2-OR`, `2-AND`), and the strict 2-function fixed-arity non-symmetric case is **not** claimed.
  - *Zero-weight edges / `SYDS` bridge:* Directed wires have $w_{ji} = 2, w_{ij} = 0$, and the single `SYDS` tag-ring bridge has $w_{uv} = w_{vu} = 0$ (valid in Def. 2.1's S(y)DS model, where $G$ may contain edges on which incident local functions have weight $0$). A bridge-free `SYDS` with $w_{uv} + w_{vu} > 0$ on every edge of $G$ (and symmetric-weight graphs with $w_{ij} = w_{ji}$, which are handled by Theorem A) is **not** claimed.
  - *Memory weight $w_{ii} = 1$:* Satisfied literally in Theorem B, though the local update functions are independent of $s_i$ (inessential self-input) because neighbor weights are $2$ and thresholds are even.
- **Arbitrary-schedule asynchronous DHNs:** Not deterministic under Def. 2.7; as noted in `PROOF.md` L33, reachability-based ancestor counting lies in $\#\cdot\mathrm{NP}$ via the $O(n)$-flip bound, not claimed to be in `#P`.
- **Real thresholds:** Theorem A assumes standard finitely encoded thresholds (e.g., rationals/decimals) supporting polynomial-time comparison with integers in $[-S_{\max}, S_{\max}+1]$ (uncomputable reals excluded).
- **Approximate counting & average-case complexity:** Not addressed (separate open questions in `DMTCS` 2010 §5, p. 140).
- **Context on prior art (for Gate 3):** Theorem A builds on the classical Goles–Fogelman–Pellegrin (1985) Lyapunov functional (and note Barrett et al. [8], *TCS* 2003, studied polynomial-time reachability for symmetric threshold SDSs with bounded weights); spot searches found no prior paper stating the `#ANC ∈ #P` / `FPSPACE`-completeness dichotomy for Tošić's Theorems 4.2–4.4. Full Gate 3 novelty verification (and checking `ECCC TR06-159` once ECCC recovers from HTTP 503) remains with the watchers.
- **Formalization:** Written proof audited internally with pure-stdlib Python verification; not mechanized in a proof assistant and not external peer review.
