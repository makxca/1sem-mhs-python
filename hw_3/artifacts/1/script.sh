#!/bin/bash

uv run python ./src/matrix.py
mv ./matrix@.txt ./artifacts/1
mv ./matrix+.txt ./artifacts/1
mv ./matrix*.txt ./artifacts/1
