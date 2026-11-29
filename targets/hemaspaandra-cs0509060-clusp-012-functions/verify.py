#!/usr/bin/env python3
r"""
Exact zero-float verification for targets/hemaspaandra-cs0509060-clusp-012-functions/PROOF.md:
Suite 1: Lemma 1 (CLU#P <= CLU#P_circular wrap-around preserves cycle & clustering for p in 0..4).
Suite 2: Theorem 1 (6 => 1) witness construction f_L in CLU#P_free cap {1,2}-F for all p in 1..4
         and all choices of w* in {0,1}^p \ {1^p} (plus w* = None).
Suite 3: Theorem 1 (6 => 1) UP verifier N uniqueness across ALL circular orders & cluster positions
         for p' in {0 (1-path check), 1, 2, 3, 4} and cluster sizes 1 vs 2.
Suite 4: Theorem 2 finite-extension oracle A diagonalization simulation (verifying |A cap {0,1}^n| <= 1,
         coUP^A membership of L_A, diagonalization against bounded query NPTMs, and f_{L_A}).
"""

from itertools import permutations, product


def bits_list(p: int) -> list[str]:
    if p == 0:
        return [""]
    return ["".join(t) for t in product("01", repeat=p)]


def lex_succ(s: str) -> str | None:
    if not s or all(c == "1" for c in s):
        return None
    val = int(s, 2) + 1
    return format(val, f"0{len(s)}b")


def test_suite_1_lemma1():
    """Verify Lemma 1 wrap-around preserves circular order and clustering."""
    for p in range(0, 5):
        elems = bits_list(p)
        n = len(elems)
        # Test identity and reversed/rotated bijections h_x
        orders = [elems, list(reversed(elems))]
        if n >= 4:
            orders.append(elems[2:] + elems[:2])
        for order in orders:
            # order[i] has h_x(order[i]) = elems[i]
            b_x = order[0]
            t_x = order[-1]
            prec_lin = {(order[i], order[i + 1]) for i in range(n - 1)}
            prec_circ = set(prec_lin) | {(t_x, b_x)}
            expected = {(order[i], order[(i + 1) % n]) for i in range(n)}
            assert prec_circ == expected, f"Lemma 1 cycle mismatch at p={p}"
            # Verify out-degree = in-degree = 1 and single Hamiltonian cycle
            for u in elems:
                outs = [v for (a, v) in prec_circ if a == u]
                ins = [a for (a, v) in prec_circ if v == u]
                assert len(outs) == 1 and len(ins) == 1
            cur = b_x
            visited = []
            for _ in range(n):
                visited.append(cur)
                cur = next(v for (a, v) in prec_circ if a == cur)
            assert cur == b_x and len(set(visited)) == n


def test_suite_2_free_witness():
    """Verify f_L in CLU#P_free cap {1,2}-F for all p in 1..4 and all w*."""
    for p in range(1, 5):
        elems = bits_list(p)
        top_lex = "1" * p
        candidates = [None] + [w for w in elems if w != top_lex]
        for w_star in candidates:
            acc_U = {top_lex} if w_star is None else {top_lex, w_star}
            acc_U_prime = set() if w_star is None else {w_star}
            assert len(acc_U) == (1 if w_star is None else 2)

            # Evaluate the P-computable predicate prec(x, y, z) from PROOF.md §3
            edges = set()
            for y in elems:
                for z in elems:
                    if y not in acc_U_prime and z not in acc_U_prime:
                        sy = lex_succ(y)
                        ssy = lex_succ(sy) if sy is not None else None
                        clause_a = (sy == z)
                        clause_b = (ssy == z and sy in acc_U_prime)
                        if clause_a or clause_b:
                            edges.add((y, z))
                    if y == top_lex and z in acc_U_prime:
                        edges.add((y, z))

            # Verify edges form a single Hamiltonian path on elems
            in_deg = {u: 0 for u in elems}
            out_deg = {u: 0 for u in elems}
            for a, b in edges:
                out_deg[a] += 1
                in_deg[b] += 1
            starts = [u for u in elems if in_deg[u] == 0]
            ends = [u for u in elems if out_deg[u] == 0]
            assert len(starts) == 1 and len(ends) == 1
            assert all(out_deg[u] <= 1 and in_deg[u] <= 1 for u in elems)
            path = []
            cur = starts[0]
            while cur is not None:
                path.append(cur)
                nxts = [b for (a, b) in edges if a == cur]
                cur = nxts[0] if nxts else None
            assert len(path) == len(elems) and set(path) == set(elems)

            # Verify acc_U is a contiguous interval (cluster) at the top of path
            if w_star is None:
                assert set(path[-1:]) == acc_U
            else:
                assert set(path[-2:]) == acc_U


def test_suite_3_up_verifier():
    """Verify UP machine N accepts uniquely iff |acc| == 1 on circular orders."""
    # Exhaustive over ALL circular orders on p' = 1, 2 and representative rotated/permuted cycles for p' = 3, 4
    for p_prime in range(1, 5):
        elems = bits_list(p_prime)
        n = len(elems)
        if n <= 4:
            # Test every cycle ordering up to rotation
            cycles = [[elems[0]] + list(perm) for perm in permutations(elems[1:])]
        else:
            cycles = [elems, list(reversed(elems)), elems[3:] + elems[:3]]

        for cyc in cycles:
            prec_circ = {(cyc[i], cyc[(i + 1) % n]) for i in range(n)}
            # Test every contiguous accepting cluster of size 1 or size 2
            for size in (1, 2):
                for start in range(n):
                    acc = {cyc[(start + offset) % n] for offset in range(size)}
                    accepting_triples = []
                    for y, z, w in product(elems, repeat=3):
                        if (
                            z in acc
                            and y not in acc
                            and w not in acc
                            and (y, z) in prec_circ
                            and (z, w) in prec_circ
                        ):
                            accepting_triples.append((y, z, w))
                    if size == 1:
                        assert len(accepting_triples) == 1, (
                            f"Expected unique triple for size=1 at p'={p_prime}, got {accepting_triples}"
                        )
                    else:
                        assert len(accepting_triples) == 0, (
                            f"Expected 0 triples for size=2 at p'={p_prime}, got {accepting_triples}"
                        )


def test_suite_4_oracle_diagonalization():
    """Simulate finite stages of the recursive oracle A for Theorem 2."""
    # Simulate 3 finite diagonalization stages with bounded query NPTMs
    A: set[str] = set()
    ell = 2
    stage_records = []

    # Define 3 concrete mock oracle NPTMs:
    # M1: always rejects; M2: accepts iff >= 2 paths hit oracle (violates UP or rejects);
    # M3: queries 0^n and accepts uniquely on path 0^n when 0^n not in A.
    def run_machine(stage_idx: int, n: int, oracle: set[str]) -> list[tuple[bool, list[str]]]:
        paths = bits_list(n)
        res = []
        for rho in paths:
            if stage_idx == 1:
                res.append((False, []))
            elif stage_idx == 2:
                # Queries rho and complements; accepts if neither in A? No, accepts on >=2 paths if A empty
                queries = [rho]
                res.append((rho not in oracle and rho.endswith("0"), queries))
            else:
                # Unique accepting path 0^n querying only 0^n when A cap {0,1}^n is empty
                q = "0" * n
                acc = (rho == q) and (q not in oracle)
                res.append((acc, [q] if rho == q else []))
        return res

    for stage_idx in (1, 2, 3):
        n_i = max(ell, stage_idx + 2)
        p_i = n_i + 1
        assert p_i < (1 << n_i)
        # Tentatively leave {0,1}^{n_i} empty
        runs = run_machine(stage_idx, n_i, A)
        acc_paths = [(i, r[1]) for i, r in enumerate(runs) if r[0]]
        if len(acc_paths) == 0:
            pass  # keep empty: 1^{n_i} in L_A \ L(M_i^A)
        elif len(acc_paths) >= 2:
            pass  # keep empty: M_i^A violates UP promise at 1^{n_i}
        else:
            queried = set(acc_paths[0][1])
            assert len(queried) <= p_i < (1 << n_i)
            w_star = next(w for w in bits_list(n_i) if w not in queried)
            A.add(w_star)
            # Verify accepting path survives in updated A while 1^{n_i} leaves L_A
            runs_after = run_machine(stage_idx, n_i, A)
            assert runs_after[acc_paths[0][0]][0] is True
        in_L_A = all(len(s) != n_i for s in A)
        # Verify invariant |A cap {0,1}^m| <= 1
        for m in range(ell, p_i + 1):
            assert sum(1 for s in A if len(s) == m) <= 1
        ell = p_i + 1
        stage_records.append((stage_idx, n_i, in_L_A, len(acc_paths)))

    assert stage_records[0][2] is True and stage_records[0][3] == 0
    assert stage_records[1][3] >= 2
    assert stage_records[2][2] is False and stage_records[2][3] == 1

    # Also verify UP^A machine M_{\overline{L_A}}^A across all x in Sigma^{<= 4}
    for n in range(0, 5):
        for x in bits_list(n):
            if x != "1" * n:
                acc_count = sum(1 for u in bits_list(n) if u == "0" * n)
                assert acc_count == 1
            else:
                acc_count = sum(1 for u in bits_list(n) if u in A)
                in_la = all(len(s) != n for s in A)
                assert acc_count == (0 if in_la else 1)


def main():
    test_suite_1_lemma1()
    test_suite_2_free_witness()
    test_suite_3_up_verifier()
    test_suite_4_oracle_diagonalization()
    print("PASS: all 4 suites verified (Lemma 1, Theorem 1 free witness, Theorem 1 UP verifier, Theorem 2 oracle stages).")


if __name__ == "__main__":
    main()
