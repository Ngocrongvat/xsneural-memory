#!/bin/bash
# Create databases for XsNeuralMemory (app + tests).
# Runs only on first container init (empty data volume).
set -e
createdb -U "$POSTGRES_USER" xsneuralmemory 2>/dev/null || true
createdb -U "$POSTGRES_USER" xsneuralmemory_test 2>/dev/null || true
