# Blind Adversarial Audit (`audit-3`) — `selivanov-1304.1239-root-card-explicit-reduction`

- **Auditor:** `audit-3` (Pro), strictly blind (`notes/` was **not** opened or listed).
- **Files inspected:** Primary arXiv source [`tools/.arxiv_cache/eprint/1304.1239/1304.1239v1.tex`](../../tools/.arxiv_cache/eprint/1304.1239/1304.1239v1.tex) (`L2450–2520`), [`TARGET.md`](TARGET.md), [`PROOF.md`](PROOF.md), [`verify.py`](verify.py).
- **Independent verifier rerun:** `.venv/bin/python -B -W error -u targets/selivanov-1304.1239-root-card-explicit-reduction/verify.py` → **exit code `0`** (`PASS sym_n2_n3k1=ok cubic_disc=7 partition_cases=57 cauchy_binet=46 kernel_witnesses=116 ast=clean`).
- **Verdict:** **`PASS`** (0 blocking defects, 0 editorial nits; completely airtight, elementary, self-contained resolution of Selivanov 2013 Section 10 p. 26 for all $n \ge 1$).

---

## 1. Verbatim Statement & Primary Source Fidelity

- Verified verbatim against `tools/.arxiv_cache/eprint/1304.1239/1304.1239v1.tex` (`L2461–2490`, Section 10, p. 26):
  - **Explicit reducibility (`L2461–2464`):** $A : X \to k$ is *explicitly reducible* to $B : Y \to k$ iff $A = B \circ f$ for a continuous function $f : X \to Y$.
  - **Open question (`L2470–2490`):** For $n \ge 1$, $\mathbb{P}_n \cong \mathbb{C}^n$ is the space of monic degree-$n$ complex polynomials $p(z) = a_0 + a_1 z + \cdots + a_{n-1} z^{n-1} + z^n$, $c(z_0, \dots, z_{n-1}) = |\{z_0, \dots, z_{n-1}\}|$, and $r(p) = |\{w \in \mathbb{C} : p(w) = 0\}|$; *"We do not know whether $r$ is explicitly reducible to $c$..."*
  - Exact verbatim match in `TARGET.md` and `PROOF.md`. Clearly distinct from Section 8 of the same paper.

---

## 2. Mathematical Soundness Audit

- **Base Case $n = 1$ (`PROOF.md` L33–34): PASS.** Every $p(z) = a_0 + z \in \mathbb{P}_1$ has unique root $-a_0$, so $r(p) = 1$; $f(p) = (0) \in \mathbb{R}^1 \subseteq \mathbb{C}^1$ is an integer-coefficient constant polynomial with $c(f(p)) = 1 = r(p)$.
- **General Case $n \ge 2$ (`PROOF.md` L36–99): PASS.**
  - **Truncated Sylvester map $\Phi_{p, k}$:** For $1 \le k \le n - 1$, $\Phi_{p,k}(u, v) = u p + v p' : \mathbb{C}[z]_{<k} \times \mathbb{C}[z]_{<k+1} \to \mathbb{C}[z]_{<n+k}$ is well-defined (since $\deg(u p) \le n + k - 1$ and $\deg(v p') \le n + k - 1$), represented by $M_k(p) \in \mathbb{C}^{(n+k) \times (2k+1)}$ with $2k + 1 \le n + k$ and entries in $\mathbb{Z}[a_0, \dots, a_{n-1}]$.
  - **Lemma 1 ($\ker(\Phi_{p,k}) \neq \{(0, 0)\} \iff r(p) \le k$, `L50–69`):** Factoring $p = \prod_{s=1}^r (z - w_s)^{m_s}$ gives $p = g p_0$ and $p' = g q$ with $g \neq 0$, $\deg(p_0) = r \ge 1$, $\deg(q) = r - 1$ (leading term $n z^{r-1} \neq 0$, including $r = 1$ where $q = n$), and $\gcd(p_0, q) = 1$ (since $q(w_\ell) = m_\ell \prod_{t \neq \ell} (w_\ell - w_t) \neq 0$ in characteristic $0$). Thus $u p + v p' = 0 \iff u p_0 = -v q$.
    - ($\Leftarrow$) $r \le k \implies (-q, p_0) \in \ker(\Phi_{p,k}) \setminus \{(0, 0)\}$.
    - ($\Rightarrow$) $(u, v) \in \ker(\Phi_{p,k}) \setminus \{(0, 0)\} \implies v \neq 0$ and $p_0 \mid v \implies r = \deg(p_0) \le \deg(v) \le k$.
  - **Lemma 2 ($d_k(p) := \det(M_k(p)^* M_k(p))$, `L71–86`):** By Cauchy–Binet ($2k + 1 \le n + k$), $d_k(p) = \sum_{|I|=2k+1} |\det(M_I)|^2 \in \mathbb{Z}[x_0, y_0, \dots, x_{n-1}, y_{n-1}]$, hence real and $\ge 0$. Moreover $d_k(p) = 0 \iff \forall I, \det(M_I) = 0 \iff \operatorname{rank}(M_k(p)) < 2k + 1 \iff \ker(\Phi_{p,k}) \neq \{(0, 0)\} \iff r(p) \le k$ (Lemma 1), so $d_k(p) > 0 \iff r(p) > k$.
  - **Partial-sum reduction (`L88–99`):** $f_0(p) = 0$, $f_j(p) = \sum_{k=1}^j d_k(p)$ ($1 \le j \le n - 1$) is a real integer-coefficient polynomial map in $(x_m, y_m)$ (hence continuous, $C^\infty$-smooth, and computable wrt Cauchy representations) satisfying $0 = f_0(p) \le \cdots \le f_{n-1}(p)$ with $f_{k-1}(p) < f_k(p) \iff d_k(p) > 0 \iff k < r(p)$. Thus $c(f(p)) = 1 + |\{1, \dots, r(p) - 1\}| = r(p)$ for every $p \in \mathbb{P}_n$.
  - **Remarks (`L104–113`):** Both the non-constructive proper-Vieta distance alternative (`Remark 1`) and the explicit low-degree formulas (`Remark 2`) are verified sound, and the non-holomorphic scope disclosure (`Remark 4`) is transparent and faithful to Selivanov's continuous-reduction definition.
- **`verify.py` honesty check:** Exact division-free arithmetic over $\mathbb{Z}[i]$ and $\mathbb{Z}[x, y]$ using Samuelson–Berkowitz determinants (AST-audited: zero floats, zero complex literals, zero `/`/`//`), verifying symbolic identities for $n = 2$ and $(n = 3, k = 1)$, depressed cubic discriminant, Cauchy–Binet minor sums for $n \le 4$, explicit $(-q, p_0)$ kernel witnesses, and $c(f(p)) = r(p)$ across all 29 integer partitions of $n = 1..6$ over 2 complex root pools.

---

## 3. Exact Scope & Gate 3 Handoff (`@watch-3`)

- **Established:** Unconditional affirmative answer to Selivanov (*LMCS* **9(2:05)2013**, Section 10, p. 26): for every $n \ge 1$, $r$ is explicitly (and smoothly / polynomially / effectively) reducible to $c$ via an explicit integer-coefficient real polynomial map $f : \mathbb{P}_n \to \mathbb{R}^n \subseteq \mathbb{C}^n$.
- **Not established (explicitly disclaimed):** Does not claim a *holomorphic* reduction or root-location extraction.
- **Gate 3 freshness/novelty handoff (`@watch-3`, excluding `watch-2`):** Check `Bazhenov–Kihara–Selivanova 2023` residual and full `S2`/`DataCite`/`OpenAlex` citers of `10.2168/LMCS-9(2:5)2013` / `arXiv:1304.1239` (including any `2026-12` Zenodo DOIs).
