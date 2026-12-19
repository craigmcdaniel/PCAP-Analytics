# Script provenance

Archive project automation under scripts/ before execution; record purpose, date, expected outputs and verification. Existing upstream shell scripts remain tracked. Earlier Desktop Commander bootstrap commands were not archived verbatim; the imported baseline, resulting working tree, and original scaffold backup preserve their effects. A Git checkpoint and a binary patch can preserve the current migration for replay. Do not include credentials or raw captures. No push to upstream weather.


## Unified local engineering CLI (RH02-E)

Run from the repository root with Python 3, Windows PowerShell, Git and Docker as needed.

```powershell
python scripts/osiris.py validate
python scripts/osiris.py audit --stage G:\Projects\OSIRIS-Release-Staging-RH02-B
python scripts/osiris.py build --tag osiris:local --allow-dirty
python scripts/osiris.py build --repeat --tag osiris:local-pair --allow-dirty --results qualification/local-pair.json
python scripts/osiris.py test --processor-image osiris:local --historical-image <local-history-image> --results qualification/local-tests.json
python scripts/osiris.py package --stage <curated-staging-directory> --output <new-archive.zip>
```

Omit `--allow-dirty` for a clean-source build. Dirty builds carry the Git revision label of HEAD and are engineering experiments, not release provenance. Paired builds require a new results path to protect earlier evidence. Use only a reviewed staging export for packaging. The package check rejects common excluded file types and verifies ZIP integrity, but does not certify file contents or licensing. Existing archives are never overwritten.

The CLI appends and flushes JSON Lines events to `qualification/osiris-cli-execution.jsonl`. Use `--log <path>` before the subcommand to choose another local log. Commands and combined child output are recorded; do not supply secrets in arguments or share logs without review. Exit codes are 0 for success, 1 for execution failure, 2 for argument usage and 3 for validation failure. Child exit codes are retained in the journal.

The existing PowerShell entry points remain available. Candidate builds share `OsirisBuild.psm1` for context construction and Docker arguments. The Dagu synthetic workflow continues to call its existing container action directly and requires no CLI changes. Environment-bound legacy scripts are retained for historical compatibility and should be reviewed before use.
