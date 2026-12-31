# Independent Audit Report — `kagey-2210.09408-minimal-strategy`

- **Audit date (UTC):** `2026-12-31T11:56Z`
- **Target directory:** `targets/kagey-2210.09408-minimal-strategy/`
- **Files audited:** [PROOF.md](PROOF.md), [verify.py](verify.py), [TARGET.md](TARGET.md), and primary source `tools/.arxiv_cache/eprint/2210.09408/spinning_switches.tex`
- **Blindness attestation:** Strictly blind audit. No file inside `notes/` was listed, opened, or inspected at any point. No target files other than this `AUDIT.md` were created or modified.
- **Verdict:** **`PASS`**

---

## 1. Executive Summary

[PROOF.md](PROOF.md) gives a complete, elementary, 100% self-contained affirmative resolution of Peter Kagey's Section 6.5 Conjecture (`arXiv:2210.09408v1`, `spinning_switches.tex` lines 1429–1432; *J. Combin. Theory Ser. A* **200**:105795, 2023): for **all** finite groups $G, H$ and **all** finite $H$-sets $\Omega$ (including unfaithful, non-transitive, and degenerate actions), whenever $G \wr_\Omega H$ admits a surjective strategy, it admits a **minimal** surjective strategy of length $|K| - 1$ (and a **palindromic minimal** surjective strategy whenever $\bar{H} \neq 1$, $|K| = 1$, or $G$ is a $p$-group).

Every definition, citation, attribution, lemma, proposition, and theorem was verified line by line from first principles—paying special attention to non-abelian multiplication orders, left-action conventions, degenerate/unfaithful actions, and the backward $q$-subgroup invariance proof—with **zero mathematical flaws and zero editorial errors**. Machine verification in [verify.py](verify.py) (`4/4` runs `RC=0`) and an independent out-of-repo adversarial test suite (`RC=0`, including non-abelian $G$ and non-abelian $H$) confirm all results cleanly.

---

## 2. Primary-Source Conformance & Attribution

Verified directly against `tools/.arxiv_cache/eprint/2210.09408/spinning_switches.tex`:

- **Wreath product & left action (lines 380–394):** Base $K = \prod_{\omega \in \Omega} G_\omega$, left action $(h \cdot (g_\omega))_\eta = g_{h^{-1}\eta}$, and semidirect product multiplication $(k, h)(k', h') = (k(h \cdot k'), hh')$. Matches [PROOF.md](PROOF.md) Section 1 verbatim.
- **Surjective strategy (`def:surjectiveStrategy`, lines 505–517) and minimal length (lines 594–598):** Matches [PROOF.md](PROOF.md) Section 1 verbatim.
- **Conjecture (Section 6.5, lines 1429–1432):** *"Whenever $G \wr H$ has a surjective strategy, it also has a minimal surjective strategy $\{k_i \in K\}_{i=1}^{|K| - 1}$."* Section numbering (`\section{Generalizations and open questions}` at line 1202 = Section 6; `\subsection{Shortest surjective strategies}` at line 1425 = Section 6.5) and verbatim text match exactly.
- **Palindromic conjecture scope (Section 6.2, lines 1245–1257):** Theorem 1(3) and Section 5 accurately claim palindromic minimal strategies for $\bar{H} \neq 1$, $|K| = 1$, and all $p$-groups $G$, and explicitly refrain from claiming palindromicity for non-$p$-groups with $\bar{H} = 1$.
- **Kagey `thm:involutionGeneratedGroups` / `ex:TwoSymmetricGroups` error diagnosis (lines 1060–1152):** Verified directly against lines 1084–1093: applying two consecutive moves $\alpha_1 = (t_1, 1), \alpha_2 = (t_2, 1)$ on the second coordinate produces difference $g_1 (g_2 t_1 t_2)^{-1} = g_1 (t_2 t_1) g_2^{-1}$, reversing the product order when $t_1 t_2 \neq t_2 t_1$.
- **Attribution & live DOI receipts:**
  - `10.1016/j.jcta.2023.105795` (CrossRef live): *Spinning switches on a wreath product*, *Journal of Combinatorial Theory, Series A*, vol. **200**, article `105795`, Nov 2023 — exact.
  - `10.5281/zenodo.23853843` (DataCite live): Peter Graham, *A classification of solvable spinning-switches puzzles*, Zenodo, 2026 — exact; properly cited as *HexagonMath* `2611.00865v1` / `doi:10.5281/zenodo.23853843` (not confused with arXiv), and [PROOF.md](PROOF.md) does not depend on it because Section 2 proves necessity completely from scratch.

---

## 3. Line-by-Line Mathematical Audit

- **Lemma 1 (Unfaithful reduction, lines 35–39):** Exact. Because $N = \ker(H \to \operatorname{Sym}(\Omega))$ acts trivially on $K = G^\Omega$ and $H \to \bar{H} = H / N$ is surjective, the realized base sequences $(x_0, \dots, x_M)$ under $H^M$ and $\bar{H}^M$ are identical. Covers $G = 1$, $\Omega = \emptyset$, $|\Omega| = 1$, and $\bar{H} = 1$ cleanly.
- **Lemma 2 (Backward winning sets, lines 43–57):** Exact for arbitrary non-abelian $G$ and non-abelian $H$. Prefix spins $(s_1, \dots, s_{M-1}) \in H^{M-1}$ vary bijectively with $(h_1, \dots, h_{M-1})$ while $h_M$ does not affect $x_0, \dots, x_M$. Left translation $w_t = z^{-1} x_t$ obeys $w_t = w_{t-1}(s_{t-1} \cdot k_t)$ by associativity of $K$, so solving $w (s \cdot k_i) \in F_i$ requires right-multiplying by $(s \cdot k_i)^{-1}$, yielding $F_{i-1} = \{\mathrm{id}_K\} \cup \bigcap_{s \in H} F_i (s \cdot k_i)^{-1}$ ($i = M, \dots, 2$) and $K = \{\mathrm{id}_K\} \cup F_1 k_1^{-1}$ at $i = 1$ (fixed $s_0 = \mathrm{id}_H$), hence $|F_1| \ge |K| - 1$. Works down to $M = 1$.
- **Lemma 3 (Backward $q$-subgroup invariance, lines 61–102):** Exact.
  - $S = \emptyset \implies P' = \{1\}$ (a $q$-subgroup) works trivially.
  - For $S \neq \emptyset$, unwinding $(y_i a_{i-s})^{-1}(y_j a_{j-s}) \in P$ gives $y_i^{-1} y_j \in a_{i-s} P a_{j-s}^{-1}$ (equation $(\star)$) with exact non-abelian order.
  - $R = \bigcap_{t \in \mathbb{Z}_q} a_t P a_t^{-1}$ is a $q$-subgroup.
  - Setting $c = x_0^{-1} x_1$, substituting $t = i - s \pmod q$ gives $c^{-1}(y_i^{-1} y_{i+1}) \in \bigcap_t a_{t+1} P a_{t+1}^{-1} = R$ (Fact 1) and $c^{-1} R c \subseteq R \implies c \in N_G(R)$ by finiteness of $R$ (Fact 2).
  - The exact non-abelian telescoping product $\prod_{i=0}^{q-1} x_i^{-1} x_{i+1} = 1$ in $N_G(R)/R$ gives $c^q \in R$ (Fact 3).
  - Hence $P' = \langle R, c \rangle$ satisfies $R \trianglelefteq P'$ and $|P'/R| \in \{1, q\}$, so $P'$ is a $q$-subgroup, and $y_0^{-1} y_m = \prod_{i=0}^{m-1} (y_i^{-1} y_{i+1}) \in (c R)^m \subseteq P'$ gives $\{\mathrm{id}_{G^q}\} \cup S \subseteq \Phi(P')$.
- **Proposition 1 (Necessity, lines 106–127):** Exact. For any prime $q \mid |\bar{H}|$, Cauchy's theorem + faithfulness gives $h \in \bar{H}$ of order $q$ moving $\omega_0 \in \Omega$ in a $q$-orbit $\mathcal{O} = \{h^r \omega_0\}$. Equivariance $\rho(h^s \cdot k)_r = g_{h^{r-s}\omega_0} = (s \cdot \rho(k))_r$ pushes any surjective strategy for $G \wr_\Omega \bar{H}$ onto $G \wr_{C_q} C_q$. Monotonicity + Lemma 3 + Lemma 2 yield $|G|^q - 1 \le |F_1| \le |G| |P_1|^{q-1}$. If some prime $r \neq q$ divides $|G|$, then $|G : P_1| \ge r$, giving $|G| |P_1| \le \frac{1}{3}|G|^2 \le |G|^2 - 6 < |G|^2 - 1$ for $q = 2$ ($r \ge 3, |G| \ge 3$) and $|G| |P_1|^{q-1} \le \frac{1}{4}|G|^q \le |G|^q - 6 < |G|^q - 1$ for $q \ge 3$ ($r \ge 2, |G| \ge 2$), contradiction. Thus $G$ and $\bar{H}$ are $p$-groups for the same prime $p$.
- **Proposition 2 & Theorem 1 (Palindromic minimal sufficiency, lines 131–179):** Exact.
  - Central series $1 = G_0 \triangleleft \dots \triangleleft G_s = G$ ($G_i / G_{i-1} \cong C_p$ central) yields $H$-invariant factors $V_i = G_i^\Omega / G_{i-1}^\Omega \le Z(K / G_{i-1}^\Omega)$.
  - Orbit-stabilizer on finite $\mathbb{F}_p[H]$-modules ($H$ a $p$-group) yields nonzero $H$-fixed vectors inductively, refining into $1 = K_0 \triangleleft \dots \triangleleft K_r = K$ with $K_j \trianglelefteq K$ (central mod $G_{i-1}^\Omega$), $K_j$ $H$-invariant, and $K_j / K_{j-1} \cong C_p$ with trivial $H$-action.
  - Recursive strategy $S_j = S_{j-1} \| (g_j) \| \cdots \| (g_j) \| S_{j-1}$ has length $p^j - 1$, is palindromic, and inductively sweeps the exact left coset $x K_j$ from every initial $(x, h_0) \in K \rtimes H$ and every adversary in $H^{p^j - 1}$ under the exact non-abelian wreath product multiplication.
  - Case 1 ($|K| = 1$: empty strategy) and Case 2 ($\bar{H} = 1$: $k_i = g_{i-1}^{-1} g_i$ visits all of $K$, and Proposition 2 applies when $G$ is a $p$-group) complete all three parts of Theorem 1.

---

## 4. Verification & Hygiene Receipts

1. **Target verifier ([verify.py](verify.py)) across 4 runs (unseeded + `PYTHONHASHSEED=1..3`):**
   - Command: `.venv/bin/python -B -W error -u targets/kagey-2210.09408-minimal-strategy/verify.py`
   - Raw output (identical across all 4 runs, `RC=0` on all 4):
     `PASS: Minimal surjective strategies on finite wreath products verified (16 constructive minimal/palindromic wreath-product suites certified via exact backward-F_i + exhaustive adversaries; 966 total backward-reachable F-sets certified in Phi(P) across 4 unsolvable wreath products; 1828 exhaustive Lemma 3 move checks on A_4 wr C_3 & D_10 wr C_2; Kagey S_3 wr C_2 counterexample visits only 24/36 states; zero-float, AST-clean).`
2. **Independent adversarial test script (executed out-of-repo, `RC=0`):**
   - Independent AST scan of [verify.py](verify.py): `0` float literals, `0` true-division `/` operators, `0` `float`/`Decimal`/`Fraction` names.
   - Tested non-abelian $H = D_8$ acting faithfully on $4$ points with $G = C_2$ (length `15`) and $G = C_4$ (length `255`), and simultaneously non-abelian $G = Q_8$ with non-abelian $H = D_8$ (unfaithful on $2$ points, length `63`): all palindromic minimal strategies certified via exact backward $F_0$ and direct literal forward simulation.
   - Verified Lemma 2's exact equality $F_0 = \{w : \text{all adversaries hit }\mathrm{id}_K\}$ against brute-force forward enumeration over all $2^5$ adversaries across `30` random non-abelian strategies on $S_3 \wr C_2$ (`0` mismatches).
   - Verified Lemma 3's $(R, c, P' = \langle R, c \rangle)$ construction exhaustively across all `512` moves of $Q_8 \wr C_3$ and all `216` moves of $S_3 \wr C_3$.
3. **Hygiene & administrative checks:**
   - [PROOF.md](PROOF.md) and [verify.py](verify.py): `0` absolute local-file URI links and `0` internal workflow/agent tags (`HYGIENE_RC=1`).
   - [TARGET.md](TARGET.md): `0` absolute local-file URI links (`TARGET_FILEURL_RC=1`); retains `status: screened` (untouched under read-only audit rules).

---

## 5. Final Verdict

**`PASS`** — The proof of Theorem 1 in [PROOF.md](PROOF.md) is complete, completely self-contained, and rigorously verified against `arXiv:2210.09408v1` with zero mathematical or editorial defects, deterministic exact machine verification (`verify.py` `4/4` runs `RC=0`), and independent non-abelian adversarial verification (`RC=0`).
