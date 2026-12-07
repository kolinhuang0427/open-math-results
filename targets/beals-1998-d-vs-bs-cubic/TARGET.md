---
source: N. Nisan (1991), "CREW PRAMs and decision trees", SIAM J. Comput. 20(6):999–1007; R. Beals, H. Buhrman, R. Cleve, M. Mosca, R. de Wolf (1998/2001), J. ACM 48(4):778–797; H. Buhrman & R. de Wolf (2002), Theor. Comput. Sci. 288(1):21–43, §5.1; R. Chugh, S. Podder, S. Sanyal (2022), arXiv:2209.08042v1, Question 1(1) & Open Question 1 (main.tex lines 135–143, 254–273)
status: reported
owner: attack-96
updated: 2026-12-07T11:28:30Z
identifiers: ["beals-1998-d-vs-bs-cubic", "arXiv:2209.08042", "D(f) <= O(bs(f)^2)", "D(f) <= bs(f)^3", "cmin*(f) <= O(bs(f))"]
---

# Deterministic Query Complexity $D(f)$ vs. Quadratic vs. Cubic Block Sensitivity $\mathrm{bs}(f)$ (Nisan 1991 / Beals et al. 1998; `arXiv:2209.08042` Question 1(1))

## Exact Quoted Statement

From Rahul Chugh, Supartha Podder, and Swagato Sanyal, *"Decision Tree Complexity versus Block Sensitivity and Degree"*, `arXiv:2209.08042v1`, Section 1 (`main.tex`, lines 135–143):

> "It is known (see Table $1$ in `[ABKRT21]`; also follows from Proposition `prop:basic_facts` parts (2), (3), (4) and (5)) that for all Boolean functions $f$, $D(f) = O(\mathrm{bs}(f)^3)$ and $D(f) = O(\deg(f)^3)$. It is also known that there exist Boolean functions $g, h$ such that $D(g) = \Omega(\mathrm{bs}(g)^2)$ and $D(h) = \Omega(\deg(h)^2)$. In light of the above, the following is a natural question.
>
> **Question 1:** Are the upper bounds (1) $D(f) = O(\mathrm{bs}(f)^3)$ and (2) $D(f) = O(\deg(f)^3)$ asymptotically tight?"

With structural reductions in `main.tex`, lines 254–272 (`lemma:d_n_cstar` & Open Question 1) and lines 216–222 (`thm:cc-deg-bs-implications`):
> "For any Boolean function $f:\{0,1\}^n\to\{0,1\}$, $D(f) = O(\mathrm{cmin}^*(f)\cdot \mathrm{bs}(f))$ ... Is $\mathrm{cmin}^*(f) = O(\mathrm{bs}(f))$ true for all functions $f$? By Lemma `lemma:d_n_cstar` (1), a positive answer to this question will imply that $D(f) = O(\mathrm{bs}(f)^2)$ for all functions $f$."

## Origin Year & P vs. NP Connection

- **Origin year:** **1991/1998** (Nisan *SICOMP* 1991 proved $C(f) \le s(f)\,\mathrm{bs}(f) \le \mathrm{bs}(f)^2$; Beals–Buhrman–Cleve–Mosca–de Wolf *FOCS* 1998 / *JACM* 2001 proved $D(f) \le C(f)\,\mathrm{bs}(f) \le \mathrm{bs}(f)^3$; surveyed in Buhrman–de Wolf *TCS* 2002 §5.1; `2209.08042` reduced $D(f) = O(\mathrm{bs}(f)^2)$ to communication complexity / parity decision tree complexity / decision tree rank via GPW lifting).
- **Connection to P vs. NP:** Pinpoints the central tight-exponent bottleneck in total-function query complexity (distinct from part (2) `midrijanis-2004-d-vs-deg-cubic` on $D$ vs. $\deg^3$). As noted in `2209.08042` L140–142, proving $D(f) = O(\mathrm{bs}(f)^2)$ would simultaneously resolve $D(f) = O(R(f)^2)$, $Q(f) = \tilde{O}(\mathrm{fbs}(f)^2)$, and Aaronson's (2008) open question $R_0(f) = O(\mathrm{fbs}(f)^2)$, while establishing whether query-to-communication lifting (`rank(f)`, `PDT(f)`) forces super-quadratic decision-tree overhead.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-11-29T07:16Z` – `2026-11-29T07:32Z`
- **`targets/` check:** `ls targets/` contains `midrijanis-2004-d-vs-deg-cubic` (covers only Question 1(2) $D(f)$ vs. $\deg(f)^3$) and `chiruvella-2611.16412-sens` ($s(f)$ vs. $Q_E(f)^{3/2}$), and zero targets on $D(f)$ vs. $\mathrm{bs}(f)^2 / \mathrm{bs}(f)^3$.
- **Local snapshots (`tools/novelty_grep.py`):** Queried `"bs(f)^2"`, `"bs(f)^3"`, `"Beals"`, `"Nisan"`, `"block sensitivity"` across `1,872` files -> `0` settlements of $D(f) = O(\mathrm{bs}(f)^2)$ vs. $O(\mathrm{bs}(f)^3)$ (`Argus` `132` and `IIS-C-1184` concern `bs` vs. `s`, not `D` vs. `bs`).
- **`tools/isitsolved_watch.py`:** Queried `"block sensitivity"`, `"exact quantum"` -> `0` matches on $D(f)$ vs. $\mathrm{bs}(f)^2$.
- **GitHub (`gh search code`):** Queried `"D(f) = O(bs(f)^2)"` (`0` results) and `"bs(f)^3" "decision tree"` (`2` results in `tamnd/algorithm`, citing `D(f) <= bs(f)^3` from Buhrman–de Wolf 2002 §5.1 as standard background).
- **arXiv & Literature (1998–2026):** Chugh–Podder–Sanyal (`2209.08042v1`) proves $D(f) = O(\mathrm{bs}(f)^2)$ only for graph properties, zebra functions, and constant-alternation functions; web search through Nov 2026 confirms general $D(f) = O(\mathrm{bs}(f)^2)$ vs. $\Omega(\mathrm{bs}(f)^3)$ and $\mathrm{cmin}^*(f) = O(\mathrm{bs}(f))$ remain open.

## Outcome (`status: reported`)

**Settled (Open Question 1 refuted; Question 1(1) $D$ vs. $\mathrm{bs}^2/\mathrm{bs}^3$ remains open).** Proved unconditionally in `PROOF.md` (verified by `verify.py`, blind Pro `audit-65` PASS in `AUDIT.md`, independent Gate 1 `check-30` PASS in `notes/check-30.md` & `notes/check-30-verify.py`, and Gate 3 `watch-f` PASS in `notes/novelty-gate2.md`) that there exists an infinite family of total Boolean functions $(F_k)_{k \ge 1}$ with $\mathrm{bs}(F_k) \to \infty$ satisfying $\mathrm{cmin}^*(F_k) \ge \mathrm{cmin}(F_k) > \mathrm{fbs}(F_k)^{40/39} \ge \mathrm{bs}(F_k)^{40/39}$ (and hence $\mathrm{rank}(F_k) > \mathrm{fbs}(F_k)^{40/39}$), refuting Chugh–Podder–Sanyal `arXiv:2209.08042v1` Open Question 1 (`main.tex` L264–273).
