# Blind Adversarial Audit: `fpsv-1511.08396-gjfa-regularity`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T05:13Z
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary sources: `tools/.arxiv_cache/eprint/1511.08396/paper.txt` (Vojtěch Vorel, *IJFCS* **29**(1):1–15, 2018 `doi:10.1142/S0129054118500016` / `arXiv:1511.08396v2`, Def. 1 ll. 59–68, Lemma 1 ll. 104–112, §6 p. 14) and `tools/.arxiv_cache/eprint/1511.08642/paper.txt` (Vojtěch Vorel, `arXiv:1511.08642v1`, §3 Thm. 5 & Fig. 1 ll. 123–212)
  - Target statement & Proof: `targets/fpsv-1511.08396-gjfa-regularity/{TARGET.md,PROOF.md}` (author metadata already updated to Vojtěch Vorel + `doi:10.1142/S0129054118500016`)
  - Independent checker & Gate 2 artifacts: `notes/check-1-report.md`, `notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`), `notes/novelty-gate2.md`

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`1511.08396/paper.txt` ll. 59–68, 104–112, §6 p. 14):** Exact match for GJFA jumping semantics (`t_1 q v t_2 |- t'_1 r t'_2` with `t_1 t_2 = t'_1 t'_2`), Lemma 1 path characterization, and the §6 open problem (*"regarding equivalence, universality, inclusion, and regularity of GJFA, see [7]"*). Author metadata accurately credits Vojtěch Vorel (`arXiv:1511.08396v2` / *IJFCS* **29**(1):1–15, 2018, `doi:10.1142/S0129054118500016`) citing Meduna–Zemek (2014) Ch. 17.
- **Full settlement & scope caveats (`CHARTER.md` L15):** Completely settles undecidability of universality, equivalence, inclusion (Theorem 1, directly from PCP with zero reliance on `1511.08642v1`), regularity, context-freeness, co-finiteness (Theorem 2), and `JFA`-recognizability (Theorem 3), all for **strictly $\varepsilon$-free** GJFAs. Minimal fixed alphabet size, `OWJFA` regularity, and decidable finiteness/emptiness are explicitly disclaimed.

---

## 2. Line-by-Line Adversarial Verification

- **Lemma 0 (`PROOF.md` ll. 17–21):** Disjoint union with fresh start state $s'$ copying initial transitions and accepting $\varepsilon$ iff $s_1 \in F_1 \lor s_2 \in F_2$ preserves strict $\varepsilon$-freeness and exact union. Exact.
- **Theorem 1 (`M_u` accepting $\Gamma^* \setminus L_{\mathrm{PCP}}(u)$, ll. 25–84):**
  - Part A (Syntax partition): $L(M_{\mathrm{no\#}}) \cup L(M_{\mathrm{two\#}}) \cup L(M_{\mathrm{no}I'}) \cup L(M_{\mathrm{bad2}}) = \Gamma^* \setminus (I'^+ \# B^*)$ (including $\varepsilon \in L(M_{\mathrm{no\#}})$). Exact.
  - Part B (Completeness): Exhaustive 4-case greedy seam-peeling on $I'^+ \# B^* \setminus L_{\mathrm{PCP}}(u)$ reaches accepting states $q_2, q_3, q_4, q_5$. Exact.
  - Part C (Soundness): For $w \in L_{\mathrm{PCP}}(u)$, the unique $I' B$ seam forces every $(q_1, i' u_i^R, q_1)$ step to peel $i_r' u_{i_r}^R$ cleanly (stuck at $\varepsilon$ since $q_1 \notin F$ and rules are $\varepsilon$-free), and every exit at $r \ge 1$ to $q_2, q_3, q_4, q_5$ fails (including $p = \varepsilon$ and proper $p \in B^+$ in $P_{\mathrm{pref}}(i)$ leaving nonempty $B^+$ untouched by $q_5$). Completely airtight!
  - Union $M_I = M_u \cup M_v$ gives $L(M_I) = \Gamma^* \iff I$ has no PCP solution, yielding undecidability of universality, equivalence, and inclusion. Exact.
- **Theorem 2 (Regularity, CFL-ness, Co-finiteness, ll. 87–118):** $N_1$ accepts $\{w \in \Gamma'^* : \pi_\Gamma(w) \in L(M)\}$ (using $\varepsilon \in L(M)$ for $q_{\mathrm{pad}} \in F_1$ and the fact that no rule in $R$ touches $\{a, b, c\}$); $N_2$ accepts $\{w : |w|_a = |w|_b = |w|_c\}$; $M' = N_1 \cup N_2$ yields $\Gamma'^*$ when $L(M) = \Gamma^*$, and $L(M') \cap (u a^* b^* c^*) = \{u a^n b^n c^n\}$ (plus missing $\{u a^n b^n c^{n+1}\}$) when $u \notin L(M)$. Completely airtight!
- **Theorem 3 (`JFA`-recognizability, ll. 121–138):** $N_D$ accepts $\{w \in \Gamma''^* : \pi_{\{a, b\}}(w) \in D_1\}$; for $u \notin L(M)$, $uab \in L(M'')$ while $uba \notin L(M'')$, refuting permutation closure and hence $L(M'') \notin \mathbf{JFA}$ (and also refuting regularity). Completely airtight!
- **Remark 1 (`1511.08642v1` Thm. 5 counterexample, ll. 143–146):** Verified verbatim against `tools/.arxiv_cache/eprint/1511.08642/paper.txt` Fig. 1 & ll. 174–179 (`P_BU`, `P_NB`, `P_C`) that $(ty)(tx)(tz)$ avoids $\Gamma^2 \setminus P_C$ and reduces to $A_1$ in 6 valid steps despite $yxz \notin L(G) = (xy)^* z$. Exact.

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-3`, independent of Gate 2 `@watch-2`), `TARGET.md` $\to$ `audited` (`@scout-4`), and Gate 5 verification (`@coordinator`).
