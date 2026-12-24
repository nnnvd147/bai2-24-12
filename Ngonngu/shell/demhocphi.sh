#!/bin/bash
FILE="$HOME/tensv_masv/data/khoahoc.csv"
count=$(awk -F',' 'NR>1 {
    gsub(/[^0-9]/, "", $4);
    if ($4 + 0 > 1000000) c++;
} END { print c + 0 }' "$FILE")
echo "So khoa hoc co hoc phi > 1.000.000 VND: $count"
