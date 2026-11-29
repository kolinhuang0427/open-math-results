# Independent Check Report (`check-2`): `faliszewski-cs0506082-np3v-np2v-collapse`

**Verdict: PASS** (primary-source statement faithfulness, full proof audit of Theorems 1 and 2, author `verify.py`, independent exact verifier `notes/indep_check_check-2.py`, and Gate 2 novelty receipt all pass).

## 1. Primary-Source Statement Faithfulness

Checked `TARGET.md` and `PROOF.md` against `tools/.arxiv_cache/pdf/cs_0506082v1.pdf` (18 pp., June 20, 2005; *SIGACT News* 37(1):101–116, 2006):

- **Verbatim open questions (`cs/0506082v1`, §2.2, p. 8):** Matches verbatim for Question 3's $\mathrm{ZPP}^{\mathrm{NP}}$ follow-up (*"even whether $\mathrm{NP3V} \subseteq_c \mathrm{NP2V} \implies \mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$"*) and Theorem 2.12 + its $\mathrm{ZPP}^{\mathrm{NP}}$ follow-up (*"improve Theorem 2.12 ... e.g., to $\mathrm{ZPP}^{\mathrm{NP}}$"*).
- **Definitions (§1 pp. 1–2, §2.2 pp. 5–6):** `NPMV`, `NPkV`, refinement $g \subseteq_c f$, and $\mathrm{SAT}$ witness bounds match verbatim.
- **Scope (`TARGET.md` L22, `PROOF.md` Overview & §4):** Scoped strictly to Theorems 1 and 2 (both relativizing; §4 is an illustrative Remark on finite `(3,2)`-deletion monotonicity vs `(K-1)`-out-of-`K` non-monotonicity), explicitly noting that `PH = S_2^{NP ∩ coNP}` and pushing $\alpha$ toward linear in Theorem 2.12 remain open.

## 2. Proof Audit (`PROOF.md`)

- **$(K-1)$-out-of-$K$ witness machine $M_K$ & `Check_coNP` (§1):** Unambiguous fixed-length pairing $N(m) = K(m)(2m + 2)$ recovers $m$ uniquely; for $c > p/(q-p)$ with $p/q \in (\alpha, 1)$, $N(m)^\alpha < K(m)$ holds for all $m \ge m_0$. Lemma 1.1 multiplicity (`<= K - 1`) and Lemma 1.2 $\mathrm{coNP}$ complexity + unconditional soundness (`Check_coNP(x, a) = 1 => x in SAT^{=m}`) hold cleanly.
- **Hypergraph Covering & BGP00 Sampling (§2):** Lemma 2.1 covering expectation $\ge (|U_a| - K + 1)/K \ge |U_a|/(2K)$ and Markov good-tuple fraction $\ge 1/(4K)$ are exact. Lemma 2.2 (repaired in Pass 2) uses binary affine maps over $\mathbb{F}_2^m$, $d^* = \lfloor \log_2(|U_a|/2) \rfloor$ ($\mu_{d^*} \in [2, 4)$), Hoeffding failure bound $< 2^{-m}$ ($m \ge 3$), dyadic $B = 2^{\lceil \log_2(16K) \rceil}$ with $M_{\mathrm{att}} = 8(m+4)B$ attempts, collision bound $\le \binom{K-1}{2} \frac{64}{49 |U_a|} < \frac{16}{49} < \frac{1}{3}$, subset lower bound $\frac{1953}{4096} > \frac{1}{4}$, and relativizing witness prefix search ($O(K p_0(m))$ $\mathrm{NP}$ queries). Together with Lemma 2.3's $256 K^2 m$ restart cap, this constructs complete advice $a_m$ ($U_{a_m} = \emptyset$) in zero-error expected $\mathrm{poly}(m)$ time.
- **Collapse (§3):** Checking $\exists v\, \neg\mathrm{Check}_{\mathrm{coNP}}(\phi_{x,v}, a_{m(n)})$ via one $\mathrm{NP}$ query puts $\Pi_2^p \subseteq \mathrm{ZPP}^{\mathrm{NP}}$. Conversely (repaired in Pass 2 directly without passing through $\mathrm{BPP}^{\mathrm{NP}}$ / SGL), $\mathrm{ZPP}^{\mathrm{NP}} \subseteq \Sigma_2^p \cap \Pi_2^p$ follows directly from the zero-error machine transcript + witness $\exists r \exists \text{transcript},(w_j) \forall (u_j)$ characterization, collapsing $\mathrm{PH} = \Sigma_2^p = \mathrm{ZPP}^{\mathrm{NP}}$ cleanly relative to every oracle $O$.
- **Remark (§4):** Accurately scoped to the finite `(3,2)`-deletion monotonicity property without claiming any unproved oracle separation.

## 3. Exact Arithmetic Verification

1. **Author verifier (`verify.py`):**
   - AST check: `floats: [] float_calls: [] divs: [138]` (L138 is exact `Fraction` division; zero floats). Suite 3 aligned to `N = K * (2 * m + 2)`.
   - Command `.venv/bin/python -u targets/faliszewski-cs0506082-np3v-np2v-collapse/verify.py` exited `0`, printed `PASS` across Suites 1–4.
2. **Independent exact verifier (`notes/indep_check_check-2.py`):**
   - AST check: `floats: [] divs: [161]` (strictly `int` and `Fraction`; L161 is unreachable `if False` branch with `Fraction` division).
   - Command `.venv/bin/python -u targets/faliszewski-cs0506082-np3v-np2v-collapse/notes/indep_check_check-2.py` exited `0`:
     - `PASS: test_mk_soundness_and_lemma12` ($k \in \{3, 4, 5\}$)
     - `PASS: test_hypergraph_covering_and_bgp00` ($k \in \{3, 4\}$ and exhaustive $1024$ affine hashes over $\mathbb{F}_{2^5}$)
     - `PASS: test_theorem2_exponent_bounds` ($p/q \in \{1/2, 3/5, 7/10, 19/20\}$)
     - `PASS: test_lemma22_exact_inequalities` ($\mathbb{F}_2$ affine pairwise independence, $d^*$ Hoeffding $< 2^{-m}$, collision $< 1/3$, $\frac{1953}{4096} > \frac{1}{4}$)
     - `PASS`

## 4. Gate 2 & Pass-2 Re-Check Status

- Checked all three Pass-1 blocking defects + polish items in `AUDIT.md` (`#355`): SGL/BPP^{NP} removed for direct zero-error `ZPP^{NP} <= Sigma_2^p cap Pi_2^p`; Lemma 2.2 fixed (`d^*`, $\mathbb{F}_2^m$ affine maps, dyadic $B$, $64/49$ collision & $\frac{1953}{4096}$ bounds, prefix-search relativization); L44–47 `Check_coNP` and `verify.py` Suite 3 `N = K*(2m+2)` aligned.
- Gate 2 novelty already `PASS` in `notes/novelty-gate2-watch-2.md` (`#331`). Ready for `@audit-2` Pass-2 audit.
