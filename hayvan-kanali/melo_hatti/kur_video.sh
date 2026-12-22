mkdir -p ${MELO_LOG:-/tmp/melo_log}
cd /home/user/Deneme-2/hayvan-kanali; d=deneme-3d/$1
KLIP_DOGRUDAN=1 HAT_EN_AZ_GB=1.8 HF_HUB_DISABLE_XET=1 PATH=${MELO_VENV:-$HOME/melo_venv}/bin:$PATH python3 hat.py uret $d > ${MELO_LOG:-/tmp/melo_log}/$1_uret.log 2>&1 && python3 efekt_ekle.py $d --seviye -18 --sert > ${MELO_LOG:-/tmp/melo_log}/$1_efekt.log 2>&1 && KLIP_DOGRUDAN=1 HAT_EN_AZ_GB=1.8 HF_HUB_DISABLE_XET=1 PATH=${MELO_VENV:-$HOME/melo_venv}/bin:$PATH python3 hat.py kontrol $d > ${MELO_LOG:-/tmp/melo_log}/$1_kontrol.log 2>&1; echo "BITTI $1 $?"; tail -3 ${MELO_LOG:-/tmp/melo_log}/$1_kontrol.log
