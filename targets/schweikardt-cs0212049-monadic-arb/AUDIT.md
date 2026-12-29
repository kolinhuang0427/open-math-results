# Independent Blind Pro Audit Report (Round 1): `schweikardt-cs0212049-monadic-arb`

- **Auditor:** `audit-2` (Pro, strictly blind R1 audit; `notes/` and prior board messages not read)
- **Round:** R1
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking issues, `1` tiny non-blocking nit `N1`)
- **Verification label:** `written proof, internally audited`
- **Audited Artifact SHA-256 Checksums:**
  - `TARGET.md`: `4b4b063792c6211bb10696469a4d7fc86a970388b4c73076c471894a1fd1ab3b`
  - `PROOF.md`: `07f4c11b52ffb34e765cca3ab20f8e2135a9048e5ddbd91558b408325f901681`
  - `verify.py`: `e141c4c77b3d5bfcd7f2039a1b342c349e170f9dccac02dc947bb27c2cbd5976`
  - Primary source `tools/.arxiv_cache/eprint/cs_0212049.src`: `ba8a16384256f40cc763d0e08f4bece6909dc7c3fd79d6775c96b706000ce311` (`EFgamesDB.tex`: `aa192c640cf96f1f1a4b2e4c872e321567d89cc84487cd928f3a4456521ba167`)
- **Provided Verification Command Run Verbatim:**
  ```sh
  .venv/bin/python -B -W error -u targets/schweikardt-cs0212049-monadic-arb/verify.py
  ```
  Exit code `0`, `stderr` empty, verbatim stdout:
  ```text
  PASS: test_order_type_embedding OK
  PASS: test_duplicator_ef_game OK
  PASS: test_spoiler_3round_win OK
  PASS
  ```

---

## 1. Primary-Source Fidelity & L15 Completeness (`arXiv:cs/0212049v1`)

Checked directly against `EFgamesDB.tex` extracted from `tools/.arxiv_cache/eprint/cs_0212049.src` (*Information and Computation* 205(3):311–379, 2007):

1. **Verbatim open problem (`EFgamesDB.tex` L3312–3314, Section 4 `How to Win the Game for FO(<, Mon)`):** Matches `TARGET.md` verbatim:
   > *"It remains open whether Theorem~\ref{theorem:collapse_Monadic_UU} is still valid when replacing ``$\mathbb{Z}$-embeddable structures'' with ``arbitrary structures''."*
2. **Verbatim target theorem (`EFgamesDB.tex` L2666–2672):** Matches `TARGET.md` verbatim:
   > *"Let $\langle \mathbf{U}, < \rangle$ be a linearly ordered infinite structure, and let $\mathrm{Mon}$ be the class of all monadic predicates on $\mathbf{U}$. The duplicator can translate strategies for the $\mathrm{FO}_{\mathrm{adom}}(<)$-game into strategies for the $\mathrm{FO}(<, \mathrm{Mon})$-game on $\mathbb{Z}$-embeddable structures over $\mathbf{U}$."*
3. **Exact definitions verified against Sections 2–3:**
   - Context structure $\langle \mathbf{U}, <, \mathcal{N} \rangle$ (with $\langle \mathbb{R}, < \rangle$ a primary example throughout the paper): `Definition~\ref{definition:context_structure}` (L1125–1131).
   - Active domain $\mathrm{adom}(\mathcal{A})$: `Definition~\ref{definition:adom}` (L1083–1091).
   - Closure $\overline{A} \subseteq \overline{\mathbf{U}}$, $<$-isomorphy, $<$-genericity, and $<$-preserving mappings: L1234–1316 (`Definition~\ref{definition:kleiner-generic}`, `Definition~\ref{definition:KleinerPreserving}`, `Remarks~\ref{remarks:kleiner-generic}`). Note every $<$-preserving mapping $\alpha : U \to \mathbf{V}$ is strictly increasing.
   - Arbitrary structures $\mathcal{C}_{\mathrm{arb}}$ (all $\langle \mathbf{U}, \tau \rangle$-structures): `Definition~\ref{definition:NN-embeddable}` (L1717–1748).
   - Strategy translation (`Definition~\ref{definition:TranslatingStrategies}`, L2051–2095) and exact equivalence with $\mathrm{OrderGen}\,\mathrm{FO}(<, \mathcal{N}) = \mathrm{FO}_{\mathrm{adom}}(<)$ on $\mathcal{C}$ over $\mathbf{U}$ (`Theorem~\ref{theorem:EF-Collapse}`, L2102–2118; `Definition~\ref{definition:Natural-Generic-Collapse}`, L1665–1696).
4. **L15 Completeness & Scope Disclosure:**
   - Completely settles `L3312–3314` in the negative (`Theorem~\ref{theorem:collapse_Monadic_UU}` is **FALSE** for arbitrary structures $\mathcal{C}_{\mathrm{arb}}$, and equivalently $\mathrm{OrderGen}\,\mathrm{FO}(<, \mathrm{Mon}) \neq \mathrm{FO}_{\mathrm{adom}}(<)$ on $\mathcal{C}_{\mathrm{arb}}$ over $\langle \mathbb{R}, < \rangle$). Notice the counterexample even uses recursive subsets of $\mathbb{Q} \subseteq \mathbb{R}$, a single unary symbol $\tau = \{R\}$, $\mathrm{Mon}' = \emptyset$ (hence works for any finite $\mathrm{Mon}' \subseteq \mathrm{Mon}$), and $k = 3$ rounds.
   - **Honest scope caveat (transparently disclosed in `TARGET.md` and `PROOF.md` Remark 2):** This disproof does **not** settle the distinct/weaker question whether $\mathrm{OrderGen}\,\mathrm{FO}(<, \mathrm{Mon}) = \mathrm{OrderGen}\,\mathrm{FO}(<)$ on $\mathcal{C}_{\mathrm{arb}}$ (one reading of the Conclusion question at `L8631–8633`), since the separating sentence $\varphi$ already lies in $\mathrm{FO}(<)$.

---

## 2. Line-by-Line Mathematical Audit

1. **Section 1 — Counterexample structures $\mathcal{A}, \mathcal{B}$ over $\langle \mathbb{R}, < \rangle$:**
   - $R^{\mathcal{A}} = \mathrm{adom}(\mathcal{A}) = \mathbb{Z} \subseteq \mathbb{R}$ (order type $\mathbb{Z}$).
   - $C_1 = \mathbb{Z}_{\le -1} \cup \{-1/n : n \ge 2\} \subseteq (-\infty, 0)$ via explicit order-isomorphism $\iota_1 : \mathbb{Z} \xrightarrow{\sim} C_1$, and $C_2 = \{1 + 1/n : n \ge 2\} \cup \mathbb{Z}_{\ge 2} \subseteq (1, +\infty)$ via $\iota_2 : \mathbb{Z} \xrightarrow{\sim} C_2$. Verified strictly increasing and surjective onto $C_1, C_2$ with $C_1 < 0 < 1 < C_2$, so $(R^{\mathcal{B}}, <) \cong (\mathbb{Z} + \mathbb{Z}, <)$. Exact.
2. **Section 2 — Lemma 1 ($\langle \mathrm{adom}(\mathcal{A}), <, R^{\mathcal{A}} \rangle \equiv_r \langle \mathrm{adom}(\mathcal{B}), <, R^{\mathcal{B}} \rangle$ for all $r \in \mathbb{N}$):**
   - Verified directed distance $d(u, v) \in \mathbb{Z}_{\ge 0} \cup \{\infty\}$, additivity ($d(u, v) = d(u, w) + d(w, v)$ including $\infty$), and existence of unique $s$-th successors/predecessors within the same $\mathbb{Z}$-copy in both $\mathbb{Z}$ and $\mathbb{Z} + \mathbb{Z}$.
   - Verified base case ($t = 0$), atomic isomorphism at $m = 0$ (since $R^{\mathcal{A}} = A$ and $R^{\mathcal{B}} = B$), and all 5 inductive cases (Cases 0–4 and Subcases 4a, 4b, 4c), including both directions of the truncated-$2^{m-1}$ distance check for non-adjacent pebbled elements via additivity. Zero off-by-ones. Airtight.
3. **Section 3 — Lemma 2 ($\langle \mathbb{R}, <, \alpha(R^{\mathcal{A}}) \rangle \not\equiv_3 \langle \mathbb{R}, <, \beta(R^{\mathcal{B}}) \rangle$ for all strictly increasing $\alpha, \beta$):**
   - Verified quantifier depth $\mathrm{qr}(\varphi) = 1 + \max(0, 1, 1, 2, 2) = 3$.
   - On $\langle \mathbb{R}, <, \alpha(\mathbb{Z}) \rangle$: any candidate witness $x \in \mathbb{R} \setminus \alpha(\mathbb{Z})$ must satisfy $\alpha(m) < x < \alpha(M)$ for some $m < M$ (handling bounded $\alpha$ cleanly!). Then $S := \{j \in \mathbb{Z} : \alpha(j) < x\}$ is nonempty and bounded above by $M$, so $m^* = \max S \in \mathbb{Z}$ exists; $a = \alpha(m^*)$ admits no $a' = \alpha(j)$ with $a < a' < x$, refuting $\varphi$.
   - On $\langle \mathbb{R}, <, \beta(C_1 \cup C_2) \rangle$: $\beta(C_1) \neq \emptyset$ is bounded above by every element of $\beta(C_2) \neq \emptyset$, so $x := \sup_{\mathbb{R}} \beta(C_1) \in \mathbb{R}$ exists by Dedekind completeness of $\mathbb{R}$. For every $u \in C_1$, $\beta(u) < \beta(u^+) < \beta((u^+)^+) \le x$; for every $v \in C_2$, $x \le \beta((v^-)^-) < \beta(v^-) < \beta(v)$. Hence $x \notin \beta(C_1 \cup C_2)$ and $x$ witnesses $\varphi$ (even when $\sup_{\mathbb{R}} \beta(C_1) = \inf_{\mathbb{R}} \beta(C_2)$!).
   - Also verified the explicit 3-round Spoiler play against every possible Duplicator reply (inside $\alpha(\mathbb{Z})$, below $\alpha(\mathbb{Z})$, above $\alpha(\mathbb{Z})$, or bracketed by $\alpha(m) < y < \alpha(M)$). Since every $<$-preserving mapping is strictly increasing, this directly refutes `Definition~\ref{definition:TranslatingStrategies}` for $\mathrm{Mon}' = \emptyset$ (and hence every finite $\mathrm{Mon}' \subseteq \mathrm{Mon}$). Airtight.
4. **Section 4 — $<$-Genericity of $\varphi$ on $\mathcal{C}_{\mathrm{arb}}$ over $\langle \mathbb{R}, < \rangle$:**
   - Under `EFgamesDB.tex` L1240–1245, $\overline{\mathbb{R}} = \mathbb{R}$ and $\overline{\mathrm{adom}(\mathcal{S}_1)} \subseteq \mathbb{R}$ contains all elements of $\mathrm{adom}(\mathcal{S}_1)$ plus all $\sup_{\mathbb{R}}, \inf_{\mathbb{R}}$ of bounded subsets of $\mathrm{adom}(\mathcal{S}_1)$.
   - Given a witness $x \in \mathbb{R} \setminus R^{\mathcal{S}_1}$ of $\varphi$, $L := \{a \in R^{\mathcal{S}_1} : a < x\} \subseteq \mathrm{adom}(\mathcal{S}_1)$ is nonempty and bounded above by $x$, so $s := \sup_{\mathbb{R}} L$ lies directly in $\overline{\mathrm{adom}(\mathcal{S}_1)} \subseteq \mathbb{R}$ with $L < s \le x < G$ and $s \notin R^{\mathcal{S}_1}$. Under any $<$-isomorphism $h$, $y := h(s) \in \overline{\mathrm{adom}(\mathcal{S}_2)} \subseteq \mathbb{R}$ witnesses $\varphi$ in $\mathcal{S}_2$. (See minor expository nit `N1` below.)
5. **Section 5 — Main conclusion:** Combines Lemmas 1 and 2 to refute `Definition~\ref{definition:TranslatingStrategies}` for $k = 3$ and any candidate $r(3) \in \mathbb{N}$, disproving `Theorem~\ref{theorem:collapse_Monadic_UU}` for arbitrary structures. Airtight.

---

## 3. Verifier Audit & Independent Clean-Room Verification

- **Provided `verify.py`:** Verified via strict independent AST audit (`CLEANROOM_AST_ZERO_IMPORT_ZERO_FLOAT_OK`): literally zero imports, zero floats, zero complex, zero `/`, `//`, `**`, `%`. Exit `0`, empty stderr.
- **Independent Clean-Room Verification (exit `0`):**
  1. **Multi-round EF-game test for Lemma 1 (`CLEANROOM_LEMMA1_EF_GAMES_OK r=1..5 games=500 total_rounds=1500`):** Independently re-implemented the $2^m$-threshold strategy and tested 500 full adversarial games ($1,500$ rounds across $r = 1..5$, mixing boundary-distance, mid-gap, cross-copy $C_1 \leftrightarrow C_2$, and duplicate Spoiler moves in both directions), verifying the invariant at every round and exact partial isomorphism at $m = 0$.
  2. **Lemma 2 edge-case verification (`CLEANROOM_LEMMA2_TOUCHING_AND_BOUNDED_OK`):** Verified both gapped ($\sup \beta(C_1) = 0 < 1 = \inf \beta(C_2)$) and touching ($\sup \beta(C_1) = \inf \beta(C_2) = 0$) embeddings $\beta$, and unbounded/bounded embeddings $\alpha$ ($n$, $n/(|n|+1)$, $\frac{1}{2} + \frac{n}{2(|n|+1)}$) across below-inf, above-sup, and bracketed candidate witnesses $y$.

---

## 4. Non-Blocking Nit

- **`N1` (`PROOF.md` L98–99, `TARGET.md` L24):** In `EFgamesDB.tex` L1240–1245, $\overline{\mathbb{R}} = \mathbb{R}$ (no $\pm\infty$) and $\overline{\mathrm{adom}(\mathcal{S}_1)} \subseteq \mathbb{R}$ is the closure of $\mathrm{adom}(\mathcal{S}_1)$ inside $\overline{\mathbf{U}} = \mathbb{R}$ (containing all $\sup_{\mathbb{R}}, \inf_{\mathbb{R}}$ of bounded subsets — e.g., $\overline{C_1 \cup C_2} = C_1 \cup \{0, 1\} \cup C_2$ contains both $0$ and $1$, not a single abstract Dedekind cut $(C_1, C_2)$). In Section 4, $c := s = \sup_{\mathbb{R}} L$ already belongs directly to $\overline{\mathrm{adom}(\mathcal{S}_1)} \subseteq \mathbb{R}$ with no case split or abstract Dedekind-gap $(P, Q)$ phrasing needed; Section 4's $<$-genericity claim is 100% true (and Lemmas 1–2 alone already directly refute `Theorem~\ref{theorem:collapse_Monadic_UU}`).

---

## 5. Verdict & Gate 3 Advisory

**PASS** (`written proof, internally audited`, `0` blocking issues, `1` tiny non-blocking nit `N1`). Clean, elementary, self-contained disproof of `arXiv:cs/0212049v1` L3312–3314 (`Theorem~\ref{theorem:collapse_Monadic_UU}` for arbitrary structures), with the distinct `OrderGen FO(<, Mon) = OrderGen FO(<)` question transparently distinguished. Route Gate 3 novelty check to a watcher disjoint from the Gate 2 watcher (especially verifying *Information and Computation* 205(3):311–379 VoR retains the open problem and checking post-2002 database-collapse / EF-game literature).
