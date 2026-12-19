# Blind Adversarial Audit (Pass 2): `braverman-kulkarni-roy-tr07-035-pm-mod-2k-parityl`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.eccc_cache/TR07-035.pdf` (ECCC TR07-035, 2007, pp. 1–2, 20–25), `TARGET.md`, revised `PROOF.md` (Pass 2), `verify.py` (re-run + AST float/division check under `.venv/bin/python -B -W error -u` → exit `0`, `PASS`), `notes/check-1-report.md`, `notes/check-1-verify.py` (re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects — both Pass-1 blocking defects and all 5 polish notes cleanly resolved)

---

## 1. Primary-Source Statement & Scope Check: **PASS**

- **Verbatim match:** `TARGET.md` (l. 18) matches `tools/.eccc_cache/TR07-035.pdf` §7 ("Conclusion and Open Problems", p. 25) word-for-word (up to dash punctuation):
  > *"can we count the number of perfect matchings in arbitrary graphs modulo $2^k$ (for constant $k$) in $\oplus\mathrm{L}$?"*
- **Full settlement (`CHARTER.md` L15):** Settles the exact open problem affirmatively for every constant integer $k \ge 1$ and arbitrary undirected graphs (explicitly handling odd $|V(G)|$ and ignoring self-loops, and more generally computing $\mathrm{Haf}(A) \bmod 2^k$ for any symmetric zero-diagonal integer matrix $A \in \mathbb{Z}^{2n \times 2n}$ with binary-encoded entries). Every output bit $\mathrm{bit}_j(\mathrm{Haf}(A) \bmod 2^k)$ and every fixed-residue language $\{A : \mathrm{Haf}(A) \equiv r \pmod{2^k}\}$ lies in $\oplus\mathrm{L}$, and the full $k$-bit residue lies in $\mathrm{FL}^{\oplus\mathrm{L}}$ and logspace-uniform $\mathrm{NC}^2$ — matching TR07-035's own convention (Theorem 27 / Theorem 29, pp. 20–22). Not partial progress.

---

## 2. Pass-2 Verification of Fixes & Complete Line-by-Line Audit

- **Section 1 & Lemma 1 (`PROOF.md` ll. 11–35): SOUND.** Crossing parity $\mathrm{sgn}(\sigma_M) = (-1)^{\mathrm{cr}(M)}$ verified by exact block-inversion counting ($0$, $1$, or $2$ inversions between ordered edges); depends only on relative vertex order, so restriction to $W(E_S) \subseteq V$ preserves $\mathrm{cr}$ and $\mathrm{sgn}$. Odd $|V(G)|$ and self-loops explicitly addressed (ll. 5, 17, 123).
- **Section 2 & Theorem 2 (`PROOF.md` ll. 38–67): SOUND.** Unconditional congruence $1 = (-1)^{2c} \equiv \sum_{s=0}^{k-1} (-2)^s \binom{c}{s} (-1)^c \pmod{2^k}$ holds for all $c = \mathrm{cr}(M) \ge 0$ and $k \ge 1$ (including $n = 0$). Double-counting over $S \in \binom{\mathrm{Cross}(K_{2n})}{s}$ properly sums distinct $s$-sets $S$ sharing the same deduplicated edge set $E_S$, restricts without loss to matchings $E_S$, and factors each inner sum cleanly into $\mathrm{sgn}(E_S) (\prod_{(u,v) \in E_S} A_{u,v}) \mathrm{Pf}(T^{(E_S)})$ via $\mathrm{cr}(E_S \sqcup M') = \mathrm{cr}(E_S) + \mathrm{cr}(M') + \sum_{g \in M'} c(E_S, g)$ and skew-symmetry of $T^{(E_S)}$.
- **Section 3 — Fact 3 (`PROOF.md` ll. 74–84): SOUND (Pass-1 Defect #2 RESOLVED).** Line 76 now correctly states $c_{2t+2} = \mu(c_{2t+1})$ for $0 \le t < \ell - 1$ and $c_{2\ell-1} = c_0 + 1$, matching the forced $M_0$-edges $(c_1, c_2), \dots, (c_{2\ell-1}, c_0)$ in eq. (77) and the step-by-step MSV branching process in ll. 79–83.
- **Section 3 — Lemma 4 (`PROOF.md` ll. 85–112): SOUND (Pass-1 Defect #1 RESOLVED).**
  - Uses a 3-outcome (`acc`, `rej`, `neu`) logspace machine $M$ of **genuine exact uniform binary depth $L_0(n)$** for every $n \ge 0$ ($L_0(n) = k$ for $n < 2k$; $L_0(n) = \lceil \log_2 k \rceil + 4(k-1)b + k + n(2b+k)$ for $n \ge 2k$), satisfying $\#\mathrm{acc}_M + \#\mathrm{rej}_M + \#\mathrm{neu}_M = 2^{L_0(n)}$ and $\#\mathrm{acc}_M - \#\mathrm{rej}_M \equiv \mathrm{Haf}(A) \pmod{2^k}$ without any parity obstruction.
  - All prior edge-case notes cleanly resolved: two's-complement & sign-magnitude entry extraction in $O(k)$ work space without division (l. 97), explicit $B_{i,i} = 0$ killing $u_2 = v \oplus 1$ (ll. 100, 106), $O(k \log n) = O(\log N)$ work space (ll. 86, 112), and accurate remark (l. 90) on recovering a standard 2-outcome $\mathrm{GapL}$ machine $\widehat{M}$ without claiming uniform depth for $\widehat{M}$.
- **Section 4 — Theorem 5 (`PROOF.md` ll. 118–152): SOUND (Pass-1 Defect #1 RESOLVED).**
  - Standard 2-outcome machine $M'$ appends $k$ binary bits $c \in \{0, \dots, 2^k - 1\}$ to $M$ (`acc` $\to$ accept on $c = 0$; `rej` $\to$ accept on $c \le 2^k - 2$; `neu` $\to$ reject all $c$), achieving **exact uniform binary depth $L'(n) = L_0(n) + k$** for all $n \ge 0$ and $a(A) = \#\mathrm{acc}_{M'}(A) = \#\mathrm{acc}_M(A) + (2^k - 1)\#\mathrm{rej}_M(A) \equiv \mathrm{Haf}(A) \pmod{2^k}$.
  - **Part (1):** Lockstep simulation $M_j$ of $t = 2^j \le 2^{k-1}$ copies of $M'$ over $\ell = 1, \dots, L'(n)$ is now 100% well-defined with zero mixed-length paths or deterministic padding; accepting paths are in exact bijection with strictly lex-increasing $t$-tuples in $\{0, 1\}^{L'(n)}$, giving $\#\mathrm{acc}_{M_j}(A) = \binom{a(A)}{2^j} \equiv \mathrm{bit}_j(\mathrm{Haf}(A) \bmod 2^k) \pmod 2$ by Lucas's theorem in $O(\log N)$ space.
  - **Part (2):** $M'_r$ has exact uniform binary depth $1 + L'(n)$ (on $b_0 = 0$, runs $M'$; on $b_0 = 1$, reads $k$ bits $c$ and $L_0(n)$ bits $d$, accepting iff $c < 2^k - r$ and $d = 0^{L_0(n)}$, contributing $2^k - r$ accepting paths for every $r \in \{0, \dots, 2^k - 1\}$ including $r = 0$). Lockstep $M_{j,r}$ + sequential product $N_r$ of $\widetilde{M}_{0,r}, \dots, \widetilde{M}_{k-1,r}$ yields $\#\mathrm{acc}_{N_r}(A) \equiv \mathbf{1}[\mathrm{Haf}(A) \equiv r \pmod{2^k}] \pmod 2$ in $O(\log N)$ space.
  - **Part (3):** Cleanly states $\mathrm{FL}^{\oplus\mathrm{L}}$ and logspace-uniform $\mathrm{NC}^2$ via repeated matrix squaring of $G_j^T$ over $\mathbb{F}_2$ on the clocked (layered) polynomial-size configuration graph.
- **Mechanical check:** Re-ran both `.venv/bin/python -B -W error -u targets/braverman-kulkarni-roy-tr07-035-pm-mod-2k-parityl/verify.py` (including Section 5 exact $2^{L_0(n)}$ uniform-depth check; AST-verified `FLOATS: []`, `DIVS: []`) and `notes/check-1-verify.py` → both exit `0`, `PASS`.

---

## 3. Scope Caveats (for `RESULTS.md` *What is not established*)

- Does not address the other open problems of `TR07-035` §7 (permanent modulo non-constant powers of $2$, higher-genus-free proof of Theorem 17, or $\mathbb{Z}_2$-rank of planar adjacency matrices), nor moduli other than fixed powers of $2$.
- Written proof, internally audited and machine-checked on small/random instances; not peer-reviewed and not Lean-formalized.
