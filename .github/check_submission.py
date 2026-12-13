"""Check the PR's changes without checking out or extracting participant files."""

import io
import os
import stat
import subprocess
import sys
import zipfile

TRACKS = ("arcade-track", "robocar-track")


def git(*args):
    return subprocess.check_output(["git", "--literal-pathspecs", *args])


def check_path(path, author):
    parts = path.split("/")
    if len(parts) != 3 or parts[1] not in TRACKS:
        raise ValueError(
            f"Put your ZIP directly in the announced event directory under "
            f"{' or '.join(TRACKS)}. See the submission paths in the README."
        )
    event, track, filename = parts
    if filename != author.lower() + ".zip":
        raise ValueError(f"Name the ZIP {author.lower()}.zip to match the PR author's GitHub username.")
    return f"{event}/{track}/.open"


def check_archive(data):
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            manifests = [m for m in archive.infolist() if m.orig_filename == "app.yaml"]
            if len(manifests) != 1:
                raise ValueError("Include exactly one app.yaml at the ZIP root, with no enclosing folder.")
            manifest = manifests[0]
            kind = stat.S_IFMT(manifest.external_attr >> 16)
            if kind not in (0, stat.S_IFREG) or manifest.flag_bits & 1 or not manifest.file_size:
                raise ValueError("Include a nonempty, unencrypted app.yaml file at the ZIP root.")
            # Check the local header without unpacking or running the submitted app.
            with archive.open(manifest):
                pass
    except (zipfile.BadZipFile, NotImplementedError, EOFError, UnicodeError) as exc:
        raise ValueError("Re-export your app as a readable ZIP from Arduino App Lab.") from exc


def main():
    merge = os.environ["GITHUB_SHA"]
    base = merge + "^1"
    # NUL delimiters keep filenames intact. A rename counts as a deletion and an addition.
    changes = git("diff", "--raw", "--no-abbrev", "--no-renames", "-z", base, merge).split(b"\0")
    if len(changes) != 3:
        raise ValueError("Add or replace only your ZIP. Revert all other changes in Files changed.")
    header, path, _ = changes
    _, mode, _, blob, status = header.split()
    if status not in (b"A", b"M") or mode not in (b"100644", b"100755"):
        raise ValueError("Add or replace a regular ZIP file. Do not delete, move or link a file.")

    marker = check_path(os.fsdecode(path), os.environ["PR_AUTHOR"])
    if not git("ls-tree", base, "--", marker).startswith(b"100644 blob "):
        raise ValueError("This track is not open at that path. Check the event directory or ask an organizer.")
    check_archive(git("cat-file", "blob", blob.decode("ascii")))
    print("Submission format passed. Organizers still review eligibility, metadata and the demo.")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"::error::{error}")
        sys.exit(1)
