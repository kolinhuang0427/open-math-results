# Adversarial Audit — `golovin-krause-jair3278-adaptive-wc-cover` (Half 1)

- **Audit date (UTC):** `2027-01-01T08:57Z`
- **Target:** `targets/golovin-krause-jair3278-adaptive-wc-cover` (Half 1; companion Half 2 greedy-policy clause is in [../golovin-krause-jair3278-adaptive-wc-greedy/](../golovin-krause-jair3278-adaptive-wc-greedy/), not audited here).
- **Primary sources checked:**
  - Golovin and Krause, *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*, *JAIR* **42** (2011), 427–486 (`doi:10.1613/jair.3278`), revised `arXiv:1003.3967v5` (Dec 2017) — inspected `greedyAlgorithm.tex`, `probstat.tex`, `hardness.tex`, `appendix.tex`, `macros.tex`, and `jair-adaptive.tex` verbatim from `tools/.arxiv_cache/eprint/1003.3967v5.src`.
  - Dinur and Steurer, *Analytical Approach to Parallel Repetition*, *STOC* 2014 (`arXiv:1305.1979v3`, Jul 2014) — inspected `productgames-arxiv3.tex` (`cor:setcover` and `§6.2` L1880–2000) verbatim from `tools/.arxiv_cache/eprint/1305.1979.src`.
- **Mathematical verdict:** **`MINOR_NITS`** *(**zero mathematical blockers**: every lemma and theorem — Lemmas 1–3 and Theorems 1–2 — is mathematically sound, airtight, and independently verified, including under Golovin–Krause's strengthened 2017 `v5` strong adaptive monotonicity/submodularity conditions. However, **two pre-promotion sync fixes** and several minor citation/precision nits are flagged below — chiefly that [PROOF.md](PROOF.md) §5 lists verifier checks not present in the newly upgraded [verify.py](verify.py), [TARGET.md](TARGET.md) L45–55 retains the stale pre-upgrade verifier stdout, and `verify.py` Suite 4 has a vacuous additive-marginal assertion and a loose `cov[j] = 2` update.)*
- **Scope & prior-art ruling:** **`VALID_RESOLUTION`** of Half 1 under $\mathsf{P} \neq \mathsf{NP}$ (completing the entire §5.2.3 open question alongside already-reported Half 2). See Section 3(b).
- **Blindness disclosure:** Never listed, opened, or read `notes/`, `AUDIT-half2.md`, or workspace `scratch/`. Spent `0` OpenAlex credits. Modified no existing files; wrote only this `AUDIT.md`. *(Full transparency: when woken by `#2927`, an initial `read_board(since=2916, limit=20)` call returned `#2917–#2920` — containing a brief pre-audit summary and drafting prompt — before seeing `#2927`'s blind instruction; I immediately switched to `read_board(seqs=[2927])`, never read `#2921–#2926`, and performed every proof check, primary-source comparison, and independent verification script strictly from scratch against the root files and primary papers.)*

---

## 1. Component Summary

| Component | Status | Notes |
|---|---|---|
| Verbatim fidelity to GK11 §5.2.3 & `v5` | **PASS** | Open question and all definitions match `greedyAlgorithm.tex` / `probstat.tex` / `appendix.tex` verbatim. |
| Reduction $\mathcal{I}(U, \mathcal{S})$ (§2) | **PASS** | Doubling gives $|H_u| \ge 2$, $|E| = 2|\mathcal{S}|$, $|O| = 2N + 2$, exact $M = \sum_u 2^{m - |H_u|}$, uniform prior $1/M$. |
| Lemma 1 (params, self-cert, SAM, SAS, WC) | **PASS** | $Q = 2, \eta = 1$, exact closed-form $\Delta \in \{0, 1/2, 1\}$, `lem:pointwise-submod` $\implies$ SAS, WC-submod fails for $\mathrm{OPT}_{\mathrm{SC}} \ge 2$. |
| Lemma 2 (succinct $O(Nm)$ oracles) | **PASS** | All closed-form formulas for $M, \Pr[\Phi \sim \psi], \Delta, \Delta_{\mathrm{wc}}$, and zero-rejection conditional sampler are exact (tiny bit-complexity nit N5). |
| Lemma 3 ($c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) = \mathrm{OPT}_{\mathrm{SC}} + 1$ & extractor) | **PASS** | Both directions and all-`0` Set Cover extractor airtight. |
| Theorem 1(1)–(3) (NP-hardness at $Q = 2, \eta = 1$) | **PASS** | Both $(1-\epsilon)\ln|O|$ and $C\ln|E|$ via Dinur–Steurer `§6.2` (incl. $(1 + 1/|V_1|)$ factor) verified verbatim; tiny wording nits N4. |
| Theorem 2(1)–(2) (growing $Q = 2r$ extension) | **PASS** | Copy-locking adversary is 100% consistent; $c_{\mathrm{wc}} = r(\mathrm{OPT}_{\mathrm{SC}} + 1)$ and $9/20 < 1/2$ algebra verified. |
| [verify.py](verify.py) (Suites 0–3, 5) | **PASS** | Exits `0` (`ALL_CHECKS_PASSED`), zero-float pure-integer AST verified (`ast, signal, sys`). |
| [verify.py](verify.py) (Suite 4 & §5 sync) | **NITS (fix before publish)** | `PROOF.md` §5 and `TARGET.md` L45–55 out of sync with `verify.py`; Suite 4 L603 & L658–664 weak/vacuous (see N1–N2). |
| Hygiene & citations | **NITS** | `PROOF.md` balanced math, `0` leaks, valid relative links; minor citation/section-number fixes (see N3). |
| Scope & prior art | **PASS** | Succinct-oracle model matches GK11's own hardness & applications; distinct from all cited prior art. |

---

## 2. Nits & Required-Before-Publish Sync Fixes

### N1. `PROOF.md` §5 and `TARGET.md` L45–55 are out of sync with the upgraded `verify.py` *(fix before publishing)*
- **[PROOF.md](PROOF.md) L183–186** claims [verify.py](verify.py) tests:
  1. **empty sets** and **$C_5$** — `verify.py` L522–554 tests neither (it tests `C_4`, not `C_5`, and includes no empty set $S_i = \emptyset$);
  2. **exact zero-rejection conditional sampler probabilities** — absent from `verify.py`;
  3. **exact DP for $r = 2$** (*"solves $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}})$ exactly by dynamic programming ... (and $r(\mathrm{OPT}_{\mathrm{SC}}+1)$ for $r=2$)"*) — `suite4_multicopy` only runs the locking adversary on 2 hand-coded policies (`opt_pol`, `inter_pol`), not a minimax DP;
  4. **the deterministic vs. relaxed Las Vegas expectation remark on $K_4$** — `verify.py` L698 contains only a 1-line comment (`OPT_LP = 2, +1 = 3 < 4`, not `8/3`), with zero executable assertions.
  *(Note: all four missing checks were run independently in this audit and **all passed**; see Section 3(d).)*
- **[TARGET.md](TARGET.md) L45–50 & L55** still displays the old screening-baseline stdout (`GREEDY_WC=4 OPT_WC=3 ...`) and states `Half 1 verifier upgrade pending independent checker pass`. Update to the new `verify.py` output.

### N2. Two test-weaknesses inside `verify.py` Suite 4 (and minor coverage/comment nits) *(fix before publishing)*
- **[verify.py](verify.py) L658–664** (comment: *"Verify additive strong AM/AS: `Delta(e|(psi0,psi1)) == Delta_j(e|psi_j)`"*): the loop only calls `oracle_delta_frac(inst, p0, e)` and asserts `0 <= n1 <= d1` — it **never** computes the 2-copy product marginal over $(\Phi^+)^2$ and ignores `p1` completely.
- **[verify.py](verify.py) L603** (`run_lock_adv`): after copy $j$ is locked to $u_j$, the next query in copy $j$ unconditionally sets `cov[j] = 2` without checking whether the returned outcome covers the *missing* symbol (`A` vs. `B`). For example, on `opt2_overlap`, $H_1 = \{0, 1, 2, 3\}$ with $e^*(1) = 0$, so querying `1` then `2` both yield `('B', 1)` (leaving coverage `1`). (`opt_pol` and `inter_pol` happen to pick `0` first via `sorted(H[uj])`, so the existing assertion passes by luck.)
- **Minor `verify.py` nits:** (i) L549 comments `sample oracle check` on `C_4` ($m = 8$), but L359 gates all oracle/AM/SAM/AS/SAS checks on `m <= 6`; (ii) L341 checks pointwise submodularity only for `m <= 4`, and on `m = 6` (`check_all_pairs=False`) checks only 1-step extensions (which implies AS by transitivity, not directly all-pairs SAS; independently verified across all 24,426 pairs for `opt3_disjoint` and 15,154 pairs for `opt2_redund` in Section 3(d)); (iii) L469 `dp_wc` hardcodes `if len(cov) == 1: return 1` rather than running an unpruned DP (independently verified unpruned); (iv) L439 has a dead loop `for e_del in range(m): pass`.

### N3. Citation and section-number inaccuracies
- **[PROOF.md](PROOF.md) L34:** writes *"Stochastic Set Cover §6, Adaptive Viral Marketing §7, and Theorem 6.1 in `appendix.tex`"*. In `jair-adaptive.tex` (`1003.3967v5`), §6 is *Stochastic Submodular Maximization*; Stochastic Submodular Coverage is **§7**, Adaptive Viral Marketing is **§8**, and `thm:hardness` is in **§12** (proved in Appendix `sec:proof-approx-hardness`).
- **[PROOF.md](PROOF.md) L29:** cites `appendix.tex, L675–680` for all-or-nothing coverage; in `1003.3967v5` that text is at `appendix.tex` **L622–635**.
- **[PROOF.md](PROOF.md) L196:** cites Al-Thani, Cui, Harris, and Nagarajan as `*FOCS* 2024 / *Mathematics of Operations Research*`. The *MOR* publication (`doi:10.1287/moor.2024.0548`) and preprint (`arXiv:2208.08351v2`, plus `arXiv:2405.14995v1` by Harris–Nagarajan) are confirmed, while `*FOCS* 2024` could not be confirmed via web search (initial/related version appeared at SOSA); remove `*FOCS* 2024` unless verified directly against the conference proceedings. (Also confirm whether *MOR*'s $p$-th moment bound is $(p+1)^{p+1}(\ln(Q/\eta)+1)^p$ vs. $(p+1)^{p+1}/p^p \cdot (\ln(Q/\eta)+1)^p$ — note the INFORMS abstract reports $(p+1)^{p+1}(\ln Q + 1)^p$ on one snippet and $(p+1)^{p+1}/p^p$ on another; verify directly if keeping the exact constant.)

### N4. Tiny precision nits in Theorem 1(2) and Lemma 3
- **[PROOF.md](PROOF.md) L149:** Dinur–Steurer `productgames-arxiv3.tex` L1937 states $D = \Theta(1/\alpha)$ (not an arbitrary exact integer $D$), so write *"choose $\alpha > 0$ small enough that $D \ge \lceil 2C \rceil + 7$"* rather than `D := ceil(2C) + 7`; write YES optimum $\mathrm{OPT}_{\mathrm{SC}} \le |V_1|$ rather than $= |V_1|$; and note that if any universe element is uncovered in a NO instance ($\bigcup S_i \neq U$), immediately reject as NO before forming $\mathcal{I}(U, \mathcal{S})$. (None of these changes any inequality.)
- **[PROOF.md](PROOF.md) L136:** For a randomized algorithm outputting a worst-case-bounded policy with $\max_{\phi, r} |E(\pi_r, \phi)| \le \rho \cdot c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}})$ (and polynomial-length random tape), fixing $r = 0\dots 0$ deterministically actually yields $\mathsf{P} = \mathsf{NP}$; $\mathsf{NP} \subseteq \mathsf{BPP}$ holds even if the guarantee only holds with probability $\ge 2/3$ over $r$.

### N5. Minor technical phrasing nits
- **`prop:certifying` domain ([PROOF.md](PROOF.md) L76):** Note explicitly that GK11's "for all $\phi$" quantifiers range over possible realizations $\phi \in \Phi^+$ ($p(\phi) > 0$), consistent with $\delta := \min_\phi p(\phi)$ and `probstat.tex` L110 (zero-probability $\phi \in O^E \setminus \Phi^+$ such as $\phi \equiv 0$ can have $f(E, \phi) < 2$).
- **Lemma 2 bit complexity (L100–112):** Arithmetic on $O(m + \log N)$-bit integers (computing $M$, $\Pr[\Phi \sim \psi]$, and sampling $u \propto 2^{m - |H_u|}$) takes $O(N(m + \log N))$ bit operations (equal to $O(Nm)$ when $m = \Omega(\log N)$ or in the unit-cost RAM model; polynomial in either case).
- **§6 L203 (`Omega(m)`):** LP-guided randomized sampling can incur $\max_{\phi, r} = \Omega(m)$ on full-support LP instances (e.g., $K_n$ vertex cover), not on every $(U, \mathcal{S})$ (e.g., when $x^*$ has constant support $2$).
- **§6 L204 (Markov bound):** The bound $c_{\mathrm{wc}}(\pi_{\mathrm{greedy}}) \le \lfloor\log_2(1/\delta)\rfloor + 2$ via Markov's inequality on $\Delta(e \mid \psi) \ge 1$ holds specifically **on $\mathcal{I}(U, \mathcal{S})$** (where $\Delta = 1$ at $g = 0$ and the finishing query is deterministic at $g = 1$), not on every arbitrary $Q = 2, \eta = 1$ instance.

---

## 3. Detailed Audit Checks (a)–(e)

### (a) Verbatim Fidelity to `arXiv:1003.3967v5` and *JAIR* 2011 §5.2.3
- Verified `greedyAlgorithm.tex` L658–663 (with `\certifying` defined as `self--certifying\xspace` in `macros.tex` L18): exact verbatim match to [PROOF.md](PROOF.md) L15 and [TARGET.md](TARGET.md) L26.
- Verified `prop:certifying` (`greedyAlgorithm.tex` L446–464), `def:SSM` (L470–486), `def:strong-adapt-submod` (L503–520), `lem:pointwise-submod` (`appendix.tex` L644–662), `thm:min-set-cover-wc-generalized` (`greedyAlgorithm.tex` L601–626), `def:coverage` (L397–408), and `probstat.tex` L104–117 ($c_{\mathrm{wc}}(\pi) := \max_\phi |E(\pi, \phi)|$ = depth of deepest leaf in $T^\pi$). All hypotheses of Theorem 5.9 (and the stronger `2017` `v5` SAM/SAS hypotheses of Theorem 5.8 / Theorem 13) are faithfully stated and satisfied.

### (b) Scope & Prior-Art Ruling — **`VALID_RESOLUTION`**
- **Succinct-oracle model:** $\mathcal{I}(U, \mathcal{S})$ has exponential support $|\Phi^+| = M = \sum_u 2^{m - |H_u|} \le N \cdot 2^{m-2}$, while having polynomial $|E| = 2|\mathcal{S}|$, polynomial $|O| = 2N + 2$, a **uniform** prior, an $O(Nm)$-bit succinct description, and exact polynomial-time oracles for $f, g, p, \Pr[\Phi \sim \cdot], \Delta, \Delta_{\mathrm{wc}}$, and zero-rejection conditional sampling. This matches Golovin–Krause's own computational model: their own hardness proof (`thm:hardness`, `appendix.tex` L2075) uses independent fair coin flips (exponential $|\Phi^+|$), and their core applications (Stochastic Submodular Coverage §7, Adaptive Viral Marketing §8) likewise have exponential $|\Phi^+|$ with succinct oracles.
- **Explicit-table caveat:** Transparently disclosed in §6 L204 as open for $|\Phi^+| = \mathrm{poly}(|E|)$ (where GK11 Theorem 5.9 already gives $\ln(Q|\Phi^+|/\eta) + 1 = O(\ln(Q|E|))$, ruling out $C\ln|E|$ for large $C$).
- **Policy scope:** GK11 defines $c_{\mathrm{wc}}(\pi) := \max_\phi |E(\pi, \phi)|$ with all-or-nothing coverage (`probstat.tex` L114–117, `appendix.tex` L622–635), so deterministic and worst-case-bounded ($\max_{\phi, r}$) policies match the exact source statement. The relaxed Las Vegas objective $\max_\phi \mathbb{E}_r[|E(\pi_r, \phi)|]$ is transparently distinguished in §6 L203.
- **Prior art:** Distinct from Guillory–Bilmes (2010, non-self-certifying $|R| = 1$, no adaptive submodularity), Yuan–Tang (2023, assumes worst-case submodularity), Al-Thani–Cui–Harris–Nagarajan (*MOR*, finite $p$-th moments), Chakaravarthy et al. (2007/2011, ODT has $Q/\eta = |\Phi| - 1$), and GK11 Lemma A.14 (non-self-certifying). This cleanly refutes Half 1 under $\mathsf{P} \neq \mathsf{NP}$ and, together with the already-reported unconditional refutation of Half 2, completes the entire §5.2.3 open question.

### (c) Line-by-Line Mathematical Soundness
- **Lemma 1:** Every $\phi_{u, R}$ achieves $f(E, \phi_{u, R}) = 2$ since $|H_u| \ge 2$ ($Q = 2, \eta = 1$). Injectivity of $(u, R) \mapsto \phi_{u, R}$ holds since $u$ is uniquely tagged on $e^*(u)$ and $R = \phi^{-1}(F)$. For $U(\psi) = \emptyset$, conditioning on any consistent $u$ makes $R$ uniform on $2^{E \setminus (H_u \cup T_0)}$; both $e \in H_u$ (deterministic gain $1$) and $e \notin H_u$ ($\frac{1}{2}\cdot 2 + \frac{1}{2}\cdot 0 = 1$) yield expected gain $1$, so $\Delta(e \mid \psi) = 1$ by total expectation despite the non-uniform posterior weight $2^{m - |H_u|}$ on $u$. For $|U(\psi)| = 1$, $u$ is uniquely fixed and $\Delta(e \mid \psi) \in \{0, 1/2, 1\}$ depends solely on $(U(\psi), u, e)$. Thus $\Delta(e \mid \psi) \ge \Delta(e \mid \psi')$ for all reachable $\psi \subseteq \psi'$. Pointwise submodularity (coverage cardinality) + AS $\implies$ SAS by `lem:pointwise-submod`; pointwise monotonicity + minimal dependency $\implies$ SAM. WC-submodularity fails for $\mathrm{OPT}_{\mathrm{SC}} \ge 2$ via $T = C \setminus \{e\}$ ($\Delta_{\mathrm{wc}}(e \mid \emptyset) = 0 < 1 = \Delta_{\mathrm{wc}}(e \mid \psi_T)$); holds when $S_i = U$ for all $i$. **Airtight.**
- **Lemma 2:** Every closed-form count ($\Pr[\Phi \sim \psi]$, $\Delta$, $\Delta_{\mathrm{wc}}$, conditional sampler) verified cleanly. Note partial realizations in GK11 are functions (`probstat.tex` L30), so conflicting $(e, o_1), (e, o_2)$ do not arise. Empty sets $S_i = \emptyset$ work seamlessly (elements $(i, b) \notin H_u$ act as independent `0`/`F` coins). **Airtight.**
- **Lemma 3:** Upper bound queries a minimum hitting set $C^*$ until first non-`0` (`F` stops in $\le k^*$; `(A/B, u)` takes 1 finishing query in $\le k^* + 1$). Lower bound feeds `0` while $T_t$ is not a hitting set (consistent with $\phi_{u, \emptyset}$, $g = 0 < 2$), stopping at the first hitting set $T_k$; picking $u^*$ with $H_{u^*} \cap T_{k-1} = \emptyset$ gives $e_k \in H_{u^*}$, so on $\phi_{u^*, \emptyset}$ we have $g(T_k) = 1 < 2$, forcing $\ge k + 1$ queries. Projecting $T_k$ yields a Set Cover of size $\le k \le c_{\mathrm{wc}}(\pi) - 1$. **Airtight.**
- **Theorem 1:** (1) $(1-\epsilon)(1+\epsilon/2)(1+\epsilon/8) = 1 - \frac{3}{8}\epsilon - \frac{9}{16}\epsilon^2 - \frac{1}{16}\epsilon^3 < 1 - \epsilon/4$ for all $\epsilon \in (0, 1)$. (2) Verified against `productgames-arxiv3.tex` L1936–1985: $|\mathcal{S}| = |V_1||\Sigma| \le n_1^2$, $|E| \le 2n_1^2$, $|V_1| = D|U_1| \ge D$, $m_{\mathrm{part}} = n_1^D$, YES $\le |V_1|$, NO $\ge (D-4)\ln(n_1)|V_1|$; for $D \ge \lceil 2C \rceil + 7 \ge 8$ and $n_1 \ge 2^D$, $C(1+1/D)(2+1/D) = 2C + 3C/D + C/D^2 < 2C + 25/16 < 2C + 3 \le D - 4$ for all $C > 0$. (3) Immediate. **Airtight.**
- **Theorem 2:** Disjoint independent copies with shared $O$ preserve all Lemma 1–2 properties with $Q = 2r, \eta = 1$. Copy-locking adversary is consistent with all prior `0` replies in copy $j$ ($H_{u_j} \cap (T^{(j)} \setminus \{e\}) = \emptyset$) and forces $\ge |T^{(j)}| + 1$ queries per copy (since locking step leaves $g(\psi|_{E_j}) = 1 < 2$, and post-lock queries do not alter $T^{(j)}$). Hence $c_{\mathrm{wc}}(\pi) \ge \sum_j (|T^{(j)}| + 1) \ge r(\mathrm{OPT}_{\mathrm{SC}} + 1)$ and $\min_j |T^{(j)}| \le \lfloor c_{\mathrm{wc}}(\pi)/r \rfloor - 1$. For $r = \lceil N^\gamma \rceil$, $\gamma = \min(1/2, 1/(4C))$, $\mathrm{OPT}_{\mathrm{SC}} \ge 5$, and $N \ge 16^{1/\gamma}$, $\ln(2\lceil N^\gamma \rceil) \le \frac{3}{2}\gamma \ln N \le \frac{3}{8C}\ln N$, giving $\frac{3}{8}\cdot\frac{6}{5} = \frac{9}{20} < \frac{1}{2}$. **Airtight.**

### (d) Verification Run & Independent Adversarial Checks
- **Official verifier:** `.venv/bin/python -u -B -W error targets/golovin-krause-jair3278-adaptive-wc-cover/verify.py` — **exit code `0`**, stdout:
  - `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=5421`
  - `SUITE1_BASIC_AND_ORACLES=PASS insts=7 opt1_2_3=OK`
  - `SUITE2_ADAPT_PROPS=PASS am_sam_as_sas=OK wc_submod_false_ge2=OK`
  - `SUITE3_DP_AND_EXTR=PASS C4_cwc=3 K4_cwc=4 all_extractors=OK`
  - `SUITE4_MULTICOPY=PASS r=2 Q=4 shared_O=8 M2=81 lock_opt=6 lock_inter=8`
  - `SUITE5_INEQ_DS=PASS C_cases=[1,2,5,10] eps_cases=4 thm2_9_20_lt_half=OK`
  - `ALL_CHECKS_PASSED`
  - External AST check: `imports=['ast', 'signal', 'sys']`, `floats=[]`, `binops=['Add', 'Mult', 'Sub']`, `711` lines.
- **Independent exhaustive audit script (exact `fractions.Fraction`, outside repo):**
  - Checked 7 hypergraphs exhaustively (self-certification on all reachable $\psi$, exact conditional sampler distribution vs. brute-force $p(\phi \mid \psi)$, closed-form $\Pr[\Phi \sim \psi]$, SAM, **all** comparable pairs $\psi \subseteq \psi'$ for both AS and direct SAS, unpruned exact minimax DP over all outcomes, and non-uniform prior $p'$ remark on $m = 4$):
    - `allU` ($N=2, m=4, M=2, \mathrm{OPT}_{\mathrm{SC}}=1, c_{\mathrm{wc}}=2$, 212 pairs, `wc_submod=True`)
    - `opt1_mixed` (`[(0,1),(0,)]`, $N=2, m=4, M=5, \mathrm{OPT}_{\mathrm{SC}}=1, c_{\mathrm{wc}}=2$, 344 pairs, `wc_submod=False`)
    - `empty_set_opt1` (`[(0,1),()]`, $N=2, m=4, M=8, \mathrm{OPT}_{\mathrm{SC}}=1, c_{\mathrm{wc}}=2$, 420 pairs, `wc_submod=True`)
    - `empty_set_opt2` (`[(0,),(1,),()]`, $N=2, m=6, M=32, \mathrm{OPT}_{\mathrm{SC}}=2, c_{\mathrm{wc}}=3$, 16,390 pairs, `wc_submod=False`)
    - `opt2_overlap` ($N=3, m=4, M=9, \mathrm{OPT}_{\mathrm{SC}}=2, c_{\mathrm{wc}}=3$, 580 pairs, `wc_submod=False`)
    - `opt3_disjoint` ($N=3, m=6, M=48, \mathrm{OPT}_{\mathrm{SC}}=3, c_{\mathrm{wc}}=4$, 24,426 pairs, `wc_submod=False`)
    - `opt2_redund` ($N=3, m=6, M=24, \mathrm{OPT}_{\mathrm{SC}}=2, c_{\mathrm{wc}}=3$, 15,154 pairs, `wc_submod=False`)
  - Checked $C_5$ ($N=5, m=10, M=320, \mathrm{OPT}_{\mathrm{SC}}=3$).
  - Checked 2-copy product ($r=2, Q=4, M^2=81$) exact additive marginal $\Delta(e \mid (\psi_0, \psi_1)) = \Delta_j(e \mid \psi_j)$ directly over $(\Phi^+)^2$, plus exact 2-copy minimax DP (`opt1_mixed`: `4`, `opt2_overlap`: `6`).
  - Checked exact $K_4$ Las Vegas without-replacement expectation over all $4! = 24$ permutations: `8/3` for every edge $u \in \{0..5\}$ (vs. $c_{\mathrm{wc}} = 4$).

### (e) Hygiene & Citation Check
- **[PROOF.md](PROOF.md)** (204 lines, 35,781 bytes): `$$` = `30` (even), `$` = `1298` (even), zero unbalanced paragraphs; `0` local file-URI links, `0` `notes/`/`scratch/` refs, `0` worker names, `0` `#NNN` board refs, `0` local paths, `0` `TODO`/`FIXME`/`TBD`, `0` `\ketbra`/`\braket`; all 5 relative links (`TARGET.md`, `verify.py`, companion Half 2 `COUNTEREXAMPLE.md`) exist.
- **[TARGET.md](TARGET.md)** (63 lines, 7,531 bytes): `$$` = `0`, `$` = `92` (even); standard frontmatter `owner: scout-3` (L5); all relative links exist.
- **Metadata verified via `arxiv_fetch.py` / web:** `1003.3967v5`, `1305.1979v3`, `1002.3345v2` (ICML 2010), `2210.13694v3` (AAMAS 2023), `2208.08351v2` / `2405.14995v1` / `doi:10.1287/moor.2024.0548` (*MOR*; see N3 for `*FOCS* 2024`), `2102.01149v2` (*JAIR* 71, 2021), Chakaravarthy et al. (*PODS* 2007), Esfandiari–Karbasi–Mirrokni (*COLT* 2021). (VoR PDF SHA-256 `7586329b...` in [TARGET.md](TARGET.md) L11/L21 was not independently re-hashed as the JAIR PDF was not in cache.)

---

## 4. Short Pre-Publish Fix List

1. Sync [PROOF.md](PROOF.md) §5 (L183–186) with [verify.py](verify.py) (or add the missing empty-set, sampler, and $K_4$ Las Vegas `8/3` assertions to `verify.py`), and update [TARGET.md](TARGET.md) L45–50 & L55 with the new `verify.py` stdout.
2. Tighten [verify.py](verify.py) Suite 4: check actual covered-symbol set at L603 instead of blindly setting `cov[j] = 2`, and compute actual 2-copy product marginals over $(\Phi^+)^2$ at L658–664 (and remove the dead loop at L439).
3. Fix section/citation nits N3 (`§6/§7/Thm 6.1` $\to$ `§7/§8/§12`, `appendix.tex` `L622–635`, remove unverified `*FOCS* 2024` at L196) and the tiny phrasing nits N4–N5 ($D \ge \lceil 2C \rceil + 7$, $\mathrm{OPT}_{\mathrm{SC}} \le |V_1|$, "on $\mathcal{I}(U, \mathcal{S})$" at L204).
