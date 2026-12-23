import io
import tarfile

import pytest

from scripts.normalize_sdist import normalize_sdist


def test_sdist_ownership_is_removed_without_changing_members_or_data(tmp_path):
    path = tmp_path / "example.tar.gz"
    with tarfile.open(path, "w:gz") as archive:
        info = tarfile.TarInfo("example/file.txt")
        info.uid, info.gid = 501, 20
        info.uname, info.gname = "ExampleOwner", "ExampleGroup"
        info.pax_headers = {"uname": "ExampleOwner", "gname": "ExampleGroup", "mtime": "123.0"}
        info.size = 4
        archive.addfile(info, io.BytesIO(b"data"))
    normalize_sdist(path)
    with tarfile.open(path, "r:gz") as archive:
        info = archive.getmember("example/file.txt")
        assert (info.uid, info.gid, info.uname, info.gname) == (0, 0, "", "")
        assert not {"uid", "gid", "uname", "gname"} & info.pax_headers.keys()
        assert archive.extractfile(info).read() == b"data"
    assert not path.read_bytes()[3] & 8  # gzip FNAME field must be absent.


def test_invalid_archive_is_preserved_and_no_staging_file_remains(tmp_path):
    path = tmp_path / "invalid.tar.gz"
    path.write_bytes(b"not a tar archive")
    with pytest.raises(tarfile.TarError):
        normalize_sdist(path)
    assert path.read_bytes() == b"not a tar archive"
    assert sorted(p.name for p in tmp_path.iterdir()) == ["invalid.tar.gz"]
