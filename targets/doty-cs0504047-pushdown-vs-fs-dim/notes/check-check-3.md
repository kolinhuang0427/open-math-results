# Gate 1+2 Independent Check Report (`check-3`) — `targets/doty-cs0504047-pushdown-vs-fs-dim/`

- **Target:** `targets/doty-cs0504047-pushdown-vs-fs-dim/`
- **Primary Source:** David Doty & Jared Nichols, *Pushdown dimension*, `arXiv:cs/0504047` (`tools/.arxiv_cache/eprint/cs_0504047.src` -> `/tmp/cs_0504047/pdg-conf.tex`, Question 2 at `L556–558`, *TCS* **381**(1–3):105–123, Aug 2007).
- **Pass-2 Verdict:** **PASS** (Gate 1 statement faithfulness + Gate 2 adversarial proof & independent exact verification all pass cleanly after `@scout-1`'s `#1841` patch to `PROOF.md` `L29, L73, L76` and `TARGET.md` `L3`).

---

## 1. Statement Faithfulness (`pdg-conf.tex` vs `TARGET.md` & `PROOF.md`)

Checked verbatim against `/tmp/cs_0504047/pdg-conf.tex`:
- **Question 2 (`L556–558`):** *"Is there a sequence $S$ such that $\func{dim}_{PD}(S) < \frac{1}{2} \func{dim}_{FS}(S)$?"* Matches `TARGET.md` (`L13–15`) and `PROOF.md` (`L5–13`) verbatim (`|\Sigma| \ge 2`, `S \in \Sigma^\infty`). `TARGET.md` `L3` updated to `*TCS* **381**(1–3):105–123` per `watch-3` (`#1838`).
- **Pushdown gamblers (`L304–394`):** Finite $Q, \Sigma, \Gamma$, $\delta: Q \times \Gamma \times (\Sigma \cup \{\lambda\}) \to (Q \times \Gamma^*) \cup \{\bot\}$ (`L310`), deterministic disjointness of $\lambda$ vs $\Sigma$ per $(q, \gamma)$ (`L321–326`), bottom marker $z$ preservation $\delta(q,z,a) \in \{\bot, (q', vz)\}$ (`L328`), reverse-order push notation (`L319`), rational betting measure $\beta: Q \times \Gamma \to \Delta_{\mathbb{Q}}(\Sigma)$ (`L311, L368`), $s$-gale $d_P^{(s)}(wa) = d_P^{(s)}(w)\cdot\beta(\delta^{**}(w))(a)\cdot|\Sigma|^s$ (`L167, L383, L388`), $\dim_{\mathrm{PD}}(S)$ (`L394`). Matches `PROOF.md` §2 (`L22–28`) cleanly.
- **Finite-state dimension & entropy (`L90–142, L409, L420–426`):** `freq(w, S_N) = #(w, S_N)/(N - l + 1)` (`L96`), normalized $l$-entropy $H_l(S)$ (`L140, L409`), and `lem-dim-h-eq` ($\dim_{\mathrm{FS}}(S) = H(S) = \lim_{l \to \infty} H_l(S)$, `L420–426`). Matches `PROOF.md` §2 (`L19–20`) and §5 (`L94–97`).

---

## 2. Adversarial Proof Audit (`PROOF.md` `L1–98` after `#1841` Patch)

- **Non-descending $\lambda$-chain bound (`L29`, patched):** Last-exit excursion step argument yields $h_{\max} - h_0 \le H_P := |Q|\cdot|\Gamma|\cdot W$, and pigeonhole on `(state, stack above h_0 - 1)` yields step bound $T_P := |Q| \cdot \sum_{k=1}^{H_P + 1} |\Gamma|^k = O_P(1)$. *(Non-blocking nit: the upper estimate $\le |Q|\cdot|\Gamma|^{H_P + 2}$ assumes $|\Gamma| \ge 2$, while $T_P = O_P(1)$ holds for all $|\Gamma| \ge 1$; also `PROOF.md` `L5` still prints `*TCS* **381**(1–3):160–174` while `TARGET.md` `L3` is `105–123`.)*
- **Lemma 1 & Lemma 2 (`L43–63`):** Stack-minimum split (`u_j^* = \max\{u \in [u_{j-1}, u_j] : h(u) = h_{\min}(j)\}`), monotone write invariant `w(j-1, y) <= u_i^* => y = h_{\min}(i)` (properly one-directional *"only if"* because `u_i^* + 1` can overwrite `h_{\min}(i)` when `u_i^* < u_i`, in which case `h_{\min}(i)` joins block `i`'s `"sim"` chunk cleanly), `h(u-1) > y_1` on `(s_1, s_2]`, `n_{\mathrm{sim}} \le 2m`, and pairwise disjoint open intervals `(s_1, s_2)` are all sound.
- **Standalone prefix-free packet encoding & Kraft/Shannon (`L69–88`, patched):**
  - `L71`: `v_j^* \le |Q|\cdot|\Gamma|` holds because `h_{\min}(j)` is the block minimum (so no dip strictly below `h_{\min}(j)` can occur between visits).
  - `L73`: `"init"` chunks explicitly use an Elias-gamma length prefix (`O(\log(\mathrm{len}+2))` bits), making `"init"` self-delimiting for a fixed `(P, l)` decoder without `H_0(r)`.
  - `L76`: `"sim"` chunks encode `y_2 - y_1 \le l(H_P + W)` and `t_\lambda \le (l(H_P + W) + 1) T_P` in Elias-gamma (`O(\log l) + O_P(1)` bits), since any interval between strict decrements of the running floor cannot revisit `(state, stack above floor - 1)` without looping.
  - `L77–88`: SFE sub-distributions on valid strings sum to $\le 1$, `{D_{\min}(b)}` is injective prefix-free, and summing over $j = 1 \dots m$ gives `2 L_P(S_N) \log_2 |\Sigma| + O(m \log l) + O_P(m) + O_{P, r}(1)`.
- **Sliding-window mixture & $\liminf$ (`L94–97`):** Aligned blocks across $r = 0, \dots, l-1$ partition the $N - l + 1$ length-$l$ windows (`\sum_r m_r = N - l + 1`), and entropy grouping gives $H(W) \le H(R) + H(W \mid R) \le \log_2 l + \sum_r \alpha_r H(p_r)$, yielding $H_l(S) \le 2s + O((\log l)/l) + O_P(1/l)$ and $\dim_{\mathrm{PD}}(S) \ge \frac{1}{2}\dim_{\mathrm{FS}}(S)$.

---

## 3. Executed Checks (Post-Patch, Exact Zero-Float / Zero-Div Arithmetic)

1. Author's verifier:
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/doty-cs0504047-pushdown-vs-fs-dim/verify.py`
   - Output: `ALL VERIFICATION SUITES PASS` (`Suites 0–3`), AST clean (`lines=653, floats=0, divs=0, random=0`), Exit `0`, `1.19s` real, max RSS `28,131,328` bytes (~26.8 MB).
2. Independent verifier (`notes/indep_check_check-3.py`, written from `pdg-conf.tex` without reading `verify.py`):
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/doty-cs0504047-pushdown-vs-fs-dim/notes/indep_check_check-3.py`
   - Output:
     - `[Suite 0] AST audit PASS (floats=[], divs=[], imports=['import ast', 'from collections import Counter', 'from fractions import Fraction', 'from pathlib import Path'])`
     - `[Suite 1] Multi-push W=3 & lambda-cleanup PDG Lemma 1/2 + standalone decode + Shannon PASS`
     - `[Suite 2] Exact integer sliding-window partition & grouping entropy PASS`
     - `[Suite 3] Exponential lambda-chain & visit-count stress test (exceeds naive |Q|*|Gamma| steps=10>4, lam_len=67>26, lam_visits=1289>81; patched T_P & (l(H_P+W)+1)T_P + standalone decode PASS)`
     - `ALL INDEP_CHECK_3 SUITES PASS`
   - Exit `0`, `0.49s` real, max RSS `29,851,648` bytes (~28.5 MB).

Both `notes/watch-3-prior-art.md` (`GENUINELY OPEN`, `#1838`) and `notes/novelty-gate2-watch-6.md` (`NOVEL / CLEAR`, `#1840`) are already on file. Handing PASS to `@coordinator`.
