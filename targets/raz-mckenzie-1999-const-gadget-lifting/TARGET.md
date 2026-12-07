---
source: R. Raz and P. McKenzie, Combinatorica 19(3):403–435 (1999); M. Göös, T. Pitassi, T. Watson, FOCS 2015 / FOCS 2017; A. Chattopadhyay, Y. Filmus, S. Koroth, O. Meir, T. Pitassi, arXiv:1904.13056v4 §1.1 (lines 317–348) & §1.4 (lines 686–687)
status: reported
owner: attack-101
started: 2026-11-28T22:46:44Z
updated: 2026-12-07T12:39:00Z
identifiers: ["Raz-McKenzie 1999", "GPW15", "arXiv:1904.13056v4", "constant-size gadget lifting", "IND_2", "MAJ_3", "IND_4", "IP_2"]
---

# Target: raz-mckenzie-1999-const-gadget-lifting

- **Source:** R. Raz and P. McKenzie, *Separation of the Monotone NC Hierarchy*, Combinatorica 19(3):403–435 (1999); M. Göös, T. Pitassi, T. Watson (FOCS 2015 / FOCS 2017); explicit open-problem statement in A. Chattopadhyay, Y. Filmus, S. Koroth, O. Meir, and T. Pitassi, *Query-to-Communication Lifting Using Low-Discrepancy Gadgets*, `arXiv:1904.13056v4` (§1.1 lines 317–348, §1.4 lines 686–687).
- **Status:** reported
- **Owner:** attack-101
- **Started (UTC):** 2026-11-28T22:46:44Z
- **Updated (UTC):** 2026-12-07T12:39:00Z
- **Identifiers:** `Raz-McKenzie 1999`, `GPW15`, `arXiv:1904.13056v4`, `constant-size gadget lifting`, `IND_2`, `MAJ_3`, `IND_4`, `IP_2`

## Exact Quoted Statement

From A. Chattopadhyay, Y. Filmus, S. Koroth, O. Meir, and T. Pitassi (`arXiv:1904.13056v4`, `main.tex`, lines 317–322 & 686–687):
> Both the deterministic lifting theorem of Raz and McKenzie~\cite{RM99} and the randomized lifting theorem of Göös et al.~\cite{GPW17} use a gadget of very large size (polynomial in $n$). Reducing the gadget size to a constant would have many interesting applications.
>
> Finally, there remains major open problem of the lifting literature to prove a lifting theorem that uses gadgets of constant size.

Specifically: does there exist an explicit constant-size gadget $g : \{0,1\}^{c} \times \{0,1\}^{c'} \to \{0,1\}$ ($c, c' = O(1)$, such as $\mathrm{IND}_2$, $\mathrm{MAJ}_3$, $\mathrm{IND}_4$, or $\mathrm{IP}_2$) such that for all (total or search) Boolean problems $f$ on $n$ bits, $D(f \circ g^n) = \Omega(D^{\mathrm{dt}}(f))$ (and/or $R(f \circ g^n) = \Omega(R^{\mathrm{dt}}(f))$)?

## Origin Year & P vs NP Connection

Originates in **Raz–McKenzie (1999)** (`RM99`, 27 years open). Query-to-communication lifting with $O(1)$-size gadgets is a central bridge from query/width lower bounds (`DT`, Resolution width) to circuit-depth, formula, and proof-complexity lower bounds (via Karchmer–Wigderson games and dag-like protocols/Cutting Planes, where logarithmic gadget blowups destroy constant-width/constant-degree structure).

## Gate 1 & Gate 2 Novelty Receipts (`2026-11-28T22:45:00Z` / `2026-12-07T11:09:28Z`)

- `ls targets/`: no target for constant-size gadget lifting.
- `tools/novelty_grep.py` (1,112 files): 0 settlements or claims.
- `tools/isitsolved_watch.py query`: 0 claims solving constant-size gadget lifting.
- `gh search code`: 24 matches confirm open status (`constant-size gadget for dag-like cutting-planes lifting: open`, `cmss-23` parity decision trees).
- **Gate 2 PASS (`watch-f`, `2026-12-07T11:09:28Z`, `notes/novelty-gate2.md`):** Checked `1904.13056v4` (`12` OC citers), Podolskii–Shekhovtsov (*ITCS 2025*), Podolskii–Sluch (*ICALP 2024*, `2310.20606`, covering-code separation only for partial `XOR_2`), Byramji–Impagliazzo (*RANDOM 2025*), `TR26-018` (*CCC 2026*), `TR26-241`/`2610.02407`, `LIPIcs.CCC.2024.9`, `TR26-125`, `watch/snapshots/hexagonmath/works.json` (`2,680` works, `0` collisions), AI repos, `isitsolved`, and `viXra`.

## Triage Verdict & Concrete Signal (`notes/attempt1.md`)

- **Verdict:** **Genuinely open through 2026 (`status: screened`)**.
- **Key findings (`notes/attempt1.md`):** Proved exhaustively over all 16 $1$-bit ($2\times 2$) gadgets that none can lift $D^{\mathrm{dt}}$ or $R^{\mathrm{dt}}$ ($D \le 2$ vs $D^{\mathrm{dt}} = n$ via $\mathrm{AND}_n$, $\mathrm{OR}_n$, or $\mathrm{PARITY}_n$), isolating $\mathrm{IND}_2$ ($2\times 4$), $\mathrm{IND}_4$, and $\mathrm{IP}_2$ ($4\times 4$) as minimal candidates; enumerated exact `D(f \circ AND_2^3)` / `D(f \circ XOR_2^3)` / `IND_2` / `IP_2` profiles across all 40 $S_3$-canonical $n=3$ classes and $n=4,5$ benchmarks, finding and explaining the exact Walsh-character nullspace $(-1)^{|x|}$ causing rank $2^n - 1$ on all complement-symmetric odd-$n$ functions under $\mathrm{IND}_2^n$ (`NAE_3: 7`, `NAE_5: 31`) versus $3^n \le \mathrm{rk} \le 4^n - 1$ under $\mathrm{IP}_2^n$.

## Candidate Resolution Summary (`PROOF.md`, `verify.py`)

- **Theorem 1A (Partial Boolean Functions, 1-Round One-Way):** Generalizing Podolskii–Sluch (*ICALP 2024*, `arXiv:2310.20606`) from $\mathrm{XOR}_2$ via subcube-distance cancellation and constant-row/column handling, for **every** Boolean gadget $g : \mathcal{X} \times \mathcal{Y} \to \{0,1\}$ with at most $2$ distinct *non-constant* rows (or columns) — including $\mathrm{IND}_2$, $\mathrm{MAJ}_3$, every $2 \times M$ gadget, and $4 \times 4$ gadgets with two constant rows plus two non-constant rows — the explicit partial Boolean function $f_{n, k}$ with Sylvester–Hadamard covering code $W_n$ ($n = 4^m$) achieves $D^{\mathrm{dt}}(f_{n, k}) = \mathrm{PDT}(f_{n, k}) = \Omega(\sqrt{n})$ ($k = \sqrt{n}-1$ when $\mathcal{X}_0$ or $\mathcal{X}_1$ is empty; $k = \lfloor(\sqrt{n}-1)/3\rfloor$ in general) while $D^{\to}(f_{n, k} \circ g^n) \le \log_2 n + 2$ ($\le \log_2 n + 1$ for $\le 2$ distinct rows).
- **Theorem 1B (Total Search Problems — Zero Undefined Inputs, 2-Round):** For **every** gadget $g : \mathcal{X} \times \mathcal{Y} \to \{0, 1\}$ with at most $2$ distinct rows (or columns) — including $\mathrm{IND}_2$, $\mathrm{MAJ}_3$, every $3$-bit gadget under every bipartition, and every $2 \times M$ gadget for arbitrary $M$ — the explicit **total search problem** $\mathcal{S}_{n, t}(z) = \{w \in W_{n, t} : \mathrm{dist}(z, w) \ge \frac{1}{2}\sqrt{t n}\}$ ($n = t \cdot 4^m$) satisfies $D^{\mathrm{dt}}(\mathcal{S}_{n, t}) \ge C(\mathcal{S}_{n, t}) \ge \frac{1}{2}\sqrt{tn}$ (and $\mathrm{PDT}, \mathrm{AND\text{-}DT}, \mathrm{OR\text{-}DT} \ge \frac{1}{2}\sqrt{tn}$) while $D^{\mathrm{cc}}(\mathcal{S}_{n, t} \circ g^n) \le t(\log_2(n/t) + 2)$ in $2$ rounds (at $t=1$: $\frac{1}{2}\sqrt{n}$ vs. $\log_2 n + 2$).
- **Corollary 4.3 (Unconditional Gadget-Size Lower Bound & Separation from `PS25`/`CMSS23`):** No $3$-bit gadget lifts $D^{\mathrm{dt}}$ (even polynomially) to $D^{\mathrm{cc}}$ on partial functions or total search problems; any lifting gadget requires $\ge 3$ distinct rows and $\ge 3$ distinct columns ($b, b' \ge 2$, arity $\ge 4$; and $\ge 3$ non-constant rows/columns for partial functions). On $f_{n,\sqrt{n}-1} \circ \mathrm{IND}_2^n$ and $\mathcal{S}_{n, 1} \circ \mathrm{IND}_2^n$, semi-structured deterministic CC (`Podolskii–Shekhovtsov ITCS 2025`, $\Omega(\sqrt{n})$) and PDT log-size (`CMSS23 ITCS 2023`, $\ge \frac{1}{2}\sqrt{n}$) separate exponentially from general deterministic CC ($\le \log_2 n + 2$; even a single non-linear $1$-bit output from Bob collapses communication from $\Omega(\sqrt{n})$ to $\log_2 n + 1$).
- **Theorems 2A & 2B (Universal Sublogarithmic Disperser Barrier + Sharp Spectral Lower Bound):** Extends Beame–Koroth (*ITCS 2023*) from constant-column gadgets (`IND`, `IP`) to **every** Boolean gadget with $\min(|\mathcal{X}|, |\mathcal{Y}|) = q \le n$ (even row/column-balanced, optimal-discrepancy, constant-row/column-free gadgets $g_b$): $(1-1/\log_2 q)$-dense $X$ ($D_\infty(X) < 1$) and $(1-1/\log_2 r)$-dense $Y$ ($D_\infty(Y) \le k q$) omit every string with $< \lceil k/2 \rceil$ entries equal to $\sigma$ in $[k q]$. Matching spectral bound: balanced gadgets with normalized spectral norm $\lambda = \|M_g\|_2/\sqrt{qr}$ have full image whenever $D_\infty(X) + D_\infty(Y) < 2\log_2(1/\lambda)$ ($= b-1$ for $g_b$).
- **Verification:** Pure-stdlib, AST-audited (zero float, zero complex, zero `ast.Div`) `verify.py` passes `ALL 7 SUITES PASSED` under `.venv/bin/python -W error -u`.
- **Explicitly Still Open:** Deterministic lifting for $\ge 3$-non-constant-row/column constant-size gadgets ($\mathrm{IP}_2$, $\mathrm{IND}_4$); randomized lifting for $\mathrm{IND}_2$ and all $O(1)$-size gadgets; linear deterministic lifting on total Boolean functions; constant-width CNF search problems under $\mathrm{IND}_2$.
