# TWRP 3.7.0_11 for the T40 Pro (T1A1): sources

Base: TeamWin `android_bootable_recovery` 8bd48201c3ed825a0acecc0e6dcf125449ab1ec2 on AOSP `android-11.0.0_r29`; every project and revision is in `manifest.xml`. Derived from [Predat1000/twrp-teclast-t40pro-t1b1-eea](https://github.com/Predat1000/twrp-teclast-t40pro-t1b1-eea).

1. Sync `manifest.xml`, apply `patches/` (`bootable_recovery`, `frameworks_base`, `system_libvintf`) in the folders of the same name.
2. Copy `device/teclast/T40Pro_ROW` into the tree. Put a kernel at `prebuilt/kernel`; it is only used for the intermediate image.
3. Build: `twrp11-build.sh` (`lunch twrp_T40Pro_ROW-eng`, `mka bootimage ...`).
4. `assemble/assemble_row.py` makes the image from the built files, the stock `boot.img` and the helper `assemble/reproduce/t40wm_init_v43.c`.
5. `assemble/swap_kernel.py` puts in the kernel built from [android_kernel_teclast_t40pro](https://github.com/sdtown-kr/android_kernel_teclast_t40pro) (tag `t40pro-20261221`) and signs the image.

The scripts contain the paths of the build PC and expect your own signing key; adapt both.
