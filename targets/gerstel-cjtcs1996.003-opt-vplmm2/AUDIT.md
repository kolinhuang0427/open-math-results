# Blind Adversarial Audit (Pass 1): `gerstel-cjtcs1996.003-opt-vplmm2`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind — read ONLY `PROOF.md`, `verify.py`, and the downloaded *CJTCS* 1996 VoR PDF/HTML; did NOT read `notes/` or prior gate receipts)
- **Target:** `targets/gerstel-cjtcs1996.003-opt-vplmm2/`
- **Audit Window (UTC):** `2026-12-26T05:25:35Z` – `2026-12-26T05:30:17Z`
- **Verdict:** **`PASS`**

---

## 1. Primary Source Verification (*CJTCS* 1996, Article 3 VoR)

Downloaded and visually inspected the compiled *Chicago Journal of Theoretical Computer Science* Version of Record PDF (`https://cjtcs.cs.uchicago.edu/articles/1996/3/cj96-03.pdf`, `doi:10.4086/cjtcs.1996.003`) and article landing page (`https://cjtcs.cs.uchicago.edu/articles/1996/3/contents.html`):

- **VoR metadata verified:**
  - Title & authors: Ornan Gerstel, Israel Cidon, and Shmuel Zaks, *"Optimal Virtual Path Layout in ATM Networks with Shared Routing Table Switches"*, *Chicago Journal of Theoretical Computer Science*, Volume 1996, Article 3 (`31 October 1996`, *Selected Papers from PODC 1994*, David Peleg ed.).
  - File details: `395,321` bytes, `39` PDF pages (`3` frontmatter pages `[i]`–`[iii]` + printed pp. `1–36`), SHA-256 `30d2f1bba60c8908c1cca90f9462440164c79d060a87cbb9dce3bd43ea41e64e`.
  - License (PDF p. `[ii]`): © 1996 The Massachusetts Institute of Technology (MIT Press open subscriber/attribution archive license; prohibits use in a competing commercial product).
- **Exact open problem quote (`PROOF.md:7`, verified against PDF p. 35 / printed p. 32, §A.2-3):**
  - Verbatim match: *"We first reduce the OPT-VPL$^{\mathrm{m\text{-}m}}$ (1) problem to SFI, and then reduce OPT-VPL$^{\mathrm{m\text{-}m}}$ ($h + 2$) to OPT-VPL$^{\mathrm{m\text{-}m}}$ ($h$) for every $h$, by this proving that OPT-VPL$^{\mathrm{m\text{-}m}}$($h$) is NP-complete for every odd $h$. A proof that OPT-VPL$^{\mathrm{m\text{-}m}}$(2) is NP-complete would suffice to extend this result to every $h > 0$."*
  - Also inspected §6 (*Summary*, printed p. 26 / PDF p. 29): no conflicting remarks.
- **Exact definitions verified (`PROOF.md:9-18` vs §2 printed pp. 5–7 / PDF pp. 8–10 and §A.2-2 printed p. 32 / PDF p. 35):**
  - **VPL (Def. 1, pp. 5–6):** $\Psi = (G_\Psi, \mathcal{I})$ with $G_\Psi = (V, E_\Psi)$ and $\mathcal{I}: E_\Psi \to \mathcal{P}(G)$ mapping each virtual edge $\psi = (a, b)$ to a simple undirected path in $G$ between $a$ and $b$. Exact match.
  - **Shared vertex load (Def. 3 & §2-5 / footnote 2, p. 6):** $\mathcal{L}(v) = |\{\psi \in E_\Psi \mid v \in \mathcal{I}(\psi)\}|$, explicitly counting both endpoints and intermediate vertices; $\mathcal{L}(\Psi) = \max_{v \in V} \mathcal{L}(v)$. Exact match.
  - **Hop count & $h$-feasibility (Defs. 4–5, pp. 6–7; §A.2-2, p. 32):** Unbounded stretch $\mu = \infty$ makes the stretch condition vacuous, so $\mathcal{H}_\infty(v, w) = \mathrm{dist}_{G_\Psi}(v, w)$ (with $\mathcal{H}_\infty(v, w) = \infty$ across components and $\mathcal{H}_\infty(v, v) = 0$); $h$-feasibility is $\max_{v, w \in V} \mathcal{H}_\infty(v, w) \le h$, i.e. $\mathrm{diam}(G_\Psi) \le h$. Exact match.
  - **Decision problem `OPT-VPLm-m(h)` (§A.2-2, p. 32):** Instance $(G = (V, E), L > 0)$, Question: assuming $\mu = \infty$, does there exist an $h$-feasible $\mathrm{VPL}^{\mathrm{m\text{-}m}}$ $\Psi$ on $G$ with $\mathcal{L}(\Psi) \le L$? Exact match.
- **Audit of the $h > 2$ remark & the paper's Lemma 14 (PDF pp. 36–37 / printed pp. 33–34):**
  - `PROOF.md:24` and `PROOF.md:347` accurately scope Theorem 1 strictly to $h = 2$ and state transparently that extending `NP`-completeness to all $h > 0$ invokes Lemma 13 and Lemma 14 of Gerstel–Cidon–Zaks (1996) without re-proving their $h \to h + 2$ reduction.
  - *Observation on the 1996 paper's own Lemma 14 (non-blocking for `PROOF.md`):* In `Proof of Lemma 14-5` (printed p. 33), the authors attach $M = nL$ leaves per vertex and write that by pigeonhole some neighbor $c \in V$ of $a$ appears in at least $M/n$ VPs, concluding $\mathcal{L}(c) \ge M + M/n > M + L = L'$. Strictly speaking, $M + M/n = M + L = L'$ (not strictly $> L'$); however, since $a$ has at most $n - 1$ neighbors in $V$ (for $n \ge 2$), the actual pigeonhole bound is $\lceil M/(n-1) \rceil > L$ (or setting $M = nL + 1$ fixes it directly; polynomial size also assumes $L < n - 1$, as in Proposition 1). This is a minor slip in the 1996 paper's own Lemma 14, not in `PROOF.md`.

---

## 2. Step-by-Step Mathematical Audit of `PROOF.md`

Every proposition, lemma, sign, quantifier, parameter bound, and edge case was checked adversarially:

1. **Proposition 1 (`NP` membership, `PROOF.md:43-54`) — SOUND.**
   - Disconnected graphs (NO), connected $|V| \le 1$ (empty VPL, YES), and connected $L \ge |V| - 1$ (star VPL routed along a spanning tree: $|E_\Psi| = |V| - 1 \le L$, $\mathrm{diam}(G_\Psi) \le 2$, YES — handles arbitrarily large binary $L$ in poly-time) are all handled cleanly.
   - For connected $1 \le L < |V| - 1$: deleting self-loops and parallel VPs cannot increase $L_\Psi(v)$ and preserves $\mathrm{dist}_{G_\Psi}$ because $\mu = \infty$. Simple $G_\Psi$ satisfies $2|E_\Psi| \le \sum_{\psi} |V(I(\psi))| = \sum_v L_\Psi(v) \le |V|L < |V|^2$, yielding an $O(|V|^3 \log |V|)$-bit certificate checkable in deterministic polynomial time.
2. **Lemma 1 (Zero-Transit Lemma & Exact Slack Identity, `PROOF.md:58-82`) — SOUND.**
   - At $N = L^2 - L + 2$ ($L \ge 2$): $L_{\Psi'}(v) = \deg_H(v) + \mathrm{transit}_{\Psi'}(v) \le L$ because each $I(\psi)$ is a simple path with two distinct endpoints, so endpoint vs. internal occurrences at $v$ are disjoint.
   - Diameter $\le 2$ gives $L^2 - L + 2 \le 1 + \deg_H(v) + \deg_H(v)(L - 1) = 1 + L\deg_H(v) \implies L\deg_H(v) \ge L(L-1)+1 \implies \deg_H(v) \ge L$ (integrality, $L \ge 2$), forcing $\deg_H(v) = L$ and $\mathrm{transit}_{\Psi'}(v) = 0$ everywhere, hence $H \subseteq G$ and $\mathrm{diam}(H) = 2$ (as $L < L^2 - L + 1 = N - 1$ for $L \ge 2$).
   - Double-counting ordered non-backtracking length-$2$ walks $(x, u, w)$ yields $L(L-1) - (N - 1 - L) = L(L-1) - (L^2 - 2L + 1) = L - 1$, with every summand non-negative since $\mathrm{diam}(H) = 2$.
3. **Lemma 2 (Augmented Orthogonal Polarity Graph $ER^+(q)$, `PROOF.md:84-134`) — SOUND.**
   - In $\mathrm{char}(\mathbb{F}_q) = 2$ ($q = 2^r$, $r \ge 3$, $m = q - 1$ odd, $L = q + 1$, $N = q^2 + q + 2 = L^2 - L + 2$): $u \cdot u = (u_0 + u_1 + u_2)^2$, so $\ell_\infty$ is a line of $q+1$ absolute points with fixed canonical vectors $p_\infty = (0,1,1)$ and $p(t) = (1, t, 1+t)$; $c_{\mathrm{hub}} = (1,1,1)$ has $c_{\mathrm{hub}} \cdot c_{\mathrm{hub}} = 1 \neq 0$ and $c_{\mathrm{hub}}^\perp = \ell_\infty$.
   - Dot products $p(t) \cdot p(s) = t + s \neq 0$ ($t \neq s$) and $p(t) \cdot p_\infty = 1 \neq 0$ make $\ell_{p, p'} = \log_g((p \cdot p')^{-1}) \in \mathbb{Z}_m$ well-defined and symmetric.
   - Normalized affine points $x(p, a) = c_{\mathrm{hub}} + g^a p$ ($a \in \mathbb{Z}_m$) partition $A$ into $q + 1$ independent sets $B_p$ of size $m$; inter-block orthogonality $1 + g^{a+b}(p \cdot p') = 0 \iff a + b \equiv \ell_{p, p'} \pmod m$ yields perfect matchings $M_{p, p'}$.
   - Non-degeneracy of $\cdot$ gives $|u^\perp \cap v^\perp| = 1$ for distinct $u, v \in PG(2, q)$, establishing $L$-regularity, diameter $2$, unique common neighbor $z = x^\perp \cap y^\perp \in B_{p''}$ ($p'' \notin \{p, p'\}$) for all $x \in B_p, y \in B_{p'}$ ($p \neq p'$), perfect matching of $q/2$ edges on $N_{ER^+(q)}(x) \cap A$, and unique common neighbor $p \in \ell_\infty$ (no common neighbor in $A$) for distinct $x, y \in B_p$.
4. **Lemma 3 (Base-$K$ Sidon Shift Sets, `PROOF.md:136-159`) — SOUND.**
   - For $n = 4n_0 \ge 4$, $K = 2n + 1$, $q = 2^r \ge \max(3K^2 + 1, 16n + 30)$, we have $3K^2 + 1 = 12n^2 + 12n + 4 > 16n + 30$, $m = q - 1 \ge 3K^2$, and $q < 2(3K^2 + 1) = O(n_0^2)$.
   - For $1 \le i < j \le n$: $0 \le r_0, r_1 \le i + j \le 2n - 1 < K$, so $\delta_i(c_1) + \delta_j(c_2) = t_2 K^2 + r_1 K + r_0 \le 3K^2 - 1 < m$. Uniqueness of base-$K$ digits and pairwise distinctness of $\{0, i, j, i+j\}$ uniquely recover $(c_1, c_2)$ (and by symmetry, the 9 sums are distinct for all $i \neq j$).
5. **Lemma 4 (Coset Cross-Ratio Gadget, `PROOF.md:161-175`) — SOUND.**
   - Since $\mathrm{ord}(g) = q - 1 \ge 7 > 1$, $g \notin \{0, 1\}$, so $V_0 = \{0, 1, g, 1+g\}$ is a $2$-dim $\mathbb{F}_2$-subspace partitioning $\mathbb{F}_q$ into $q/4$ disjoint cosets.
   - Ordered $(p(\alpha), p(\alpha+1), p(\alpha+1+g), p(\alpha+g))$ gives $\ell_{p_1, p_2} = \ell_{p_3, p_4} \equiv 0$ and $\ell_{p_2, p_3} = \ell_{p_4, p_1} \equiv -1 \pmod m$.
   - Checked composition signs around the 4-cycle: $\tilde c_1(a) = \tilde c_2(-a) = \tilde c_3(-1 - (-a)) = \tilde c_3(a - 1) = \tilde c_4(1 - a) = \tilde c_1(-1 - (1 - a)) = \tilde c_1(a - 2 \bmod m)$. Because $m = 2^r - 1$ is odd, $\gcd(2, m) = 1$, forcing constancy of all $\tilde c_s$.
6. **Section 5 (Deterministic Poly-Time Reduction, `PROOF.md:177-210`) — SOUND.**
   - Trivial cases: $n_0 = 0 \mapsto (K_2, 1)$ (YES: single edge has load $1$, diam $1$); self-loop $\mapsto (C_4, 1)$ (NO: max degree $\le 1$ on $4$ vertices is disconnected, diam $\infty$).
   - Deterministic $\mathbb{F}_q$ construction via trial division up to degree $\lfloor r/2 \rfloor$ ($O(q^{3/2} r^2)$), tables ($O(q^2 r^2)$), and lexicographically first primitive root ($O(q^2)$); $q/4 > 4n_0 > n_0$ cosets; Rules (1)–(6) partition unordered pairs cleanly (Rules (4) and (5) are disjoint since Rule (4) is intra-coset and Rule (5) connects distinct vertices $u \neq v$). Total size $N = O(n_0^4)$, $|E(G)| = O(n_0^6)$, polynomial time.
7. **Proposition 5 (Completeness, `PROOF.md:214-231`) — SOUND.**
   - The block-translation bijection $\Phi(x(i, a)) = x(i, a + \sigma(i) \bmod m)$ maps $ER^+(q)$ isomorphically to an $L$-regular diameter-$2$ graph $H$, sending every $M_{i, j}$ to $M_{i, j}[\sigma(i), \sigma(j)]$. Checked all 6 edge categories: every edge of $H$ lies in $E(G)$, so Lemma 1(1) gives YES.
8. **Proposition 6 (Block Matchings & Frozen Rigidity, `PROOF.md:238-244`) — SOUND.**
   - Rule (1) vertices have exact degree $L$ in $G$, forcing all their incident edges into $H$. For each $x \in B_i$ and $j \neq i$, $x \notin N_H(p_j)$ and $\mathrm{diam}(H) = 2$ force $|N_H(x) \cap B_j| \ge 1$; $\deg_H(x) = q + 1$ with $p_i \in N_H(x)$ forces equality $|N_H(x) \cap B_j| = 1$, giving perfect matchings $\pi_{i, j}$ with $\pi_{k, k'} = M_{k, k'}$ for frozen $k, k' \in F_0$ by Rule (2).
9. **Proposition 7 (Uniform Shift Colour on Variable-to-Frozen Edges, `PROOF.md:246-292`) — SOUND.**
   - Checked anchor sign: $M_{i, k}(x(i, u - \delta_i(c))) = x(k, \ell_{i, k} + \delta_i(c) - u \bmod m) = M_{i, k}^{(c)}(x)$. Exact.
   - Checked unique-neighbor property (U): for every $w \in B_m$ ($m \in F_0$, including $w \in U_{\mathrm{maj}} \sqcup U_{\mathrm{rem}}$) and every $c \in \{0, 1, 2\}$, any $y \in N_H(w) \cap U_c$ lies in $B_k$ ($k \in S_c \setminus \{m\} \subseteq F_0$), so $\{w, y\} \in M_{m, k}$ and $y = M_{i, k}(x_c)$; since $m \neq i$, $y = w^\perp \cap x_c^\perp$ is unique by Lemma 2(5), giving $d_c(w) \le 1$.
   - Checked Step 1: deleting $(n - 1) + r$ vertices from the $q/2$-edge matching $ER^+(q)[N_{ER^+(q)}(x_{c^*}) \cap A]$ leaves $\ge q/2 - (n - 1) - r$ edges in $E_{00}$, so $2|E_{00}| \ge q - 2(n - 1) - 2r$.
   - Checked Case A: $m \neq i$ (distinct anchors $x_{c^*} \neq x_c$), and fixing $u_b \in U_{\mathrm{rem}}$ ($r$ choices) and $m \in \mathcal{V} \setminus \{i\}$ ($n - 1$ choices) uniquely fixes $w = M_{k_b, m}(u_b)$ and $u_a = w^\perp \cap x_{c^*}^\perp$, giving $|\mathcal{P}_A| \le r(n - 1)$ and $|\mathcal{P}_B| \ge r(f_0 - n + 1)$.
   - Checked Subcase B1: $d_{c^*}(w) \in \{0, 1\}$ and $t(w) = d_{c'}(w) + d_{c''}(w) \in \{0, 1, 2\}$ yield $|\mathcal{P}_{B1}| \le \sum_{w \in W_{\mathrm{frz}}} (|N_H(x) \cap N_H(w)| - 1)$.
   - Checked Subcase B2: each $e = \{v_0, v_1\} \in E_{0, \mathrm{rem}}$ ($v_0 \in U_{\mathrm{maj}}, v_1 \in U_{\mathrm{rem}}$) receives $\le d_{c^*}(v_0) \le 1$ pair with $w = v_0$ and $\le d_{c'}(v_1) + d_{c''}(v_1) \le 2$ pairs with $w = v_1$, total $\le 3$, so $2|E_{0, \mathrm{rem}}| \ge \frac{2}{3}|\mathcal{P}_{B2}|$.
   - Checked Step 3 algebra: $|\mathcal{P}_{B1}| + \frac{2}{3}|\mathcal{P}_{B2}| \ge \frac{2}{3} r(f_0 - n + 1)$ yields $2r(f_0 - n - 2) \le 6(n - 1)$. Since $q \ge 16n + 30$, $3f_0 \ge q + 1 - n \ge 15n + 31 > 12n - 3 \implies f_0 \ge 4n$, so $f_0 - n - 2 \ge 3n - 2 > 0$; $r \ge 1$ would force $f_0 \le 4n - 1$, contradiction. Hence $r = 0$, and $g_i = M_{i, k_0}^{-1} \circ \pi_{i, k_0}$ (for any $k_0 \in F_0$) is a bijection.
10. **Proposition 8 (Variable–Variable Edges Respect Induced Bijections, `PROOF.md:294-317`) — SOUND.**
    - If $\{a, b\} \notin M_{i, j}$ ($a = g_i(x), b = g_j(y)$), then $2|E(H[U])| \ge q - 2n + 2$ from (2) with $r = 0$.
    - Counting bad frozen portals $k \in F_0$: at most $1$ has $w_k \in N_H[x]$ (since $w_k \neq x$ and $w_k = a^\perp \cap b^\perp$); $0$ have $m_k = j$ (since $M_{i, j}(a) \neq b$ in $B_j$ share no common neighbor in $A$ by Lemma 2(5)); at most $n - 2$ have $m_k \in \mathcal{V} \setminus \{i, j\}$.
    - At least $f - 1 - (n - 2) = q - 2n + 2$ good frozen portals $k$ have $w_k \in V \setminus N_H[x]$ with $\{y, u_k\} \subseteq N_H(x) \cap N_H(w_k)$ ($y \in B_j \neq u_k \in B_{m_k}$). Plugging into (S) gives $q \ge 2q - 4n + 4 \implies q \le 4n - 4$, contradicting $q \ge 16n + 30$.
11. **Proposition 9 (Extraction of a Proper $3$-Coloring, `PROOF.md:319-340`) — SOUND.**
    - Checked inverse formula: $x(i, u) = g_i^{-1}(x(i, a)) \implies u - \delta_i(\tilde c_i(a)) \equiv a \pmod m \implies g_i^{-1}(x(i, a)) = x(i, a + \delta_i(\tilde c_i(a)) \bmod m)$.
    - For $b = (\ell_{i, j} - a) \bmod m$, $x = g_i^{-1}(x(i, a))$, $y = \pi_{i, j}(x)$, Proposition 8 gives $y = g_j^{-1}(x(j, b))$, so $\{x, y\} \in M_{i, j}^{(\tilde c_i(a), \tilde c_j(b))}$. By Lemma 3(2), the $9$ matchings are pairwise disjoint, forcing Rule (4) diagonal equality (yielding constancy via Lemma 4) and Rule (5) off-diagonal properness at $a = 0$.

---

## 3. Computational Verification, AST Audit & Clean-Room Checks

### 3.1 Execution of `targets/gerstel-cjtcs1996.003-opt-vplmm2/verify.py`
Command run: `.venv/bin/python -B -W error -u targets/gerstel-cjtcs1996.003-opt-vplmm2/verify.py` (exit code `0`, zero `__pycache__` created):

```text
AST_SELF_AUDIT=PASS nodes=5193
ER_PLUS_EXACT_OK cases=[(2, 3, 8), (4, 5, 22), (8, 9, 74), (16, 17, 274)]
COSET_CROSS_RATIO_OK cases=[(8, 2, 7), (16, 4, 15), (32, 8, 31), (64, 16, 63)]
SIDON_9MATCHING_OK cases=[(1, 4, 256, 6), (2, 8, 1024, 28), (3, 12, 2048, 66), (4, 16, 4096, 120), (5, 20, 8192, 190), (6, 24, 8192, 276), (7, 28, 16384, 378), (8, 32, 16384, 496)]
CONCRETE_K2_AND_MUTATIONS_OK valid_colorings=6 improper_blocked=True muts_rejected=2
ALL_CHECKS_PASSED
```

### 3.2 Independent AST Audit & `PROOF.md` Hygiene Check
Performed independently via `/tmp/audit_gerstel/cleanroom_audit.py`:
- **`verify.py` AST:** `imports=['ast', 'sys']`, `floats=[]`, `banned_ops=[]`, `extra_ops=[]` (ZERO `Div`/`FloorDiv`/`Mod`/`Pow`/`LShift`/`RShift`/`BitOr`/`BitAnd`/`BitXor`/`Invert` across ALL `BinOp`, `AugAssign`, and `UnaryOp` nodes!), `banned_names=[]` (`divmod`/`pow`/`round`/`eval`/`exec`/`compile`/`__import__`/`float`/`complex`/`Decimal`/`Fraction` all absent). `CLEANROOM_AST=PASS`.
- **`PROOF.md` hygiene:** `dd=102` (even), `single_unesc=2048` (even), `escaped=0`; zero custom macros (`\newcommand`/`\renewcommand`/`\def`/`\DeclareMathOperator`), zero `file://`, `notes/`, `## Literature Check`, or internal telemetry leaks. `CLEANROOM_HYGIENE=PASS`.

### 3.3 Independent Zero-Shared-Code Clean-Room Verification
Wrote completely independent scripts (`/tmp/audit_gerstel/cleanroom_audit.py` and `/tmp/audit_gerstel/cleanroom_extra.py`) using integer polynomial arithmetic over $\mathbb{F}_2$ (not bit-tuples) and direct enumeration of all $q^2 + q + 1$ projective points of $PG(2, q)$:
- `CLEANROOM_PROJECTIVE_ER_PLUS_q8=PASS N=74 L=9 irred=0b1011 g=2` (independently verified block decomposition, $M_{p, p'}$ matchings, $L$-regularity, diameter $2$, exact slack $q$, and $N(x) \cap A$ perfect matching of $q/2$ edges directly from $PG(2, 8)$).
- `CLEANROOM_PROJECTIVE_ER_PLUS_q16=PASS N=274 L=17 irred=0b10011 g=2` (same full projective check on $PG(2, 16)$).
- `CLEANROOM_ACTUAL_PARAMS_n0=1_q=256=PASS irred=0b100011011 g=3 cosets=64 f0_min=85`
- `CLEANROOM_ACTUAL_PARAMS_n0=2_q=1024=PASS irred=0b10000001001 g=2 cosets=256 f0_min=339`
- `CLEANROOM_ACTUAL_PARAMS_n0=3_q=2048=PASS irred=0b100000000101 g=2 cosets=512 f0_min=679`
  (Verified deterministic irreducible polynomials, primitive roots, all $q/4$ disjoint coset cross-ratios $= -2 \bmod m$, full Lemma 3 Sidon 9-matching disjointness, and Prop. 5/9 identities on the actual smallest reduction fields $q = 256, 1024, 2048$!)
- `CLEANROOM_INEQ_n0_1_TO_200=PASS` (verified all parameter and soundness inequalities of Lemmas 3–4 and Propositions 7–8 for $n_0 \in \{1, \dots, 200\}$).
- `CLEANROOM_PROP7_DIRECT_CHECK=PASS e00=1 P_A=9 P_B1=29<=30 P_B2=4<=3*4 max_ehit=2` (directly verified Eq. (U), Step 1, Case A, Subcase B1, and Subcase B2 counting on a concrete mixed-colour configuration on $ER^+(16)$).
- `CLEANROOM_PROP8_DIRECT_CHECK=PASS bad1=1 bad2_j=0 bad2_other=1 good=11>=10` (directly verified Prop. 8's bad-portal bounds on $ER^+(16)$).

---

## 4. Minor Non-Blocking Nits (Cosmetic / Comment / Coverage Only)

None of the following affect mathematical soundness or the `PASS` verdict, and are logged purely for transparency:

1. **`verify.py:463` comment mismatch:** Comment reads `# plus 3 adversarial mutations breaking diameter-2!`, while the code implements `2` adversarial mutations (`mutA` matching swap and `mutB` edge deletion, returning `valid_H, 2`, matching `PROOF.md:360` which accurately states `2 adversarial mutations`).
2. **`verify.py:182–184` rough comment & extra $r \in \{1, 2\}$ cases:** The `GF_POLYS` comment for `r=1` contains rough drafting wording (`x^1 + 0 = x? Actually GF(2) needs degree 1: x`); Test 1 also checks $r \in \{1, 2\}$ beyond `PROOF.md` Lemma 2's stated hypothesis $r \ge 3$ (mathematically valid since $x$ is irreducible over $\mathbb{F}_2$ and $ER^+(2), ER^+(4)$ also satisfy Lemma 2).
3. **`verify.py:510` comment typo:** Reads `rebuild per Step 5` (referring to Section 5, Step 3 of `PROOF.md`).
4. **`verify.py:4` header phrasing:** Header reads `NP-completeness of OPT-VPLm-m(2) (and hence OPT-VPLm-m(h) for every h > 0)`, slightly less qualified than `PROOF.md:24` and `PROOF.md:347` which properly scope $h > 2$ as a remark invoking the paper's Lemma 14.
5. **`verify.py:491–504` custom shifts in Test 4:** Because $ER^+(16)$ ($m = 15$) is smaller than the Lemma 3 threshold ($q \ge 256$ for $n_0 = 1$), Test 4 uses custom shifts `(0, 1, 4)` (coset 1) and `(0, 2, 7)` (coset 2) to test completeness and mutations on a concrete $274$-vertex graph; on intra-coset equality edges both endpoints share `(0, 1, 4)` (whose off-diagonal sums `{1, 4, 5}` collide with each other while staying disjoint from the 3 distinct diagonal sums `{0, 2, 8}`), whereas the 9 sums on the $K_2$ coloring edge `(0, 1, 4) + (0, 2, 7)` are all distinct mod $15$, and the actual Lemma 3 Sidon shifts are verified independently in Test 3 and in our clean-room checks at $q = 256, 1024, 2048$.

---

## 5. Final Verdict

**`PASS`** — Every lemma, proposition, reduction rule, algebraic identity, inequality, and edge case in `PROOF.md` is completely sound and verified against the *CJTCS* 1996 VoR PDF; `verify.py` is pure exact integer arithmetic with zero banned operators and passes cleanly; independent zero-shared-code clean-room checks confirm all geometric, algebraic, and parameter-regime claims.
