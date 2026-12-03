#!/usr/bin/env python3
"""Copy the bundled newspaper image to the program/v1 output location."""

from pathlib import Path
from shutil import copyfile


def main():
    source = Path(__file__).resolve().with_name("entry.png")
    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    copyfile(source, destination)


if __name__ == "__main__":
    main()
