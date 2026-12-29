# Independent Blind Pro Audit Report (Round 6): `afil-brics0519-acp-handshaking-no-finite-base`

- **Auditor:** `audit-1` (blind Pro R6 re-audit; `notes/` strictly **not** read prior to verdict; supersedes R1 FAIL `#1796`)
- **Target:** Luca Aceto, Wan Fokkink, Anna Ingólfsdóttir, and Bas Luttik, *Finite Equational Bases in Process Algebra: Results and Open Questions*, BRICS Report Series RS-05-19 (June 2005; *Processes, Terms and Cycles*, LNCS 3838, pp. 338–367, 2005, `doi:10.1007/11601548_18`; **21.5 yr**), Section 5 (report pp. 25–26 / PDF pp. 27–28).
- **Verdict:** **`FAIL` (Round 6)** — **5 local blocking proof defects (`B1–B5`)**, each backed by an exact machine-checked counterexample in $\mathbb{T}(\Sigma)/{\sim}$, plus **3 minor non-blocking nits (`N1–N3`)**.
- **Architectural Assessment (Major Progress!):** The redesigned R6 proof architecture (**Lemma 0–1** short-deadlock & $\mathrm{GF}$ preservation, **Lemma 2** universal UPD & cancellation in $\mathcal{F}(A, \gamma)$ + Corollaries 2a–2b, **Lemma 3** multi-prime $c$-only staircase $S_n$ and height-$\le D$ barrier, **Lemma 4** `Drop` recovery, and **Preservation Lemma** Cases 1–4) is **fundamentally sound** and completely eliminates all prior R1 structural failures (`B1` $a = b$, `B2(a)` `v ⌊ (a | v)`, `B2(b)` pure-variable `C7` monsters, `B3(a)` `(v1 | v2)·v2`, `B3(b)`, `B4`, `B5`, and R1 Nits 1–4)! Every one of the 5 defects below is a **localized false intermediate claim or inequality** inside a proof step that admits a clean 2–5 line surgical repair without changing the architecture.

---

## 1. Audited File Digests (SHA-256, Round 6)

| File | SHA-256 |
|---|---|
| `targets/afil-brics0519-acp-handshaking-no-finite-base/TARGET.md` | `2706466e400a54f6697de0bcdf655b138ce0f51af480da185f12a655cadd9dab` |
| `targets/afil-brics0519-acp-handshaking-no-finite-base/PROOF.md` | `c594f83beefd79e3dc8afd373929635384a814745062d307575a3d6b2811f7d3` |
| `targets/afil-brics0519-acp-handshaking-no-finite-base/verify.py` | `1c8649c6dff6065ada44cfe0683fabdef87073af666ccd31ee15ee8d3bdb53a9` |
| Primary source `BRICS-RS-05-19.pdf` (verified in R1) | `34a59978dc7068bff50bebe113b0e269bc4a39e5ca8d54f64044ab2820a45de5` |

---

## 2. Blocking Local Proof Defects (`B1–B5`)

### `B1` (`PROOF.md:76`, Lemma 2 Prime Cancellation Proof): False multiplicity bound on $\mathcal{D}_x(X) \parallel \pi$

- **False claim (`PROOF.md:76`):** *"Every $Z \in \mathcal{D}_x(X) \parallel \pi$ has $v_\pi(Z) \ge v_\pi(X) + 1$ (since $v_\pi(\pi) = 1$)."*
- **Counterexample (verified exact):** Take $X = \pi = c \cdot \delta$ ($v_\pi(X) = 1$). Then $\mathcal{D}_c(X) = \{\delta\}$, so $\mathcal{D}_c(X) \parallel \pi = \{\pi\}$, whose element $Z = \pi$ has $v_\pi(Z) = 1 < 2 = v_\pi(X) + 1$. More generally, whenever $v_\pi(X) \ge 1$, stepping inside one of the $\pi$-factors of $X$ decreases $v_\pi(X)$ by $1$, yielding $v_\pi(Z) = v_\pi(X)$ rather than $v_\pi(X) + 1$.
- **Surgical fix:** Write $X = \pi^k \parallel R$ with $k = v_\pi(X) \ge 0$ and $v_\pi(R) = 0$. By Fact 1 on $X$,
  $$\mathcal{D}_x(X) \parallel \pi \;=\; \bigl(\mathcal{D}_x(\pi) \parallel \pi^k \parallel R\bigr) \;\cup\; \bigl(\pi^{k + 1} \parallel \mathcal{D}_x(R)\bigr) \;=\; \bigl(X \parallel \mathcal{D}_x(\pi)\bigr) \;\cup\; \bigl(\pi^{k + 1} \parallel \mathcal{D}_x(R)\bigr).$$
  Every element of $\pi^{k + 1} \parallel \mathcal{D}_x(R)$ has $v_\pi \ge k + 1$, whereas every element of $X \parallel \mathcal{D}_x(\pi)$ has $v_\pi = k$. Hence $\min_{Z \in \mathcal{D}_x(X \parallel \pi)} v_\pi(Z) = k$ and the exact subset achieving this minimum is still $X \parallel \mathcal{D}_x(\pi)$.

### `B2` (`PROOF.md:128–130, 143`, Lemma 3(2) "Furthermore..." Clause): False $v_{c \cdot \delta}$ bound when $W_0$ contains $R_j$

- **False claim (`PROOF.md:128–130`):** Lemma 3(2) lets $W_0$ have leaves that are *"already-entered copies of $Q_j$ or $R_j$ ($0 \le j \le n$)"* and asserts that for any $1$-step transition $W_0 \parallel \delta \xrightarrow{c} V$: *"If the $c$-step does not take the deadlock branch $Q_j \xrightarrow{c} c^{B_j - 1} \cdot \delta$ (or $R_j \xrightarrow{c} c^{B_j - 1} \cdot \delta$) of any $Q_j$ or $R_j$, then $v_{c \cdot \delta}(V) < B_0 - 1$."*
- **Counterexample (verified exact):** Take $W_0 = R_0 = c^{B_0} \cdot \delta + c^{B_0 + 1}$ (1 leaf, already-entered $R_0$; Part 1 holds since $v_{c \cdot \delta}(R_0 \parallel \delta) = 0 < B_0 - 1$). Taking the **non-deadlock (long)** branch $R_0 \xrightarrow{c} c^{B_0}$ reaches $V = c^{B_0} \parallel \delta \sim (c \cdot \delta)^{B_0}$, which has $v_{c \cdot \delta}(V) = B_0 > B_0 - 1$ (and $W_0 = R_n$ taking its non-deadlock branch $R_n \xrightarrow{c} c^{B_n + 1}$ lands inside $[B_n - 1, B_n + B_0 - 2)$!).
- **Surgical fix:** Keep the first sentence of Lemma 3(2) for $W$ allowing both $Q_j$ and $R_j$, and restrict the `"Furthermore..."` clause to $W_0$ containing **no already-entered $R_j$** (only constants, $\delta$, $\tau_0(v)$, and already-entered $Q_j$'s). Then any non-deadlock $c$-step from $W_0 \parallel \delta$ turns at most one $Q_j$ into $R_j$ (satisfying the first sentence, hence $v_{c \cdot \delta}(V) < B_0 - 1$). In Lemma 3(3), both $S_0$ and Step 1's remainder after factoring out $(c \cdot \delta)^{B_k - 1}$ have zero copies of $R_j$, so Lemma 3(3) still goes through verbatim. *(Also clarify in `PROOF.md:142` that when dropping sequential continuations above the hole, any sync between a dropped continuation and a concurrent sibling $S_a$ becomes a single interleaving step of $S_a$ of the same length.)*

### `B3` (`PROOF.md:220`, Lemma 4(1) Part (i)): False $\mathrm{max\_a}(s^* \parallel \delta) \le N$ bound when $a = b$

- **False claim (`PROOF.md:220`):** After draining only Category-1 transitions to reach $s^* \parallel \delta$ (zero enabled Category-1 transitions), `PROOF.md:220` asserts: *"every initial $a$-transition of $s^* \parallel \delta$ must come from an unentered $b \cdot \Pi_2$ (when $a = b$), after which $\Pi_2$ has zero $a$-transitions. As at most $N$ copies of $v_2$ occur in $s^*$, $\mathrm{max\_a}(s^* \parallel \delta) \le N$."*
- **Counterexample (verified exact under $a = b$, $\gamma(a, a) = c$):** Take $s^* = \rho(v_2) \mathbin{\lfloor} \rho(v_1)$ with $\theta(v_2) = \delta$ (which is literally $\tau_0(x_3) = \delta$!). Here $s^* \parallel \delta$ has **zero** enabled Category-1 transitions, yet firing $\rho(v_2) \xrightarrow{a} \Pi_2$ converts $\mathbin{\lfloor}$ into $\parallel$ and **wakes** $\rho(v_1)$, giving $\mathrm{max\_a}(s^* \parallel \delta) = K_1 + 3 + \mathrm{max\_a}(T_{v_1}) \gg N$.
- **Surgical fix:** Note first that $H \ge 2$ (since $\theta(v_1) \xrightarrow{c} T_{v_1} \implies d(\theta(v_1)) \ge 1 \implies H = 1 + \max_w d(\theta(w)) \ge 2$). Greedily execute **both** (a) Category-1 transitions (strictly inside $\theta$-parts, $T_{v_1}$, and constants — not inside entered $\Pi_2$'s) **and** (b) initial $b \to \Pi_2$ transitions of unentered $\rho(v_2)$'s (never entering $a \cdot \Pi_1$). This takes at most $t \le N H + N$ steps (at most $N H$ of type (a) and at most $N$ of type (b)) to reach $s^{**} \parallel \delta$ with zero enabled type-(a) or type-(b) transitions, hence no $\mathrm{GF}$-occurrence of $\rho(v_1)$, $\rho(v_2)$, or any $a$-emitting $\theta$-part/constant; since entered $\Pi_2$'s are $c$-only and $a \notin \mathrm{ran}(\gamma)$ by **(G2)**, $\mathrm{max\_a}(s^{**} \parallel \delta) = 0$. Therefore $\mathrm{lock\_a}(s \parallel \delta) \le N H + N < 2 N H$ (strict since $H \ge 2$).

### `B4` (`PROOF.md:230`, Lemma 4(1) Part (ii), $s_1 \cdot s_2$ case): False terminating trace length $|v| \le k_1 H$

- **False claim (`PROOF.md:230`):** *"yielding $(\widetilde{U}_1 \cdot s_2) \parallel \delta \sim \Pi_2^{(j)} \parallel \widetilde{Z}$ where $\widetilde{U}_1$ still terminates and has zero entered $\Pi_1, \Pi_2$, hence has a terminating trace $\widetilde{U}_1 \xrightarrow{v} \sqrt{}$ of length $|v| \le k_1 H$."*
- **Counterexample (verified exact):** Take $\theta(v_1) = c$ ($T_{v_1} = \sqrt{}$, $H = 2$) and $s_1 = \widetilde{U}_1 = \rho(v_1) \mid b$ ($k_1 = 2$ leaves). Since $c \mid b = \delta$, $\widetilde{U}_1$ has zero entered $\Pi_1, \Pi_2$ and terminates **only** via $\rho(v_1) \mid b \xrightarrow{c} \Pi_1 \xrightarrow{a^{K_1 + 1}} \sqrt{}$, whose shortest terminating trace has length $K_1 + 2 \gg k_1 H = 4$.
- **Surgical fix:** Bound the **number of $c$-steps** $\#_c(v)$ rather than total length $|v|$: prove by induction on leaf count $k \ge 1$ that every terminating term $u$ built from $k$ leaves (constants, $\theta$-parts, $T_{v_1}$, $\rho(v_1)$, $\rho(v_2)$) has a terminating trace $u \xrightarrow{v} \sqrt{}$ with $\#_c(v) \le k H - 1$ (base $k = 1$: since $H \ge 2$, every constant/$\theta$-part/$T_{v_1}$ has $|v| \le H - 1$, $\rho(v_2)$ can only terminate via $\theta(v_2)$, and if $\rho(v_1)$ terminates via $a \cdot \Pi_1$ then $T_{v_1}$ terminates so $\theta(v_1) \xrightarrow{c} T_{v_1}$ also terminates in $\le H - 1$ steps; $+, \cdot, \parallel, \mathbin{\lfloor}$ immediate; for $u_1 \mid u_2$, step 1 contributes at most $1$ $c$-step and immediately draining any entered $\Pi_1$ in $u_1', u_2'$ via $K_1 + 1$ pure interleaving $a$-steps to $T_{v_1}$ uses $0$ $c$-steps and leaves terminating terms of $\le k_1, k_2$ leaves, giving $\#_c(v) \le 1 + (k_1 H - 1) + (k_2 H - 1) = k H - 1$). Because $\Pi_2^{(j)}$ is $c$-only and $c$ cannot synchronize by **(G1)**, executing $v$ advances $\Pi_2^{(j)}$ by only $0 \le r \le \#_c(v) < k_1 H$ steps to $\Pi_2^{(j + r)}$ ($j + r \le \frac{1}{2} K_2 - k_2 H < K_2$), giving the exact same contradiction on $s_2$.

### `B5` (`PROOF.md:191, 254, 293`): Two false quantitative inequalities

- **`B5(a)` (`PROOF.md:254`, Lemma 4(3) two-$\Pi_1$ sync case):** Claims $\mathrm{lock\_a}(S) \ge 2 K_1 + 2$ for $S = C[\Pi_1 \parallel \Pi_1] \parallel \delta$ when $\gamma(a, a)$ is defined. **False (verified exact):** synchronizing the two copies of $\Pi_1$ via $\gamma(a, a)$ for $K_1$ steps and then syncing $a \cdot T_{v_1}$ (or stepping $c^2$ into $\Pi_{\mathrm{kill}}^2$) achieves $\mathrm{lock\_a}(\Pi_1 \parallel \Pi_1 \parallel \delta) \le K_1 + 2$ (specifically $= K_1 + 1$ when $\mathrm{max\_a}(T_{v_1}) = 0$).
  - **Fix:** Use $\mathrm{lock\_a}(S) \ge K_1 + 1$ (from a single copy of $\Pi_1$), which still gives at least $\frac{K_1}{4 N H} = 25 N H K_2$ non-contaminated prime factors with $\mathrm{lock\_a} \ge 1$ and (after draining Category-1 and pigeonhole over $\le 2$ derivatives $D_1, D_2$) multiplicity $k \ge 10 N H K_2 \gg J = 10 N H$.
- **`B5(b)` (`PROOF.md:191, 293`, Case 4 Step 7):** Claims $d(S_n) \le H$, where $H = 1 + \max_{w \in \mathrm{vars}(l) \cup \mathrm{vars}(r)} d(\theta(w))$. **False (verified exact):** when $l_1$ supplies outer wrappers of $S_n$ (e.g., $l_1 = ((v_1 \cdot y_{n - 1}) \mathbin{\lfloor} z_{n - 1}) \cdot y_n$ with $\sigma(v_1) = P_{n - 2}$), $d(S_n) = d(S_{n-2}) + d(Q_{n-2}) + d(Q_{n-1}) + 4 > H + B_{n - 1} \gg H$ (concrete finite check: $d(S_3) = 29 > H = 21$).
  - **Fix:** Replace $d(S_n) \le H$ with $d(S_n) \le d(U \parallel \delta) \le |l_1| H < N H < L_1 + 2 = d(\Pi_{\mathrm{kill}})$ in both `PROOF.md:191` and `PROOF.md:293`.

---

## 3. Non-Blocking Nits (`N1–N3`)

- **`N1` (`PROOF.md:210, 254, 279`):** $\mathcal{S}_{\mathrm{un}}$ is defined at line 210 with *"at most one occurrence of $T_{v_1}$"*, while Lemma 4(3) (`PROOF.md:254`, $S'[T_{v_1}, T_{v_1}] \in \mathcal{S}_{\mathrm{un}}$) and Case 4 Step 3 (`PROOF.md:279`, draining $2$ copies of $a \cdot \Pi_1$) use up to **two** occurrences of $T_{v_1}$. Changing line 210 to *"at most two occurrences of $T_{v_1}$"* (or *"copies of $T_{v_1}$"*) preserves every bound since $d(T_{v_1}) < H$ and total leaf count remains $\le N$.
- **`N2` (`PROOF.md:294, 299, 307`):** In Case 4 Steps 6 & 8, Category-1 steps during $a^{k_1'}$ / $a^{K_1 + 1}$ can advance $\rho(R')$ to a general $s' \in \mathcal{S}_{\mathrm{un}}$, so writing $\Pi_{\mathrm{kill}} \parallel (s' \parallel \delta)$ ($s' \in \mathcal{S}_{\mathrm{un}}$) is cleaner than $\Pi_{\mathrm{kill}} \parallel (\rho(R') \parallel \delta)$. In Step 7 (`PROOF.md:299`), if at most $K_1$ of the $K_1 + 1$ $a$-steps entered $\Pi_1$, $Z_L$ retains $a^r \cdot (a \cdot T_{v_1} + c \cdot \Pi_{\mathrm{kill}})$ with $0 \le r < 2 N H$, reaching $\Pi_{\mathrm{kill}}$ after $a^r \cdot c$ (yielding the same $c^{L_1 + 2}_{\max}$ contradiction on $Z_L$).
- **`N3` (`PROOF.md:159`):** In Lemma 3(3) Step 2, explicitly note that $Z_0 \nmid (\tau_0(w_{\mathrm{part}}) \parallel \delta)$ follows from Lemma 3(2)'s disjoint $v_{c \cdot \delta}$ interval $[B_0 - 1, 2B_0 - 2)$ (since $w_{\mathrm{part}}$ has zero entered $Q_0$'s, while $Q_1, \dots, Q_{n-1}$ land in higher disjoint intervals).

---

## 4. Sound Components Verified in Full (Preserve Intact)

All remaining components of the R6 proof were independently audited line-by-line and verified sound:
- Primary source fidelity (`BRICS-RS-05-19.pdf`, Section 5, report pp. 25–26 / PDF pp. 27–28, and `## Non-Claims` — R1 Nits 1–2 resolved).
- **Lemma 0** and **Lemma 1** (5-line unconditional $\mathrm{GF}(l) = \mathrm{GF}(r)$).
- **Lemma 2** Fact 1, lexicographical-maximum cancellation step, UPD induction, **Corollary 2a**, and **Corollary 2b**.
- **Lemma 3(1)** (primality of $R_k \parallel \delta$, $Z_k$, $S_k \parallel \delta$, non-termination of $S_n$, all kill transitions and exact $\Delta_m(p_k) = \mathbf{1}_{m < k}$ jumps) and **Lemma 3(3)** (height-$\le D$ barrier, modulo `B2` restriction of Lemma 3(2)).
- **Lemma 4(2)** (exact $\mathcal{U}_1$ uniqueness, $f(S') = K_1$ contradiction for $\pi_1^{**} = \delta$, three-bullet contradiction for $\pi_1^{**} \neq \delta$) and **Lemma 4(3)** Transition Property & main induction (modulo `B5(a)` and `N1`).
- **Preservation Lemma** Cases 1, 2w, 2u, 3, and **Case 4 Steps 1–8** (modulo `B5(b)` and `N2`).

---

## 5. Computational Verification Receipts

### 5.1 Repository Verifier (`verify.py`)
- **Command:** `.venv/bin/python -B -W error -u targets/afil-brics0519-acp-handshaking-no-finite-base/verify.py`
- **Exit code:** `0` (empty stderr); external AST audit confirmed only `ast`/`functools`/`pathlib`/`typing`, `FLOATS: []`, `DIVOPS: []`.
- **Verbatim stdout (matches `TARGET.md` byte-for-byte):**
  ```text
  ALL_CHECKS_PASSED AST_NODES=9837 EN_CHECKS=64 AX_CHECKS=192 L0_L1=18 UPD_CANCEL=1968 COR2A=99 COR2B=2502 STAIRCASE=80 DROP_RECOV=100 CASE4_AUDIT_REGR=22
  ```
*(Recommendation for R7: add explicit regression checks in `verify.py` exercising the repaired `B1–B5` edge cases, including `s* = rho(v2) L rho(v1)` under `g_ac`, `rho(v1) | b` with `Tv1 = SQRT`, and `Pi_1 || Pi_1 || delta` under `g_ac`.)*

### 5.2 Independent Mechanical Verification of `B1–B5` Counterexamples (`audit-1`)
Exact bisimulation/engine verification in $\mathbb{T}(\Sigma)/{\sim}$ confirmed all 5 local defects:
```text
B1_CONFIRMED: X=pi=c.delta, v_pi(Z)=1 < v_pi(X)+1=2
B2_CONFIRMED: W0=R_0 non-deadlock step gives v_{c.delta}(V)=5 > B0-1=4
B3_CONFIRMED: s*=rho(v2) L rho(v1) (a=b) has 0 Cat-1 steps, max_a=9 >> N=2 (actual lock_a=2)
B4_CONFIRMED: rho(v1)|b shortest terminating len=12==K1+2 >> k1*H=4, #_c=1 <= k1*H
B5a_CONFIRMED: lock_a(Pi_1 || Pi_1 || delta) = 7 == K1+1 < 2*K1+2=14
B5b_CONFIRMED: d(S_3)=29 > H=21 (while d(S_3) <= |l1|*H=84)
ALL_5_R6_AUDIT_COUNTEREXAMPLES_VERIFIED
```


---

# Independent Blind Pro Delta Re-Audit (Round 7): `afil-brics0519-acp-handshaking-no-finite-base`

- **Auditor:** `audit-1` (Gemini Pro Next / `auto`, strictly blind: `notes/` and `audit-2`'s history **not** read)
- **Date (UTC):** 2026-12-29
- **Verdict:** **`PASS` (Round 7)**
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/afil-brics0519-acp-handshaking-no-finite-base/verify.py` (`EXIT=0`)

---

## 1. Audited File Digests (SHA-256, Round 7)

| File | SHA-256 |
|---|---|
| `targets/afil-brics0519-acp-handshaking-no-finite-base/TARGET.md` | `5ee40853f2ab43c399370ca20fe6041b5b4bc1688ce2ab0c944e48f2d11c5ef5` |
| `targets/afil-brics0519-acp-handshaking-no-finite-base/PROOF.md` | `d7f8943306e80c60b32258524d4aa87e86427bbc3682a24a4c2059f4cbd3ff8d` |
| `targets/afil-brics0519-acp-handshaking-no-finite-base/verify.py` | `8cb48841626f3e1d5b97acc4943b352ebd13c060b6b71363aab7dbf6788dd1af` |
| Primary source `BRICS-RS-05-19.pdf` (verified in R1) | `34a59978dc7068bff50bebe113b0e269bc4a39e5ca8d54f64044ab2820a45de5` |

---

## 2. Verification of R6 `B1–B5` & `N1–N3` Repairs

Every blocking defect and minor nit from Round 6 was audited directly against the R7 `PROOF.md` and `verify.py` and verified completely closed with zero new gaps:

1. **`B1` (Lemma 2 Prime Cancellation) — CLOSED:** Writes $X \sim \pi^k \parallel R$ ($k = v_\pi(X) \ge 0$, $v_\pi(R) = 0$) and decomposes $\mathcal{D}_x(X \parallel \pi) = (X \parallel \mathcal{D}_x(\pi)) \cup (\pi^{k + 1} \parallel \mathcal{D}_x(R))$ cleanly across $k = 0$, $R = \delta$, and $k \ge 1$, preserving exact minimum $k$ and argmin $X \parallel \mathcal{D}_x(\pi)$.
2. **`B2` & `N3` (Lemma 3(2) & Lemma 3(3)) — CLOSED:** The `"Furthermore..."` clause of Lemma 3(2) is restricted to $R_j$-free $W_0$ (preventing the $W_0 = R_0$ long-branch counterexample), while Lemma 3(2)'s proof explicitly handles sync-with-concurrent-sibling replacement on dropped sequential continuations; Lemma 3(3) explicitly verifies $S_0$ and Step 1's remainder $W_{\mathrm{rem}}$ have zero copies of $R_j$ (since synchronization labels $d_1, d_2 \notin \mathrm{ran}(\gamma)$ cannot enter $c$-only $Q_j$) and cites the disjoint $[B_0 - 1, 2B_0 - 2)$ interval for $Z_0 \nmid (X_a^{\mathrm{rem}} \parallel \delta)$.
3. **`B3` (Lemma 4(1) Part (i)) — CLOSED:** Greedily drains **both** type-(a) Category-1 interleaving steps and type-(b) initial $b \to \Pi_2$ transitions of unentered $\rho(v_2)$'s in $t \le N H$ steps to $s^{**} \parallel \delta$ with $\mathrm{max\_a}(s^{**} \parallel \delta) = 0$, giving $\mathrm{lock\_a}(s \parallel \delta) \le N H < 2 N H < 4 N H$ uniformly for $a = b$ (including $v_1 = v_2$ and $s^* = \rho(v_2) \mathbin{\lfloor} \rho(v_1)$).
4. **`B4` (Lemma 4(1) Part (ii)) — CLOSED:** Replaced total trace length with the **Short $c$-count terminating-trace sublemma** over the transition-closed leaf universe $\mathcal{L}_{\mathrm{all}}$ ($\#_c(v) \le k H - 1$). Verified airtight for all leaf types (including $\Pi_1^{(m)}$ via $a^{m+1}$ into $T_{v_1}$ with $0$ extra $c$-steps) and all five binary operators ($+, \cdot, \parallel, \mathbin{\lfloor}, \mid$); executing $v$ advances $\Pi_2^{(j)}$ by $0 \le r \le k_1 H - 1$ deterministic $c$-steps to $j + r \le \frac{1}{2} K_2 - k_2 H - 1 < K_2$.
5. **`B5(a)` & Unified Lemma 4(2) ($m_0 \in \{1, 2\}$) — CLOSED:**
   - Verified $\mathrm{lock\_a}(S) \ge K_1 + 1$ for both $m_0 \in \{1, 2\}$ even when $\gamma(a, a)$ is defined, and verified the **Multiplicity-$N$ bound on $\Pi_2$** ($v_{\Pi_2}(Q) \le N$ for all states reached from $S$ or $\mathcal{S}_{\mathrm{un}}$ in $< \frac{1}{2} K_1$ steps, since pure interleaving $c$-steps cannot enter $a \cdot \Pi_1$ or $b \cdot \Pi_2$ by **(G2)** and active $\Pi_1$'s sit behind $a^s$, $s \ge 1$).
   - Verified the pigeonhole extraction of $S' = \pi_1^k \parallel R_{\mathrm{rem}}$ ($k \ge 12 N H$) over $\le m_0$ initial $a$-derivatives with $v_{\Pi_2} = 0$.
   - Verified the **new $\pi_1^{**} = \delta$ proof**: pigeonhole over $J_0 = 2 N H + 1$ blocks $D_0 \xrightarrow{w} \cdots \xrightarrow{w} D_{J_0}$ isolates a pure-$\Pi_1$ block $D_{i^*} \xrightarrow{w} D_{i^* + 1}$ with $\sum s_r' \le \sum s_r - q_0 < \sum s_r$ (accounting for both pure $a$-steps and $\gamma(a, a)$ syncs and ensuring zero Category-1/fresh-$\Pi_1$/$\Pi_2$ steps). Verified the bisimulation-invariant weight function $g(P)$ ($\mathrm{wt}(u) = \#_a(u) + 2\#_{\mathrm{ran}(\gamma)}(u)$ over $\{a\} \cup \mathrm{ran}(\gamma)$ with $v_{\Pi_2}(Q_t) = 0$ at every intermediate state and $\Pi_{\mathrm{kill}}^m \mid Q_\ell$): both the upper bound $g(D_{i^*}) \le g(D_{i^* + 1}) \le \sum s_r' + 2 m$ and the potential-$\Phi$ lower bound $g(D_{i^*}) \ge \sum s_r + 2 m$ (including newly entered copies starting at $K_1 \ge s_r$, binary syncs reducing $\Phi$ by $\le 2$, non-syncing $c$-steps reducing $\Phi$ by $2$, and the $\Pi_{\mathrm{kill}} \nmid \mathcal{S}_{\mathrm{un}}$ check forcing $\ge m$ copies to take $c \cdot \Pi_{\mathrm{kill}}$) are completely airtight.
   - Verified the **$\pi_1^{**} \neq \delta$ proof** across all three bullets (including $d(Z') \le N(K_1 + L_1 + 4) < 2 N K_1 < 5 N H K_1$ in Bullet 2 and $(N H + 1)(4 N H) + 2 N H < 8 N^2 H^2 < K_1 + 1$ in Bullet 3).
   - Verified that unifying Lemma 4(2) for $m_0 \in \{1, 2\}$ cleanly closes the $\rho(v_1) \mid b$, $\rho(v_1) \mid \rho(v_1)$, and Lemma 4(3) Category-2 cases in a single argument, giving $\mathrm{lock\_a}(F) < 60 N^2 H^2$ ($m_0 = 1$) and $< 108 N^2 H^2 < K_1 + 1$ ($m_0 \in \{1, 2\}$).
6. **`B5(b)`, `N1`, `N2` — CLOSED:** $\mathcal{S}_{\mathrm{un}}$ now permits arbitrary $T_{v_1}$-derivatives (total $\le N$ leaves); Case 4 Steps 6 & 8 use $s' \in \mathcal{S}_{\mathrm{un}}$; Step 7 handles $k_{\mathrm{orig}} \le K_1$ via $a^r \cdot c$ and uses $d(S_n) \le d(U \parallel \delta) < |l_1| H < N H < L_1 + 2 = d(\Pi_{\mathrm{kill}})$.

*(One negligible non-blocking wording note: in Case 4 Step 4, the parenthetical citing **(G2)** for $a \cdot \Pi_1$ not passing through synchronization inside $r_1$ holds because $\gamma(d_1, b) = c$ forces $d_1 \notin \mathrm{ran}(\gamma)$ by **(G2)** [equivalently **(G1)**], whence $d_1 = a$.)*

---

## 3. Computational Verification Receipts (Round 7)

### 3.1 Repository Verifier (`verify.py`)
- **Command:** `.venv/bin/python -B -W error -u targets/afil-brics0519-acp-handshaking-no-finite-base/verify.py`
- **Exit code:** `0` (empty stderr); external AST audit confirmed `IMPORTS: ['ast', 'functools.lru_cache', 'pathlib.Path', 'typing.Dict']`, `FLOATS: []`, `DIVS: []`.
- **Verbatim stdout (matches `TARGET.md` byte-for-byte):**
  ```text
  ALL_CHECKS_PASSED AST_NODES=12702 EN_CHECKS=64 AX_CHECKS=192 L0_L1=18 UPD_CANCEL=1968 COR2A=99 COR2B=2502 STAIRCASE=80 DROP_RECOV=100 CASE4_AUDIT_REGR=22 R6_REGR=57
  ```

### 3.2 Independent Clean-Room R7 Verification (`audit-1`)
- Verified all symbolic parameter inequalities across all $(N, H) \in [2, 20]^2$ (`INEQUALITIES_ALL_OK`).
- Implemented exact Dijkstra computation of the new R7 weight function $g(P)$ directly from `PROOF.md` and confirmed $g(D) = \sum s_r + 2 m$ exactly across `g_abc`, `g_ac`, and `g_abcc` for $m \in \{1, 2\}$ active copies of $\Pi_1$ alongside unentered $\rho(v_1)$, $\rho(v_2)$, and sequential wrappers (`G_WEIGHT_EXACT_ALL_OK`).
- Verified the Short $c$-count terminating-trace sublemma ($\#_c(v) \le k H - 1$) on compound $\mid, \mathbin{\lfloor}, \cdot$ terms under both $a \neq b$ and $a = b$ (`SHORT_CCOUNT_ALL_OK`, `R7_CLEANROOM_ALL_OK`).

---

## 4. Final Verdict

**PASS** (`written proof, internally audited`). Ready for disjoint Gate 3 novelty check (excluding Gate 2 watcher `watch-1`).
