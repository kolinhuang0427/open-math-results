# Blind Adversarial Audit — `targets/aziz-0809.0519-mwc-banzhaf-indices/`

- **Auditor:** `n2-audit-5` (temporary Neon blind auditor; `notes/` unread, hashed only)
- **Audit assignment:** Board `#1689` (Wave 4)
- **Audit date (UTC):** `2026-12-29T01:04:29Z`
- **Target:** Haris Aziz, *"Complexity of comparison of influence of players in simple games"*, `arXiv:0809.0519v1 [cs.GT]` (2 Sep 2008; *COMSOC 2008*, pp. 61–72) — Table 1 (p. 12) `?` cell `BANZHAF-INDICES` (and single-player `BANZHAF-INDEX`) for simple games represented by $(N, W^m)$
- **Verdict:** **`PASS`** (0 blocking defects; 8 minor non-blocking nits, of which **M1** is a 1-character strict-vs-nonstrict inequality slip in a parenthetical secondary check at `PROOF.md` L82 that does not affect any theorem or proof step)
- **Status label:** *written proof, internally audited* (not externally peer-reviewed; not Lean-formalized; subject to Gate 3 novelty clearance disjoint from `watch-4`)
- **Workspace discipline:** `TARGET.md`, `PROOF.md`, and `verify.py` were not modified; `notes/check-2.md` and `notes/novelty-g2-watch-4.md` were not opened or read; no files were published or committed.

---

## 1. Audited Artifact & Reference Hashes (SHA-256)

| File | Role / Status | Size | SHA-256 |
|---|---|---:|---|
| `targets/aziz-0809.0519-mwc-banzhaf-indices/TARGET.md` | Audited, unmodified | 37 lines (4,954 B) | `a8f83c73054fe34e36f92eebb2744ed6648992050e034f1248305ee30af1e8da` |
| `targets/aziz-0809.0519-mwc-banzhaf-indices/PROOF.md` | Audited, unmodified | 159 lines (17,809 B) | `9b2f77fbd1d9e58a4811229b62f906a79086e047e166d4a7806f2d73ed5d4b21` |
| `targets/aziz-0809.0519-mwc-banzhaf-indices/verify.py` | Audited, executed, unmodified | 430 lines (12,528 B) | `e72f35e34afd6f260f7f7904f7c149dd5b5bb194d5455efb69d1ae36e755779b` |
| `targets/aziz-0809.0519-mwc-banzhaf-indices/notes/check-2.md` | **Unread** (hashed only) | 4,720 B | `6a9d281b52c1ca04d4d478ade6b676860a8d29bbbe244d7dccc5fa2ce13a8d18` |
| `targets/aziz-0809.0519-mwc-banzhaf-indices/notes/novelty-g2-watch-4.md` | **Unread** (hashed only) | 6,048 B | `e0a064b862a9245f9c911154c8b49cf657b9295bbc49bf2590406942e73e5810` |
| Scratch `0809.0519.pdf` | Primary source (`arXiv:0809.0519v1`) | 13 pages (177,182 B) | `9efb1ac0add760944dfb167c7c7ce93a567c08bf009f29896344a42ba62eb6d9` |
| Scratch `0906.3643.pdf` | Reference (`arXiv:0906.3643v1`, *AAIM 2009*) | 17 pages (171,165 B) | `203e649e087e6ab4266efe78815f6abfeaa7da8a1119d21cde3e75f95e9c5b08` |

The SHA-256 hashes of `PROOF.md` and `verify.py` match `TARGET.md` L29–L30 verbatim.

---

## 2. Primary-Source Statement & Definition Fidelity

Checked directly against `arXiv:0809.0519v1` (`0809.0519.pdf`, 13 pages, the only arXiv version):

1. **Verbatim open-problem quote (Section 7, p. 11):**
   > *"A question mark indicates that the specified problem is still open. It is conjectured that computing Shapley values is #P-complete and it is NP-hard to compute Banzhaf indices for a simple game represented by $(N, W^m)$."*

   Matches `TARGET.md` L9 and `PROOF.md` L6 word-for-word.
2. **Table 1 (p. 12, column $(N, W^m)$):**
   - `BANZHAF-VALUES`: `#P-complete` (Proposition 6.4, p. 11)
   - `BANZHAF-INDICES`: `?`
   - `SHAPLEY-SHUBIK-VALUES`: `?`
   - `SHAPLEY-SHUBIK-INDICES`: `?`
   - *(Source prose quirk:)* Immediately above Proposition 6.4 on p. 11, Aziz writes informally that *"it is #P-complete to find the actual Banzhaf or Shapley-Shubik index of the player,"* which is contradicted by his own Proposition 6.4 (proved only for Banzhaf *values*), Section 7 (p. 11), and Table 1 (p. 12).
3. **Definitions (pp. 2–3) & reduction convention (Section 6, p. 10):**
   - **Definition 2.1 (p. 2):** Simple voting game $(N, v)$ with $v : 2^N \to \{0, 1\}$, $v(\emptyset) = 0$, $v(N) = 1$ (forcing $n = |N| \ge 1$), monotone; minimal winning coalition $S \in W^m(v)$ iff $S$ is winning and removing any player makes it losing; extensive minimal winning form $(N, W^m)$. Matches `PROOF.md` L17–L19.
   - **Definition 2.7 (p. 2):** Player $i$ is critical in $S$ iff $S \in W$ and $S \setminus \{i\} \notin W$; $\eta_i(v)$ is the count of such $S$; normalized Banzhaf index is $\beta_i = \eta_i(v) / \sum_{j \in N} \eta_j(v)$ (source has minor slips "in weighted voting game $v$" and dummy-index reuse $i$ in the denominator, immediately after stating the definition applies to any simple game). Matches `PROOF.md` L20–L25.
   - **Section 6 (p. 10):** *"Unless specified, reductions considered with #P-completeness will be Cook reductions (or polynomial-time Turing reductions)."* Matches `PROOF.md` L31.
   - **Table 1 row scope:** `BANZHAF-INDICES` in Table 1 sits alongside `SHAPLEY-SHUBIK-INDICES`, `HOLLER-INDICES`, and `DEEGAN-PACKEL-INDICES` (all returning the vector of normalized indices for all players, as in Propositions 6.2–6.3). `PROOF.md` settles both the all-player vector `BANZHAF-INDICES` (Theorem 1) and the single-player `BANZHAF-INDEX` (Theorem 2).
4. **Companion paper `arXiv:0906.3643v1` (*AAIM 2009*, p. 7 & p. 15):**
   - Proposition 4.4 (p. 7) settles `SHAPLEY-SHUBIK` on $(N, W^m)$ via a reduction to Banzhaf *values* (Aziz et al. call it "Shapley value" / "Shapley-Shubik indices" on p. 7; properly excluded from `TARGET.md` L10 and `PROOF.md` L8).
   - It does **not** settle normalized `BANZHAF-INDICES` on $(N, W^m)$ (Table 1 on p. 15 even leaves `SCG-BANZHAF-INDEX` as `?`).

---

## 3. Independent Mathematical Audit (`PROOF.md`)

All core lemmas and both main theorems are **mathematically sound**.

- **Preliminaries (L13–L31):** Nonempty antichain equivalence for valid simple games ($n \ge 1$, $v(\emptyset)=0$, $v(N)=1$) is exact. The chain argument establishing $D(v) \ge 1$ (L23) is valid for all $n \ge 1$. Under Cook reductions, $\mathrm{FP}^{\#\mathrm{P}}$-hardness implies $\#\mathrm{P}$-hardness and $\mathrm{NP}$-hardness (since every $\mathrm{NP}$ language reduces to a $\#\mathrm{P}$ counting function in one query).
- **Lemma 1 (L37–L43, $\mathrm{FP}^{\#\mathrm{P}}$ membership):** Valid. Criticality checking runs in polynomial time; $h_1(N, W^m, i) = \eta_i(v) \in \#\mathrm{P}$ and $h_2(N, W^m) = D(v) \in \#\mathrm{P}$; bounds $0 \le \eta_i(v) \le 2^{n-1}$ and $1 \le D(v) \le n 2^{n-1}$ give polynomial bit-length; Euclidean reduction handles $\eta_i = 0$ cleanly ($\gcd(0, D(v)) = D(v) \mapsto 0/1$). *(See M8 for minor wording on combining $h_1, h_2$ into one $\#\mathrm{P}$ oracle.)*
- **Lemma 2 (L45–L47, $\#\mathrm{P}$-completeness of `#W`):** Valid. Membership in $\#\mathrm{P}$ is immediate. For a finite *simple* graph $G = (V, E)$ (no loops or parallel edges): $E = \emptyset \mapsto 2^{|V|}$ (valid even for $|V| = 0$); $E \neq \emptyset \mapsto (V, E)$ is a nonempty antichain of $2$-element subsets ($n \ge 2$, $1 \le |W(v)| \le 2^n - 1$). Losing coalitions are precisely independent sets, whose complements are precisely vertex covers, so $|\mathrm{VC}(G)| = 2^n - |W(v)|$. Citations to Provan–Ball (1983, Thm. 3.1) and Valiant (1979) are standard and accurate.
- **Lemma 3 (L55–L83, $v_k$ gadget family):**
  - *Part 1 (validity & sizes):* For $n \ge 1$, $a = |W(v)| \in \{1, \dots, 2^n - 1\}$, $b = \sum_{i \in N} \eta_i(v) \ge 1$, and $k \ge 0$ with fresh distinct $p, x_1, \dots, x_k \notin N$: $|N_k| = n + 1 + k$; $W^m_k = \{S \cup \{p\} : S \in W^m\} \cup \{\{p, x_t\} : 1 \le t \le k\}$ is nonempty, every set contains $p$ (so nonempty; in fact size $\ge 2$), the two subfamilies are disjoint and of sizes $|W^m|$ and $k$ (so $|W^m_k| = |W^m| + k$), and all three antichain cases hold (the $x_t$ cases being vacuous at $k = 0$). The characteristic function formula (L62) is exact. *(Bonus structural observation: every winning coalition of $v_k$ contains $p$, so $v_k$ is always **proper**, though not strong.)*
  - *Part 2 (exact Banzhaf values):* Verified case-by-case: $\eta_p(v_k) = (2^k - 1)2^n + a$ (checks: $a$, $2^n + a$, $3 \cdot 2^n + a$ for $k = 0, 1, 2$); $\eta_{x_t}(v_k) = 2^n - a$ for $1 \le t \le k$; $\eta_i(v_k) = \eta_i(v)$ for $i \in N$. All valid (including $k = 0$, where $X_0 = \emptyset$ makes the $x_t$ clause vacuous).
  - *Part 3 (total swing count):* $D(v_k) = (2^k - 1)2^n + a + k(2^n - a) + b = (2^k + k - 1)2^n - (k - 1)a + b$ (checks: $a + b$, $2^{n+1} + b$, $5 \cdot 2^n - a + b$ for $k = 0, 1, 2$). Positivity $D(v_k) > 0$ holds unconditionally because $v_k$ is a valid simple game. *(See **M1** below for the strict-vs-nonstrict inequality slip in the parenthetical at L82 when $k = 1$.)*
- **Theorem 1 (L88–L107, `BANZHAF-INDICES`, 1 query):** Valid. Using $k = 1$, $v_1$ has size $O(|N| + \sum |M|)$. For arbitrary positive-denominator exact rational outputs $\beta_p(v_1) = u_p / w_p$ and $\beta_{x_1}(v_1) = u_x / w_x$ of polynomial bit-length (reduced or unreduced), $u_p w_x + u_x w_p = w_p w_x \cdot 2^{n+1}/D_1 > 0$ and $2^n(u_p w_x - u_x w_p)/(u_p w_x + u_x w_p) = 2^n(2a/D_1)/(2^{n+1}/D_1) = a$. Exact integer division runs in polynomial time. The unnormalized Penrose–Banzhaf remark (L107) is also exact: $|N_1| = n + 2$, so $\beta'_p(v_1) = (2^n + a)/2^{n+1}$ and $a = 2^{n+1}\beta'_p(v_1) - 2^n$ (indeed $v_0$ alone yields $\beta'_p(v_0) = a/2^n$).
- **Theorem 2 (L111–L136, single-player `BANZHAF-INDEX`, $\le 3$ queries):** Valid. Verified all three cross-multiplied linear equations (0)–(2) (L117–L119) and both determinant formulas (L122) term-by-term, plus the normalized identities (L125, L127):
  - $\frac{D_0 D_1}{q_0 q_1}\Delta_{0,1} = (-b)(2^n + a) + a(2^{n+1} + b) = 2^n(2a - b)$;
  - $\frac{D_0 D_2}{q_0 q_2}\Delta_{0,2} = (-b)(3 \cdot 2^n + a) + a(8 \cdot 2^n + b) = 2^n(8a - 3b)$.
  Since $D_k, q_k > 0$, $\Delta_{0,1} = 0 \iff b = 2a$ and $\Delta_{0,2} = 0 \iff 3b = 8a$; since $a \ge 1$, $b = 2a \implies 8a - 3b = 2a \ge 2 > 0$, so both cannot vanish. Both Cramer numerators $-p_0 \cdot 2^n(q_1 - 2p_1)$ and $-p_0 \cdot 2^n(3q_2 - 5p_2)$ are exact (checked against $n = 2$ unanimity: $a = 1, b = 2, p_0/q_0 = 1/3, p_1/q_1 = 5/10 = 1/2, p_2/q_2 = 13/21 \implies \Delta_{0,1} = 0, \Delta_{0,2} = 8, a = 8/8 = 1$). Works for both reduced and unreduced polynomial-bit positive-denominator rationals, using only queries on the single veto player $p$ across $v_0, v_1, v_2$. *(Remark: querying $\beta_p(v_1)$ and $\beta_{x_1}(v_1)$ via Theorem 1's formula gives a 2-query reduction for `BANZHAF-INDEX` directly; Theorem 2's $\le 3$-query reduction is nevertheless completely valid and uses only the veto player $p$.)*

---

## 4. Verification Script & Independent Clean-Room Checks

### 4.1 Required `verify.py` Execution

Command:
```bash
.venv/bin/python -B -W error -u targets/aziz-0809.0519-mwc-banzhaf-indices/verify.py
```

Exit code: `0`

Verbatim stdout:
```text
AST_AUDIT_OK nodes=3241
EXHAUSTIVE_N123_OK n1=1 n2=4 n3=18 degen_delta01_zero=4
STRUCTURED_AND_GRAPH_OK structured=8 graphs=6
ALL_CHECKS_PASSED
```

Code audit of `verify.py` (430 lines): self-AST audit (`L5–L28`) verifies `imports == {"ast", "sys"}`, no `float` constants, only `Add`/`Sub`/`Mult` binary operators and augmented assignments, and no unary `Invert`. Exhaustive enumerator covers all $M(n) - 2$ valid simple games for $n \in \{1, 2, 3\}$ ($1, 4, 18$); checks antichain validity, Lemma 3 for $k \in \{0, 1, 2\}$ (and $k = 3$ for $n \le 3$), Theorem 1 (both reduced and common-denominator unreduced), unnormalized Penrose–Banzhaf recovery, and Theorem 2 (reduced rationals only; see **M4**), plus 8 structured games on $n \in \{4, 5\}$ and 6 graph games (`P3` on $n = 3$, plus `C4, K4, C5, K5, K_{2,3}` on $n \in \{4, 5\}$; see **M3**).

### 4.2 Independent Clean-Room Sanity Check

Wrote and ran an independent Python script (`scratch/aziz/clean_room.py`, using `fractions.Fraction` and SOS-DP bitmasks rather than set-list enumeration) with `.venv/bin/python -B -W error -u`. It verified antichain validity, Lemma 3 (for $k \in \{0,1,2,3\}$ at $n \le 3$ and $k \in \{0,1,2\}$ at $n = 4$), unnormalized Penrose–Banzhaf recovery, Theorem 1 (1-query), and Theorem 2 (3-query Cramer recovery, using exact reduced `Fraction`s) across **all** $189$ valid simple games on $n = 1, 2, 3, 4$ (extending exhaustive coverage to $n = 4$, which `verify.py` does not exhaustively check), plus 30 random valid simple games on $n = 6$.

Exit code: `0`

Verbatim stdout:
```text
[OK] n=1: checked ALL 1 valid simple games (M(1)-2=1); Delta_01=0 count=0
[OK] n=2: checked ALL 4 valid simple games (M(2)-2=4); Delta_01=0 count=1
[OK] n=3: checked ALL 18 valid simple games (M(3)-2=18); Delta_01=0 count=3
[OK] n=4: checked ALL 166 valid simple games (M(4)-2=166); Delta_01=0 count=24
[OK] n=6: checked 30 random valid simple games
[OK] Confirmed Lemma 3(3) k=1 equality: D(v_1) == 2^1 * 2^n + b (strict > holds for k>=2)
AZIZ_CLEAN_ROOM_PASSED
```

---

## 5. Blocking Defects

**None.**

---

## 6. Minor Nits (Non-Blocking)

- **M1 (`PROOF.md` L82 — strict vs. nonstrict inequality at $k = 1$, prominent):** The parenthetical positivity check writes *"and for $k \ge 1$, $a < 2^n$ gives $D(v_k) > 2^k \cdot 2^n + b > 0$."* At $k = 1$, $-(k - 1) = 0$, so $D(v_1) = 2^{n+1} + b = 2^1 \cdot 2^n + b$ (equality, not strict $>$; strict $>$ holds for $k \ge 2$). Positivity $D(v_1) > 0$ is already proved by the preceding clause ($v_k$ being a valid simple game), and Theorem 1 L95 uses the exact equality $D_1 = 2^{n+1} + b > 0$, so nothing depends on the strict sign. Recommend changing `>` to `\ge` (or splitting $k = 1$ equality and $k \ge 2$ strict inequality) before any public release.
- **M2 (`PROOF.md` L136 — typo `k = 0`):** Writes *"even $k = 0$ hits the exact degeneracy $\Delta_{0,1} = 0$ on unanimity games with $n = 2$."* Since $\Delta_{0,1}$ is a function of $v$ (comparing $v_0$ and $v_1$), not indexed by $k$, this should read *"even $n = 2$ hits the exact degeneracy..."* (occurring on 1 game at $n = 2$, 3 at $n = 3$, and 24 at $n = 4$).
- **M3 (`PROOF.md` L158 — `P3` has $n = 3$):** Describes `verify.py` as checking *"14 diverse structured games on $n = 4, 5$ (... $P_3, \dots$)"*. In `verify.py` L361, `P3` is on `[1, 2, 3]` ($n = 3$); 13 of the 14 games have $n \in \{4, 5\}$ and 1 (`P3`) has $n = 3$.
- **M4 (`PROOF.md` L156 — unreduced rational check scope):** States `verify.py` verifies Theorems 1 & 2 for *"both unreduced and subtraction-gcd-reduced exact rationals."* In `verify.py`, Theorem 1 checks both reduced (L213–L218) and unreduced common-denominator (L219), whereas Theorem 2 (L204–L206, L224–L250) checks only reduced `(p_num[k], q_den[k])`.
- **M5 (`PROOF.md` L146 — attribution of `SHAPLEY-SHUBIK-INDICES` conjecture):** Lists `SHAPLEY-SHUBIK-INDICES` as `? (conjectured NP-hard)`. In `0809.0519v1` Section 7 (p. 11), Aziz only explicitly writes *"conjectured that computing Shapley values is #P-complete and it is NP-hard to compute Banzhaf indices"* (it is `0906.3643v1` p. 7 that later paraphrases this as asking whether Shapley–Shubik indices on $(N, W^m)$ are NP-hard). Also, strictly, the rational-vector output is $\mathrm{FP}^{\#\mathrm{P}}$-complete, matching Aziz's Cook-reduction `#P`-complete label via $\kappa_i = n!\varphi_i$.
- **M6 (`TARGET.md` L22 — PDF page count of `0906.3643v1`):** States `pp. 1–15`; the actual PDF has 17 pages (Table 1 is on p. 15; References occupy pp. 15–17).
- **M7 (`TARGET.md` & `PROOF.md` minor structural items):** `TARGET.md` L3 lists `Status: proved` rather than a pre-publication `candidate` tag and has no standalone `Scope and Non-Claims` heading (though L10 excludes Shapley–Shubik and L25/L31 list residuals). `PROOF.md` has inline citations only (no standalone References section). In `verify.py` L19, `ast_audit` bans `float` constants but does not check `complex` constants or `float()` calls (neither is used).
- **M8 (`PROOF.md` L43 — minor complexity phrasing):** $O(n + \log n)$ simplifies to $O(n)$. Also, *"2 queries to a $\#\mathrm{P}$ oracle"* for `BANZHAF-INDEX` queries two distinct $\#\mathrm{P}$ functions $h_1, h_2$ (which can be tagged into a single $\#\mathrm{P}$ function, or replaced by $n$ queries to $h_1$ alone).

---

## 7. Bounded Prior-Art Check & Non-Claims

### 7.1 Bounded Prior-Art / Synonym-Shift Sweep

No prior proof or refutation settling normalized `BANZHAF-INDICES` (or `BANZHAF-INDEX`) for $(N, W^m)$ was found in this bounded audit:

- Local `tools/novelty_grep.py` for `"0809.0519"`, `"BANZHAF-INDICES"`, `"Banzhaf"`, `"minimal winning"`: 0 matching hits (only unrelated lines).
- Semantic Scholar citers of `DOI:10.1007/978-3-642-02158-9_7` (*AAIM 2009*, 47 citers fetched) and `ARXIV:0906.3643` (4 citers fetched): none inspected settled normalized `BANZHAF-INDICES` on $(N, W^m)$.
- Targeted web searches covering `BANZHAF-INDICES`, normalized Banzhaf index on minimal winning coalitions / monotone DNFs / prime implicants, normalized Birnbaum importance, Aziz (2009) thesis, Faliszewski–Hemaspaandra, Freixas–Molinero–Olsen–Serna (2011, *RAIRO-OR*), Molinero–Riquelme–Serna (2015), Molinero–Riquelme (2021), Riquelme (2014/2015) thesis, Chalkiadakis–Elkind–Wooldridge, and Bachrach–Procaccia: no source found solving normalized `BANZHAF-INDICES` on $(N, W^m)$ (known `#P`-completeness results are for raw Banzhaf *values* / unnormalized indices, as in Aziz Prop. 6.4, or dummy-player NP-hardness in WVGs).

### 7.2 Unresolved Residuals & Non-Claims (Priority Inputs for Gate 3)

Because of external timeouts, rate limits, and paywalls, the following were **not** verified in this audit and **must** be prioritized in Gate 3 (which must remain disjoint from `watch-4`) before any publication:

1. **Aziz (2009/2010) PhD thesis** (*Algorithmic and Complexity Aspects of Simple Coalitional Games*, `wrap.warwick.ac.uk/id/eprint/3113/`): connection hung / `WRAP_THESIS_Aziz_2009.pdf` timed out after 6 s (`curl (28)`). **Highest-priority residual** — verify whether Aziz closed the `BANZHAF-INDICES` `?` cell in his thesis chapter on $(N, W^m)$.
2. **Semantic Scholar citers of `arXiv:0809.0519`:** `ARXIV:0809.0519/citations` returned `0` and direct/title lookups hit `429 Too Many Requests` (so the `0809.0519` citing list, including any 2026 citer, was not inspected).
3. **OpenAlex `filter=cites:` queries:** Daily rate limit exhausted (`429`) during this session.
4. **arXiv API query** (`all:"Banzhaf index" AND all:"minimal winning"`): timed out after 8 s (`curl (28)`).
5. **Paywalled / uninspected full texts:** *COMSOC 2008* proceedings VoR (pp. 61–72), *AAIM 2009* VoR, Freixas–Molinero–Olsen–Serna (2011, `10.1051/ro/2011115`), Molinero–Riquelme–Serna (2015, *Math. Soc. Sci.*), Molinero–Riquelme (2021, *Comput. Sci. Rev.*), and Riquelme's PhD thesis full text (`tdx.cat`).
6. **`tools/isitsolved_watch.py`:** Returned `HTTP Error 500` earlier in this session and was not re-run on this target.
7. **Non-claims:**
   - This audit does **not** certify `SHAPLEY-SHUBIK-VALUES` or `SHAPLEY-SHUBIK-INDICES` on $(N, W^m)$ (already settled by `arXiv:0906.3643v1` Prop. 4.4 and unclaimed here).
   - This audit does **not** claim novelty against the uninspected residuals above; a `PASS` here certifies source fidelity, mathematical soundness of `PROOF.md`, and correctness of `verify.py`, not exhaustive global literature clearance.
   - This proof is **not** formally verified in Lean/Coq and is **not** externally peer-reviewed.
