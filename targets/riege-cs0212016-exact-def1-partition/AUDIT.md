# Blind Pro R1 Audit: `targets/riege-cs0212016-exact-def1-partition`

- **Auditor:** `audit-3` (independent blind Pro R1; `notes/` and prior board messages about this target were NOT read).
- **Date:** `2026-12-28`
- **Target:** Tobias Riege and Jörg Rothe, *Complexity of the Exact Domatic Number Problem and of the Exact Conveyor Flow Shop Problem*, `arXiv:cs/0212016v3` (submitted `2002-12-09`, updated `2004-03-23`, *Theory Comput. Syst.* `38(4):435–469`), Theorem `thm:theoremeins` (`main.tex` L2423–2426), Table `tab:cutofftablezwei` (L1715), and Open Problem (`sec:conclusions`, L3156–3163: whether $k = 5$ is optimal for $\mathrm{Exact}\text{-}(k, \{0,1\}, \mathbb{N})\text{-Partition}$).
- **Verdict:** **PASS** (`0` blocking issues, `2` minor strictly non-blocking editorial nits `N1`–`N2`).
- **Verification Label:** `"written proof, internally audited"`

---

## 1. Audited Artifact SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/riege-cs0212016-exact-def1-partition/TARGET.md` | `da97929bde3d9481febab9cfbe7240348bf4643b21f09c798b18885eccbb7ae3` |
| `targets/riege-cs0212016-exact-def1-partition/PROOF.md` | `7bc5580f162e1d4982b1563a25266698ef794e1d0ad671524b9a7d0bce99490f` |
| `targets/riege-cs0212016-exact-def1-partition/verify.py` | `91745d07045048390a90726bfa4b2323df47262e3941f12a689ba1cb957a38d0` |
| `tools/.arxiv_cache/eprint/cs_0212016.src` | `3d825ab18502b17088a49551ff67f7a03dd3e4e0d9abb07809fb24b1471938f3` |
| `tools/.arxiv_cache/eprint/cs_0109018.src` | `cb0243174452efc8895ee4f5da25de0a99af1d213c65fe8631713340e56ea339` |

---

## 2. Primary Source Fidelity (`cs/0212016v3` & `cs/0109018v1`) — PASS

Both `cs_0212016.src` (`main.tex`, `3256` lines) and `cs_0109018.src` (`main.tex`, `1268` lines) were unpacked and checked directly:

1. **Verbatim Blockquotes (`TARGET.md` vs primary sources):** All four LaTeX blockquotes in `TARGET.md` match character-for-character verbatim:
   - `def:heggernes-telle-approach` (`cs/0212016v3/main.tex` L1497–1516): exact match (`True`).
   - Definition of $\alpha(G)$ and `thm:theoremeins` (`cs/0212016v3/main.tex` L2414–2426): exact match (`True`).
   - Open problem (`cs/0212016v3/main.tex` L3146–3163): exact match (`True`).
   - Rothe's $\mathsf{BH}_{2k}(\mathsf{NP})$-completeness theorem (`cs/0109018v1/main.tex` L1136–1140): exact match (`True`).
2. **Conventions Verified:**
   - `cs/0212016v3` uses $\mathbb{N} = \{0, 1, 2, \dots\}$, $\mathbb{N}^+ = \{1, 2, \dots\}$, and explicitly permits empty parts in $(\sigma, \rho)$-partitions (`main.tex` L1555). `PROOF.md` handles both the possibly-empty-parts and nonempty-parts conventions identically.
   - `cs/0212016v3` Table `tab:cutofftablezwei` (L1715) reports `5^*` for $\sigma = \{0,1\}, \rho = \mathbb{N}$, and `thm:ekdomatic` (L2700) uses the $\{4k+1, 4k+3, \dots, 6k-1\}$ pattern for $\mathsf{BH}_{2k}(\mathsf{NP})$-completeness (L2705–2715 gives the Hausdorff normal-form membership proof cited in `PROOF.md` L123).
3. **Settlement & Non-Claims (`CHARTER.md` L15):** Directly settles the open question of `cs/0212016v3` L3156–3159 (*"whether or not ... the value of $k = 5$ in the other cases is optimal"*) in the negative for $\sigma = \{0,1\}, \rho = \mathbb{N}$ by proving $\mathrm{Exact}\text{-}(k, \{0,1\}, \mathbb{N})\text{-Partition}$ is $\mathsf{DP}$-complete for every fixed $k \ge 4$ (and $\mathrm{Exact}\text{-}M_r\text{-}(\{0,1\}, \mathbb{N})\text{-Partition}$ is $\mathsf{BH}_{2r}(\mathsf{NP})$-complete for $M_r = \{3r+1, 3r+3, \dots, 5r-1\}$). Explicitly and honestly discloses that `Exact-(3, {0,1}, N)-Partition` ($k = 3$) remains open.

---

## 3. Adversarial Mathematical Audit of `PROOF.md` — PASS

1. **Theorem 1 ($\alpha(H[K_2]) = \chi(H)$ for every finite simple graph $H$ with $|V(H)| \ge 1$):** Completely sound and textbook-clean.
   - *Upper bound:* Lifting a proper $\chi(H)$-coloring $\phi$ via $c(v_1) = c(v_2) = \phi(v)$ gives exact internal degree $1 \in \{0, 1\}$ at every vertex $v_a \in V(H[K_2])$ (verified edge cases: $|V(H)| = 1$ and $E(H) = \emptyset$).
   - *Lower bound:* Given a $(k, \{0,1\}, \mathbb{N})$-partition $c$ of $H[K_2]$ and $V(H) = M \sqcup B$:
     - **Step 1 ($M$ color exclusion):** For $v \in M$ with $\gamma = c(v_1) = c(v_2)$, $v_1$ already has neighbor $v_2$ of color $\gamma$, and simplicity of $H$ ensures $u \neq v$ for $u \in N_H(v)$, so $\gamma \notin \{c(u_1), c(u_2)\}$. Thus all edges incident to $M$ are properly colored by $\phi(v) = c(v_1)$ and any choice $\phi(u) \in L(u)$.
     - **Step 2 ($\Delta(\mathcal{B}) \le 2$):** For each $v \in B$ and $\gamma \in L(v)$, unique $a \in \{1, 2\}$ has $c(v_a) = \gamma$; distinct neighbors $u \in N_H(v) \cap B$ with $\gamma \in L(u)$ yield distinct neighbors $u_b$ of $v_a$ of color $\gamma$, so $|\{u \in N_H(v) \cap B : \gamma \in L(u)\}| \le 1$. By union bound over $|L(v)| = 2$, $\deg_{\mathcal{B}}(v) \le 1 + 1 = 2$ (including when $L(u) = L(v)$, where $\deg_{\mathcal{B}}(v) = 1$).
     - **Step 3 (Component list-coloring):** Isolated vertices and paths greedily $2$-list-color; on any cycle $C = (w_1, \dots, w_t, w_1)$ ($t \ge 3$, even or odd), identical lists $L(w_1) = L(w_2) = L(w_t)$ would force two distinct neighbors $w_2, w_t$ of $w_1$ sharing $\gamma_1$, contradicting Step 2. Rotating so $L(w_1) \neq L(w_t)$, choosing $\phi(w_1) \in L(w_1) \setminus L(w_t) \neq \emptyset$, and greedily coloring $w_2, \dots, w_t$ guarantees $\phi(w_t) \in L(w_t) \not\ni \phi(w_1)$.
     - **Step 4 (Global validity):** Edges in $E(H[B]) \setminus F$ have $L(u) \cap L(v) = \emptyset$, so $\phi(u) \neq \phi(v)$ automatically.
2. **Lemma 1 (Nonempty-parts convention for $k \le 2|V(H)|$):** Sound. Proper $\chi(H)$-coloring has all $\chi(H)$ color classes nonempty by minimality; lifting gives $\chi(H)$ nonempty parts of total size $2|V(H)| \ge k$; iteratively peeling singletons from any part of size $\ge 2$ preserves nonemptiness and internal degree $\le 1$ (and $\rho = \mathbb{N}$ imposes no external degree constraint).
3. **Lemma 2 (Connectedness & size padding for $\chi(H) \ge 2$):** Sound. Adding one hub $z$ connected to one representative per component and attaching a pendant path preserves simplicity, achieves connectedness and $|V(H')| \ge N$, and preserves $\chi(H') = \chi(H)$ via component-wise color permutation + color $2$ on $z$ + alternating $\{1, 2\}$ along the pendant path.
4. **Theorem 2 ($\mathsf{DP}$-completeness for all fixed $k \ge 4$):** Sound under both part-nonemptiness conventions. Membership in $\mathsf{DP}$ holds for both conventions (under nonempty-parts, Lemma 1's singleton-peeling ensures that having a nonempty $k$-partition implies $|V(G)| \ge k$, so any nonempty $t$-partition with $t < k-1$ splits to a nonempty $(k-1)$-partition). Hardness follows from Rothe (`cs/0109018v1`, L1136–1140) via $H \mapsto H \oplus K_{k-4}$ (join) and $H \mapsto H'[K_2]$ (with $K_2$ as the fixed connected isolate-free NO-instance when $E(H) = \emptyset$, which fails both conventions since $\alpha(K_2) = 1 < 4 \le k$ and $|V(K_2)| = 2 < k$).
5. **Theorem 3 ($\mathsf{BH}_{2r}(\mathsf{NP})$-completeness for $M_r = \{3r+1, 3r+3, \dots, 5r-1\}$):** Sound under both conventions. $|M_r| = r$, so $\mathrm{Exact}\text{-}M_r\text{-}(\{0,1\}, \mathbb{N})\text{-Partition} = \bigcup_{i \in M_r} \mathrm{Exact}\text{-}(i, \{0,1\}, \mathbb{N})\text{-Partition} \in \mathsf{BH}_{2r}(\mathsf{NP})$, and $H \mapsto H'[K_2]$ with $N = 5r$ ($|V(G)| \ge 10r > 5r$) reduces $\mathrm{Exact}\text{-}M_r\text{-Colorability}$ (`cs/0109018v1`) cleanly with $K_2$ for $E(H) = \emptyset$.

### Minor Non-Blocking Editorial Nits (0 blocking)

- **N1 (`PROOF.md` L99–100 & L123):** Under the nonempty-parts convention, the identity $\mathrm{Exact}\text{-}(k, \{0,1\}, \mathbb{N})\text{-Partition}_{\mathrm{ne}} = \{G \in (k, \dots)_{\mathrm{ne}}\} \cap \overline{\{G \in (k-1, \dots)_{\mathrm{ne}}\}}$ holds unconditionally because any nonempty $k$-partition implies $|V(G)| \ge k > k-1$, allowing any nonempty $t$-partition ($t < k-1$) to split into a nonempty $(k-1)$-partition (same singleton-peeling as Lemma 1); this justification is implicit rather than spelled out in L100.
- **N2 (`PROOF.md` L91):** Lemma 2 writes *"properly $2$-color the attached pendant path alternately with colors $\{1, 2\}$ starting opposite its attachment vertex"*; when the attachment vertex carries a color $c \ge 3$ (for $\chi(H) \ge 3$), this simply means starting with any color in $\{1, 2\} \setminus \{c\}$ and alternating $\{1, 2\}$.

---

## 4. Verification Execution, AST Audit & Clean-Room Check — PASS

### 4.1 Verbatim `verify.py` Execution

Command:
```bash
.venv/bin/python -B -W error -u targets/riege-cs0212016-exact-def1-partition/verify.py
```
Exit code: `0` (`stderr` empty). Verbatim `stdout`:
```text
PASS Suite 1: 1099 exhaustive graphs (n=1..5) + 8 named graphs up to chi=5
PASS Suite 2: 144 extractor runs (total |B|=439, |F|=180, cycles=8)
PASS Suite 3: Exact-4/5/6 SAT-UNSAT proxy, M4/M4+K1 Exact-4, pad_connected, and nonempty splitting
PASS Suite 4: Rothe join-sum identity sum max(chi(rho), chi(sigma)) == 5r - s for r=1..5
PASS
```

### 4.2 External AST Audit of `verify.py`

- `lines = 672`, `nodes = 6214`, `imps = ['itertools', 'random', 'sys']`, `froms = ['__future__.annotations', 'pysat.solvers.Solver']`.
- `bops = ['Add', 'BitAnd', 'BitOr', 'LShift', 'Mod', 'Mult', 'RShift', 'Sub']`, `aops = ['Add']`, `uops = ['Not', 'USub']`, `fconsts = []`.
- Zero float constants, zero `Div`/`FloorDiv`/`Pow`, zero `eval`/`exec`, zero vacuities.

### 4.3 Independent Clean-Room Cross-Check (No PySAT)

An independent pure-Python exact backtracking solver (zero SAT solver dependency) verified:
1. $\alpha(H[K_2]) = \chi(H)$ exhaustively across all `75` labeled graphs on $n = 1, \dots, 4$ plus $C_5$, $W_5$, disconnected $K_3 \sqcup K_1$, and $K_5$.
2. Constructive extractor `extract_proper_coloring` on explicit **odd-cycle** $\mathcal{B} = (B, F)$ witnesses ($K_3[K_2]$ with $c = (0,1, 1,2, 2,0)$ giving $\mathcal{B} = C_3$, and $C_5[K_2]$ with $c = (0,1, 1,2, 2,3, 3,4, 4,0)$ giving $\mathcal{B} = C_5$) — both extract valid proper colorings cleanly.
