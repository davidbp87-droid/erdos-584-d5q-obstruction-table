#!/bin/sh
set -e
nice -n 10 python3 verify.py
nice -n 10 python3 alt_verify.py
gcc -O2 -o d584 d584.c
nice -n 10 ./d584 7
