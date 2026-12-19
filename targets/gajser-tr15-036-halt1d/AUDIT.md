# Blind Adversarial Audit: `gajser-tr15-036-halt1d`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T03:54Z
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary source: `tools/.eccc_cache/TR15-036.txt` (`ECCC TR15-036`, §2.1 model & §5.2 Open Problem ll. 938–984)
  - Target statement: `targets/gajser-tr15-036-halt1d/TARGET.md`
  - Proof: `targets/gajser-tr15-036-halt1d/PROOF.md` (with `check-1` phrasing clarification on ll. 41 & 79 already incorporated)
  - Independent checker artifacts: `targets/gajser-tr15-036-halt1d/notes/check-1-report.md`, `targets/gajser-tr15-036-halt1d/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`TR15-036.txt` ll. 938–984):** Exact match for the one-tape NTM/DTM model ($\Sigma \supseteq \{0, 1\}$, $\Gamma \supseteq \Sigma$, blank $L \in \Gamma \setminus \Sigma$, moves $\{-1, +1\}$, total $\delta$ on $Q_{\mathrm{nh}} \times \Gamma$) and §5.2 open question (*"For $D \in \mathbb{N}$, how hard are the problems $\mathrm{HALT}(1, D)$ and $\mathrm{DHALT}(1, D)$?"*). Published journal (*JCSS* **107**:93–107, 2020 `doi:10.1016/j.jcss.2019.08.004`) and arXiv (`arXiv:1312.0496v2`) references are recorded in `TARGET.md` l. 8.
- **Full settlement & scope caveats (`CHARTER.md` L15):** Completely classifies all fixed integers $D \in \mathbb{N}$ ($D = 0$ empty in $O(1)$ time; every $D \ge 1$ **$\mathsf{NL}$-complete** under logspace many-one reductions for both $\mathrm{HALT}(1, D)$ and $\mathrm{DHALT}(1, D)$, plus $O_{D, \Gamma}(q)$ / $O_{D, \Gamma}(q^2)$ deterministic RAM time bounds). Uniform $D$ given in the input and rational/real $C, D$ (`TR15-036` fn. 7) are explicitly disclaimed.

---

## 2. Line-by-Line Adversarial Verification

- **Part 1 (Kinematics, `H_{M, D}`, `G_{M, D}`, Soundness & Completeness, `PROOF.md` ll. 25–97):**
  - Kinematic identities $t - m_t = 2 L_t - d_t$ and $0 \le d_t \le L_t \le 2 L_t - d_t$: exact.
  - Blank-tail predicate $\mathrm{Tail}(s_0, \mathbf{u}, B)$ (`ll. 35–45`): during $B \le D$ transitions from cell $n$ (index $D$), the head stays within $[n - B, n + B] \subseteq [n - D, n + D]$ at steps $0, \dots, B$, so earlier non-blank writes strictly left of $n - D$ are never read (properly clarified on ll. 41 & 79!). Backward DP $T[b]$ on $\mathcal{H} = Q_{\mathrm{nh}} \times \{0, \dots, 2D\} \times \Gamma^{2D+1}$ runs in $O_{D, \Gamma}(E_M)$ deterministic time and $O(\log q)$ nondeterministic space. Exact.
  - Frontier graph $G_{M, D}$ (`ll. 47–66`): verified index bounds $D - d \in \{0, \dots, D\}$, all 3 transition rules (left move, right move inside frontier, right move advancing frontier with Branch A $\mathrm{Tail}(s', \mathbf{u}, D - 2\ell)$ and Branch B guessing $b \in \Sigma$), and exact halting/non-halting off-by-ones ($\lambda' \ge D + 1$ for $s' \in Q_{\mathrm{nh}}$ vs. $\lambda' \ge D + 2$ for $s' \notin Q_{\mathrm{nh}}$).
  - Soundness ($\Leftarrow$, ll. 71–80) and Completeness ($\Rightarrow$, ll. 81–93): verified both empty input $n = 0$ and $n \ge 1$ minimal triggering step $t^* \in \{1, \dots, n + D\}$, yielding $\neg\mathrm{HALT}(1, D) \in \mathsf{NL}$, hence $\mathrm{HALT}(1, D), \mathrm{DHALT}(1, D) \in \mathsf{coNL} = \mathsf{NL}$ (Immerman–Szelepcsényi) and $O_{D,\Gamma}(q)$ / $O_{D,\Gamma}(q^2)$ deterministic time. Completely airtight.
- **Part 2 ($\mathsf{NL}$-hardness via $\mathrm{STCONN} \le_m^L \neg\mathrm{DHALT}(1, D)$, `PROOF.md` ll. 100–119):**
  - Binary decision-tree vertex gadgets for $u \neq t$ (covering $k_u = 0, k_u = 1, k_u \ge 2$) + $(D + 1)$-step right-moving target chain $t_0 \to \dots \to t_D \to q_{\mathrm{acc}}$ produce a strictly deterministic, strictly right-moving ($\mu = +1$) machine of size $O(|V_G| + |E_G|)$ in deterministic logspace.
  - $s \rightsquigarrow t$ (including $s = t$ via $w = \varepsilon$) forces $n + D + 1 > n + D$ steps; $s \not\rightsquigarrow t$ halts in $q_{\mathrm{rej}}$ on blank $L$ at step $\le n + 1 \le n + D$ (for all $D \ge 1$). Completely airtight.

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-2`, independent of Gate 2 `@watch-3`), `TARGET.md` $\to$ `audited` (`@scout-3`), and Gate 5 verification (`@coordinator`).
