import os
import re
import subprocess
import time
import tempfile
import sys

def run_deqp_test(case_line):
  """Runs a single dEQP test case and waits for completion."""

  with tempfile.NamedTemporaryFile(mode="w", delete=False) as tmp_file:
    tmp_file.write(case_line)
    tmp_file_path = tmp_file.name

  vk_default = '/sdcard/Android/data/com.drawelements.deqp/files/vk-default.txt'
  subprocess.run(f"adb push {tmp_file_path} {vk_default}", shell=True, check=True)
  
  # Ensure the logcat.out file exists so the waiter doesn't race
  subprocess.run("echo foo > logcat.out", shell=True, check=True)

  # Construct the dEQP command with the temporary file.
  deqp_cmd = f'adb shell am start -n com.drawelements.deqp/android.app.NativeActivity -e cmdLine \\"deqp --deqp-caselist-file={vk_default} --deqp-log-images=disable --deqp-log-shader-sources=disable --deqp-log-filename=/sdcard/Download/TestResults.qpa\\"'

  # Execute the dEQP command.
  subprocess.run(deqp_cmd, shell=True, check=True)

  # Start logcat and capture output to a file.
  subprocess.run('adb logcat -c', shell=True)

  with open("logcat.out", "w") as outfile:
    logcat_process = subprocess.Popen("adb logcat", shell=True, stdout=outfile)

  print("Waiting for completion: %s" % case_line)

  # Wait for the completion message in the logcat output.
  completion_string = "dEQP    : RenderActivity::onDestroy()"
  # The above message isn't present if deqp crashes
  force_finish_string = "Force finishing activity com.drawelements.deqp/android.app.NativeActivity"

  try:
    while True:
        result = subprocess.run('grep -q \"%s\" logcat.out' % completion_string, shell=True)
        if result.returncode == 0:
            break
        result = subprocess.run('grep -q \"%s\" logcat.out' % force_finish_string, shell=True)
        if result.returncode == 0:
            break        
        print('.', end='', flush=True)
        time.sleep(5)
  except KeyboardInterrupt:
    print("\nScript interrupted. Terminating logcat process...")
    logcat_process.terminate()
    sys.exit()

  logcat_process.terminate()
  print("Wait for logcat to terminate")
  logcat_process.wait()

  subprocess.run('grep DONE logcat.out', shell=True)

  match = re.search('vk-default/(.*)\.txt', case_line)
  if match:
    path = match.group(1)
    logcat_path = 'results/' + path + '-logcat.out'
    results_path = 'results/' + path + '-TestResults.qpa'

  subprocess.run('mkdir -p %s; cp logcat.out %s' % (os.path.dirname(logcat_path), logcat_path), shell=True)
  subprocess.run('adb pull /sdcard/Download/TestResults.qpa ' + results_path, shell=True)

if len(sys.argv) < 2:
    print("Usage: python script.py <filename>")
    sys.exit(1)

filename = sys.argv[1]

with open(filename, "r") as caselist_file:
  for line in caselist_file:
    line = line.strip()  # Remove leading/trailing whitespace
    if line:  # Skip empty lines
      run_deqp_test(line)
