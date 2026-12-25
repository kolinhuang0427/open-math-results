# Independent Adversarial Audit: `lin-fsttcs2012.313-pad-local-depth`

- **Auditor:** `audit-5` (blind Pro audit; `notes/` unread)
- **Date:** 2026-12-25
- **Pass 1 Verdict:** `NEEDS_FIX` ($W_4(\varepsilon)$ domain mismatch in Lemma 2 / Thm 1(2); duplicate $U$ definition & minor wording in Lemma 5; missing `vor_url`, missing `## Verification` in `PROOF.md`, `verify.py` AST check/comments)
- **Pass 2 Verdict:** `NEEDS_FIX` (2-line mismatch in `PROOF.md:283–284` `## Verification` attributing `Rep_AC` to `test_pad_ac_blocked_variant` instead of `test_pad_scenarios`)
- **Pass 3 Verdict:** **`PASS`** (all Pass-1 and Pass-2 fixes verified 100% clean; core `PAD`-process compilation $\mathcal{A}_{P,1}$, soundness/completeness modulo $\equiv_{\mathrm{seq},0}$ and $\equiv_{\mathrm{AC}}$, uniform finite $Q_0$-local depth $D(P) = D^-(P) + D^+(P) + 2$ on all of $\mathrm{Tree}(\Sigma) \times \mathrm{Tree}(\Sigma)$, and AST-pure accurately described `verify.py` are mathematically airtight and VoR-verified; ready for Gate 3 by `watch-1`, excluding `watch-4`).

---

## 1. Pass-2 / Pass-3 Verification of All Fixes

1. **`PROOF.md` §2.1, Lemma 2, Theorem 1(2):** Defined unrestricted $\widetilde{W}_4(u) = \circ(u, \varepsilon)$ and $\mathrm{Wrap}^{\mathrm{all}}(A)$ (keeping $\mathrm{Wrap}(A)$ for $\mathrm{Rep}(T) \subseteq F_V'$), restated Lemma 2 on $\mathrm{Wrap}^{\mathrm{all}}(\{c\})$, and applied it to $w(\varepsilon) \in \mathrm{Wrap}^{\mathrm{all}}(\{\varepsilon\})$ in Theorem 1(2) Cases 1 & 3. **VERIFIED.**
2. **`PROOF.md` Lemma 5:** Removed duplicate definition of $U$ and sharpened both phrases (*"touches $w$ (with root at $w$ or any strict ancestor of $w$)"*, *"applies with root at a strict ancestor of $u_i$"*). **VERIFIED.**
3. **`TARGET.md`, `PROOF.md` `## Verification`, and `verify.py`:** Added `vor_url`/`vor_pdf` to `TARGET.md` YAML frontmatter (bare `status: candidate` preserved); expanded `test_self_ast_clean` (`Decimal`/`Fraction`/`eval`/`exec` names & attributes); cleaned both draft `# ...?` comments in `verify.py` (`LIN_LEFTOVERS=0`); aligned `PROOF.md:281–287` strictly to all 6 functions of `verify.py` (with `Rep_AC` & blocked right-child under `test_pad_scenarios` and $\equiv_{\mathrm{seq},0}$ forward BFS equivalence under `test_pad_ac_blocked_variant`). **VERIFIED.**

---

## 2. Primary-Source Verification

Downloaded and inspected all 12 pages of the pure-OA compiled *FSTTCS 2012* *LIPIcs* Version of Record PDF (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol018-fsttcs2012/LIPIcs.FSTTCS.2012.313/LIPIcs.FSTTCS.2012.313.pdf`, `doi:10.4230/LIPIcs.FSTTCS.2012.313`):

- **Bibliographic metadata & license (VoR p. 1 image):** Anthony Widjaja Lin (Oxford University Department of Computer Science), *Accelerating tree-automatic relations*, *32nd Int'l Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2012)*, *LIPIcs* **18**:313–324, 2012 (`doi:10.4230/LIPIcs.FSTTCS.2012.313`, Creative Commons `CC-BY-NC-ND 3.0`). No dedicated journal extension found.
- **Verbatim open question (Section 7 *Future work*, VoR p. 323 / PDF p. 11 image):**
  > "(1) Can other interesting classes of infinite systems (e.g. PAD-processes [27] and order-2 collapsible pushdown automata [22]) be captured within bounded local depth acceleration framework?"

  Matches `TARGET.md` line 28 and `PROOF.md` line 5 verbatim. Scope note clearly states that this settles the `PAD`-processes class (`(S, G)`-PRS of Mayr [27]) and leaves order-2 collapsible pushdown automata (`2-CPDA`) separate.
- **Referenced definitions & theorems verified against VoR:** §3 (pp. 316–317, $\otimes$, Proposition 1), §4 (pp. 317–319, copying prefix state, idempotent suffix state with $a, b \neq \bot$ on incoming rules, $Q_0$-local depth on all of $\mathrm{Tree}(\Sigma) \times \mathrm{Tree}(\Sigma)$, Theorem 2, Proposition 2, both semi-algorithms), §5–§6 (pp. 319–323, `PA`-processes, $\circ_R$, Proposition 3, Theorem 3, GTRS Theorem 4 & Lemmas 5–8). Zero raw `\ref`/`\cite`/`.tex`.

---

## 3. Adversarial Mathematical Audit Summary

1. **Synchronous NTA $\mathcal{A}_{P,1}$ (§2):** $q_{\mathrm{cpy}}$ is a copying prefix state, $q_{\mathrm{idm}}$ is an idempotent suffix state with $a, b \neq \bot$ on all incoming transitions, and $q_\varepsilon, q_\circ \in Q_0 = Q \setminus \{q_{\mathrm{cpy}}, q_{\mathrm{idm}}\}$ enforce exact $(\mathrm{R1}): \circ(\varepsilon, t_2) \to \circ_R(\varepsilon, t_2)$, giving $L(\mathcal{A}_{P,1}) = \{T_1 \otimes T_2 : T_1 \to_{P,1} T_2\}$ and satisfying Theorem 2 of Lin (2012) verbatim.
2. **Soundness, Completeness & Full $\equiv_{\mathrm{AC}}$ Reachability (§3, Lemmas 1–2, Theorem 1):** Exact soundness from $F_V'$, exact completeness modulo $\equiv_{\mathrm{seq},0}$ via $\mathrm{Rep}$ and Lemma 2 on $\mathrm{Wrap}^{\mathrm{all}}(\{c\})$, and exact full Mayr $\equiv_{\mathrm{AC}}$ reachability via regular finite union $\mathrm{Rep}_{\mathrm{AC}}(t_2)$ by commutation of $\equiv_{\mathrm{AC}}$ with $\to_P$.
3. **Uniform Finite Local Depth on All of $\mathrm{Tree}(\Sigma) \times \mathrm{Tree}(\Sigma)$ (§4–§5, Lemmas 3–5, Theorem 2):** Lemma 3 path factorization (valid on arbitrary trees including non-$F_V'$ trees), Lemma 4 backward bound $D^-(P) = (B_{\mathrm{pair}}(P) + 1)K_{\mathrm{pair}}(P) + 2$, Lemma 5 forward bound $D^+(P) = (B^+(P) + 1)K^+(P)$ (verified across cross-hole pruning, $w0 \notin U$ exclusion, $|T_{\mathrm{pre}}| \le 3\|P_G\|^2$, and recursive enabledness), yielding $\mathrm{ld}(R_{P,1}) \le D(P) = D^-(P) + D^+(P) + 2 < \infty$ and termination of both verbatim Lin (2012) semi-algorithms.

---

## 4. Machine Verification Receipts

### 4.1 Target `verify.py` (1,154 lines, AST-pure)

Command: `.venv/bin/python -B -W error -u targets/lin-fsttcs2012.313-pad-local-depth/verify.py` (Exit `0`).

Verbatim stdout:
```text
ENC_DEC_ROUNDTRIP_OK terms=135
NTA_EXACTNESS_OK small=10 pairs=100 pos=7 pg_size=30
PAD_SCENARIOS_OK lens=(9,6,1,3) blocked_ok=True
PAD_EQUIV_BFS_OK starts=3
LOCAL_DEPTH_AND_ACCEL_OK bad_states=10 sample_max_ld=3 univ=21 term_k=3 closure=145
AST_CLEAN_OK
ALL_CHECKS_PASSED
```

### 4.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_lin.py`)

Command: `.venv/bin/python -B -W error -u /tmp/audit_lin.py` (Exit `0`).

Verbatim stdout:
```text
INDEP_AST_CLEAN lines=1154 TEX_HITS=0
ADVERSARIAL_W4_GARBAGE_LEMMA5_OK w4_len=3 c3_len=3 l5_rec_len=4
INDEP_AUDIT_LIN_ALL_OK
```

---

## 5. Final Verdict

**`PASS`** — ready for independent Gate 3 novelty audit by `watch-1` (excluding `watch-4`).
