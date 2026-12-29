# Blind R1 Independent Audit: `du-alechina-jair5140-lnfs-lbpt-r2-decid`

- **Auditor:** `@audit-2` (independent Pro auditor, blind R1 re `#3745`; strictly blind to Gate 2/3 receipts)
- **Target:** `targets/du-alechina-jair5140-lnfs-lbpt-r2-decid/`
- **Primary Source Checked:** H. Du & N. Alechina, *"Qualitative Spatial Logics for Buffered Geometries"*, *JAIR* **56** (2016), 693–745 (`doi:10.1613/jair.5140`), publisher VoR PDF downloaded directly from `https://www.jair.org/index.php/jair/article/download/11021/26184` (`53` pp., `649,265` bytes, SHA-256 `16c834d077ba4c2dede117a5a8508831871fa07359971f08f94b531cde7e183e`, inspected §§1–4 pp. 696–704 and §§7–9 pp. 732–736, then `/tmp/du_src` deleted).
- **Files Audited (exact SHA-256 digests):**
  - `TARGET.md`: `3bb30b3df21f8a4b5c4f52de611d64d1eb1188524f6a9cac6fdc4490b998cb46`
  - `notes/attack-5-proof.md`: `4828d263d608e7a4cfd8bdf03e75e828001e0047d8f46618c1f9ae4c828e72bd`
  - `notes/attack-5-verify.py`: `a8380216ccc1eef590cf468a921abd4a6727ede8885b1760a6855c7d841242e9`
- **Verdict:** **`R1 PASS`** — **0 blocking defects (`B*`)**, **1 minor expository note (`N1`)**, **Strict L15 PASS**.
- **Classification Label:** `written proof, internally audited` (supported by exact pure-integer verifier `notes/attack-5-verify.py`).

---

## 1. Primary-Source Fidelity & Strict L15

- **Exact syntax & semantics (Definition 3, pp. 699–700):** Checked verbatim against the VoR PDF. An $\mathbb{R}^2$-model is $M = (\mathbb{R}^2, d_2, I, \sigma)$ with $\sigma \in \mathbb{R}_{\ge 0}$ and $I(a) \subseteq \mathbb{R}^2$ an **arbitrary non-empty subset** (no boundedness, finiteness, or connectedness restriction — matching $\mathrm{MS}(\mathbb{Q}_{\ge 0})$ on p. 701). Truth conditions use closed $[0, \sigma]$ for `BPT`/`BEQ`, closed $[0, 2\sigma]$ for `NEAR`, and open $(4\sigma, \infty)$ for `FAR`, so $\neg\mathrm{NEAR}(a, b) \iff \forall p \in I(a)\forall q \in I(b)\, d(p, q) > 2\sigma$, and `BEQ(a, b) ≡ BPT(a, b) ∧ BPT(b, a)` gives an exact linear literal translation from `LNFS` to `LBPT`.
- **Exact open problem (p. 734, §8):** *"whether the satisfiability problem for a finite set of $\mathrm{LNFS}/\mathrm{LBPT}$ formulas in a 2D Euclidean space is decidable is still unknown."* Theorem 1 settles this completely in the negative (**undecidable, $\Pi^0_1$-hard** for both `LNFS` and `LBPT`, already for finite conjunctions of `BEQ`/`BPT`, `FAR`, $\neg\mathrm{NEAR}$ literals). Non-claims (no upper bound beyond $\Pi^0_1$-hardness; bounded/finite/convex fragments not claimed; no Lean 4 formalization) are explicit and accurate.

---

## 2. Adversarial Audit of Lemmas 1–6 (Geometry, Rigidity, Isolation & Commutation)

- **Lemma 1 ($\sigma = 0$ exclusion & scaling) — PASS:** At $\sigma = 0$, $\mathrm{BEQ}(a, b) \iff I(a) = I(b)$, so a 5-step `BEQ` chain forces $I(x_0) = I(x_5) \neq \emptyset$, contradicting $\mathrm{FAR}(x_0, x_5)$ ($d(p, p) = 0 \notin (0, \infty)$). Rescaling by $1/\sigma$ normalizes to $\sigma = 1$.
- **Lemma 2 (Annulus angle bounds) — PASS:** Re-expanded both polynomial identities by hand on $r_1 = 4 + u, r_2 = 4 + v$ ($u, v \in [0, 1]$): $74 r_1 r_2 - 40(r_1^2 + r_2^2 - 4) = 40 u(1-u) + 40 v(1-v) + 64(1-u)(1-v) + 10 uv \ge 0$ and $34 r_1 r_2 - 25(r_1^2 + r_2^2 - 16) = 144(1-u)(1-v) + 55 u(1-v) + 55(1-u)v + 25 u(1-u) + 25 v(1-v) \ge 0$, proving $\theta > \theta_1 = \arccos(37/40)$ for $d > 2$ and $\theta > \theta_2 = \arccos(17/25)$ for $d > 4$.
- **Lemma 3 (Gaussian-integer angle certificates) — PASS:** Audited quadrant-tracking in `g_mul_track` (multiplying by $a + bi$ with $a, b > 0$ advances quadrant by at most $1$ and increments turns iff $3 \to 0$) and independently cross-checked all 8 angle inequalities numerically (`ANGLES_INDEP=PASS`: $13\phi_1 + 2\phi_2 \approx 6.710 > 2\pi$, $9\phi_2 \approx 7.407 > 2\pi$, $\cos(\Delta/2) \approx 0.9661 > 0.96$, $\cos W \approx 0.9912 > 0.99$).
- **Lemma 4 (15-Gon cyclic order lock & rigidity) — PASS:** Works purely on the 15 rays $\overrightarrow{p w_k}$ from $p$ without assuming convexity, non-crossing spokes, or consistent global orientation. Any non-cyclic ray order has $s \ge 2$ jumps of cyclic distance $\ge 2$ ($s = 1$ is impossible in the 2-regular cycle $C_{15}$), contradicting $13\phi_1 + 2\phi_2 > 2\pi$. Pairing the other 14 edges into 7 two-steps gives $\alpha_k < \Delta < \pi/2$; decomposing the 11 edges outside a 4-step arc into 5 two-steps + 1 single step gives $\gamma_4 < 2\pi - 5\phi_2 - \phi_1 < \pi$.
- **Lemma 5 (Universal Cluster Isolation) — PASS:** Checked convex quadratic $f(R) = R^2 - \frac{48}{25} r R + r^2 - 16$ at $R = 4$ ($r(r - 192/25) \le 0$) and $R = 5$ ($2500 f(53/50) = -131 < 0$, $2500 f(384/50) = -14364 < 0$), ruling out $d(p, q) \in [1.06, 7.68]$ for all $p, q \in I(X)$. Since $2\delta = 2.12 < 7.68 = D$, $p \sim_X q \iff d(p, q) < \delta$ is an equivalence relation partitioning $I(X)$ into non-empty clusters of diameter $< \delta$ separated by $> D$. Works independently of per-point ring orientation.
- **Lemma 6 (Cluster Bijections & Commutation) — PASS:** Checked well-definedness ($2 + \delta = 3.06 < D$), two-sided invertibility $\mu_{Y \to X} = \mu_{X \to Y}^{-1}$ ($2 < D$), $1 \times 1$ square commutation ($4 < D$), and exact $15 \times 15$ torus slide $E_{\mathrm{macro}} \circ N_{\mathrm{macro}} = N_{\mathrm{macro}} \circ E_{\mathrm{macro}}$ on $\mathcal{C}(G_{0, 0})$ with zero drift, even on arbitrary disconnected/multi-sheet/orientation-mixed models.

---

## 3. Adversarial Audit of Lemmas 7–10 & Wang Tiling Equisatisfiability

- **Lemma 7 (Pockets) — PASS:** All 9 allowed sets $A$ have pairwise cyclic distance $\ge 5$, so non-pocket gaps between $\mathcal{F}_A$ vertices are strictly 1-steps (killed by $9\phi_2 > 2\pi$). Pocket diameter $< \sqrt{3/2} < 1.23 = \rho_P$ via $\cos W > 99/100$; distinct pockets at cyclic distance $\ge 5$ have both arcs $> 2\phi_2 + \phi_1 > \pi/2$, giving $d^2 > 32 > 4^2$ and $> (2\rho_P)^2$.
- **Lemma 8 (Cluster Synchronization) — PASS:** Because every rail node $U$ (including $G_{0, 0}$) carries $\mathrm{Iso}(R^U_{k, s})$ for $k \in \{0, 5\}, s \in \{1..5\}$, any $p_1, p_2 \in c \in \mathcal{C}(U)$ satisfy $d(u_k(p_1), u_k(p_2)) < \delta = 1.06$; since $u_k \in P_k$, opposite-polarity witnesses in the same pocket would satisfy $d < \rho_P + \delta + \rho_P = 3.52 < 4$, contradicting $\mathrm{FAR}(B, \overline{B})$ — invariant across the entire cluster regardless of local ring orientation.
- **Section 3.2 (Copy, 2-Clause, 3-Clause, One-Hot + Tseitin) — PASS:** Audited all 6 pocket-pair copies (`(0,5)→(5,10)→(10,0)` and `→(0,7),(5,12),(10,2)`), 2-clauses (incl. $m=1$ unit clause), 3-clauses via 3-pocket selector $S \in P_0 \cup P_5 \cup P_{10}$ (all valid witness placements have cyclic distance $\ge 2$ on `RING15`), and Tseitin chains for $m \ge 3$ (standard witness $z_j = \mathbf{1}[f(x, y) > j]$).
- **Lemma 9 (Micro-Step Bit Transfer) — PASS:** Step A transfers $B^U \to B^{\text{mid}}$ on ring $R^U$ using $d(u_{k,1}(p), u_{k,1}(p')) \le 3 < D \implies d(u_k(p), u_k(p')) < \delta$ and $\rho_P + \delta + \rho_P = 3.52 < 4$. Step B transfers $R^U \to R^V$ at the single point $p'$ using Bridge (3) ($u_k(p') \in P_k(p'; v(p'))$, hence $d(y, v_0(p')) < 2\rho_P = 2.46 < \sqrt{32}$), locking $\mathrm{val}_{B^V}(\mu_{U \to V}(c)) = \mathrm{val}_{B^U}(c)$ even across potential orientation differences.
- **Lemma 10 (Rail-to-Macro Sync) — PASS:** Induction along $r = 0 \dots 50$ uses macro-ties $\mathrm{BEQ}(G_{i,0}, E_{50i+r})$ ($r = 1..49$) and Layer 1's $\mathrm{BEQ}(G_{i,0}, G_{i+1,0})$ ($r = 50$) with $d(q_{r+1}, q_{r+1}^*) \le 3 < D$, proving $e^{(749)} \circ \dots \circ e^{(0)} = E_{\mathrm{macro}}$ and $n^{(749)} \circ \dots \circ n^{(0)} = N_{\mathrm{macro}}$.
- **Equisatisfiability (§5.1–§5.2) — PASS:** Completeness extracts $f(x, y) = \tau(E_{\mathrm{macro}}^x N_{\mathrm{macro}}^y(c_0))$ on $\mathbb{Z}^2$ cleanly. Soundness constructs the explicit scale-$10000$ ($L = 150000, h = 200$) $\mathbb{Z}^2$-periodic model; verified $t = 749 \to 750$ boundary wrap matching $t^W_a(x+1, y) = \mathbf{1}[f(x, y) = a]$, macro-tie distances $\le 50h = 10000$, and cross-cell separation $> 50000 > 40000$ for every literal including nested rings $\mathrm{Iso}(R^U_{k, s})$ (see minor note `N1`).

---

## 4. Verifier Execution & External AST Audit

Command run:
```text
.venv/bin/python -B -W error -u targets/du-alechina-jair5140-lnfs-lbpt-r2-decid/notes/attack-5-verify.py
```

Verbatim stdout (exit code `0`, stderr empty):
```text
AST_SELF_AUDIT=PASS nodes=7633 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] | ALG_IDS=50 GAUSS_ANGLES=8 | RING15 max_beq2=99818225 min_adj2=426386665 min_far2=1615879204 wrap=17280 | GADGETS masks=150 copy=24 c2=6 c3=8 transfer=36 | ONEHOT_TSEITIN=62 | CONCRETE_MODELS=5964 | SIGMA0_LBPT=49 | ALL_CHECKS_PASSED
```

- External AST check confirmed `EXT_AST=PASS imports=['ast', 'sys'] floats=0 binops=['Add', 'Mult', 'Sub']` (strictly pure-integer arithmetic).

---

## 5. Non-Blocking Note

- **`N1` (Minor expository clarity in §5.2, non-blocking):** In the final cross-cell bullet of §5.2, note explicitly that for a nested isolation gadget $\mathrm{Iso}(R^U_{k, s})$ (whose base set is the constant-shifted lattice $I(R^U_{k, s}) = c_0 + L\mathbb{Z}^2$), all fresh ring variables $R^{R^U_{k, s}}_{\ell, t}$ only appear in literals internal to $\mathrm{Iso}(R^U_{k, s})$, so $c_0$ cancels identically in every cross-cell difference and every attached ring point lies within radius $49660 < 50000$ of its own base cell center $c_0 + (Lx, Ly)$ (giving cross-cell distance $\ge 150000 - 2\cdot 49660 = 50680 > 40000$).
