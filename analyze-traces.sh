#!/bin/bash

# Check if duration argument is provided
if [ -z "$1" ]; then
  echo "Usage: ./analyze-traces.sh <minDurationMs>"
  exit 1
fi

MIN_DURATION_MS=$1

# Convert ms to microseconds (Jaeger stores duration in microseconds)
MIN_DURATION_US=$((MIN_DURATION_MS * 1000))

# Query Jaeger API for api-gateway traces
curl -s "http://localhost:16686/api/traces?service=api-gateway&limit=20" \
| jq -r --argjson minDur "$MIN_DURATION_US" '
  .data[]
  | select(.spans | map(.duration) | add > $minDur)
  | .traceID
'
