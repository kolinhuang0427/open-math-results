# Independent R1 Audit Report: `defant-1511.06966-conj1-orbit-restricted`

- **Auditor:** `@audit-2` (independent blind Pro R1 audit; `notes/` not read)
- **Date:** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking defects, `2` minor non-blocking nits `N1`–`N2`)
- **Label:** `written proof, internally audited`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/defant-1511.06966-conj1-orbit-restricted/verify.py`

## Audited Artifacts & SHA-256 Digests

| Artifact | Path | Lines | Bytes | SHA-256 |
| --- | --- | ---: | ---: | --- |
| Target spec | `targets/defant-1511.06966-conj1-orbit-restricted/TARGET.md` | 79 | 10,110 | `4cdc0e55574f9eceed69dccd298477c922c865755f964097a1d1ebaaa4df6249` |
| Proof | `targets/defant-1511.06966-conj1-orbit-restricted/PROOF.md` | 71 | 7,247 | `e112de10536d4af9ae121b08512e1d046ca8b85d0034d117f3f26656787d69a5` |
| Verifier | `targets/defant-1511.06966-conj1-orbit-restricted/verify.py` | 294 | 11,130 | `92501ea3d8da8bdb397c2d83eef5015876169fd1764a7a7d55487e17ceb4018a` |
| Primary source (`v4` = latest) | `tools/.arxiv_cache/eprint/1511.06966v4.src` (`Toggles_and_SDS_Discrete_Math.tex`, 486 lines) | 486 | 52,069 | `13ea14902dddc406ac2606e6b133b4bbe4bfbae883aa9b53c0d1e4645be23766` |
| Primary source (`v1`) | `tools/.arxiv_cache/eprint/1511.06966v1.src` (`SDS_Stuff_2_Edit.tex`, 524 lines) | 524 | 84,708 | `4264744866426c0ca2e4a5418251bd515b5094897d40169629ebb7ad3ce9de83` |

All three target files end with a trailing newline (`trailing_nl=True`). `1511.06966.src` is byte-identical to `1511.06966v4.src` (`13ea1490`).

---

## 1. Primary-Source Fidelity Check

Checked verbatim against `Toggles_and_SDS_Discrete_Math.tex` (`1511.06966v4.src`) and `SDS_Stuff_2_Edit.tex` (`1511.06966v1.src`):

- **Cycle graph $C_n$ & standing assumption (`v4 L71–73`):** Vertices $v_1, \dots, v_n$ ($n \ge 3$), $v_i$ adjacent to $v_j$ iff $i - j \equiv \pm 1 \pmod n$. **Match.**
- **$\mathrm{Per}_r(f)$ (`v4 L73`):** Set of periodic points of minimal period $r$ ($f^r(x) = x$ and $f^s(x) \neq x$ for $1 \le s < r$). **Match.**
- **Local update & SDS map (`v4 L80–82, L91, L102`):** $F_{v_i}$ updates coordinate $i$ to $f_{v_i}(x_i, x_{j_1}, \dots, x_{j_d})$ leaving other coordinates unchanged; $F = F_{v_{\pi_n}} \circ \cdots \circ F_{v_{\pi_1}}$ with $\mathrm{id} = 123\cdots n$; Example `\ref{Example1}` (`L91`) gives $F_{2,4}(1, 0, 1, 1) = (0, 1, 1, 0)$. **Match.**
- **Definition `\ref{Def10}` (`v4 L366–369`, `v1 L468–471`):** $\mathcal{R}_r(V) = \{|\mathrm{Per}_r(F_i)| \colon i \in I\}$; $V$ is $r$-orbit-restricted iff $\mathcal{R}_r(V)$ is finite, and orbit-restricted iff $r$-orbit-restricted for all positive integers $r$ (applied to varying-domain SDS families $\{[C_n, \dots, \mathrm{id}]\}_{n \ge 3}$ directly at `v4 L370` and `v1 L469`). **Match.**
- **Conjecture `\ref{Conj1}` (`v4 L372–376`, `v1 L472–475`):** Verbatim match: for fixed integer $m \ge 2$, $f_m(x_1, x_2, x_3) = x_1 + x_2 + x_3$ and $(1+f)_m(x_1, x_2, x_3) = 1 + x_1 + x_2 + x_3$ over $\mathbb{Z}/m\mathbb{Z}$, $F_{m,n} = [C_n, f_m, \mathrm{id}]$, $G_{m,n} = [C_n, (1+f)_m, \mathrm{id}]$, the collections $\{F_{m,n}\}_{n \ge 3}$ and $\{G_{m,n}\}_{n \ge 3}$ are each orbit-restricted.
- **Strict L15 completeness:** Proved unconditionally for every integer $m \ge 2$ (both prime and composite), both collections $\{F_{m,n}\}_{n \ge 3}$ and $\{G_{m,n}\}_{n \ge 3}$, and every positive integer $r \ge 1$. Conjectures `\ref{Conj2}` and `\ref{Conj3}` are explicitly excluded as out of scope.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

- **Setup (`L17–21`):** Fix $m \ge 2$, $c \in \{0, 1\}$, $r \ge 1$, $n \ge 3$, $T = T_{m,n,c}$. For $x \in \mathrm{Per}_1(T^r)$, $x^{(r)} = T^r(x) = x = x^{(0)}$, so $x^{(t)}$ is well-defined for $t \in \mathbb{Z}/r\mathbb{Z}$ (including $r = 1$, where $t + 1 \equiv t \pmod 1$). Note that the argument does not even depend on bijectivity of $T$ (though each $F_{v_i}$ and hence $T$ is bijective on $(\mathbb{Z}/m\mathbb{Z})^n$). **Sound.**
- **Step 1 (`L23–39`, interior recurrence Eq. (1)):** Since $n \ge 3$, the interior index set $\{2, \dots, n-1\}$ is nonempty (for $n = 3$ it is $\{2\}$). For every $i \in \{2, \dots, n-1\}$, the neighbors of $v_i$ in $C_n$ are the distinct vertices $v_{i-1}$ and $v_{i+1}$ with $1 \le i - 1 < i < i + 1 \le n$ (no wraparound). Under $T = F_{v_n} \circ \cdots \circ F_{v_1}$, immediately prior to $F_{v_i}$ coordinates $1, \dots, i-1$ hold their new states $x^{(t+1)}_1, \dots, x^{(t+1)}_{i-1}$ while coordinates $i, \dots, n$ still hold $x^{(t)}_i, \dots, x^{(t)}_n$, and $F_{v_{i+1}}, \dots, F_{v_n}$ do not modify coordinate $i$. Thus
  $$x^{(t+1)}_i = c + x^{(t+1)}_{i-1} + x^{(t)}_i + x^{(t)}_{i+1} \pmod m,$$
  and rearranging in the abelian group $(\mathbb{Z}/m\mathbb{Z}, +)$ (requiring only subtraction, no multiplicative invertibility or primality of $m$) gives Eq. (1):
  $$x^{(t)}_{i+1} = x^{(t+1)}_i - x^{(t+1)}_{i-1} - x^{(t)}_i - c \pmod m \qquad (\forall i \in \{2, \dots, n-1\},\; \forall t \in \mathbb{Z}/r\mathbb{Z}).$$
  Checked explicitly at the edge cases $n = 3$ and $r = 1$ ($x^{(0)}_{i+1} = -x^{(0)}_{i-1} - c$). **Sound.**
- **Step 2 (`L41–55`, injectivity of $\Phi$):** $\Phi(x) = (x^{(0)}_1, \dots, x^{(r-1)}_1, x^{(0)}_2, \dots, x^{(r-1)}_2) \in (\mathbb{Z}/m\mathbb{Z})^{2r}$. If $\Phi(x) = \Phi(y)$, strong induction on $j \in \{1, \dots, n\}$ proves $x^{(t)}_j = y^{(t)}_j$ for all $t \in \mathbb{Z}/r\mathbb{Z}$: base cases $j = 1, 2$ are immediate from $\Phi(x) = \Phi(y)$ and $r$-periodicity; for $3 \le j \le n$, setting $i = j - 1 \in \{2, \dots, n-1\}$ has $i - 1, i < j$, so Eq. (1) forces $x^{(t)}_j = y^{(t)}_j$ for all $t \in \mathbb{Z}/r\mathbb{Z}$. Evaluating at $t = 0$ gives $x = y$, so $\Phi$ is injective. **Completely airtight.**
- **Step 3 (`L57–65`, finiteness of $\mathcal{R}_r$):** Injectivity gives $|\mathrm{Per}_1(T^r)| \le m^{2r}$, and $\mathrm{Per}_r(T) \subseteq \mathrm{Per}_1(T^r)$ gives $0 \le |\mathrm{Per}_r(T_{m,n,c})| \le |\mathrm{Per}_1(T_{m,n,c}^r)| \le m^{2r}$ uniformly in $n \ge 3$. Thus $\mathcal{R}_r(\{F_{m,n}\}_{n \ge 3}), \mathcal{R}_r(\{G_{m,n}\}_{n \ge 3}) \subseteq \{0, 1, \dots, m^{2r}\}$ are finite for every $r \ge 1$. **Completely airtight.**
- **Remarks (`L69–71`):**
  - Remark 1 (mixed $c_i \in \{0, 1\}$ and any finite abelian group $(A, +)$ with bound $|A|^{2r}$): verified sound.
  - Remark 2 (sharpness): checked by hand and computationally that $(a, b, -a, -b)$ gives all $m^2$ fixed points of $F_{m,4}$ for every $m \ge 2$, and $F_{3,4}^2 = \mathrm{id}$ gives $|\mathrm{Per}_1(F_{3,4}^2)| = 81 = 3^4$. **Verified exact.**

---

## 3. Verifier & Clean-Room Computational Audit

1. **Author verifier (`verify.py`):**
   - Executed `.venv/bin/python -B -W error -u targets/defant-1511.06966-conj1-orbit-restricted/verify.py`: exit `0`, empty stderr, `ALL SUITES PASS` (`Example 1`, `2,608` exhaustive periodic-orbit instances across `m = 2..6, n = 3..8, r = 1..6, c in {0, 1}`, sharpness witnesses `m^2` for `m = 2..10` and `3^4 = 81`, non-surjectivity negative control, `616` symbolic affine cases, and mixed vertex-rule check).
   - AST inspection: `2,764` AST nodes, `imports=['itertools']` (pure stdlib), `0` floats/complex, `0` `ast.Div`, `2` `ast.FloorDiv` (both exact-divisibility integer divisions in `mobius` / Möbius inversion, see `N2`), `0` `ast.Pow`, `21` `assert` statements, `trailing_nl=True`.

2. **Independent clean-room verification:**
   - Verified Defant `Example 1` (`v4 L91`) and `Theorem 4` (`v4 L344`: $G_{2,n}$ has a fixed point iff $4 \mid n$) exhaustively for $n = 3..12$.
   - Exhaustively verified bijection, Eq. (1), $\Phi$ injectivity, and $0 \le |\mathrm{Per}_r| \le |\mathrm{Per}_1(T^r)| \le m^{2r}$ on composite moduli beyond `verify.py`: $(m, n) \in \{(8, 3), (9, 3), (6, 4), (4, 5)\}$ for $c \in \{0, 1\}$ and $r \le 6$ (or $r \le 4$).
   - Verified Remark 1 on the non-cyclic finite abelian group $A = \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ with mixed constants $c_i \in A$ ($n = 3..5$, $r = 1..3$): **PASS**.
   - Directly computed exact $|\mathrm{Per}_1(T_{m,n,c}^r)| \le m^{2r}$ for large $n \in \{10, 17, 25, 50\}$, $m \in \{2, 3, 4, 6\}$, $c \in \{0, 1\}$, $r \in \{1, 2\}$ by reconstructing every candidate orbit from $(\mathbb{Z}/m\mathbb{Z})^{2r}$ and validating the actual boundary updates $v_1, v_n$ via `sds_apply`: **PASS**.

---

## 4. Defects & Non-Blocking Nits

- **Blocking defects:** **None (`0`).**
- **Non-blocking nits (`2`):**
  - **`N1` (`verify.py:L231–249`, `check_large_n_linear_algebra`):** `M, b = build_aff(n, m, c)` is computed and cross-checked against `sds_step` on `0` and standard basis vectors (`L233–237`), but is not used inside `L239–249`, which only re-checks the algebraic rearrangement of `build_reconstruct_aff` itself. (The genuine end-to-end checks live in `check_exhaustive`, `check_sharpness_and_neg_control`, and `check_mixed_extension`, and our clean-room audit independently checked actual boundary-validated orbits up to $n = 50$.)
  - **`N2` (`verify.py:L53, L139`):** Contains `2` `ast.FloorDiv` (`//`) operators (`tmp //= d` guarded by `tmp % d == 0`, and `r // d` guarded by `r % d == 0`). Both are exact integer divisions with zero precision loss.

---

## 5. Gate 3 / Downstream Caveats

- Gate 1/2 checked `arXiv:1511.06966v4` (`2018-05-24`), `1510.04930`, and `OASIcs.AUTOMATA.2021.5`, leaving the published Elsevier VoR (*Discrete Mathematics* **341**(9):2367–2379, Sept 2018, `doi:10.1016/j.disc.2018.05.018`, open-archive from Sept 2022) and rate-limited `OA`/`S2` citation lists as residuals.
- Because the spatial-recurrence injectivity proof is so short and natural (analogous to spatial propagation in reversible 1D CA / linear SDS over $C_n$), Gate 3 should carefully check the *Discrete Mathematics* 2018 VoR and post-2018 citers/literature on orbit-restricted SDS and asynchronous ECA over $\mathbb{Z}/m\mathbb{Z}$ through December 2026 to confirm Conjecture `\ref{Conj1}` has not already been resolved in print.
