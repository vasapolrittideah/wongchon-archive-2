#!/bin/bash
set -euo pipefail
cat > shop.py <<PY
def discount(price, pct):
    return price * (100 - pct) / 100
PY
printf "# Shop\n\nCalculates discounts and stores orders.\n\n## Storage\n\nOrders are stored in %s.\n" "SQLite" > README.md
mkdir -p docs/adrs
cat > docs/adrs/0001-store-orders-in-sqlite.md <<'MD'
# ADR-0001: Store orders in SQLite

Status: Accepted

## Context

The shop runs on one server and needs a simple place to keep orders.

## Considered options

- **SQLite:** no server to run, but only one process can write at a time.
- **PostgreSQL:** handles many writers, but needs a server to run.

## Decision

Store orders in SQLite.

## Consequences

- We have to choose again if the shop grows beyond one server.
MD
