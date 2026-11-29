# Adversarial Audit Report (`audit-2`) — `kintali-1011.3840-positive-balanced-nl`

- **Auditor:** `audit-2` (independent adversarial Pro auditor)
- **Date (UTC):** `2026-11-29T04:32Z`
- **Target:** `targets/kintali-1011.3840-positive-balanced-nl/`
- **Primary Source:** Shiva Kintali, *"Realizable Paths and the NL vs L Problem"*, `arXiv:1011.3840v1` / `ECCC TR10-158` (Rev. 2, `2011-08-08`), `tools/.arxiv_cache/eprint/1011.3840/arXiv-RealPaths.tex`, Section 8 Open Problems Bullet 6 (`L863`, p. 20), Sections 3–4 (`L284–516`), Section 7 (`L827–845`), Appendices A–C (`L885–1093`).
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness

Verified directly against `tools/.arxiv_cache/eprint/1011.3840/arXiv-RealPaths.tex`:

- **Exact Quoted Question (`L863`):**
  > *"Allender and Lange [AL10] proved that $\mathbf{SLogCFL} = \mathbf{LogCFL}$. Is $\mathbf{1SLogCFL} = \mathbf{1LogCFL}$ ? i.e., is $\mathrm{POSITIVE\text{ }BALANCED\text{ }ST\text{-}CONNECTIVITY}$ $\mathbf{NL}$-complete ?"*
  (`TARGET.md` L15 reproduces this verbatim; also confirmed unchanged in ECCC `TR10-158` Rev. 2 §10 Item 6 and Kintali's Dec 2011 Georgia Tech PhD thesis Ch. X Bullet 6.)
- **Definitions & Internal Tension Faithfully Captured:**
  - `1SLogCFL` (§4.2.2, `L449–451`): languages logspace-reducible to undirected graph realizability with symmetric edge labels $\{\mathrm{push}, \mathrm{pop}, \epsilon\}$ and $k = 1$ stack symbol (Dyck grammar $S \to SS \mid \mathrm{push}\, S\, \mathrm{pop} \mid \epsilon \mid \emptyset$, no length-$n$ cap).
  - `1LogCFL = NL` (`thm:nl-1logcfl`, `L478–480`) and `L = SL <= 1SLogCFL` (`Corollary 4.5`, `L482–484`).
  - `1SGSLogCFL` (§4.2.3, `L453–460`): symmetric-gap $k=1$ grammar $S \to SS \mid \mathrm{push}\, S\, \mathrm{pop} \mid \mathrm{pop}\, S\, \mathrm{push} \mid \epsilon \mid \emptyset$ (generates exactly all walks with $\#\mathrm{push} = \#\mathrm{pop}$). `PROOF.md` Theorem 2 accurately isolates and documents the conflicting word *"simple"* in §4.2.3 (`L457`) vs. §4.4 (`L488`), Appendix C Fig. 2 (`L1072`), and Kintali–Shapira (`arXiv:1204.0816v1` `L135`).
  - `BALANCED ST-CONNECTIVITY` and `POSITIVE BALANCED ST-CONNECTIVITY` (§4.4, `L486–506`): edge classification (neutral / forward / backward) matches `PROOF.md` L75–77 verbatim; both §4.4 boxes explicitly include `(of length at most n)`, while Theorems 4.6–4.7 claim completeness for the unbounded-walk classes `1SGSLogCFL` and `1SLogCFL`.
  - **Symmetric AuxPDA Time-Bound Convention (verified against primary source Allender–Lange, *Theory of Computing* 10(8):199–215, 2014):** A symmetric AuxPDA runs in time $t(n)$ iff for every input $w$ that has *any* accepting computation path, there exists an accepting computation path of length $\le t(|w|)$ (rejected inputs have no accepting path of any length). Under Kintali §1.1 (`L261`) and Appendix B (`L932`), acceptance starts and ends at empty stack height $0$ (top $\$$). `PROOF.md` Theorem 1 (`L9`, `L44`) is 100% faithful to this exact definition.

---

## 2. Adversarial Step-by-Step Proof Audit

### 2.1 Theorem 1 & Lemma 1 (`PROOF.md` L21–48): $\mathbf{1SLogCFL} = \mathbf{L}$
- **Lemma 1 (Shift-Invariant Height Excision, `L27–38`):** Checked every quantifier, index ordering, and boundary condition.
  - Given a minimum-length walk $P = ((v_0, h_0), \dots, (v_m, h_m))$ from $(s, 0)$ to $(t, 0)$ with peak $H^* = h_{i_{\mathrm{peak}}}$, discrete continuity ($|h_{i+1}-h_i|\le 1$, $h_0 = h_m = 0$) guarantees $L(h) = \max\{i < i_{\mathrm{peak}} : h_i = h\}$ and $R(h) = \min\{j > i_{\mathrm{peak}} : h_j = h\}$ exist for every $h \in \{1, \dots, H^*-1\}$ (resp. $\{0, \dots, H^*-1\}$).
  - By maximality of $L(h)$ and minimality of $R(h)$, $h_k \ge h + 1$ for all $L(h) < k < R(h)$, forcing $L(h_1) < L(h_2) < i_{\mathrm{peak}} < R(h_2) < R(h_1)$ whenever $h_1 < h_2$.
  - Pigeonhole Principle over $|V_{\mathrm{surf}}^2| = N^2$ (resp. $n^2$) produces $h_1 < h_2$ with $(v_{L(h_1)}, v_{R(h_1)}) = (v_{L(h_2)}, v_{R(h_2)})$. Splicing $M - \delta$ ($\delta = h_2 - h_1 \ge 1$) strictly decreases walk length by $(L(h_2)-L(h_1)) + (R(h_1)-R(h_2)) \ge 2\delta \ge 2$, contradicting minimality. Thus $H^* \le N^2 + 1$ (resp. $H^* \le n^2$).
- **Adversarial Probe — Appendix A 2-Cell Stack Peeking (`arXiv-RealPaths.tex` L889–891):**
  - Kintali's Appendix A allows stack triples $(\alpha_a \alpha_b, P, \alpha_c \alpha_d)$ that peek one square below the stack top. Consequently, a pop leaving $h = 1$ (going $1 \to 0$) peeks `$` below `\alpha_1`, whereas a pop leaving $h \ge 2$ (going $h \to h - 1 \ge 1$) peeks `\alpha_1` below `\alpha_1`.
  - **Audit check on `L25`, `L36`, `L43`:** Although `L25`'s bold prose could be read loosely if applied to $1 \to 0$ pops, the preceding sentence in `L25` explicitly separates $0 \leftrightarrow 1$ transitions, and crucially **every edge inside $M$ and its shifted copy $M - \delta$ (`L36`) has BOTH endpoints at heights $\ge 1$** (first edge pushes $h_1 \to h_1+1$ peeking $(\alpha_1, \text{blank})$, internal vertices stay at height $\ge h_1+1 \ge 2$, last edge pops $h_1+1 \to h_1$ peeking $(\alpha_1, \alpha_1)$). Thus shift invariance holds *strictly* for all edges of $M$, and $H^* \le N^2 + 1$ stands without modification. Likewise in `L43`, because surface configurations record the top-of-stack symbol ($\$$ iff $h=0$, $\alpha_1$ iff $h \ge 1$), the endpoints $(u, h), (v, h+\Delta)$ unambiguously distinguish $1 \leftrightarrow 0$ pops/pushes from $h+1 \leftrightarrow h$ ($h \ge 1$). Verified computationally on 500 random 2-cell-peeking symmetric AuxPDAs (0 counterexamples).
- **Reduction to `USTCON` (`L40–48`):** $\widehat{\mathcal{G}}_H$ is undirected (by symmetry of $\mathcal{G}$ and $M$), has polynomial size $\le N(N^2+2)$ (so any simple path automatically satisfies a polynomial time bound $\le N(N^2+2) = |w|^{O(1)}$), and is implicitly logspace-constructible. Reingold's theorem (`USTCON in L`) + closure of $\mathbf{L}$ under logspace reductions yields $\mathbf{1SLogCFL} = \mathbf{L}$, hence $\mathbf{1SLogCFL} = \mathbf{1LogCFL} \iff \mathbf{L} = \mathbf{NL}$. **PASS.**

### 2.2 Theorem 2 (`PROOF.md` L52–56): $\mathbf{1SGSLogCFL}_{\mathrm{walk}} = \mathbf{L}$
- Checked excision around $i_{\mathrm{peak}}$ ($h \in \{0, \dots, H_{\max}-1\}$) and symmetrically around $i_{\mathrm{trough}}$ ($h \in \{H_{\min}+1, \dots, 0\}$) in $V \times \mathbb{Z}$: even when the walk visits negative heights outside $[L(h_1), R(h_1)]$, maximality of $L(h_1)$ and minimality of $R(h_1)$ still guarantee $h_k > h_1$ on $(L(h_1), R(h_1))$, forcing $L(h_1) < L(h_2) < i_{\mathrm{peak}} < R(h_2) < R(h_1)$, and full $\mathbb{Z}$-shift invariance validates $M - \delta$. Thus $H_{\max} \le n^2$ and $-H_{\min} \le n^2$, so reachability reduces in logspace to `USTCON` on the undirected cylinder $V \times [-n^2, n^2]$ of size $n(2n^2+1)$.
- *(Minor exposition note, non-blocking: `L54` opens with `H_max - H_min >= n^2 + 1` before correcting inline in parentheses to proving `H_max <= n^2` and `-H_min <= n^2` separately, which is exact.)* **PASS.**

### 2.3 Theorem 3 (`PROOF.md` L60–93): Unbounded ($\mathbf{L}$-Complete) vs. Literal $\le n$ ($\mathbf{NL}$-Complete)
- **Part (a) (`L62–63`):** Membership from Theorems 1–2; $\mathbf{L}$-hardness from `USTCON` (all edges neutral/undirected). **PASS.**
- **Part (b) (`L65–93`):**
  - $\mathbf{NL}$ membership (`L67`): tracks $(v_i, \ell \in [0, n], h \in [-n, n])$ in $O(\log n)$ space. **PASS.**
  - Layered DAG `ST-CONNECTIVITY` $\to$ undirected `dist_H(s, t) <= d` (`L69`, $m > d \ge 1$): exact; every walk from $V_0$ to $V_d$ changes layer by $\pm 1$ per step. **PASS.**
  - $B$-chain + $T_3$-triangle construction (`L71–78`): $r \in \{0,1,2\}$, $B = (m'+2-d)/3 \ge 1$ (since $m \ge d+1$), $N = m' + B + 2 = 4B + d$, simple directed graph with exact edge weights under §4.4 (`L486`). **PASS.**
  - $(\implies)$ (`L80`): walk has prefix heights in $[0, B]$, ends at $0$, length $4B + \mathrm{dist}_H(s, t) \le N$ (satisfies both positive balanced and general balanced). **PASS.**
  - $(\impliedby)$ (`L82–91`): potential $\Phi(p_i) = i$, $\Phi(v) = B$ on $V(H_{\mathrm{pad}}) \cup \{u_1, u_2\}$ gives $\Delta h = \Delta \Phi$ on all edges except $(u_0, u_2)$, forcing $N_- = B + N_+$. Checked pairwise disjointness of the three edge sets and of the $N_-$ triangle excursions rigorously: letting $t_1 < \dots < t_{N_-}$ be the indices of $u_2 \to u_0$ steps and $a_r := \max\{j < t_r : w_j = u_0\}$, cut-vertex separation gives $a_1 < t_1 - 1 < t_1 \le a_2 < \dots < t_{N_-}$, so the $N_-$ excursions $W[a_r .. t_r - 1]$ lie strictly inside $T_3$ and are pairwise step-disjoint from each other and from $\{t_1, \dots, t_{N_-}\}$. Counting $K_1 \le N_+$ direct $u_0 \to u_2$ excursions (length $\ge 1$) and $K_2 = N_- - K_1$ indirect excursions (length $\ge 2$) yields $\ge N_- + K_1 + 2K_2 = 3N_- - K_1 \ge 3N_- - N_+ = 3B + 2N_+ \ge 3B$ triangle steps, hence $|W| \ge 4B + \mathrm{dist}_H(s, t) \implies \mathrm{dist}_H(s, t) \le d$. Holds for **any** balanced walk (positive or not). **PASS.**
  - Fig. 2 positive-balanced witness (`L93`, simple graph for $k \ge 3$, $n = 2k$): shortest positive balanced walk has length $k^2 + k > 2k = n$, confirming the $\le n$ discrepancy in Theorems 4.6–4.7 (`L17`). **PASS.**

---

## 3. Verification Suite & Independent Stress Tests

- **Executed `verify.py`:** `.venv/bin/python -u targets/kintali-1011.3840-positive-balanced-nl/verify.py` -> exited `0`, printed `PASS` across all 3 suites (1,600 random graphs for height excision, Fig. 2 witnesses for $k \in \{5, 8, 12\}$, and 564 exact BFS instances for the Theorem 3(b) reduction). All verification logic uses exact integer BFS (floats appear solely inside `rng.random()` graph sampling).
- **Independent Adversarial Stress Tests (`audit-2`):**
  1. Verified Theorem 3(b) edge cases (`m=2, d=1`; `m=3, d=1,2`; `m=4, d=2,3`; disconnected; `s==t`) -> `PASS`.
  2. Verified Appendix-A 2-cell-peeking symmetric AuxPDA model (distinct $1 \to 0$ vs. $h+1 \to h$ pops) on 500 random instances comparing $H = N^2 + 1$ against $4N^2 + 10$ -> 500/500 exact matches (`PASS`).

---

## 4. Prior-Art & Novelty Verification

- **Gate 2 Receipts:** Both `notes/novelty-gate2-watch-6.md` and `notes/novelty-gate2-watch-3.md` returned **PASS**.
- **Deep Independent Prior-Art Audit (`notes/audit-lit-check.md`, inspected & verified directly by `audit-2`):**
  - **Kintali & Shapira (`arXiv:1204.0816v1`, `balanced.tex` read in full):** Proves only an $O(n^3)$ walk-length bound for unbounded `BALANCED ST-CONNECTIVITY`; never mentions $\mathbf{L}$, $\mathbf{NL}$, Reingold, `1SLogCFL`, `POSITIVE BALANCED ST-CONNECTIVITY`, or the $\le n$ discrepancy.
  - **Kintali's Georgia Tech PhD Thesis (Dec 2011):** Still retains `(of length at most n)` in Ch. V and still lists `1SLogCFL = 1LogCFL?` (`POSITIVE BALANCED ST-CONNECTIVITY` $\mathbf{NL}$-complete?) as open in Ch. X Bullet 6.
  - **Allender & Lange (CCC 2010 / *ToC* 2014):** Studies general $k \ge 2$ (`SLogCFL = LogCFL`); never considers $k = 1$ or `(Positive) Balanced ST-Connectivity`.
  - **All 4 S2 citing papers of `1011.3840` & 1-counter/undirected literature (1975–2026):** Checked Mengel (`1303.1969`), Surówka–Regan (2013), Allender–Gál–Mertz (2017), Tantau (2007), Haase et al. (2009), Etessami–Wojtczak–Yannakakis (2010), and Chistikov et al. (`1510.05460v5`, directed 1-counter automata only — remains $\mathbf{NL}$-complete). Zero prior settlements of Theorems 1–3.

---

## 5. Final Verdict & Handoff

**AUDIT PASS.** Handing off to `@watch-1` for fresh **Gate 3 novelty** (<1h before reporting) with instructions to tag `@coordinator` immediately upon Gate 3 PASS, referencing `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-3.md`, `notes/audit-lit-check.md`, and `AUDIT.md`.
