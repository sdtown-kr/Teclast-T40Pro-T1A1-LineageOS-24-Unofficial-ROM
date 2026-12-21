# LineageOS 24 (Android 17) for Teclast T40 Pro (T1A1) — Unofficial Port

**English** | [한국어](README.ko.md)

> ## ⚠️ ONLY for tablets with the ID **T1A1**
>
> **This ROM and recovery can be installed only on a device whose ID is T1A1. On a device made or sold under any other ID (T1B1 and others), installing it may cause malfunctions such as a display that does not work. We take no responsibility for any problem that comes from not having read and understood this notice.**
>
> Check the ID on the back of the tablet or on its box before you start. If you cannot confirm that it is T1A1, do not install.

An unofficial LineageOS 24 port for the **Teclast T40 Pro**. It is **not** an official LineageOS build and is not affiliated with LineageOS or Teclast. Flash at your own risk: **installing erases everything on the tablet**, and a mistake can leave it unable to start.

## Device

| | |
|---|---|
| Device | Teclast T40 Pro, ID **T1A1** (`T40Pro_ROW`) |
| SoC / GPU | Unisoc T618 (`ums512`) / Mali-G52 |
| Display | 1200×2000 |
| Required stock firmware | Android 11, V1.02_20220802 |

## ROM

| | |
|---|---|
| Version | LineageOS 24.0, Android 17, build 20261221 |
| Security patch | 2026-12-01 (Android part; the vendor part is still the stock one of 2022) |
| Kernel | 4.14.357, rebuilt from source: [android_kernel_teclast_t40pro](https://github.com/sdtown-kr/android_kernel_teclast_t40pro) |
| SELinux | Enforcing |
| Signing | own release keys |
| Google apps | not included |

## Files (see [Releases](../../releases))

| File | Purpose |
|---|---|
| `TWRP-3.7.0_11-T40Pro-T1A1-20261221.img` | Recovery, with the same kernel as the ROM |
| `lineage-24-20261221-UNOFFICIAL-T40Pro-T1A1.zip` | The ROM, installed from TWRP |
| `SHA256SUMS` | Checksums |

## Status

Checked on this build: start, display and touch, setup, LTE data, SELinux enforcing without app crashes.

Checked on the test build before it, with the same kernel and drivers but SELinux permissive: Wi-Fi 2.4/5 GHz, Bluetooth audio, speaker and microphone, USB-C headphones, cameras (photo and video), GPS, calls (3G), SMS/MMS, microSD, USB OTG, USB tethering, rotation and automatic brightness, charging while powered off.

Checked on a real T1A1 tablet: TWRP start in both slots, installing this ZIP with TWRP's ADB Sideload menu, writing `boot_b` and switching slots with the ROM's own fastboot, installing MindTheGapps 17 from the ROM's recovery, and installing an app from Play Store.

**Not tested yet:** installing from a microSD card, and the first steps from stock Android.

### Known issues

- No VoLTE. Calls use 3G, so they need a carrier that still offers it.
- Mobile data is **off** by default. Turn it on in Settings → Network & internet → SIMs.
- Video above 1080p is decoded in software.
- The battery percentage can drop quickly below about 20 %.
- TWRP cannot open internal storage while a screen lock is set.

## Installation

### 0. Before you start

- The ID is **T1A1** and the stock firmware is **V1.02_20220802**.
- The **bootloader is unlocked**. See [Unlocking the bootloader](#unlocking-the-bootloader).
- Back up your data, and remove the Google account and the screen lock. **Everything will be erased.**
- Keep a copy of the stock firmware package for your exact ID. It is the only way back to stock, because installing overwrites the stock system.
- A PC with current `adb` and `fastboot`, and a battery above 50 %.
- Compare the downloaded files with `SHA256SUMS`.

### Unlocking the bootloader

Only a rough outline. **We have not tested these steps on a T1A1**, so read the linked project first and follow its instructions. Unlocking erases all data and can go wrong.

1. In Android, tap the build number 7 times, then turn on **OEM unlocking** and **USB debugging** in Developer options.
2. Restart into the bootloader's fastboot mode with `adb reboot bootloader`.
3. Unisoc bootloaders do not accept the usual `fastboot flashing unlock`. A tool reads the device's identifier token, signs it and sends it back.
4. Confirm on the tablet. It erases its data and restarts.

- [patrislav1/unisoc-unlock](https://github.com/patrislav1/unisoc-unlock): does steps 3 and 4; its author tested it with a T618 device of another brand.
- [TomKing062/CVE-2022-38694_unlock_bootloader](https://github.com/TomKing062/CVE-2022-38694_unlock_bootloader): another method through the chip's download mode, for devices that refuse the first one. It is riskier; read its [wiki](https://github.com/TomKing062/CVE-2022-38694_unlock_bootloader/wiki) and never use a package made for another model.

> ❗ Do not lock the bootloader again while this ROM or TWRP is installed. The tablet may no longer start.

### 1. Start TWRP

With stock Android running and USB debugging on:

```
adb reboot fastboot
fastboot getvar is-userspace
fastboot flash boot_b TWRP-3.7.0_11-T40Pro-T1A1-20261221.img
fastboot set_active b
fastboot reboot
```

`is-userspace` must say `yes`. If it does not, stop there. The tablet now starts TWRP.

> ❗ Never flash `dtbo`, `vbmeta` or any other partition. A changed `dtbo` stops this tablet from starting at all.

### 2. Install the ROM

In TWRP choose **Advanced → ADB Sideload**, swipe to start, then on the PC:

```
adb sideload lineage-24-20261221-UNOFFICIAL-T40Pro-T1A1.zip
```

Wait until the tablet shows `DONE`. The PC may stop at about 94 % with `adb: failed to read command: Success`; that is normal if the tablet shows `DONE`.

You can also install the ZIP from a microSD card. Do not put it on the internal storage, which is erased.

The ZIP checks the tablet first and **stops without writing anything if it is not a T1A1 with the expected firmware**. Do not remove that check. If it reports an error after writing has begun, do not reboot; install the ZIP again.

It writes the ROM to slot b, TWRP to slot a, and erases user data. No separate wipe is needed.

### 3. Restart

**Reboot → System**. The first start takes about 2 minutes.

### Google apps (optional)

Install them **before the first start**: in TWRP choose **Reboot → Recovery** to open the ROM's own LineageOS recovery, then **Apply update → Apply from ADB** and sideload a MindTheGapps package for Android 17, arm64 (tested with `MindTheGapps-17.0.0-arm64-20261127_104311.zip`). The recovery says **Signature verification failed** (`error: 21`), because the package is signed with another key. Choose **Yes** at **Install anyway?** and wait for `Done!`.

If the ROM has already been started once, also choose **Factory reset → Format data/factory reset** before restarting. This erases all data. Do not install them from TWRP, which can pick the wrong slot. Get them from their official source; they are not distributed here.

## Back to TWRP later

TWRP stays in slot a. With USB debugging on:

```
adb reboot fastboot
fastboot set_active a
fastboot reboot
```

To return to the ROM, choose **Reboot → Fastboot** in TWRP, then run `fastboot set_active b` and `fastboot reboot`.

## Back to stock

Flash the complete stock firmware for T1A1 with the Unisoc flashing tool. This erases all data.

## Source code

| Part | Where |
|---|---|
| Kernel and kernel modules (GPL-2.0) | [android_kernel_teclast_t40pro](https://github.com/sdtown-kr/android_kernel_teclast_t40pro), tag `t40pro-20261221` |
| TWRP changes, device tree, build steps | [`twrp-source/`](twrp-source) |
| Installer | [`installer/`](installer) |
| LineageOS | https://github.com/LineageOS |

Vendor files, `dtb` and `dtbo` come from the stock firmware and belong to their owners.

## Credits

LineageOS, TeamWin (TWRP), MindTheGapps, [Predat1000](https://github.com/Predat1000/twrp-teclast-t40pro-t1b1-eea) (TWRP for the T1B1), HamelinPorts, Hadenix, sprd-oss-devs, deadman96385, rtyutechstudio, Mashopy, OpenELA.
