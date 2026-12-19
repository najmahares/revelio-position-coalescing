from pathlib import Path
import subprocess

input_dir = Path("/input")
output_dir = Path("/output")

output_dir.mkdir(parents=True, exist_ok=True)

if len(list(input_dir.glob("*.parquet"))) != 32:
    raise SystemExit("Expected 32 Parquet files in /input")

subprocess.run(
    [
        "jupyter",
        "nbconvert",
        "--to",
        "notebook",
        "--execute",
        "position_coalescing.ipynb",
        "--output",
        "/tmp/position_coalescing.executed.ipynb",
        "--ExecutePreprocessor.timeout=-1",
    ],
    cwd="/app",
    check=True,
)
