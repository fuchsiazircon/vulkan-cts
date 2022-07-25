# Testing the CTS on Fuchsia

## Running tests on Fuchsia Emulator

Detailed instructions for downloading and starting the fuchsia emulator are at [fuchsia.dev](https://fuchsia.dev/fuchsia-src/get-started/sdk).

Some differences:

1. You must install bazel manually.
2. ffx will be under `bazel-fuchsia/external/fuchsia_sdk/tools/x64/ffx` instead of `tools/ffx`.

Once you've downloaded and started the fuchsia emulator, use this command to run all the tests:

`bazel run --config=fuchsia_x64 //:vulkan-cts-split`

To run a single test, use the command (notice the two `--`s):

`bazel run --config=fuchsia_x64 //:vulkan-cts.component -- -- --deqp-archive-dir=/pkg/data --deqp-log-filename=/artifacts/TestResults.qpa --deqp-case=dEQP-VK.api.info.image_format_properties.3d.linear.r64g64_uint`

## Running tests with an existing Fuchsia tree build

Install the tests into the fuchsia build using:

`bazel build --config=fuchsia_x64 --package_repo=$FUCHSIA_OUT_DIR/amber-files //:vulkan-cts-split_fuchsia_package

Run using:

`ffx test run fuchsia-pkg://fuchsia.com/vulkan-cts-split#meta/vulkan-cts-split-${SPLIT_INDEX}.cm`
