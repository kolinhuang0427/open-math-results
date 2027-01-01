# Independent Adversarial Audit — `broadbent-goller-fsttcs2012.160-det-lo10`

- **Verdict:** `PASS` *(Pass-2 re-check complete: all 4 Pass-1 pre-promotion nits are cleanly resolved with zero mathematical regressions; Lemmas 1–4, Theorem 5, [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), and [verify.py](verify.py) are airtight and ready for promotion)*
- **Target:** [TARGET.md](TARGET.md) — C. Broadbent and S. Göller, *"On Bisimilarity of Higher-Order Pushdown Automata: Undecidability at Order Two"*, *FSTTCS 2012*, LIPIcs Vol. **18**, pp. 160–172 (`doi:10.4230/LIPIcs.FSTTCS.2012.160`, VoR PDF SHA-256 `e0659a60428307d8061e56ae432af78b27454558b26cd2eb9ebbb775b4265ac9`), Section 4, pp. 167–168.
- **Parent Target (remains open for fixed-configuration $\mathrm{LO}_{k, k'}$, $k \ge 2$):** [../broadbent-goller-fsttcs2012.160-hopda-lower-order-eq/TARGET.md](../broadbent-goller-fsttcs2012.160-hopda-lower-order-eq/TARGET.md).
- **Audited Artifacts:** [TARGET.md](TARGET.md) (52 lines), [PROOF.md](PROOF.md) (234 lines), and [verify.py](verify.py) (1,806 lines), audited directly against the published *FSTTCS 2012* LIPIcs Vol. 18 VoR PDF and primary metadata/sources of `arXiv:1305.0516` and `arXiv:2005.06285`.

---

## 1. Executive Summary

The mathematical proof in [PROOF.md](PROOF.md) is **complete, self-contained, and mathematically airtight**: for every deterministic real-time $1$-PDA $P = (Q, A, \Gamma, \Delta)$, the set $\mathrm{Reg}(P)$ of bisimulation-finite configurations equals an **effectively constructible regular configuration set** $\Omega^*(P) \subseteq Q \cdot \Gamma^*\perp$, and therefore **existential deterministic $\mathrm{LO}_{1,0}$** (Broadbent–Göller, *FSTTCS 2012*, §4, pp. 167–168) is **unconditionally decidable** with effective witness extraction.

Every lemma—bisimulation finiteness = trace regularity (Lemma 1), unbottomed dynamics, left-to-right popping homomorphism $M(u_1 u_2) = M(u_1) \circ M(u_2)$, growing subsemigroup $G(s, x)$, and functional bisimulation $\Phi$ on $P_{v_0}$ (Lemma 2), universal collapse, choice-of-$v_0$ independence, and $z$-invariance even for non-commuting $v_0, v_1 \in G(s, x)$ and states $p^*$ witnessed only via $v_1 \neq v_0$ (Lemma 3), uniform finiteness sufficiency $\Omega^*(P) \subseteq \mathrm{Reg}(P)$ via strict low-water marks and $L = |Q| + 1$ pigeonhole (Lemma 4), and effective decidability via BEM saturation + Stearns/Valiant DPDA regularity (Theorem 5)—withstood line-by-line adversarial scrutiny as well as independent fuzz testing across 45 random deterministic $1$-PDAs (77 non-commuting $(v_0, v_1)$ checks and 360 $\Omega^*(P) = \mathrm{Reg}(P)$ checks, zero counterexamples).

In Pass 2, all four Pass-1 pre-promotion nits (set-membership notation in $\mathrm{Mis}(\widehat{P}, D)$, bibliographic metadata for Göller–Parys and Jančar, and target staging/cross-links) were verified resolved in [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) with zero regressions, and [verify.py](verify.py) re-passed cleanly across `PYTHONHASHSEED=1, 2, 3`.

---

## 2. Primary-Source Fidelity & Literature Audit

Verified directly against the published *FSTTCS 2012* LIPIcs Vol. **18** VoR PDF (13 pages, pp. 160–172, SHA-256 `e0659a60428307d8061e56ae432af78b27454558b26cd2eb9ebbb775b4265ac9`):

1. **Exact model fidelity (pp. 161–163, 167–168):**
   - Real-time deterministic $1$-PDA (free of $\varepsilon$-transitions, p. 161), stack top on the left ($\mathrm{Stacks}_1(\Gamma) = \Gamma^*\perp$, p. 162), $\mathrm{pop}_1 \stackrel{\mathrm{def}}{=} \mathrm{swap}_\varepsilon$ undefined on $\perp$, $\mathrm{swap}_w(\perp) = w \in \Gamma^*\perp$, and normalization removing vacuous $(q, \perp, a, q', \mathrm{pop}_1)$ rules faithfully preserves $\mathcal{T}(P)$ and ensures at most one normalized rule per $(q, x, a)$ (since Broadbent–Göller p. 162 define determinism globally over every state of $\mathcal{T}(P)$). The minor VoR typo omitting trailing $\perp$ on p. 162 is accurately noted and corrected.
   - Strong bisimulation $\sim$ against any (possibly nondeterministic) $0$-PDA (finite LTS) is faithfully handled by Lemma 1.
   - Exact open-problem wording matches pp. 167–168 verbatim (*"To our knowledge the decidability of $\mathrm{LO}_{1,0}$ and the variant of $\mathrm{LO}_{k,k'}$ for which we require $(r, \beta) = (q, \alpha)$ remain open when $k' \ge 1$ (and $k' \ge 0$ if $P$ is allowed to be non-deterministic)."*).
2. **Novelty & literature check:**
   - Inspected all 10 citing works of `doi:10.4230/LIPIcs.FSTTCS.2012.160` indexed in OpenAlex (2012–2026), inspected the LaTeX source of Göller–Parys (`arXiv:2005.06285`, `regularity2.tex` L171), checked metadata of Jančar (`arXiv:1305.0516v3`), and ran targeted web searches.
   - Neither Jančar (fixed-configuration semantic finiteness for pushdown processes and first-order grammars w.r.t. bisimulation equivalence) nor Göller–Parys (elementary upper bound for fixed-configuration bisimulation finiteness) resolves existential deterministic $\mathrm{LO}_{1,0}$ or proves effective regularity of $\mathrm{Reg}(P)$.
   - Fixed-configuration $\mathrm{LO}_{k, k'}$ ($k \ge 2$) remains properly separated in the parent target.

---

## 3. Line-by-Line Mathematical Verification

1. **Lemma 1 (Bisimulation Finiteness = Trace Regularity, L34–50):** All four implications $(2) \Rightarrow (1) \Rightarrow (3) \Rightarrow (4) \Rightarrow (2)$ are airtight; crucially, $(1) \Rightarrow (3)$ handles possibly nondeterministic finite LTSs $\mathcal{F}$ cleanly via symmetry and transitivity of $\sim$, and $(4) \Rightarrow (2)$ constructs the exact partial deterministic finite Myhill–Nerode LTS on nonempty prefix-closed quotients.
2. **Lemma 2 (Unbottomed Dynamics, $M$, $G$, and $P_{v_0}$, L56–95):**
   - Prefix-invariance of $\mathcal{T}_+(P)$ and $\mathcal{T}_*(P)$ holds even under overwriting $\mathrm{swap}_w$ because stacks stay in $\Gamma^+$ prior to the final pop.
   - Left-to-right popping homomorphism $M(u_1 u_2) = M(u_1) \circ M(u_2)$ is exact because top is on the left and each transition decreases height by at most 1.
   - Subsemigroup closure of $G(s, x)$ uses the right concatenation order $(s, x) \xrightarrow{w_2}_+ (s, x v_2) \xrightarrow{w_1}_+ (s, x v_1 v_2)$.
   - Prefix-agreement with strict $|u| > |y|$ guarantees at least one symbol of $u$ remains untouched throughout reading $y$.
   - Functional bisimulation $\Phi((q, j), \gamma\perp) = (q, \gamma \cdot c_j \cdots c_{d-1} \cdot v_0^\omega)$ on $P_{v_0}$ matches $\mathcal{T}_\omega(P)$ transition-for-transition for both $\gamma \in \Gamma^+$ and $\gamma = \varepsilon$ (including $d = 1$, $w = \varepsilon$ via $\mathrm{swap}_\perp(\perp) = \perp$, and phase wrap $(j+1) \bmod d$); non-injectivity (e.g. $v_0 = AB$ or $v_0 = A$) does not impair bisimulation preservation.
3. **Lemma 3 (Universal Collapse & $v_0$-Independence, L113–138):**
   - General collapse claims (i) and (ii) were tested adversarially against two non-commuting words $v_0, v_1 \in G(s, x)$, states $p^* \in P_\infty(s, x)$ witnessed ONLY via $v = v_1 \neq v_0$ (with $(p^*, p^*) \notin M(v_0)$), overwriting $\mathrm{swap}_w$, and dead/non-popping tails.
   - Because Claim (ii) applies to **any** $\eta \in \Gamma^*\perp \cup \Gamma^\omega$ with $L(s, x \eta) \in \mathrm{REG}$ using $p^*$'s own witness $v \in G(s, x)$ (never assuming $(p^*, p^*) \in M(v_0)$), applying it to $\eta = \delta$, $\eta = v_0^\omega$, $\eta = z v_0^\omega$ (reachable from $(s, x v_0^\omega)$ hence regular), and $\eta = v_1^\omega$ (a left-quotient of $L(s, x v_0^\omega)$ by Claim (i) hence regular) yields $L(p^*, \delta) = L(p^*, v^\omega) = L(p^*, v_0^\omega) = L(p^*, z v_0^\omega) = L(p^*, v_1^\omega)$ unconditionally.
4. **Lemma 4 (Sufficiency $\Omega^*(P) \subseteq \mathrm{Reg}(P)$, L141–194):**
   - Height bound $H_{\max} = \max(|\beta|, 1) + K + (K - 1)|Q|^2|\Gamma| + 1$ guarantees $|T_{\mathrm{lwm}}| \ge |Q|^2|\Gamma| + 1$ and $|\gamma_{\tau(h)}| \ge \max(|\beta|, 1) + 2 \ge 3$ (so $\mathrm{top}_1(\gamma_{\tau(h)}) \in \Gamma$, never $\perp$).
   - Strict low-water marks yield strictly increasing heights $|\gamma_{t_1}| < \cdots < |\gamma_{t_L}| < |\gamma_N|$ ($L = |Q| + 1$), ensuring $\gamma = \alpha v_{L-1} \cdots v_1 \delta$ with $v_a \in G(s, x)$ and $(s, x) \xrightarrow{u_{\mathrm{top}}}_+ (q, \alpha)$.
   - Crucially, $|\alpha|$ and $|v_{L-1} \cdots v_1|$ need **not** be bounded: once $L(q, \alpha v_{L-1} \cdots v_1 \delta) = L(q, \alpha v_{L-1} \cdots v_1 v_0^\omega)$ is proved, reachability $(s, x v_0^\omega) \to^* (q, \alpha v_{L-1} \cdots v_1 v_0^\omega)$ places $L(q, \gamma)$ inside the **uniformly finite** set $F_{s, x}$ of left-quotients of $L(s, x v_0^\omega)$.
   - All pigeonhole indices $0 \le a < b \le L - 1$ (including $a = 0$ with $z = \varepsilon$ and $b = L - 1$ with $u = \varepsilon$) check out exactly: $(s, p^*) \in M(x u) \implies (s, p^*) \in M(x)$, $(p^*, p^*) \in M(v)$, so $p^* \in P_\infty(s, x)$, while $(s, x \delta_a) = (q_{t_{a+1}}, \gamma_{t_{a+1}}) \in \mathrm{Post}^*_P(r, \beta)$ contradicts $L(p^*, v_a \cdots v_1 \delta) \neq L(p^*, v_a \cdots v_1 v_0^\omega)$ via Lemma 3(2).
5. **Theorem 5 (Effective Decidability, L198–230):**
   - Step 1 ($M(y)$ fixpoint), Step 2 ($P_{\mathrm{tag}}$ BEM $\mathrm{Post}^*$ and $\varepsilon$-free $N_{s, x}$ for $G(s, x)$), Step 3 ($P_\infty(s, x)$ product BFS), Step 4 (DPDA conversion with optional accepting $q_{\mathrm{init}} \xrightarrow{\varepsilon} ((s, 0), x\perp)$ for Stearns 1967 / Valiant 1975, effective enumeration / DFA non-accepting stripping for $D_0$, and $\mathrm{Post}^*$ on $P_{v_0} \times D_0$ for $D_{p^*}$), Step 5 ($\mathrm{Pre}^*$ on $P \times D_{p^*}$ and $\mathrm{Pre}^*_P$ saturation, with $\mathrm{Mis}(\widehat{P}, D)$ corrected on L223), and Step 6 ($L(N_{\mathrm{post}}) \not\subseteq L(N_{\mathrm{bad}})$) are all constructively sound.

---

## 4. Computational Verification Audit

### 4.1 Target-Local Verifier ([verify.py](verify.py))

Audited all 1,806 lines of [verify.py](verify.py): pure integer arithmetic (`+`, `-`, `*` only; AST-audited imports strictly `['ast', 'signal', 'sys']`, zero floats/complex/division/modulo/pow/bitwise/dynamic calls), `signal.alarm(30)`, zero mocks. Every regular LTS learned by `learn_lts_rs` is certified via exact BEM `Pre*` (`find_lts_counterexample(...) is None`). Re-executed in Pass 2 across `PYTHONHASHSEED=1, 2, 3` (`.venv/bin/python -u -B -W error targets/broadbent-goller-fsttcs2012.160-det-lo10/verify.py`); all three runs exited `0` with zero warnings, zero `__pycache__`, and identical stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=16350
SUITE1_OPS_BEM_PTAG=PASS duality_hits=5 g_words_checked=120 v0=('Y',)
SUITE2_HOM_PINF=PASS pairs=441 pinf=['p*']
SUITE3_PHI_BISIM=PASS steps_ab=45 steps_abc=40 noninj=AB,A
SUITE4_TORTURE_AND_LO10=PASS cases=9 bounds=108 yes=('qreg', ()) no=False
SUITE5_NEGATIVE_CONTROLS=PASS d0_mut=3 fbad_caught=True phase_bug_caught=True
ALL_BROADBENT_LO10_CHECKS_PASSED
```

### 4.2 Independent Adversarial Fuzzing

An independent fuzz script (`PYTHONHASHSEED=1`, `-u -B -W error`, `RC=0`) generated 45 random deterministic real-time $1$-PDAs (2–3 states, overwriting `swap_w` up to length 3, vacuous `pop_1(BOT)` rules), tested 77 distinct $(v_0, v_1)$ pairs in $G(s, x)$ for Lemma 3(2) regularity and $z$-invariance (via exact `Pre*` and bounded trace checks), and tested 360 configurations for $\Omega^*(P) = \mathrm{Reg}(P)$ (275 certified regular via exact `Pre*` DFAs, 85 confirmed non-regular, zero counterexamples):

```text
INDEP_FUZZ=PASS pdas=45 lemma3_v0v1=77 omega_checks=360 true_cert=275 false_wit=85
INDEP_BROADBENT_AUDIT_COMPLETE
```

---

## 5. Pass-2 Resolution Verification (`PASS`)

All four Pass-1 pre-promotion nits were re-checked directly against the updated [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) and are **fully resolved** with zero regressions:

1. **Nit 1 — $\mathrm{Mis}(\widehat{P}, D)$ set notation ([PROOF.md](PROOF.md) L223): RESOLVED.** Line 223 now reads `y \in \Gamma \cup \{\perp\},\; \eta \in \Gamma^*\perp \cup \{\varepsilon\} \text{ with } y\eta \in \Gamma^*\perp`, cleanly covering both non-bottom top symbols ($y \in \Gamma, \eta \in \Gamma^*\perp$) and bottom-only stacks ($y = \perp, \eta = \varepsilon$).
2. **Nit 2 — Göller–Parys (`arXiv:2005.06285`) conference venue ([TARGET.md](TARGET.md) L46; [PROOF.md](PROOF.md) L11, L234): RESOLVED.** All three citations now accurately report *LICS 2020*, pp. 521–534, `doi:10.1145/3373718.3394827`, with no remaining wrong conference venue.
3. **Nit 3 — Jančar (`arXiv:1305.0516v3`) title and journal citation ([TARGET.md](TARGET.md) L46; [PROOF.md](PROOF.md) L11, L233): RESOLVED.** All three citations now give the exact title *"Deciding semantic finiteness of pushdown processes and first-order grammars w.r.t. bisimulation equivalence"*, *J. Comput. System Sci.* **109**:22–44 (2020; online Oct 2019, `doi:10.1016/j.jcss.2019.10.002`; prelim. *MFCS* 2016).
4. **Nit 4 — Target staging, page range, and relative cross-links ([TARGET.md](TARGET.md) L3, L25, L39–41; [PROOF.md](PROOF.md) L3, L200): RESOLVED.** The stale placeholder line has been removed from [TARGET.md](TARGET.md) and replaced with explicit links to [verify.py](verify.py) (including its exact verification marker `ALL_BROADBENT_LO10_CHECKS_PASSED`) and [AUDIT.md](AUDIT.md); the primary-source page range on L25 now reads `pp. 167–168 (PDF pp. 8–9)`; and [PROOF.md](PROOF.md) L3 now links [TARGET.md](TARGET.md) and [verify.py](verify.py) cleanly via relative paths.

Hygiene check confirmed across [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), and [AUDIT.md](AUDIT.md): balanced display-math and inline-math delimiters, zero local-file URIs or non-canonical arXiv export URLs, zero broken relative links, and zero `__pycache__` artifacts.

**Final Verdict: `PASS`.**
