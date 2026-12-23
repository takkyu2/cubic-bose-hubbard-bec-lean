#!/usr/bin/env python3
"""Build and audit the proof once, or verify the recorded input manifest offline."""

from concurrent.futures import ThreadPoolExecutor
import hashlib
import itertools
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
JOBS = int(os.environ.get("JOBS", "2"))
AX = ["propext", "Classical.choice", "Quot.sound"]
REV = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
# Names in submission order, with the explicit arguments for the independent type check.
GOALS = [
    ("BH.nonvacuity", "L N"),
    ("BH.cubic_model", "L N t U ht"),
    ("BH.canonical", "L N t U T hT"),
    ("BH.ground_state", "L N g"),
    ("BH.one_body", "L N g T hn hT"),
    ("BH.peierls", "L N t U T hT j"),
    ("BH.responses", "L N t U T ht hT j"),
    ("BH.optics", "L N g T hT j"),
    ("BH.linear_response", "L N g T hT j z hz"),
    ("BH.cooling", "L N t U ht j"),
    ("BH.ideal", "L N t ht hn j"),
    ("BH.uniform_order", "L N t U T ht hρ hr hg hs hT hu"),
    ("BH.quantitative", "L N t g T hn hr ht hg hs hT hu"),
    ("BH.density_limit", "ht hg hs hr hu hT hw x y j"),
    ("BH.unit_filling", "L t g ht hg hs"),
    ("BH.unit_limit", "ht hg hs x y j"),
    ("BH.bulk_optical", "hg hs j"),
]
TARGETS = [name for name, _ in GOALS]
SLOT = " := by sorry"
SOURCES = 25
BAN = re.compile(r"\b(sorry|admit|axiom|axioms|native_decide|implemented_by|extern|sorryAx|"
                 r"ofReduceBool|ofReduceNat|unsafe|run_tac|run_cmd|elab|macro|opaque|partial|"
                 r"set_heartbeats|compiler_ignore|trustCompiler|debug_skipKernelTC)\b")
OFFICIAL_APACHE2_SHA256 = "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30"


def require(ok, msg):
    if not ok:
        raise SystemExit(msg)


def read(file):
    return Path(file).read_text(encoding="utf-8")


def imports(code):
    return re.findall(r"^(?:public )?import (\S+)", code, re.M)


def load_json(path):
    def unique(pairs):
        out = {}
        for key, value in pairs:
            require(key not in out, f"Duplicate key in {path}: {key}")
            out[key] = value
        return out
    return json.loads(read(path), object_pairs_hook=unique)


def check_metadata(cfg):
    """Check the Palomar person records and our fixed CFF layout without a YAML dependency."""
    meta = load_json("formalization.yaml")
    project = meta["project"]
    person = {"name": "Kou Misaki", "github": "takkyu2", "orcid": "0009-0002-7439-7066"}
    require(meta["version"] == "v0.4" and project["license"] == "Apache-2.0"
            and project["authors"] == [person]
            and project["responsible_maintainers"] == [person["name"]], "Unexpected project metadata")
    require(meta["repository"] == {"role": "substantive-development"}, "Unexpected repository role")
    require(meta["alignment"] == {"targets": cfg["theorem_names"]}, "Comparator target mismatch")
    methods = meta["automation"]["methods"]
    require(len(methods) == 1 and methods[0].get("method") == "agent"
            and methods[0].get("framework") == "OpenAI Codex",
            "Unexpected automation metadata")
    require(meta["classification"] == dict(arxiv=["math-ph", "cond-mat.stat-mech"],
                                          msc2020=["82B10", "82B20"]), "Unexpected classification")
    digits = person["orcid"].replace("-", "")
    v = 0
    for ch in digits[:-1]:
        v = 2 * (v + int(ch)) % 11
    require((v + int(digits[-1])) % 11 == 1, "Invalid ORCID check digit")
    proof, *references = meta["sources"]
    require(proof["title"] == project["name"] and proof["authors"] == [person]
            and proof["type"] == "original-proof" and proof["relationship"] == "other",
            "Unexpected original-proof source metadata")
    require(len(references) == 8 and all(
        ref["relationship"] == "background" and ref["type"] == "paper"
        and ref["authors"] and all(isinstance(a, str) and a.strip() for a in ref["authors"])
        for ref in references), "Invalid background references")
    require(meta["review"]["status"] == "self-assessed", "Unexpected review status")
    status = meta["status"]
    require(status["sorry_count"] == status["sorry_in_definitions"] == 0 and status["axioms"] == AX,
            "Proof metadata mismatch")
    results = status["main_results"]
    require(len(results) == len(GOALS), "Wrong number of main results")
    for result, (name, _) in zip(results, GOALS):
        require(result["declaration"] == name and result["file"] == "Solution.lean"
                and result["comparator_config"] == "comparator.json"
                and result["sorry_count"] == 0 and result["axioms"] == AX
                and result["literature_dependencies"] == [], f"Result metadata mismatch for {name}")
    given, family = person["name"].split()
    header, _, keywords = read("CITATION.cff").partition("keywords:\n")
    require(header.splitlines() == [
        "cff-version: 1.2.0",
        'message: "If you use this Lean 4 formalization, please cite it using these metadata."',
        f'title: "{project["name"]} (Lean 4 Formalization)"',
        "type: software",
        "authors:",
        f"  - family-names: {family}",
        f"    given-names: {given}",
        '    affiliation: "Sakana AI"',
        f'    orcid: "https://orcid.org/{person["orcid"]}"',
        'repository-code: "https://github.com/takkyu2/cubic-bose-hubbard-bec-lean"',
        f'license: {project["license"]}',
    ], "CITATION.cff does not match formalization.yaml")
    terms = keywords.splitlines()
    require(all(t.startswith("  - ") and t[4:].strip() for t in terms)
            and {"  - Lean 4", "  - Mathlib", "  - Bose-Hubbard model",
                 "  - Bose-Einstein condensation"} <= set(terms),
            "Invalid citation keywords")


def release_files():
    for folder, subdirs, filenames in os.walk("."):
        subdirs[:] = sorted(d for d in subdirs if d not in (".lake", ".git"))
        for d in subdirs:
            require(not Path(folder, d).is_symlink(), f"Directory symlink at {folder}/{d}")
        for name in sorted(filenames):
            if name in (".git", ".DS_Store"):
                continue
            path = Path(folder, name)
            require(path.is_file() and not path.is_symlink(), f"Unexpected file type at {path}")
            yield path


def audit():
    require(read("lean-toolchain").strip() == "leanprover/lean4:v4.36.0", "Unexpected toolchain")
    version = subprocess.check_output(["lean", "--version"], text=True).strip()
    require(version.startswith("Lean (version 4.36.0,"), version)
    print(version, flush=True)
    print(capture("lake", "--version"), flush=True)
    require("commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9" in version, "Unexpected Lean revision")
    require(hashlib.sha256(Path("lakefile.toml").read_bytes()).hexdigest() ==
            "318c7b3ad2d1dc12e9d1a3d91ec680743638b91d4a5172f6791d9eddc2befc0c",
            "Unexpected build settings")
    require(hashlib.sha256(Path("lake-manifest.json").read_bytes()).hexdigest() ==
            "72cdd00f5beb0670cd677bccd86ed5004d404a6704ca0cd821f32612f6faa7dc",
            "Unexpected package manifest")
    deps = load_json("lake-manifest.json")["packages"]
    require([(p["inputRev"], p["rev"]) for p in deps if p["name"] == "mathlib"] ==
            [("v4.36.0", REV)], "Unexpected Mathlib revision")
    for dep in deps:
        root = Path(".lake/packages", dep["name"])
        actual = subprocess.check_output(["git", "-C", root, "rev-parse", "HEAD"], text=True)
        require(actual.strip() == dep["rev"], f"Wrong revision in {root}")
        subprocess.run(["git", "-C", root, "diff", "--quiet", "HEAD", "--"], check=True)
        extra = subprocess.check_output(["git", "-C", root, "ls-files", "--others",
                                         "--exclude-standard", "--", "*.lean"])
        require(not extra, f"Untracked Lean sources in {root}")
        for name in ("BH", "Solution", "Challenge"):
            require(not (root / name).exists() and not (root / (name + ".lean")).exists(),
                    f"Local module shadowed by {root}/{name}")
    print(f"All {len(deps)} pinned dependencies clean. Mathlib {REV}.", flush=True)
    cfg = load_json("comparator.json")
    require(cfg == dict(challenge_module="Challenge", solution_module="Solution",
                        theorem_names=TARGETS, permitted_axioms=AX), "Unexpected comparator config")
    spec = read("Challenge.lean")
    require(len(spec.splitlines()) <= 1000 and Path("Challenge.lean").stat().st_size <= 102400,
            "Challenge too large")
    require(spec.startswith("module\n\npublic import Mathlib\n\n") and imports(spec) == ["Mathlib"],
            "Unexpected challenge imports")
    model = read("BH/Model.lean")
    require(model.endswith("end BH\n") and spec.startswith(model.removesuffix("end BH\n")),
            "Independent model text differs from BH/Model.lean")
    require(hashlib.sha256(Path("Challenge.lean").read_bytes()).hexdigest() ==
            "e3b7077c43254fac644be2a68d78462adf5bd1d650039d27b9af81f8396af36b",
            "Unexpected statement or definition in Challenge.lean")
    covered = read("scripts/Interface.lean").split("let model : Array Name := #[")[1].split("]")[0]
    model_decls = re.findall(r"^(?:abbrev|def|theorem) ([\w.]+)", model, re.M)
    require(len(model_decls) == 42 and model_decls == re.findall(r"\x60BH\.([\w.]+)", covered),
            "Update the interface audit to cover the entire model")
    statements = spec[len(model.removesuffix("end BH\n")):]
    solution = read("Solution.lean")
    inventory = ["BH." + t for t in re.findall(r"^theorem\s+(\w+)", solution, re.M)]
    require(inventory == TARGETS and len(set(inventory)) == len(GOALS), "Invalid solution inventory")
    require(["BH." + t for t in re.findall(r"^theorem\s+(\w+)", statements, re.M)] == inventory
            and spec.count(SLOT) == len(GOALS), "Invalid independent statement inventory")
    for name in inventory:
        start = "theorem " + name.split(".")[1] + " "
        signature = start + statements.split(start, 1)[1].split(SLOT, 1)[0]
        require(solution.count(signature + " :=") == 1, f"Missing statement in Solution.lean for {name}")
    require(re.findall(r"^#print axioms (\S+)$", read("Axioms.lean"), re.M) == inventory
            and imports(read("Axioms.lean")) == ["Solution"], "Update Axioms.lean")
    print(f"Challenge.lean {len(spec.splitlines())} lines, {len(spec.encode())} bytes, "
          f"{len(GOALS)} independent statements.", flush=True)
    nodes = [Path("Challenge.lean"), Path("Solution.lean"), *sorted(Path("BH").rglob("*.lean"))]
    files = [*nodes, Path("Axioms.lean"), Path("scripts/Interface.lean")]
    actual = set()
    total = 0
    sizes = {"comparator.json": 2**20, "lakefile.toml": 2**20, "lakefile.lean": 2**20,
             "LICENSE": 2**20, "formalization.yaml": 256 * 1024}
    require(Path("lakefile.toml").is_file() and not Path("lakefile.lean").exists(),
            "Expected only lakefile.toml")
    require(hashlib.sha256(Path("LICENSE").read_bytes()).hexdigest() == OFFICIAL_APACHE2_SHA256,
            "Unexpected Apache-2.0 text")
    check_metadata(cfg)
    for path in release_files():
        size = path.stat().st_size
        if path.name in sizes or path.name.startswith("lakefile."):
            require(size <= sizes.get(path.name, 2**20), f"Oversized {path}")
        total += size
        if path.suffix == ".lean":
            actual.add(path)
    print(f"Project size {total} bytes, {len(actual)} Lean files.", flush=True)
    require(total <= 500 * 2**20, "Project exceeds repository limit")
    require(len(actual) == SOURCES and actual == set(files), "Unexpected or missing Lean source")
    print(f"Longest Lean source {max(len(read(p).splitlines()) for p in files)} lines.", flush=True)
    graph = {}
    for p in files:
        code = read(p)
        require(not p.is_symlink() and code.startswith("module\n") and len(code.splitlines()) <= 10000,
                f"Module header, symlink or line limit: {p}")
        scan = re.sub(r"^#print axioms ", "", code, flags=re.M) if p == Path("Axioms.lean") else code
        if p == Path("Challenge.lean"):
            scan = scan.replace(SLOT, "")
        match = BAN.search(scan)
        require(not match, f"Prohibited token in {p}: {match and match[0]}")
        if p not in nodes:
            continue
        deps = imports(code)
        require(deps and all(n == "Mathlib" or n.startswith("BH.") for n in deps),
                f"Forbidden or missing import in {p}")
        graph[p] = {Path(n.replace(".", "/") + ".lean") for n in deps if n.startswith("BH.")}
    # Bound concurrent elaboration by the graph itself, including during comparison.
    proof = {p: ds for p, ds in graph.items() if p != Path("Challenge.lean")}
    reach = {}
    while len(reach) < len(proof):
        ready = [p for p, ds in proof.items() if p not in reach and ds <= reach.keys()]
        require(ready, "Cycle or missing proof module")
        for p in ready:
            reach[p] = proof[p].union(*(reach[q] for q in proof[p]))
    require(reach[Path("Solution.lean")] == proof.keys() - {Path("Solution.lean")},
            "Unreachable proof module")
    for triple in itertools.combinations(reach, 3):
        require(any(a in reach[b] for a in triple for b in triple), f"Wide import graph at {triple}")
    print(f"Solution reaches {len(reach)} modules with at most two independent builds.", flush=True)
    return sorted(".".join(p.with_suffix("").parts) for p in proof), files


SUPPORT = tuple(map(Path, (
    ".github/workflows/palomar-preflight.yml",
    "CITATION.cff", "LICENSE", "comparator.json", "formalization.yaml",
    "lake-manifest.json", "lakefile.toml", "lean-toolchain",
    "scripts/check.py", "scripts/compare.sh", "scripts/verify.sh")))


def manifest(paths):
    """Hash the raw bytes of the verification inputs in path order."""
    return "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.as_posix()}\n"
                   for p in sorted(paths, key=lambda p: p.as_posix()))


def fingerprint(files):
    return manifest([*files, *SUPPORT])


def digest(rows):
    return hashlib.sha256(rows.encode("utf-8")).hexdigest()


def check_manifest():
    """Check the recorded inputs offline without requiring any Lean build artifacts."""
    files = set(release_files())
    lean = {p for p in files if p.suffix == ".lean"}
    require(len(lean) == SOURCES and set(SUPPORT) <= files, "Unexpected or missing verification inputs")
    extra = files - lean - set(SUPPORT) - {Path("README.md"), Path(".gitignore")}
    require(all(p.parts[0] == "docs" for p in extra), "Unexpected files outside docs")
    rows = fingerprint(lean)
    require(rows.encode("utf-8") == Path("docs/verification/sources.sha256").read_bytes(),
            "Verification inputs differ from the recorded manifest")
    total = sum(p.stat().st_size for p in files)
    require(total <= 500 * 2**20, "Project exceeds repository limit")
    print(f"Project: {len(files)} files, {total} bytes")
    print(f"Lean files: {len(lean)}. Verification inputs: {len(rows.splitlines())}.")
    print(f"lean-sha256        {digest(manifest(lean))}")
    print(f"inputs-sha256      {digest(rows)}")


def capture(*cmd):
    return subprocess.check_output(cmd, encoding="utf-8").strip()


def run(label, args, env=None):
    start = time.monotonic()
    print(f"Starting {label}", flush=True)
    out = []
    with subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          env=env, encoding="utf-8") as proc:
        for line in proc.stdout:
            print(line, end="", flush=True)
            out.append(line)
        rc = proc.wait()
    require(rc == 0, f"{label} failed with code {rc}")
    print(f"Completed {label} in {time.monotonic()-start:.2f} s", flush=True)
    return "".join(out)


def check_axioms(output, expected):
    found = []
    for line in re.sub(r",\n[ \t]+", ", ", output).splitlines():
        m = re.fullmatch(r"'([^']+)' depends on axioms: \[([^]]+)\]", line)
        require(m and sorted(m[2].split(", ")) == sorted(AX), "Unexpected axiom report: " + line)
        found.append(m[1])
    require(found == expected, "Axiom order or coverage mismatch")


def restate():
    """Recreate the complete statement in a new namespace and apply only the public proofs."""
    code = read("Challenge.lean").replace("public import Mathlib",
                                          "public import Mathlib\npublic import Solution")
    code = code.replace("namespace BH\n", "namespace Restated\n").replace("end BH\n", "end Restated\n")
    for name, args in GOALS:
        code = code.replace(SLOT, f" :=\n  {name} {args}", 1)
    require(not BAN.search(code), "Invalid regenerated statement")
    names = ["Restated." + n.split(".")[1] for n in TARGETS]
    code += "\nset_option pp.fullNames true\n" + "".join("#print axioms " + n + "\n" for n in names)
    return code, names


def warnings(output, statements=False):
    expected = [i for i, line in enumerate(read("Challenge.lean").splitlines(), 1)
                if line.startswith("theorem ") and not line.startswith("theorem H_hermitian ")] if statements else []
    warnings = [line for line in output.splitlines() if "warning:" in line.lower()]
    positions = []
    for line in warnings:
        m = re.search(r"Challenge\.lean:(\d+):\d+: (?:warning: )?declaration uses .sorry.", line)
        require(m, f"Unexpected warning: {line}")
        positions.append(int(m[1]))
    require(sorted(positions) == expected, "Unexpected warnings or missing statement placeholders")


def build(graph, hashes):
    threads = "LEAN_NUM_THREADS LEAN_IMPORT_WORKERS OMP_NUM_THREADS OPENBLAS_NUM_THREADS " \
              "MKL_NUM_THREADS VECLIB_MAXIMUM_THREADS BLIS_NUM_THREADS NUMEXPR_NUM_THREADS"
    require(all(os.environ[t] == "1" for t in threads.split()) and os.environ["PYTHONHASHSEED"] == "0"
            and os.environ["JOBS"] in ("1", "2") and not os.environ.get("LEAN_PATH"),
            "Use VERIFY_JOBS=2 ./scripts/verify.sh")
    print(f"Up to {JOBS} worker(s), one thread per Lean worker, PYTHONHASHSEED=0.")
    # Dependency preparation is separate. Fail before building anything if the cache is stale.
    lake = ["lake", "--no-cache", "--no-ansi"]
    run("cached Mathlib preflight", [*lake, "--no-build", "build", "Mathlib"])
    work = Path(tempfile.mkdtemp(prefix="verify-", dir=".lake")).resolve().relative_to(ROOT)
    print(f"Build directory: {work}", flush=True)
    (work / "sources.sha256").write_text(hashes, encoding="utf-8")
    (work / "modules.txt").write_text("".join(m + "\n" for m in sorted(graph)), encoding="utf-8")
    shadow, names = restate()
    (work / "Restated.lean").write_text(shadow, encoding="utf-8")
    old = Path(".lake/build")
    if old.exists():
        require(not old.is_symlink(), "Unexpected symlink for project build directory")
        old.rename(work / "preexisting")
        print("Preserved previous build directory outside the build path.", flush=True)
    warnings(run("Challenge", [*lake, "build", "Challenge"]), statements=True)
    warnings(run("Solution", [*lake, "build", "Solution"]))
    env = os.environ.copy()
    env["LEAN_PATH"] = capture("lake", "env", "printenv", "LEAN_PATH")
    project = (ROOT / ".lake/build/lib/lean").resolve()
    paths = [Path(p).resolve() for p in env["LEAN_PATH"].split(os.pathsep)]
    for mod in [*graph, "Challenge"]:
        obj = Path(*mod.split(".")).with_suffix(".olean")
        require([p for p in paths if (p / obj).exists()] == [project], f"Missing or shadowed {mod}")
    lean = ["lean", "-j1", "-DautoImplicit=false", "-Dpp.unicode.fun=true"]

    def check(path, names):
        result = subprocess.run([*lean, str(path)], env=env, encoding="utf-8",
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        print(result.stdout, end="", flush=True)
        require(result.returncode == 0, f"Lean failed on {path}")
        check_axioms(result.stdout, names)

    with ThreadPoolExecutor(max_workers=JOBS) as pool:
        jobs = [pool.submit(check, Path("Axioms.lean"), TARGETS),
                pool.submit(check, work / "Restated.lean", names)]
        for job in jobs:
            job.result()
    print(f"Checked {len(TARGETS)} public and {len(TARGETS)} independently restated goals.")
    lib = Path(capture("lean", "--print-prefix"), "lib/lean")
    ext = "dylib" if sys.platform == "darwin" else "so"
    out = run("module, declaration and interface audit",
              ["lean", "-j1", f"--load-dynlib={lib}/libLake_shared.{ext}", "--run",
               "scripts/Interface.lean", "comparator.json", str(work / "modules.txt")], env)
    warnings(out)


if __name__ == "__main__":
    if sys.argv[1:] == ["--manifest"]:
        check_manifest()
        raise SystemExit(0)
    require(len(sys.argv) == 1, "usage: scripts/check.py [--manifest]")
    start = time.monotonic()
    graph, files = audit()
    inputs = fingerprint(files)
    print(f"Lean files: {len(files)}. Verification inputs: {len(inputs.splitlines())}.", flush=True)
    print(f"lean-sha256        {digest(manifest(files))}", flush=True)
    print(f"inputs-sha256      {digest(inputs)}", flush=True)
    build(graph, inputs)
    require(fingerprint(files) == inputs, "Verification inputs changed during build")
    print(f"All local Lean checks passed in {time.monotonic() - start:.2f} seconds.", flush=True)
