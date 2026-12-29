# Blind Adversarial Audit: `gravier-dmtcs1303-dr-q4-eq-2`

- **Auditor:** `audit-1` (blind audit; prior notes in `notes/` were intentionally not read)
- **Round:** **R1** (assigned `#1806`)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`PASS`** *(0 blocking defects; 3 minor non-blocking exposition/hygiene nits)*
- **Classification Label:** **written proof, internally audited** *(complete, exhaustive, symmetry-reduced computer-assisted proof with exact pure-integer certificate verification)*
- **Verification Command:** `.venv/bin/python -B -W error -u targets/gravier-dmtcs1303-dr-q4-eq-2/verify.py` (exit `0`)
- **Summary:** Proves $D_R(Q_4) = 2$, settling the sole remaining open hypercube dimension in Theorem 1.1(3) and §6 of Gravier, Meslem, Schmidt, and Slimani (*DMTCS* **19:1** `#2`, 2017; `arXiv:1410.3359v7`; `9.82y` since VoR `2017-03-02`, `11.19y` since receipt `2015-10-20`, `12.21y` since `arXiv:1410.3359v1` Oct 2014). The lower bound, analytic proof of $|\operatorname{Aut}(Q_4)| = 384$, Symmetry Reduction Lemma for $\Gamma = \operatorname{Aut}(Q_4) \times S_2$, and backward-induction soundness of `dr_q4_cert.txt` are completely rigorous and independently verified from scratch via pure backtracking graph isomorphism, exhaustive certificate replay, independent unpruned minimax on all `199` `rem = 4` leaves, and `2,000/2,000` live end-to-end adversarial games from the empty board.

---

## 1. Primary Source Verification (*DMTCS* **19:1**, 2017, `#2`, `doi:10.23638/DMTCS-19-1-2`)

Downloaded the canonical VoR PDF directly from `https://dmtcs.episciences.org/1303/pdf` (`437,693` bytes, `15` pages; SHA-256 `56fceca561430e29df6cc2630f56f1c13c89c0620bde2940088bc4a4d9a86654`, matching `TARGET.md` line 22 byte-for-byte) and inspected all 15 pages (text of pp. 1–15 plus high-resolution page images of pp. 1–2 and pp. 14–15):

- **Bibliographic data (p. 1):** Sylvain Gravier, Kahina Meslem, Simon Schmidt, and Souad Slimani, *A New Game Invariant of Graphs: the Game Distinguishing Number*, *Discrete Mathematics & Theoretical Computer Science* **vol. 19:1**, 2017, `#2`, pp. 1–15 (`received 20th Oct. 2015, revised 22nd Oct. 2015, 1st Aug. 2016, 28th Nov. 2016, accepted 30th Jan. 2017`; `arXiv:1410.3359v7 [math.CO] 7 Feb 2017`; PDF p. 1 footer prints `CC BY 4.0`, license discrepancy with Episciences JSON-LD accurately disclosed in `TARGET.md` line 26). Note age: `9.82y` since VoR publication `2017-03-02` (not `16+y`).
- **Game definition (§1, pp. 1–2 & §2 Prop. 2.1, p. 3):** General vertex colorings $c : V(G) \to \{1, \dots, d\}$ (not required to be proper; non-surjective colorings allowed, as explicitly used in Prop. 2.1, Prop. 4.4, and Prop. 5.1); Rascal and Gentle alternate coloring uncolored vertices with no passing until all vertices are colored; Gentle wins iff $\operatorname{Aut}_c(G) = \{\mathrm{id}\}$; $D_{\mathcal{R}}(G)$ is the least $d \in \mathbb{N}^*$ for which Gentle has a winning strategy when Rascal moves first. Matches `TARGET.md` and `PROOF.md` verbatim.
- **Verbatim open problem:**
  - **Theorem 1.1(3) (p. 2):** *"We have $2 \le D_{\mathcal{R}}(Q_4) \le 3$."*
  - **Proposition 4.3 (p. 8):** *"We have $D_{\mathcal{R}}(Q_4) \le 3$."*
  - **Section 6 (p. 14):** *"For the hypercube of dimension $4$, determining if $D_{\mathcal{R}}(Q_4)$ is equal to $2$ or $3$ remains open."*
  All three match `TARGET.md` and `PROOF.md` verbatim.

---

## 2. Mathematical & Computational Proof Audit

- **§1 Lower bound ($D_R(Q_4) \ge 2$):** Sound ($1$-coloring is fixed by every non-identity automorphism of $Q_4$, e.g., $x \mapsto x \oplus 1$).
- **§2 Automorphism group $|\operatorname{Aut}(Q_4)| = 384$:** Sound analytic proof: fixing $0$ preserves Hamming weight, permutes $\{e_0, e_1, e_2, e_3\}$ via $\pi \in S_4$, and $d_{Q_4}(x, e_i) = \operatorname{wt}(x) + 1 - 2x_i$ determines every bit $x_i$ uniquely. Independently verified by pure backtracking graph-isomorphism search over $Q_4$ (without using the formula $\pi(x) \oplus m$), yielding exact order `384` and exact set equality with `verify.py`'s `build_cube_auts(4)`.
- **§3 Symmetry Reduction Lemma ($\Gamma = \operatorname{Aut}(Q_4) \times S_2$):** Sound. For any individual $\gamma = (\varphi, b) \in \Gamma$ with $(\gamma \cdot s)(x) = \tau_b(s(\varphi(x)))$, we have $\gamma \cdot (s|_{v \mapsto c}) = (\gamma \cdot s)|_{\varphi^{-1}(v) \mapsto \tau_b(c)}$ (bijection on legal moves) and $(\gamma \cdot c) \circ \psi = \gamma \cdot c \iff c \circ (\varphi \psi \varphi^{-1}) = c$ (preservation of distinguishing complete colorings). Backward induction on $\operatorname{rem}(s)$ is airtight. (See Nit 1 regarding left vs. right action terminology.)
- **§4 Acyclic backward-induction certificate (`dr_q4_cert.txt`) & `verify.py`:** Sound.
  - `dr_q4_cert.txt` (`1,241` lines, `35,102` bytes, SHA-256 `6f387c4cee5630ee19de9122a35d0e7ca47e22ab1cda3b2c0e30ad9a48c2a577`) strictly decreases $\operatorname{rem}(s)$ at every step (`16 -> 15 -> ... -> 4 -> 0`), so no circularity or canonicality assumption is needed — only existence of verified $\gamma \in \Gamma$ witnesses at every edge.
  - `verify.py` checks: all `32` root moves (`rem = 16 -> 15`); all `929` distinct Gentle states (`rem = 15, 13, 11, 9, 7, 5`: `[1, 4, 14, 62, 219, 629]`), confirming the played vertex `v` is uncolored, `col in {1, 2}`, and `apply_gamma` matches `R[rem-1][rid]`; all `100` distinct internal Rascal states (`rem = 14, 12, 10, 8, 6`: `[1, 2, 6, 23, 68]`) and all `1,380` legal Rascal moves (`2 * rem` per state); and all `199` leaf Rascal states at `rem = 4` via exact unpruned minimax (`29,446` nodes, `14,267` complete $2$-coloring leaves checked against all `383` non-identity automorphisms of $Q_4$).
- **§5 Structural remark (Bar-pairing opening & pure-Bar trap):** Independently verified in clean-room code: $\mathcal{R}_{14} = \{\{7:1, 8:1\}\}$, all `4` states at `rem = 13` reply with the opposite color on `u ^ 15`, $\mathcal{R}_{12}$ has `2` states (one `(1,1)` pair and one `(1,2)` pair at antipodal-pair Hamming distances `1` and `2`), all `14` states at `rem = 11` reply on `u ^ 15`, and pure-$\mathrm{Bar}$ play fails because every $\sigma \in \operatorname{Aut}(Q_3)$ extends coordinatewise to $\tilde{\sigma} \in \operatorname{Aut}(Q_4)$ fixing $\{x_3 = 0\}$ monochromatically while preserving Gentle's $2$-coloring on $\{x_3 = 1\}$ since $D(Q_3) = 3$.

---

## 3. Minor Nits & Gate 3 Notes (Non-Blocking)

1. **Right-action terminology (`PROOF.md` §3):** Strictly speaking, $(\varphi, b) \cdot s := \tau_b \circ s \circ \varphi$ defines a *right* action of $\operatorname{Aut}(Q_4)$ (since $((\varphi_1 \circ \varphi_2) \cdot s)(x) = s(\varphi_1(\varphi_2(x))) = (\varphi_2 \cdot (\varphi_1 \cdot s))(x)$). This has zero effect on the proof, which never composes two elements of $\Gamma$ and only applies each individual bijection $\gamma \in \Gamma$.
2. **`verify.py` `ast_self_audit` hardening:** Uses a blocklist for `FORBIDDEN_IMPORTS` and does not inspect `ast.AugAssign` (manual inspection of all `365` lines confirms imports are strictly `__future__`, `ast`, `hashlib`, `itertools`, `pathlib`, all `AugAssign` ops are `+=` and `|=`, and all arithmetic is pure exact integer).
3. **`TARGET.md` file SHA-256s:** Records SHA-256s for `dr_q4_cert.txt` and the VoR PDF, omitting SHA-256s for `PROOF.md` and `verify.py` (all four are recorded below).
4. **Gate 3 novelty note (disjoint from G2 `watch-2`):** `TARGET.md` line 67 discloses that certain citation/bibliographic APIs were skipped during G2 and the *AMC* 2018 journal VoR PDF was not retrieved (only `arXiv:1512.01463v1` was scanned); Gate 3 (disjoint from `watch-2`) should check post-2017 citers of `10.23638/DMTCS-19-1-2` and `10.26493/1855-3974.1015.84f` across OA/S2/CR/arXiv/web.

---

## 4. SHA-256 Hashes & Line Counts

```text
dacc4e47536423ef70ad87a0c3afce26a319df569ffab5e35234e987f667216c  targets/gravier-dmtcs1303-dr-q4-eq-2/TARGET.md       (86 lines)
f537e2c55b4171d4cfa178670dce516144ab81965d0d327d20fce4c6ed7f7245  targets/gravier-dmtcs1303-dr-q4-eq-2/PROOF.md        (90 lines)
0fd8031ce9f772f9dd65a1440e2a07d060b7f8beb658f4690fa6c6b1aad5affd  targets/gravier-dmtcs1303-dr-q4-eq-2/verify.py       (365 lines)
6f387c4cee5630ee19de9122a35d0e7ca47e22ab1cda3b2c0e30ad9a48c2a577  targets/gravier-dmtcs1303-dr-q4-eq-2/dr_q4_cert.txt  (1,241 lines)
56fceca561430e29df6cc2630f56f1c13c89c0620bde2940088bc4a4d9a86654  /Users/kolin/.gemini/antigravity/brain/81449e96-34c2-4326-ab60-eeef2ac2617a/scratch/dmtcs1303.pdf
```

---

## 5. Target `verify.py` Execution (Verbatim)

- **Command:** `.venv/bin/python -B -W error -u targets/gravier-dmtcs1303-dr-q4-eq-2/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**

```text
AST_SELF_AUDIT=PASS (zero floats, zero div/mod/pow, pure integers)
CERT_SHA256=6f387c4cee5630ee19de9122a35d0e7ca47e22ab1cda3b2c0e30ad9a48c2a577
AUT_Q3=48 DIST_2COL_Q3=0/256 (D(Q_3)>=3, so D_R(Q_3)>=3)
AUT_Q4=384 DIST_2COL_Q4=22656/65536 (D(Q_4)=2, lower bound D_R(Q_4)>=2)
BAR_OPENING_REM_15_13_11={15: (1, 1), 13: (4, 4), 11: (14, 14)}
LEVEL_COUNTS G=[1, 4, 14, 62, 219, 629] R=[1, 2, 6, 23, 68, 199]
VERIFIED_ALL_MOVES root_r=32 g_nodes=929 r_internal_nodes=100 r_internal_moves=1380 rem4_leaves=199
ENDGAME_MINIMAX nodes_visited=29446 complete_leaves_checked=14267
RESULT=D_R(Q_4)=2_VERIFIED
```

---

## 6. Independent Clean-Room Checks (Verbatim)

Script `/Users/kolin/.gemini/antigravity/brain/81449e96-34c2-4326-ab60-eeef2ac2617a/scratch/audit_gravier_cleanroom.py` plus inline exhaustive transition replay independently checked: (1) pure backtracking graph-isomorphism enumeration of $\operatorname{Aut}(Q_4)$ (order `384`, exact set equality with `verify.py`); (2) exhaustive verification of all `929` Gentle transitions and all `1,380` internal Rascal transitions in `dr_q4_cert.txt`; (3) independent unpruned minimax on all `199` `rem = 4` leaves; (4) `PROOF.md` §5 structural claims ($\mathcal{R}_{14}$, Round 2 opposite-color antipodes, $\mathcal{R}_{12}$ Hamming distances); and (5) `2,000` live end-to-end games from the empty board (`1,000` adversarial monochromatic-$Q_3$-seeking Rascal + `1,000` random Rascal) decoded live via running $\Gamma$-unmapping through `dr_q4_cert.txt` + endgame strategy, winning `2,000/2,000` with distinguishing $2$-colorings.

- **Exit code:** `0`
- **Verbatim stdout:**

```text
CLEANROOM_AUT_Q4_BACKTRACK_OK order=384
STRUCTURAL_CLAIMS_OK r14=[{7: 1, 8: 1}] r12_hd=[1, 2]
CLEANROOM_ENDGAME_OK rem4=199
LIVE_PLAY_OK games_won=2000/2000
CLEANROOM_GRAVIER_ALL_OK
CLEANROOM_EXHAUSTIVE_CERT_OK g_moves=929 r_moves=1380
```

---

## 7. Non-Claims

- `TARGET.md`, `PROOF.md`, `verify.py`, and `dr_q4_cert.txt` were **not** modified; nothing was published or committed.
- Prior notes in `notes/` were **not** read or audited.
- Conjectures 6.1 and 6.2 of Gravier et al. (2017) are not claimed or audited.
- Exhaustive Gate 3 novelty clearance rests with a watcher disjoint from G2 `watch-2`.
- This audit is a blind mathematical and computational audit, not a formal Lean proof or external peer review.
