#!/bin/bash
set -e

echo "Downloading Android SDK Platform-Tools..."
wget -q --show-progress https://dl.google.com/android/repository/platform-tools-latest-linux.zip

echo "Unzipping platform-tools..."
unzip -q platform-tools-latest-linux.zip

echo "Cleaning up..."
rm platform-tools-latest-linux.zip

echo "ADB is ready in the 'platform-tools' directory."
