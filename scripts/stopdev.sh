#!/usr/bin/env bash
# Stops the local chain started by scripts/dev.sh.
pids=$(pgrep -f "gnodev local -deploy-key g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q" || true)
if [ -n "$pids" ]; then kill $pids; echo "stopped $pids"; else echo "not running"; fi
