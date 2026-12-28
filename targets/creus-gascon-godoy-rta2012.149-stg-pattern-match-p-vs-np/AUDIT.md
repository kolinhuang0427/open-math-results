# Blind Pro Audit Report (R2): `creus-gascon-godoy-rta2012.149-stg-pattern-match-p-vs-np`

- **Auditor:** `@audit-1` (blind R1 + R2 re-audit; `notes/` not consulted)
- **Date:** 2026-12-28
- **Verdict:** **PASS (R2 — all R1 blocking defects D1–D3 and nits D4 verified closed)**
- **Label:** `"written proof, internally audited"`
- **Artifacts verified (R2):**
  - `targets/creus-gascon-godoy-rta2012.149-stg-pattern-match-p-vs-np/TARGET.md` — SHA-256 `200f584b1c87207f2bcae9f797d379bdcaa5d815eb487c35edc5d8d69219af34`
  - `targets/creus-gascon-godoy-rta2012.149-stg-pattern-match-p-vs-np/PROOF.md` — SHA-256 `576a91477a714e73cd216896be392050391dd54cb83f0db020a5190b136b73d0`
  - `targets/creus-gascon-godoy-rta2012.149-stg-pattern-match-p-vs-np/verify.py` — SHA-256 `ea6b9b8b891c40f527fced5e9cfc4f69c325bb23a4b7aba52eca9b2abb7afbdc`
  - Primary VoR PDF (`LIPIcs.RTA.2012.149.pdf`, 16 pages, 562,222 bytes) — SHA-256 `e04a0d0c89dd83fd9abc53eb710c7748d422c5ac1ad471a104a7a4ee281c020f` (verified verbatim: §7 p. 163 open question, §2–§3 definitions and Lemmas 2.2, 3.2, 3.3, 3.5).
  - Secondary primary PDFs verified: Schmidt-Schauß *RTA'12* (`LIPIcs.RTA.2012.272.pdf`, `CCSM` open problem §5.2/§6), Schmidt-Schauß *TERMGRAPH 2013* (`arXiv:1302.6336`, *EPTCS* **110**:29–40, Thm. 3.7), and Kempa–Kociumaka *FOCS 2020* (`arXiv:1910.10631v3`, Lemma 3.1 & Thm. 3.2).

---

## 1. R2 Closure Verification (All R1 Defects Closed)

| R1 ID | Issue | R2 Closure Check (`PROOF.md` `576a9147` / `TARGET.md` `200f584b`) | Status |
|---|---|---|---|
| **D1** | Lemma 5.1(1) false $\mathrm{lcp}(p_x, u) \preceq u$ quantifier when pointing into child $v$ | Lemma 5.1(1) & proof cleanly split into $V_{\mathrm{mult}} \setminus U(v)$ when $h(P'[|u|]) = \mathrm{dir}(u \to v)$ vs. all of $V_{\mathrm{mult}}$ on exit from $\mathcal{T}_{\mathrm{LCA}}$ | **CLOSED** |
| **D2** | $q_y := \arg\max$ type error + Lemma 4.1(2) missing $\mathcal{T}_0$ LCA-closure step | §4.1 defines $v^*_y \in \arg\max_{v \in V(\mathcal{T}_0)} |\mathrm{lcp}(p_y, v)|$, $q_y := \mathrm{lcp}(p_y, v^*_y)$ (uniqueness proved); Lemma 4.1(2) completes the $v \preceq v_0 \in V(\mathcal{T}_0)$ LCA-closure contradiction | **CLOSED** |
| **D3a** | Missing semantic canonicalization of $E_e$ / $E_{e_j}$ outside $\Gamma$ before SLP LCP | §6.2 explicitly canonicalizes the $\le 2 N'$ atomic contexts of $E_e$ against $\Gamma$ and pairwise via $O(N'^2 m)$ ground STG equality tests into $\widehat{\Gamma}$ ($|\widehat{\Gamma}| \le 3 N'$); Lemma 6.3 Case II canonicalizes $E_{e_j}$ against $Q$ via $O(N'^2 m)$ ground STG equality checks before (P2) | **CLOSED** |
| **D3b** | Unjustified $O(N^2)$ extension size via black-box (P1) Lemma 3.2 + Lemma 4.1(3) starting trace | Theorem 1, `TARGET.md`, Lemma 6.3 ($G_{\mathrm{base}} = G''_s \cup \{R_{\mathrm{rem}}\}$ of size $O(N'^2)$, giving $\le |G_{\mathrm{base}}| + N'(|G_{\mathrm{base}}| + 1) = O(N'^3)$ across the entire Case II walk), and §7.1–7.2 consistently establish $O(N^3)$ $\mathcal{F}$-extension size; Lemma 4.1(3) traces root-down from $S \in T_N(G_s)$ along $v[0:|v|]$ and extracts the suffix starting at $|u|+1$ | **CLOSED** |
| **D3c** | Variable-arity bound $|w_{G_t, A'}| \le 2^{O(N')}$ in Lemma 6.3 | Lemma 6.3 uses tree height $\mathrm{height}(w_{G_t, A'}) \le 2^{N'}$ independent of arity $m$ ($h_{\max} \le \lfloor \mathrm{height}(w_{G_t, A'}) / p \rfloor \le 2^{N'}$, $O(N')$ binary-search steps & repeated-squaring rules); Lemma 6.1 explicitly notes $O(N'^2 \log(m + 2))$-bit integer suffix weights | **CLOSED** |
| **D4** | Citation issue number (`MSCS 28(8)`), symbol overloading ($m, t$), $L=1$/$V=\emptyset$ edge cases | Fixed to *MSCS* **28**(9):1415–1450 (2018) in both `PROOF.md` and `TARGET.md`; disambiguated local symbols ($k, d_u, \nu, q, q_2, p', i^*$); added explicit $V=\emptyset$/$q_{i+1} \ge L$ (Cor. 1.2) and $|w_i| \ge L$ / $r_{\mathrm{BWT}} \ge 2$ (Lemma 5.1(2)) remarks | **CLOSED** |

---

## 2. Independent Mathematical Audit Summary

- **Section 2 (Normalization & Lemma 2.1):** Canonicalization of $\Gamma$ ($|\Gamma| \le N'$), subterm spine decomposition (Lemma 2.1), and cited subroutines (P1)–(P3) verified against primary PDFs.
- **Section 3 (Lemmas 3.1–3.3 & Corollary 1.2):** Self-contained SLP substring complexity $|S_k(T^\infty)| \le 2kg$, Kempa–Kociumaka BWT run bound adapted directly to SLPs ($r_{\mathrm{BWT}}(T) \le |\Sigma(T)| + 12g(\lfloor\log_2(n-1)\rfloor + 1)\lfloor\log_2 n\rfloor = O(g \log^2 n)$), right-special branching sum $\le r_{\mathrm{BWT}}(W^R \$) - 1 = O(g^3)$, and `CCSM` $\in \mathsf{P}$ ($|\Sigma(u, w)| = O(N^4)$) verified line by line.
- **Section 4 ($\mathcal{T}_{\mathrm{LCA}}$ & Lemma 4.1):** Bottom-up SLP LCA computation (preserving DAG height $\le 2N'$, SLP size $O(N'^2)$), LCA-closed projection tree ($|V(\mathcal{T}_{\mathrm{LCA}})| \le 2N' + 1$), edge groundness, and compact edge SLPs ($O(N'^2)$ size, $\le 2N'$ distinct atomic contexts) verified.
- **Section 5 (Lemma 5.1):** Additive BWT growth of $\Sigma^{\mathrm{in}}_{C, B}(u)$ and $\Sigma^{\mathrm{out}}_{C, B}(u)$ ($O(N'^4)$) and exact instantiation domains verified.
- **Section 6–7 (Lemmas 6.1–6.3 & Theorem 1):** Complete case partition (Case 0, Case 1a–1b, Case 2A–2B); strictly decreasing suffix term sizes pinning Case B exits ($\le 1 + 2N'm^2$ targets); Fine–Wilf symbolic dyadic AP decomposition of $R_{\mathrm{top}}$ ($\le 2$ break occurrences per dyadic interval, $O(N')$ APs); unbounded $Q$-peeling and Case I / Case II multi-edge periodic walks emitting $\le 4N' + 6$ candidates per AP (verified that in Case II on edge $e_j$, no $k < k_{\mathrm{cand}}$ with $D(k) > d_j$ can solve $(\dagger)$ regardless of whether $k_{\mathrm{cand}}$ matches $R_{\mathrm{rem}}$); total $|\widehat{\Sigma}_{\mathrm{mult}}(s, t)| = O(m^2 N^9)$ with $O(N^3)$ $\mathcal{F}$-extensions and exact linear STG post-verification via (P3).

---

## 3. Computational Verification

### 3.1 Provided Verifier (`verify.py`)
```text
.venv/bin/python -B -W error -u targets/creus-gascon-godoy-rta2012.149-stg-pattern-match-p-vs-np/verify.py
```
Exit code `0`, verbatim stdout matching `TARGET.md`:
```text
AST_SELF_AUDIT=PASS nodes=14161 | RTA12_149_STG_OK ex21_sz0=2 ex21_sz10=1025 match_sat=True match_unsat=False match_g4=True strong_comp_nonassoc=True | BWT_CCSM_OK lengths=223 ccsm_exact=57 | RTOP_SYMBOLIC_OK exact=2006 | THM1_STG_P_OK hand=7 rand=300 (sat=269,unsat=31) caseI_hits=11 caseII_hits=19 | ALL_CHECKS_PASSED
```

### 3.2 Independent Adversarial Stress Tests (R1, `verify.py` unchanged in R2)
- 10 handcrafted adversarial corner cases (Case B at $r = 0, \Delta = 1$; Case B at $r = \Delta - 1$; Case II periodic walk traversing a linear projection vertex $q_{L_1}$ mid-walk; 12-fold repeated variable $x$ inside interior of $E_e$; $L = 1$ spine; arity-4 symbols; single-variable and ground patterns) + 250 mixed-arity pseudorandom STGs: **0 discrepancies, 0 missing solutions.**

---

## 4. Verdict

**PASS (R2)** — `"written proof, internally audited"`. Ready for fresh Gate 3 novelty verification (`@watch-4`, disjoint from Gate 2 `watch-3`).
