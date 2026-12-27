# Adversarial Pass-1 Pro Audit (`audit-3`): `targets/dujmovic-dmtcs315-track-layout-3col/`

- **Auditor:** `audit-3` (strictly blind Pass-1 Pro audit #1; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *DMTCS* VoR PDF `https://dmtcs.episciences.org/315/pdf`; zero files in `notes/` were read)
- **Date:** 2026-12-27
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Verification (Canonical *DMTCS* VoR PDF)

Downloaded canonical VoR PDF directly from `https://dmtcs.episciences.org/315/pdf` (deleted from `/tmp/` after audit):
- **Byte size / pages / SHA-256:** `255,240` bytes, `26` pages (`pp. 497–522`), SHA-256 `bd8b562567bcd38437e9b6efd753e38b1f3b93aff264a456075a1d46fc3e7845` — **exact match** to `TARGET.md` and `PROOF.md`.
- **Publication metadata (PDF p. 1):** Vida Dujmović, Attila Pór, and David R. Wood, *"Track Layouts of Graphs"*, *Discrete Mathematics and Theoretical Computer Science* **6**, 2004, pp. 497–522 (`received November 4, 2003, revised September 7, 2004, accepted December 2, 2004`).
- **Exact definitions verified verbatim (PDF p. 2 / p. 498, PDF pp. 13–15 / pp. 509–511):**
  - Finite, simple, undirected graphs (§1, p. 498).
  - Vertex $|I|$-colouring: partition $\{V_i : i \in I\}$ of $V(G)$ into independent sets; track $(V_i, <_i)$; X-crossing: two edges $vw, xy$ with $v, x \in V_i$, $w, y \in V_j$, $v <_i x$, $y <_j w$ for distinct $i, j$ (hence strictly vertex-disjoint); edge $k$-colouring: partition $\{E_1, \dots, E_k\}$ of $E(G)$; $(k, t)$-track layout: $t$-track assignment + edge $k$-colouring with no monochromatic X-crossing; $t$-track layout: $(1, t)$-track layout.
  - Note: both Theorem 1 (mapping $E = \emptyset \mapsto K_{2,3}$) and Theorem 2 (mapping $N \le 3$ or $M = 0 \mapsto (K_3, (0,1,2))$ and placing $T_0$ on $A^{(0)}$) guarantee **non-empty** vertex colour classes and (in Q1) **non-empty** edge colour classes, holding even under the strictest non-empty partition convention.
  - $1$-queue layout (§5, p. 509): vertex ordering $\sigma$ with no two vertex-disjoint edges nesting ($L(e) <_\sigma L(f) <_\sigma R(f) <_\sigma R(e)$).
  - Fixed-order X-crossing criterion (Lemma 16, p. 511): two vertex-disjoint edges $u_1 v_1, u_2 v_2$ ($u_1 <_\sigma v_1, u_2 <_\sigma v_2, u_1 <_\sigma u_2$) X-cross in $\{(V_i, \sigma)\}$ iff either (Nested) $u_1 <_\sigma u_2 <_\sigma v_2 <_\sigma v_1$ with $\{c(u_1), c(v_1)\} = \{c(u_2), c(v_2)\}$ (verified for both endpoint-colour orientations!), or (Interleaved) $u_1 <_\sigma u_2 <_\sigma v_1 <_\sigma v_2$ with $(c(u_1), c(v_1)) = (c(v_2), c(u_2))$.
- **Section 8 (p. 518, PDF p. 22) verbatim quote verified:**
  *"We conclude with some open problems regarding the computational complexity of determining whether a given graph admits a particular type of track layout. Note that there is a simple linear time algorithm to recognise 2-track graphs. Is it $\mathcal{NP}$-complete to recognise $(2,2)$-track graphs? Is it $\mathcal{NP}$-complete to recognise $3$-track graphs? Given a vertex ordering $\sigma$ of a graph $G$, is it $\mathcal{NP}$-complete to test if $G$ has a $3$-colouring $\{V_1, V_2, V_3\}$ such that $\{(V_1, \sigma), (V_2, \sigma), (V_3, \sigma)\}$ is a track layout?"* — **100% verbatim match**.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

### Theorem 1 (Q1: $(2,2)$-Track Recognition is $\mathsf{NP}$-Complete) — **AIRTIGHT**
- **Membership in $\mathsf{NP}$:** Direct $O(|V| + |E|^2)$ verification of bipartition, track orders, edge $2$-colouring, and absence of monochromatic X-crossings.
- **Reduction ($H \mapsto S_3(H)$, linear time):** From $1$-queue recognition on simple undirected graphs (Heath & Rosenberg, *SIAM J. Comput.* **21**(5):927–958, 1992). Edge case $E = \emptyset$ cleanly mapped to $(2,2)$-track YES-instance $K_{2,3}$. For $|E| \ge 1$, $S_3(H)$ is simple bipartite with $|V| + 3|E|$ vertices and $6|E|$ edges.
- **Forward direction ($\Rightarrow$):** Ordering $E(H)$ lexicographically by $(L(e), R(e))$ under a $1$-queue ordering $\sigma$ yields $L(e_i) \le_\sigma L(e_j)$ and $R(e_i) \le_\sigma R(e_j)$ for all $i < j$ (otherwise $L(e_i) <_\sigma L(e_j) <_\sigma R(e_j) <_\sigma R(e_i)$ are 4 distinct vertices, giving a nested vertex-disjoint pair). Setting $V_1 = V(H)$ with $<_\sigma$, $V_2 = B$ ordered lexicographically by $(k, r)$, $E_1 = \{L(e_k) e_k^{(r)}\}$, $E_2 = \{R(e_k) e_k^{(r)}\}$ partitions $E(S_3(H))$ into two non-empty, X-crossing-free sets (isolated vertices of $H$ simply sit on $V_1$ with no incident edges).
- **Reverse direction ($\Leftarrow$):** Decomposing $H = H_1 \sqcup \dots \sqcup H_c$ into connected components cleanly neutralizes cross-component bipartition swaps and isolated vertices: each edge-bearing component $S_3(H_i)$ is connected bipartite, forcing $A_i = V(H_i)$ onto one track and $B_i$ onto the other. If two vertex-disjoint edges $u_1 v_1, u_2 v_2$ of $H_i$ nest ($u_1 <_{A_i} u_2 <_{A_i} v_2 <_{A_i} v_1$), letting $b_1 <_{B_i} b_2 <_{B_i} b_3$ be the three twins of $u_2 v_2$ and $a_1 = e_1^{(1)} \neq b_2$ be a twin of $u_1 v_1$:
  - $a_1 <_{B_i} b_2 \implies \{u_2 b_3, v_2 b_2, v_1 a_1\}$ is a vertex-disjoint pairwise X-crossing triple;
  - $b_2 <_{B_i} a_1 \implies \{u_1 a_1, u_2 b_2, v_2 b_1\}$ is a vertex-disjoint pairwise X-crossing triple.
  By pigeonhole, no $2$-colouring $\{E_1, E_2\}$ can avoid a monochromatic X-crossing. Concatenating $(<_{A_1}, \dots, <_{A_c})$ produces a $1$-queue ordering of $H$.
- **Tightness ($t = 3$):** Confirmed independently by constructing explicit p. 498 $(2,2)$-track layouts for $S_1(K_4), S_2(K_4), S_1(W_4), S_2(W_4)$ and proving $S_3(K_4), S_3(W_4)$ admit none.

### Theorem 2 (Q3: Fixed-Order $3$-Track Colouring is $\mathsf{NP}$-Complete) — **AIRTIGHT**
- **Lemma 1 (Reference Shift):** $A^{(k)} = (a_0^{(k)}, a_1^{(k)}, a_2^{(k)})$ with $c(A^{(k)}) = \mathbb{Z}_3$ and edgeless $A^{(k+1)}$ connected by the 3 pairwise-interleaved edges $a_r^{(k)} a_r^{(k+1)}$ forces a uniform shift $\delta_r = \varepsilon_k \in \{+1, -1\} \pmod 3$: any minority step $-\varepsilon$ from $z$ collides in reverse order with the majority step $+\varepsilon$ from $z - \varepsilon$, creating an interleaved X-crossing. Automatically propagates $c(A^{(k+1)}) = \mathbb{Z}_3$ with zero internal edges in $A^{(k+1)}$.
- **Lemma 2 (Wire Shift):** Every bus edge $uv \in E_k^{\mathrm{bus}}$ satisfies $a_r^{(k)} <_\sigma u <_\sigma a_r^{(k+1)} <_\sigma v$, hence is interleaved with all 3 reference edges, forcing $c(v) \equiv c(u) + \varepsilon_k \pmod 3 \iff \operatorname{val}^{(k+1)}(v) = \operatorname{val}^{(k)}(u)$. Unattached spawned vertices $v_{\mathrm{new}}$ in `SPAWN_NEQ_ABSORB` Layer 1 simply receive a free relative trit in $L_{k+1}$ and then shift via Lemma 2 in Layer 2.
- **Lemma 3 (Intra-Layer, $T_0$-Safety, Inter-Layer Safety):**
  - (1) Within $E_k$, interleaved pairs share step $+\varepsilon_k$ (never reverse); nested pairs X-cross iff $\{c(u_1), c(u_1)+\varepsilon_k\} = \{c(u_2), c(u_2)+\varepsilon_k\} \iff \operatorname{val}^{(k)}(u_1) = \operatorname{val}^{(k)}(u_2)$. Reference edges are always interleaved with bus edges (never nested).
  - (2) Every edge of $E_0^{\mathrm{bus}}$ and $E_k$ ($k \ge 1$) is separated from $T_0$. Among the 3 vertex-disjoint pairs between $T_0$ and $\{a_r^{(0)} a_r^{(1)}\}$: $(a_0 a_1, a_2 a_2')$ is separated; $(a_1 a_2, a_0 a_0')$ is nested with distinct colour sets $\{c_1, c_2\} \neq \{c_0, c_0 + \varepsilon_0\}$; $(a_0 a_2, a_1 a_1')$ is interleaved with $(c_0, c_2) \neq (c_1 + \varepsilon_0, c_1)$ since $c_1 \neq c_2$.
  - (3) For uniform $\varepsilon$, edges in $E_k$ and $E_{k'}$ ($|k - k'| \ge 2$) are separated; edges in $E_k$ and $E_{k+1}$ have $u_1 <_\sigma u_2$ and $v_1 <_\sigma v_2$, so they are separated, share a vertex, or are interleaved with common step $+\varepsilon$ (never nested, zero X-crossings).
- **Three Atomic Bus Operations:** Checked every pair of edges in `FANOUT` (0 nested pairs), `NEQ_SWAP` (exact 1 nested pair forcing $x_{\mathrm{idx}} \neq x_{\mathrm{idx}+1}$ and swapping), and `SPAWN_NEQ_ABSORB` (Layer 1: 0 nested pairs; Layer 2: sinks receive no outgoing edges in $L_{k+3}$, pass-through and sink edges are strictly interleaved, and exact nested pairs are $\{(v_{\mathrm{new}} v_p^{\mathrm{out}}, w_j z_{j-\mathrm{lo}})\}$, enforcing $y \neq x_j$ for $\mathrm{lo} \le j \le \mathrm{hi}$ and leaving all spectator wires untouched).
- **Lemma 4 ($H_{\mathrm{pin}}$) & $24$-Layer `SWAP(i)` Macro:**
  - Verified all $24$ edges of $H_{\mathrm{pin}}$ (central $W_4$ + 4 rotationally symmetric corner fans). Soundness cycle $g(N)=2 \Rightarrow g(E)=1 \Rightarrow g(S)=2 \Rightarrow g(W)=1 \Rightarrow g(N)=2$ forces $g(N)=g(S)$ and $g(W)=g(E)$. Closed-form completeness colouring checked directly on all $9$ pairs $(x, y) \in \mathbb{Z}_3^2$.
  - Hand-traced and programmatically verified all 13 steps ($24$ layers) of `SWAP(i)`: exact bijection between the 24 enforced inequalities and $E(H_{\mathrm{pin}})$, exact output `[E, S]` preserving arbitrary left/right spectator wires, peak bus width $N + 7$ (slice width 9), and $|E_k^{\mathrm{bus}}| \le |W^{(k+1)}| \le N + 7 \implies |E_k| \le N + 10$.
- **Full `3-COLORING` $\to$ Q3 Reduction:** Edge cases $N \le 3$ or $M = 0$ mapped cleanly to $(K_3, (0,1,2))$; isolated vertices handled naturally as spectator wires; $O(MN^2)$ size and deterministic construction time; Soundness (layer-by-layer Lemmas 1–4) and Completeness (explicit global uniform-shift $\varepsilon = +1$ colouring with Lemma 3(1)–(3) and Lemma 4 closed form) are both completely airtight.

### Minor Non-Blocking Editorial Nits (Zero Mathematical Impact)
1. `PROOF.md` line 111 (Tightness Remark, supplementary to Theorem 1): cites *"Dilworth's theorem"* where X-crossing-free edge colour classes are antichains and pairwise-crossing $3$-tuples are chains of length $3$ of $\prec_{\mathrm{cross}}$ — technically **Mirsky's theorem** (dual of Dilworth's theorem). Theorem 1 itself uses only the pigeonhole principle.
2. `PROOF.md` line 275: writes that peak bus width $N + 7$ is attained *"at Step 7 Layer 2 and Step 8 Layers 1–2"*; the upper bound $N + 7$ is exact and is also attained at Step 3 Layer 2 (layer `8`) and Step 6 Layer 2 (layer `14`).

---

## 3. Target `verify.py` Execution (Verbatim Output)

Command:
```sh
.venv/bin/python -B -W error -u targets/dujmovic-dmtcs315-track-layout-3col/verify.py
```
Exit code: `0`, `0` `__pycache__`. Verbatim stdout (exact match to `TARGET.md` and `PROOF.md`):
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

---

## 4. Independent Zero-Shared-Code Clean-Room Verification (Verbatim Output)

Wrote and ran an independent zero-shared-code adversarial suite in `/tmp/cleanroom_dujmovic_audit3.py` (deleted after run), checking:
1. **External AST audit of `verify.py`:** `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=['Add', 'Sub']`, `unops=['Not', 'USub']`, `floats=[]`, `opens=[21]`, and `float`/`complex` names appear ONLY at line 46 inside `ast_self_audit`.
2. **Q1 sharpness & disconnected graphs:** explicitly constructed concrete $(2,2)$-track layouts for $S_1(K_4), S_2(K_4), S_1(W_4), S_2(W_4)$, and disconnected $S_3(K_3 \sqcup K_1)$ and verified each directly against the literal p. 498 X-crossing definition, while confirming $S_3(K_4)$ and $S_3(W_4)$ admit none.
3. **Q3 `SWAP` symbolic bijection & peak width:** transcribed the 13-step `SWAP` table directly from `PROOF.md` §4.3, verified exact `24/24` edge bijection with $E(H_{\mathrm{pin}})$ and exact peak delta `+7` at layers `[8, 14, 16, 17, 18]`.
4. **Q3 4-wire `SWAP` with left/right spectators (`81/81` tuples):** independently solved all 81 tuples (`n=298, m=283`) AND verified the explicit `PROOF.md` §4.4 Completeness colouring directly against p. 498 on all 81 tuples.
5. **Q3 end-to-end Completeness & Soundness (incl. isolated vertices & SWAP-requiring UNSAT $K_4$):** verified the explicit `PROOF.md` §4.4 Completeness colouring directly against p. 498 on $C_5$ (`V=1623, E=1563`), non-planar $K_{3,3}$ (`V=1107, E=1068`), and disconnected $C_4 \sqcup K_1$ (`V=985, E=947`) with zero X-crossings; verified global UNSAT across **all 6 permutations of $A^{(0)}$** (zero fixed vertices) on $K_4$ and $K_4 \sqcup K_1$, plus UNSAT on a SWAP-invoking edge ordering of $K_4$ (`[(0,3),(1,2),(0,2),(1,3),(0,1),(2,3)]`, `V=1795, E=1725`, `sols=0`).

Verbatim stdout:
```text
EXT_AST_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Sub'] unops=['Not', 'USub'] floats=[] opens=[21] float_names=[('complex', 46), ('float', 46)]
CLEANROOM_Q1_SHARP name=K4 S1_witness=OK S2_witness=OK S3_none=True
CLEANROOM_Q1_SHARP name=W4 S1_witness=OK S2_witness=OK S3_none=True
CLEANROOM_Q1_DISCONNECTED_K3_K1_OK S3_witness=OK
CLEANROOM_SWAP_SYMBOLIC_OK edges=24/24 exact_bijection=True peak_delta=7 peak_layers=[8, 14, 16, 17, 18]
CLEANROOM_SWAP_4WIRE_81_ALL_P498_OK n=298 m=283
CLEANROOM_Q3_COMPLETENESS_P498_OK name=C5 V=1623 E=1563 zero_X_crossings=True
CLEANROOM_Q3_COMPLETENESS_P498_OK name=K3_3 V=1107 E=1068 zero_X_crossings=True
CLEANROOM_Q3_COMPLETENESS_P498_OK name=C4_plus_K1 V=985 E=947 zero_X_crossings=True
CLEANROOM_Q3_UNSAT_ALL_A0_OK name=K4 V=49 E=45 total_sols=0
CLEANROOM_Q3_UNSAT_ALL_A0_OK name=K4_plus_K1 V=56 E=51 total_sols=0
CLEANROOM_DUJMOVIC_AUDIT3_ALL_PASS
CLEANROOM_Q3_K4_WITH_SWAPS_UNSAT_OK V=1795 E=1725 sols=0
```

---

## 5. Final Verdict

**`PASS`** — Both Theorem 1 (Q1: $(2,2)$-track recognition) and Theorem 2 (Q3: fixed-order $3$-track colouring) are mathematically airtight, 100% faithful to Dujmović, Pór, and Wood (*DMTCS* **6:2**, 2004), and independently verified by both `verify.py` and zero-shared-code clean-room checks.
