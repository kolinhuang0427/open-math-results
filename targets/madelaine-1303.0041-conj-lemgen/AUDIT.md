# Blind Audit: `targets/madelaine-1303.0041-conj-lemgen`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; independently verified by exact zero-float computation)

## 1. Primary Source Verification (`arXiv:1303.0041v1`, `CSRcycles_final-ext.tex`, & PDF Figures)

Checked directly against `CSRcycles_final-ext.tex` (`arXiv:1303.0041v1`, Florent Madelaine and Barnaby Martin, *"QCSP on partially reflexive cycles - the wavy line of tractability"*, *CSR 2013*) and visually inspected the embedded figures `surhomcref4.pdf` and `surhomcref56.pdf`:
- **Edge gadget $\mathcal{E}_m$ (`CSRcycles_final-ext.tex` §4 L193 + Figures `surhomcref4.pdf`, `surhomcref56.pdf`):**
  - $m$ vertex-disjoint copies of the undirected reflexive $m$-cycle $\mathcal{C}_{1^m}$ ($m \ge 4$), connected consecutively by joining vertex $k$ in copy $r$ to $k$ and $k+1 \pmod m$ in copy $r+1$ (and `PROOF.md` L14 proves both $\pm 1$ orientations are isomorphic via $k \mapsto -k \pmod m$ for even $m$ and $k \mapsto 1 - k \pmod m$ for odd $m$, fixing $y$ and $\{0\}$ or $\{0, 1\}$).
  - Even $m = 2q$: $y$ is vertex $q$ (source $m/2 + 1$) of copy $0$, with a reflexive path of length $q - 1 = m/2 - 1$ from vertex $0$ (source $1$) to $x$ ($|V(\mathcal{E}_4)| = 17$, $|V(\mathcal{E}_6)| = 38$, exact match to `surhomcref4.pdf` and right panel of `surhomcref56.pdf`).
  - Odd $m = 2q + 1$: $y$ is vertex $q + 1$ (source $(m+1)/2 + 1$) of copy $0$, with a reflexive vertex $p_0$ forming a triangle with vertices $0, 1$ (source $1, 2$) and a reflexive path of length $q - 1 = (m-3)/2$ from $p_0$ to $x$ ($|V(\mathcal{E}_5)| = 27$, exact match to left panel of `surhomcref56.pdf`).
- **Conjecture `lem:gen` (`CSRcycles_final-ext.tex` §8 L351–354):** Verbatim match.
- **Scope note:** Honestly discloses that the motivating complexity consequence ($\mathrm{QCSP}(\mathcal{C}_{1^m})$ is $\mathsf{PSPACE}$-complete for $m \ge 4$) is independently known via Słupecki (`arXiv:2206.11390v2` / *Algebra Universalis* 2023), which does not address `lem:gen` or $\mathcal{E}_m$.

## 2. Line-by-Line Proof Audit

- **Chain homomorphism criterion (L23–27):** Valid sequences ($|g(k+1)-g(k)| \le 1$) linked by $g_r \prec g_{r+1}$ ($|g_r(k)-g_{r+1}(k)| \le 1$ and $|g_r(k)-g_{r+1}(k+1)| \le 1$) project via $\pi : \mathbb{Z} \to \mathbb{Z}/m\mathbb{Z}$ to a graph homomorphism on all $m$ copies of $\mathcal{C}_{1^m}$ (loops, within-copy edges, and inter-copy edges). Exact.
- **Lemma 1 (Clamping step, L29–41):** Clamping $h$ to $[\ell, u]$ ($\ell \le u$, $\ell \le \mu + 1$, $u \ge M - 1$) is $1$-Lipschitz (preserving validity) and satisfies $g \prec h$ across all three exhaustive cases ($h(k) \in [\ell, u]$, $h(k) = \ell - 1$, $h(k) = u + 1$). Airtight.
- **Lemma 2 (Collapsing to a constant, L43–50):** Clean induction on $s \ge 0$ (base $s=0$ forces $\mu = M = c$; step $s \ge 1$ sets $\ell = \min(\mu+1, c)$, $u = \max(M-1, c)$, preserving $u - (s-1) \le c \le \ell + (s-1)$). Airtight.
- **Lemma 3 (Expanding from a constant, L52–58):** Reversing cyclic index $\bar{g}(k) = g(-k)$ and applying Lemma 2 with $\mu = c - t, M = c + t, s = t$, then reversing both chain and cyclic index $w_r(k) = z_{t-r}(-k)$, cleanly flips the asymmetric $\prec$ condition ($z_{t-r-1}(-k-1)$ vs $z_{t-r}(-k)$). Airtight.
- **Main Construction (Steps 1–4, L60–91):**
  - *Step 1:* Non-surjectivity gives missed $a \in \mathbb{Z}/m\mathbb{Z}$; lifting into $I_a = \{a+1, \dots, a+m-1\}$ preserves adjacency since $|u-v| \le m-2 < m-1$ ($m \ge 4$), yielding valid $\tilde{f}$ with $0 \le M - \mu \le m - 2$.
  - *Step 2:* $s = \lceil(M-\mu)/2\rceil \le \lfloor(m-1)/2\rfloor$, $t = (m-1) - s \ge \lfloor m/2 \rfloor = q \ge 2$, $c = \lfloor(\mu+M)/2\rfloor$ satisfies $M - s \le c \le \mu + s$.
  - *Step 3:* $J = [c-q, c+q] \cap \mathbb{Z}$ has $2q+1 \ge m$ consecutive integers so $\exists \tilde{j} \in J$ with $\pi(\tilde{j}) = j$.
    - Even $m = 2q$: bumps $g_0(0) = \tilde{i}' \in J$ by $\pm 1$ if $j \equiv i + q \pmod m$, ensuring $\pi(\tilde{i}') \neq i + q$ (hence cyclic distance $d \le q - 1$ to $i$), while $g_0(q) = \tilde{j}$ ($q \ge 2$) fixes $F(y) = j$ and the length-$(q-1)$ path reaches $F(x) = i$.
    - Odd $m = 2q + 1$: $g_0 \equiv \tilde{j}$ fixes $F(y) = j$; cyclic distance $d \le q$ to $i$ allows $F(p_0) = j + \min(1, d)\sigma \sim j$ (preserving both triangle edges $(p_0, 0), (p_0, 1)$) and the remaining $q-1$ steps reach $F(x) = i$.
  - *Step 4:* Concatenating $w_0 \prec \dots \prec w_t \equiv c$ (Lemma 3) and $c \equiv z_0 \prec \dots \prec z_s = \tilde{f}$ (Lemma 2; including $s = 0$ when $f$ is constant) gives $m$ valid layers extending $f_{ij}$. Airtight.

## 3. Independent Zero-Float Verification

Written and executed from scratch (pure `int`, zero floats, BEFORE inspecting `verify.py`):
1. **Exhaustive verification for $m \in \{4, 5, 6\}$ in BOTH inter-copy orientations (`shift = +1, -1`):**
   - $m = 4$ ($|V(\mathcal{E}_4)| = 17$): $76 \times 16 = 1{,}216$ per orientation (all PASS).
   - $m = 5$ ($|V(\mathcal{E}_5)| = 27$): $255 \times 25 = 6{,}375$ per orientation (all PASS).
   - $m = 6$ ($|V(\mathcal{E}_6)| = 38$): $846 \times 36 = 30{,}456$ per orientation (all PASS).
   - Total: `76,094` exact raw edge-by-edge graph homomorphism checks passed.
2. **Extremal stress suite ($m \in \{7, 8, 9, 10, 15, 20, 21\}$, both orientations):** Constant $f$ ($s=0$), max-diameter walks, antipodal $(i, i+q)$, and boundary lifts: all PASS.
3. **Target `verify.py` (inspected post-audit):** Pure `int` zero-float script; ran `.venv/bin/python -B -W error -u targets/madelaine-1303.0041-conj-lemgen/verify.py` -> `PASS (83762 exact graph-homomorphism extensions verified)`.

## 4. Minor Non-Blocking Notes

- `PROOF.md` L77 introduces an unused symbol $i_0 \in \{0, \dots, m-1\}$ (harmless).
