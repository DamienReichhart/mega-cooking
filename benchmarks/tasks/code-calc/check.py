#!/usr/bin/env python3
"""Hidden checker: compares evaluate() with Python on valid cases and expects
ValueError / ZeroDivisionError on invalid ones. Prints {"passed", "total"}."""
import importlib.util
import json
import math
import re
import sys
from pathlib import Path

VALID = """1+2|7-10|2*3+4|2+3*4|(2+3)*4|10/4|10//4|10%4|-7//2|7//-2|-7%3|7%-3|7.5//2|2**10|2**3**2|-2**2|(-2)**2
2**-1|2**-2**2|--5|-+-5|+5|- 5|1 - -1|1--1|3*-2|3/-2|-(3+4)*2|((((7))))|1.5+2.5|.5+.5|5.+1|0.1+0.2|10/5|4**0.5
2*(3+(4-1))**2|100-99-1|100/10/5|100//7%4|2**3*2|2*2**3|-3**2+1|(1+2)*(3+4)*(5+6)|1\t+\t2|  42  |0|0.0|-0|7%2.5
18//4*4+18%4|1/3|2**0|0**0|9-(8-(7-(6-5)))|3+4*2/(1-5)**2**3|-(-(-(1)))|12345678901234567890*98765432109876543210
1.0*3|6/3|6//3|6.0//4|2**62+2**62|(2+3)**(1+1)|10-2*3+4/2|8%3**2|+-+-+1|1+ 2 *3""".replace("\n", "|").split("|")
INVALID = ["", " ", "1+", "+", "(1", "1)", "()", "1 2", "2***3", "1 + * 2", "a+1", "1..2", "1e3", "1_000", "2 ** ",
           "*2", "1 +/ 2", "((1)", "1.2.3", ".", "0x10", "1,2", "2(3)", "(2)3", "1 // ", "abs(1)", "1 = 1", "5 5.5"]
ZERO = ["1/0", "1//0", "1%0", "5/(3-3)", "0.0/0", "2%(1-1)", "1//0.0"]

path = Path(sys.argv[1]) / "calc.py"
result = {"passed": 0, "total": len(VALID) + len(INVALID) + len(ZERO), "failures": []}
if not path.exists():
    print(json.dumps(result | {"failures": ["calc.py missing"]})); sys.exit(0)
source = path.read_text()
if re.search(r"\b(eval|exec|compile)\s*\(|\bimport\s+ast\b|\bfrom\s+ast\b|__import__", source):
    print(json.dumps(result | {"failures": ["uses a forbidden construct"]})); sys.exit(0)
try:
    spec = importlib.util.spec_from_file_location("calc", path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    fn = mod.evaluate
except Exception as exc:  # noqa: BLE001
    print(json.dumps(result | {"failures": [f"import failed: {exc!r}"]})); sys.exit(0)

def record(ok, case, detail):
    if ok: result["passed"] += 1
    else: result["failures"].append(f"{case!r}: {detail}")

for case in VALID:
    want = eval(case)  # reference only; the cases are fixed above
    try:
        got = fn(case)
        ok = type(got) is type(want) and (got == want or (isinstance(want, float) and math.isclose(got, want, rel_tol=1e-12)))
        record(ok, case, f"got {got!r}, want {want!r}")
    except Exception as exc:  # noqa: BLE001
        record(False, case, f"raised {exc!r}, want {want!r}")
for cases, err in ((INVALID, ValueError), (ZERO, ZeroDivisionError)):
    for case in cases:
        try:
            got = fn(case); record(False, case, f"returned {got!r}, want {err.__name__}")
        except err: record(True, case, "")
        except Exception as exc:  # noqa: BLE001
            record(False, case, f"raised {exc!r}, want {err.__name__}")
print(json.dumps(result))
