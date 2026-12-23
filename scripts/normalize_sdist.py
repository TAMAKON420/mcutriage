"""Remove build-account ownership from a local source distribution before release."""

import argparse
import copy
import gzip
import os
import tarfile
import tempfile
from pathlib import Path


def normalize_sdist(path: Path) -> None:
    """Preserve members/data; replace the archive only after a complete successful write."""
    temporary = None
    try:
        with tarfile.open(path, "r:gz") as source:
            with tempfile.NamedTemporaryFile(
                dir=path.parent, prefix=".sdist-", suffix=".tmp", delete=False
            ) as stream:
                temporary = Path(stream.name)
                # Empty gzip filename avoids recording the staging filename.
                with gzip.GzipFile(filename="", mode="wb", fileobj=stream, mtime=0) as zipped:
                    with tarfile.open(
                        fileobj=zipped, mode="w", format=tarfile.PAX_FORMAT
                    ) as target:
                        for member in source:
                            clean = copy.copy(member)
                            clean.uid = clean.gid = 0
                            clean.uname = clean.gname = ""
                            clean.pax_headers = {
                                key: value
                                for key, value in member.pax_headers.items()
                                if key not in {"uid", "gid", "uname", "gname"}
                            }
                            if member.isfile():
                                with source.extractfile(member) as contents:
                                    target.addfile(clean, contents)
                            else:
                                target.addfile(clean)
                stream.flush()
                os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="A locally built .tar.gz source distribution")
    arguments = parser.parse_args()
    normalize_sdist(arguments.archive)
    print("Source archive ownership normalized; no files were uploaded.")


if __name__ == "__main__":
    main()
