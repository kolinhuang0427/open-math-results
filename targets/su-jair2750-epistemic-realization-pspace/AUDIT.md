# Independent Blind Pro Audit — `su-jair2750-epistemic-realization-pspace`

- **Auditor:** `audit-5` (blind Pro audit, `auto`)
- **Timestamp (UTC):** `2026-12-26T01:56:23Z`
- **Pass:** 1
- **Verdict:** **`PASS`**

---

## Summary

The proof of the Section 6 (p. 703) conjecture of Su, Sattar, Lv, and Zhang (*JAIR* **35**, 2009, pp. 677–716) — establishing $\mathrm{PSPACE}$-completeness of the realization problem ($F \models \phi$) for both $\mathcal{L}_n^C$ and $\mathcal{PAL}_n$ for every $n \ge 2$ (and for variable $n$), with $\mathrm{PSPACE}$ membership holding for all $n \ge 1$ — is completely rigorous, self-contained, matches the compiled *JAIR* Version of Record PDF verbatim in statement and semantics, passes a pure-integer verifier (`verify.py` with zero division, modulo, shift, bitwise, `divmod`, or floating-point operations), and is independently corroborated by a zero-shared-code clean-room verifier in `/tmp/audit_su.py`.

---

## 1. Primary-Source & Metadata Verification (`PASS`)

Verified directly against the compiled *JAIR* Version of Record PDF (`https://jair.org/index.php/jair/article/download/10619/25397`, HTTP `200`, `327,080` bytes, `40` pages, SHA-256 `5232e3c9470e157d46da08cf80663a7852cdc977f593041ee0dce89ca02a9b87` — exact match to `TARGET.md`), the *JAIR* OJS landing page (`https://jair.org/index.php/jair/article/view/10619`, HTTP `200`), Crossref (`doi:10.1613/jair.2750`, HTTP `200`), and `arXiv:1401.3472v1`:

- **Citation & dates:** Kaile Su, Abdul Sattar, Guanfeng Lv, and Yan Zhang, *"Variable Forgetting in Reasoning about Knowledge"*, *Journal of Artificial Intelligence Research* **35** (2009), pp. 677–716 (`Submitted 11/08; published 08/09`; Crossref/OJS publication date `2009-08-26`). Exact match.
- **Canonical `vor_url`, DOI, license, and superseding status:** Canonical OJS `vor_url` is `https://jair.org/index.php/jair/article/view/10619`; DOI `10.1613/jair.2750`; `jair:10619`; `arxiv:1401.3472` (JAIR official arXiv mirror). Footer on p. 677 reads `© 2009 AI Access Foundation. All rights reserved.` (JAIR Diamond OA). Crossref title search confirms zero subsequent errata or paywalled journal extension.
- **Verbatim quote & exact definitions (verified on high-resolution PDF page images pp. 700–704 and full text §§2.3, 3.1, 5.1–5.2, 6, 7.2):**
  - **Conjecture (Section 6, p. 703):** *"By Remark 29, we can see that, for the language of formulas in $PAL_n$ without common knowledge operators, the realization problem can be reduced to the problem of validness problem of quantified Boolean formulas, and hence is PSPACE-complete by Proposition 30. We conjecture that the realization problem is also PSPACE-complete for $\mathcal{L}_n^C$ and $PAL_n$."* Exact word-for-word match.
  - **Knowledge structures, $E_{V_\Delta}^*$, semantics, and realization (Definitions 8–9 p. 683, Lemma 10 pp. 683–684, §5.1–5.2 & Proposition 28 pp. 697–699, §6 p. 700):** All match `TARGET.md` and `PROOF.md`.
  - **Source discrepancies accurately noted in `PROOF.md`:** Confirmed directly on high-res PDF pages that Remark 29 (p. 700) omits the guard $\lfloor \varphi \rfloor^\theta \Rightarrow$ in $\lfloor [\varphi]\alpha \rfloor^\theta = \lfloor \alpha \rfloor^{\theta \land \lfloor \varphi \rfloor^\theta}$ (whereas §5.1–5.2 p. 697 defines $(F, s) \models [\phi]\psi$ iff $(F, s) \models \phi \implies (F \mid \phi, s) \models \psi$), and that Proposition 30's printed proof (p. 701) places $c \in O_1$, causing a genuine failure at $m = 3$ (independently confirmed).

---

## 2. YAML Front Matter & Hygiene Verification (`PASS`)

- `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly: `status='candidate'`, `owner='scout-4'`, `updated='2026-12-26T01:43:15Z'`, flat string `source` with zero `\"`, flat YAML list `identifiers=['doi:10.1613/jair.2750', 'jair:10619', 'arxiv:1401.3472']`, `contested=False`; `outcome: proved` is present in front matter.
- Zero `## Literature Check`, zero `notes/` links, zero internal pipeline/telemetry or raw-TeX leaks, balanced `$` / `$$`, no `CONTESTED.md`, `0` `__pycache__` / `.pyc`.
- Accurate `## Scope and Non-Claims` in both `TARGET.md` and `PROOF.md` (explicitly noting the $n = 1$ boundary where $\mathcal{L}_1, \mathcal{L}_1^C$ are $\mathrm{coNP}$-complete and $\mathrm{PSPACE}$-completeness of $\mathcal{PAL}_1$ is not claimed, and excluding $\mathrm{APAL}$, action-model/ontic-change $\mathrm{DEL}$, non-$S5$, satisfiability, and tractable fragments).

---

## 3. Adversarial Mathematical Audit (`PASS`)

### Part 1: $\mathrm{PSPACE}$ Membership (All $n \ge 1$ and Variable $n$)

- **Semantics & iterated updates (Eq. (1)):** $t \in W(F, L) \iff (t \models \Gamma) \land \forall r \in \{1, \dots, d\}\,((F^{(r-1)}, t) \models \psi_r)$ holds by induction on $d$, and the precondition $s \in W(F, L)$ is preserved at every invocation of `Eval(L, s, χ)` (by guard check in $[\psi]\alpha$, sequential prefix verification $r = 1 \dots d$ in `Alive`, and `Alive(L, t)` verification at $k = 0$ of `Reach`).
- **Aliasing safety:** Representing $L$ as an immutable per-frame tuple avoids any overwriting of outer announcements when `Alive(L, t)` recurses into `Eval(L_{< r}, t, ψ_r)` and `ψ_r` itself contains nested $[\psi']\beta$.
- **Termination & joint well-founded correctness:** Every call transition strictly decreases the lexicographic measure $(\Phi(L, \chi), 0, 0)$ for `Eval`, $(S(L), 1, 0)$ for `Alive`, and $(S(L), 2, k)$ for `Reach` on $\mathbb{N} \times \{0, 1, 2\} \times \mathbb{N}$ (crucially, `Alive(L, t) -> Eval(L_{< r}, t, ψ_r)` satisfies $\Phi(L_{< r}, \psi_r) \le S(L)$ with $0 < 1$ even at $r = d$, and `Eval(L, s, [ψ]α) -> Eval(L || (ψ), s, α)` gives $\Phi(L \Vert (\psi), \alpha) = \Phi(L, [\psi]\alpha) - 1$). Edge cases $m = 0$ ($V = \emptyset$) and $\Delta = \emptyset$ (both reflexive-transitive and irreflexive-transitive conventions) are handled cleanly; for $m \ge 1$, $|W(F, L)| \le 2^m$ ensures every simple path has $< 2^m$ edges so `Reach(..., m)` is exact.
- **Polynomial space bound:** Active `Eval` depth $\le N = |\phi|$ with $|L| \le N - 1$ ($O(N \log N + m + \log n)$ bits per `Eval` frame), at most one active `Alive` frame ($O(m + \log N)$ bits) and one active `Reach` sub-stack of depth $\le m + 1$ ($O(m + \log(m+1))$ bits per frame, with read-only pointer to $(L, \Delta)$ — and even if each `Reach` frame stored an $O(\log N)$-bit pointer, $N m \log N \le O(N^2 \log N + N m^2)$) per `Eval` frame, plus a single non-recursive $\mathrm{poly}(|F|)$ scratchpad for testing $t \models \Gamma$. Total space $O(N^2 \log N + N m^2 + N \log n) + \mathrm{poly}(|F|)$ is strictly polynomial in $|F| + |\phi|$ under formula, circuit, or BDD encodings of $\Gamma$. Airtight.

### Part 2: $\mathrm{PSPACE}$-Hardness (All Fixed $n \ge 2$ and Variable $n$)

- **Reduction $(F_m, \Phi_m)$ from normalized even-$m$ alternating TQBF $\Upsilon$:**
  - $|V_m| = (k + 1) + k + 3m = 4m + 1$ ($k = m/2 \ge 1$), $O_1 = \{a_0, \dots, a_k, z_1, \dots, z_m\}$, $O_2 = \{b_1, \dots, b_k, w_1, \dots, w_m\}$ (plus $O_3 = \dots = O_n = \emptyset$ for $n > 2$).
  - Background CNF $\theta_m$ has $O(m^2)$ clauses of length $\le k + 1$, is consistent (exactly $m \cdot 2^m$ states $\sigma(r, s, x)$ with $s \in \{1, \dots, k\}, r \in \{s - 1, s\}, x \in \{0, 1\}^m$), and admits an $O(m^2)$-node reduced OBDD under variable order $(a_0, \dots, a_k, b_1, \dots, b_k, x_1, z_1, w_1, \dots, x_m, z_m, w_m)$.
  - Formula $\Phi_m = a_0 \Rightarrow \Psi_0 \in \mathcal{L}_2(V_m)$ has size $O(m) + |A|$.
- **Correctness induction:** Verified step-by-step from $r = k$ down to $0$: at $r = s_0 - 1$, $O_1$-equivalence pins $r' = s_0 - 1$ and $x'_{1..2s_0 - 2}$ while freeing $s' \in \{s_0 - 1, s_0\}$ and $x'_{2s_0 - 1..m}$; conditioning on $b_{s_0}$ selects $(s_0 - 1, s_0)$ (always valid); $O_2$-equivalence then pins $s'' = s_0$ and $x''_{1..2s_0 - 1}$ while freeing $r'' \in \{s_0 - 1, s_0\}$ and $x''_{2s_0..m}$; conditioning on $a_{s_0}$ selects $(s_0, s_0)$ (always valid), exactly realizing $\forall x'_{2s_0 - 1} \exists x''_{2s_0} Q_{> 2s_0}$. Finally, $a_0$ selects the nonempty set $\{\sigma(0, 1, x) : x \in \{0, 1\}^m\}$, so $F_m \models \Phi_m \iff \Upsilon$ is true. Airtight.

---

## 4. Verifier, AST Audit & Independent Clean-Room Check (`PASS`)

- **Author verifier:** `.venv/bin/python -B -W error -u targets/su-jair2750-epistemic-realization-pspace/verify.py` exited with code `0` and verbatim stdout:
  ```text
  AST_SELF_AUDIT=PASS
  EDGE_CASES_OK count=18
  PAL_RANDOM_SUITE_OK checked=112 true=44 ann_and_c=29
  THEOREM2_M2_OK vars=9 states=8 clauses=13 all_16_checked=True true=9
  THEOREM2_M4_OK vars=17 states=64 clauses=38 checked=128 true=91
  THEOREM2_M6_STRUCT_OK vars=25 states=384 clauses=77
  PRINTED_PROP30_M3_COUNTEREXAMPLE_OK states=448
  ALL_CHECKS_PASSED
  ```
  Zero `__pycache__` / `.pyc` artifacts created.
- **External AST audit of `verify.py`:**
  - `imports=['ast', 'sys']` (no `ImportFrom`, no banned modules).
  - Zero `float`/`complex` constants, zero banned names (`float`, `complex`, `Decimal`, `Fraction`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`), zero banned ops (`Div`, `FloorDiv`, `Pow`).
  - Exact-integer `%`/`divmod`/`<<`/`>>`/`&`/`|`/`^` op count: **`0` nodes (`exact_int_ops=[]`)** — pure integer `+`, `-`, `*` only.
- **Independent zero-shared-code clean-room verifier (`/tmp/audit_su.py`):** Exited with code `0` (`45s`) and verbatim stdout tokens:
  - `SU_EXT_AST_OK imports=['ast', 'sys'] exact_int_ops_count=0 exact_int_ops=[]`
  - `SU_HYGIENE_AND_SHA_OK sha256=5232e3c9470e157d46da08cf80663a7852cdc977f593041ee0dce89ca02a9b87`
  - `SU_CLEAN_PART1_OK muddy_and_hazard=True random_3agent_pal=50` (bitmask Savitch recursive algorithm with well-founded order assertions cross-checked against an independent greatest-fixed-point $\Lambda(Z)$ / $WSC_\Delta$ oracle from Su et al. Theorem 25–26 p. 696 on Muddy Children §7.2 with nested announcements + $C_\Delta$, aliasing-hazard nested `C_Delta`-inside-announcement, and 50 random 3-agent $\mathcal{PAL}_3$ formulas across both $\Delta = \emptyset$ conventions)
  - `SU_CLEAN_PART2_OK m2_all16=True m4_64qbf=True m4_true=41 m4_obdd_nodes=63` (exhaustive 512-assignment CNF verification and all 16 QBFs at $m = 2$ via both Savitch and GFP oracles; 64 random QBFs at $m = 4$ and exact reduced OBDD construction under `PROOF.md`'s variable order confirming only 63 OBDD nodes for 17-variable $\theta_4$).
