# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

import os
import subprocess

out_file = open("BUILD.gn", "w")

out_file.write('### NOTE: This file auto-generated from gen.py\n')
out_file.write('\n')
out_file.write('import("//build/package.gni")\n')
out_file.write('\n')
out_file.write('action("build") {\n')
out_file.write('  script = "build.sh"\n')
out_file.write('  args = [ rebase_path(root_out_dir) ]\n')
out_file.write('  deps = [ "//third_party/vulkan_loader_and_validation_layers:vulkan", "//garnet/public/sdk:zircon_sysroot"]\n')
out_file.write('  depfile = "$root_out_dir/build-vulkancts/vulkan-cts.d"\n')
out_file.write('  outputs = [ "$root_out_dir/build-vulkancts/external/vulkancts/modules/vulkan/deqp-vk" ]\n')
out_file.write('}\n')
out_file.write('\n')
out_file.write('copy("copy") {\n')
out_file.write('  sources = [ "$root_out_dir/build-vulkancts/external/vulkancts/modules/vulkan/deqp-vk" ]\n')
out_file.write('  outputs = [ "$root_build_dir/deqp-vk" ]\n')
out_file.write('  deps = [ ":build" ]\n')
out_file.write('}\n')
out_file.write('\n')
out_file.write('package("vulkan-cts") {\n')
out_file.write('  deps = [ ":copy" ]\n')
out_file.write('  binary = "deqp-vk"\n')
out_file.write('  meta = [ {\n')
out_file.write('    path = rebase_path("meta/sandbox")\n')
out_file.write('    dest = "sandbox"\n')
out_file.write('  } ]\n')
out_file.write('  resources = [\n')
out_file.write('  {\n')
out_file.write('    path=rebase_path("../external/vulkancts/mustpass/1.0.2/vk-default.txt")\n')
out_file.write('    dest="vk-default.txt"\n')
out_file.write('  },\n')

files = subprocess.check_output(["find", "../external/vulkancts/data/vulkan", "-type", "f"])
file_lines = files.splitlines()

for file in file_lines:
	file_split = file.split('/')
	file_split = file_split[4:]
	out_file.write('  {\n')
	out_file.write('    path=rebase_path("%s")\n' % file)
	out_file.write('    dest="%s"\n' % '/'.join(file_split))
	out_file.write('  },\n')

out_file.write('  ]\n')
out_file.write('}\n')
out_file.close()
