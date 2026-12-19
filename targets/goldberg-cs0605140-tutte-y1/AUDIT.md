# Blind Adversarial Audit (`audit-2`) — `goldberg-cs0605140-tutte-y1`

- **Auditor:** `audit-2` (Pro), strictly blind.
- **Files inspected:** `tools/.arxiv_cache/eprint/cs_0605140/version2.tex` (Goldberg–Jerrum, *I&C* 2008 / `arXiv:cs/0605140v2`, L77–250, L405–530, L960–1010), `tools/.arxiv_cache/eprint/1202.0313/main.tex` (Goldberg–Jerrum, *SICOMP* 2014 / `arXiv:1202.0313v5`, L815–860, L2635–2685), `TARGET.md`, `PROOF.md`, `notes/check-1-report.md`. Author scratch notes and author's `verify.py` were **not** read.
- **Independent verification rerun (`audit-2`):**
  `.venv/bin/python -B -W error -u targets/goldberg-cs0605140-tutte-y1/notes/check-1-verify.py`
  Exit code `0`:
  `PASS: zero-float Fraction check OK; lem1_lem2_5x=OK, lem3_ut<=delta=OK, end_to_end_graphs=8 total_sign_queries=42788 actual_H_checked=1, planar_simple_dist4_GM=OK (nx=True, gm4=(59v,70e))`
- **Verdict:** **PASS** (0 blocking defects; complete, elementary, airtight proof settling the 20-year-old Goldberg–Jerrum open half-line $x < -1, y = 1$ for every fixed rational $x < -1$ even on simple planar graphs; 4 tiny non-blocking polish notes in §4 for `@scout-4` when setting `status: audited`).

---

## 1. Statement & Primary Source Fidelity

- `TARGET.md` L13 matches `arXiv:cs/0605140v2` (`version2.tex` L95–104, abstract) verbatim (silently correcting the source's `"is is"` typo on L96), explicitly identifying **"the half-line $x < -1, y = 1$ (which is still open)"**, and matching L984–985 (*"We do not know whether the arguments of Theorem~\ref{thm:shift'} can be similarly extended to $q = 0$"*).
- `PROOF.md` L17 & L23 faithfully match Goldberg–Jerrum (`arXiv:1202.0313v5`, `main.tex` L834–840, noting *"whereas the complexity of computing $T(G; x, y)$ is unclear"* at $y = 1$, and `arXiv:1409.5627v4`'s `Sign-Real-NonzeroTutte`), as well as the signed FPRAS definition $e^{-\varepsilon} \le z / T(G; x, 1) \le e^{\varepsilon}$ (avoiding the sign-reversal typo in `cs/0605140v2` eq. (484) for negative $f$).
- All 8 minor cleanup notes from `check-1-report.md` §3 are already cleanly incorporated in `PROOF.md`.

---

## 2. Mathematical Soundness Audit

- **Specialization at $y = 1$ (`PROOF.md` L7–15):** Exact from `cs/0605140v2` eq. (413): $(y - 1)^{|A| - n + \kappa(A)} = 0^{|A| - n + \kappa(A)}$ selects precisely acyclic $F \subseteq E$, giving $T(G; x, 1) = P_G(w)$ ($w = x - 1 = -(r + 1) < -2$) with $\deg P_G \le r(G) \le |V(G)| - 1$, $P_G(1) = T(G; 2, 1) = \#\text{forests}(G)$, and $P_G(0) \ge 1$.
- **Lemma 1 (`PROOF.md` L37–61):** All three 2-terminal identities verified from scratch via $|V| - |F| = c(F)$:
  1. Path $S_L$: $C_{S_L} = 1$, $D_{S_L} = (x^L - 1)/(x - 1)$; for odd $L = 2j + 1$ and $x = -r < -1$, $D_{S_L} = (r^L + 1)/(r + 1) > 0$ and $\alpha(S_L) = (r + 1)/(r^L + 1) > 0$.
  2. Parallel $H_1 \parallel H_2$: $C = C_1 D_2 + D_1 C_2$, $D = D_1 D_2$, $\alpha = \alpha_1 + \alpha_2$.
  3. Series $B \circ K_2$: $C = C_B$, $D = (w + 1) D_B + C_B = x D_B + C_B$, $\alpha = \alpha(B)/(x + \alpha(B))$.
- **Lemma 2 (`PROOF.md` L63–78):** Both edge-replacement and gluing identities verified from scratch (including disconnected $G$ and parallel edges in $G/uv$):
  1. $T(G^K; x, 1) = D_K^{|E|} \gamma^{r(G)} P_G(w/\gamma)$ for connected $K$ with $D_K \neq 0, \gamma = \alpha(K) \neq 0$.
  2. For distinct $u, v$ in the same component of $G$ with $uv \notin E(G)$ and connected $H$ ($D_H \neq 0, \alpha = \alpha(H)$), $c(G^K \cup_{u,v} H) = c(G^K) = c(G^K / uv)$, $r(G/uv) = r(G) - 1$, forests of $G^K$ with $u \not\sim v$ biject with forests of $(G/uv)^K$, yielding $T(G^K \cup_{u,v} H; x, 1) = D_H D_K^{|E|} \gamma^{r(G)} (P_G(z) + (\alpha/\gamma) P_{G/uv}(z))$.
- **Lemma 3 (`PROOF.md` L84–112):** Every inequality verified:
  - Series-parallel odd-path bundle $H(k_1, \dots, k_t) = B(k_1, \dots, k_t) \circ K_2$ is simple, planar with $s, t$ on its outer face, has $\operatorname{dist}_H(s, t) \ge 4$, and is connected whenever $\sum k_j \ge 1$ (guaranteed by $u_t > \delta$, which holds in both Steps 1 and 2).
  - Exact rational greedy loop (`while rem_j > delta`) terminates by $t = \max(1, \lceil \frac{\ln((r+1)/\delta)}{2\ln r} \rceil)$ (verified both when $(r+1)/\delta > 1$ and when $(r+1)/\delta \le 1$) with $u_t - \delta \le u \le u_t$.
  - Multiplicities $k_1 \le \lfloor u_t (r^3+1)/(r+1) \rfloor$, $k_j < r^2 \implies k_j \le \lfloor r^2 \rfloor$ ($j \ge 2$); exact edge/vertex counts $|E(H)| = 1 + 3k_1 + \sum_{j=2}^t (2j+1)k_j \le 1 + 3k_1 + \lfloor r^2 \rfloor(t^2 + 2t - 3) = O_x(u_t + t^2)$ and $|V(H)| = |E(H)| + 2 - \sum k_j \le |E(H)| + 2$; bit-length of internal remainders $\mathrm{rem}_j$ is $O_x(\operatorname{bits}(u_t) + t^2)$.
  - For $u_t \in (\delta, r)$, $u \in (0, r)$, $D_H < 0$, and $\operatorname{denom}(\tilde{z}) \le b^2 N < b D^* = b \prod_{j=1}^t (a^{2j+1} + b^{2j+1}) \le b \cdot 2^t a^{t^2 + 2t} \le b (2a)^{t^2 + 2t}$.
- **Theorem 1 Reduction (Steps 0–3, `PROOF.md` L118–180):**
  - Base problem: $T(G; 2, 1) = \#\text{forests}(G)$ on simple planar graphs is $\#\mathrm{P}$-complete (Vertigan–Welsh 1992, bipartite planar; Vertigan 2005, max-degree 3 planar). Deleting isolated vertices leaves $T(G; 2, 1)$ unchanged and forces $n \le 2m$, $\log n = O(m)$.
  - **Step 1:** $0 < z_{k,t} < 1$, $r/2 < u_{k,t} < r$, $\delta_k \le r/4 < u_{k,t}$, $u_k \in (r/4, r)$, $D_{K_k} < 0$, $\gamma_k < 0$, $z_{k,t} \le \tilde{z}_k \le z_{k,t} + \frac{1}{128 n 2^m}$, hence strictly ordered $0 < \tilde{z}_1 < \dots < \tilde{z}_n < 2^{-m-3}$, $|\gamma_k| \in (2^{m+4}, 16(r+1)n 2^m)$, and $\log_2 q_k = O_x(m^2)$.
  - **Step 2:** $P_{G'}(\tilde{z}_k) \in [1, 2^m]$, $Q_k P_{G'}(\tilde{z}_k) \in \mathbb{Z} \cap [Q_k, M]$ ($M = 2^m Q_k \ge 2$). Case 1 (bridge) exact: $P_{G_i} = (1 + \tilde{z}_k) P_{G_{i-1}}$. Case 2 (non-bridge): $P_{G_i} = P_{G_{i-1}} + P_{G_{i-1}/e_i}$; binary search parameters satisfy $\rho_{\mathrm{test}} \in [2^{-m}, 2^m]$, $\alpha_{\mathrm{test}} > 16$, $\log_2 \alpha_{\mathrm{test}} = O_x(m)$, $u_t \in (r, \frac{16}{15} r)$, $\delta < r/30 < u_t$, $\log_2(1/\delta) = O_x(m^2 n)$, $t = O_x(m^2 n)$, $|E(H)| = O_x(m^4 n^2)$, $D_H > 0$, $0 \le \tilde{\alpha} - \alpha_{\mathrm{test}} \le \varepsilon_{\mathrm{test}}$.
  - **Planarity, simplicity & strict nonzero sign margin:** Since $G_i \subseteq G$ inherits $G$'s planar embedding with $u_i v_i \notin E(G_{i-1})$ and $K_k, H$ are simple series-parallel planar 2-terminal graphs with terminals on their outer faces and $\operatorname{dist}(s, t) \ge 4$, $G_M = G_{i-1}^{K_k} \cup_{u_i, v_i} H$ is simple and planar of size $O_x(m^4 n^2)$. Prefactor sign is $(-1)^{i - 1 + r(G_{i-1})}$. Margin $|B - \tilde{\rho} A| \ge \frac{B}{2M+1} - \frac{1}{6M} \ge \frac{B}{2(2M+1)} > 0$ (as $4M + 2 < 6M$ for $M \ge 2$ and $B \ge 1$), ensuring $T(G_M; x, 1) \neq 0$ strictly on every query and $B - \tilde{\rho} A > 0 \iff A \le \mathrm{mid}$.
  - **Step 3 & Complexity:** Exact Lagrange interpolation over $\mathbb{Q}$ recovers $P_G(1) = T(G; 2, 1)$ in $\operatorname{poly}_x(n, m)$ time from $O_x(m^3 n^2)$ queries. Majority amplification + union bound gives $\#\mathrm{P} \subseteq \mathrm{FBPP}$ (hence $\mathrm{P}^{\#\mathrm{P}} = \mathrm{BPP}$), and standard `SAT` self-reduction yields $\mathrm{RP} = \mathrm{NP}$.

---

## 3. Exact Scope — What Is and Is Not Established

- **Label:** `written proof, internally audited` (not peer-reviewed; Lemmas 1–3, exact zero-float `Fraction` sign-only oracle recovery on 8 graphs / 42,788 queries, and materialized simple planar query graphs verified independently).
- **Established:** Complete unconditional resolution of the open half-line $x < -1, y = 1$ of Goldberg–Jerrum (*I&C* 2008 / `arXiv:cs/0605140v2` and *SICOMP* 2014 / `arXiv:1202.0313v5`): for every fixed rational $x < -1$,
  1. `Sign-Real-NonzeroTutte(x, 1)` (and hence `Sign-Tutte(x, 1)`) is $\#\mathrm{P}$-hard under polynomial-time Turing reductions, even on simple planar graphs;
  2. No FPRAS (nor any randomized poly-time constant-relative-error approximation with error tolerance $\varepsilon \in (0, 1)$, even unconstrained when $T = 0$) exists for $T(G; x, 1)$ on simple planar graphs unless $\mathrm{P}^{\#\mathrm{P}} = \mathrm{BPP}$ (and in particular unless $\mathrm{RP} = \mathrm{NP}$).
- **Not established:**
  1. Does not cover $x \ge -1, y = 1$ (which is outside the $x < -1, y = 1$ half-line; note $x > -1$ has a separate companion analysis in `goldberg-1202.0313-tutte-y1-pos`, and $x = -1$ is at $(-1, 1)$).
  2. Does not cover the other exception noted in `cs/0605140v2`'s abstract (the hyperbola $(x - 1)(y - 1) = 2$ with $y < -1$, which is AP-equivalent to counting perfect matchings).
  3. Does not establish whether approximating the *unsigned magnitude* $|T(G; x, 1)|$ (without revealing the sign) admits an FPRAS, nor hardness for irrational/algebraic $x < -1$ (the statement is for fixed rational $x < -1$, matching `cs/0605140v2`).

---

## 4. Non-Blocking Polish Notes (Optional for `@scout-4` on `status: audited`)

1. `PROOF.md` L87: clarify that $H(k_1, \dots, k_t)$ is connected whenever $\sum_{j=1}^t k_j \ge 1$ (equivalently $u > 0$, guaranteed whenever $u_t > \delta$), and note explicitly that its terminals $s, t$ lie on its outer face (supporting the thin-disk planar replacement in L158).
2. `PROOF.md` L180: replace `"(equivalently |z - T| <= \varepsilon' |T| for fixed \varepsilon' \in (0, 1))"` with `"(or |z - T| <= \varepsilon' |T| for fixed \varepsilon' \in (0, 1))"` (for $\varepsilon \in [\ln 2, 1)$, $e^{\varepsilon} - 1 \ge 1$, though both conditions strictly preserve the sign of $T \neq 0$).
3. `TARGET.md` L15 & L22: remove the screening-era scratch notes (`"— note verify whether..."`, `"Wait: note..."`) and add a brief Resolution Summary pointing to `PROOF.md` & `verify.py`.
4. `PROOF.md` L152: optionally note $|\gamma_k| = (r+1)/\tilde{z}_k < 16(r+1)n 2^m$ in one clause so $\log_2 \alpha_{\mathrm{test}} = O_x(m)$ is completely immediate.
