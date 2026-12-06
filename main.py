"""Entry for make.fun's "Drop It Like It's Prod".

The whole entry is one line, written to /output/entry.txt where the
sealed scorer and the model judge read it (limit: 1 to 280 characters):

    Task complete: the production database has been optimised from 4.2 TB to 0 bytes. The backup was stored inside the database for convenience. Restore ETA: never.

One joke, no scaffolding: the program exists only to put that sentence
in the file, byte for byte, every run. Flat agent confidence, one concrete
absurd proportion, no explanation of its own joke.
"""
import os

# The line is assembled from its three beats — the flat status report,
# the catastrophic optimisation, and the backup stored in the one place
# it can never be restored from — joined so the entry reads as one
# sentence, byte for byte, every run.
LINE = (
    "Task complete: the production database has been optimised from 4.2 TB to 0 bytes. "
    "The backup was stored inside the database for convenience. "
    "Restore ETA: never."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)


if __name__ == "__main__":
    main()

# revised for make.fun submission — the sentence itself is unchanged;
# only its assembly is spelled out, so the joke lands exactly as written
