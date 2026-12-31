#!/bin/bash
# The image ships no VASP: check that the placeholder refuses to pretend.
set -u
if vasp_std >/dev/null 2>&1; then
    echo "vasp_std placeholder exited 0 without computing anything" >&2
    exit 1
fi
echo "vasp_std refuses to run without a licensed binary"
