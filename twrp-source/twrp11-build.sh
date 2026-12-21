#!/bin/bash
# Build TWRP 11 for T40 Pro ROW T1A1 inside the android9-builder container
L=/media/sdtown/Android/twrp11-build.log; cd /media/sdtown/Android/twrp-11 || exit 1
podman run --rm --userns=keep-id --network=host -v /media/sdtown/Android:/media/sdtown/Android -w $PWD android9-builder /bin/bash -c '
export OUT_DIR=out GOGC=100 LC_ALL=C ALLOW_MISSING_DEPENDENCIES=true
source build/envsetup.sh; lunch twrp_T40Pro_ROW-eng || exit 1
mka bootimage t40_keyprobe t40_keymaster_ready t40_install_keyring -j6' > $L 2>&1
rc=$?; echo "BUILD_EXIT=$rc" | tee -a $L; [ $rc = 0 ] || grep -nE "error:|FAILED|ninja:|missing" $L | tail -30; tail -5 $L; exit $rc
