# Dagu synthetic orchestration

The included workflow and helper were executed with Dagu 2.28.1. It selected a declared synthetic fixture, launched a test-only harness container, denied networking, dropped capabilities, set memory/CPU bounds, and used a distinct named volume. It verified output schema, repeated processing, source hash preservation, persistence across processor restart, and cleanup behavior.

This is a synthetic qualification workflow. It does not establish operational capture authorization, production data handling, deployed Dagu job compatibility, or production Docker socket security. OS-14 remains partially qualified until separately approved operational capture execution.