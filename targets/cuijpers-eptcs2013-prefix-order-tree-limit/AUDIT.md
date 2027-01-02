# Blind Adversarial Audit (Pass-1): `cuijpers-eptcs2013-prefix-order-tree-limit`

**Verdict (Pass-1):** `PASS` (`blockers=0`, `nits=4`)

**Audited file SHAs:**
- [TARGET.md](TARGET.md): `eabd13e668e51a17c90eebd30c0c79c1a4d76c7595b78df4fd2067dd9a291a5d` (`sha8=eabd13e6`, `45` lines, `3,427` B)
- [PROOF.md](PROOF.md): `23e1a5a15bbd5282cb2f0bb6bde812562f6116fd7013157856700ae95906eb70` (`sha8=23e1a5a1`, `135` lines, `25,208` B)
- [verify.py](verify.py): `4bf5a7f59473f344b40923bea9c928be3e701d3b2f431182cba39a93ac00d9b1` (`sha8=4bf5a7f5`, `806` lines, `29,926` B, `6,545` AST nodes)

---

## 1. Primary-Source Alignment, License Verification & Prior-Work Check

- **Compiled VoR PDF verified visually (all 15 pages):** Verified cached *EPTCS* **120** (`arXiv:1307.7445`) PDF (`215,733` bytes, `15` pp., SHA-256 `f73d1f6b3165b7374a26f10da68f87aff6660ea68f73a8046853120318cc0cad`), exact match with [TARGET.md](TARGET.md) L16.
- **Author, title, venue & license (VoR PDF p. 1 = EPTCS p. 78):** P. J. L. Cuijpers (Technische Universiteit Eindhoven), *"The categorical limit of a sequence of dynamical systems"*, EXPRESS/SOS 2013, *EPTCS* **120**, 2013, pp. `78–92`, `doi:10.4204/EPTCS.120.7`. Bottom-right footer on PDF p. 1 prints *"© P.J.L. Cuijpers / This work is licensed under the Creative Commons Attribution License"* (`CC-BY`), exact match with [TARGET.md](TARGET.md) L18.
- **Verbatim conjecture & definitions (VoR pp. 83–91, PDF pp. 6–14):**
  - Visually verified Definitions 5–12 and Theorems 1, 2, 4 (including the paper's composition-order typo $f_{ik} = f_{jk} \circ f_{ij}$ in Definition 7 on p. 85 and omitted $u \in \mathbb{U}_j$ tag in Definition 9 bullet 2 on p. 86, both accurately noted in [PROOF.md](PROOF.md) Section 1).
  - Visually verified Section 3 (p. 84) dual reading of "tree": general Kunen well-ordered histories (*"a tree in the sense of [14]"*) and the special case of finite histories (*"a particular example of such a tree, is of course the case in which every history $u^-$ is finite"*).
  - Visually verified the verbatim conjecture on p. 90 (PDF p. 13) character-for-character against [TARGET.md](TARGET.md) L33 and [PROOF.md](PROOF.md) L29 (with missing `"to"` bracketed cleanly).
  - Scope disclosure in [TARGET.md](TARGET.md) L44 and [PROOF.md](PROOF.md) Section 5 is honest and precise: Kunen trees realize $\dot{x} \in \{-1, 1\}$ (Carathéodory/AC) and all Hausdorff prefix-closed continuous behaviors closed under continuous extension at non-dyadic endpoints; behaviors failing non-dyadic-endpoint closure (such as all of $\mathbb{R} \uparrow \mathbb{R}_{\ge 0}$ or finite-switch sawtooths) are explicitly left open under Kunen trees.
- **Brief prior-work check (2013–2026):** Checked Cuijpers (DCM 2013, pp. 25–29, precursor cited as `[6]` in EPTCS 120) and Beohar & Cuijpers (*Open Maps in Concrete Categories and Branching Bisimulation for Prefix Orders*, *ENTCS* **319**:51–66, MFPS 2015, which studies open maps and branching bisimulation rather than tree-limit realizability of continuous flows). No prior resolution of Cuijpers's Section 7 tree-limit conjecture surfaced.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md` (0 Blockers)

### 2.1 Lemma 1 & Theorem 1 (Kunen Well-Ordered Trees, Section 2, L35–89)
- **Lemma 1 ($D_j$ and $g_j$):**
  - Verified block decomposition $D_j \cap ((p - 1)/2^j, p/2^j] \cong \omega + 1$ for every $p \ge 1$, giving ordinal type $1 + (\omega + 1) \cdot \omega = 1 + \sup_{1 \le k < \omega} (\omega \cdot k + 1) = 1 + \omega^2 = \omega^2$ and well-ordering.
  - Verified nesting $D_j \subseteq D_k$ ($0 \le j \le k$) in both subcases $n \le k$ (positive numerator $p \cdot 2^{k-j} - 2^{k-n} \ge 2^{k-j} - 2^{k-n} > 0$) and $n \ge k + 1$.
  - Verified exact right-closed floor $g_j(t) = \max\{d \in D_j \mid d \le t\}$ across all three subcases for $t > 0$, idempotence on $D_j$, coherence $g_j(g_k(t)) = g_j(t)$, and approximation $t - 2^{-j} < \lfloor 2^j t \rfloor / 2^j \le g_j(t) \le t$. Airtight.
- **Corollary ($\dot{x} \in \{-1, 1\}$):** Verified $\Phi_{\pm 1}$ is prefix closed, non-finite-set-refutable, and closed under continuous extension at non-dyadic $t$ (uniform $1$-Lipschitz bound $|h(s_2) - h(s_1)| \le s_2 - s_1$ on $[0, t)$ yields unique $1$-Lipschitz/AC extension $\bar{h}$ on $[0, t]$, with $\dot{\bar{h}} \in \{-1, 1\}$ a.e. via countable exhaustion of $[0, t)$ and nullity of $\{t\}$). Airtight.
- **Theorem 1 proof:**
  - Empty case $\Phi = \emptyset$ cleanly yields $\varprojlim f_{j, k} = \emptyset$ because limit executions are non-empty (Definition 9).
  - Each $T_j$ inherits a prefix order with well-ordered histories $f^-_{T_j} \cong \{d' \in D_j \mid d' \le d\}$ (order type $< \omega^2$), so $T_j$ is a Kunen tree.
  - Total bonding maps $f_{j, k}$ satisfy reflexivity, transitivity, order preservation, and backward simulation (via $d' \in D_j \subseteq D_k$ and $g_j(d') = d'$).
  - $\phi_\infty : \Phi \to \varprojlim f_{j, k}$ is order preserving and order reflecting (using $\sup_j g_j(t) = t$ and Hausdorff continuity on $[0, t) \subset [0, t]$ when $t > 0$), hence injective.
  - Surjectivity: verified $t_k < t_0 + 1$ for all $k \ge 0$ (finiteness of $t = \sup_j t_j$ even when $t_0 \in \mathbb{N}$), and verified $t_j = g_j(t)$ for all $j \ge 0$ in both subcases ($g_j(t) < t$ and $g_j(t) = t = r/2^k \in D_j$, where $t - 2^{-m} \in D_k$ for all $m \ge k + 1$ forces $t_k = t$ and eliminates every dyadic left-doubling). Both $t \in \mathbb{Z}[1/2]$ and $t \notin \mathbb{Z}[1/2]$ (using non-dyadic-endpoint closure) reconstruct an exact preimage of $H$, yielding a categorical isomorphism $\Phi \cong \varprojlim f_{j, k}$. Airtight.

### 2.2 Theorem 2 (Impossibility for Finite-History Trees, Section 3, L93–118)
- Verified reduction from any countable directed set $\mathbb{I}$ to $(\mathbb{N}, \le)$ (either maximum element or cofinal $\omega$-chain).
- Verified eventual totality $\mathrm{dom}(\rho_i) = [0, 1]$ for all $i \ge i_0$ (prefix-closedness of $\mathrm{dom}(\rho_i)$ plus Definition 9 clause 3), non-constancy of some $\rho_i$ ($i \ge i_0$, using Definition 9 clauses 1–2 at $j < i_0$), finiteness of the chain $\rho_i([0, 1]) \subseteq \rho_i(1)^-_{T_i}$, and downward-closedness of $I_0 = \rho_i^{-1}(u_0)$.
- Verified **Case 1 ($b \in I_0 = [0, b]$, $b < 1$)** and **Case 2 ($b \notin I_0 = [0, b)$, $b > 0$, forcing $\rho_i(b) = u_1$)** completely, including exact coherence $f_{j, k}(v'_k) = v'_j$ (resp. $u'_k \mapsto u'_j$), all three Definition 9 clauses for $H'$ with partial bonding maps at $j < i$, strict gap placement ($b < t^* \le s$ resp. $s \le t^* < b$), and midpoint contradiction. Airtight (see minor exposition Nit 4).

### 2.3 Section 4 Remark (Discretization Doubling Defect, L122–125)
- Verified that for $\Phi_0 = \{0|_{[0, t]} \mid 0 \le t \le 1\}$ under $f_{k, k+1}(0^n) = 0^{\lfloor (n-1)/2 \rfloor + 1}$, both $H(1/2)$ (lengths $1, 2, 3, 5, \dots, 2^{k-1}+1$) and $H'(1/2^-)$ (lengths $1, 1, 2, 4, \dots, 2^{k-1}$) are distinct valid limit executions satisfying $H(s) \sqsubseteq H'(1/2^-) \sqsubset H(1/2)$ for all $s < 1/2$, confirming the doubling defect in Section 7's discretization theorem and its elimination by $D_j$. Airtight.

---

## 3. Verifier Exactness, `//` Audit, Determinism & Hygiene

- **AST & purity ([verify.py](verify.py)):**
  - SHA-256 `4bf5a7f59473f344b40923bea9c928be3e701d3b2f431182cba39a93ac00d9b1` (`sha8=4bf5a7f5`), `806` lines, `29,926` B, `6,545` AST nodes — exact match with [TARGET.md](TARGET.md) L45 and [PROOF.md](PROOF.md) L8.
  - Imports: `['ast', 'signal']` only (`ImportFrom = []`, zero aliases). Zero `/`, `**`, `float`, `complex`, `pow`, `random`, `eval`, `exec`, `input`, `compile`, `__import__`, `sys.argv`. Hardened `ast_audit()` enforces all of these plus `open(__file__) == 1`, `floor_div_count == 4`, and `signal.alarm(30)`.
- **Line-by-line inspection of all `4` `//` (`FloorDiv`) operators (exact match with [TARGET.md](TARGET.md) L45 & [PROOF.md](PROOF.md) L8):**
  - `L112` (2x, `qnorm`): `return (num // g, den // g)` where `g = gcd(num, den)` divides both `num` and `den` evenly (exact division, zero remainder).
  - `L146` (1x, `qceil_nonneg`): `return (a[0] + a[1] - 1) // a[1]` with `a[0] >= 0, a[1] > 0` (exact mathematical ceiling $\lceil a_0 / a_1 \rceil$, including at `a[0] == 0`).
  - `L558` (1x, `disc_phi`): `return ((t[0] * (1 << k)) // t[1]) + 1` with `t[0] >= 0, t[1] > 0` (exact mathematical floor $\lfloor 2^k t \rfloor + 1$).
  Zero truncation bugs.
- **No tautological stubs & deterministic execution:** Ran `.venv/bin/python -u -B -W error targets/cuijpers-eptcs2013-prefix-order-tree-limit/verify.py` with `PYTHONHASHSEED=1` and `2`:
  - `RC=[0, 0]`, `DET=True`, empty stderr, `0.20–0.25`s per run, `NO_PYCACHE=OK`.
  - Stdout: `AST_AUDIT=PASS nodes=6545`, `SUITE1_DJ_ORDER=PASS nesting=1112 ord=315 floor=180 coh=630 approx=180 back_sim=1472 bound=210 dyadic_recon=60`, `SUITE2_SAWTOOTH=PASS lip=220 coh=84 accum_steps=12 t_star=4/3 x_star=2/3`, `SUITE3_DISCRETIZATION_DOUBLE=PASS comm=522 max_k=8 elim=9`, `SUITE4_THM2_FINITE_TREE=PASS case1_vprime=[1, 1, 1, 1, 1] case2_uprime=[0, 1, 2, 3, 4] partial_jlti=OK`, `OVERALL=PASS`.
- **Hygiene & balance:** [TARGET.md](TARGET.md) (`0` display / `24` inline; only exempt YAML `status:`/`owner:`) and [PROOF.md](PROOF.md) (`12` display / `1052` inline; `leaks={}`, `raw_L=[]`) have balanced math delimiters, relative links only, zero local paths or URIs, zero raw LaTeX labels/HTTP codes/body `candidate` echoes, and `NO_PYCACHE=OK`.

---

## 4. Blockers & Non-Blocking Nits

### Blockers (`0`)
None.

### Minor Non-Blocking Nits (`4`)
1. **Preceding vs. following sentence reference in [PROOF.md](PROOF.md) L31:** L31 says *"the preceding sentence misprints the closure of $\dot{x} \in \{-1, 1\}$ as $\dot{x} \in \{-1, 1\}$"*; on VoR p. 90 the preceding sentence prints `[-1, 1]` accurately, while it is the **following** sentence on p. 91 (*"approximates its closure $\dot{x} \in \{-1, 1\}$"*) that carries the misprint.
2. **Citation tag in [PROOF.md](PROOF.md) L16:** Quotes *"in the sense of [Kunen]"* where VoR p. 84 prints `[14]` (K. Kunen, 1988, p. 92).
3. **Minor [TARGET.md](TARGET.md) polish (L13, L37–39):** L13 retains a time-dependent YAML key `age_years: 13`, and L37–39 retains a pre-resolution imperative `## Initial Tractability Note` above `## Resolution Summary`.
4. **Explicit comparability note in [PROOF.md](PROOF.md) L111:** Theorem 2 Case 1 deduces $\psi(b) \sqsubset H'$ from $\pi_i(\psi(b)) < \pi_i(H')$; noting in half a line that $\pi_j(\psi(b)) \le \pi_j(H')$ holds for all $j \ge i$ (via $b < s_j$) and $j < i$ (via $f_{j, i}$) — or directly from totality of $\varprojlim f_{i, j} \cong [0, 1]$ — makes the order check completely explicit.
