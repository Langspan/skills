#!/bin/sh
python3 -B -m unittest -v test_pricing 2>&1 | tail -n 1
