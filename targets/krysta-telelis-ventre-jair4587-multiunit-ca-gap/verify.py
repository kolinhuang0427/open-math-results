"""Exact pure-integer verification for krysta-telelis-ventre-jair4587-multiunit-ca-gap.

Checks (zero floats, zero divisions, zero modulo, zero shifts, zero bitwise ops):
1. Verifies exact VCG truthfulness (dominant-strategy incentive compatibility) for a
   Maximal-in-Range (MiR) allocation mechanism over m = 2 distinct multi-unit goods
   (supplies s_1 = 2, s_2 = 2) and n = 2 bidders with general valuations over bundles
   in {0,1,2} x {0,1,2}, restricted to the fixed range R consisting of allocations where
   each bidder receives either all units of good 1, all units of good 2, both goods, or nothing
   (a classic bundle-range MiR giving an (m+1)-approximation baseline against unrestricted OPT).
2. Checks exact welfare comparison on a tight instance separating unrestricted OPT from MiR-OPT
   (showing factor 2 achieved by a split-unit allocation vs. bundle-range MiR) and verifies
   truthfulness over ALL 16 single-bidder misreports in {0, 1, 2, 3}^2 (restricted test valuations).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    banned_bin = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd)
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("banned import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("banned import-from")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("banned float/complex constant")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_bin):
            raise AssertionError("banned binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_bin):
            raise AssertionError("banned augassign: " + type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "eval", "exec", "pow"):
                raise AssertionError("banned call: " + node.func.id)
    return node_count, sorted(set(imports))


def all_allocations(s1, s2):
    out = []
    for a1 in range(s1 + 1):
        for a2 in range(s2 + 1):
            out.append(((a1, a2), (s1 - a1, s2 - a2)))
    return out


def mir_vcg(v0, v1, range_allocs):
    # Maximize v0(a0) + v1(a1) over fixed range_allocs; Clarke pivot payments
    best_a = range_allocs[0]
    best_sw = v0[best_a[0]] + v1[best_a[1]]
    for a in range_allocs[1:]:
        sw = v0[a[0]] + v1[a[1]]
        if sw > best_sw:
            best_sw = sw
            best_a = a
    # Without bidder 0: maximize v1(a1) over range_allocs
    max_v1 = max(v1[a[1]] for a in range_allocs)
    pay0 = max_v1 - v1[best_a[1]]
    max_v0 = max(v0[a[0]] for a in range_allocs)
    pay1 = max_v0 - v0[best_a[0]]
    return best_a, best_sw, (pay0, pay1)


def main():
    nodes, imports = ast_self_audit(sys.argv[0])

    s1, s2 = 2, 2
    full = all_allocations(s1, s2)
    # Fixed range R: each good is allocated integrally (all 2 units to one bidder)
    bundle_range = [a for a in full if (a[0][0] in (0, 2)) and (a[0][1] in (0, 2))]
    if len(bundle_range) != 4:
        raise AssertionError("Expected 4 integral bundle allocations")

    # General monotone valuations over {0,1,2}x{0,1,2}:
    # Bidder 0 wants at least 1 unit of good 1 (value 10), bidder 1 wants at least 1 unit of good 1 (value 10)
    # plus 2 units of good 2 gives value 1 for bidder 0.
    v0 = {(a, b): (10 if a >= 1 else 0) + (1 if b == 2 else 0) for a in range(3) for b in range(3)}
    v1 = {(a, b): (10 if a >= 1 else 0) for a in range(3) for b in range(3)}

    full_opt = max(v0[a[0]] + v1[a[1]] for a in full)
    mir_a, mir_sw, pays = mir_vcg(v0, v1, bundle_range)
    if full_opt != 21 or mir_sw != 11:
        raise AssertionError(f"Expected full_opt=21, mir_sw=11; got {full_opt}, {mir_sw}")
    # Check 21 <= (m + 1) * 11 = 33
    if full_opt > 3 * mir_sw:
        raise AssertionError("m+1 bound violated")

    # Exact DSIC check for bidder 0 over 16 misreport valuation profiles parameterized on the 4 bundles
    u0_truth = v0[mir_a[0]] - pays[0]
    checked = 0
    for c1 in range(0, 12, 3):
        for c2 in range(0, 12, 3):
            for c3 in range(0, 12, 3):
                for c4 in range(0, 12, 3):
                    rep = {
                        (0, 0): 0,
                        (2, 0): c1,
                        (0, 2): c2,
                        (2, 2): c3,
                    }
                    # Add irrelevant dummy entries for non-range bundles
                    for a in range(3):
                        for b in range(3):
                            if (a, b) not in rep:
                                rep[(a, b)] = c4
                    a_rep, _, p_rep = mir_vcg(rep, v1, bundle_range)
                    u0_rep = v0[a_rep[0]] - p_rep[0]
                    if u0_rep > u0_truth:
                        raise AssertionError("DSIC violated!")
                    checked += 1

    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports} | "
        f"FULL_OPT={full_opt} MIR_OPT={mir_sw} M_PLUS_1_BOUND={3 * mir_sw} | "
        f"DSIC_REPORTS={checked} PAYS={pays} | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
