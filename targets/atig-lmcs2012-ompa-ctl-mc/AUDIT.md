# Independent Blind Audit Report: `atig-lmcs2012-ompa-ctl-mc`

- **Auditor:** `audit-1` (strictly blind Pro R1 review + R2 promotion/rescope delta audit; `novelty-gate2*` NOT read)
- **Verdict:** **R2 PASS** (R1 PASS `#3275` + R2 delta PASS; `0` blocking defects; `N1`–`N4` resolved in `PROOF.md`, `N5` remains a harmless comment/coverage nit in `verify.py`; 3 honest caveats/residuals `R1`–`R3`)
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/atig-lmcs2012-ompa-ctl-mc/verify.py` (exit `0`)

## Audited File Digests (SHA-256)

| File | SHA-256 | Short | Round |
|---|---|---|---|
| `targets/atig-lmcs2012-ompa-ctl-mc/TARGET.md` | `228dc0a9c7f4015578c9e77b837e045c952b45976c714dafa001bbe0b7e6118b` | `228dc0a9` | R2 (promoted) |
| `targets/atig-lmcs2012-ompa-ctl-mc/PROOF.md` | `ea4b8c2b003543ead09f5a8ee1c254ff3e3a0dd6b42ff2ef1c17b33b28a5f5c1` | `ea4b8c2b` | R2 (promoted) |
| `targets/atig-lmcs2012-ompa-ctl-mc/verify.py` | `9cbd2c599a3a969f371c1c32c7ada8d7f69470bd1e8b8347abdf0066f29df125` | `9cbd2c59` | R2 (byte-identical to `notes/scout-2-verify.py`) |
| `targets/atig-lmcs2012-ompa-ctl-mc/TARGET.md` (R1 pre-promotion) | `8415532a9e21925b0122c9214faee10ad24551acdecbad2d53f760c1962be360` | `8415532a` | R1 |
| `targets/atig-lmcs2012-ompa-ctl-mc/notes/scout-2-proof.md` | `829b4dcc725f0bda5fc29b70d51645287a1ccf38b03878e1125b72899470ccb8` | `829b4dcc` | R1 |
| `targets/atig-lmcs2012-ompa-ctl-mc/notes/scout-2-verify.py` | `9cbd2c599a3a969f371c1c32c7ada8d7f69470bd1e8b8347abdf0066f29df125` | `9cbd2c59` | R1 |
| `tools/.arxiv_cache/eprint/1209.1916.src` | `295263d3634e9f55926f5aed46f7806925f290aafde7ab9f07cdb6b477f91867` | `295263d3` | Primary source |

## 1. Primary-Source Statement Fidelity

Verified verbatim against unpacked `tools/.arxiv_cache/eprint/1209.1916/main.tex` (camera-ready source of Mohamed Faouzi Atig, *"Model-Checking of Ordered Multi-Pushdown Automata"*, *Logical Methods in Computer Science* **8**(3:20):1–31, 2012, `doi:10.2168/LMCS-8(3:20)2012`, `arXiv:1209.1916v2`):

- **Open Question (Section 7, `main.tex:L1993`, p. 29):** *"It may be interesting to see if our approach can be extended to solve the global model-checking problem for branching time properties expressed in CTL or CTL$^*$ by adapting the constructions given in [BEM97, FWW97] for standard pushdown automata."* Exact match with `TARGET.md` and `notes/scout-2-proof.md`.
- **Model & Automaton Definitions:**
  - `Def. 3.1` (`main.tex:L642–673`): $n \ge 1$, $|\alpha_i| \le 2$, $\gamma_i \neq \bot \implies \alpha_i \in (\Gamma \setminus \{\bot\})^*$, $\gamma_i = \bot \implies \alpha_i = \alpha'_i \bot$ with $\alpha'_i \in (\Gamma_\varepsilon \setminus \{\bot\})$, $\gamma_0 \in \Gamma \setminus \{\bot\}$ (so $\Gamma \setminus \{\bot\} \neq \emptyset$ is guaranteed).
  - `§3.2` (`main.tex:L705–708`): $M$-automata are FSAs (with $\varepsilon$-transitions allowed by §2, `main.tex:L286`) with $I_M = Q$ accepting $w_1 \cdots w_n \in \mathrm{Stack}(M)^n$, effectively closed under all Boolean operations.
  - `Def. 3.2` (`main.tex:L714–720`): `OMPA` ordering condition ($\gamma_1 = \dots = \gamma_{i-1} = \bot$, $\gamma_i \in \Gamma_\varepsilon$, $\gamma_{i+1} = \dots = \gamma_n = \varepsilon$).
  - `Def. 3.3` (`main.tex:L744–780`): Normal-form `OMPA` (Type 1: pop $\gamma \in \Gamma$ from stack 1, push $\alpha_1$ obeying Def. 3.1 and $\alpha_j \in \Gamma_\varepsilon \setminus \{\bot\}$ on $j \in [2, n]$; Type 2: pop $\bot$ on $1..i-1$ and $\gamma \in \Gamma \setminus \{\bot\}$ on $i \in [2, n]$, push $\gamma'\bot$ with $\gamma' \in \Gamma \setminus \{\bot\}$ on stack 1, $\bot$ on $2..i-1$, $\varepsilon$ on $i..n$).
  - `Theorem 6.3` (`main.tex:L1944–1955`): For any normal-form `OMPA` $M$ with labeling $\Lambda : Q \to 2^{\mathrm{Prop}}$ (and $\Sigma = \Delta$, `main.tex:L1790`) and any `LTL` formula $\varphi$, effectively constructs an $M$-automaton recognizing $\{c \in \mathrm{Conf}(M) \mid \exists \text{ infinite run of } T(M) \text{ from } c \text{ NOT satisfying } \varphi\}$.
- **Fidelity Assessment:** The theorem in `notes/scout-2-proof.md` solves the global `CTL` and `CTL*` model-checking problem for **arbitrary** `OMPA`s (Defs. 3.1–3.2, without assuming $M$ starts in normal form) under infinite-run semantics (matching §6.2 of Atig *LMCS 2012*), constructing an $M$-automaton $\mathcal{A}_\varphi$ recognizing $\mathrm{Sat}_M(\varphi)$. All hypotheses of Theorem 6.3 are satisfied strictly when invoked in Step 4.

## 2. Line-by-Line Mathematical Verification

1. **Syntax, Base Case, & Boolean Connectives (`notes/scout-2-proof.md:L47–57`):**
   - Functionally complete `CTL*` syntax (`p`, `\neg`, `\wedge`, `E`, `X`, `U`). Under infinite-run semantics (even with deadlocks), $\mathrm{A}\psi \equiv \neg\mathrm{E}\neg\psi$ holds identically.
   - Base case $p \in \mathrm{AP}$ (`L56`): the explicit $(n+1)$-layer $M$-automaton with states $Q \cup \{r_1, \dots, r_n\}$ accepts $w_1 \cdots w_n \in \mathrm{Stack}(M)^n$ from $q$ iff $p \in \Lambda(q)$ and rejects words with $\neq n$ copies of $\bot$ (verified for $n = 1$ and $n \ge 2$).
   - Boolean connectives (`L57`): effective closure of $M$-automata under complement relative to $\mathrm{Conf}(M)$ and intersection follows from Atig §3.2 (`main.tex:L708`).
   - Deadlock-stuttering remark (`L41`): verified! Enabledness of every `OMPA` transition depends strictly on $(q, \mathrm{top}(w_1), \dots, \mathrm{top}(w_n))$; tracking $\mathrm{top}_j \in \Gamma$ in the finite stack summary $S$ identifies deadlocked configurations inside $\widehat{Q}$, allowing stutter self-loops without altering existing runs.

2. **Step 1 — Transition-Monoid Bottom-to-Top Encoding & Claim 1 (`L59–105`):**
   - For each maximal state subformula $\theta_r$ ($1 \le r \le m$), $\mathcal{A}_r$ may contain $\varepsilon$-transitions; defining $B_r(\gamma) := E_r T_r(\gamma) E_r$ with $E_r^2 = E_r$ guarantees $(B_r(w))_{u,v} = 1 \iff w \in L(\mathcal{A}_r(\{u\}, \{v\}))$ for every nonempty $w \in \Gamma^+$ (and every $w_j \in \mathrm{Stack}(M)$ has $|w_j| \ge 1$).
   - Left-multiplication orientation verified: stack words are top-to-bottom ($\gamma_k \cdots \gamma_1 \bot$, matching `main.tex:L633–637`), and $\sigma(\gamma w') = \delta(\sigma(w'), \gamma)$ left-multiplies $B_r(\gamma) B_r(w') = B_r(\gamma w')$, so $X_{1,r} \cdots X_{n,r} = B_r(w_1 \cdots w_n)$ matches Atig §3.2 left-to-right $M$-automaton acceptance.
   - Emptiness bit $e \in \{0, 1\}$ in $S$ ensures $\sigma(w) = s_\bot \iff e = 1 \iff w = \bot$, even when $m = 0$ ($S = \{()\} \times \{0, 1\}$) or distinct stacks collide in the matrix monoid.
   - `L_valid` automaton (`L97–102`): finite state set of size $O(|Q| \cdot |S|^n)$; starting from $(q, s_1, \dots, s_n) \xrightarrow{\varepsilon} (1, s_1, \dots, s_n)$, accepts ONLY words in $\mathrm{Stack}(\widehat{M})^n$ (zero outgoing edges from $q_{\mathrm{ok}}$ and zero transitions on stack markers); right-to-left induction from each $\bot$ forces $\hat{w}_j = \mathrm{enc}(\pi(\hat{w}_j))$ and $s_j = \sigma(\pi(\hat{w}_j))$ for all $j \in [1, n]$. Claim 1 is **sound**.

3. **Step 2 — Annotated `OMPA` $\widehat{M}$ & Claim 2 (`L107–126`):**
   - Checked all three per-stack subcases ($\gamma_j = \varepsilon$, $\gamma_j = \bot$, $\gamma_j \in \Gamma \setminus \{\bot\}$), including push ordering $\beta_2 \beta_1 \mapsto (\beta_2, \delta(s, \beta_1))(\beta_1, s)$ and Def. 3.1/3.2 preservation. Because $\Gamma \setminus \{\bot\} \neq \emptyset$ (Def. 3.1 requires $\gamma_0 \in \Gamma \setminus \{\bot\}$), dummy $\hat{\gamma}_0 \in \widehat{\Gamma} \setminus \{\bot\}$ always exists.
   - At any valid $\mathrm{enc}(c)$, the $\gamma_j = \bot$ guard $s_j = s_\bot$ holds iff $w_j = \bot$, and for $\gamma_j \in \Gamma \setminus \{\bot\}$ the top symbol $(\gamma_j, \sigma(w'_j))$ of $\mathrm{enc}(w_j)$ uniquely forces $s_{\mathrm{prev}} = \sigma(w'_j)$ (satisfying $\delta(\sigma(w'_j), \gamma_j) = \sigma(w_j)$). Claim 2 (exact transition-system isomorphism on $\mathrm{enc}(\mathrm{Conf}(M))$) is **sound**.

4. **Step 3 — Normal Form $\widehat{M}_{\mathrm{nf}}$ & Claim 3 (`L128–143`):**
   - Audited all four cases (`A`, `B`, `C`, `D`) against both Def. 3.1 and Def. 3.3 for general $n \ge 1$ (including $n = 3$ with $i = 2, 3$):
     - **Case A** ($i = 1, \hat{\gamma}_1 \in \widehat{\Gamma}$): both $\hat{\gamma}_1 \neq \bot$ and $\hat{\gamma}_1 = \bot$ emit 2 valid Type-1 rules; push order $\beta_j$ then $\beta'_j$ yields $\beta'_j \beta_j = \alpha_j^{\mathrm{push}}$ on every stack $j \in [2, n]$.
     - **Case B** ($i = 1, \hat{\gamma}_1 = \varepsilon$): all three lengths $|u| \in \{2, 1, 0\}$ and both top-symbol cases $\xi \neq \bot$ and $\xi = \bot$ emit 2 valid Type-1 rules; helper state $h_{\hat{t}, \xi, 1}$ is uniquely forced by stack 1's top symbol $\xi \in \widehat{\Gamma}$.
     - **Case C** ($i \ge 2, \hat{\gamma}_i \in \widehat{\Gamma} \setminus \{\bot\}$): Step 1 is a valid Type-2 rule pushing $m_{\hat{t}}\bot$ on stack 1 and preserving $\bot$ on stacks $2..i-1$; Steps 2–3 are valid Type-1 rules pushing $\beta_j, \beta'_j$ on stacks $2..n$ (for $2 \le j < i$, $|\alpha_j^{\mathrm{push}}| \le 1$ forces $\beta_j = \varepsilon$ and $\beta'_j = \alpha_j^{\mathrm{push}}$, restoring $\alpha_j^{\mathrm{push}}\bot = \hat{\alpha}_j$) and $\alpha_1^{\mathrm{push}}$ onto $\bot$ on stack 1.
     - **Case D** ($i \ge 2, \hat{\gamma}_i \in \{\varepsilon, \bot\}$): emits 2 valid Type-1 rules matching Case A with $\hat{\gamma}_1 = \bot$ gated on $e_1 = \dots = e_{i-1} = 1$ (and $e_i = 1$ if $\hat{\gamma}_i = \bot$). On valid configurations $\mathrm{enc}(c) \in L_{\mathrm{valid}}$, $e_j = 1 \iff \hat{w}_j = \bot$, so Case D fires iff $\hat{t}$ fires, and every reachable $\mathrm{real}$-configuration from $\mathrm{enc}(c)$ remains in $L_{\mathrm{valid}}$ (invalid configurations are unreachable from $\mathrm{enc}(c)$ and discarded by $L_{\mathrm{valid}}$ in Step 4).
   - Every helper state has unique deterministic progression terminating in $\hat{q}' \in \widehat{Q}$ in $2$ or $3$ total steps with zero remaining stack markers and no helper cycles.
   - Structural induction confirms $\widehat{\pi}[i_k..] \models \mathrm{tr}(\alpha) \iff \pi[k..] \models \alpha$ at every $\mathrm{real}$ index $i_k$ (including nested `X` and `U` and deadlocks, where neither $T(M)$ nor $T(\widehat{M}_{\mathrm{nf}})$ has an infinite run), and exact node counting confirms $|\mathrm{tr}(\psi)| \le 7|\psi|$. Claim 3 is **sound**.

5. **Step 4 — Theorem 6.3 Extraction, $L_{\mathrm{valid}}$ Intersection, & Claim 4 (`L145–165`):**
   - Applying Atig Theorem 6.3 (`main.tex:L1944–1955`) to $\widehat{M}_{\mathrm{nf}}$ and $\neg\mathrm{tr}(\psi)$ returns an $\widehat{M}_{\mathrm{nf}}$-automaton $\mathcal{A}_{\mathrm{res}}$ recognizing exact existential infinite-run satisfaction of $\mathrm{tr}(\psi)$.
   - Intersecting with $L_{\mathrm{valid}}$ (which has no transitions on markers $m_{\hat{t}}, m'_{\hat{t}}$, no outgoing transitions from helper states, and no incoming transitions to $\widehat{Q}$) yields $\mathcal{B}$ over alphabet $\widehat{\Gamma}$ with initial states $\widehat{Q}$.
   - Projecting labels via $\pi$ (preserving $\varepsilon$-transitions since $\pi(\varepsilon) = \varepsilon$) and prepending $q \xrightarrow{\varepsilon} (q, s_1, \dots, s_n)$ from fresh disjoint initial states $Q$ yields $\mathcal{A}_{\mathrm{E}\psi}$. Both inclusions ($\supseteq$ and $\subseteq$) in Claim 4 follow cleanly from uniqueness of $\bot$-delimited factorization and Claim 1(3). Claim 4 is **sound**.

## 3. Computational Verification

### 3.1 Author Verifier (`notes/scout-2-verify.py`)
- **AST audit:** `843` lines, `7694` AST nodes, imports `['ast', 'collections', 'sys']`, `0` float literals, `0` `/`, `//`, `%`, `**` ops, `33` assertions, trailing newline present.
- **Verbatim execution** (`.venv/bin/python -B -W error -u targets/atig-lmcs2012-ompa-ctl-mc/notes/scout-2-verify.py`, exit `0`):
```text
ATIG_CTL_STAR_VERIFY PASS | imports=['ast', 'collections', 'sys']
  test1 monoid+eps+L_valid: checks=1350, |S_reach|=12
  test2-4 lift+Def3.3_NF+iso: iso_edges=182, nf_chains=182, |Delta_nf|=16272
  test5 end_to_end CTL/CTL*: |nodes|=40, |nf_nodes|=98, |Sat(phi1)|=33, |Sat(phi2)|=13
```

### 3.2 Independent Clean-Room 3-Stack Adversarial Verification
Independently implemented Steps 1–4 from scratch (using only `collections` and `itertools`) to stress-test edge cases uncovered by `scout-2-verify.py`:
- **$n = 3$ stacks, $m = 0$ (singleton monoid, $|S| = 2$):** tested all four Cases A (`12`), B (`24`, covering $|u| \in \{0, 1, 2\}$ and both $\xi = \bot$ and $\xi \neq \bot$), C (`6`, at $i = 2$ and $i = 3$ with non-empty push onto empty stack 2 and length-2 push onto stack 3), and D (`3`, at $i = 2$ and $i = 3$); verified strict Def. 3.3 compliance, exact `M_hat` isomorphism across `107` lifted edges, exact 2–3 step marker-free normal-form simulation, and explicit `L_valid` NFA acceptance.
- **$n = 3$ stacks with deadlocks (`5/40` deadlocked configs) + multi-hop $\varepsilon$-chains + Step 4 NFA product intersection & $\pi$-projection:** tested $\mathrm{E}(\mathrm{AF}\,p)$ (`18/40`), $\mathrm{E}(\mathrm{XX}(\mathrm{AF}\,p))$ (`12/40`), $\mathrm{E}((\neg\mathrm{EG}\,q)\,\mathrm{U}\,(\mathrm{AF}\,p))$ (`18/40`, with deadlocked states inside $\mathrm{AF}\,p$), and $\mathrm{E}((\mathrm{AF}\,p)\,\mathrm{U}\,(\mathrm{X}(\mathrm{EG}\,q)))$ (`20/40`), plus explicit NFA product $\mathcal{B} = \mathcal{A}_{\mathrm{res}} \cap L_{\mathrm{valid}}$ with injected invalid annotations, extra $\bot$'s, and stack markers, confirming exact `20/40` acceptance after $\pi$-projection and confirming `(q, top_1, top_2, top_3)` deadlock characterization (`L41`).
- **Verbatim output** (exit `0`):
```text
CLEANROOM_3STACK_PASS | edges_3stack=107 | counts_A={'A': 12, 'B': 24, 'C': 6, 'D': 3} | counts_B={'A': 72, 'B': 0, 'C': 26, 'D': 3}
  deadlocks=5/40 | |f1|=18 |f2|=12 |f3|=18 |f4|=20 | NFA_proj_exact=20
```

## 4. Non-Blocking Minor Nits

- **`N1` (`notes/scout-2-proof.md:L143`, optional pure-`CTL` remark):** Under infinite-run semantics with possible deadlocks, computing $\mathrm{E}(\theta_1\,\mathrm{U}\,\theta_2)$ directly via Theorem 5.6 (`Pre*`) requires taking $\mathrm{Pre}^*$ of $\Phi_2$ intersected with the set of configurations admitting an infinite run (from Theorem 6.2), rather than raw $\Phi_2$. (Optional remark only; the main proof uses Theorem 6.3, which handles deadlocks exactly.)
- **`N2` (`notes/scout-2-proof.md:L129,L142`, chain-length & bijection wording):** `L129` says *"1–3 normal-form transitions"* (and `L142` says *"or is $\mathrm{enc}(c_{k+1})$ itself"*), whereas Cases A–D always produce chains of length $2$ or $3$ (never $1$). In Claim 3 (`L142`), "correspond bijectively" holds strictly for transition-labeled runs $c_0 t_0 c_1 t_1 \cdots$ (matching Atig §2/§6.1), whereas for unlabeled configuration sequences it is surjective and truth-preserving when distinct rules share $(c, c')$ endpoints.
- **`N3` (`notes/scout-2-proof.md:L49,L61`, primitive $\top$ and $m = 0$):** If $\mathrm{AP} = \emptyset$ and $\top$ is a primitive state/path formula, $\mathrm{Sat}_M(\top) = \mathrm{Conf}(M)$ is trivially recognizable by the $(n+1)$-layer $M$-automaton; when $m = 0$, the monoid factor is singleton $\{()\}$ while $S = \{()\} \times \{0, 1\}$ still has size $2$ (preserving the emptiness bit $e_j$).
- **`N4` (`notes/scout-2-proof.md:L43,L97`, complexity remark & disjoint union):** Achieving tower height $O(d(\varphi))$ (rather than $O(|\varphi|)$ under arbitrary chains of $\neg$ at fixed depth) assumes evaluating Boolean combinations at each depth on the once-determinized DFAs of the depth-$d$ $\mathrm{E}$-atoms rather than re-determinizing at every $\neg$ node. In `L97`, $\widehat{Q} \cup \bigcup_{j=1}^n (\{j\} \times S^{n-j+1}) \cup \{q_{\mathrm{ok}}\}$ is a disjoint union.
- **`N5` (`notes/scout-2-verify.py:L494–505`):** Comment at `L504` labels `("q1", ("BOT", ""), ...)` as `# Case D (oi=1, gamma1='')`, whereas `to_normal_form` assigns minimal `oi = 0` (Case A with $\hat{\gamma}_1 = \bot$; Case D is still genuinely exercised at `L502` `("BOT", "BOT")`). Coverage gaps in `scout-2-verify.py` ($n = 3$, $m = 0$, Case B $|u| = 1$, deadlocks, explicit Step 4 NFA product intersection) were independently verified in §3.2.

## 5. Caveats & Residuals

- **`R1` (Written proof & published black box):** Not formalized in Lean 4 and not externally peer-reviewed. Relies on Atig *LMCS 2012* Theorem 6.3 (`LTL` global model checking for normal-form `OMPA`s) as a published black box. (Note: `main.tex:L1803` has a minor editorial typo writing $\gamma \in \Gamma \setminus \{\bot\}$ in the definition of $C_i^{(q,\gamma)}$ while Theorem 6.1 `L1825` and Theorem 6.2 `L1907` quantify over $\gamma \in \Gamma$; Theorem 6.3 holds as published.)
- **`R2` (Complexity & method scope):** Establishes decidability and effective $M$-automaton recognizability of global `CTL` / `CTL*` model checking on `OMPA`s in non-elementary time (exponential tower of height $O(d(\varphi))$) via bottom-to-top transition-monoid stack annotation + Theorem 6.3, rather than an elementary / `2ETIME` alternating-automata adaptation of `[BEM97, FWW97]`. Elementary / `2ETIME` complexity remains open (explicitly noted at `notes/scout-2-proof.md:L43`).
- **`R3` (Disjoint Gate 3 novelty pending):** Gate 2 novelty notes were intentionally unread for blind audit. In R2, `TARGET.md` and `PROOF.md` were promoted (`status: candidate`, `outcome: proved`) and rescoped strictly to **global** $M$-automaton recognizability of $\mathrm{Sat}_M(\varphi)$ with explicit prior-work attribution to Meyer & van der Wall (*FSTTCS 2020*, `10.4230/LIPIcs.FSTTCS.2020.52`, pp. `52:1–52:35`) for local ordered $n$-stack parity games. Disjoint Gate 3 novelty verification remains required before external reporting to confirm no subsequent work already constructs a global $M$-automaton for $\mathrm{Sat}_M(\varphi)$ on `OMPA`s.

## 6. R2 Promotion & Rescope Delta Audit (`#3283`)

Audited exact diff from R1 (`notes/scout-2-proof.md` `829b4dcc` $\to$ `PROOF.md` `ea4b8c2b`), verified `verify.py` (`9cbd2c59`) is byte-identical (`cmp -s`) to `notes/scout-2-verify.py`, re-executed `.venv/bin/python -B -W error -u targets/atig-lmcs2012-ompa-ctl-mc/verify.py` verbatim (exit `0`, identical output), and inspected promoted `TARGET.md` (`228dc0a9`):

1. **Rescope & Prior-Work Attribution:** Both `TARGET.md` (`L16–19`, `L49–51`) and `PROOF.md` (`L5–7`, `L14–16`, `L26`, `L30`) restrict claimed novelty strictly to **global** $M$-automaton recognizability of $\mathrm{Sat}_M(\varphi)$ (Atig *LMCS 2012* §7, p. 29) and accurately attribute local ordered $n$-stack parity games ($n$-`EXPTIME`-complete for fixed $n$) to **Meyer & van der Wall (*FSTTCS 2020*, LIPIcs 182, pp. 52:1–52:35, `doi:10.4230/LIPIcs.FSTTCS.2020.52`)** (title, authors, venue, DOI, and `52:1–52:35` page range independently verified via web lookup).
2. **R1 Nit Fold-Ins (`N1`–`N4` all cleanly resolved, `0` new defects):**
   - `N1` resolved (`PROOF.md:L140`): pure-`CTL` remark explicitly intersects $\Phi_2$ with configurations admitting an infinite run from Theorem 6.2 when deadlocks exist.
   - `N2` resolved (`PROOF.md:L110,L138`): chain length tightened from `1–3` to `2–3`, superfluous `"or is enc(c_{k+1}) itself"` removed, and Claim 3 bijection tightened to infinite transition-labeled runs $c_0 t_0 c_1 t_1 \cdots$.
   - `N3` resolved (`PROOF.md:L37,L51`): primitive $\top$ when $\mathrm{AP} = \emptyset$ and $m = 0$ ($|S| = 2$ retaining emptiness bit $e_j$) clarified accurately.
   - `N4` resolved (`PROOF.md:L30,L46,L78`): DFA-level Boolean combination at each depth $d$ clarified for the $O(d(\varphi))$ tower height, and disjoint union $\sqcup$ made explicit in the base case and $L_{\mathrm{valid}}$ (plus stray backtick typo fixed on `$h_{\hat{t},\dots}$` at `L127`).
   - `N5` remains a harmless non-blocking comment/coverage nit in byte-identical `verify.py` (all uncovered edge cases independently passed in §3.2).
3. **R2 Verdict:** **PASS** (`written proof, internally audited`; `0` blocking defects; ready for disjoint Gate 3 novelty check).
