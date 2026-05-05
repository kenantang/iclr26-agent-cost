#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
tsv="${1:-$root/data/evidence_papers.tsv}"
if [[ "$tsv" != /* ]]; then
  tsv="$root/$tsv"
fi
pdf_dir="$root/pdfs"
txt_dir="$root/texts"
keep_pdfs="${KEEP_PDFS:-0}"

mkdir -p "$pdf_dir" "$txt_dir"

while IFS=$'\t' read -r id _title pdf_path; do
  pdf_file="$pdf_dir/$id.pdf"
  txt_file="$txt_dir/$id.txt"

  if [[ ! -s "$pdf_file" ]]; then
    for attempt in 1 2 3 4 5; do
      if curl -fsSL --retry 5 --retry-delay 5 --retry-all-errors \
        -o "$pdf_file" "https://openreview.net${pdf_path}"; then
        break
      fi
      rm -f "$pdf_file"
      sleep $((attempt * 20))
    done
    if [[ ! -s "$pdf_file" ]]; then
      echo "download failed for $id" >&2
      continue
    fi
    sleep 0.5
  fi

  if [[ ! -s "$txt_file" ]]; then
    pdftotext -layout "$pdf_file" "$txt_file" || {
      rm -f "$txt_file"
      echo "pdftotext failed for $id" >&2
    }
  fi

  if [[ "$keep_pdfs" != "1" ]]; then
    rm -f "$pdf_file"
  fi
done < "$tsv"
