#!/bin/bash
# Static check that create-sdcard-image-from-scratch.sh reloads systemd
# after moving service files and before enabling/starting them.
set -e

SCRIPT="scripts/create-sdcard-image-from-scratch.sh"

awk '
    /mv .*\.service / { moved=1; reloaded=0 }
    moved && /daemon-reload/ { reloaded=1 }
    moved && /systemctl (enable|start)/ {
        if (!reloaded) {
            print "FAIL: systemctl enable/start without prior daemon-reload at line " NR
            exit 1
        }
        moved=0
    }
    END {
        if (moved && !reloaded) {
            print "FAIL: service file moved without daemon-reload"
            exit 1
        }
    }
' "$SCRIPT"
