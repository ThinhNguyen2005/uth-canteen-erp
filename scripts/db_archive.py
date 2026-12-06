"""Create and restore checked Odoo database archives through Docker Compose."""

import argparse
import hashlib
import json
import re
import shutil
import stat
import subprocess
import sys
import tarfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from uuid import uuid4
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parents[1]
CORE_TABLES = {"ir_module_module", "ir_model_data", "ir_config_parameter", "res_users",
               "canteen_meal_slot", "canteen_meal_booking"}
CREATE_TABLE = re.compile(rb'^CREATE TABLE public\.([a-z_]+) \(')
DUMP_RESTRICT = re.compile(rb'^\\(?:un)?restrict [a-zA-Z0-9]+\s*$')
DUMP_SKIP_PG17_SET = re.compile(rb'^SET transaction_timeout\s*=\s*0;\s*$')
DUMP_PREAMBLE_LINE = re.compile(
    rb'^(?:[ \t]*|--.*|SET [a-z_]+\s*=\s*[^;]+;[ \t]*|SELECT pg_catalog\.set_config\([^;]+;[ \t]*)$'
)
DUMP_COPY_START = re.compile(rb'^COPY .+ FROM stdin;$')


def filter_dump_lines(lines):
    """Strip pg_dump preamble compatibility lines without touching COPY data or body SQL."""
    in_preamble = True
    in_copy = False
    for line in lines:
        stripped = line.rstrip(b"\r\n")
        if in_copy:
            yield line
            if stripped == b"\\.":
                in_copy = False
            continue
        if DUMP_RESTRICT.match(stripped):
            continue
        if in_preamble:
            if DUMP_SKIP_PG17_SET.match(stripped):
                continue
            if not DUMP_PREAMBLE_LINE.match(stripped):
                in_preamble = False
        if DUMP_COPY_START.match(stripped):
            in_copy = True
        yield line


def sha256(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def verify_archive(path, *, check_checksum=True):
    if check_checksum:
        checksum_file = path.with_suffix(".sha256")
        fields = checksum_file.read_text(encoding="utf-8-sig").split()
        if not fields or not re.fullmatch(r"[0-9a-fA-F]{64}", fields[0]) or fields[0].lower() != sha256(path):
            raise ValueError("SHA-256 không khớp.")
    with ZipFile(path) as archive:
        names = set()
        for item in archive.infolist():
            name = item.filename
            parts = PurePosixPath(name).parts
            if (not parts or str(PurePosixPath(name)) != name.rstrip("/") or chr(92) in name
                    or ":" in name or name.startswith("/") or ".." in parts
                    or name.casefold() in names or stat.S_ISLNK(item.external_attr >> 16)
                    or (name not in {"dump.sql", "manifest.json"} and not name.startswith("filestore/"))):
                raise ValueError(f"Mục ZIP không hợp lệ ({name!r}).")
            names.add(name.casefold())
        manifest = json.loads(archive.read("manifest.json"))
        modules = manifest.get("modules", {})
        if not isinstance(modules, dict) or "canteen_management" not in modules:
            raise ValueError("Manifest phải là bản sao lưu Odoo có cài canteen_management.")
        tables = set()
        with archive.open("dump.sql") as dump:
            for line in dump:
                match = CREATE_TABLE.match(line)
                if match:
                    tables.add(match.group(1).decode())
        if missing := CORE_TABLES - tables:
            raise ValueError(f"Dump thiếu bảng Odoo ({', '.join(sorted(missing))}).")
        if archive.testzip():
            raise ValueError("Gói ZIP bị hỏng.")
        return manifest


def compose_command(service, *args):
    return ["docker", "compose", "exec", "-T", service, *args]


def compose(service, *args, **kwargs):
    return subprocess.run(compose_command(service, *args), cwd=ROOT, check=True, **kwargs)


def db(*args, **kwargs):
    return compose(
        "db", "sh", "-ec",
        'export PGPASSWORD="$POSTGRES_PASSWORD"; tool=$1; shift; exec "$tool" --username="$POSTGRES_USER" "$@"',
        "db-tool", *args, **kwargs,
    )


def database_name(value):
    if not re.fullmatch(r"[a-z][a-z0-9_]{0,62}", value) or value in {"postgres", "template0", "template1"}:
        raise ValueError("Tên cơ sở dữ liệu phải gồm chữ thường, chữ số hoặc dấu gạch dưới.")
    return value


def default_database():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8-sig").splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "ODOO_DB_NAME":
                return value.strip().strip('"\'')
    return "uth_canteen_db"


def backup(database, destination):
    database_name(database)
    destination = destination.resolve()
    if destination.suffix.lower() != ".zip":
        raise ValueError("Tên tệp backup phải có đuôi .zip.")
    checksum = destination.with_suffix(".sha256")
    if destination.exists() or checksum.exists():
        raise FileExistsError(f"Đã có tệp sao lưu hoặc checksum ({destination}).")
    destination.parent.mkdir(parents=True, exist_ok=True)
    partial = destination.with_name(f".{destination.name}.{uuid4().hex}.part")
    try:
        with partial.open("wb") as stream:
            compose(
                "odoo", "sh", "-ec",
                'exec odoo db --config /etc/odoo/odoo.conf --db_host "$HOST" '
                '--db_user "$USER" --db_password "$PASSWORD" dump "$1"',
                "odoo-backup", database, stdout=stream,
            )
        verify_archive(partial, check_checksum=False)
        digest = sha256(partial)
        with checksum.open("x", encoding="ascii") as file:
            file.write(f"{digest}  {destination.name}\n")
        try:
            partial.rename(destination)
        except OSError:
            checksum.unlink()
            raise
    finally:
        partial.unlink(missing_ok=True)
    return destination


def restore(path, target, *, check_checksum=True):
    database_name(target)
    verify_archive(path, check_checksum=check_checksum)
    exists = db("psql", "--dbname", "postgres", "--no-psqlrc", "--tuples-only", "--no-align",
                "--command", f"SELECT 1 FROM pg_database WHERE datname = '{target}'",
                stdout=subprocess.PIPE)
    if exists.stdout.strip():
        raise FileExistsError(f"Cơ sở dữ liệu đích đã tồn tại ({target}).")
    staging = f"canteen_restore_{uuid4().hex}"
    db("createdb", "--template=template0", staging)
    store_created = False
    store = f"/var/lib/odoo/filestore/{target}"
    try:
        with ZipFile(path) as archive, archive.open("dump.sql") as dump:
            # Stream bytes without decoding SQL or passing dump contents through a shell.
            restriction = "\\restrict " + uuid4().hex
            process = subprocess.Popen(
                compose_command("db", "sh", "-ec",
                 'export PGPASSWORD="$POSTGRES_PASSWORD"; exec psql --username="$POSTGRES_USER" '
                 '--dbname "$1" --no-psqlrc --set=ON_ERROR_STOP=1 --single-transaction --command="$2" --file=-',
                 "psql", staging, restriction), cwd=ROOT, stdin=subprocess.PIPE,
            )
            with process:
                pipe_error = None
                try:
                    with process.stdin:
                        for line in filter_dump_lines(dump):
                            process.stdin.write(line)
                except OSError as error:
                    pipe_error = error
                if process.wait():
                    raise ValueError("PostgreSQL từ chối dump. Đã dừng khôi phục.") from pipe_error
                if pipe_error:
                    raise pipe_error

            files = [item for item in archive.infolist() if not item.is_dir() and item.filename.startswith("filestore/")]
            if files:
                compose("odoo", "mkdir", "-p", "--", "/var/lib/odoo/filestore")
                compose("odoo", "mkdir", "--", store)
                store_created = True
                with subprocess.Popen(
                    compose_command("odoo", "tar", "-x", "-C", store, "-f", "-"),
                    cwd=ROOT, stdin=subprocess.PIPE,
                ) as extraction:
                    with extraction.stdin, tarfile.open(fileobj=extraction.stdin, mode="w|") as tar:
                        for item in files:
                            info = tarfile.TarInfo(item.filename.removeprefix("filestore/"))
                            info.size = item.file_size
                            info.mode = 0o640
                            with archive.open(item) as entry:
                                tar.addfile(info, entry)
                    if extraction.wait():
                        raise ValueError("Khôi phục filestore thất bại.")

        db(
            "psql", "--dbname", staging, "--no-psqlrc", "--set=ON_ERROR_STOP=1", "--command",
            "DO $$ BEGIN IF NOT EXISTS (SELECT FROM public.ir_module_module WHERE name='canteen_management' "
            "AND state='installed') THEN RAISE EXCEPTION 'canteen_management is not installed'; END IF; END $$;",
        )
        db(
            "psql", "--dbname", "postgres", "--no-psqlrc", "--set=ON_ERROR_STOP=1",
            "--command", f'ALTER DATABASE "{staging}" WITH ALLOW_CONNECTIONS false',
            "--command", f"SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = '{staging}' AND pid <> pg_backend_pid()",
            "--command", f'ALTER DATABASE "{staging}" RENAME TO "{target}"',
            "--command", f'ALTER DATABASE "{target}" WITH ALLOW_CONNECTIONS true',
        )
    except BaseException:
        if store_created:
            try:
                compose("odoo", "rm", "-rf", "--", store)
            except (subprocess.CalledProcessError, OSError) as cleanup_error:
                print(f"Dọn filestore thất bại ({cleanup_error}).", file=sys.stderr)
        try:
            db("dropdb", "--if-exists", "--force", staging)
        except (subprocess.CalledProcessError, OSError) as cleanup_error:
            print(f"Dọn cơ sở dữ liệu tạm {staging} thất bại ({cleanup_error}).", file=sys.stderr)
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    export = commands.add_parser("backup")
    export.add_argument("database", nargs="?")
    export.add_argument("destination", type=Path, nargs="?")
    load = commands.add_parser("restore")
    load.add_argument("archive", type=Path)
    load.add_argument("target", nargs="?")
    load.add_argument("--verify-only", action="store_true")
    load.add_argument("--skip-checksum", action="store_true")
    args = parser.parse_args()
    try:
        if args.command == "backup":
            database = args.database or default_database()
            stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
            print(backup(database, args.destination or ROOT / "backups" / f"{database}_backup_{stamp}.zip"))
        elif args.verify_only:
            verify_archive(args.archive, check_checksum=not args.skip_checksum)
            print("Đã kiểm tra gói backup. Không mở kết nối PostgreSQL.")
        else:
            restore(args.archive, args.target or default_database(), check_checksum=not args.skip_checksum)
            print("Đã khôi phục cơ sở dữ liệu và filestore.")
    except (ValueError, OSError, BadZipFile, KeyError, subprocess.CalledProcessError) as error:
        print(f"Lỗi sao lưu/phục hồi ({error}).", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
