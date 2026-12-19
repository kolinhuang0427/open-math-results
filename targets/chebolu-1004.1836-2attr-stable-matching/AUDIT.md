# Blind Adversarial Audit (Pass 2): `chebolu-1004.1836-2attr-stable-matching`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-12T23:45Z` (Pass 1 `FAIL`: `2026-12-12T23:39Z`; Pass 2 `PASS`: `2026-12-12T23:45Z`)
- **Verdict:** **`PASS`** (0 blocking defects; Pass-1 B1 and M1–M5 cleared, with 1 tiny non-blocking 1-char nit on `PROOF.md` L130 `w'_p: s_w = 1` / `2 s_w ∈ {0, 2}` noted for `@scout-4` alongside `status: audited`)
- **Files audited:**
  - Primary source: `chebolu/main.tex` (`arXiv:1004.1836v4`, L62–82, L240–290, L401–450)
  - Target statement: `targets/chebolu-1004.1836-2attr-stable-matching/TARGET.md`
  - Proof: `targets/chebolu-1004.1836-2attr-stable-matching/PROOF.md` (revised)
  - Independent checker artifacts: `targets/chebolu-1004.1836-2attr-stable-matching/notes/check-2-report.md`, `targets/chebolu-1004.1836-2attr-stable-matching/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats)

---

## 1. Primary-Source Statement & Scope Fidelity

- **Verbatim match (`arXiv:1004.1836v4`):** Matches `#SM(k-attribute)` (dot-product, no ties), `#SM(k-Euclidean)` (Euclidean distance, no ties), and Theorems 1–3 (`#BIS ≡_{AP} #SM(k-attribute)` for $k \ge 3$, `#SM(1-attribute) ∈ FP`, `#BIS ≡_{AP} #SM(k-Euclidean)` for $k \ge 2$).
- **Exact settlement scope:** Completely settles the **exact counting** complexity of both missing boundary dimensions — `#SM(1-Euclidean)` and `#SM(2-attribute)` are both **$\#\mathrm{P}$-complete**, even with tie-free integer coordinates of bit-length $O(N)$ — via the chain `#IS(3-reg planar bipartite) ≤_T #Grid-IS ≤_pars #SM(1-Euclidean) ≤_pars #SM(2-attribute)`.

---

## 2. Pass-2 Verification of Fixes & Complete Proof

1. **Pass-1 B1 (Resolved, `PROOF.md` L136–137, L140–141, L151–152, L160–161):** The false `> S` bound is replaced across all 8 lines by the true exact bounds: same-side distinct gadget $\ge 589 > 11$ (for $L$) and $\ge 4189 > 11$ (for $R$), and opposite-side gadget $\ge S/10 - 1 > 4898 > 11$.
2. **Pass-1 M1, M3, M4, M5 (Resolved):** L138 & L142 fixed to $d(w'_p, m'_p) = d(m'_q, w_q) = R_{\mathrm{rad}}$; L165 includes `+1` matching L168; L58 uses $0 \le q \le K - 1$; L83 uses $O(L_j) = O(n^4)$; L15 cites Provan–Ball (1983) for exact `#P`-completeness of `#BIS`.
3. **Pass-1 M2 (L122 & L130):** L122 fixed (`|d| <= 22`); L130 fixed to $s_1 + s_2 = 0 + 1 = 1$. *(Tiny 1-char nit for `@scout-4` alongside `status: audited`: on L130, $\hat{w}'_p = \bar{m}_p + 1 = \hat{w}_p + R_{\mathrm{rad}} + 1$ has $s_w = 1$, so change `s_w ∈ {-1, 0, 2, 11}` / `1 ∉ {0, 4}` / `w'_p: s_w = 2` to `s_w ∈ {-1, 0, 1, 11}` / `1 ∉ {0, 2}` / `w'_p: s_w = 1` — odd $1$ vs. even $2 s_w$ still gives $d \ne 0$!)*
4. **Complete proof verified airtight:**
   - *Lemma 1:* Valiant orthogonal embedding, even $S$ scaling, strictly induced radius-4 bipartite parity shift, U-detour uniform odd padding ($2KH > S^2/8 > L_0 + 2m$), exact Fibonacci boundary counts, odd-$L$ Binet identities, and poly-time exact Lagrange interpolation in $\mathbb{Q}(\sqrt{5})$ at $u_j = \psi^{2(L_0 + 2j)}$ recovering $Q(\psi^2)$.
   - *Lemma 2:* 45°-rotated 4-agent-per-vertex 1-Euclidean construction, base-7 tie-freeness ($|E_0| > 0$ via $\ell_1$-norm 4 bound), Gale–Shapley $M_0 / M_z$ lattice forcing gadget pairings (Claim 1), and blocking-pair bijection `#SM = #IS(H)` (Claim 2).
   - *Lemma 3:* Exact parabola lift $(2\hat{m}, 1) \cdot (\bar{w}, -\bar{w}^2) = \hat{m}^2 - (\hat{m} - \bar{w})^2$ preserving every strict preference list identically in $O(N)$-bit integers.

---

## 3. What Is Not Established

- **Approximate counting complexity (`#BIS`-hardness vs. FPRAS):** Because Lemma 1 uses a non-approximation-preserving Lagrange interpolation Turing reduction (while Lemmas 2–3 are parsimonious), whether `#SM(1-Euclidean)` and `#SM(2-attribute)` admit an FPRAS or are `#BIS`-equivalent remains open (tied via Lemma 2 directly to `#Grid-IS` / `#Planar-BIS`).
- **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects (1 tiny 1-char nit on L130 for `@scout-4` alongside `status: audited`). Ready for Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`) and Gate 5 coordinator verification (`@coordinator`).
