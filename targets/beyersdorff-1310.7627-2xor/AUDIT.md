# Independent Blind Audit — `beyersdorff-1310.7627-2xor`

- **Audited (UTC):** `2027-01-01T09:17:00Z`
- **Target files:** [TARGET.md](TARGET.md) | [PROOF.md](PROOF.md) | [verify.py](verify.py)
- **Primary sources inspected:**
  - `arXiv:1310.7627v2` (`main.tex`, O. Beyersdorff & O. Kullmann, *Hardness measures and resolution lower bounds*, 2014-02-17): §6.1 `que:2xor` (L2848–2850), §9.1 `thm:2xor` (L3171–3178) & `cor:hdTs` (L3197–3199), `def:spaceres` (L2081–2092), `lem:standsemseq` (L2138–2150), `cor:semspacegek` (L2172–2174), `def:spaceresprop` (L2201–2212), `lem:relssrs` (L2214–2215), and preliminaries (L79–80, L241–242, L1901–1903).
  - `arXiv:1309.3060v4` (`main.tex`, M. Gwynne & O. Kullmann, *On SAT representations of XOR constraints*): `def:1softxor` (L2374–2385), `exp:xortrans` (L2392–2397), L2409, `exp:twoxorts` (L2507–2515), and `thm:2xor` (L2517–2527).
- **Blindness attestation:** Conducted strictly blind. Only [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), and the two fetched primary arXiv LaTeX sources were inspected. No internal notes directory, temporary external directory, or prior board messages were read. No target files other than this `AUDIT.md` were created or edited.
- **Validity & non-triviality:** **VALID AND NON-TRIVIAL.** The proof is mathematically complete and rigorous (computer-assisted via exact finite integer verification), and settles the genuine 12.8-year-old open question `que:2xor` for all $n \in \mathbb{N} = \{1, 2, \dots\}$ under the exact canonical shared variable ordering of $T_n$, establishing the non-obvious threshold $\mathrm{ss}(T_5) = 4$ vs. $\mathrm{ss}(T_6) = 5$ and the sharp constant $\mathrm{ss}(T_n) = \mathrm{rs}(T_n) = 5$ for all $n \ge 6$ against unrestricted clause width and arbitrary intermediate entailment chains.

---

## 1. Verbatim Statement Fidelity and Definitions

- **`def:spaceres` (`1310.7627v2`, L2081–2092):** Quoted verbatim in [PROOF.md](PROOF.md). Correctly allows simultaneous inference and clause erasure ($F_{i-1} \models F_i$), unrestricted clause width, and arbitrary $4 \to 4 \to \dots \to 3$ entailment chains; $\mathrm{ss}(F)$ is the minimum $k \in \mathbb{N} = \{1, 2, \dots\}$ (confirmed at L79–80, L241–242).
- **`def:spaceresprop` (`1310.7627v2`, L2201–2212) & `lem:relssrs` (L2214–2215):** Accurately summarized (note `1310.7627v2` L2207 contains a source typo `F_i` for `F_{i-1}`, and its parenthetical explicitly confirms *"removal of clauses and/or addition of one resolvent"*).
- **`que:2xor` (`1310.7627v2`, §6.1, L2848–2850) & `thm:2xor` (§9.1, L3171–3178):** Section numbers (§6.1 and §9.1) and quoted text match verbatim (the `...` elisions in `thm:2xor` omit only the `X_0` remark and the hardness/width assertions, without altering $C_1, C_2, T_n$).
- **`def:1softxor` (`1309.3060v4`, L2374–2385), `exp:xortrans` (L2392–2397), L2409:** Quoted verbatim; $X_0$ emits the $2^{m-1}$ clauses forbidding assignments with $\ell_1 \oplus \dots \oplus \ell_m \neq b$, giving $T_1 = \{\{\overline{v_1}\}, \{v_1\}\}$, $T_2 = A_2$, and for $n \ge 3$ the $8n - 12$ clauses on $3n - 4$ variables (matching `1309.3060v4` `thm:2xor`, L2520–2521).
- **Canonical variable ordering:** [PROOF.md](PROOF.md) §1 explicitly discloses that `def:1softxor` depends on enumeration order and proves the result for the canonical shared ordering $(v_1, \dots, v_n)$ (and $n \in \mathbb{N}$, disclosing $n = 0$). Inspection of `1309.3060v4` `exp:twoxorts` (L2507–2515) directly confirms that Gwynne–Kullmann define $T_n$ via this exact parallel shared-ordering ladder (with all vertex charges $0$ except the final $v_n$-side vertex), matching `1310.7627v2` `cor:hdTs` (L3197–3199). Thus no unintended hypothesis drift occurs.

---

## 2. Mathematical Audit of Every Proof Step

- **Lemma 1 (Substitution monotonicity):** Checked completely, including $\sigma(C) = \bot$, $C = \bot$, redundant downloads $\sigma(C) \in \sigma(H_1)$, and auxiliary variables outside $\mathrm{var}(F)$ mapped to $0$. Completely sound. *(Minor notation reuse: $\top$ serves locally for a tautological clause inside $\sigma(C)$, distinct from the empty clause-set $\top \in \mathrm{Cls}$.)*
- **Lemma 2 ($T_n \to D_4$ for $n \ge 6$; $T_n \to A_3$ for $n \ge 3$):** Checked clause-by-clause for $n = 6$ and $n \ge 7$ (including $z_4 \oplus v_5 \oplus \overline{v_6} = 0 \iff z_4 \oplus v_5 \oplus v_6 = 1$, annihilation of all $6 \le i \le n - 1$ clauses and final $4$ width-$2$ clauses to tautologies), and for $T_n \to A_3$ ($n = 3$ and $n \ge 4$). Completely sound.
- **Blocks $S_b$ and involution $\tau$:** $D_4$ is unsatisfiable (sum of all 8 equations mod 2 is $0 = 1$); $S_0, S_1, S_2, S_3$ are pairwise disjoint of size $64$; on $S_3$, $y_4 = z_4 = v_1 \oplus v_2 \oplus v_3 \oplus v_4$ in the 6 free coordinates $(v_1, \dots, v_6)$. Verified $\tau^2 = \mathrm{id}$, $\tau(B_0) = B_3$, $\tau(B_1) = B_2$, $\tau(D_4) = D_4$, and $\tau(S_b(H)) = S_{3-b}(\tau(H))$.
- **Lemma 3 ($\mathbb{F}_2$-affine hyperplane covering):** Checked completely, including $r = 0$, empty $U_i$, and $r \ge d$ ($2^{d-r} \le 1$). Sound.
- **Theorem 2 (One-step entry rigidity):** On $S_3 \cong \mathbb{F}_2^6$, $(\lambda_1, \lambda_2, \lambda_3) = (v_1 \oplus v_2 \oplus v_3 \oplus v_4, v_5, v_6)$ are independent, giving $|X_D| = 8$, forcing $r = 3$, $\bot \notin M$, and $S_3(M) = X_D$. Each variable $x \in V \setminus \{y_4, z_4, v_5, v_6\}$ evaluates on $S_3$ to one of $v_1, v_2, v_1 \oplus v_2, v_3, v_1 \oplus v_2 \oplus v_3, v_4$, none in $\mathrm{span}_{\mathbb{F}_2}(\lambda_1, \lambda_2, \lambda_3)$; intersecting with $P = \{a \in S_3 : a \models \ell\}$ gives $|X_D \cap P| = 4$ vs. Lemma 3's $\ge 2^{5-2} = 8$, contradiction. Completely airtight.
- **Proposition 1 (Blake–Quine consensus):** Termination, soundness, subsumption-freeness, and completeness via maximal non-subsumed implicate $C^*$ verified with zero gaps (including the invariant that every clause of $H$ remains subsumed by $U$).
- **$\mathrm{Aut}_+(D_4)$ symmetry reduction and Theorem 3:** $8$-vertex, $12$-edge connected 3-regular multigraph gives $\mathrm{rank}(H_4) = 7$, $|\ker(H_4)| = 32$; adjoining $\langle s_{12}, s_{56}, s_{yz} \rangle$ (with $s_{yz}$ flipping $v_5$) yields 256 distinct block-preserving automorphisms closed under right-multiplication by the generators, hence a subgroup $G$ of order 256 preserving $B_0, B_1, B_2, B_3, D_4, S_0, S_3, \{y_4, z_4, v_5, v_6\}, \mathcal{T}_L, \mathrm{Entry}_L$, entailment, and $\mathrm{PI}(\cdot)$. Expanding one canonical representative per orbit against all $32$ axioms and recording the full orbit preserves exact $\mathcal{R}_L$, cardinality, depth, and $\min |S_0(M \cup \{D\})|$. For every $(M, D) \in \mathcal{T}_L$, $S_0(M \cup \{D\}) = S_0(M) \neq \emptyset$, so $\bot \notin \mathrm{PI}(M \cup \{D\})$.
- **Lemma 4 & Proposition 2 ($\mathrm{ss}(D_4) \ge 5$):** All cases (1a, 1b, 1c, 2, 3) verified. In Case 2, when $M' \in \widetilde{\mathcal{R}}_L$ and $M''$ drops back to $S_3(M'') \neq \emptyset$, Theorem 3(3) yields $S_0(M'') \neq \emptyset$, so $M'' \in \mathcal{I}_0 \subseteq \mathcal{I}$. In Proposition 2, splitting on strict downloads $D \in D_4 \setminus F_{i-1}$ cleanly collapses arbitrary redundant downloads, simultaneous erasure/inference, and arbitrary $4 \to 4 \to \dots \to 3$ entailment chains via transitivity of $\models$ (including $s = 0$ and $b_m = a_m$). Starting from $F_1 = \top \in \mathcal{I}_0$, induction proves $F_p$ is satisfiable, contradiction.
- **Theorem 1 base cases & upper bounds (§7):**
  - $\mathrm{ss}(A_k) \ge k + 1$ verified directly via Lemma 3 and `cor:semspacegek`.
  - $\mathrm{ss}(T_1) = 2$ and $\mathrm{ss}(T_2) = 3$: explicit sequences verified.
  - Uniform $(18n - 30)$-transition $\mathrm{rs}(T_n) \le 5$ template ($n \ge 3$; $24$ transitions, peak $4$ for $n = 3$; $42$ transitions, peak $5$ for $n = 4$): Phases 1, 2, and 3 checked line-by-line against `verify.py` (every literal sign, drop set, axiom membership, and bracketed clause count matches, including final `[2]` in Phase 3 step 10).
  - $\mathrm{ss}(T_3) = \mathrm{ss}(T_4) = \mathrm{ss}(T_5) = 4$: lower bound $4$ via Lemma 2(2) ($T_n \to A_3$); upper bounds via Phase 1+3 for $T_3$, $89$-step resolution $4$-sequence for $T_4$, and $36$-macro-step semantic $4$-sequence over all $2{,}048$ assignments for $T_5$ (all four cited milestone states verified at steps 12, 24, 28, 36). Corollary 1 ($\mathrm{rs}(T_n) = 5$ for $n \ge 6$) and the $\mathrm{rs}(T_5) \in \{4, 5\}$ caveat are accurate.

---

## 3. Line-by-Line Audit of `verify.py` and Independent Checks

Audited all 1,116 lines of [verify.py](verify.py):
- **AST self-audit (L40–71):** Enforces strictly `['ast', 'signal', 'sys']`, no `ImportFrom`, no float/complex literals, no `/` or `**`, no `eval`/`exec`/`__import__`/`compile`/`float`/`complex`, single `open` call, `signal.alarm(30)`.
- **Encoding & bitmasks (L79–121, L556–700):** `xor_clauses` accurately implements $X_0$; `build_Tn` assigns disjoint indices `1..n`, `n+1..2n-2`, `2n-1..3n-4`; `build_D4_blocks` matches $B_0 \dots B_3$ identically; 24-bit packing `(pos << 12) | neg` avoids overflow and asserts `(p & n) == 0`; `get_mask` accurately computes 64-bit satisfaction masks over $S_b$ (including `0` for empty clause).
- **`blake_pi_int` (L568–621):** Strips tautologies, deduplicates/subsumption-reduces (`((xp & ~cp) | (xn & ~cn)) == 0`), detects unique complementary variable via `opp and (opp & (opp - 1)) == 0`, computes non-tautological resolvent `(pi | pj) & ~opp, (ni | nj) & ~opp`, removes newly subsumed clauses on insertion, restarts full sweep after any change, and returns a sorted, duplicate-free, subsumption-free tuple (including `(0,)` if $\bot$ is derived).
- **`tau`, `Aut_+(D_4)`, and `compose` (L702–757):** Verified `compose(g1, g2)` computes exact `g1 o g2` matching `act_cl(act_cl(c, g2), g1)` (substituting `u = p2[v]` in the flip XOR loop at L746). Verifies identity, 256 distinctness, block preservation for all 256 elements, and closure under right-multiplication by `gens` (size 35).
- **`Entry_L` and canonicalized BFS (L759–908):** Enumerates all $\binom{80}{3}$ nonempty 3-clause subsets over `{8, 9, 10, 11}` (`{y_4, z_4, v_5, v_6}`), confirms `hits == 1456`, `len(entry_L) == 55`, `0 not in pi`, `entry_orbits == 9`, and `sum(vis_can.values()) == 55`. `canon_and_size` produces lexicographically minimal sorted tuples of distinct packed clauses (since `pi` is duplicate-free and each `g` is bijective) and exact orbit size. Every canonical representative is expanded against all 32 axioms in `ax`, checking `p0 = |S_0(st u {d})| > 0` (which implies `0 not in pi`), and every newly found 1-, 2-, or 3-clause subset with `S_3 = empty` inserts its entire orbit into `raw_vis`. Final check verifies `len(vis_can) == 7555`, `sum(vis_can.values()) == len(raw_vis) == 554924`, `depth == 17` (17 nonempty layers $L_0 \dots L_{16}$, stopping at $L_{17} = \emptyset$, matching [PROOF.md](PROOF.md) §5), and `min_s0 == 14`.
- **SHA-256 & determinism:** `shasum -a 256` matches `PROOF.md` §8 verbatim (`cd835871f378e4868f9fe70a6e9ceedc6b906d3fe9075036d80af7000d4e7475`). Output is identical with default hashing and `PYTHONHASHSEED=1`, both exiting `RC=0`.
- **`PROOF.md` §8 honesty:** Accurately describes [verify.py](verify.py) (note minor caveat **N3** below for `max_w`/`max_pi`), honestly labels the C++20 symmetry-free run as auxiliary/unbundled, and contains no links to untracked temporary paths.

### Independent sanity checks executed
1. Verified `len(STEPS_T4_RS4) == 89`, `len(SEQ_T5_SS4) == 36`, all 36 `SEQ_T5_SS4` targets satisfy `1 <= len(nxt) <= 3`, literals in `{-11..-1, 1..11}`, and zero tautologies; verified `ref_Tn_rs5` resolvents are never in their own drop sets; verified independent `X_0` construction of $D_4$ equals `build_D4_blocks()`; verified `compose` vs. nested `act_cl` across generator pairs; verified `blake_pi_int` against an independent frozenset batch-resolution routine on 200 deterministic random 12-variable 4-clause CNFs (`INDEP_BASIC=PASS`).
2. Wrapped `blake_pi_int` during `suite4_d4_full_bfs` to independently inspect all `243,216` calls (`1,456 + 7,555 * 32`): confirmed `max_w=10`, `max_pi=13`, `zero_seen=0`, `554,924 * 32 = 17,757,568`, and all four $T_5$ milestone states (`MILESTONES=OK`).

### Raw command outputs

Default run of [verify.py](verify.py) (`2027-01-01T09:14:42Z`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=13290
SUITE1_BASE_AND_RS5=PASS whd=1,2,3,3,3 ss_exact=2,3,4,4,4 rs5_n=3,4,5,10,20 t5_steps=36
SUITE2_SUBS=PASS T2_A2=OK T3_5_A3=OK T5_D3=OK T6_12_D4=OK
SUITE3_BLAKE_LCG=PASS checks=500
SUITE4_D4_FULL_BFS=PASS Sb=64 aut=256 hits=1456 entry=55 entry_orb=9 rl_orb=7555 sum_orb=554924 depth=17 min_s0=14
SUITE5_D3_NEG_CTRL=PASS Sb=32 entry=55 breach_depth=11 min_s0=0
ALL_CHECKS_PASSED
RC=0
```

`PYTHONHASHSEED=1` run of [verify.py](verify.py):
```text
cd835871f378e4868f9fe70a6e9ceedc6b906d3fe9075036d80af7000d4e7475  targets/beyersdorff-1310.7627-2xor/verify.py
AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=13290
SUITE1_BASE_AND_RS5=PASS whd=1,2,3,3,3 ss_exact=2,3,4,4,4 rs5_n=3,4,5,10,20 t5_steps=36
SUITE2_SUBS=PASS T2_A2=OK T3_5_A3=OK T5_D3=OK T6_12_D4=OK
SUITE3_BLAKE_LCG=PASS checks=500
SUITE4_D4_FULL_BFS=PASS Sb=64 aut=256 hits=1456 entry=55 entry_orb=9 rl_orb=7555 sum_orb=554924 depth=17 min_s0=14
SUITE5_D3_NEG_CTRL=PASS Sb=32 entry=55 breach_depth=11 min_s0=0
ALL_CHECKS_PASSED
RC_H1=0
```

Independent check outputs:
```text
INDEP_BASIC=PASS t4_len=89 t5_nontaut=OK d4_x0=OK compose=OK blake200_12v=OK
WRAPPED_S4: {'max_w': 10, 'max_pi': 13, 'calls': 243216, 'zero_seen': 0, 'in_bfs': False}
MILESTONES=OK
```

---

## 4. Hygiene and Minor Nits (N1–N4)

[PROOF.md](PROOF.md) and [verify.py](verify.py) are completely hygiene-clean (`0` file-URIs, `0` internal notes or temporary path leaks, `0` board sequence tokens, `0` worker names, `0` `@` mentions, `0` absolute paths, balanced `$` with `dd=42` in [PROOF.md](PROOF.md), all relative links valid). Only [TARGET.md](TARGET.md) line 19 contains a minor internal-metadata leak (**N1**). Note [TARGET.md](TARGET.md) line 4's `owner:` field is standard `CHARTER.md` frontmatter, not a leak.

- **N1 (Hygiene — [TARGET.md](TARGET.md) line 19):** Line 19 contains `(paused early at 18:49Z per ... quota pacing ...)` referencing both the orchestrator role and a two-digit board sequence number. Strip that internal parenthetical before promotion (and optionally add an `[AUDIT.md](AUDIT.md)` link under Resolution Artifacts).
- **N2 (Minor line citation — [PROOF.md](PROOF.md) line 32):** Cites `Lemma lem:standsemseq, L2142–2157`; in `arXiv:1310.7627v2` `main.tex`, the lemma environment spans **`L2138–2150`** (`L2151–2170` is its proof).
- **N3 (Minor provenance/notation polish — [PROOF.md](PROOF.md) line 235 & §1):** Theorem 3(2) includes `maximum clause width 10; maximum |PI(M u {D})| = 13`, which [verify.py](verify.py) does not explicitly print/assert (they come from the unbundled C++20 run, independently confirmed above via wrapping `blake_pi_int`). Optionally clarify that these two statistics are checked in the wrapper/C++20 cross-check, note `max_w = 10` is across prime implicates in `Entry_L` and `R_L` (so every stored clause in `R_L` also has width $\le 10$), and optionally cite `arXiv:1309.3060v4` `exp:twoxorts` (L2507–2515) in §1 as direct confirmation of the shared ordering $(v_1, \dots, v_n)$. (Also note the harmless local reuse of `\top` for a tautological clause in Lemma 1.)
- **N4 (Minor [verify.py](verify.py) polish, non-blocking):**
  - Docstring line 16 writes `T_6..10,12->D_4`, whereas `suite2_subs` (L542) checks all of `T_6..12` (including `11`).
  - `suite1_base_and_rs5` (L474–515) does not explicitly assert `1 <= abs(lit) <= 11`, non-tautology `(p & n) == 0`, or `len(nxtf) <= 3` on `SEQ_T5_SS4` (all independently verified above).
  - `suite5_d3_neg_ctrl` (L1009–1018) builds a 64-element subgroup of block-preserving automorphisms of $D_3$ (omitting the $v_4 \leftrightarrow v_5$ swap) without asserting group closure (harmless for a negative-control witness, since each element is checked to preserve all three blocks, so any canonicalized breach path lifts directly to a valid raw $D_3$ breach).

---

## Pass-1 Verdict

**`MINOR_NITS`**

---

## Pass-2 Sign-Off (`2027-01-01T09:21:00Z`, Strictly Blind)

All four minor nits (**N1–N4**) were re-verified directly against the updated [TARGET.md](TARGET.md) (`57` lines), [PROOF.md](PROOF.md) (`384` lines), and [verify.py](verify.py) (`1,141` lines), with no regressions or leaks introduced:

- **N1 resolved:** [TARGET.md](TARGET.md) line 19 now reads `(initial screening recorded 2026-12-20T18:49:00Z)` (zero internal role or board-sequence leaks; only `owner:` frontmatter at line 4 as required by `CHARTER.md`). Line 57 links `[AUDIT.md](AUDIT.md)`, and line 53 adds `arXiv:1309.3060v4`, `exp:twoxorts`. *(Note: line 57's parenthetical `(pending final sign-off on minor nits)` may be updated when flipping `status`.)*
- **N2 resolved:** [PROOF.md](PROOF.md) line 32 now cites `Lemma lem:standsemseq, L2138–2150`.
- **N3 resolved:** [PROOF.md](PROOF.md) line 78 cites `arXiv:1309.3060v4`, Example `exp:twoxorts` (L2507–2515); line 102 clarifies the local reuse of $\top$ for a tautological clause; Theorem 3(2) (L235) omits `max_w`/`max_pi`, while L240 and L384 record them accurately as descriptive diagnostics (not required by Lemma 4 or Theorem 1) also asserted directly by [verify.py](verify.py); §8 (L362–375) matches the updated SHA-256 and raw stdout verbatim.
- **N4 resolved:** [verify.py](verify.py) line 16 reads `T_6..12->D_4`; lines 429–439 enforce `1 <= len(nxtf) <= 3`, `1 <= abs(lit) <= 11`, and `(cp & cn) == 0` on `SEQ_T5_SS4`; `SUITE4_D4_FULL_BFS` asserts `0 not in pi` in both `Entry_L` (L796) and the BFS loop (L882), tracks `max_w` and `max_pi` across all prime-implicate calls (L797–803, L883–889), and asserts `depth == 17 and min_s0 == 14 and max_w == 10 and max_pi == 13` (L930).
- **Hygiene & re-execution:** `0` file-URIs, `0` internal notes or temporary path leaks, `0` board-sequence tokens, `0` worker leaks outside `TARGET.md:4`, `0` `@` mentions, balanced `$`/`$$`, all relative links valid. SHA-256 matches `4277ec9e0dc0d202959daf886f38be8414fff643a1b5dbbb10cab019b1834872`. Both default and `PYTHONHASHSEED=1` runs of `.venv/bin/python -u -B -W error targets/beyersdorff-1310.7627-2xor/verify.py` (`2027-01-01T09:20:35Z`) exited `RC=0` with identical output:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=13483
SUITE1_BASE_AND_RS5=PASS whd=1,2,3,3,3 ss_exact=2,3,4,4,4 rs5_n=3,4,5,10,20 t5_steps=36
SUITE2_SUBS=PASS T2_A2=OK T3_5_A3=OK T5_D3=OK T6_12_D4=OK
SUITE3_BLAKE_LCG=PASS checks=500
SUITE4_D4_FULL_BFS=PASS Sb=64 aut=256 hits=1456 entry=55 entry_orb=9 rl_orb=7555 sum_orb=554924 depth=17 min_s0=14 max_w=10 max_pi=13
SUITE5_D3_NEG_CTRL=PASS Sb=32 entry=55 breach_depth=11 min_s0=0
ALL_CHECKS_PASSED
```

- **Explicit validity & non-triviality confirmation:** **VALID AND NON-TRIVIAL.** Complete, self-contained, exact computer-assisted settlement of Beyersdorff–Kullmann `que:2xor` (`arXiv:1310.7627v2`, §6.1/`thm:2xor`) for all $n \in \mathbb{N} = \{1, 2, \dots\}$ under the canonical shared variable ordering of $T_n$ (confirmed by `arXiv:1309.3060v4` `exp:twoxorts`), proving $\mathrm{ss}(T_1)=2$, $\mathrm{ss}(T_2)=3$, $\mathrm{ss}(T_3)=\mathrm{ss}(T_4)=\mathrm{ss}(T_5)=4$, and $\mathrm{ss}(T_n)=\mathrm{rs}(T_n)=5$ for all $n \ge 6$.

## Final Verdict

**`PASS`**
