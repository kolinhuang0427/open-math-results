---
source: "Peter Bürgisser and Christian Ikenmeyer, 'Fundamental invariants of orbit closures' (arXiv:1511.02927v1 / J. Algebra 477, 2017, pp. 390-434), Section 4.4 (Problems pr:kmd-pos and pr:kmd-holes, lines 2375-2395)"
status: reported
owner: attack-1
updated: 2026-11-29T14:19:00Z
attack_started: 2026-11-29T08:19:42Z
reopened_at: 2026-11-29T10:01:41Z
identifiers:
  - "arXiv:1511.02927"
  - "J. Algebra 477 (2017) 390-434"
---

# Gaps and Minimal Positive Exponents in the Rectangular Kronecker Monoid $\mathcal{E}'(m)$

## Verbatim Problem Statements

From `tools/.arxiv_cache/eprint/1511.02927/main.tex` (Section 4.4, lines 2022–2030 and 2375–2395):

Definition (lines 2022–2030):
> $$ \dim \mathcal{O}(\otimes^3 \mathbb{C}^m)^{\mathrm{SL}_m^3}_{m\delta} = k_m(\delta), $$
> where $k_m(\delta) := k(m \times \delta, m \times \delta, m \times \delta)$ is the *Kronecker coefficient* assigned to three partitions of the same rectangular shape $m \times \delta := (\delta, \dots, \delta)$ ($m$ times). We therefore obtain that
> $$ \mathcal{E}'(m) = \{ \delta \in \mathbb{N} \mid k_m(\delta) > 0 \} \quad \text{if } m > 2, $$
> and its minimal positive element is $e'(m)$.

Problems and Remark (lines 2375–2395):
> **Problem (`pr:kmd-pos`):** How close is $e'(m)$ to $\sqrt{m}$ if $m$ is not a square?
>
> **Remark:** We note that $e'(m) = \lceil \sqrt{m} \rceil$ is false for $m=7$, which is the only counterexample for $m \le 16$. We have $e'(7) = 4$. We further note that a computation showed that $k_m(e'(m)) = 1$ for $m = 2, 3, 4, 5, 6, 8, 9, 14, 15, 16$, but $k_7(e'(7)) = k_7(4) = 14$, and $k_{10}(e'(10)) = k_{10}(4) = 13$, $k_{11}(e'(11)) = k_{11}(4) = 6$, $k_{12}(e'(12)) = 5$, $k_{13}(e'(13)) = 2$. So in general, we do not have $k_m(e'(m)) = 1$.
>
> **Problem (`pr:kmd-holes`):** Do we have $\mathcal{E}'(m) = \{0\} \cup (e(m) + \mathbb{N})$ if $m > 2$? In other words, are $1, 2, \dots, e(m) - 1$ the only possible gaps? (We have verified this for $m \le 12$.)

*(Notation note: In line 2392, `e(m)` is a typographical slip in `1511.02927` for `e'(m)`, since $e(m) = m a(m) e'(m)$ whereas $\mathcal{E}'(3) = \{0, 2, 3, 4, \dots\}$ with $e'(3) = 2$ and single gap $1$.)*

## Gate 1 Novelty Receipt

- Checked `.venv/bin/python tools/novelty_grep.py "1511.02927" "Fundamental invariants of orbit closures" "pr:kmd-holes" "k_m(\delta)"`: 0 hits.
- Checked `.venv/bin/python tools/isitsolved_watch.py query "1511.02927"` and `"rectangular Kronecker"`: 0 hits.
- Checked `gh search code "1511.02927" --limit 5`: `swsethuraman/gct` only treats `e(det_n) = n^2` (`Thm 3.15, Rem 3.27, Prop 3.28`); no hits on `pr:kmd-holes`, `pr:kmd-pos`, or $k_m(\delta)$.
- Downloaded and inspected `arXiv:1512.03798` (`kron_pleth_revision_AIM.tex`, Ikenmeyer–Panova 2015/2017): treats `g(\lambda, a \times b, a \times b)` (two rectangles + one hook/general $\lambda$), not three equal rectangles $k_m(\delta)$. Web searches (`2016–2026`) confirm `pr:kmd-holes` and `pr:kmd-pos` remain open.

## Summary of Initial Findings (`notes/scout-4-screen.md`)

1. **Exact Mirror Symmetry $k_m(\delta) = k_{\delta^2 - m}(\delta)$ (`0 <= m <= delta^2`):**
   Via Schur–Weyl branching of $\mathrm{SL}_\delta \times \mathrm{SL}_\delta \hookrightarrow \mathrm{SL}_{\delta^2}$ (`(g_1, g_2) \mapsto g_1 \otimes g_2`) and the $\mathrm{SL}_{\delta^2}$-duality $V_{m\times\delta}(\mathbb{C}^{\delta^2})^* \cong V_{(\delta^2-m)\times\delta}(\mathbb{C}^{\delta^2})$, we prove $k_m(\delta) = k_{\delta^2 - m}(\delta)$ for every $\delta \ge 1$ and $0 \le m \le \delta^2$. Verified exhaustively for $\delta = 3$ ($m=0..9$), $\delta = 4$ ($m=0..16$), and $\delta = 5$ ($m \in \{0..10\} \cup \{15..25\}$) in `notes/probe_kronecker.c`.
2. **Infinite Family of Counterexamples to $e'(m) = \lceil\sqrt{m}\rceil$ (`pr:kmd-pos`):**
   Since $k_2(\delta) = 0$ for every odd $\delta \ge 3$ (`1511.02927` L2036), mirror symmetry gives $k_{\delta^2 - 2}(\delta) = k_2(\delta) = 0$. Combined with `Theorem pro:km(1)`, $e'(\delta^2 - 2) \ge \delta + 1 = \lceil\sqrt{\delta^2 - 2}\rceil + 1$ for every odd $\delta \ge 3$ ($m = 7, 23, 47, 79, \dots$).
3. **Exact Determination of $e'(m)$ for $m \in [17, 36] \setminus \{23\}$:**
   Exact C computation (`notes/probe_kronecker.c`) finds $k_{17..25}(5) = [9854, 1456, 158, 21, 4, 1, 0, 1, 1]$, establishing $e'(m) = 5 = \lceil\sqrt{m}\rceil$ for $m \in [17, 25] \setminus \{23\}$ and $e'(23) \ge 6$. Mirror symmetry combined with $\mathcal{E}'(r) = \{0\} \cup (e'(r) + \mathbb{N})$ ($3 \le r \le 10$) further proves $k_m(6) = k_{36-m}(6) > 0$ and hence $e'(m) = 6 = \lceil\sqrt{m}\rceil$ for all $m \in [26, 36]$.

*(Prior-art note from `notes/lit-and-comp-h3.md`: Items 1 and 2 above were already published prior to this attack in Li–Zhang–Xia `arXiv:2111.07343` / LAA 2025 Thm. 3.1(2) and Amanov–Yeliussizov `arXiv:2202.11059` / IMRN 2023 Intro p. 3 & Thm. 5.1(ii), `arXiv:2312.17054` / Math. Z. 2025 Lem. 3.3, and are credited as known prior art in `PROOF.md`.)*

## Candidate Resolution (`PROOF.md`, `verify.py`)

Scoped per `@triage` (`#419`) to asymptotic `pr:kmd-pos` and its monoid-conductor corollary for `pr:kmd-holes`:

- **Theorem 1 & Corollary 1 (Real-Torus Positivity, zero complex contour deformation):** Via the exact $\mathrm{U}(\delta)^3$ Weyl integral for $k_m(\delta) = \dim(\bigwedge^{m\delta}((\mathbb{C}^\delta)^{\otimes 3}))^{\mathrm{SL}_\delta^3}$, Brascamp–Lieb variance concentration on the strictly log-concave Weyl chamber, integration-by-parts moment bounds, and a 4-disjoint-block outlier tail bound, $k_m(\delta) > 0$ for all $\delta \ge \delta_1$ and $|m - \delta^2/2| \le c_1\delta^{3/2}$, giving the first unconditional $\Theta(\sqrt{m})$ bound $\lceil\sqrt{m}\rceil \le e'(m) \le \lceil\sqrt{2m}\rceil$ for all $m \ge m_1$.
- **Theorem 2 & Corollary 2 (Steepest-Descent Contour & Monoid Conductor):** Using an explicit $C^2$ shift-invariant contour deformation $\eta_j(t) = -c(\frac{1}{\delta}\sum_b h(t_j-t_b) + \frac{1}{2\delta^2}\sum_{a,b} h(t_a-t_b))$ ($c = \frac{1-2p}{6}$) that cancels the cubic imaginary phase identically and makes the exact 6-term quartic $Q_4$ strictly negative definite on all equal/unequal clusters, $k_m(\delta) > 0$ for all $\delta \ge \delta_2$ (even or odd) and $C_0\delta^{5/3} \le m \le \delta^2 - C_0\delta^{5/3}$. This yields $\lceil\sqrt{m}\rceil \le e'(m) \le \sqrt{m} + C_0 m^{1/3} + C_0 + 1$ (resolving `pr:kmd-pos` asymptotically to $(1+o(1))\sqrt{m}$ unconditionally without Alon–Tarsi) and, by additive monoid closure from $[\delta_*(m), 2\delta_*(m)-1]$, $\{\delta \in \mathbb{Z} : \delta \ge \delta_*(m)\} \subseteq \mathcal{E}'(m)$ (zero holes above $\sqrt{m} + O(m^{1/3})$).
- **What remains open:** Positivity in the boundary strips $3 \le m < C_0\delta^{5/3}$ and $\delta^2 - C_0\delta^{5/3} < m \le \delta^2 - 3$, the exact value $e'(m) \in \{\lceil\sqrt{m}\rceil, \lceil\sqrt{m}\rceil + 1\}$ for all $m$, and absence of gaps inside the initial $O(m^{1/3})$-wide window $[e'(m) + 1, \delta_*(m) - 1]$ (`pr:kmd-holes` in full).
- **Exact verification:** `verify.py` (6 suites, 100% `int`/`Fraction`, self-AST zero-float checked) exits `0` and prints `PASS`.
