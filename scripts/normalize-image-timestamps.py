#!/usr/bin/env python3
"""Normalize image filesystem timestamps after all package and user setup."""
import os
import sys

epoch = int(sys.argv[1])
excluded_dirs = {"/proc", "/sys", "/dev", "/run"}
excluded_files = {
    "/etc/hosts", "/etc/hostname", "/etc/resolv.conf",
    "/tmp/apk-packages.lock.json", "/tmp/install-locked-apks.py",
    "/tmp/normalize-image-timestamps.py",
}
count = 0
for root, dirs, files in os.walk("/", topdown=True, followlinks=False):
    dirs[:] = [d for d in dirs if os.path.join(root, d) not in excluded_dirs]
    for name in files + dirs:
        path = os.path.join(root, name)
        if path in excluded_files:
            continue
        try:
            os.utime(path, (epoch, epoch), follow_symlinks=False)
            count += 1
        except OSError as exc:
            # Docker injects these files as read-only mounts and they are
            # excluded above. Any other filesystem error should fail closed.
            raise SystemExit(f"cannot normalize image timestamp for {path}: {exc}")
os.utime("/", (epoch, epoch))
print(f"Normalized {count} image filesystem entries to epoch {epoch}")
