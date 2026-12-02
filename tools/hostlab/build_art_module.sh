#!/usr/bin/env bash
set -euo pipefail
# The candidate's Gradle scripts never run in the runner shell. The container
# sees read-only public source/toolchains and an initially empty output directory.
mkdir -m 700 "$ART_WORK/module-output"
docker build --quiet -t hostlab-art-module:ci - <<'IMAGE'
FROM ubuntu:24.04
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    bash build-essential ca-certificates curl file git python3 unzip zip && rm -rf /var/lib/apt/lists/*
IMAGE
docker run --rm --user "$(id -u):$(id -g)" --cap-drop ALL --security-opt no-new-privileges \
  -v "$GITHUB_WORKSPACE/module:/input:ro" \
  -v "$(realpath "$ANDROID_HOME"):/opt/android:ro" \
  -v "$(realpath "$JAVA_HOME"):/opt/jdk:ro" \
  -v "$(rustup show home):/opt/rustup:ro" \
  -v "$(dirname "$(command -v rustup)"):/opt/cargo-bin:ro" \
  -v "$ART_WORK/module-output:/output" \
  -e ANDROID_HOME=/opt/android -e JAVA_HOME=/opt/jdk -e RUSTUP_HOME=/opt/rustup \
  -e RUSTUP_TOOLCHAIN=1.99.0 -e CARGO_HOME=/tmp/cargo -e GRADLE_USER_HOME=/tmp/gradle -e HOME=/tmp/home \
  hostlab-art-module:ci bash -euo pipefail -c '
    export PATH="/opt/jdk/bin:/opt/cargo-bin:$PATH"
    mkdir /tmp/home /tmp/work && cp -R /input/. /tmp/work/
    cd /tmp/work/Bilibili_Innocent_Lab
    bash gradlew :app:assembleDebug :app:assembleDebugAndroidTest --console=plain --no-daemon \
      --max-workers=2 -Dorg.gradle.jvmargs="-Xmx6144m -Dfile.encoding=UTF-8"
    cp app/build/outputs/apk/debug/app-debug.apk /output/module.apk
    cp app/build/outputs/apk/androidTest/debug/app-debug-androidTest.apk /output/tests.apk
    chmod 644 /output/*.apk
  ' >"$ART_WORK/build.log" 2>&1
for apk in module tests; do
  test -f "$ART_WORK/module-output/$apk.apk" && test ! -L "$ART_WORK/module-output/$apk.apk"
done
