# Blind Adversarial Mathematical Audit — `normann-lmcs2009-urys-qcb-embedding`

- **Target:** `targets/normann-lmcs2009-urys-qcb-embedding/` ([TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py))
- **Primary Sources Audited:**
  - Dag Normann, *"A rich hierarchy of functionals of finite types"*, *Logical Methods in Computer Science*, Vol. 5(3:11), pp. 1–21, 2009 (submitted `2009-02-09`, published `2009-09-24`; `doi:10.2168/LMCS-5(3:11)2009`; compiled VoR PDF, 21 pp., SHA-256 `c71822d6638af4543506f24750619292ff4be905f20087037051f944bf26ba82`)
  - Matthias Schröder, *"An Effective Tietze-Urysohn Theorem for QCB-Spaces"*, *Journal of Universal Computer Science*, Vol. 15(6):1317–1336, 2009 (`doi:10.3217/jucs-015-06-1317`; compiled VoR PDF, 20 pp., SHA-256 `111184420c82345c96318bb4d65b0b2d3adb168c3e45341be93c4e92c3dcd25c`)
- **Audit Mode:** Strictly blind independent mathematical and computational audit (only target files and published VoR PDFs consulted)
- **Verdict:** **`PASS`** (zero mathematical blockers; three minor non-blocking expository nits logged in Section 5)

---

## 1. Executive Summary

[PROOF.md](PROOF.md) gives a complete, rigorous proof of Dag Normann's Section 6 embedding conjecture (*LMCS* **5**(3:11), PDF pp. 19–20) for typed hierarchies $\{M_\sigma\}$ over nonempty complete separable metric base spaces selecting a nonempty functionally closed subset $M_\sigma \subseteq (M_\tau \to M_\delta)$ at each function type $\sigma = \tau \to \delta$, embedding them topologically, type by type and commuting with application, onto functionally closed subsets of the Urysohn hierarchy $\{\sigma(\mathbb{U}, \dots, \mathbb{U})\}$ via probabilistic embedding-projection pairs.

Every lemma, topological convergence step, application of Uspenskij [21] and Schröder [14] (Propositions 4 and 7), and finite sanity check in [verify.py](verify.py) was audited from first principles against both compiled published VoR PDFs:
- **Mathematics:** Zero logical gaps, zero false side remarks, and genuine technical sharpenings over Normann's Section 5 proof (rescaling $f : X \to [0, 1/2]$ so $\lfloor 1/f(x) \rfloor \ge 2$, explicit padded-sequence handling of variable indices in Lemma 2(1), direct retraction $h_F(\gamma) = \frac{1}{2}(h(\gamma) + f_F(R(\gamma)))$ in Lemma 2(2), and direct ideal-chain construction in Lemma 2(3)).
- **Scope & Distinctness:** Clearly distinguished from Normann's Section 2, Remark 2.3 (PDF p. 6) and honestly disclaims the separate Section 6 question (PDF p. 20) on an effective $\ell_2$-structure on $\mathbb{U}$.
- **Mechanized Verification:** [verify.py](verify.py) (`8896c034...`, `5819` AST nodes) is pure-integer, stdlib-only (`ast`, `signal`), guarded by `signal.alarm(30)`, passes its self-AST audit, contains zero tautological stubs, exits `0` with byte-identical stdout across `PYTHONHASHSEED=1, 2`, and leaves no `__pycache__`.

---

## 2. Primary-Source Alignment (Compiled VoR PDFs)

### 2.1 Normann (2009), *LMCS* **5**(3:11)
- **Metadata (`PROOF.md` L3–4; `TARGET.md` L1–27):** Author (`Dag Normann`), title (*"A rich hierarchy of functionals of finite types"*), venue (`Logical Methods in Computer Science`, `Vol. 5 (3:11) 2009, pp. 1–21`), dates (`Submitted Feb. 9, 2009`, `Published Sep. 24, 2009`), DOI (`10.2168/LMCS-5(3:11)2009`), license (`Creative Commons`, PDF p. 1; CC BY-ND 2.0, p. 21), SHA-256 (`c71822d6...`), and location (`Section 6`, *Conclusions and further research*, PDF pp. 19–20) match the VoR PDF exactly.
- **Verbatim Conjecture Quote (`PROOF.md` L22; `TARGET.md` L33 vs. VoR PDF pp. 19–20):**
  > *"within the category of qcb-spaces with a pseudobase of functionally closed sets, see Schröder [14], we may apply his result stating that functionally closed in functionally closed is functionally closed, and our embedding theorem should also be valid in this generalized context. We consider this as a conjecture since we have not worked out a detailed proof."*
  Verified verbatim (including `Schröder` umlaut, spelling, and punctuation) against PDF p. 20.
- **Definitions and Lemmas Cited (`PROOF.md` L11–18, L159):** All-spaces-nonempty convention (p. 5), Definition 2.1 (pp. 5–6), Remark 2.3 (p. 6), Remark 2.5 (p. 6), Lemma 2.6 (pp. 6–7), Lemma 2.7 & Remark 2.8 (p. 7), Definition 2.9 (p. 7), Definition 5.2 (pp. 14–15), Lemma 5.3 (p. 15), Lemma 5.4 (pp. 15–18), and Lemma 5.6 (pp. 18–19) match the VoR PDF. (See Nit 1 regarding the omission of "Hausdorff" in the 1-line summary of $\mathcal{Q}$ at `PROOF.md` L15.)

### 2.2 Schröder [14] (2009), *J.UCS* **15**(6):1317–1336
- **Pseudobase & Zero-Set Compatibility (`PROOF.md` L28):** Verified directly against Schröder Sections 2.3 and 2.5 (pp. 1319–1320). Functionally closed sets are defined identically as $f^{-1}(\{0\})$ for continuous $f : \mathsf{X} \to [0, 1]$ (p. 1319). Every Normann Definition 2.1 pseudobase of functionally closed sets induces a Schröder pseudo-open decomposition $\{p \in P : p \subseteq O\}$ for every open $O$ (using constant sequences $x \to x \in O$ to verify $O = \bigcup \{p \in P : p \subseteq O\}$), and conversely closing any countable Schröder pseudobase of functionally closed sets under finite nonempty intersections yields a Normann Definition 2.1 pseudobase.
- **Proposition 4 (pp. 1322–1323, PDF pp. 6–7):** States verbatim *"A qcb-space $\mathsf{X}$ is quasi-normal if, and only if, it is a $T_0$-space and has a countable pseudobase consisting of functionally closed sets."* Combined with the characterization of `qcb`-spaces as sequential $T_0$-spaces with a countable pseudobase (p. 1320), this gives $\mathcal{Q}_{\mathrm{fc}} = \mathsf{QN}$ identically.
- **Proposition 7 (p. 1326, PDF p. 10):** States verbatim *"Let $\mathsf{X}$ be a functionally closed subspace of a quasi-normal qcb-space $\mathsf{Y}$. Then every set that is functionally closed in $\mathsf{X}$ is functionally closed in $\mathsf{Y}$."* Moreover, because any closed subspace of a sequential space is already sequential, the ordinary subspace topology on $S$ coincides with its `QCB`-subspace topology, so every hypothesis of Proposition 7 is strictly satisfied when applied at `PROOF.md` L144.

---

## 3. Step-by-Step Mathematical Audit

### 3.1 Lemma 1: Closure and Separability of $\mathcal{Q}_{\mathrm{fc}}$ (`PROOF.md` L40–66)
- **(1) $\mathcal{Q}_{\mathrm{fc}} \subseteq \mathcal{Q}$ (L42):** Constant-sequence application of Definition 2.1 + $T_0$ yields $p = \varphi^{-1}(\{0\})$ with $\varphi(x) = 0 < \varphi(y)$, directly separating $x, y$ by disjoint open neighborhoods $\varphi^{-1}([0, \varphi(y)/2))$ and $\varphi^{-1}((\varphi(y)/2, 1])$. Thus every $W \in \mathcal{Q}_{\mathrm{fc}}$ is Hausdorff and lies in $\mathcal{Q}$. Airtight.
- **(2) Nonempty closed subspaces (L44):** Closed subspaces of sequential spaces are sequential and inherit the exact convergent sequences of $W$; $\{p \cap V : p \in P,\; p \cap V \neq \emptyset\}$ is countable, nonempty, closed under finite nonempty intersections, and functionally closed via $\varphi|_V$. Airtight.
- **(3) Countable subset dense in every pseudobase element (L46):** Choosing one $y_{p, p'} \in p \cap p'$ per intersecting pair in $P \times P$ yields a countable set $D$ meeting every nonempty $p \cap O$ (using constant-sequence Def. 2.1 on $x \in p \cap O$). Airtight.
- **(4) Finite sequential products (L48–52):** Projections are continuous on the sequentialization $W_1 \times W_2$ (which has the exact same convergent sequences as the Tychonoff product), so $p_1 \times p_2 = ((\varphi_1 \circ \pi_1 + \varphi_2 \circ \pi_2)/2)^{-1}(\{0\})$ is functionally closed. The descending-chain contradiction argument on cumulative intersections $p^{(k)} \times q^{(k)}$ rigorously establishes Definition 2.1 for $W_1 \times W_2$. Airtight.
- **(5) Function spaces $W \to \mathbb{U}$ (L54–66):** Nonempty finite intersections of $P_{\langle p, B \rangle}$ form a countable pseudobase for the sequential Hausdorff space $W \to \mathbb{U}$ (Normann Lemma 2.7 & Remark 2.8). Uniform convergence of $\psi_{p, B}(f) = \sum_{j : w_j \in p} 2^{-j} \min\{1, d_{\mathbb{U}}(B, f(w_j))\}$ (tail $\le 2^{-J}$) gives sequential continuity (hence continuity), and density of $\{w_j : w_j \in p\}$ in $p$ plus continuity of $f$ and closedness of $B$ gives $\psi_{p, B}(f) = 0 \iff f[p] \subseteq B$. Finite intersections are functionally closed via arithmetic average. Airtight.

### 3.2 Lemma 2: Probabilistic Embedding-Projection Pair for Functionally Closed $F \subseteq (Y \to \mathbb{U})$ (`PROOF.md` L69–113)
- **Part 1 — Continuity and Topological Embedding (L73–85):**
  - Rescaling $f : X \to [0, 1/2]$ guarantees $1/f(x) \ge 2$ on $X \setminus \varepsilon[Y]$, avoiding both $n = 0$ and left-sided boundary issues at $n = 2$; at integer values $1/f(x) = n \ge 3$, both one-sided limits agree with $\varphi^{-1}(\sum_{a \in A_n} \mu_n(x)(a)\varphi(g(\nu_n(a))))$.
  - At $x = \varepsilon(y) \in \varepsilon[Y]$ along subsequences $x_k \notin \varepsilon[Y]$, the padded-sequence construction ($x'_{r_j} := x_{k_j}$ for strictly increasing $r_j \in \{m_{k_j}, m_{k_j} + 1\}$, $x'_r := \varepsilon(y)$ elsewhere) satisfies $x'_r \to \varepsilon(y)$ and legitimately invokes Definition 5.2 to force every term into the open $\eta$-ball around $\varphi(g(y))$ in $\ell_2$, closing via convexity of open $\ell_2$-balls.
  - Continuous left inverse $R(\gamma) := \gamma \circ \varepsilon$ ($R \circ \varepsilon^* = \mathrm{id}_{Y \to \mathbb{U}}$) makes $\varepsilon^*$ and $\varepsilon^*|_F$ topological embeddings. Airtight.
- **Part 2 — Direct Retraction for Functionally Closed Image (L86–92):**
  - Uniformly convergent $h(\gamma) = \sum_{m=1}^\infty 2^{-m} \min\{1, d_{\mathbb{U}}(\gamma(x_m), \varepsilon^*(R(\gamma))(x_m))\}$ vanishes iff $\gamma = \varepsilon^*(R(\gamma))$ (since $\mathbb{U}$ is Hausdorff and $\{x_m\}$ is dense in $X$).
  - $h_F(\gamma) := \frac{1}{2}(h(\gamma) + f_F(R(\gamma)))$ is continuous $(X \to \mathbb{U}) \to [0, 1]$ with $h_F^{-1}(\{0\}) = \varepsilon^*[F]$, requiring no appeal to Schröder [14]. Airtight.
- **Part 3 — Probabilistic Projection onto $F$ (L94–113):**
  - Closing $P_0$ under finite nonempty unions preserves countability, functional closedness (via $\varphi_1 \cdot \varphi_2$), and closure under finite nonempty intersections (by distributivity).
  - Nonemptiness of $F$ ensures $\emptyset$ is $F$-relevant, making the maximal-$m$ fallback witness $g_K \in F$ well-defined for every $K \in C_n = \mathcal{P}(\{1, \dots, n\})$.
  - Each $\mu^*_n : (X \to \mathbb{U}) \to \mathrm{PD}(C_n)$ is continuous and normalized.
  - Convergence verification (`L105–113`): Since $F$ is closed in sequential $Y \to \mathbb{U}$, convergence in $F$ reduces to $g_{K_n}(z_n) \to g(z)$ for $z_n \to z$ in $Y$. Choosing $B = B_{\ell, r} \in \mathcal{B}$ with $d_{\mathbb{U}}(g(z), \xi_\ell) < \delta/6 < r < \delta/3$ gives $g(z) \in \mathrm{int}(B)$ and $\mathrm{diam}(B) \le 2r < \delta$. Lifting $z_n \to z$ to $\zeta_n \to \zeta$ in the ideal completion $D$ of $(P, \supseteq)$ (Normann Lemma 2.6, Remark 2.5) yields the descending chain $r_k = \bigcap_{s=1}^k q_s \in \zeta \cap P$ (see Nit 2 on direction terminology). The Claim establishing $h_n[r_k] \subseteq B$ for all large $n$ holds cleanly by limit-space convergence $h_{n_k}(w_k) \to g(z) \in \mathrm{int}(B)$. For $n \ge n_2$, $\mu^*_n(\gamma_n)(K_n) > 0$ forces $m_0 \in K_n$ and $K_n \cap I_{\mathrm{bad}} = \emptyset$, so $g \in F$ witnesses $F$-relevance of $K_n \cap \{1, \dots, m_0\}$, forcing $m \ge m_0$, $g_{K_n}[p_{m_0}] \subseteq B_{m_0}$, and $d_{\mathbb{U}}(g_{K_n}(z_n), g(z)) \le \mathrm{diam}(B_{m_0}) < \delta$. Airtight.

### 3.3 Lemma 3 & Structural Induction (`PROOF.md` L117–150)
- **Lemma 3 (L117–121):** Structural induction establishes $T_\tau, R_\tau \in \mathcal{Q}_{\mathrm{fc}}$, $T_\tau \cong (R_\tau \to \mathbb{U})$, and probabilistic embedding-projection pairs for both $\mathrm{id}_{T_\tau}$ and $\mathrm{id}_{R_\tau}$ via Normann Lemmas 5.3 and 5.6, Lemma 1(4)–(5), `QCB` currying, and Lemma 2. (See Nit 3 on explicitly listing $\mathrm{id}_{R_\tau}$ in the lemma statement.)
- **Base case ($\sigma = V_i$, L128):** Nonempty complete separable metric $X_i \in \mathcal{Q}_{\mathrm{fc}}$ embeds isometrically onto a complete (hence closed, hence functionally closed) subset of $\mathbb{U}$ via Urysohn universality and Normann Lemma 5.3.
- **Inductive step ($\sigma = \tau \to \delta$, L130–150):**
  - $\varepsilon := \varepsilon_\tau \times \mathrm{id}_{R_\delta} : Y \to X$ is a topological embedding onto functionally closed $\varepsilon_\tau[M_\tau] \times R_\delta \subseteq X$ (checked directly: closedness in sequential $X$ makes $\varepsilon[Y]$ sequential, so sequential continuity of $\varepsilon^{-1}$ gives continuity) and admits a probabilistic projection by Normann Lemma 5.6.
  - $S = \Phi[M_\tau \to M_\delta] = F_S^{-1}(\{0\})$ is functionally closed (hence closed, hence sequential) in $Y \to \mathbb{U}$ using density of $\{t_j\} \subseteq M_\tau$ and continuity of $t \mapsto f_\delta(r \mapsto h(t, r))$; $\Phi : (M_\tau \to M_\delta) \xrightarrow{\sim} S$ is a homeomorphism via sequential limit-space convergence.
  - **Schröder [14] Propositions 4 and 7** legitimately lift functional closedness of $F' = \Phi[M_\sigma]$ in $S$ to functional closedness in $Y \to \mathbb{U} \in \mathcal{Q}_{\mathrm{fc}} = \mathsf{QN}$; Lemma 1(2) and 1(1) yield $M_\sigma \cong F' \in \mathcal{Q}_{\mathrm{fc}} \subseteq \mathcal{Q}$.
  - Lemma 2 transported along $\Phi|_{M_\sigma}$ and $\theta_\sigma^{-1}$ yields the probabilistic embedding-projection pair $(\varepsilon_\sigma, \{\langle A^\sigma_n, \nu^\sigma_n, \mu^\sigma_n \rangle\})$ onto a functionally closed subset of $T_\sigma$.
  - Application commutativity $\varepsilon_\sigma(f)(\varepsilon_\tau(t)) = \varepsilon_\delta(f(t))$ holds identically via $\theta_\delta$ and $\theta_\sigma$. Airtight.

---

## 4. Mechanized Verification & Hygiene Receipts

1. **Deterministic Execution of [verify.py](verify.py):**
   - Command: `.venv/bin/python -u -B -W error targets/normann-lmcs2009-urys-qcb-embedding/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`.
   - Result: `RC=0` on both runs; byte-identical stdout (`SUITE1_METRIC_L1=PASS kat_ok=4 kat_bad=3 sep=6 zf=25 P_union_sz=15 psi=9`, `SUITE2_INTERP_RETRACT=PASS rescale=12 boundary=OK convex_l2=4 retract=27 img=3`, `SUITE3_PROB_PROJ=PASS norm=5 diam=4 sim=8 empty_F_neg=OK fallback=OK ideal=OK`, `SUITE4_HIERARCHY=PASS types=6 f_delta_zeros=3 S_sz=9 non_S=10 comm=54`, `ALL_CHECKS_PASSED`).
2. **AST, Purity, and Substance Audit of [verify.py](verify.py):**
   - SHA-256 `8896c034e4bad61845938be1b84ed559bbaa744af88524919b899cf520901040` and `5819` AST nodes match [TARGET.md](TARGET.md) L47 and [PROOF.md](PROOF.md) L159.
   - Imports: `['ast', 'signal']` only; zero `ImportFrom`, `Div`, `Pow`, `float`, `complex`, `pow`, or CLI flags; `signal.alarm(30)` active (L772); self-AST audit runs in `main()` (L773); zero `__pycache__` in target directory (`NO_PYCACHE=OK`).
   - All four suites perform substantive exact-rational checks (Katětov extensions with negative controls, exact left/right boundary convergence rates, squared-$\ell_2$ Jensen convexity, 27-point retraction model, product-distribution normalization, maximal-$m$ fallback with empty-$F$ negative control, and a full finite typed hierarchy verifying $F_S^{-1}(\{0\}) = S$ and 54-triple application commutativity), with zero tautological stubs.
3. **Leak & Formatting Audit of [PROOF.md](PROOF.md):**
   - Zero internal pipeline/workspace leaks (`PROOF_LEAK_SCAN: {}`).
   - Balanced math delimiters (`22` display `$$`, `1292` inline `$`, 159 lines).

---

## 5. Non-Blocking Minor Expository Nits

None of the following three items affect mathematical correctness:

1. **Omission of "Hausdorff" in summary of $\mathcal{Q}$ (`PROOF.md` L15):** Summarizes $\mathcal{Q}$ as `qcb`-spaces admitting a countable pseudobase of closed sets, omitting the word *"Hausdorff"* from Normann's Definition 2.2 (PDF p. 6). This causes no gap because Lemma 1(1) (`PROOF.md` L42) explicitly proves Hausdorffness for every $W \in \mathcal{Q}_{\mathrm{fc}}$ before concluding $W \in \mathcal{Q}$.
2. **Ideal order-direction wording (`PROOF.md` L107):** Justifies $r_k = \bigcap_{s=1}^k q_s \in \zeta$ via *"by downward-directedness and downward-closure of $\zeta$ in $(P, \supseteq)$"*. In the reverse-inclusion poset $(P, \supseteq)$, an ideal is *upward*-directed (equivalently downward-directed w.r.t. $\subseteq$, giving $c \in \zeta$ with $c \subseteq r_k$) and *downward*-closed (equivalently upward-closed w.r.t. $\subseteq$, giving $r_k \in \zeta$ from $r_k \supseteq c$). The claim $r_k \in \zeta$ is completely valid.
3. **Lemma 3 statement vs. proof (`PROOF.md` L119 vs. L121, L132):** The statement of Lemma 3 (L119) states the probabilistic embedding-projection pair property for $\mathrm{id}_{T_\tau}$ without explicitly listing $\mathrm{id}_{R_\tau}$, although the proof of Lemma 3 (L121) explicitly establishes it for $\mathrm{id}_{R_\tau}$ as well and the inductive step (L132) cites it from Lemma 3.
