# Independent Adversarial Audit: `targets/alexeev-1102.0072-nonabelian-grouptensor/`

- **Auditor:** `audit-1` (independent Pro adversarial audit; no author commentary/notes consulted)
- **Date (UTC):** `2026-11-29`
- **Pass:** **Pass 2 (Re-audit after `@attack-1` Theorem 4A repairs & `@check-1` Pass-2 re-check)**
- **Target:** §6.2 / CCC §4.2 Open Question of Boris Alexeev, Michael A. Forbes, and Jacob Tsimerman, *"Tensor Rank: Some Lower and Upper Bounds"*, `arXiv:1102.0072v1` (2011; *IEEE CCC 2011*, pp. 283–291, `10.1109/CCC.2011.28`), `tensor-rank.arXiv.tex` L263–269 & L878–883.
- **Artifacts Inspected:** Primary source `tools/.arxiv_cache/eprint/1102.0072/tensor-rank.arXiv.tex` (§3, §4, §6.2); updated `TARGET.md`; updated `PROOF.md`; updated `verify.py`; `notes/check-check-1.md`; `notes/novelty-gate2-watch-6.md`.
- **Verdict:** **PASS (Pass 2)**

---

## 1. Resolution of All Pass-1 Blocking Defects

All three Theorem 4A defects and the Gate 2 requirement from Pass 1 are completely resolved and independently verified:

1. **Pass-1 Defect 1 ($A_n$ threshold at `PROOF.md` L357–364) — RESOLVED:**
   - Replaced the false $n \ge 10$ claim with an exact inductive proof for **$n \ge 23$**: base case $F(23)^4 = 73008^4 \cdot 64 \le 23!/2$ and step $\big((\frac{13}{12})^2 \cdot \frac{11}{10}\big)^4 = (\frac{1859}{1440})^4 < 24 \le n+1$ (verified: $\frac{5(n+1)^2}{5n^2} < 2$ and $\frac{2n}{n^2-n+1} \le \frac{46}{507} < \frac{1}{10}$ for all $n \ge 23$), giving $\operatorname{rank}_{\mathbb{F}}(T_{A_n}^3) \le |A_n|^{7/4} < |A_n|^{207/104}$ for all $n \ge 23$.
   - Covered $5 \le n \le 22$ explicitly via $V_4 \le A_5$ ($4^{26} \ge 60$) and disjoint $3$-cycles $C_3^{\lfloor n/3 \rfloor} \le A_n$ ($3^{26\lfloor n/3 \rfloor} \ge n!/2$ for all $6 \le n \le 22$), yielding $\operatorname{rank}_{\mathbb{F}}(T_{A_n}^3) \le |A_n|^{207/104}$ for **all** $n \ge 5$ without exceptions.
2. **Pass-1 Defect 2 (Uniform Theorem 4A constants at `PROOF.md` L346–352, L389–392) — RESOLVED:**
   - Theorem 4A now establishes uniformly for **every** finite simple group $S$ and **every** field $\mathbb{F}$:
     - $\operatorname{rank}_{\mathbb{F}}(T_S^3) \le |S|^{207/104}$ (no $C_0$ exception!), and
     - $\operatorname{rank}_{\mathbb{F}}(T_S^d) \le |S|^{(1 - 1/250) d}$ for **all** $d \ge 6$ (follows from Lemma 1.3(2): even $d \ge 6$ gives $|S|^{(207/208) d} < |S|^{(249/250) d}$; odd $d \ge 7$ satisfies $\frac{1}{208} + \frac{207}{208} d \le \frac{249}{250} d \iff d \ge \frac{125}{21} \approx 5.95$, exact integer check $1450 \cdot 250 = 362{,}500 < 362{,}544 = 249 \cdot 7 \cdot 208$).
   - All **26 sporadic simple groups** are rigorously verified via Lemma 1.4's Sylow–Miller bound ($p^e \mid |S| \implies \exists$ abelian $A \le S$ of order $p^a$ with $a + a^2 \ge e$). Independently cross-checked all 26 exact ATLAS orders (including $M$, $B$, $\mathrm{Fi}_{24}'$, $J_4$, $\mathrm{Co}_1$, $\mathrm{Fi}_{23}$, $\mathrm{Th}$, $\mathrm{Ly}$, $\mathrm{HN}$) and verified $|A|^{26} \ge |S|$ for every single sporadic group (e.g., $13^3 \mid |M| \implies a \ge 2 \implies 169^{26} > |M|$; $3^{13} \mid |B| \implies a \ge 4 \implies 81^{26} > |B|$).
3. **Pass-1 Defect 3 (Tits group ${}^2 F_4(2)'$ at `PROOF.md` L386 & `verify.py` L1060–1064) — RESOLVED:**
   - Elementary $1/26$ bound now uses simply any nontrivial abelian subgroup $|A| \ge 2$ ($2^{26} = 67{,}108{,}864 > 17{,}971{,}200 = |{}^2 F_4(2)'|$), and the parenthetical Vdovin remark now uses the elementary index-$2$ intersection bound $|A \cap {}^2 F_4(2)'| \ge 16$ ($16^{62} > 17{,}971{,}200^9$).
4. **Pass-1 Minor Wording Nit (`PROOF.md` L311–313) & Gate 2 Receipt — RESOLVED:**
   - `L311–313` now cleanly defines $E_{\lambda, T}$ as an ordered product in $\mathcal{H}_\alpha(S_n)$ and evaluates $\Phi_\alpha$ diagonally via Step 1.
   - Gate 2 receipt `notes/novelty-gate2-watch-6.md` (`PASS`) is present and verified.

---

## 2. Full Proof Audit Summary (All Sections Verified)

1. **Statement Faithfulness:** Verbatim match to `arXiv:1102.0072v1` (`tensor-rank.arXiv.tex` L263–269, L331–354, L634–639, L878–883). Transparent scope statement at `PROOF.md` §2 (`L60–62`) explicitly notes that uniform constant-exponent saving $|P|^{(1-\varepsilon)d}$ simultaneously in $|P|, d$ for arbitrary wild unbounded-class $p$-groups remains open.
2. **Preliminaries (`Lemmas 0.1–0.2`):** Restriction, direct-product submultiplicativity, and `lem:changefields` field-transfer proof (`L76–84`) verified exact.
3. **Theorem 1 (`Lemmas 1.1–1.4`, `L88–201`):** Field-independent $M(n) \le n^{7/4}$ over $\mathbb{Z}$ (Montgomery 6-mult degree-2 identity + Karatsuba + exact Taylor/integer inequalities), non-normal subgroup coset reduction $[G:H]^2 \operatorname{rank}_{\mathbb{F}}(T_H^3)$, characteristic-free pairwise contraction $\operatorname{rank}_{\mathbb{F}}(T_G^{2m}) \le R_3^m$, and CFSG-free elementary Cauchy–Sylow–Miller bound $|A| \ge \frac{\log_2 n}{2(\log_2 \log_2 n)^2}$ ($n \ge 16$) all verified line-by-line.
4. **Theorem 2 (`L205–225`):** Maschke + Artin–Wedderburn + Wedderburn's Little Theorem + trace nondegeneracy + Vandermonde interpolation over $\mathbb{F}_{q^r}$ + Lemma 0.2 verified exact for all $\operatorname{char}(\mathbb{F}_q) \nmid |G|$.
5. **Theorem 3 (`Lemmas 3.1–3.3`, `L229–338` — Iwahori–Hecke Deformation + Interpolation for $S_n, A_n$):** Norton left/right commutation $L_i R_j = R_j L_i$, free $\mathbb{F}[q]$-basis $\{T_w\}$, $q$-degree $\le (d-1)\binom{n}{2}$, Young's seminormal form across all 4 skew-diagram orbit types ($\dim W \in \{1,2,3,6\}$), Jucys–Murphy content-tuple separation, SYT graph connectivity, arbitrary-characteristic matrix trace nondegeneracy $(C, X) \mapsto \operatorname{Tr}(CX)$, and Lagrange interpolation at $q = 1$ all verified exact.
6. **Theorem 4A (`L344–392`):** Cyclic groups, $A_n$ ($n \ge 23$ and $5 \le n \le 22$), all 16 finite simple Lie-type families (all 7 twisted order bounds $|S| < q^{\dim G}$, classical blocks including ${}^2 A_r$ odd-$m$ in all characteristics, $B_r$ odd-char in $\Omega_{2r+1}(q)$, $D_r/{}^2 D_r$ Dickson invariant 0 in char 2, $\sigma$-invariant sum-free root subsets for ${}^2 E_6/{}^3 D_4$, Suzuki/Ree $Z(U)$, Tits group), and all 26 sporadic simple groups all verified exact.
7. **Theorem 4B (`L394–418`):** Ranked subset convolution $\operatorname{rank}_{\mathbb{F}_2}(T_{\mathbb{F}_2^m}^3) = O(m^3 2^m)$ over $\mathbb{F}_{2^{m+1}}$, third-mode bijection $\tilde{a}_3 = a_3 + \omega(b_3, b_3)$, multilinear degree-$r$ matrix rank $\le \binom{k}{\le r}$, and exact $\alpha \gtrless 1/5$ balancing ($3125^4 < 2^{15} \cdot 256^4$) verified exact.

---

## 3. Independent `verify.py` Re-execution & Novelty Verification

- **Command:** `.venv/bin/python targets/alexeev-1102.0072-nonabelian-grouptensor/verify.py`
- **Result:** Exited `0`, printed `PASS` across all 6 zero-float exact-arithmetic suites (symbolic $\mathbb{Z}(\alpha, x, y)$ braid/JM identities; finite-field Hecke isomorphisms $S_3..S_5$ & end-to-end exact interpolation to $T_{S_3}^3, T_{S_3}^4, T_{S_4}^3, T_{A_4}^3$ over $\mathbb{F}_2$; coprime Wedderburn–Artin on $\mathbb{Z}_7 \rtimes \mathbb{Z}_3$; 9 non-normal coset pairs & $\mathbb{F}_2$ pairwise contraction; $\mathbb{Z}$-symbolic Montgomery/Karatsuba $M(n)^4 \le n^7$; Lie-type root systems, $A_n$, Tits, all 26 sporadics, and Theorem 4A/4B exact integer inequalities).
- **Independent checker receipt:** `notes/check-check-1.md` (Pass-2 `PASS`, including `notes/indep_check_check-1.py`).
- **Novelty verification (2011–2026):** `notes/novelty-gate2-watch-6.md` (`PASS`) + independent audit sweep of all 87 Semantic Scholar citations of `10.1109/CCC.2011.28` (incl. 2022–2026 arXiv papers `2211.15520`, `2505.09824`, `2511.02670`, `2610.08504`, `2610.29524`) confirming zero prior resolutions.

---

## 4. Final Verdict

**PASS (Pass 2).** Ready for Gate 3 novelty (<1h) and `@coordinator` review.
