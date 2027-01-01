# Blind Adversarial Audit (Pass 2): `maneth-1405.5597-kvalued-ntt-equiv`

- **Verdict:** `PASS` *(Pass-2 verification confirms all five Pass-1 minor nits have been cleanly repaired in [PROOF.md](PROOF.md) and [verify.py](verify.py) with zero regressions and zero remaining mathematical, logical, or hygiene defects.)*
- **Audited files:** [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py)
- **Primary source verified:** Sebastian Maneth, *"Equivalence Problems for Tree Transducers: A Brief Survey"*, `arXiv:1405.5597v1` (*Proc. AFL 2014*, *EPTCS* **151**:74–93, `doi:10.4204/EPTCS.151.5`), `S_Maneth.tex` (`L190–191`, `L205–257`, `L560–650`, `L810–850`) and `S_Maneth.bbl` (`Esik81`, `Seidl94`, `sei2014`).

---

## 1. Executive Summary

[PROOF.md](PROOF.md) gives a complete, self-contained, and rigorous proof of **decidability of inclusion, equivalence, and $k$-valuedness** for $k$-valued nondeterministic top-down tree transducers (`NTT` and `NTT^R`, $\varepsilon$-free, copying and deleting allowed, ranked finite ordered trees, multiple initial states $|I| \ge 1$), together with decidability of inclusion and equivalence for finite-valued `NTT`s / `NTT^R`s even when $k$ is not supplied in the input. It settles the verbatim open question in `S_Maneth.tex` (§4, `L598–605`) while explicitly disclaiming decidability of *finite-valuedness* (unknown $k$) and elementary complexity upper bounds.

All five Pass-1 precision and staging nits — including the $|I| \ge 2$ root-only Myhill–Nerode state merge in `Theorem 4.1` Step 5, lookahead attribution and dummy-rule exclusion in `Theorem 4.1` Step 4, copying-dependent output contexts $C_{p, w}[\cdot]$ and reachability-depth / simultaneous-witness bounds in `Corollary 3.2(2)` / `Theorem 4.2` / `Theorem 5.2`, minimal-size pumping in `Lemma 3.1(2)` and trimmed $A_{\mathrm{enum}}$ in `Theorem 5.2`, and clean staging with the non-mock `TEST 5` regression check in [verify.py](verify.py) — are verified resolved directly against the diff with zero regressions.

---

## 2. Pass-2 Verification of All Pass-1 Nit Fixes

1. **Nit 1 (`Theorem 4.1` Step 5, [PROOF.md](PROOF.md) `L135`, `L150–154`) — RESOLVED:**
   - `L135` explicitly states that $A'$ tracks exact domains of all `DTT^R` side-calls of $M'$.
   - `L150–152` refine $B_{\mathrm{keep}}$ by taking its Cartesian product with the $(|Q_{\mathrm{tuple}}| + 1)$-state deterministic bottom-up automaton recording the source tuple state $\vec{p} \in Q_{\mathrm{tuple}}$ of the node's root rule label (or $\bot$). Because refinement only splits each state's count into nonnegative summands totaling at most the unrefined count, $0 \le c(u, b) \le k$ still holds identically for every $b \in Q_B^{\mathrm{useful}}$, while $\vec{p}(b)$ is now carried directly in the product coordinate and is strictly unique even for depth-$0$ root-only final states $b \in F_B$ when $|I| \ge 2$.
   - `L153–154` fix a total order over **both** spine-terminating summands $(r, \mathrm{None})$ (weight $1$) and spine-continuing summands $(r, b_i)$ (weight $c(u_i, b_i)$), and explicitly verify that at the root of $s = \sigma(s_1, \dots, s_r)$, $(\sigma, \vec{\alpha})$ determines the root $A_{\mathrm{cnt}}$-state in **one step** (no $\varepsilon$-rules) and immediately executes the unique root rule $r_0$.
2. **Nit 2 (`Theorem 4.1` Step 4, [PROOF.md](PROOF.md) `L149`) — RESOLVED:**
   - Correctly attributes $B^{(C)}(\widehat{F}_i, \widehat{F}_j)$'s lookahead to $A_{\mathcal{R}_{k+1}}$ refining $A'$ (clarifying that $A_{S_{i, j}}$ is used only in the completeness proof to select the accepting run).
   - Gives the explicit top-down induction on any accepting run of $B^{(C)}(\widehat{F}_i, \widehat{F}_j)$ on $\hat{s} = (s, \rho_1, \dots, \rho_{k+1}) \in S_{i, j} \subseteq \mathcal{R}_{k+1}$: every equation in $\Gamma_u$ involves only states evaluated on valid subtrees of $\rho_i, \rho_j$ (and side-calls whose domains are tracked by $A'$), so no dummy completion rule ever fires and every substituted rule depends solely on $(\sigma, \rho_i, \rho_j)$ and $A'$, guaranteeing projection preserves an accepting run of $B^{(C)}(\widehat{F}_1, \widehat{F}_2)$ on $(s, \rho_i, \rho_j)$.
3. **Nit 3 (`Corollary 3.2(2)` `L130`, `Theorem 4.2` `L163–165`, `Theorem 5.2` `L190`) — RESOLVED:**
   - `L130` and `L190` fix $w \in L_\rho$ (resp. $L_\tau$) first, plug fixed off-path sibling trees into $C_{\mathrm{in}}[w]$, and plug greedy productive outputs into all off-path state calls (including ancestor copies of $w$) to obtain a $w$-dependent injective single-hole output context $C_{p, w}[\cdot]$ (resp. $C_{q, w}[\cdot]$), establishing $|M_p(w)| \le |M_q(C_{\mathrm{in}}[w])|$ cleanly under copying.
   - `L163` proves $\prod_{a=1}^\ell |M_{p_a}(s)| \le k$ by explicit induction on reachability depth of $(\vec{p}, \tau)$ via injectivity of multi-hole contexts $(t_1, \dots, t_\ell)$.
   - `L165` proves $\prod_{i=1}^r v_i \le k$ cleanly by plugging witness trees $s_i^* \in L_{\tau_i}$ attaining each integer maximum $v_i$ simultaneously into $s^* = \sigma(s_1^*, \dots, s_r^*) \in L_\tau$.
4. **Nit 4 (`Lemma 3.1(2)` `L120`, `Theorem 5.2` `L185`) — RESOLVED:**
   - `L120` picks $v_\rho \in S_\rho$ of minimal **size** $|v_\rho|$ (pumping down any repeated-$A_S$-state path strictly decreases $|v_\rho|$, forcing $\operatorname{height}(v_\rho) \le |Q_{A_S}| - 1$), and explicitly states that RHS edge-height $M$ treats state calls $q'(x_i)$ as rank-$0$ leaves.
   - `L185` trims $A_{\mathrm{enum}}$ ($L_\tau \neq \emptyset$) and checks totality of each `DTT^R` $V$ on $L_\tau$ via effective regular inclusion $L_\tau \subseteq \operatorname{dom}(V)$.
5. **Nit 5 (Staging & `TEST 5` in [verify.py](verify.py) `L984–1037`) — RESOLVED:**
   - [PROOF.md](PROOF.md) links exclusively to [TARGET.md](TARGET.md) and [verify.py](verify.py), includes the explicit verification-status disclaimer (`L4`), and passes full markdown hygiene (`0` absolute file-URI links, `0` internal/draft/scratch identifiers, balanced display-math `26` and inline-math `2288` delimiters).
   - `TEST 5` (`test_multi_init_root_refinement`) in [verify.py](verify.py) genuinely constructs the $|I| = 2$ root-only merge witness (`q0(a) -> a`, `q1(a) -> b`), verifies that unrefined minimal `B_keep_min` merges both source tuple states `{('q0',), ('q1',)}` into `b_acc`, applies the $(|Q_{\mathrm{tuple}}| + 1)$-state product refinement `B_keep_refined`, checks unique $\vec{p}(b)$ for every refined useful state, checks `0 <= c(u, b) <= 2` in `A_cnt`, and checks clamped 1-step root selectors `U_1, U_2` recover `{('a',), ('b',)}` exactly.

---

## 3. Core Proof & Source-Fidelity Summary

1. **Primary source & novelty:** Verbatim statement in [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) matches `S_Maneth.tex:L598–604`; all model definitions (`NTT`, `NTT^R`, ranked trees, $\varepsilon$-free copying/deleting, independent occurrence expansion, edge-height convention shift) and cited DOIs (`10.4204/EPTCS.151.5`, `10.1007/BF01192143`, `10.1142/s0129054115400134`, `arXiv:1503.09163`) are verified exact. OpenAlex (`W2058236954`, `W2281584729`) and web checks confirm no prior resolution of $k$-valued top-down tree transducer equivalence (Seidl 1994 is bottom-up only; Seidl–Maneth–Kemper 2015/2018 is deterministic tree-to-string; Boiret–Manuel–Stankovič 2018 is MSO unordered forests / register automata; Muscholl–Puppis 2019 is finite-valued streaming string transducers).
2. **Mathematical soundness across §§1–5:**
   - **§1 (`Lemma 1.1`):** Prefix-free Lukasiewicz weight + unary-delimited binary code + row-sum decoding in $\mathrm{SL}_2(\mathbb{Z}_{\ge 0})$ establish injectivity and multiplicativity of $\Psi : T_\Delta \hookrightarrow \mathrm{SL}_2(\mathbb{Z})$.
   - **§2 (`Lemma 2.1`, `Theorem 2.2 DISJ-RCP`):** All four Zariski claims (Noetherianity via $V(I(Z)) = Z$, $\overline{S_1 \times \dots \times S_r} = \overline{S_1} \times \dots \times \overline{S_r}$, irreducibility of $W_1 \times W_2$, polynomial images) hold directly over $\mathbb{Q}$-points without algebraic closure; dummy completion $c_0$ on missing triples makes every state total on $T_\Sigma$ unchanged on $L$, polynomial $\Phi_{\sigma, \vec{\tau}}$ handles copying/deleting, and the non-effective irreducible-component automaton $\widehat{A}$ yields a genuine regular cover $S_1, \dots, S_m \subseteq L$.
   - **§3 (`Lemma 3.1`, `Corollary 3.2`):** $B^{(C)}(F, G)$ (including Case 2b cross-variable constants) is sound and complete under linear $+M$ height growth even with exponential-size copying; dual semi-decision avoids any $C_0$ circularity; single-valuedness of $M_q|_{L_\tau}$ reduces cleanly to $m = 1$.
   - **§4 (`Theorems 4.1 & 4.2`):** Lexicographic spine order $<_{\mathrm{lex}}$, regular $\sim_C$-minimization $L_{\mathrm{keep}}^{(C)}$, `DISJ-RCP` projection to $k$-ambiguity, refined $B_{\mathrm{keep}}$ + $A_{\mathrm{cnt}}$ ($0 \le c(u, b) \le k$) + synchronized clamped total `DTT^R`s $U_1, \dots, U_k$ (`Theorem 4.1`), combined with strong induction on $k$ via Case 0 / Case 1 (root-symbol-preserving $\widetilde{T}_i$ for $v_i \le \lfloor k/2 \rfloor$) / Case 2 (exact $\le \lfloor \log_2 k \rfloor$ union identity bypassing regularity of $\{s : |M_q(s)| = 1\}$) (`Theorem 4.2`), are completely sound.
   - **§5 (`Theorems 5.1 & 5.2`):** Effective inclusion/equivalence for $k$-valued `NTT^R`s, sound and complete local rule-closure certificate $(\clubsuit)$ (independent occurrence choices) deciding $k$-valuedness, and dovetailed finite-valued inclusion/equivalence without knowing $k$ are completely sound.

---

## 4. Computational Verification Receipt

Executed [verify.py](verify.py) directly under `.venv/bin/python -u -B -W error` (in-script `signal.alarm(30)`, `NO_PYCACHE=OK`) for `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2` (and confirmed identical on `PYTHONHASHSEED=3`):

- **Exit code:** `0` across all seeds (`< 0.05s`, zero warnings, `NO_PYCACHE=OK`).
- **Verbatim output (byte-identical across all seeds):**
  - `TEST 1 (SL_2(Z) preorder embedding, rank-3 & single-const): PASS (distinct=74, h3=88)`
  - `TEST 2 (B^(C), SL_2(Z) Phi, Case 2b global+restricted, parity, diag=[(0, 0), (1, 1), (2, 2)]): PASS`
  - `TEST 3a (k=2 diverging-spine L_keep^(0) + A_cnt + clubsuit): PASS (|L|=18, max_runs=5->2)`
  - `TEST 3b (cyclic-lag C=0,1,2={0: 4, 1: 2, 2: 2} & copying C=1 L_keep->A_cnt->U1,U2): PASS`
  - `TEST 4 (k=4 copy+branch n=44, 3-copy rot, k=2 flip, clubsuit trap): PASS`
  - `TEST 5 (|I|=2 root-only merge refinement, unique p(b), A_cnt<=2, U1/U2): PASS`
  - `AST_SELF_AUDIT=PASS imports=['ast', 'itertools', 'signal'] bad=0 nodes=9636`
  - `ALL_MANETH_VERIFIER_CHECKS_PASSED`
