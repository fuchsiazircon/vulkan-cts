# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

import os
import glob
import subprocess

out_file = open("resources.gni", "w")

out_file.write(
    """\
### NOTE: This file auto-generated from gen.py

cts_resources = [
  {
    source = rebase_path("../external/vulkancts/mustpass/master/vk-default.txt")
    dest = "data/vk-default.txt"
  },
  {
    source = rebase_path("../external/vulkancts/mustpass/master/vk-default.txt")
    dest = "data/external/vulkancts/mustpass/master/vk-default.txt"
  },
  {
    source = rebase_path("../external/vulkancts/mustpass/master/vk-fraction-mandatory-tests.txt")
    dest = "data/external/vulkancts/mustpass/master/vk-fraction-mandatory-tests.txt"
  },
  {
    source = rebase_path("fuchsia-ci-waivers.xml")
    dest = "data/fuchsia-ci-waivers.xml"
  },
""")

files = subprocess.check_output(
    ["find", "../external/vulkancts/data/vulkan", "-type", "f"])
file_lines = files.splitlines()

for file in sorted(file_lines):
    file_split = file.split("/")
    file_split = file_split[4:]
    out_file.write("  {\n")
    out_file.write('    source = rebase_path("%s")\n' % file)
    out_file.write('    dest = "data/%s"\n' % "/".join(file_split))
    out_file.write("  },\n")

out_file.write("]\n")
out_file.close()

upstream_split_dir = "upstream-split-cts"
dirs_to_delete = ["meta"]
for dir_delete in dirs_to_delete:
    assert (os.path.isdir(os.path.join(upstream_split_dir, dir_delete)))
    for f in glob.glob(os.path.join(upstream_split_dir, dir_delete) + "/*.cmx"):
        os.remove(f)

# According to the Vulkan CTS README, the fraction count can be at most 8 for
# conformance submissions.
FRACTION_COUNT = 8
for i in range(FRACTION_COUNT):
    with open("%s/meta/vulkan-cts-upstream-split-%d.cmx" %
              (upstream_split_dir, i), "w") as out_file:
        # Only pass arguments allowed by the conformance submission process.
        out_file.write(
            """{
    "facets": {
        "fuchsia.test": {
            "system-services": [
                "fuchsia.sysmem.Allocator",
                "fuchsia.vulkan.loader.Loader"
            ]
        }
    },
    "program": {
        "args": [
            "--deqp-caselist-file=/pkg/data/external/vulkancts/mustpass/master/vk-default.txt",
            "--deqp-log-images=disable",
            "--deqp-log-shader-sources=disable",
            "--deqp-log-filename=/data/TestResults.qpa",
            "--deqp-archive-dir=/pkg/data",
            "--deqp-log-flush=disable",
            "--deqp-fraction=%d,%d",
            "--deqp-fraction-mandatory-caselist-file=/pkg/data/external/vulkancts/mustpass/master/vk-fraction-mandatory-tests.txt",
            "--deqp-shadercache-filename=/tmp/shadercache.bin"
        ],
        "binary": "test/vulkan-cts"
    },
    "sandbox": {
        "dev": [
            "class/framebuffer"
        ],
        "features": [
            "isolated-cache-storage",
            "isolated-persistent-storage",
            "isolated-temp"
        ],
        "services": [
            "fuchsia.logger.LogSink",
            "fuchsia.sysmem.Allocator",
            "fuchsia.tracing.provider.Registry",
            "fuchsia.vulkan.loader.Loader"
        ]
    }
}
""" % (i, FRACTION_COUNT))
