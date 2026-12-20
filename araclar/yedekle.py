"""Yalnızca yerel Markdown kayıtlarını yeni bir ZIP dosyasına yedekler."""
from datetime import datetime
from pathlib import Path
import stat
from zipfile import BadZipFile, ZipFile, ZIP_DEFLATED
import sys

ROOT = Path(__file__).resolve().parents[1]
FOLDERS = ("hafiza", "inbox", "notlar", "projeler")


def check_path(path):
    attr = getattr(path.lstat(), "st_file_attributes", 0)
    if path.is_symlink() or attr & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400):
        raise ValueError("Bağlantı veya yönlendirilmiş klasör bulundu. Kaynakları kontrol et.")
    if not path.resolve(strict=True).is_relative_to(ROOT):
        raise ValueError("Klasör dışına çıkan yol bulundu.")


def collect(folder):
    check_path(folder)
    if not folder.is_dir():
        raise ValueError("Bir kayıt klasörü bekleniyordu.")
    for item in sorted(folder.iterdir()):
        if item.name.startswith("."):
            continue
        check_path(item)
        if item.is_dir():
            yield from collect(item)
        elif item.is_file() and item.suffix.lower() == ".md":
            yield item


def main():
    index = ROOT / "INDEX.md"
    check_path(index)
    if not index.is_file():
        raise ValueError("INDEX.md dosyası bulunamadı.")
    files = [index]
    for name in FOLDERS:
        folder = ROOT / name
        if name == "inbox" and not folder.exists() and not folder.is_symlink():
            continue  # İlk sürümde gelen kutusu yoktu.
        files.extend(collect(folder))
    output = ROOT / "yedekler"
    output.mkdir(mode=0o700, exist_ok=True)
    check_path(output)
    stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S_%f")
    dest = output / ("ikinci-beyin_" + stamp + ".zip")
    with ZipFile(dest, "x", compression=ZIP_DEFLATED, strict_timestamps=False) as archive:
        for path in files:
            check_path(path)
            archive.write(path, path.relative_to(ROOT).as_posix())
    with ZipFile(dest) as archive:
        if len(archive.namelist()) != len(files) or archive.testzip() is not None:
            raise ValueError("ZIP doğrulaması başarısız.")
        for path in files:
            check_path(path)
            if archive.read(path.relative_to(ROOT).as_posix()) != path.read_bytes():
                raise ValueError("Kaynak değişti. Düzenlemeyi bitirip tekrar dene.")
    print(f"Doğrulandı · {len(files)} dosya · {dest.relative_to(ROOT)}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        main()
    except (OSError, ValueError, RuntimeError, BadZipFile, KeyError) as error:
        sys.exit(f"Yedek doğrulanamadı. Bu denemedeki arşivi kullanma. {error}")
