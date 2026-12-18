#!/bin/sh
# Download CRS Report RS20348 from EveryCRSReport.com (congress.gov refuses scripted requests).
set -eu
cd "$(dirname "$0")/../archive"
curl -fsSL -A "datahub.io data bot" -o RS20348.html https://www.everycrsreport.com/reports/RS20348.html
