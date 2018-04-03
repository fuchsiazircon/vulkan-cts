#!/bin/bash

# Copyright 2016 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

set -e
build=${1:-debug-x64}

fuchsia_root=`pwd`/../..
tools_path=$fuchsia_root/buildtools
build_dir=$fuchsia_root/out/$build/build-vulkancts

cc=`find $tools_path -type l -name "clang"`
cxx=`find $tools_path -type l -name "clang++"`
objcopy=`find $tools_path -name "llvm-objcopy"`
ar=`find $tools_path -name "llvm-ar"`
ranlib=`find $tools_path -name "llvm-ranlib"`
sysroot=$fuchsia_root/out/$build/sdks/zircon_sysroot/sysroot

if [ ! -d "$sysroot" ]; then
	echo "Can't find sysroot: $sysroot"
	exit 1
fi

if [[ $build == *"arm64" ]]; then
	extra_args="-DFUCHSIA_SYSTEM_PROCESSOR=aarch64 -DDE_CPU=DE_CPU_ARM_64 -DDE_PTR_SIZE=8"
else
	extra_args="-DFUCHSIA_SYSTEM_PROCESSOR=x86_64"
fi

pushd $fuchsia_root/third_party/vulkan-cts
python external/fetch_sources.py
popd

# builds the test executable for the host in order to write out test cases
#pushd $fuchsia_root/third_party/vulkan-cts
#mkdir -p cases
#python scripts/build_caselists.py cases
#popd

mkdir -p $build_dir
pushd $build_dir
echo line 44 cmake $fuchsia_root/third_party/vulkan-cts -GNinja  -DCMAKE_BUILD_TYPE=Debug -DCMAKE_MAKE_PROGRAM=$tools_path/ninja -DFUCHSIA_SYSROOT=$sysroot -DCMAKE_TOOLCHAIN_FILE=$fuchsia_root/build/Fuchsia.cmake -DDE_OS=DE_OS_FUCHSIA -DDEQP_TARGET=fuchsia $extra_args
cmake $fuchsia_root/third_party/vulkan-cts -GNinja  -DCMAKE_BUILD_TYPE=Debug -DCMAKE_MAKE_PROGRAM=$tools_path/ninja -DFUCHSIA_SYSROOT=$sysroot -DCMAKE_TOOLCHAIN_FILE=$fuchsia_root/build/Fuchsia.cmake -DDE_OS=DE_OS_FUCHSIA -DDEQP_TARGET=fuchsia $extra_args
echo line 45
$tools_path/ninja
$objcopy --strip-sections $build_dir/external/vulkancts/modules/vulkan/deqp-vk $build_dir/external/vulkancts/modules/vulkan/deqp-vk-stripped
popd
