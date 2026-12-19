# Rollback procedure

Pin consumers to an immutable OCI digest rather than a floating latest tag. To roll back, update the Dagu/container deployment reference to the last reviewed digest, validate the expected configuration and output schema, and restart only through the separately authorized deployment procedure.

Do not delete prior images, volumes, captures or derived artifacts as part of rollback. Preserve the failed run manifest and sanitized logs for review. Image publication and deployment are outside this assignment.