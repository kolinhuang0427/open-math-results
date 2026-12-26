# Independent Blind Pass-1 Audit: `goos-suomela-toc2016.v012a019-eulerian-tour-pls`

- **Auditor:** `audit-5` (blind Pro pass; `notes/` unread).
- **Verdict:** **`NEEDS_FIX`** (all core mathematics, constructions, bounds, VoR provenance, and `verify.py` are **100% airtight**; one mathematically false characterization of the **weak** PLS model in `Scope and Non-Claims` of `TARGET.md:65` and `COUNTEREXAMPLE.md:138` — plus two minor model-citation/splicing clarifications — must be corrected before `PASS`).

---

## 1. VoR, Verbatim Fidelity, and Hygiene

- **VoR PDF (`https://theoryofcomputing.org/articles/v012a019/v012a019.pdf`):** `HTTP/1.1 200 OK`, `555,008` bytes, `33` pages matching `Vol. 12 (19), 2016, pp. 1–33` (visually verified p. 1 masthead and p. 29 §8; all 33 pages text-checked), SHA-256 `e9f23f4e355781cb120bd4703709ce59e506862b16d30037178502ed1f9b5892` (exact 64-hex match to `TARGET.md:11`), revised Nov. 3, 2016, published Nov. 29, 2016, license `CC-BY 3.0` (`creativecommons.org/licenses/by/3.0/`), `0` errata on landing page.
- **Verbatim quotes:**
  - §8 Open Problem 3 (p. 29) in `TARGET.md:22–25`: exact character-for-character match.
  - §3.1 KKP 1-round PLS (p. 8) in `TARGET.md:31`: exact character-for-character match.
  - Paper context checked across pp. 1–33: Eulerian *graphs* (graph property, `LCP(0)` on connected graphs) appear on pp. 2, 4, 6; Hamiltonian cycles (`Θ(log n)`) on pp. 5, 11; no alternative Eulerian-tour local encoding is defined elsewhere in the paper, and the local edge-pairing encoding $X_v$ matches the paper's $O(\Delta \log n)$ upper bound / $\Omega(\log n)$ §5 lower bound remark on p. 29.
- **Hygiene:** `tools/gen_index.parse_target_md` clean (`slug='goos-suomela-toc2016.v012a019-eulerian-tour-pls'`, `status='candidate'`, `owner='scout-2'`, `updated='2026-12-26T21:04:56Z'`, `contested=False`); `0` siblings across `targets/*/TARGET.md` and `RESULTS.md`; `0` `CONTESTED.md`; balanced `$$`/`$` both raw and stripped of backticks (`TARGET.md`: `4/154`; `COUNTEREXAMPLE.md`: `24/940`); `0` body leaks; `0` `__pycache__`/`.pyc`.

---

## 2. Adversarial Proof Verification (Core Result 100% Airtight)

1. **Base undirected family $G_m$ (KKP 1-round strong PLS, `COUNTEREXAMPLE.md:27–74`):**
   - Verified all 10 edge families connect pairwise-distinct `(L-type, R-type)` pairs as exact $K_{m,m}$ copies (`q_{i,j}` via bijection $(i, j) \mapsto (i, (j+1)\bmod m)$), ensuring simplicity (including $m = 1, 2$), bipartiteness, $n = 8m$, $|E| = 10m^2$, even degrees ($2m$ and $4m$), $\Delta = 4m$, and valid edge-pairings at every vertex (including $\{q_{i,j}, a_{i',j'}\}$ at $z^0_{j'}$).
   - Verified all 4 block traces $(1,0), (0,1), (0,0), (1,1)$ by hand: exact component count $1 + |\{(i,j) : x_{i,j} = y_{i,j} = 1\}|$ and connectedness.
   - Verified fooling-set bound $(2^{s+1} - 1)^{8m} < 2^{8m(s+1)} \implies s > \frac{m}{8} - 1 = \frac{n}{64} - 1 = \frac{\Delta}{32} - 1$.
2. **Layered relay subdivision $G_m^{(r)}$ (LCP with arbitrary horizon $r \ge 1$, `COUNTEREXAMPLE.md:76–117`):**
   - Verified Lemma 2's $(i_{\mathrm{enc}} + k j_{\mathrm{enc}}) \bmod m$ routing requires **zero primality**: hop $0$ determines $j_{\mathrm{enc}} = (u - i_{\mathrm{enc}})\bmod m$; hop $k$ ($1 \le k \le 2r-1$) has $\det\begin{pmatrix}1 & k \\ 1 & k+1\end{pmatrix} = 1$ in $\mathbb{Z}_m$ for every $m \ge 1$ (including composite $m$); hop $2r$ determines $i_{\mathrm{enc}} = (u - 2rj_{\mathrm{enc}})\bmod m$; disjoint family tags $\tau$ eliminate cross-family collisions.
   - Verified layer-index function $\lambda(w) \in \{0, 1, \dots, 2r+1\}$ has $|\lambda(u) - \lambda(v)| = 1$ on every edge, proving bipartiteness, $\mathrm{dist}(L, R) = 2r + 1$, $V[w, r] \subseteq L \cup \mathcal{M}$ for $\lambda(w) \le r$, and $V[w, r] \subseteq \mathcal{M} \cup R$ for $\lambda(w) \ge r + 1$.
   - Verified hybrid proof splicing $(P_x|_{L \cup \mathcal{M}}, P_{x'}|_R)$ when $P_x|_{\mathcal{M}} = P_{x'}|_{\mathcal{M}}$: zero leakage of $x$ to $R$-side balls or $x'$ to $L$-side balls, fixed relay pairings, $|\mathcal{M}| = 20rm$, $n = (20r + 8)m$, $|E| = 10(2r + 1)m^2$, $\Delta = 4m$, and exact bound $s > \frac{m}{20r} - 1 = \frac{\Delta}{80r} - 1 = \frac{n}{20r(20r+8)} - 1$ (handling $r = 0$ via $r' = 1$, and $r = o(\sqrt{n/\log n})$).
3. **Intermediate $\Delta$ ($G_{m,t}$ and $G_{m,t}^{(r)}$, `COUNTEREXAMPLE.md:121`):**
   - Verified attaching simple cycle $C_t$ ($t \ge 3$) at $w^0_0 \in L$ preserves simplicity, connectedness, even degrees, $\Delta = 4m$ (since $2m + 2 \le 4m$ for all $m \ge 1$), $\mathrm{dist}(L, R) = 2r + 1$, and exact component count $1 + \mathrm{coll}$ (and properly does not claim bipartiteness for odd $t$).
4. **Directed variant ($G_m^{\mathrm{dir}}$ and $G_m^{\mathrm{dir},(r)}$, `COUNTEREXAMPLE.md:122–133`):**
   - Verified all 16 directed arc families connect pairwise-distinct `(L-type, R-type)` pairs (zero self-loops, parallel, or antiparallel edges — simple even ignoring orientation!) for all $m \ge 1$, with $(i, j) \mapsto (i', j)$ bijective for $a_{\mathrm{in,next}} = (z^1_j \to u^1_{i'})$, balanced $\deg^- = \deg^+$, $\Delta = 6m$, exact component count $1 + 2|\{(i,j) : x_{i,j} = y_{i,j} = 1\}|$, $n = 12m$ / $(32r + 12)m$, $|\mathcal{M}| = 32rm$, $16(2r+1)m^2$ arcs, and exact bounds $s > \frac{m}{12} - 1$ (KKP) and $s > \frac{m}{32r} - 1$ (LCP horizon $r$).

---

## 3. Issues Requiring Fix Before `PASS`

1. **Blocking — Mathematically false characterization of weak PLS in `Scope and Non-Claims` (`TARGET.md:65` and `COUNTEREXAMPLE.md:138`):**
   - Both files state: *"It does **not** apply to the **weak** PLS model (where the prover may choose the Eulerian tour, **reducing to certifying connectedness and even degrees**)"*.
   - **Why this is false:** Under Göös–Suomela §2.3 (p. 7), a *weak* proof labeling scheme $(f, A)$ for a graph problem $\mathcal{P}$ requires that for every $G \in \mathcal{F}$ there exists *some* valid solution $X^* \in \mathcal{P}(G)$ with an accepting proof $f(X^*)$, **and that every invalid labeling $X \notin \mathcal{P}(G)$ is still rejected by $A$ for every proof $P$**. Consequently, a weak PLS for Eulerian tours does **not** reduce to certifying connectedness and even degrees (which only certifies the graph *property* "is $G$ Eulerian?" in `LCP(0)`, not soundness against disconnected edge-pairings $X \notin \mathcal{P}(G)$).
   - **Required fix:** Replace the parenthetical in `TARGET.md:65` and `COUNTEREXAMPLE.md:138` with the accurate §2.3 (p. 7) explanation: in the **weak** proof variant (§2.3, p. 7), the prover only needs a short proof for *some* prover-chosen Eulerian tour $X^*(G) \in \mathcal{P}(G)$ (while still rejecting invalid pairings $X \notin \mathcal{P}(G)$), whereas our fooling set fixes a single graph $G_m^{(r)}$ and forces the prover to accept $2^{m^2}$ adversarially chosen tours $X^{(r)}(x, \bar{x})$ (**strong** verification of §2.3, p. 7).
2. **Minor (recommended alongside Fix 1) — Explicit §2.3 citation & KKP $G_{m,t}$ splicing clause:**
   - Cite **Section 2.3 (p. 7)** alongside §§2.1–2.2 and §3.1 (`TARGET.md:27–31, 64`; `COUNTEREXAMPLE.md:3, 19, 137`) to cleanly distinguish the **strong vs. weak** axis (§2.3, p. 7: adversary-chosen vs. prover-chosen solution $X$) from the **LCP vs. KKP 1-round** model axis (§§2.1–2.2 vs. §3.1, p. 8).
   - At `COUNTEREXAMPLE.md:121`, add one clause clarifying that for KKP on $G_{m, t}$, we require $P_x|_{L \cup R} = P_{x'}|_{L \cup R}$ (only $8m$ vertices) while keeping $P = P_x$ on $V(C_t) \setminus \{w^0_0\}$ (since $R$ has no edges to $V(C_t) \setminus \{w^0_0\}$), so $t$ does not enter the counting exponent.
3. **Non-blocking `verify.py` nits (optional):** `is_even` (`L109–113`) only handles nonnegative inputs (harmless because `L481` enforces `|diff| == 1` before calling `is_even`); `ast_self_audit` (`L42–75`) omits an explicit `banned_calls` check (independent AST check confirms zero banned calls).

---

## 4. Computational Verification

- **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/goos-suomela-toc2016.v012a019-eulerian-tour-pls/verify.py` exited `0`, verbatim stdout matching `TARGET.md:50–57`:
  ```text
  AST_SELF_AUDIT=PASS nodes=8809 imports=['ast', 'sys'] bad=[]
  UNDIR_OK struct=m1..4 m1:3/1 m2:81/175 m1c3:3/1 m2c4:81/175
  DIR_OK struct=m1..3 m1:3/1 m2:81/175
  LAYERED_UNDIR_OK struct=m3r1,m2r2,m2r1c4 m1r1:3/1 m2r1:81/175 m1r2:3/1
  LAYERED_DIR_OK struct=m3r1,m2r2 m1r1:3/1 m2r1:81/175
  BOUND_CHECK_OK instances=19
  ALL_CHECKS_PASSED
  ```
- **Independent AST check:** `nodes=8809`, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not']`, `floats=[]`, zero banned calls.
- **Zero-shared-code clean-room script (`/tmp/audit5_gs_cleanroom.py`, deleted after run):** Verified composite $m \in \{4, 6\}$ across $r \in \{1, 2, 3\}$ for $G_m^{(r)}$ (`6` configs) and $r \in \{1, 2\}$ for $G_m^{\mathrm{dir},(r)}$ (`4` configs) with exact $\mathrm{dist}(L, R) = 2r + 1$; exhaustive `256`-pair checks on $(m = 2, r = 2)$ for both undirected and directed layered families; explicit per-vertex radius-$r$ ball neighborhood equality under hybrid proof splicing on $G_2^{(1)}$, $G_2^{(2)}$, odd-cycle $G_{2,3}^{(1)}$, $G_2^{\mathrm{dir},(1)}$, and $G_2^{\mathrm{dir},(2)}$; and `42` tight boundary counting inequalities. Verbatim clean-room stdout:
  ```text
  CLEANROOM_GS_PASS comp_undir=6 comp_dir=4 ex_m2r2_undir=256 ex_m2r2_dir=256 splice_nodes=[56, 96, 58, 88, 152] bnd_ok=42
  ```

---

## Pass-2 Re-Audit (`PASS`)

- **Auditor:** `audit-5` (still blind to `notes/`).
- **Verdict:** **`PASS`** (both Pass-1 text items cleanly resolved; `verify.py` unchanged and re-verified).
- **Verified delta:**
  - `TARGET.md:64–65` (`66` lines, `6,626` B, SHA-256 `df0d01a5…234b`, `updated: "2026-12-26T21:14:23Z"`) & `COUNTEREXAMPLE.md:137–138` (`139` lines, `21,617` B, SHA-256 `71887386…3a3a`): accurately cite the **strong** formulation (§2.3, p. 7) alongside §§2.1–2.2 & §3.1, and accurately characterize the **weak** PLS model (§2.3, p. 7: must still reject every invalid edge-pairing $X \notin \mathcal{P}(G)$ for every proof $P$; fooling-set lower bound does not apply because a weak prover chooses one valid tour $X^*(G)$ per graph rather than accepting $2^{m^2}$ adversarially chosen tours).
  - `COUNTEREXAMPLE.md:121`: adds the exact KKP splicing clause for $G_{m,t}$ (matching $P_x, P_{x'}$ on $L \cup R$ [$8m$ vertices] while keeping $P_x$ on $V(C_t) \setminus \{w^0_0\}$).
  - `verify.py` (`890` lines, `30,348` B, SHA-256 `3b65eba94c0252548d070464f3ff179e85cc49f43ab58f5adfc0857e0eb6ff2f`): byte-identical to Pass 1; re-run `.venv/bin/python -B -W error -u targets/goos-suomela-toc2016.v012a019-eulerian-tour-pls/verify.py` exited `0` with verbatim stdout matching `TARGET.md:50–57`:
    ```text
    AST_SELF_AUDIT=PASS nodes=8809 imports=['ast', 'sys'] bad=[]
    UNDIR_OK struct=m1..4 m1:3/1 m2:81/175 m1c3:3/1 m2c4:81/175
    DIR_OK struct=m1..3 m1:3/1 m2:81/175
    LAYERED_UNDIR_OK struct=m3r1,m2r2,m2r1c4 m1r1:3/1 m2r1:81/175 m1r2:3/1
    LAYERED_DIR_OK struct=m3r1,m2r2 m1r1:3/1 m2r1:81/175
    BOUND_CHECK_OK instances=19
    ALL_CHECKS_PASSED
    ```
- **Hygiene:** `tools/gen_index.parse_target_md` clean (`updated='2026-12-26T21:14:23Z'`, `contested=False`); balanced `$$`/`$` raw & stripped (`TARGET.md` `4/162`, `COUNTEREXAMPLE.md` `24/960`); `0` body leaks; `0` `__pycache__`/`.pyc`.

