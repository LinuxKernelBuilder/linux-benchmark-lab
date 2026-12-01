"""Measure a trusted local command without invoking a shell."""
import argparse
import json
import os
import platform
import statistics
import subprocess
import time

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=int, default=5, choices=range(2, 101))
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        parser.error("supply a command after --")
    def run():
        start = time.perf_counter_ns()
        subprocess.run(command, check=True, stdout=subprocess.DEVNULL)
        return time.perf_counter_ns() - start
    run()
    times = [run() for _ in range(args.samples)]
    print(json.dumps(dict(command=command, machine=platform.machine(), kernel=platform.release(),
                          cpus=len(os.sched_getaffinity(0)), samples_ns=times,
                          median_ns=statistics.median(times)), indent=2))

if __name__ == "__main__":
    main()
