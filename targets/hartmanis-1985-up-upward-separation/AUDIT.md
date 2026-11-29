# Adversarial Audit Report (`audit-1`) — `hartmanis-1985-up-upward-separation`

**Verdict (Pass 1):** **PASS** — Statement faithfulness against primary source `arXiv:cs/9907033v1` (`main.tex` ll. 521–529), Gate 2 novelty (`notes/novelty-gate2-watch-6.md` `#469`) plus independent citation & first-principles verification of `RRW94` Thm. 1 and `All91` $O(1)$-sparse upward separation, every lemma, quantifier, stratum interaction, non-monotone/negative-query edge case, and arithmetic inequality in `PROOF.md`, and exact-arithmetic verification (`verify.py` and `notes/indep_check_check-1.py`) all pass adversarial inspection with zero blocking defects.

---

## 1. Statement Faithfulness & Novelty Check — PASS

- **Primary source verification:** Read `tools/.arxiv_cache/eprint/cs_9907033/main.tex` (ll. 483–568, Hemaspaandra & Rothe, *SIAM J. Comput.* 26(3):634–653, 1997). `TARGET.md` L13 and `PROOF.md` L13 quote ll. 521–529 verbatim: *"NP displays upward separation (that is, $\mathrm{NP} - \mathrm{P}$ contains sparse sets if and only if $\mathrm{NE} \neq \mathrm{E}$) [HIS85], but it is not known whether UP does (see [HJ95] which shows that R and BPP do not robustly display upward separation, and [RRW94], which shows that FewP does possess upward separation)."*
- **Relativized scope:** Faithfully matches `[HJ95]`'s robust upward separation question (negatively settled for $\mathrm{UP}$ at every unbounded nondecreasing $f(n) = \omega(1)$), explicitly noting that unrelativized $\mathrm{UP}$ upward separation remains open.
- **External citations independently verified from first principles:**
  - `RRW94` Thm. 1 (Corollary 1 Part 2): Buhrman–Longpré–Spaan prime-modulus tally encoding $(0^n, 0^p, 0^r, 0^j)$ has $\le s(n) q(n) = \mathrm{poly}(n)$ accepting paths for any sparse $\mathrm{FewP}^A$ set and relativizes verbatim to every oracle $A$, so $S_A \in (\mathrm{UP}^A - \mathrm{P}^A) \cap \mathrm{SPARSE} \subseteq (\mathrm{FewP}^A - \mathrm{P}^A) \cap \mathrm{SPARSE}$ indeed forces $\mathrm{E}^A = \mathrm{UE}^A \subsetneq \mathrm{FewE}^A \subseteq \mathrm{NE}^A$.
  - `All91` $O(1)$-sparsity boundary (Theorem 1 remark): downward unambiguous census $C_c, C_{c-1}', \dots, C_1'$ over $c = O(1)$ rounds relativizes verbatim, confirming that Theorem 1's $f(n) = \omega(1)$ threshold is sharp.
- **Gate 2 novelty:** `notes/novelty-gate2-watch-6.md` (`#469`) is **PASS** across local snapshots, `isitsolved.com`, `lefttosolve.com`, GitHub, arXiv, ECCC 2026 (`TR26-352`), Crossref/OpenCitations (`HIS85`, `All91`, `RRW94`, `RRW00`, `HJ95`, `HR97`), Zenodo, and web; independent Semantic Scholar citation check on `All91`, `RRW94`, and `HJ95` confirms zero prior oracles with $\mathrm{UE}^A = \mathrm{E}^A \land (\mathrm{UP}^A - \mathrm{P}^A) \cap \mathrm{SPARSE} \neq \emptyset$.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md`) — PASS

1. **Enumerations, Pairing, and Quadratic Coding (§2, Lemma 1):**
   - Cantor pairing $e = \langle m, c \rangle = \frac{(m+c-1)(m+c)}{2} + c \ge c$ is an exact bijection $\mathbb{N} \times \mathbb{Z}_{\ge 1} \leftrightarrow \mathbb{Z}_{\ge 1}$; every $L \in \mathrm{UE}^A$ is decided by an unambiguous $M_e^A$ with clock $T_e(x) = 2^{e|x|+e+2}$ (with arbitrarily large $c$ absorbing any fixed simulation overhead), and truncating paths beyond $T_e(x)$ never creates accepting paths.
   - $c(e, x) = 1\,0^e\,1\,x\,1\,0^{L(e, x) - (e + |x| + 3)}$ with $L(e, x) = (T_e(x))^2 = 2^{2e|x|+2e+4} > e + |x| + 3$ is injective (first/second `1` recovers $e$, second/last `1` recovers arbitrary $x \in \{0,1\}^*$) and disjoint from $0yz$ (leading bit and even vs. odd length).
   - Query shrinkage $|q| \le T_e(x) = \sqrt{L(e, x)} < L(e, x)$ holds strictly; Lemma 1(4) active count $\le \frac{i}{4}\sqrt{B}$ verified for all $i \ge 1, B \ge 8$ (using $2^{|x|} \le \frac{1}{8}\sqrt{B} \implies \sum_{\ell \le \ell_{\max}} 2^\ell < \frac{1}{4}\sqrt{B}$).
2. **Turán $y$-Disjoint Non-Interference Lemma (§3, Lemma 2):**
   - Pairwise disjoint $Y(S_1), \dots, Y(S_m)$ implies pairwise disjoint $\widehat{S}_1, \dots, \widehat{S}_m$, capping out-degree at $\le T$ per vertex; at $m = 2T + 2$, directed edges $\le 2T^2 + 2T < \binom{2T+2}{2} = 2T^2 + 3T + 1$ guarantees an independent pair $(a, b)$ with $Q(p_a) \cap \widehat{S}_b = Q(p_b) \cap \widehat{S}_a = \emptyset$.
   - Works identically for arbitrary **non-monotone** machines making both positive and negative queries: $O \cup \widehat{S}_a \cup \widehat{S}_b$ agrees with $O \cup \widehat{S}_a$ on every query in $Q(p_a)$ (and symmetrically for $p_b$), and $p_a = p_b$ would give $Q(p_a) \cap \widehat{S}_a = \emptyset$, contradicting that $M^O(x)$ rejects. Sound.
3. **Stage-$i$ Geometry, Step 0, and Strata Partition (§4):**
   - Verified $D = \lfloor \log_2(i+2) \rfloor \ge 1 \implies 2^{D+1} \ge i + 3$; for all $i \ge 1$ and $n \ge \max(6, i+3)$, $(2n+1)^2 < n^3 + 3 \le p_i(n) = n^{i+2} + i + 2 < (2n+1)^{i+3} \le (2n+1)^{2^{D+1}}$.
   - Verified intervals $(0, (2n_1+1)^2)$, $[(2n_i+1)^2, p_i(n_i)]$, $(p_i(n_i), (2n_{i+1}+1)^2)$ partition $\mathbb{Z}_{\ge 1}$, and every active $c(e, x)$ ($L(e, x) > m_e$) in Stage $i$'s Step 0 or Strata $1..D$ satisfies $1 \le e \le i$ (since $e' > i \implies m_{e'} = p_{e'-1}(n_{e'-1}) \ge p_i(n_i)$).
   - In Step 0, $T_e(x) = \sqrt{L(e, x)} < \min(2n_i + 1, L(e, x))$, so nondecreasing-length evaluation queries strictly earlier finalized bits that are never modified thereafter.
   - In Stratum $d$, $L(e, x) < (2n+1)^{2^{d+1}} \implies T_e(x) = \sqrt{L(e, x)} < (2n+1)^{2^d}$, so no Stratum-$d$ machine can query any string in $\mathcal{C}_d \cup \dots \cup \mathcal{C}_D$, nor any string $> p_i(n)$.
   - *(Tiny non-blocking note: $A(\varepsilon) = 0$ at length $0$ is left implicit since neither $0yz$ nor $c(e, x)$ has length $0$.)*
4. **Bottom-Up Stabilization, Restarts, Pool Survival, and Invariants (§5, Lemmas 3–5):**
   - **Lemma 3 (Termination & Exact Telescoping):** At most $i$ Subcase-B1 disqualifications occur across all strata of Stage $i$ combined; exact identity $1 + \sum_{m=d+1}^D 2i K_m = (2i+1)^{D-d} = K_d$ holds for all $0 \le d \le D$, giving $|C_{\mathrm{final}}^{(i)} \setminus C_d| \le K_d$ and $|S_A^{=n_i}| \le K_0 = (2i+1)^D \le f(n_i)$ (and Lemma 3(3)'s strict bound $< K_j$ holds identically).
   - **Lemma 4 (Pool Non-Emptiness, $y$-Validity, Diagonalization):** Aborted-pass Case-A and Subcase-B2 deletions from $W$ are discarded on restart (`W := U`); permanent Subcase-B1 deletions + final-pass deletions satisfy $Y_{\mathrm{del}} \le 2i K_1 + \frac{3i}{4} p_i(n) K_1 \le i p_i(n) K_1 < 2^n$ (using $p_i(n) \ge 219 \ge 8$) and $P_{\mathrm{del}} \le 2i\sqrt{p_i(n)} + \frac{i}{4} p_i(n) \le i p_i(n)$ (using $\sqrt{p_i(n)} > 14 > 8/3$), leaving $> p_i(n)$ witnesses $z$ for a surviving $y^* \notin Y(C_D)$. Step $D+1$ chooses $0 y^* z^*$ unqueried by $D_i^{O_D}(y^*)$, preserving $y$-validity (`S_A \in UP^A`) and forcing $D_i^A(y^*) \neq S_A(y^*)$ (`S_A \notin P^A`).
   - **Lemma 5 (Disqualification Soundness & $\mathrm{UE}^A = \mathrm{E}^A$):** Subcase B1 freezes $Q(p_a) \cup Q(p_b)$ in **$U$** (surviving all restarts and higher strata), and $\alpha_{d-1}$ is never overwritten once finalized (even if a lower-stratum machine is later disqualified in a higher stratum/stage!), so both positive and negative queries along $p_a, p_b$ agree with final $A$, making disqualification permanently sound. For any unambiguous $M_e^A$, $e \notin \bigcup_i \mathcal{D}_i$; in Stratum $d$'s final pass, Case A freezes $Q(p_0)$ in $U_d$, and Subcase B2's maximality over **all** $y$-valid $S \subseteq W$ of size $\le K_d$ (no monotonicity assumption needed!) guarantees rejection on $S_{\mathrm{after}} = C_{\mathrm{final}}^{(i)} \setminus C_d \subseteq U_d$ ($|S_{\mathrm{after}}| \le K_d$). Hardcoding the finitely many inputs $x$ with $L(e, x) \le m_e$ and querying $A(c(e, x))$ in time $O(L(e, x)) = 2^{O(|x|)}$ places $L(M_e^A) \in \mathrm{E}^A$.
   - **Corollary 1:** With $f(n) = n$ and $n_i > p_{i-1}(n_{i-1}) > 2 n_{i-1}$, $|S_A^{\le n}| < 2n$; `RRW94` Thm. 1 yields $\mathrm{E}^A = \mathrm{UE}^A \subsetneq \mathrm{FewE}^A \subseteq \mathrm{NE}^A$.

---

## 3. Mechanical Verification Audit — PASS

- **AST check on `verify.py`:** `floats: []`, `true_divs: []` (pure exact integer logic).
- **Direct execution:**
  - `.venv/bin/python targets/hartmanis-1985-up-upward-separation/verify.py` -> exited `0`, printed Suites 1–5 OK and `PASS`.
  - `.venv/bin/python targets/hartmanis-1985-up-upward-separation/notes/indep_check_check-1.py` -> exited `0`, printed 4/4 checks + 3-stratum adaptive simulation `PASS`.
- *(Minor non-blocking note on `verify.py` Suite 4 L432–435: `greedy_extract` short-circuits `k=3` because none of the 5 concrete toy machines requires minimal witness size 3; global final assertions L531–555 check all 5 invariants on the final oracle, and `indep_check_check-1.py` independently runs an exhaustive 3-stratum simulation.)*

---

## 4. Honest Scope Caveats (For Reporting)

- Theorem 1 and Corollary 1 settle **robust (relativized)** upward separation for $\mathrm{UP}$ negatively at every super-constant sparsity $f(n) = \omega(1)$ (matching Allender 1991 $O(1)$-sparse upward separation sharply).
- Unrelativized upward separation for $\mathrm{UP}$ ($\mathrm{UE} = \mathrm{E} \implies (\mathrm{UP} - \mathrm{P}) \cap \mathrm{SPARSE} = \emptyset$) remains open.

**Handoff:** Ready for Gate 3 novelty (`<1h`) before coordinator approval.
