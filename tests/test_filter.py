import os

from empack.file_patterns import FileFilter, UnixPattern, pkg_file_filter_from_yaml
from empack.filter_env import filter_pkg

from .conftest import FILE_FILTERS


def test_default_filter_keeps_setuptools():
    file_filter = FILE_FILTERS.get_filter_for_pkg("setuptools")
    site_packages = "lib/python3.14/site-packages"
    assert file_filter.match(f"{site_packages}/setuptools/__init__.py")
    assert file_filter.match(f"{site_packages}/_distutils_hack/__init__.py")
    assert file_filter.match(f"{site_packages}/distutils-precedence.pth")


def test_unix_pattern():
    fp = UnixPattern(pattern="*.py")
    assert fp.match("/home/fu/bar.py")
    assert not fp.match("/hometests/fu/bar.pyc")

    fp = UnixPattern(pattern="**/tests/*")
    assert fp.match("/home/tests/bar")
    assert not fp.match("/home/fu/bar")


def test_file_filter():
    fp = FileFilter(
        exclude_patterns=[dict(pattern="**/tests/*")],
    )
    assert fp.match(
        "/tmp/xeus-python-kernel/envs/xeus-python-kernel/lib/python3.10/"  # noqa: S108
        "site-packages/matplotlib/mpl-data/matplotlibrc"
    )
    assert fp.match("/home/fu/bar.py")
    assert fp.match("/home/fu/bar.so")
    assert not fp.match("/home/tests/fu/bar.py")
    assert not fp.match("/home/tests/fu/bar.so")
    assert fp.match("/hometests/fu/bar.py")
    assert fp.match("/hometests/fu/bar.so")


def test_filter_pkg_preserves_symlinks(tmp_path):
    env_prefix = tmp_path / "env"
    target_dir = tmp_path / "filtered"

    (env_prefix / "share" / "terminfo").mkdir(parents=True)
    (env_prefix / "share" / "terminfo" / "xterm").write_text("xterm")
    (env_prefix / "lib").mkdir(parents=True)
    (env_prefix / "lib" / "terminfo").symlink_to("../share/terminfo")
    (env_prefix / "lib" / "regular").write_text("regular")
    (env_prefix / "lib" / "link").symlink_to("regular")
    (env_prefix / "lib" / "broken").symlink_to("does-not-exist")

    pkg_meta = dict(
        name="ncurses",
        version="6.0",
        build="0",
        build_number=0,
        channel="conda-forge",
        depends=[],
        subdir="emscripten-wasm32",
        files=[
            "lib",
            "lib/terminfo",
            "lib/regular",
            "lib/link",
            "lib/broken",
            "share/terminfo/xterm",
        ],
    )

    included = filter_pkg(
        env_prefix=env_prefix,
        pkg_meta=pkg_meta,
        target_dir=target_dir,
        matchers=[FileFilter(exclude_patterns=[])],
    )

    # Symlinks to directories are preserved instead of being copied as files
    assert "lib/terminfo" in included
    assert (target_dir / "lib" / "terminfo").is_symlink()
    assert os.readlink(target_dir / "lib" / "terminfo") == "../share/terminfo"

    # Symlinks to files are preserved
    assert "lib/link" in included
    assert (target_dir / "lib" / "link").is_symlink()
    assert os.readlink(target_dir / "lib" / "link") == "regular"

    # Plain directories and dangling symlinks are skipped
    assert "lib" not in included
    assert "lib/broken" not in included
    assert not (target_dir / "lib" / "broken").exists()

    assert (target_dir / "lib" / "regular").read_text() == "regular"
    assert (target_dir / "share" / "terminfo" / "xterm").read_text() == "xterm"


def test_empty_file_filter():
    fp = FileFilter(exclude_patterns=[])
    assert fp.match("/home/fu/bar.py")
    assert fp.match("/home/fu/bar.so")
    assert fp.match("/home/tests/fu/bar.py")
    assert fp.match("/home/tests/fu/bar.so")
    assert fp.match("/hometests/fu/bar.py")
    assert fp.match("/hometests/fu/bar.so")


def test_dataset_filter():
    fp = FileFilter(
        exclude_patterns=[],
    )
    assert fp.match("/home/fu/sklearn/datasets/some/folder.txt")
    assert fp.match("/home/fu/sklearn/datasets/some/folder.py")
    assert fp.match("/home/fu/sxklearn/datasets/some/folder.txt")


def test_from_yaml():
    import os

    dn = os.path.dirname(os.path.realpath(__file__))
    config_path = os.path.join(dn, "empack_test_config.yaml")
    pkg_file_filter = pkg_file_filter_from_yaml(config_path)

    assert pkg_file_filter.get_filters_for_pkg(pkg_name="fubar")[0].match(path="/home/fu/bar.py")
    assert pkg_file_filter.get_filters_for_pkg(pkg_name="fubar")[0].match(path="/home/fu/bar.so")
    assert not pkg_file_filter.get_filters_for_pkg(pkg_name="fubar")[0].match(
        path="/home/tests/fu/bar.py"
    )
    assert not pkg_file_filter.get_filters_for_pkg(pkg_name="fubar")[0].match(
        path="/home/tests/fu/bar.so"
    )
    assert pkg_file_filter.get_filters_for_pkg(pkg_name="fubar")[0].match(
        path="/hometests/fu/bar.py"
    )
    assert pkg_file_filter.get_filters_for_pkg(pkg_name="fubar")[0].match(
        path="/hometests/fu/bar.so"
    )
    assert pkg_file_filter.get_filters_for_pkg(pkg_name="scikit-image")[0].match(
        path="/home/fu/bar.py"
    )
    assert pkg_file_filter.get_filters_for_pkg(pkg_name="scikit-image")[0].match(
        path="/home/fu/bar.so"
    )


def test_from_yaml_with_multiple():
    import os

    dn = os.path.dirname(os.path.realpath(__file__))
    config_path = os.path.join(dn, "empack_test_config.yaml")
    extra_config_path = os.path.join(dn, "empack_test_extra_config.yaml")
    pkg_file_filter = pkg_file_filter_from_yaml(config_path, extra_config_path)

    assert pkg_file_filter.get_filters_for_pkg(pkg_name="fubar")[0].match(path="/home/fu/bar.py")
    assert pkg_file_filter.get_filters_for_pkg(pkg_name="fubar")[0].match(path="/home/fu/bar.so")
    assert not pkg_file_filter.get_filters_for_pkg(pkg_name="fubar")[0].match(
        path="/home/tests/fu/bar.py"
    )
    assert not pkg_file_filter.get_filters_for_pkg(pkg_name="fubar")[0].match(
        path="/home/tests/fu/bar.so"
    )
    assert pkg_file_filter.get_filters_for_pkg(pkg_name="fubar")[0].match(
        path="/hometests/fu/bar.py"
    )
    assert pkg_file_filter.get_filters_for_pkg(pkg_name="fubar")[0].match(
        path="/hometests/fu/bar.so"
    )
    assert not pkg_file_filter.get_filters_for_pkg(pkg_name="scikit-image")[0].match(
        path="/home/fu/bar.py"
    )
    assert not pkg_file_filter.get_filters_for_pkg(pkg_name="scikit-image")[0].match(
        path="/home/fu/bar.so"
    )


if __name__ == "__main__":
    import sys

    import pytest

    retcode = pytest.main()
    sys.exit(retcode)
