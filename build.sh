#!/usr/bin/env bash
# Synthetic stand-in for the Gradle build of the real app: a minimal APK made with aapt2 (deterministic). Test hooks: PKG, DEBUGGABLE, hostile.sh.
set -euo pipefail
cd "$(dirname "$0")"
VC=$(tr -d '[:space:]' < version.txt)
BT=$(ls -d "$ANDROID_HOME"/build-tools/* | sort -V | tail -1)
PLAT=$(ls -d "$ANDROID_HOME"/platforms/android-* | sort -V | tail -1)
rm -rf out; mkdir -p out
[ -f hostile.sh ] && bash hostile.sh || true
DBG=""; [ -n "${DEBUGGABLE:-}" ] && DBG='android:debuggable="true"'
sed -e "s/@PKG@/${PKG:-cz.example.signertest}/" -e "s/@DEBUGGABLE@/$DBG/" AndroidManifest.xml > out/AndroidManifest.xml
"$BT/aapt2" link -o out/raw.apk --manifest out/AndroidManifest.xml -I "$PLAT/android.jar" --version-code "$VC" --version-name "0.7.$VC-test"
"$BT/zipalign" -f -p 4 out/raw.apk out/app-unsigned.apk
