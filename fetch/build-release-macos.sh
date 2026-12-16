#!/bin/bash
set -e

case "$(uname -m)" in
    arm64) runtime=osx-arm64 ;;
    x86_64) runtime=osx-x64 ;;
    *) echo "Unsupported Mac architecture: $(uname -m)" >&2; exit 1 ;;
esac

echo "Building standalone executable for $runtime..."
dotnet publish -c Release -r "$runtime"

echo Copying to project root...
cp "./bin/Release/net11.0/$runtime/publish/fetch-aoc-data" ..
