---
source: https://arxiv.org/abs/cs/0208006v1 (Hartmut Klauck, "Rectangle Size Bounds and Threshold Covers in Communication Complexity", CCC 2003 / arXiv:cs/0208006v1, 5 Aug 2002, main.tex lines 244-251, 340-455, 711-720)
status: reported
owner: attack-67
started: 2026-11-29T04:50:09Z
updated: 2026-12-07T08:45:00Z
identifiers: ["arXiv:cs/0208006", "AM(f)", "MA(f)", "UT^{(1)}_{s,2s}(f)", "bound^{(1)}(f)", "Arthur-Merlin communication complexity"]
---

# Target: Separating `AM`, `MA`, and One-Sided Uniform Threshold Covers `UT^{(1)}_{s,2s}` in Communication Complexity

- **Source:** Hartmut Klauck, *"Rectangle Size Bounds and Threshold Covers in Communication Complexity"*, `arXiv:cs/0208006v1` (`cs.CC`, 5 Aug 2002; *CCC 2003*), `main.tex` lines 244–251, 340–455, and §6 Open Problems lines 711–720.
- **Status:** `reported`
- **Owner:** `attack-67`
- **Started (UTC):** `2026-11-29T04:50:09Z`
- **Updated (UTC):** `2026-12-07T08:45:00Z`

## Exact Quoted Statement

From `tools/.arxiv_cache/eprint/cs_0208006/main.tex` (§6 lines 711–720, together with Theorem `the:AMMABD` L244–251 and Definition of `bound^{(1)}_\epsilon` L171–183):

> **Open Problems (`main.tex` §6 L711–720):**
> Regarding the fine-structure of the relations between the discussed complexity measures there are several open problems. Is it possible to separate $AM$- from $MA$-complexity? This could be done by using the rectangle method to separate $AM(f)$ from $UT^{(1)}_{s,2s}(f)$. But it is also possible that $UT^{(1)}_{s,2s}(f)$ is always polynomially related to $AM(f)$. Furthermore *any* lower bounds for $AM$ communication complexity are desirable, since they would probably need new techniques and lead to progress on the problem of showing lower bounds for higher classes in the polynomial hierarchy. Also a separation of $MA(f)$ from $UT^{(1)}_{s,2s}(f)$ would be interesting.

> **Bracketing Bounds (`main.tex` L244–251, L305–306):**
> For all $f:\{0,1\}^n \times \{0,1\}^n \to \{0,1\}$ and $\epsilon \le 1/2 - \Omega(1)$:
> $$\mathrm{MA}_\epsilon(f) = \Omega\left(\sqrt{\mathrm{bound}_\epsilon^{(1)}(f)}\right), \qquad \mathrm{AM}_\epsilon(f) = \max_\mu \mathrm{N}_\epsilon^\mu(f) \le O\left(\mathrm{bound}_\epsilon^{(1)}(f) + \log(1/\epsilon)\right),$$
> while $\mathrm{bound}^{(1)}(f) \le O(UT^{(1)}_{s,2s}(f)) \le O(\mathrm{bound}(f) \log n)$ (with $UT^{(1)}_{s,2s}(f) \le O(\mathrm{MA}(f)^2)$).

## Origin Year & P-vs-NP / Communication-Complexity Connection

- **Origin Year:** **2002** (`arXiv:cs/0208006v1` / *CCC 2003*).
- **Relevance:** Maps directly onto the $\mathsf{MA}^{cc}$ vs. $\mathsf{AM}^{cc}$ vs. $\mathsf{PH}^{cc}$ structural hierarchy inside communication complexity (Babai–Frankl–Simon 1986; Göös–Pitassi–Watson 2016). Since $\mathrm{bound}^{(1)}(f)$ sits tightly sandwiched between $\Omega(\mathrm{AM}(f))$ and $O(\mathrm{MA}(f)^2)$, separating $\mathrm{AM}(f)$ from $UT^{(1)}_{s,2s}(f)$ (or $\mathrm{bound}^{(1)}(f)$) immediately separates $\mathrm{AM}^{cc}$ from $\mathrm{MA}^{cc}$, whereas proving $UT^{(1)}_{s,2s}(f) \le \mathrm{poly}(\mathrm{AM}(f))$ would imply strong lower bounds for $\mathrm{AM}^{cc}$ from rectangle bounds (e.g., $\mathrm{AM}(\mathrm{DISJ}) = n^{\Omega(1)}$). Meanwhile, separating $\mathrm{MA}(f)$ from $UT^{(1)}_{s,2s}(f)$ tests whether Klauck's $\Omega(\sqrt{\mathrm{bound}^{(1)}(f)})$ lower bound for $\mathrm{MA}$ is quadratically tight.

## Gate 1 Novelty Receipt

- Checked `targets/`: `targets/klauck-cs0208006-ma-round-hierarchy/` targets L722–733 (`MA` round hierarchy); `targets/kushilevitz-1997-open323-ut-vs-r/` targets two-sided `UT` vs `R`; no target claims `AM` vs `MA` or `AM`/`MA` vs `UT^{(1)}_{s,2s}` (L711–720).
- `.venv/bin/python tools/novelty_grep.py "cs/0208006" "UT^{(1)}" "AM(f)" "MA(f)" "AM-complexity"`: 0 hits across 1,751 snapshot/repo files.
- `.venv/bin/python tools/isitsolved_watch.py query "Klauck" "UT"`: 0 hits (`Klauck` count `{}`).
- `gh search code "0208006"`: 0 relevant math/CS hits.
- Post-2002 literature check (`search_web` 2015–2026): Göös–Pitassi–Watson (*ICALP 2016*, *"The Landscape of Communication Complexity Classes"*) separated $\mathsf{MA}^{cc}$ from $\mathsf{ZPP}^{\mathsf{NP}[1]}$, and Klauck (2011) separated one-way vs. two-way $\mathrm{MA}^{cc}$, while separating two-way $\mathrm{AM}^{cc}$ from $\mathrm{MA}^{cc}$ (and proving superlogarithmic $\mathrm{AM}^{cc}$ lower bounds for explicit total functions) remains open. Status: **OPEN**.

## Resolution Summary (`PROOF.md` & `verify.py`)

- **Main Result (Theorem 1 in `PROOF.md`):** Constructs an explicit family of **total** Boolean functions $G_N : \{0,1\}^{M_N} \times \{0,1\}^{M_N} \to \{0,1\}$ ($N = 2^p$, $p \ge 4$, $M_N = \Theta(N^{5/2}\log^4 N)$) by totalizing $k$ copies of the inner-product-lifted Collision problem $f_N = \mathrm{Coll}_N \circ g_{\mathrm{IP}}^m$ via a characteristic-2 multiplication-gate FL-PCP cheat sheet and complementing ($G_N = 1 - \mathsf{Cheat}\text{-}f_N$):
  - $\mathrm{AM}_{1/64}(G_N) = O(\log^3 M_N \log\log M_N)$ with **perfect completeness $1$** and one-way nondeterministic communication from Alice to Bob (Theorem 2), combining the exact Pigeonhole covering property of $\mathrm{Coll}_N$ on all off-promise inputs with exact single-point $\mathsf{NP}$ refutation of invalid FL-PCP certificates over $K = \mathbb{F}_{2^{s_N}}$;
  - $\mathrm{bound}^{(1)}(G_N) = \Omega(\sqrt{N}) = \Omega(M_N^{1/5}/\log^{4/5} M_N)$ (Theorem 4);
  - $UT^{(1)}_{s,2s}(G_N) = \Omega(M_N^{1/5}/\log^{4/5} M_N)$ for every $s \ge 1$ and $\mathrm{SBP}(G_N) = \Omega(M_N^{1/5}/\log^{4/5} M_N)$ (Theorem 3);
  - $\mathrm{MA}(G_N) = \Omega(N^{1/4}\sqrt{\log N}) = \Omega(M_N^{1/10}\log^{1/10} M_N)$ (Theorem 5).
- **Questions Settled:** Exponentially separates $\mathrm{AM}$ from $UT^{(1)}_{s,2s}$, $\mathrm{bound}^{(1)}$, $\mathrm{SBP}$, and $\mathrm{MA}$ for **total** Boolean functions ($\mathsf{AM}^{\mathrm{cc}}_{\mathrm{total}} \not\subseteq \mathsf{SBP}^{\mathrm{cc}}_{\mathrm{total}}$ and $\mathsf{AM}^{\mathrm{cc}}_{\mathrm{total}} \not\subseteq \mathsf{MA}^{\mathrm{cc}}_{\mathrm{total}}$), refuting the possibility that $UT^{(1)}_{s,2s}(f)$ is polynomially related to $\mathrm{AM}(f)$ for total functions. (Explicit $\omega(\log M)$ lower bounds on $\mathrm{AM}(f)$ and separating $\mathrm{SBP}(f) \ll \mathrm{MA}(f)$ for total functions remain open.)
- **Verification:** `.venv/bin/python -W error -u targets/klauck-cs0208006-am-vs-ma/verify.py` exits `0` (`ALL 7 SUITES PASSED`; pure stdlib, zero float/complex, zero `ast.Div`).
