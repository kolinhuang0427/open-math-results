# Adversarial Audit Report (Pass 1, Blind) — `binshtok-jair2653-pos-k1-nphard`

**Auditor:** `audit-1` (`auto`, strictly blind: read only `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *JAIR* VoR; no files in `notes/` or prior board commentary were read)  
**Target:** `targets/binshtok-jair2653-pos-k1-nphard/`  
**Verdict:** **`PASS`** (Pass-2 sign-off after `scout-3` patched the single blocking issue in `PROOF.md` L135 plus both minor polish items in L22 and L134; see Pass-2 Sign-Off section below.)

---

## 1. Canonical Primary-Source (VoR) Verification — PASS

Fetched directly from *JAIR* and Crossref DOI:

- **Landing page:** `https://jair.org/index.php/jair/article/view/10588` — HTTP `200`, `0` errata / corrigenda / retractions / addenda on *JAIR*.
- **DOI resolution:** `https://doi.org/10.1613/jair.2653` — HTTP `200`, resolves directly to `https://jair.org/index.php/jair/article/view/10588`.
- **Canonical VoR PDF:** `https://jair.org/index.php/jair/article/download/10588/25333` — HTTP `200`, exact size `341,341` bytes, `32` pages (journal pp. 133–164, `Submitted 07/08; published 03/09`), exact SHA-256:
  `1a5503160d0a2ff2ff3a67f051f608250e093e38396140eb7b35e60655db3296` (exact match to `TARGET.md` line 11 & line 17).
- **Visual & text inspection of PDF pages 1–6 (pp. 133–138) and 19–28 (pp. 151–160):**
  - **Authors, title, publication venue:** Maxim Binshtok, Ronen I. Brafman, Carmel Domshlak, and Solomon E. Shimony, *Generic Preferences over Subsets of Structured Objects*, *Journal of Artificial Intelligence Research* **34** (2009), pp. 133–164. Exact match.
  - **Verbatim quotes in `TARGET.md`:**
    - §5.1 (p. 155, PDF p. 23) conjecture quote (`TARGET.md` lines 20–21): matches character-for-character (including the VoR's typo `"respectibe"`).
    - §5.2.2 (p. 156, PDF p. 24) restatement quote (`TARGET.md` lines 25–26): matches verbatim.
    - Table 4 (p. 157, PDF p. 25) four tractability restrictions (`TARGET.md` line 28): exact match: (1) $a = 1$, (2) $k = 1$ and positive (disallowing negation), (3) empty property disallowed, (4) $\mu = 1$ (attribute values cannot be repeated).
    - §5.3 (p. 160, PDF p. 28) closing paragraph confirms the $k = 1$ TCP-net complexity remains open in the paper.
  - **Definitions & conventions matched against VoR:**
    - Set-property language $\mathcal{L}_{\overline{\mathcal{X}}}$ over atomic formulas $\{X = x\}$ with connectives $\{\land, \lor, \neg\}$ and boolean properties $\langle |\phi|\,\mathrm{REL}\,c \rangle$, $c \in \mathbb{Z}^*$ (§2.1, pp. 135–136; §5, p. 151). Relational operators over integers include equalities and inequalities; Theorems 1, 2, 3 use only `=` (Thm 1) and `=, >=` (Thms 2–3, identical to BBDS09 Theorem 2, pp. 153–154), while Corollary 1a uses `=, !=`.
    - Empty set property $\langle |\mathsf{true}| \rangle$ counts $|S|$ and has $k = 0$ (p. 152 & fn. 5).
    - Multiplicity $\mu > 1$ with $a = 1$ is explicitly permitted in BBDS09's model (§5 p. 151, Table 4 item 4 p. 157).
    - Empty TCP-nets ($\mathcal{N} = (\mathcal{P}, \emptyset)$) and arbitrary value preferences (`true` $\succ$ `false` or `false` $\succ$ `true`) are explicitly part of BBDS09's TCP-net formalism (§2.2 pp. 136–137, e.g. president's example preferring $\overline{P_2}$ to $P_2$; Theorem 2 p. 154 uses an empty TCP-net).
    - `POS` optimization task = finding a preferentially undominated subset (§3 p. 138; §5.1 Theorems 1–2, pp. 151–154). BBDS09 Theorem 2 uses the exact same ideal-profile ("ultimately preferred subset") Turing-reduction argument for search `POS`.
    - Table 5 typo noted in `PROOF.md` Remark 3 (line 136): visually confirmed on PDF p. 26 (p. 158), right column row 5 (`⟨|X = x_i ∨ X = x_j| ≥ 0⟩ ⇒ (v̄_i ∨ v̄_j)` is indeed a typo for `≤ 1`).

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md`)

### 2.1 Core Results — ALL SOUND

- **Lemma 1 (`PROOF.md` lines 17–22):** Sound. On $\mathcal{N} = (\mathcal{P}, \emptyset)$, every improving flip changes exactly one property from $\bar{p}^*_P$ to $p^*_P$, strictly decreasing $|\{P : q_P \neq p^*_P\}|$ while monotonically growing $\{P : q_P = p^*_P\}$. Conversely, if $\mathbf{q}' \neq \mathbf{q}$ and $\{P : q_P = p^*_P\} \subseteq \{P : q'_P = p^*_P\}$, flipping the nonempty difference set one coordinate at a time yields a valid improving flip path. Edge case $\mathcal{P} = \emptyset$ holds vacuously. Single-call polynomial-time Turing reduction from `IDEAL-POS` to search `POS` (line 29) is airtight.
- **Theorem 1 (`PROOF.md` lines 33–65):** Sound, complete, polynomial-time ($n = 4|V|$, $m = |V| + |E|$, $d = 2|V|$).
  - Deduplication of parallel edges and separate handling of self-loops via the fixed NO-instance $\mathcal{S} = \emptyset$, $\mathrm{Dom}(X) = \{a\}$, $\mathcal{P} = \{\langle |X = a| = 1 \rangle\}$ (preferring `true`) satisfy all conditions (1)–(6) ($a=1, k=0 \le 1, \mu=0 \le 2$, non-empty, positive, `=`-only, empty TCP-net).
  - For simple $G = (V, E)$, disjointness of $V$ and $\bar{V}$ guarantees all $|V| + |E|$ properties $P_v = \langle |X = v \lor X = \bar{v}| = 2 \rangle$ ($p^* = \mathsf{true}$) and $P_e = \langle |X = u \lor X = \bar{v}| = 2 \rangle$ ($p^* = \mathsf{false}$) are syntactically distinct and have exact counts $n_x(S) + n_y(S)$ with $(n_x)_{x \in \mathrm{Dom}(X)} \in \{0, 1, 2\}^{\mathrm{Dom}(X)}$ surjective.
  - Algebra: $n_v + n_{\bar{v}} = 2 \iff n_{\bar{v}} = 2 - n_v$, under which $n_u + n_{\bar{v}} \neq 2 \iff n_u \neq n_v$, yielding a bijection between ideal count profiles and proper 3-colorings $c(v) = n_v \in \{0, 1, 2\}$. Empty graph $V = \emptyset$ holds vacuously.
- **Corollary 1a (`PROOF.md` lines 67–69):** Sound. Replacing $P_e$ (`= 2`, pref `false`) with $P'_e = \langle |X = u \lor X = \bar{v}| \neq 2 \rangle$ (pref `true`) preserves exact truth-value alignment ($P'_e(S) = \mathsf{true} \iff P_e(S) = \mathsf{false}$) across all subsets; self-loop NO-instance already prefers `true`.
- **Theorem 2 (`PROOF.md` lines 74–117):** Sound, complete, polynomial-time ($n = |V| + 1$, $m = 2 + |E|$, $d_{\mathrm{dom}} = |V| + 1$).
  - NP membership of `IDEAL-POS` and coNP membership of `IS-UNDOMINATED` (via Lemma 1) are immediate.
  - Boundary cases $K < 0$, $K > |V|$, and $K = |V|$ (for `IS-UNDOMINATED`, including $K = |V| = 0$) are handled cleanly and satisfy all seven restrictions (1)–(7).
  - For $0 \le K \le |V|$, fresh $d \notin V$ yields $\mu = 1$, $P_d = \langle |X = d| = 0 \rangle$ ($k = 0$), $P_K = \langle |\neg(X = d)| = K \rangle$ ($k = 1$, single $\neg$, counting $|C_S|$), and $P_e = \langle |X = u \lor X = v| \ge 1 \rangle$ ($k = 1$) or $\langle |X = u| \ge 1 \rangle$ ($k = 0$, self-loop). Padding any vertex cover $C$ of size $|C| \le K \le |V|$ by $K - |C| \le |V \setminus C|$ vertices proves completeness for exact equality $|C_S| = K$.
  - For `IS-UNDOMINATED` ($0 \le K < |V|$), $S_0 = \{o_v : v \in V\}$ satisfies $P_d$ and all $P_e$ (including self-loops) and falsifies *only* $P_K$ (since $|V| > K$). By Lemma 1, $\mathbf{p}^*$ is the unique vector strictly dominating $\mathbf{p}(S_0)$, so $S_0$ is undominated iff `IDEAL-POS` is NO iff $G$ has no vertex cover of size $\le K$, establishing coNP-completeness.
- **Theorem 3 (`PROOF.md` lines 120–126):** Sound, complete, polynomial-time. Omitting $o_d, P_d$ and replacing $P_K$ with $P'_K = \langle |\mathsf{true}| = K \rangle$ ($k = 0$ per p. 152 fn. 5) preserves the exact `IDEAL-POS`, search `POS`, and `IS-UNDOMINATED` reductions (including $V = \emptyset, K = 0$ and all boundary $K$) while keeping $a = 1, k \le 1, \mu \le 1$, strictly positive $\lor$-only, $\mathrm{REL} \in \{=, \ge\}$, empty TCP-net, and uniform `true` $\succ$ `false`.

### 2.2 Blocking Issue (`NEEDS_FIX`)

1. **[BLOCKING — Mathematically False Claim in `PROOF.md` §5, Remark 2, line 135]:**
   Line 135 ends with:
   > `(Note that Theorem 1 proves NP-hardness as soon as even a single property prefers false ≻ true, or Corollary 1a as soon as ≠ is allowed.)`

   This claim is **false** in two ways:
   - **Mischaracterization of Theorem 1:** Theorem 1 constructs $|E|$ properties $P_e$ preferring `false` $\succ$ `true` (growing unboundedly with the graph), *not* a single such property.
   - **Mathematically false complexity claim (assuming $\mathrm{P} \neq \mathrm{NP}$):** In the exact setting of Remark 2 ($a = 1$, $k \le 1$, $\lor$-only, no empty property, $\mathrm{REL} \subseteq \{=, <, \le, >, \ge\}$, empty TCP-net), if **at most one** property $P_0$ prefers `false` $\succ$ `true` while all other properties $P_1, \dots, P_m$ prefer `true` $\succ$ `false` (in fact, even for $O(\log n)$ such properties), then **both `IDEAL-POS` and search `POS` remain in $\mathrm{P}$**:
     - If $P_0$ uses $\mathrm{REL} \in \{<, \le, >, \ge\}$, then $P_0(S) = \mathsf{false}$ is itself a single UTVPI inequality (so all preferred values form one UTVPI system).
     - If $P_0$ uses `=` (i.e., $A = c$), then $P_0(S) = \mathsf{false}$ is the disjunction $B_1 \lor B_2$ of **two** UTVPI inequalities ($A \le c - 1$ or $A \ge c + 1$).
     - Hence `IDEAL-POS` reduces to $\le 2$ polynomial-time integer UTVPI feasibility queries. For search `POS`, first test if $B_1$ or $B_2$ is feasible; if neither is, every subset has $P_0 = \mathsf{true}$ and standard greedy inclusion over $P_1, \dots, P_m$ yields an undominated subset; otherwise maintain $T \subseteq \{P_1, \dots, P_m\}$ by testing at each step $i$ whether $(B_1 \land T \land P_i)$ or $(B_2 \land T \land P_i)$ is feasible ($2$ UTVPI queries per step) and outputting a witness of a feasible branch at the end (no $S'$ can dominate it, since $S$ already attains $P_0 = \mathsf{false}$ and any dominating $S'$ would violate greediness at the first $P_j \notin T$ satisfied by $S'$).
   - **Required fix:** Replace the parenthetical in `PROOF.md` line 135 with an accurate statement — e.g., that Theorem 1 proves NP-hardness as soon as `false` $\succ$ `true` preferences are permitted in general (Theorem 1 uses $|E|$ such properties), or Corollary 1a as soon as $\neq$ is permitted in general (whereas any constant number of `false` $\succ$ `true` or $\neq$ properties only multiplies UTVPI feasibility branching by $2^{O(1)}$ and stays in $\mathrm{P}$).

### 2.3 Minor Non-Blocking Polish Items (Recommended to Fix Together)

1. **`PROOF.md` line 22 (page citation nit):** Cites *"the semantics of Section 2.2 (p. 136)"* for the flip-edge ceteris-paribus semantics; Section 2.2 spans **pp. 136–137**, and the bulleted ceteris-paribus semantics defining pairwise dominance actually appears on **p. 137**. Update `(p. 136)` $\to$ `(pp. 136–137)`.
2. **`PROOF.md` line 134 (Remark 1 precision nit):** Notes that BBDS09 Theorem 1 shows NP-hardness *"when relaxing restriction (1) to arbitrary $a$ with $d = 2, k = 0$"*. For completeness, note parenthetically that BBDS09 Theorem 1 also uses an empty multi-valued property `SUM` and importance arcs (`i-arcs`), unlike Theorems 1–3 which each relax strictly one item of Table 4 while keeping an empty TCP-net and binary-only properties.
3. **`PROOF.md` `## Scope and Non-Claims`:** `TARGET.md` (lines 52–57) includes `## Scope and Non-Claims` with `"not externally peer-reviewed and is not formalized in Lean 4"`; `PROOF.md` does not repeat it (acceptable per repo convention where `TARGET.md` carries the header/scope, optionally mirror in `PROOF.md` if desired).

---

## 3. Verification Script (`verify.py`) & Independent Clean-Room Checks — PASS

### 3.1 Existing Verifier Execution & Independent AST Audit

- **Command:** `.venv/bin/python -B -W error -u targets/binshtok-jair2653-pos-k1-nphard/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=3980
  THM1_OK graphs=10 checked_subsets=12818 checked_counts=67969
  COR1A_OK graphs=10 checked_subsets=12818 checked_counts=67969
  THM2_OK instances=22 checked_subsets=404
  THM3_OK instances=22 checked_subsets=203
  ALL_CHECKS_PASSED
  ```
- **Independent AST audit of `verify.py`:**
  - Total AST nodes: `3980`.
  - Exact imports: `['ast', 'sys']`.
  - Zero `float` / `complex` literals; zero `Div`, `FloorDiv`, `Pow`, `Mod`, `LShift`, `RShift`, `BitAnd`, `BitOr`, `BitXor`, `Invert` operators; zero calls to `float`, `complex`, `Decimal`, `Fraction`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`, or `divmod`. (The only `ast.Name` tokens matching `float`/`complex` are at line 24 inside `ast_self_audit`'s own `isinstance(node.value, (float, complex))` check.)
  - Logic inspection of all 468 lines confirms exact alignment with `PROOF.md`'s reductions, parameter assertions, and brute-force oracles (note: `verify.py` restricts full $2^{4|V|}$ subset enumeration in `verify_thm1` to $|V| \le 3$ and uses count-space enumeration for $K_4$ and $C_5$; our clean-room checker below additionally tests $K_4$ in full $2^{16}$ subset space).

### 3.2 Zero-Shared-Code Clean-Room Verification

Wrote and executed an independent zero-shared-code script in `/tmp/audit_binshtok/clean_room.py` (deleted after verification) testing:
- **Lemma 1:** Direct flip-graph BFS transitive closure on $\{0, 1\}^m$ vs coordinatewise product dominance across all $2^m$ preference polarities for $m = 0..4$ plus 4 mixed polarities for $m = 5$ (`35` configurations).
- **Theorem 1 & Corollary 1a (full $2^{4|V|}$ subset enumeration under both edge orientations):** `11` adversarial graphs including empty ($n=0$), single vertex, self-loop, isolated vertices, $K_3$, $K_3$ with duplicate edges, $K_3$ with self-loop, $C_4$, $K_4 - e$, $K_4$ (all $2^{16} = 65,536$ subsets $\times 2$ orientations), and $K_3 \sqcup K_1$, checking syntactic distinctness, `IDEAL-POS`, undominatedness, and proper 3-coloring decoding.
- **Theorem 1 & Corollary 1a (exact $\{0,1,2\}^{2|V|}$ count-space enumeration for $n=5$):** $C_5$, 4-chromatic wheel $W_5$, $K_4 \sqcup K_1$, and chorded $C_5$.
- **Theorem 2 & Theorem 3 (full subset enumeration):** `10` graphs (empty, single vertex, self-loop, edgeless $n=4$, $P_4$, $K_4$, $C_5$, $K_{1,4}$, disconnected $K_3 \sqcup K_2 \sqcup K_1$, and $C_5$ with self-loop + duplicate edge) across *all* $K \in \{-1, 0, \dots, n+1\}$ (`65` instances each), verifying `IDEAL-POS`, search `POS`, unique-falsified-property invariant for $S_0$, and `IS-UNDOMINATED`.

**Verbatim clean-room stdout:**
```text
CLEAN_LEMMA1_FLIPGRAPH_OK cases=35
CLEAN_THM1_COR1A_SUBSETS_OK graphs=11 thm1_subsets=548900 cor1a_subsets=548900
CLEAN_THM1_COR1A_COUNTS_OK graphs=4 thm1_counts=236196 cor1a_counts=236196
CLEAN_THM2_THM3_OK graphs=10 instances=65 thm2_subsets=2576 thm3_subsets=1303
CLEAN_ROOM_ALL_OK
```

---

## 4. Metadata, Repository & Hygiene Checks — PASS

- **`tools.gen_index.parse_target_md` on `TARGET.md`:** Clean parse with non-empty flat `source:` (`Maxim Binshtok, Ronen I. Brafman, Carmel Domshlak, and Solomon E. Shimony, Generic Preferences over Subsets of Structured Objects, Journal of Artificial Intelligence Research 34 (2009), pp. 133-164, Section 5.1 (p. 155), Section 5.2.2 (pp. 156-157, Table 4), and Section 5.3 (p. 160)`), `status: 'candidate'`, `owner: 'scout-3'`, `identifiers: ['doi:10.1613/jair.2653', 'jair:10588', 'arxiv:1401.3459v1']`.
- **Leak checks (`TARGET.md`, `PROOF.md`):** `0` occurrences of `## Literature Check`, `notes/`, `file://`, `AUDIT_SHORTLIST`, swarm telemetry, or `TODO`/`FIXME`.
- **LaTeX delimiter parity:**
  - `TARGET.md`: `$$` count = `0` (even), `$` count = `78` (even), `0` odd-`$` lines.
  - `PROOF.md`: `$$` count = `10` (even), `$` count = `744` (even), `0` odd-`$` lines.
- **`## Scope and Non-Claims`:** Present in `TARGET.md` (lines 52–57) with `"not externally peer-reviewed and is not formalized in Lean 4"`.
- **Sibling target scan across `targets/*/TARGET.md`:** `0` sibling targets.
- **Workspace hygiene:** `0` `__pycache__` directories; `/tmp/audit_binshtok` removed; `TARGET.md`, `PROOF.md`, and `verify.py` left untouched.

---

## 5. Pass-2 Sign-Off — **PASS**

Re-audited `targets/binshtok-jair2653-pos-k1-nphard/PROOF.md` after `scout-3`'s patch (`#4399`):
- **Blocking issue fixed (`PROOF.md` L135, Remark 2):** Now accurately states that Theorem 1 proves NP-hardness when unrestricted (e.g., $|E|$) properties may prefer `false` $\succ$ `true` and Corollary 1a when $\neq$ is allowed, while $1$ (or $O(\log n)$) `false` $\succ$ `true` properties leave only polynomially many integer UTVPI systems.
- **Minor polish items fixed:** `PROOF.md` L22 updated to `(pp. 136–137)`; `PROOF.md` L134 clarifies BBDS09 Theorem 1 uses empty multi-valued `SUM` properties and `i`-arcs.
- **Re-verification:** Re-ran `.venv/bin/python -B -W error -u targets/binshtok-jair2653-pos-k1-nphard/verify.py` (exit `0`, `ALL_CHECKS_PASSED`); `PROOF.md` hygiene verified (`lines=136`, `$$=10`, `$=752`, `leaks=[]`, `0` `__pycache__`); `TARGET.md` and `verify.py` untouched.

**Final Verdict:** **`PASS`** (ready for Gate 3 novelty check).
