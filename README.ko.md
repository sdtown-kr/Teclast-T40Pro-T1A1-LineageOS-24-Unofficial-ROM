# Teclast T40 Pro (T1A1)용 LineageOS 24 (Android 17) — 비공식 포팅

[English](README.md) | **한국어**

> ## ⚠️ ID가 **T1A1**인 기기 전용
>
> **이 롬과 리커버리는 ID가 T1A1인 기기에서만 설치 가능하며, 다른 ID(T1B1 등)로 생산, 판매된 기기에 설치 시 화면 작동 불능 등 오작동이 발생될 수 있습니다. 해당 내용을 숙지하지 않아 발생되는 문제는 책임지지 않습니다.**
>
> 시작하기 전에 태블릿 뒷면이나 상자에서 ID를 확인하세요. T1A1인지 확인할 수 없다면 설치하지 마세요.

**Teclast T40 Pro**용 비공식 LineageOS 24 포팅입니다. LineageOS 공식 빌드가 **아니며**, LineageOS나 Teclast와 관련이 없습니다. 설치에 따른 책임은 사용자 본인에게 있습니다. **설치하면 태블릿의 데이터가 모두 지워지고**, 잘못하면 기기가 켜지지 않을 수 있습니다.

## 기기

| | |
|---|---|
| 기기 | Teclast T40 Pro, ID **T1A1** (`T40Pro_ROW`) |
| 칩셋 / GPU | Unisoc T618 (`ums512`) / Mali-G52 |
| 화면 | 1200×2000 |
| 필요한 순정 펌웨어 | Android 11, V1.02_20220802 |

## 롬 정보

| | |
|---|---|
| 버전 | LineageOS 24.0, Android 17, 빌드 20261221 |
| 보안 패치 | 2026-12-01 (안드로이드 부분. 제조사 부분은 2022년 순정 그대로) |
| 커널 | 4.14.357, 소스에서 다시 빌드: [android_kernel_teclast_t40pro](https://github.com/sdtown-kr/android_kernel_teclast_t40pro) |
| SELinux | Enforcing (보안 차단 켜짐) |
| 서명 | 자체 릴리스 키 |
| 구글 앱 | 포함하지 않음 |

## 파일 ([Releases](../../releases)에서 다운로드)

| 파일 | 용도 |
|---|---|
| `TWRP-3.7.0_11-T40Pro-T1A1-20261221.img` | 리커버리. 롬과 같은 커널 사용 |
| `lineage-24-20261221-UNOFFICIAL-T40Pro-T1A1.zip` | 롬. TWRP에서 설치 |
| `SHA256SUMS` | 파일 확인용 값 |

## 작동 상태

이 빌드에서 확인: 부팅, 화면과 터치, 초기 설정, LTE 데이터, SELinux Enforcing 상태에서 앱 충돌 없음.

직전 시험 빌드에서 확인(커널과 드라이버는 같고 SELinux만 Permissive): Wi-Fi 2.4/5GHz, 블루투스 오디오, 스피커와 마이크, USB-C 이어폰, 카메라(사진, 동영상), GPS, 통화(3G), SMS/MMS, microSD, USB OTG, USB 테더링, 자동 회전과 자동 밝기, 전원 끈 상태의 충전.

T1A1 실기기에서 확인: 두 슬롯에서 TWRP 부팅, TWRP의 ADB Sideload 메뉴로 이 ZIP 설치, 롬의 fastboot로 `boot_b` 쓰기와 슬롯 전환, 롬의 리커버리에서 MindTheGapps 17 설치, Play 스토어에서 앱 설치.

**아직 확인하지 않은 것:** microSD 카드로 설치, 순정 안드로이드에서 시작하는 첫 단계.

### 알려진 문제

- VoLTE를 지원하지 않습니다. 통화는 3G로 하므로, 3G를 제공하는 통신사에서만 됩니다.
- 모바일 데이터가 기본으로 **꺼져** 있습니다. 설정 → 네트워크 및 인터넷 → SIM에서 켜세요.
- 1080p보다 높은 해상도의 동영상은 소프트웨어로 재생합니다.
- 배터리 잔량이 약 20% 아래에서 빠르게 떨어질 수 있습니다.
- 화면 잠금이 설정되어 있으면 TWRP에서 내부 저장소를 열 수 없습니다.

## 설치 방법

### 0. 준비

- ID가 **T1A1**이고 순정 펌웨어가 **V1.02_20220802**여야 합니다.
- **부트로더가 언락**되어 있어야 합니다. 아래 [부트로더 언락](#부트로더-언락)을 참고하세요.
- 데이터를 백업하고, 구글 계정과 화면 잠금을 해제하세요. **모든 데이터가 지워집니다.**
- 본인 기기의 ID에 맞는 순정 펌웨어를 미리 받아 두세요. 설치하면 순정 시스템이 덮어써지므로, 순정으로 돌아가는 유일한 방법입니다.
- 최신 `adb`와 `fastboot`가 설치된 PC, 배터리 50% 이상.
- 받은 파일이 `SHA256SUMS`의 값과 같은지 확인하세요.

### 부트로더 언락

대략적인 순서만 적었습니다. **T1A1에서 이 순서를 직접 시험해 보지는 않았으니**, 아래 링크의 설명을 먼저 읽고 그대로 따르세요. 언락하면 모든 데이터가 지워지고, 잘못될 위험도 있습니다.

1. 안드로이드에서 빌드 번호를 7번 누르고, 개발자 옵션에서 **OEM 잠금 해제**와 **USB 디버깅**을 켭니다.
2. `adb reboot bootloader`로 부트로더의 fastboot 모드로 재부팅합니다.
3. Unisoc 기기는 보통 쓰는 `fastboot flashing unlock`으로 풀리지 않습니다. 도구가 기기의 식별 토큰을 읽어 서명한 뒤 다시 보내는 방식입니다.
4. 태블릿에서 확인을 누르면 데이터가 지워지고 재부팅됩니다.

- [patrislav1/unisoc-unlock](https://github.com/patrislav1/unisoc-unlock): 3, 4번을 해 주는 도구입니다. 제작자가 다른 회사의 T618 기기에서 시험했습니다.
- [TomKing062/CVE-2022-38694_unlock_bootloader](https://github.com/TomKing062/CVE-2022-38694_unlock_bootloader): 위 방법이 안 되는 기기를 위한, 칩의 다운로드 모드를 쓰는 방법입니다. 더 위험하니 [위키](https://github.com/TomKing062/CVE-2022-38694_unlock_bootloader/wiki)를 꼭 읽고, 다른 기종용 파일은 절대 쓰지 마세요.

> ❗ 이 롬이나 TWRP가 설치된 상태에서 부트로더를 다시 잠그지 마세요. 태블릿이 켜지지 않을 수 있습니다.

### 1. TWRP 실행

순정 안드로이드가 켜진 상태에서 USB 디버깅을 켜고 PC에서 실행합니다.

```
adb reboot fastboot
fastboot getvar is-userspace
fastboot flash boot_b TWRP-3.7.0_11-T40Pro-T1A1-20261221.img
fastboot set_active b
fastboot reboot
```

`is-userspace`가 `yes`로 나와야 합니다. 아니면 거기서 멈추세요. 끝나면 TWRP가 켜집니다.

> ❗ `dtbo`, `vbmeta` 등 다른 파티션은 절대 플래싱하지 마세요. `dtbo`가 바뀌면 이 태블릿은 아예 켜지지 않습니다.

### 2. 롬 설치

TWRP에서 **Advanced → ADB Sideload**를 열고 밀어서 시작한 뒤, PC에서 실행합니다.

```
adb sideload lineage-24-20261221-UNOFFICIAL-T40Pro-T1A1.zip
```

태블릿 화면에 `DONE`이 나올 때까지 기다리세요. PC에는 약 94%에서 `adb: failed to read command: Success`가 나올 수 있는데, 태블릿에 `DONE`이 나왔다면 정상입니다.

microSD 카드에 넣어 설치해도 됩니다. 내부 저장소는 지워지므로 거기에 두지 마세요.

ZIP은 먼저 기기를 검사하고, **예상한 펌웨어의 T1A1이 아니면 아무것도 쓰지 않고 멈춥니다.** 이 검사를 제거하지 마세요. 쓰기가 시작된 뒤 오류가 나면 재부팅하지 말고 ZIP을 다시 설치하세요.

롬은 b 슬롯, TWRP는 a 슬롯에 설치되고 사용자 데이터는 지워집니다. 따로 초기화할 필요는 없습니다.

### 3. 재부팅

**Reboot → System**을 누릅니다. 첫 부팅은 약 2분 걸립니다.

### 구글 앱 (선택)

**첫 부팅 전에** 설치하세요. TWRP에서 **Reboot → Recovery**로 롬에 들어 있는 LineageOS 리커버리를 열고, **Apply update → Apply from ADB**에서 Android 17 arm64용 MindTheGapps를 sideload합니다(`MindTheGapps-17.0.0-arm64-20261127_104311.zip`로 확인). 다른 키로 서명된 파일이라 **Signature verification failed**(`error: 21`)가 나옵니다. **Install anyway?**에서 **Yes**를 누르고 `Done!`이 나올 때까지 기다리세요.

롬을 이미 한 번 부팅했다면 재부팅하기 전에 **Factory reset → Format data/factory reset**도 하세요. 모든 데이터가 지워집니다.

TWRP에서 설치하면 다른 슬롯에 설치될 수 있으니 피하세요. 구글 앱은 여기서 배포하지 않으므로 공식 배포처에서 받으세요.

## 나중에 TWRP로 들어가기

TWRP는 a 슬롯에 남아 있습니다. USB 디버깅을 켠 상태에서 실행합니다.

```
adb reboot fastboot
fastboot set_active a
fastboot reboot
```

롬으로 돌아가려면 TWRP에서 **Reboot → Fastboot**를 누른 뒤 `fastboot set_active b`, `fastboot reboot`를 실행합니다.

## 순정으로 돌아가기

Unisoc 플래싱 도구로 T1A1용 순정 펌웨어 전체를 설치합니다. 모든 데이터가 지워집니다.

## 소스 코드

| 항목 | 위치 |
|---|---|
| 커널과 커널 모듈 (GPL-2.0) | [android_kernel_teclast_t40pro](https://github.com/sdtown-kr/android_kernel_teclast_t40pro), 태그 `t40pro-20261221` |
| TWRP 수정 내용, 기기 트리, 빌드 방법 | [`twrp-source/`](twrp-source) |
| 설치 스크립트 | [`installer/`](installer) |
| LineageOS | https://github.com/LineageOS |

제조사 파일과 `dtb`, `dtbo`는 순정 펌웨어에서 가져온 것이며 권리는 각 소유자에게 있습니다.

## 감사한 분들

LineageOS, TeamWin(TWRP), MindTheGapps, [Predat1000](https://github.com/Predat1000/twrp-teclast-t40pro-t1b1-eea)(T1B1용 TWRP), HamelinPorts, Hadenix, sprd-oss-devs, deadman96385, rtyutechstudio, Mashopy, OpenELA.
