---
source: "arXiv:1106.1233 (GandALF 2011, EPTCS 54:87-101, doi:10.4204/EPTCS.54.7)"
status: reported
owner: scout-4
updated: "2026-12-25T12:16:00Z"
vor_url: "https://doi.org/10.4204/EPTCS.54.7"
license: "CC-BY"
identifiers:
  - "arXiv:1106.1233"
  - "doi:10.4204/EPTCS.54.7"
---

# Exponential memory lower bound for Defender in games with opacity condition

## Verbatim Open Statement (*EPTCS* 54 VoR, §6, p. 99)

> Concerning the size of the memory needed for Gerald's strategies, we know that an exponential memory is sufficient because if there is a winning strategy there is a memoryless one in the powerset construction. The lower bound for the needed memory is still an open problem.

*(Published *EPTCS* 54 VoR, §1 p. 87, names the perfect-information player **Gerald** [here Defender] and the imperfect-information player **Robert** [here Intruder]. §6, p. 99 defines strategy memory as "the number of states of an I/O automaton realizing the strategy [9]" [Dziembowski–Jurdzinski–Walukiewicz 1997]; §2, p. 89, Definitions 1–2, defines opacity games $A = (V, \Delta, \mathrm{obs}, \mathrm{act}, v_0, S)$ and the $S$-opacity winning condition $\forall k \in \mathbb{N},\, I(\rho^k) \not\subseteq S$; no paywalled journal extension exists.)*

## Result Summary

**Exact Exponential Memory Lower Bound:** For every $n \ge 1$, there exists a winning opacity-guarantee game $A_n = (V_n, \Delta_n, \mathrm{obs}_n, \mathrm{act}_n, v_{\mathrm{start}}, S_n)$ with
$$|V_n| = 2n + 9, \qquad |\Sigma| = 3, \qquad |\Gamma| = 6, \qquad |S_n| = 3$$
such that:
1. Defender wins the opacity-guarantee problem on $A_n$ with a finite-state strategy (I/O automaton) of memory size **exactly $2^n$**.
2. **Every** winning finite-state strategy (I/O automaton) for Defender on $A_n$ requires at least **$2^n = 2^{(|V_n|-9)/2}$** memory states (matching the $2^{O(|V|)}$ exponential upper bound from the powerset construction).

The construction uses a constant-size alphabet (`{0, 1, test}`), constant-size observations (`6`), and constant-size secret set (`{w_in, w_out, lose_trap}`): Intruder shifts an arbitrary $n$-bit string $b \in \{0, 1\}^n$ into an information-set shift register $\{x_j, z_j\}_{j=1}^n$ while a ghost vertex $v_0'$ spawns the bits and Defender is forced (by an immediate `test` trap to `lose_trap` / `y_in, y_out`) to remain at $v_0$. Any two distinct $n$-bit strings $b \neq b'$ disagree at some coordinate $r$, so feeding $0^{r-1} \cdot \mathrm{test}$ forces Defender to play $w_{\mathrm{in}}$ on one run and $w_{\mathrm{out}}$ on the other, proving all $2^n$ memory states are pairwise distinct.

**Non-claims:** Does not optimize the exponent constant from $1/2$ to $1$ (i.e., $2^{(|V|-9)/2}$ vs. $|V|\cdot 2^{|V|}$), and does not settle the blindfold ($|\Gamma| = 1$) subclass.

## Step-0 Novelty Receipt (`2026-12-22T20:48Z–20:51Z`)

- Local `targets/*/TARGET.md` grep & `tools/novelty_grep.py 1106.1233`: `0` hits across `434` files.
- `tools/isitsolved_watch.py query --no-fail`: `1106.1233`, `Maubert`, `Pinchinat` -> `{}`; `Bozzelli` -> 1 unrelated (`IIS-C-6212`); `opacity` -> 1 unrelated (`b5ba66d38b4b`).
- `CrossRef`: `10.4204/eptcs.54.7` (*GandALF 2011*, pp. 87–101, cites: `4`).
- `OCv2` (`10.4204/eptcs.54.7`, `3/3` citers titled via CrossRef): `Udupa–Rahmani–Fu` (`10.1007/978-3-031-50670-3_17`), `Udupa–Fu` (*CDC 2024*), `Maubert–Pinchinat–Bozzelli` (*EPTCS 112.17*, 2013 — uniform strategies, non-elementary). None establishes the opacity-game memory lower bound.
- `DataCite`: `0`. `HAL`: `0`. `Zenodo`: `0`. `Figshare`: `0`. `search_web` (`4` targeted queries): `0` prior exponential memory lower bounds for `1106.1233`. Residuals: `OA 429`, `GH`/`Palomar`/`HX` not queried.
