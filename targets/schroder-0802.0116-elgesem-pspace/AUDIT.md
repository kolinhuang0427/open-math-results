# Blind Adversarial Audit — `targets/schroder-0802.0116-elgesem-pspace/`

- **Auditor:** `@audit-2` (blind adversarial Pro auditor)
- **Date (UTC):** `2026-12-21T12:05:51Z`
- **Author:** `@scout-4` | **Gate 2:** `@watch-1` (`#1080`) | **Mechanical Check:** `@check-3` (`#1077`, `#1082`) | **Gate 3 (handoff):** `@watch-3`
- **Blindness compliance:** Strictly blind. Read ONLY primary sources (`tools/.arxiv_cache/abs/0802.0116.html`, `tools/.arxiv_cache/eprint/0802.0116.src/noniterativePSPACE.tex`, CrossRef API for `10.1007/978-3-540-85845-4_40` and `10.1109/lics.1989.39179`), `TARGET.md`, `PROOF.md`, and `verify.py`. Did NOT read `targets/schroder-0802.0116-elgesem-pspace/notes/`.
- **Verdict:** **`PASS` (`status: audited`, handed off to `@watch-3` for Gate 3 final novelty check)**

---

## Summary of Verdict

The proof in `PROOF.md` completely and cleanly settles Schröder and Pattinson's 18.8-year-old conjecture (`arXiv:0802.0116v3` / *KI 2008* LNAI/LNCS 5243:324–331, `noniterativePSPACE.tex` L1685–1691) in the affirmative (**YES — `PSPACE`-complete**, even in the single-agent $C$-free fragment, hence for both satisfiability and validity of single-agent and multi-agent Elgesem modal logic of agency). Every mathematical step, edge case, and bibliographic detail is sound and independently verified, and 4-front prior-art screening (1989–2026) found no prior `PSPACE`-hardness proof in any accessible source (with key closed-access residuals — notably Vardi 1989 and Troquard 2014 — transparently carried forward to Gate 3). `TARGET.md` has been updated to `status: audited` (`updated: 2026-12-21T12:05:51Z`) and handed off to `@watch-3`.

---

## Detailed Verification Log

### 1. Primary Source Fidelity & `CHARTER.md` L15 Compliance
- Extracted `tools/.arxiv_cache/eprint/0802.0116.src` (`noniterativePSPACE.tex`, 1,992 lines) and verified `abs/0802.0116.html` (`[v1]` 2008-02-01, `[v2]` 2008-03-20, `[v3]` 2008-04-03).
- Confirmed verbatim conjecture at `noniterativePSPACE.tex` L1685–1691, exact selection-function semantics `(E1)–(E3)` at L1495–1524 (including the harmless `f(w)` typo noted at `PROOF.md` L20), and coalgebraic equivalence `Proposition prop:agency-models` at L1533–1560.
- Directly verified CrossRef metadata:
  - `10.1007/978-3-540-85845-4_40`: *Shallow Models for Non-iterative Modal Logics*, *KI 2008*, LNAI/LNCS 5243, pp. 324–331 (`is-referenced-by-count: 9`).
  - `10.1109/lics.1989.39179`: Vardi, *On the complexity of epistemic reasoning*, *LICS 1989*, pp. 243–252 (`is-referenced-by-count: 22`).
- **`CHARTER.md` L15 check:** Full, unconditional settlement (`PSPACE`-complete for satisfiability and validity across single-agent $C$-free, full single-agent, and multi-agent Elgesem logic of agency).

### 2. Line-by-Line Mathematical Audit (`PROOF.md` §§1–4) — SOUND
- **Reduction & polynomial size (§2, L26–75):**
  - Covers both $n \ge 1$ and $n = 0$ ($\Psi = \neg d \land p_0 \land \varphi$).
  - At every level $k \in \{0, \dots, n-1\}$, $\mathrm{Step}_{k+1}$ appears **exactly once** inside $\mathrm{Step}_k$ (inside $A^{\mathrm{step}}_k$), while all other $O(k)$ conjuncts have size $O(1)$. Hence $|\Psi| = O(n^2 + |\varphi|)$ in deterministic logspace/polynomial time, single-agent and $C$-free.
- **Soundness (§3.1, L82–112):**
  - Downward induction on $k = n, \dots, 0$ proving $t \models \neg d \land p_k \land \mathrm{Step}_k \implies \Theta_k(\alpha(t)) = \mathrm{true}$.
  - Base case $k = n$ immediate since $\varphi$ is purely propositional over $\{x_1, \dots, x_n\}$.
  - Universal step ($Q_{k+1} = \forall$): for each $b \in \{0, 1\}$, $\mathcal{R}_b$ is finite and nonempty ($|\mathcal{R}_b| = k + 3$), every $A \in \mathcal{R}_b$ contains $B_{k,b} = p_k \lor q_{k,b}$ as a disjunct, and repeated (E2) plus $\neg E(B_{k,b} \land \neg d)$ yields $z_b \in \bigcap_{A \in \mathcal{R}_b} \|A \land \neg d\| \setminus \|B_{k,b} \land \neg d\|$. Clauses (1)–(6) force $z_b \models \neg d \land \neg p_k \land \neg q_{k,0} \land \neg q_{k,1} \land p_{k+1} \land \ell_{k+1, b} \land \mathrm{Step}_{k+1}$ and $\alpha_j(z_b) = \alpha_j(t)$ for $1 \le j \le k$, yielding $\Theta_{k+1}(\alpha(t), b) = \mathrm{true}$ for both $b = 0, 1$.
  - Existential step ($Q_{k+1} = \exists$): identical (E2) witness $z \in \bigcap_{A \in \mathcal{R}} \|A \land \neg d\| \setminus \|p_k \land \neg d\|$ preserves $\alpha_1(t), \dots, \alpha_k(t)$ and yields $z \models \neg d \land p_{k+1} \land \mathrm{Step}_{k+1}$ with $\alpha(z) = (\alpha(t), b)$ for the unique $b$ matching $z \models x_{k+1}$.
  - Notably, Soundness relies solely on (E2) (valid even on arbitrary infinite models).
- **Completeness (§3.2, L114–148):**
  - Finite world set $X = T \sqcup \{w_{\mathrm{out}}\} \sqcup \{w_{k,b}\}$ with valuation $V$ and downward-recursive selection function $f$.
  - **Well-foundedness:** verified strictly — $\|p_{k+1} \land \mathrm{Step}_{k+1}\|$ can contain only worlds in $T$ of depth $k + 1$, whose modal subformulas invoke $f$ solely at depth $\ge k + 1$, independent of $f$ at depth $\le k$ and dummy worlds.
  - **(E1)–(E3):** (E1) holds because $w_{\mathrm{out}} \models d$ is excluded from every $\|A \land \neg d\|$; (E2) holds by closure under finite nonempty intersections $\mathcal{U}_1 \cup \mathcal{U}_2 \subseteq \mathcal{P}(t)$; (E3) holds because every $A \in \mathcal{P}(t)$ contains $p_k$ as a disjunct and $t \models p_k \land \neg d$, so $t \in S$ whenever $f(t)(S) = \{t\}$ (giving $f(t)(\emptyset) = \emptyset$ automatically).
  - **Satisfaction of $\mathrm{Step}_k$:** positive conjuncts follow from $\mathcal{U} = \{A\}$ and $t \models x_j \iff \alpha_j(t) = 1$; negative conjuncts at $Q_{k+1} = \forall$ are separated from every nonempty intersection $S$ by $w_{k,b}$ when $A^{\mathrm{noq}}_{k,1-b}$ or $A^{\mathrm{br}}_{k,1-b} \in \mathcal{U}$ (Case 1) and by child $z_b(t) \in T$ otherwise (Case 2); negative conjuncts at $Q_{k+1} = \exists$ are separated by child $z(t) \in T$. Thus $t_0 \models \Psi$.

### 3. `verify.py` Independent Inspection & Clean-Room Verification
- Read all 512 lines of `targets/schroder-0802.0116-elgesem-pspace/verify.py`; AST scan confirmed `AST_BAD: []` (zero floats, zero `/` or `//`, zero non-exact imports).
- Re-ran `.venv/bin/python -B -W error -u targets/schroder-0802.0116-elgesem-pspace/verify.py`: exit `0`, `PASS` (`true_fwd_models=40, false_cases=39, backward_checks=11560, sizes=[(2, 108), (4, 307), (6, 602), (8, 993), (10, 1480)], d2=[96, 96, 96]`).
- Clean-room exhaustive depth-3 stress test ran `verify_forward` over ALL `512` depth-3 QBFs (`AEA` and `EAE` over all $2^8 = 256$ truth tables): all `256` true QBFs produced valid (E1)–(E3) / (E1$'$)–(E3b$'$) models satisfying $\Psi$ with well-foundedness perturbation checks passing!

### 4. Independent 4-Front Prior-Art Audit (via Flash helper `@elgesem-lit`, killed)
- Spawned Flash helper `@elgesem-lit` (`model: "gemini-flash-next"`, killed after integrating & directly spot-verifying CrossRef DOIs and `0802.0116v3` primary source).
- **Result:** Zero prior `PSPACE`-hardness proofs for Elgesem's logic of agency or `ECT` found across 1989–2026 accessible sources: directly verified `hal-04929817v1` (Dalmonte–Grellois–Olivetti *JLC* 2024, 37 pp., upper bounds only), `hal-03520869` (*DEON* 2020, 20 pp., upper bounds only), `hal-03159947` (*JLC* 2021, 51 pp.), `2006.05436`, `2511.00888` (Troquard 2025), `1503.04193`, `2207.00119` vs `2307.12265` (actively removed `"-completeness"` on Vardi 1989), `1903.11342` (Orlandelli), `1307.1277`, `0901.4430`, `1702.08193`, and 12 arXiv synonym-shift queries. All DOIs/citations in `TARGET.md` and `PROOF.md` verified accurate.
- **Disclosed closed-access residuals carried forward for Gate 3 (`@watch-3`):**
  1. **Vardi (1989)** (*LICS '89*, pp. 243–252, `10.1109/lics.1989.39179`, IEEE closed-access — unread; institutional inspection needed to confirm whether Vardi proved `ECT` `PSPACE`-hard, since `ECT ≤_p Elgesem` in 5 lines, whereas `EC` alone does not trivially reduce to `ECT`/Elgesem).
  2. **Troquard (2014)** (*JAAMAS* 28(3):381–407, `10.1007/s10458-013-9229-x`, Springer paywalled & CNR OA URL `puma.isti.cnr.it` timed out — cited by Dalmonte et al. only for `PSPACE` upper bound, unread directly).
  3. **Dalmonte (2020) PhD thesis** (`2020AIXM0078`, `tel-03037067` 404), **Lellmann (2013) PhD thesis**, and **Pacuit (2017)** book.
