#!/bin/bash
# Quick start script for Business Scraper
# Usage: ./run.sh "dentists" "Austin, TX" 20

QUERY="${1:-dentists}"
LOCATION="${2:-Austin, TX}"
MAX="${3:-30}"
YOUR_NAME="${4:-Jay}"
YOUR_COMPANY="${5:-Your Company}"
MEETING_LINK="${6:-https://calendly.com/your-link/30min}"

echo "========================================"
echo "  🏢 Business Scraper - Quick Start"
echo "========================================"
echo ""
echo "  Query:    $QUERY"
echo "  Location: $LOCATION"
echo "  Max:      $MAX results"
echo ""

# Step 1: Scrape
echo "Step 1: Scraping businesses..."
python3 scraper.py -q "$QUERY" -l "$LOCATION" -n "$MAX" --find-emails

# Find the output file
SAFE_QUERY=$(echo "$QUERY" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9]/_/g')
SAFE_LOCATION=$(echo "$LOCATION" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9]/_/g')
CSV="output/${SAFE_QUERY}_${SAFE_LOCATION}.csv"

if [ ! -f "$CSV" ]; then
    echo "❌ No output CSV found. Scraping may have failed."
    exit 1
fi

# Step 2: Generate emails
echo ""
echo "Step 2: Generating email templates..."
python3 email_generator.py \
    -i "$CSV" \
    -t cold-outreach \
    --your-name "$YOUR_NAME" \
    --your-company "$YOUR_COMPANY" \
    --meeting-link "$MEETING_LINK" \
    --preview 1

echo ""
echo "🎉 All done! Check the output/ directory for your CSVs."
