# Privacy and source review

Current-tree scan covered 132 tracked files, including 109 text files. No RFC1918 address patterns or confirmed credentials were found. A credential heuristic matched its own regex in one validation script. That is a false positive.

The scan found internal hostnames in 27 tracked files and workstation/absolute path references in 7 files. Those references remain in the private development source and are release blockers pending owner review and sanitization. The ignored local .env was not opened. No non-example tracked .env file was found.

Eighteen tracked PNG files were present. OCR and metadata tooling was unavailable, so image contents and metadata were not fully assessed. This is unresolved.

A synthetic sentinel test verified the allowlist .dockerignore excludes captures, environment sentinels, Git data, tests and qualification evidence from the container build context. The runtime Dockerfile copies only the processor entry point and processor module directory.

Do not use this report as proof that the source is suitable for public release. Preserve private findings separately and redact them before sharing.