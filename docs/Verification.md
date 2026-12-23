# Verification and Reproduction

[Overview](../README.md) · [Independent specification](../Challenge.lean) ·
[Proofs](../Solution.lean) · [Proof guide](Proof.md) ·
[Module index](Modules.md) · [Build log](verification/build.log) ·
[Comparator log](verification/comparator.log) ·
[Checker timestamps](verification/checker.log) ·
[Palomar static log](verification/registry.log) ·
[Input manifest](verification/sources.sha256)

This document records the local verification executed on this standalone
repository on 2026-12-23 UTC (`09:54:24` to `10:35:43` UTC) on an arm64 macOS
host. A single clean two-worker build and declaration audit
([`scripts/verify.sh`](../scripts/verify.sh)) was followed immediately by a
dual-kernel export comparison ([`scripts/compare.sh`](../scripts/compare.sh)),
with each Lean worker restricted to a single thread.

## Observed timings and resource usage

Elapsed wall times, CPU times, and maximum resident set sizes (RSS) were
recorded with `/usr/bin/time -l` (excluding one-time Mathlib cache retrieval).
Peak RSS reports a single-process high-water mark rather than the simultaneous
sum across concurrent workers or a Linux cgroup limit.

| Command | UTC window | Wall (s) | User (s) | Sys (s) | Peak RSS (bytes) | Exit |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| [`VERIFY_JOBS=2 ./scripts/verify.sh`](verification/build.log) | 09:54:24–10:19:58 | 1,533.82 | 393.12 | 196.52 | 2,908,815,360 | 0 |
| [`./scripts/compare.sh`](verification/comparator.log) | 10:19:58–10:35:43 | 945.43 | 427.76 | 128.82 | 4,758,650,880 | 0 |
| Combined local verification | 09:54:24–10:35:43 | 2,479.25 | 820.88 | 325.34 | — | 0 |

Key timing breakdowns from the two runs:

* **Single-pass clean build (`scripts/verify.sh`).** After confirming all
  18,249 cached Mathlib targets up-to-date in `30.14 s`, `Challenge` built from
  an empty build directory in `42.10 s` (emitting only the 17 expected
  `declaration uses sorry` warnings at the 17 independent theorem slots), and
  `Solution` together with all 21 `BH/` modules built cleanly in `1,047.12 s`
  with **zero warnings** (the longest single module was
  [BH.PairedPaths](../BH/PairedPaths.lean) at `115 s`). The local module,
  declaration, and interface audit ([`scripts/Interface.lean`](../scripts/Interface.lean))
  completed in `331.06 s`.
* **Dual-kernel comparison (`scripts/compare.sh`).** Using the monotonic
  line-receipt timestamps recorded in [checker.log](verification/checker.log)
  (which may include output buffering):
  * `con-ron --jobs=2 --verified` accepted all **65,031 exported declarations**
    (including transitive Mathlib and Lean core dependencies, plus 30
    in-process `Lean.Syntax` records folded by `con-ron` and 2 hoisted `Nat.mul`
    declarations) in approximately **95.29 s** (`506.89 s` to `602.18 s`).
  * Lean's default kernel accepted the same export in approximately
    **343.16 s** (`602.18 s` to `945.34 s`), finishing with
    `Your solution is okay!`.

## Scope of local checks

1. **Static source and metadata audit.**
   [`scripts/check.py`](../scripts/check.py) validates the pinned Lean
   toolchain and Mathlib revision, clean Git checkouts of all nine packages in
   `lake-manifest.json`, verbatim official Apache-2.0 `LICENSE` text,
   consistency of [`formalization.yaml`](../formalization.yaml) and
   [`CITATION.cff`](../CITATION.cff), exactness of
   [`comparator.json`](../comparator.json), repository and file size limits,
   `module` headers, prohibited tokens (`sorry`, `admit`, `axiom`,
   `native_decide`, `unsafe`, `partial`, `implemented_by`, etc.) outside the
   seventeen intentional placeholders in `Challenge.lean`, verbatim agreement
   between the model sections of `Challenge.lean` and `BH/Model.lean`,
   acyclicity and full reachability of all 22 modules in the `Solution` import
   graph (with width at most two so no more than two local modules build
   concurrently), and absence of `Challenge` from the transitive import closure
   of `Solution`.
2. **Single clean build.**
   `scripts/verify.sh` preserves any preexisting `.lake/build` directory outside
   the build path and builds `Challenge` and then `Solution` once from an empty
   project build directory (`VERIFY_JOBS=2`, single-threaded per Lean worker).
   Any build error or unexpected warning aborts the run.
3. **Axiom audit and independent restatement.**
   In parallel, `scripts/verify.sh` checks [Axioms.lean](../Axioms.lean) and a
   generated `Restated.lean` that re-elaborates all model definitions and all
   seventeen theorem statements from `Challenge.lean` in a fresh namespace
   `Restated` and proves each solely by applying the corresponding theorem from
   `Solution.lean`. All 17 public targets and all 17 restated targets depend
   exclusively on `[propext, Classical.choice, Quot.sound]`.
4. **Full local declaration and interface audit.**
   [`scripts/Interface.lean`](../scripts/Interface.lean) loads `Challenge` and
   `Solution` into separate environments forked from the same immutable Mathlib
   import state and traverses every local kernel declaration. It audited all
   **8,068 local kernel declarations** in `Solution` (6,382 theorems, 1,513
   definitions, 57 inductive types, 59 constructors, and 57 recursors, with
   zero opaque or axiom declarations) and all
   **49 non-placeholder declarations** in `Challenge` (8 theorems and 41
   definitions), checking body-for-body equality of all 42 named model
   declarations and exact type and axiom agreement for all 17 targets via
   `Lake.Check.compareAt` and `Lake.Check.checkAxioms`. This step is a local
   preflight diagnostic; independent replay of exported declarations is
   performed by Lake Comparator.
5. **Dual-kernel Lake Comparator replay.**
   [`scripts/compare.sh`](../scripts/compare.sh) validates that the committed
   `comparator.json` omits `external_kernels`, writes a temporary configuration
   enabling only `con-ron --jobs=2 --verified`, and invokes `lake comparator`
   so that both `con-ron` and Lean's default kernel independently accept all
   seventeen targets. The temporary configuration is removed on exit.

## Pinned environment and input fingerprints

| Item | Checked value |
| --- | --- |
| Operating system | macOS 27.2.1 (`26B131`), arm64 |
| Host hardware | 10 logical CPUs, 24 GiB RAM |
| Python | 3.12.3 |
| Lean | `4.36.0`, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` |
| Lake | `5.0.0-src+611c117` |
| Mathlib | `v4.36.0`, commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |
| `LICENSE` SHA-256 | `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30` (verbatim Apache-2.0) |
| `con-ron` binary SHA-256 | `7465bff67f9fdb1313bae4ad3cd32a876b8271bd09143e28c78ed452649fa6b3` |
| `lean-sha256` (25 Lean files) | `4b9a10293f457c889a7c55b580159483c9a107186a65333a44976e6acfc4a597` |
| `inputs-sha256` (36 verification inputs) | `db5af7df10c11be027a59e080d98a68335dcb2ea728f4f36ffb7f05a6a1f4a7d` |
| Lean source inventory | 25 files, 51,476 physical lines, 2,017,674 bytes; all start with `module`; longest file [BH/PairedPaths.lean](../BH/PairedPaths.lean) (4,143 lines) |
| `Challenge.lean` | 298 physical lines, 15,315 bytes; sole import `public import Mathlib` |

The manifest [docs/verification/sources.sha256](verification/sources.sha256)
lists all 36 verification inputs in path order: all 25 Lean files plus the 11
support files (`.github/workflows/palomar-preflight.yml`, `CITATION.cff`,
`LICENSE`, `comparator.json`, `formalization.yaml`, `lake-manifest.json`,
`lakefile.toml`, `lean-toolchain`, `scripts/check.py`, `scripts/compare.sh`,
and `scripts/verify.sh`). Documentation, logs, and `.gitignore` are excluded
from `inputs-sha256`.

The complete standalone repository occupies **46 files and 2,209,777 bytes
(2.11 MiB)** (exact byte count checked by `python3 -B scripts/check.py --manifest`),
well below Palomar's 500 MiB public-checkout limit. The earlier `Project size
2199510 bytes` and `inputs-sha256 f4859f3a...` lines in
[build.log](verification/build.log) reflect the clean build recorded before
aligning the title, description, and background references in
`formalization.yaml` and `CITATION.cff` (and the reference-count assertion in
`scripts/check.py`), updating the `PalomarSubmission` pin in
`.github/workflows/palomar-preflight.yml`, and finalizing documentation. All 25
Lean source files (`lean-sha256`), `scripts/verify.sh`, `scripts/compare.sh`,
`comparator.json`, `LICENSE`, `lakefile.toml`, `lake-manifest.json`, and
`lean-toolchain` remain byte-for-byte unchanged, and `scripts/check.py` metadata,
source, and manifest audits pass on the current files.

The initial commit also carries a `Source-Manifest-SHA256` trailer recording
the raw byte-for-byte digest of all release files outside `.git` and `.lake`.
On a clean checkout, the commands below print the recorded trailer and
recompute it:

```sh
git log --max-parents=0 --format='%(trailers:key=Source-Manifest-SHA256,valueonly)'
python3 -B - <<'PY'
import sys
sys.path.insert(0, "scripts")
import check
print(check.digest(check.manifest(check.release_files())))
PY
```

## Reproducing the verification

Start from a clean checkout of this repository with Git, Bash, `elan`, and
Python 3.11 or newer installed, and run all commands from the repository root.
The offline manifest check requires only the Python standard library.

```sh
python3 -B scripts/check.py --manifest
export PATH="$HOME/.elan/bin:$PATH"
export LEAN_NUM_THREADS=1 LEAN_IMPORT_WORKERS=1 OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONHASHSEED=0
lake exe cache get
VERIFY_JOBS=2 /usr/bin/time -l ./scripts/verify.sh
/usr/bin/time -l ./scripts/compare.sh
```

On Linux, omit `/usr/bin/time -l` (or use `/usr/bin/time -v`).

## PalomarSubmission static checks

Using a clean checkout of
[`PalomarRegistry/PalomarSubmission`](https://github.com/PalomarRegistry/PalomarSubmission/tree/da3848c7ad9afbcc0b500209447885d2578bd38a)
at commit `da3848c7ad9afbcc0b500209447885d2578bd38a`, we ran its
[metadata validator](https://github.com/PalomarRegistry/PalomarSubmission/blob/da3848c7ad9afbcc0b500209447885d2578bd38a/scripts/submission_contract.py),
[source inspector](https://github.com/PalomarRegistry/PalomarSubmission/blob/da3848c7ad9afbcc0b500209447885d2578bd38a/scripts/source_requirements.py),
[SPDX license detector](https://github.com/PalomarRegistry/PalomarSubmission/blob/da3848c7ad9afbcc0b500209447885d2578bd38a/scripts/detect_license.rb)
(with Ruby 3.4.8, Bundler 2.7.2, and pinned Licensee 10.0.0),
[comparator and manifest checks](https://github.com/PalomarRegistry/PalomarSubmission/blob/da3848c7ad9afbcc0b500209447885d2578bd38a/scripts/verify_submission.py),
and live
[ORCID validation](https://github.com/PalomarRegistry/PalomarSubmission/blob/da3848c7ad9afbcc0b500209447885d2578bd38a/scripts/orcid_validation.py)
locally against this standalone repository. As recorded in
[docs/verification/registry.log](verification/registry.log), all checks passed:
`v0.4` metadata (`original`, `substantive-development`), ORCID checksum and
live record check (`2026-12-23T17:12:39Z`), arXiv and MSC2020 classifications,
17 targets with 3 standard axioms and no `external_kernels`, verbatim official
Apache-2.0 `LICENSE` (`cfc7749b96...`) detected as `Apache-2.0` by Licensee
10.0.0 and matching `CITATION.cff` and `formalization.yaml`, 9 pinned packages
agreeing with the Mathlib manifest with no module shadowing, exact 50-target
comparator export lists matching both `Challenge` and `Solution` in
[comparator.log](verification/comparator.log), and 25 `module` Lean files with
`Challenge.lean` importing only `Mathlib` within both the 1,000-line / 100 KiB
hard cap and the 300-line / 32 KiB preferred bound.

In `formalization.yaml`, Palomar's v0.4 person objects (`name`, `github`,
`orcid`) are used for the project author and original-proof source, while
background papers use string author lists. Flattening those two person objects
to names was verified against the upstream generic `v0.4.schema.json`, and
[CITATION.cff](../CITATION.cff) was verified against the CFF 1.2.0 schema,
while the committed `formalization.yaml` conforms to PalomarSubmission's
person-record contract.

<details>
<summary>Reproducing the PalomarSubmission static check</summary>

Set `PALOMAR` to a local checkout of `PalomarRegistry/PalomarSubmission` at
commit `da3848c7ad9afbcc0b500209447885d2578bd38a` with Python 3.11+ and PyYAML
installed, and run from the repository root:

```sh
python3 -B - <<'PY'
import hashlib, json, os, subprocess, sys
from pathlib import Path
import yaml

root = Path.cwd()
pal = Path(os.environ["PALOMAR"]).resolve()
sys.path.insert(0, str(pal))
from scripts import submission_contract as sc, source_requirements as sr, verify_submission as vs

rev = subprocess.check_output(["git", "-C", str(pal), "rev-parse", "HEAD"], text=True).strip()
assert rev == "da3848c7ad9afbcc0b500209447885d2578bd38a"
assert vs.ROOT == pal
print("PalomarSubmission", rev, "Python", sys.version.split()[0], "PyYAML", yaml.__version__)
m = sc.load_formalization_metadata(root / "formalization.yaml")
p = sc.normalized_provenance(m)
print(m["version"], p["result_origin"], p["repository_role"], m["classification"])
assert p["result_origin"] == "original"
assert sc.declared_orcids(m, p) == ["0009-0002-7439-7066"]
c = vs.load_comparator_config(root / "comparator.json")
assert c["theorem_names"] == m["alignment"]["targets"] and "external_kernels" not in c
assert set(c["permitted_axioms"]) == vs.STANDARD_AXIOMS
print(len(c["theorem_names"]), "targets", len(c["permitted_axioms"]), "standard axioms")
lic = vs.repository_license_file(root)
cff = yaml.safe_load((root / "CITATION.cff").read_text(encoding="utf-8"))
assert lic.name == "LICENSE" and cff["license"] == m["project"]["license"] == "Apache-2.0"
print(lic.name, hashlib.sha256(lic.read_bytes()).hexdigest())
t = (root / "lean-toolchain").read_text(encoding="utf-8").strip()
rc = json.loads((pal / "checker-revisions.json").read_text(encoding="utf-8"))["checkers"][t]
print("Lean", vs.supported_toolchain(t), "registry con-ron", rc["release_tag"])
deps = vs.manifest_packages(root)
mathlib, = [d for d in deps if d["name"] == "mathlib"]
assert vs.allowed_roots()[1][mathlib["repository"].lower()]["include_semver_release_tags"]
print(len(deps), "pinned packages", mathlib["repository"], mathlib["revision"])
e, issues = sr.inspect_lean_sources(root)
assert not issues, issues
files = sr.lean_source_files(root)
rows = json.loads(subprocess.check_output(["lean", "-j1", "--deps-json", *files]))["imports"]
headers = {f: vs.parse_lean_header(json.dumps({"imports": [row]}))
           for f, row in zip(files, rows, strict=True)}
assert all(h.is_module for h in headers.values())
q = root / "Challenge.lean"
assert headers[q].imports == ("Mathlib",)
assert q.stat().st_size <= vs.MAX_CHALLENGE_BYTES
assert sr.physical_lines(q.read_text(encoding="utf-8")) <= vs.MAX_CHALLENGE_LINES
assert all("Challenge" not in h.imports for h in headers.values())
print(e["files_checked"], "Lean modules, largest", max(sr.physical_lines(f.read_text(encoding="utf-8")) for f in files), "lines")
print("Static checks passed.")
PY
```

</details>

## Platform differences and limitations

On Linux, Lake Comparator isolates builds using `bubblewrap` and unprivileged
Linux user namespaces. On macOS, where Linux namespaces are unavailable,
[`scripts/compare.sh`](../scripts/compare.sh) wraps the entire process tree in
macOS Seatbelt (`sandbox-exec`) with a fresh temporary `HOME`, disabled network
access, and writes restricted to `.lake/`, the temporary directory, and
`/dev/null`, passing `--inadvisably-no-sandbox` to Lake (which prints the
`WARNING: Sandbox disabled` line near the top of
[comparator.log](verification/comparator.log)). Local scripts should only be
executed on trusted checkouts.

The pinned Palomar
[checker table](https://github.com/PalomarRegistry/PalomarSubmission/blob/da3848c7ad9afbcc0b500209447885d2578bd38a/checker-revisions.json#L52-L59)
pairs Lean 4.36.0 with a `con-ron` build tagged `v4.37.0-rc2`, whereas this
local run used the `con-ron` binary bundled with Lean 4.36.0. Hosted Linux
GitHub Actions execution (e.g., on `palomar-standard-v1` or
`palomar-namespace-16x32-v1`), Verso HTML rendering, advisory `nanoda` replay,
Palomar Registry acceptance, and independent peer review are outside the scope
of this local verification record.
