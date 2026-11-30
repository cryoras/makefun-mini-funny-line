"""Write the One Funny Line artifact, identically on every run."""

import os


ENTRY = "My neighbor's doorbell films me taking out the trash, so now I whisper 'Previously on...' before opening the bin."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as artifact:
        artifact.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
