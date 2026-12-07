#!/bin/bash
# Robust resumable download with automatic backoff against EBI 503 throttling.
cd /home/user/pain_mr/01_data_raw/external_brain
URL="https://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTS000031/QTD000559/QTD000559.all.tsv.gz"
F=young_559.tsv.gz
for round in $(seq 1 60); do
  if gzip -t "$F" 2>/dev/null; then echo "COMPLETE round=$round"; break; fi
  before=$(stat -c%s "$F" 2>/dev/null || echo 0)
  curl -s -m 240 -C - -o "$F" "$URL"
  after=$(stat -c%s "$F" 2>/dev/null || echo 0)
  echo "round=$round before=$before after=$after"
  if [ "$after" -eq "$before" ]; then
    # no progress -> throttled, back off
    sleep 75
  fi
done
gzip -t "$F" && echo "FINAL_OK lines=$(zcat $F | wc -l)"
