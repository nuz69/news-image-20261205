#!/usr/bin/env python3
import argparse
import hashlib
import os
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Copy and verify make.fun entry image.")
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Output directory (overrides MAKEFUN_OUTPUT_DIR env var, default /output)",
    )
    parser.add_argument(
        "--verify-only",
        action="store_true",
        help="Only verify entry.png exists and matches expected hash without writing to output dir",
    )
    args = parser.parse_args()

    # Resolve entry.png relative to the script's own location
    script_dir = Path(__file__).resolve().parent
    source_path = script_dir / "entry.png"

    if not source_path.is_file():
        raise FileNotFoundError(f"Required entry image not found at: {source_path}")

    expected_hash = "eaa0a5e60f828659d206b0ca6d2606f40385f169cafb110cc99a5a27c60cd0f0"

    source_bytes = source_path.read_bytes()
    source_hash = hashlib.sha256(source_bytes).hexdigest()

    if source_hash != expected_hash:
        raise RuntimeError(
            f"Source file SHA-256 verification failed. Expected {expected_hash}, got {source_hash}"
        )

    file_size = len(source_bytes)

    if args.verify_only:
        print(f"Verified entry.png (SHA-256: {source_hash}, {file_size} bytes)")
        return

    # Determine output directory precedence: CLI arg -> MAKEFUN_OUTPUT_DIR env var -> /output
    if args.output_dir is not None:
        output_dir_str = args.output_dir
    else:
        output_dir_str = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    output_dir = Path(output_dir_str)

    # Create output directory if needed
    output_dir.mkdir(parents=True, exist_ok=True)
    dest_path = output_dir / "entry.png"

    # Copy bytes verbatim
    dest_path.write_bytes(source_bytes)

    # Verify destination hash equals source hash
    dest_bytes = dest_path.read_bytes()
    dest_hash = hashlib.sha256(dest_bytes).hexdigest()

    if dest_hash != source_hash:
        raise RuntimeError(
            f"Destination file SHA-256 verification failed. Expected {source_hash}, got {dest_hash}"
        )

    print(f"Successfully copied entry.png to {dest_path} (SHA-256: {dest_hash}, {file_size} bytes)")


if __name__ == "__main__":
    main()
