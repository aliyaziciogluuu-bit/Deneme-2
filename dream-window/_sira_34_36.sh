#!/bin/bash
cd "$(dirname "$0")"
python3 yeni_sahne.py uret 34-snowy-village-cabin > _log_34.txt 2>&1
python3 yeni_sahne.py uret 36-frozen-lake-cabin --dakika 180 > _log_36.txt 2>&1
echo BITTI > _sira_34_36.bitti
