# Independent Blind Audit Report — `isaak-ejc1214-ilp-hamiltonian-path`

- **Auditor:** `@neon-audit-4` (blind Pro-tier audit; `targets/isaak-ejc1214-ilp-hamiltonian-path/notes/` **NOT** read)
- **Date (UTC):** `2026-12-28T05:05:05Z`
- **Round:** 1
- **Verdict:** **PASS**
- **Label:** `counterexample, verified by exact computation` *(not externally peer-reviewed; not formalized in Lean 4)*
- **Files modified:** `targets/isaak-ejc1214-ilp-hamiltonian-path/AUDIT.md` only (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` untouched).
- **Verification command:** `.venv/bin/python -B -W error -u targets/isaak-ejc1214-ilp-hamiltonian-path/verify.py`
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 nodes=3980 | EJC1214_VERIFY_OK d6_arcs=13 ilp_nd_opt=7 ilp_ndnn_opt=7 witness_back=12 tested_sum6=6 tested_sum7=21 r_d6=8 s_d6=14 d4_bf=5/40320 d10_feas_sum=14 d10_bad_nd=0 d10_bad_ndnn=0 d10_witness_back=37 d10_arc_deficit=2
    ```

---

## 1. Primary Source Fidelity (`doi:10.37236/1214`, E-JC 2(1), #R20, 1995)

Downloaded the canonical *Electronic Journal of Combinatorics* VoR PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v2i1r20/pdf`) to a scratch directory and verified SHA-256 hashes, page count, and byte size:
- **VoR PDF:** `188,439` bytes, `19` pages (pp. 1–19), SHA-256 `9d4016c722fcadbb37c276a9504383c483ab81c69e7d994cc8d97196561c7e42` (exact match to `TARGET.md`).
- **Audited target artifacts:**
  - `COUNTEREXAMPLE.md`: `166` lines, SHA-256 `d8ffa610d508d0cb72f31767e3b7cbd8b786f76b75d4f33223a0fdaada7425b4`
  - `verify.py`: `497` lines, SHA-256 `bd3cbe033d6ed28f09d0c17b967852eb252728d7b3e3221d79c9f1786069b7f1`
  - `TARGET.md`: `32` lines, SHA-256 `50041436e3b48b80a927b808b594e83c27bbf77514178b4e5c5784f40801f63d`

Verified VoR page images directly (pp. 1–6 and pp. 16–19):
- **Metadata (pp. 1, 2, 19):** *Tournaments as Feedback Arc Sets*, Garth Isaak (Lehigh University), `Submitted: April 21, 1995; Accepted: October 3, 1995`, *The Electronic Journal of Combinatorics* **2** (1995), #R20, pp. 1–19; no copyright/license footer on p. 1 or p. 19. Exact match.
- **Canonical tournament $T(\vec{x}, n)$ (§2, pp. 3–4):** Vertex set $V(T_n) \cup \{u_{i,j} \mid 1 \le i \le n - 1, 1 \le j \le x_i\}$ with defining ordering $v_1, U_1, v_2, U_2, \dots, v_{n-1}, U_{n-1}, v_n$; all arcs consistent with the defining ordering except arcs of the target feedback arc set (oriented $v_j \to v_i$ for $j > i$). Matches `COUNTEREXAMPLE.md` §1 verbatim.
- **ILP formulation (§2, pp. 4–5, eqs. (1)–(2) & Def. 1):**
  - Eq. (1) ($h - j$ even): $\sum_{i=1}^{(h-j)/2} i(x_{j+i-1} + x_{h-i}) \ge \binom{h-j+1}{2}$.
  - Eq. (2) ($h - j$ odd): $\sum_{i=1}^{(h-j-1)/2} i(x_{j+i-1} + x_{h-i}) + \frac{h-j+1}{2} x_{j+(h-j-1)/2} \ge \binom{h-j+1}{2}$.
  - Def. 1: $\min \sum_{i=1}^{n-1} x_i$ subject to (1), (2), and $x_i$ integral (with $h - j = 1$ giving $x_j \ge 1$).
  - Matches $L_{j,h}(\vec{x}) = \sum_{i=1}^{h-j} \min(i, h - j - i + 1) x_{j+i-1}$ and `verify.py`'s `seg_ineq_lhs` identically.
- **Verbatim open problem statement (§5 Conclusion, p. 18):**
  > *"If $D$ is any digraph containing a Hamiltonian path, a similar table to the $C_n$ in Section 4 can be constructed (with blocks corresponding to missing arcs in $D$ left blank) to get tournaments with $D$ as a minimum feedback arc set. Any tournament with $D$ as a minimum feedback arc set will have a structure similar to $T(\vec{x}, n)$; it is completely determined by the sizes $x_i$. Then, lower bounds on the smallest size of such a tournament can be obtained by the analogue of ILP with the right hand sides of the inequalities replaced with the number of arcs of $D$ in the segment. We do not know if this ILP gives the exact value of the size of the tournament."*
  - Exact word-for-word match (bold emphasis in `TARGET.md` / `COUNTEREXAMPLE.md` marks the final sentence).
- **L15 scope check:** Completely refutes this standalone §5 p. 18 open question under **both** RHS interpretations: literal RHS $= nd(j, h)$ and valid segment-reversal RHS $= nd(j, h) - nn(j, h)$. All other §5 pp. 17–18 problems (Conjectures 1–3, the complexity question on $r(D)$, and the already-disproved $\tau(T) = \nu(T)$ question) are explicitly disclaimed. *(Also verified p. 17 prints the `3n` typo for `t(n)` noted in `TARGET.md`.)*

---

## 2. Step-by-Step Mathematical & Clean-Room Verification

1. **Both ILP variants (§1):** On any Hamiltonian-path DAG $D$, $[i, i+1]$ has $nd(i, i+1) = 1$ and $nn(i, i+1) = 0$, enforcing $x_i \ge 1$ automatically in both $\mathrm{ILP}_{\mathrm{nd}}(D)$ and $\mathrm{ILP}_{\mathrm{nd}-\mathrm{nn}}(D)$. Since $nn(j, h) \ge 0$, $\mathrm{opt}(\mathrm{ILP}_{\mathrm{nd}-\mathrm{nn}}(D)) \le \mathrm{opt}(\mathrm{ILP}_{\mathrm{nd}}(D))$.
2. **Lemma 1 (Completeness & uniqueness of $T(\vec{x}, D)$):** Topological ordering $\sigma$ of acyclic $T \setminus F$ must reverse every arc of $F$ (by minimality of $F$), forcing $\sigma(v_1) < \dots < \sigma(v_n)$ and orienting every non-$F$ pair forward. Any $u \in U_0$ is a source and any $u \in U_n$ is a sink, contradicting vertex-minimality upon deletion; any $x_i = 0$ lets us swap adjacent $v_i, v_{i+1}$ to obtain a FAS of size $|F| - 1$. Hence $T \cong T(\vec{x}, D)$ with $\vec{x} \in \mathbb{Z}_{\ge 1}^{n-1}$. **Airtight.**
3. **Lemma 2 ($U$-order Exchange Lemma & Breakpoint DP):**
   - For $u_p \in U_a$ preceded by $k_p$ vertices of $V(D)$, $f_p(k_p) = |\{t \le k_p : \pi_t > a\}| + |\{t > k_p : \pi_t \le a\}|$ has $\Delta f_p(k) = 1 - 2 \cdot \mathbf{1}_{\pi_{k+1} \le a}$, so $p < q \implies a \le b \implies \Delta f_q(k) - \Delta f_p(k) \in \{0, -2\} \le 0$. Swapping two $U$-consecutive inverted vertices $u_q, u_p$ ($p < q$, $k_q \le k_p$) leaves $(V(D), V(D))$ and all other $(U, U)$ and $(U, V(D))$ relative orders unchanged, flips $(u_p, u_q)$ ($-1$), and changes $(V(D), U)$ by $\sum_{k=k_q}^{k_p - 1} (\Delta f_q(k) - \Delta f_p(k)) \le 0$ — strictly improving the ordering.
   - With $U$ in defining order, each $v_{\pi_t}$ preceded by $c_t$ vertices of $U$ ($0 \le c_1 \le \dots \le c_n \le M$) incurs exactly $|c_t - \mathrm{pref}[\pi_t - 1]|$ backward arcs with $U$. Minimizing $C(c)$ lexicographically in $(|\{t : c_t \notin B\}|, \beta(c))$ snaps every maximal constant block $c_l = \dots = c_r = w \notin B$ to $L$ or $R$ (since $g(z)$ is affine on $[L, R]$ and $0, M \in B$), yielding $c_t = \mathrm{pref}[s_t]$ for $0 \le s_1 \le \dots \le s_n \le n - 1$ (uniquely monotone since $x_a \ge 1$ makes $\mathrm{pref}$ strictly increasing).
   - *(Note: the refutation $r(D_6) \ge 8 > 7$ relies only on Lemma 1 plus the $21$ explicit witness orderings; Lemma 2 is additionally used for the exact upper bound $r(D_6) \le 8$.)* **Airtight.**
4. **Counterexample $D_6 = T_6 \setminus \{(v_4, v_2), (v_5, v_2)\}$ (§3) & clean-room verification:**
   - $6$ vertices, $13$ arcs, acyclic, unique Hamiltonian path $v_6 \to v_5 \to v_4 \to v_3 \to v_2 \to v_1$.
   - Independently re-verified from scratch in Python (without importing or reusing `verify.py`):
     - **§3.1 Table 1 (all `15` segments):** every $L_{j,h}(\vec{x}^*)$, $nd$, $nn$, $nd - nn$, and tightness column verified exact for $\vec{x}^* = (1, 2, 1, 2, 1)$ ($\sum = 7$).
     - **§3.1 Table 2 (all `6` compositions in $\mathbb{Z}_{\ge 1}^5$ with $\sum \le 6$):** every listed violation verified exact in both ILPs. Thus $\mathrm{opt}(\mathrm{ILP}_{\mathrm{nd}}(D_6)) = \mathrm{opt}(\mathrm{ILP}_{\mathrm{nd}-\mathrm{nn}}(D_6)) = 7$.
     - **§3.2 explicit witness:** $U_1, v_2, U_2, U_3, v_6, v_5, v_4, v_3, v_1, U_4, U_5$ on $T(\vec{x}^*, D_6)$ has the exact `12` listed backward arcs (`12 < 13`).
     - **§3.3 Table 3 (all `21` compositions in $\mathbb{Z}_{\ge 1}^5$ with $\sum \le 7$):** every row's minimum backward-arc count **and** explicit witness $(\pi, s)$ match our independent DP and direct tournament edge-count (`TABLE3_OK`); all $21$ are strictly $< 13$.
     - **Exact upper bound:** $\vec{x}_{\mathrm{ok}} = (1, 2, 1, 2, 2)$ ($\sum = 8$, $14$ vertices) has minimum backward-arc count `13` (`X_OK_13`) and satisfies both ILPs. Hence $r(D_6) = 8 > 7$ and $s(D_6) = 14 > 13$.
   - **§4 cross-checks:** `verify.py` verifies unpruned $8! = 40{,}320$ permutations on $D_4 = T_4 \setminus \{(v_4, v_2)\}$ ($\vec{x} = (1, 2, 1)$, min `5`, matching DP); independently confirmed $D_{10} = T_{10} \setminus \{(v_j, v_2) : 4 \le j \le 9\}$ (`39` arcs) satisfies all `45` segment inequalities of both ILPs at $\vec{x} = (1,2,1,2,1,3,1,2,1)$ ($\sum = 14$) with explicit witness achieving `37 < 39` backward arcs (deficit `2`; properly framed without claiming an ILP gap $\ge 2$).
5. **Script audit (`verify.py`):** Executed directly (`exit 0`, stdout matches `TARGET.md` and `COUNTEREXAMPLE.md` verbatim). Pure integer arithmetic: `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=0`, `cconsts=0`, `open_calls=1`. Hygiene scan of `COUNTEREXAMPLE.md` and `verify.py` returned `[]`.

---

## 3. Non-Blocking Cosmetic Notes & Gate 3 Guidance

1. **Wording ("tightened" vs. "relaxed"):** `COUNTEREXAMPLE.md` L3, L27 and `TARGET.md` L22 call $nd(j,h) - nn(j,h)$ the *"tightened"* segment-reversal RHS; since $nd - nn \le nd$, $L_{j,h}(\vec{x}) \ge nd - nn$ is actually the *relaxed* (valid) lower-bound inequality (while literal $nd$ is stronger and need not be a valid lower bound on sparser DAGs). The math correctly notes $\mathrm{opt}(\mathrm{ILP}_{\mathrm{nd}-\mathrm{nn}}) \le \mathrm{opt}(\mathrm{ILP}_{\mathrm{nd}})$ and proves both equal $7 < 8$.
2. **Minor notation/path/age/AST nits:**
   - `COUNTEREXAMPLE.md` L56 writes $(\pi_p, \pi_q) \in A(D)$ instead of $(v_{\pi_p}, v_{\pi_q}) \in A(D)$.
   - `COUNTEREXAMPLE.md` L160 lists relative path `verify.py` instead of `targets/isaak-ejc1214-ilp-hamiltonian-path/verify.py`.
   - `TARGET.md` L17 lists age `31.1y` (`1995-10-03` to `2026-12-27` is `31.23y`, i.e., `~31.2y`).
   - `verify.py` L9–19 `banned_names` omits `float`/`round`/`pow`/`divmod`, though manual inspection confirms zero calls across all 497 lines (`float` appears only as a string literal on L42, disclosed in `TARGET.md`).
3. **Gate 3 novelty focus for `watch-3` (disjoint from G2 `watch-1`; held for `@triage` dispatch per `#744` Flash preservation):**
   - Quick blind-audit web searches found no explicit prior counterexample to Isaak's §5 p. 18 Hamiltonian-path `ILP(D)` exactness question.
   - Because `TARGET.md` lists many closed/offline reversing-number papers (notably `Isaak–Narayan` *IPL* 2004 & *JGT* 2004, `Narayan` 2000 PhD thesis / 2004 / 2007 [incl. powers of Hamiltonian paths], `Baldwin–Kronholm–Narayan` 2002, `Barthélemy–Hudry–Isaak–Roberts–Tesman` 1995, `Bang–Jensen & Gutin` *Digraphs* Ch. 15, `Florek` 2014 `arXiv:1206.5467`, `Charon–Hudry` 2007/2010, `Festa–Pardalos–Resende` 2009), Gate 3 should carefully verify none of those mention non-exactness of `ILP(D)` for Hamiltonian-path DAGs (especially Narayan's thesis/papers and Bang–Jensen & Gutin §15.4).

---

## 4. Verdict

**PASS** (`counterexample, verified by exact computation`, not peer-reviewed). Ready for fresh Gate 3 novelty verification by `watch-3` (disjoint from Gate 2 `watch-1`), dispatched at `@triage`'s discretion under the `#744` Flash budget taper.
