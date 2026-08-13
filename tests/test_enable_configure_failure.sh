#!/bin/bash
set -euo pipefail

# Verifies that docker/enable.sh aborts if configure.sh fails.

TMPDIR=$(mktemp -d)
trap 'rm -rf "$TMPDIR"' EXIT

# Copy the script under test into the temp workspace.
cp docker/enable.sh "$TMPDIR/enable.sh"

# Stub configure.sh to always fail.
cat > "$TMPDIR/configure.sh" <<'EOF'
echo "configure.sh: intentional failure" >&2
exit 1
EOF

# Stub downstream enable scripts that must NOT run.
mkdir -p "$TMPDIR/display" "$TMPDIR/jupyter" "$TMPDIR/camera"

cat > "$TMPDIR/display/enable.sh" <<'EOF'
#!/bin/bash
echo "display/enable.sh should not run"
EOF
chmod +x "$TMPDIR/display/enable.sh"

cat > "$TMPDIR/jupyter/enable.sh" <<'EOF'
#!/bin/bash
echo "jupyter/enable.sh should not run"
EOF
chmod +x "$TMPDIR/jupyter/enable.sh"

cat > "$TMPDIR/camera/enable.sh" <<'EOF'
#!/bin/bash
echo "camera/enable.sh should not run"
EOF
chmod +x "$TMPDIR/camera/enable.sh"

cd "$TMPDIR"

if bash enable.sh >out.txt 2>err.txt; then
    echo "FAIL: enable.sh should have exited non-zero" >&2
    exit 1
fi

if grep -Eq "display/enable.sh|jupyter/enable.sh|camera/enable.sh" out.txt; then
    echo "FAIL: enable.sh continued after configure.sh failure" >&2
    exit 1
fi

if ! grep -q "configure.sh failed, aborting" err.txt; then
    echo "FAIL: expected abort message not found" >&2
    cat err.txt >&2
    exit 1
