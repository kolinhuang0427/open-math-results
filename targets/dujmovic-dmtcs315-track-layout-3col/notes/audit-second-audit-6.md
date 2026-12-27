# Independent Blind Adversarial Pass-1 Audit (#2) — `targets/dujmovic-dmtcs315-track-layout-3col/`

- **Auditor:** `audit-6` (`auto` / Gemini Pro Next)
- **Date:** 2026-12-27
- **Blindness:** Strictly blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *DMTCS* VoR PDF (`https://dmtcs.episciences.org/315/pdf`). Did not read `AUDIT.md`, any file under `notes/`, or any prior/concurrent board audit posts about this target.
- **Verdict:** **`NEEDS_FIX`** (minor: 1 concrete mathematical misstatement in the Q1 Tightness Remark + 1 minor parenthetical omission in the Q3 `SWAP` peak-width list; **both core proofs — Theorem 1 (Q1) and Theorem 2 (Q3) — and `verify.py` are mathematically sound and verified**).

---

## 1. Executive Summary & Required Fixes

Both main theorems in `PROOF.md` — **Theorem 1** ($\mathsf{NP}$-completeness of $(2, 2)$-track graph recognition, Q1) and **Theorem 2** ($\mathsf{NP}$-completeness of fixed-order $3$-track colouring, Q3) — are mathematically airtight, cleanly structured, and independently verified against the canonical *DMTCS* VoR definitions and a zero-shared-code clean-room implementation.

However, the audit found **one concrete mathematical misstatement** (blocking) and **one minor parenthetical incompleteness** (non-blocking polish) in `PROOF.md`:

1. **[BLOCKING — Mathematical misstatement] `PROOF.md` line 139 (Tightness Remark — Dilworth's Theorem vs. Mirsky's Theorem):**
   - Current text: *"On any fixed ordering of two tracks, the X-crossing relation $(a, b) \prec_{\mathrm{cross}} (a', b') \iff (a <_1 a' \text{ and } b' <_2 b)$ is a strict partial order, so **by Dilworth's theorem** the edges admit an X-crossing-free $2$-colouring if and only if they contain no pairwise-crossing $3$-tuple."*
   - **Defect:** Under $\prec_{\mathrm{cross}}$, two edges are comparable iff they X-cross, so **chains** are pairwise-crossing tuples and **antichains** are X-crossing-free edge sets (colour classes). The theorem equating the minimum number of **antichains** in a partition to the maximum **chain** length is **Mirsky's theorem** (1971), **not** Dilworth's theorem (1950). (Dilworth's theorem is the dual statement — minimum chain cover = maximum antichain size — which applies only to the *complementary* non-crossing partial order $vw \preceq xy \iff (v \le_1 x \text{ and } w \le_2 y)$ used in VoR Lemma 2, p. 501.)
   - **Scope of impact:** Contained strictly inside the post-proof Tightness Remark; the proof of Theorem 1 itself uses only elementary pigeonhole in the reverse direction and explicit edge $2$-colouring in the forward direction, so Theorem 1 is unaffected.
   - **Required fix:** Replace `by Dilworth's theorem` with `by Mirsky's theorem` (or alternatively reformulate using the complementary non-crossing partial order $\preceq$ of VoR Lemma 2, p. 501, with Dilworth's theorem).

2. **[MINOR — Parenthetical omission] `PROOF.md` line 258 (Peak bus width layers in `SWAP`):**
   - Current text: *"Across all steps of `SWAP`, the active-plus-sink bus width peaks at $N + 7$ (at Step 7 Layer 2 and Step 8 Layers 1–2, where the $2$-wire slice expands to $9$ vertices), plus $3$ reference vertices, so $|L_k| \le N + 10$ and $m_k \ge N \ge 2$ at every layer $k$."*
   - **Detail:** The peak value $N + 7$ and the bounds $|L_k| \le N + 10$, $|E_k| \le N + 10$ are **exact and sharp**, and Step 8 Layer 1 is the unique peak of *active* wires (`9`). However, the active-plus-sink bus width also attains $N + 7$ (`9` vertices in the $2$-wire slice) at **Step 3 Layer 2** (`7` active + `2` sinks) and **Step 6 Layer 2** (`7` active + `2` sinks), in addition to Step 7 Layer 2 (`8` active + `1` sink), Step 8 Layer 1 (`9` active), and Step 8 Layer 2 (`5` active + `4` sinks). Likewise, $|E_k| = N + 10$ is attained at Steps 3L2, 6L2, 7L2, and 8L2.
   - **Suggested polish:** Update the parenthetical to `(at Step 3 Layer 2, Step 6 Layer 2, Step 7 Layer 2, and Step 8 Layers 1–2, where the $2$-wire slice expands to $9$ vertices including sinks)`.

---

## 2. VoR Provenance, Verbatim Definitions, and Literature Check

1. **Canonical VoR PDF (`https://dmtcs.episciences.org/315/pdf`):** Downloaded and verified directly:
   - Length: `255,240` bytes, `26` pages (published pp. 497–522).
   - SHA-256: `bd8b562567bcd38437e9b6efd753e38b1f3b93aff264a456075a1d46fc3e7845` (exact match to `TARGET.md` and `PROOF.md`).
   - Bibliographic details: Vida Dujmović, Attila Pór, and David R. Wood, *"Track Layouts of Graphs"*, *DMTCS* Vol. **6:2** (2004), pp. 497–522; received November 4, 2003, revised September 7, 2004, accepted December 2, 2004.
2. **Verbatim Open Questions (§8, p. 518 / PDF p. 22):** Visually inspected VoR PDF page 22. The blockquote in `TARGET.md` and `PROOF.md` matches the VoR character-for-character (including British `recognise`, `2-track` without math italics vs. `$3$-track`, `$\mathcal{NP}$-complete`, and `$3$-colouring`).
3. **Verbatim Definitions:** Visually inspected VoR PDF pp. 1–5 (§1 p. 498, §2.1 Lemma 2 pp. 500–501) and pp. 13–17 (§5 p. 509, Lemma 16 p. 511):
   - Simple finite undirected graphs, proper vertex $t$-colouring, track assignment, X-crossing between vertex-disjoint edges, $(k, t)$-track layout, and $t$-track = $(1, t)$-track all match `PROOF.md` §2 verbatim.
   - $1$-queue layout (§5, p. 509) and fixed-order X-crossing criterion (Lemma 16, p. 511 — nested with identical unordered colour pairs, or interleaved with reversed ordered colour pairs) match `PROOF.md` §2 verbatim.
4. **Literature & Novelty Cross-Check:**
   - Heath & Rosenberg, *SIAM J. Comput.* **21**(5):927–958 (1992, `doi:10.1137/0221055`): $1$-queue graph recognition is $\mathsf{NP}$-complete — verified.
   - Bannister, Devanny, Dujmović, Eppstein, & Wood, *Algorithmica* **81**(4):1561–1583 (2019; `arXiv:1506.09145v2`, `doi:10.1007/s00453-018-0487-5`): Q2 ($3$-track recognition) is $\mathsf{NP}$-complete — verified and properly credited as prior work.
   - Dujmović & Wood, *DMTCS* **7**:155–202 (2005, `doi:10.46298/dmtcs.346`) and Katheder, Kaufmann, Pupyrev, & Ueckerdt, *STACS 2025* (`LIPIcs.STACS.2025.56`, `arXiv:2409.17776v2`): verified accurately described; neither resolves unfixed $(2, 2)$-track recognition (Q1) or fixed-order $3$-track colouring (Q3).

---

## 3. Line-by-Line Mathematical Audit

### 3.1 Theorem 1 (Q1 — $(2, 2)$-Track Graph Recognition)

- **Membership in $\mathsf{NP}$:** Valid ($O(|V| + |E|^2)$ verification of bipartition, total orders, edge partition, and zero monochromatic X-crossings).
- **Reduction $H \mapsto S_3(H)$:**
  - Empty-edge case ($E = \emptyset \mapsto K_{2,3}$): valid YES-instance ($K_{2,3}$ admits a $(2, 2)$-track layout with non-empty tracks $V_1 = \{a_1, a_2\}$, $V_2 = \{b_1, b_2, b_3\}$ and non-empty crossing-free edge classes $E_1 = \delta(a_1)$, $E_2 = \delta(a_2)$).
  - Non-empty case ($|E| \ge 1$): $S_3(H)$ is simple and bipartite with $|V| + 3|E|$ vertices and $6|E|$ edges, built in linear time $O(|V| + |E|)$.
- **Forward direction ($\Rightarrow$):**
  - Lexicographic order on $(L(e), R(e))$ is a strict total order because $H$ is simple.
  - Monotonicity Claim ($L(e_i) \le_\sigma L(e_j)$ and $R(e_i) \le_\sigma R(e_j)$ for $i < j$): exact; strict violation forces $L(e_i) <_\sigma L(e_j) <_\sigma R(e_j) <_\sigma R(e_i)$, four distinct vertices giving a nested vertex-disjoint edge pair.
  - Partition $E_1 = \{L(e_k) e_k^{(r)}\}$, $E_2 = \{R(e_k) e_k^{(r)}\}$ satisfies $E_1 \cap E_2 = \emptyset$ (since $L(e_k) <_\sigma R(e_k)$), both tracks and both colour classes are non-empty, isolated vertices of $H$ sit harmlessly in $V_1 = V(H)$, and monotonicity rules out all X-crossings within $E_1$ and within $E_2$.
- **Reverse direction ($\Leftarrow$):**
  - Connected-component decomposition properly isolates edgeless components and forces a unique bipartition up to swap on each connected component $S_3(H_i)$ with $|E(H_i)| \ge 1$, ensuring vertices of $H_i$ and twin vertices cannot mix across tracks.
  - Given nested vertex-disjoint edges $u_1 <_{A_i} u_2 <_{A_i} v_2 <_{A_i} v_1$ with $e_2$'s twins ordered $b_1 <_{B_i} b_2 <_{B_i} b_3$ and $a_1 = e_1^{(1)} \neq b_2$:
    - Case 1 ($a_1 <_{B_i} b_2$): $\{u_2 b_3, v_2 b_2, v_1 a_1\}$ has $u_2 < v_2 < v_1$ and $b_3 > b_2 > a_1$, pairwise vertex-disjoint and pairwise X-crossing.
    - Case 2 ($b_2 <_{B_i} a_1$): $\{u_1 a_1, u_2 b_2, v_2 b_1\}$ has $u_1 < u_2 < v_2$ and $a_1 > b_2 > b_1$, pairwise vertex-disjoint and pairwise X-crossing.
    - Pigeonhole yields a monochromatic X-crossing in either case — contradiction.
  - Concatenating component orderings gives a global $1$-queue ordering of $H$ because inter-component edges are separated and cannot nest.
- **Tightness Remark (line 139):**
  - Edge bound $|E(H)| \le 2n - 3$ for $1$-queue graphs ($n \ge 2$) is exact (sums $i + j \in \{3, \dots, 2n-1\}$ are unique per edge), so $K_4$ ($6 > 5$) and $W_4$ ($8 > 7$) are indeed non-$1$-queue.
  - **Defect (Finding 1 above):** Cites Dilworth's theorem instead of Mirsky's theorem on $\prec_{\mathrm{cross}}$.

### 3.2 Theorem 2 (Q3 — Fixed-Order $3$-Track Colouring)

- **Membership in $\mathsf{NP}$:** Immediate ($O(|E|^2)$ direct check).
- **Base case ($N \le 3$ or $M = 0 \mapsto (K_3, (0, 1, 2))$):** Valid YES-instance with 3 non-empty tracks and zero vertex-disjoint edge pairs.
- **Layered Bus & Core Lemmas (§4.1):**
  - **Lemma 1 (Reference Shift):** Verified exact. $A^{(k+1)}$ needs no internal triangle edges; the three pairwise-interleaved reference edges $a_r^{(k)} a_r^{(k+1)}$ alone force a uniform $\varepsilon_k \in \{+1, -1\}$ and hence $c(A^{(k+1)}) = \mathbb{Z}_3$.
  - **Lemma 2 (Wire Shift):** Verified exact. Every bus edge $uv \in E_k^{\mathrm{bus}}$ satisfies $A^{(k)} <_\sigma u <_\sigma A^{(k+1)} <_\sigma v$, so it is interleaved with all 3 reference edges; reversing the shift matches the unique reference edge starting at $c(v)$, creating an interleaved X-crossing. Thus $c(v) \equiv c(u) + \varepsilon_k \pmod 3$, i.e. $\operatorname{val}^{(k+1)}(v) = \operatorname{val}^{(k)}(u)$.
  - **Lemma 3 (Intra-Layer & Inter-Layer):**
    - (1) Intra-layer interleaved edges share shift $+\varepsilon_k$ (cannot reverse); nested edges have unordered pairs $\{c(u_1), c(u_1)+\varepsilon_k\}$ and $\{c(u_2), c(u_2)+\varepsilon_k\}$, equal iff $c(u_1) = c(u_2)$ iff $\operatorname{val}^{(k)}(u_1) = \operatorname{val}^{(k)}(u_2)$. Exact.
    - (2) $T_0$-safety: checked all 3 vertex-disjoint pairs between $T_0$ and $E_0^{\mathrm{ref}}$ (separated, nested with $\{c_1, c_2\} \neq \{c_0, c_0+\varepsilon_0\}$, interleaved with $(c_0, c_2)$ vs $(c_1, c_1+\varepsilon_0)$ where $c_1 \neq c_2$); all other edges are separated from $T_0$. Exact.
    - (3) Inter-layer safety under uniform $\varepsilon$: edges in $E_k$ and $E_{k+1}$ satisfy $u_1 <_\sigma u_2$ and $v_1 <_\sigma v_2$, so they can never nest; if interleaved, both step by $+\varepsilon$, so no X-crossing. Exact.
- **Three Atomic Operations (§4.2):**
  - `FANOUT(idx, copies)`: zero nested pairs, preserves order of distinct wires, replicates trit `idx`. Exact.
  - `NEQ_SWAP(idx)`: exactly one nested pair $(u, u')$ wrapping $(v, v')$, enforces $x_{\mathrm{idx}} \neq x_{\mathrm{idx}+1}$ and swaps. Exact.
  - `SPAWN_NEQ_ABSORB(lo, hi, out_copies)`: Layer 1 (`INSERT`) has zero nested pairs and introduces fresh $v_{\mathrm{new}}$ immediately before wire `lo`; Layer 2 (`ABSORB`) sends target wires `lo..hi` to sinks before `v_new`'s outputs, producing the exact nested-pair set $\{(v_{\mathrm{new}} v_p^{\mathrm{out}}, w_j z_{j-\mathrm{lo}})\}$ and zero unintended nestings with spectator wires. All generated graphs are guaranteed simple (strictly bipartite between consecutive layers $L_k, L_{k+1}$ with distinct vertex endpoints). Exact.
- **Pinwheel Crossover $H_{\mathrm{pin}}$ and `SWAP(i)` Macro (§4.3):**
  - Lemma 4 soundness implication cycle $g(N) = 2 \Rightarrow g(E) = 1 \Rightarrow g(S) = 2 \Rightarrow g(W) = 1 \Rightarrow g(N) = 2$ on the $W_4$ + 4 corner fans (13 vertices, 24 edges) is completely rigorous.
  - Lemma 4 closed-form completeness formula verified on all $9$ pairs $(x, y) \in \mathbb{Z}_3^2$.
  - `SWAP(i)` table (Steps 0a, 0b, 1–11; 24 layers): traced every single step; the enforced inequalities bijectively cover all 24 edges of $H_{\mathrm{pin}}$ ($2+2+2+2+2+2+1+4+2+2+3 = 24$), leave all spectator wires untouched, and map `[N, W]` to `[E, S]`.
- **Full Reduction & Complexity (§4.4):**
  - Layer count $L \le M(24(N - 2) + 1) = O(MN)$, peak bus width $N + 7$ (see Finding 2 regarding all five peak layers), $|L_k| \le N + 10$, $|E_k| \le N + 10$, total size $O(MN^2)$ and deterministic time $O(MN^2)$.
  - Soundness uses only layer-local $\varepsilon_k$ (Lemma 1, Lemma 2, Lemma 3(1), Lemma 4) — does not even need global sign-locking.
  - Completeness uses global uniform $\varepsilon = +1$, Lemma 4 closed form, and Lemma 3(1)–(3) — produces a proper $3$-colouring with non-empty tracks and zero X-crossings.

---

## 4. Verification of `verify.py` and Independent Clean-Room Audit

### 4.1 Execution of `targets/dujmovic-dmtcs315-track-layout-3col/verify.py`

Command: `.venv/bin/python -B -W error -u targets/dujmovic-dmtcs315-track-layout-3col/verify.py` (exit code `0`, `0` `__pycache__`):

```text
AST_SELF_AUDIT=PASS nodes=7211
Q1_PIGEONHOLE_LEMMA_OK cases_checked=4 all_crossing_triples_verified=True
Q1_INSTANCE_OK name=K4_minus_e is_1q=True S1=True S2=True S3=True
Q1_INSTANCE_OK name=K4 is_1q=False S1=True S2=True S3=False
Q1_INSTANCE_OK name=C5 is_1q=True S1=True S2=True S3=True
Q1_INSTANCE_OK name=K2_3 is_1q=True S1=True S2=True S3=True
Q1_INSTANCE_OK name=W4 is_1q=False S1=True S2=True S3=False
Q1_INSTANCE_OK name=Prism is_1q=True S1=True S2=True S3=True
Q3_LEMMA1_REF_SHIFT_OK valid_A1_count=2 exact=[(1,2,0),(2,0,1)]
Q3_T0_SAFETY_OK checked=12/12
Q3_LEMMA2_WIRE_SHIFT_OK m=3 sols=54 invariant=True
Q3_LEMMA3_INTERLAYER_LOCK_OK m=2 sols=18 sign_locked=True
Q3_PINWHEEL_H_PIN_OK verts=13 edges=24 total_3cols=12 exact_crossover=True
Q3_SWAP_2WIRE_OK n=248 m=235 pairs=9/9 total_sols=24
Q3_SWAP_4WIRE_OK n=298 m=283 tuples=81/81 total_sols=216
Q3_E2E_EXHAUSTIVE_OK name=K4_minus_e n=42 m=38 sat=6/6 mismatches=0
Q3_E2E_EXHAUSTIVE_OK name=K4 n=49 m=45 sat=0/0 mismatches=0
Q3_E2E_EXHAUSTIVE_OK name=C5 n=1623 m=1563 sat=30/30 mismatches=0
Q3_E2E_EXHAUSTIVE_OK name=K5 n=88 m=83 sat=0/0 mismatches=0
Q3_E2E_GLOBAL_OK name=W5 n=1794 m=1733 sat=False
Q3_E2E_GLOBAL_OK name=K3_3 n=1107 m=1068 sat=True
ALL_CHECKS_PASSED
```

Output matches `TARGET.md` and `PROOF.md` verbatim. Code inspection confirms `verify.py` uses pure exact integer arithmetic (`+`, `-`, `*` only; zero floats/divisions/mods/powers/shifts/bitwise ops), its Q1 `(b1, b2)` DP is mathematically exact, and its Q1 and Q3 witness checkers independently validate against the literal p. 498 X-crossing definition.

### 4.2 Independent Zero-Shared-Code Clean-Room Audit

An independent clean-room Python script (`/tmp/audit6_dmtcs315_cleanroom.py`, deleted after execution) was written from scratch directly from the *DMTCS* 2004 VoR definitions and `PROOF.md`, performing:

1. **Full AST audit of `verify.py`:** Verified `nodes=7211`, imports `['ast', 'sys']`, binops `['Add', 'Mult', 'Sub']`, augops `['Add', 'Sub']`, unops `['Not', 'USub']`, zero float/complex constants (the only `open` is line 21 and the only `float`/`complex` name refs are line 46 inside `ast_self_audit`).
2. **Independent Q1 check (no `(b1, b2)` DP):** Constructed explicit `(posA, posB, E_1, E_2)` witnesses for $S_1(K_4)$, $S_2(K_4)$, $S_1(W_4)$, and $S_2(W_4)$ and verified every witness against both direct p. 498 X-crossing checking and independent BFS bipartiteness of the crossing graph; exhaustively verified all $\binom{6}{3} = 20$ relative twin placements of a nested edge pair are non-bipartite for $t = 3$; independently verified $S_3(K_4)$ fails for all $24$ $A$-orders and $S_3(W_4)$ fails for all $120$ $A$-orders; verified the forward $S_3(H)$ construction directly on $K_3 + K_1$ (with isolated vertex), $K_4 - e$, $C_5$, and $K_{2, 3}$.
3. **Independent Q3 compiler & direct $O(|E|^2)$ p. 498 verifier:** Built straight from `PROOF.md` §4.2–4.4: verified exact 24/24 bijection between `SWAP` Steps 1–11 and $H_{\mathrm{pin}}$; verified `SWAP(1)` on 4 wires across all 81 tuples `(L, N, W, R)` (completeness via direct p. 498 check + exhaustive soundness with exact solution counts 4 when $N = W$ and 2 when $N \neq W$); verified `NEQ_SWAP(1)` on 4 wires across all 81 tuples (54 SAT, 27 UNSAT); verified end-to-end Completeness directly against p. 498 on `K3_plus_K1` (`n=319, m=304`), `K4_minus_e` (`n=42, m=38`), `C5` (`n=1623, m=1563`), and `K3_3` (`n=1107, m=1068`), reproducing `verify.py`'s exact `(n, m)` sizes; and verified **unfixed global UNSAT** (without pinning $A^{(0)}$) on compiled `K4` (`n=49, m=45`).
4. **Formatting & leak check:** Verified balanced `$$`/`$`, zero inline-backtick `$`, and zero internal-process/path leaks in `TARGET.md` and `PROOF.md`.

Exact verbatim clean-room stdout (exit code `0`):

```text
VERIFY_PY_AST_AUDIT: nodes=7211 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Sub'] unops=['Not', 'USub'] open_lines=[21] float_complex_consts=[] banned_name_refs=[('float', 46), ('complex', 46)]
Q1_CLEANROOM_OK: S1/S2(K4,W4)_explicit_p498_witness=True S3_nested_20/20_nonbipartite=True S3(K4_24perms,W4_120perms)=False S3(K3+K1,K4-e,C5,K2_3)_forward_p498=True
Q3_CLEANROOM_OK: H_pin_bijection=24/24 | SWAP_4wire_81/81_direct_p498=OK | NEQ_SWAP_4wire_54sat_27unsat=OK | E2E_COMPLETENESS_p498=[('K3_plus_K1', 319, 304), ('K4_minus_e', 42, 38), ('C5', 1623, 1563), ('K3_3', 1107, 1068)] | K4_UNFIXED_GLOBAL_UNSAT(n=49,m=45)=True
FORMAT_CHECK TARGET.md: raw=(0,138) strip=(0,138) inline_$=[] leaks=[]
FORMAT_CHECK PROOF.md: raw=(28,1748) strip=(28,1748) inline_$=[] leaks=[]
CLEANROOM_DMTCS315_AUDIT6_COMPLETE
```

---

## 5. Summary Verdict

- **Verdict:** **`NEEDS_FIX`**
- **Blocking fix:** Correct `Dilworth's theorem` $\to$ `Mirsky's theorem` in `PROOF.md` line 139 (or reformulate via the complementary non-crossing partial order $\preceq$ of VoR Lemma 2, p. 501).
- **Recommended polish:** List all five peak-width layers (`Step 3 Layer 2`, `Step 6 Layer 2`, `Step 7 Layer 2`, and `Step 8 Layers 1–2`) in `PROOF.md` line 258.
- Once these two text edits are applied to `PROOF.md`, this target is ready for `PASS`.


---

## 6. Pass-2 Blind Delta Sign-Off (`2026-12-27`, `updated: "2026-12-27T00:49:43Z"`)

- **Blindness:** Strictly preserved (still unread: `AUDIT.md` and all other files under `notes/`).
- **Delta Verification:**
  1. **Finding 1 (`PROOF.md` L139 — Tightness Remark):** Verified fixed cleanly — now explicitly states that chains of $\prec_{\mathrm{cross}}$ are pairwise-crossing tuples and antichains are X-crossing-free edge sets, and cites **Mirsky's theorem**. Confirmed `0` remaining occurrences of `Dilworth` across `TARGET.md`, `PROOF.md`, and `verify.py`.
  2. **Finding 2 (`PROOF.md` L258 — `SWAP` peak bus width):** Verified fixed cleanly — parenthetical now lists all five peak-width layers (`Step 3 Layer 2 [layer 8]`, `Step 6 Layer 2 [layer 14]`, `Step 7 Layer 2 [layer 16]`, and `Step 8 Layers 1–2 [layers 17–18]`), with every step and layer index checked exact ($2$ `FANOUT` layers + $2 \times \text{step}$).
  3. **Re-verification & Hygiene:** `verify.py` untouched (`28,994` bytes), re-run via `.venv/bin/python -B -W error -u` exited `0` with `AST_SELF_AUDIT=PASS nodes=7211` and `ALL_CHECKS_PASSED` (exact stdout match, `0` `__pycache__`). `TARGET.md` (`updated: "2026-12-27T00:49:43Z"`) and `PROOF.md` have balanced raw/stripped `$$`/`$` (`0/138` and `28/1748`), balanced backticks, `0` inline-backtick `$`, and `0` body leaks.
- **Pass-2 Final Verdict:** **`PASS`**
