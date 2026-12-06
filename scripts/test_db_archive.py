"""Regression tests for scripts/db_archive.py dump stream filtering and restore."""

import io
import json
import sys
import unittest
from pathlib import Path
from unittest import mock
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import db_archive  # noqa: E402


class TestDbArchiveFiltering(unittest.TestCase):
    def test_filter_dump_lines_strips_preamble_and_preserves_copy_rows_and_body(self):
        lines = [
            b"-- PostgreSQL database dump\r\n",
            b"\r\n",
            b"\\restrict abc123DEF456\r\n",
            b"SET statement_timeout = 0;\r\n",
            b"SET transaction_timeout = 0;\r\n",
            b"SELECT pg_catalog.set_config('search_path', '', false);\r\n",
            b"CREATE TABLE public.demo (note text);\r\n",
            b"SET transaction_timeout = 0;\r\n",
            b"COPY public.demo (note) FROM stdin;\r\n",
            b"normal row\r\n",
            b"SET transaction_timeout = 0;\r\n",
            b"\\restrict abc123\r\n",
            b"\\.\r\n",
            b"\\unrestrict abc123DEF456\r\n",
        ]

        filtered = b"".join(db_archive.filter_dump_lines(lines))

        expected = b"".join([
            b"-- PostgreSQL database dump\r\n",
            b"\r\n",
            b"SET statement_timeout = 0;\r\n",
            b"SELECT pg_catalog.set_config('search_path', '', false);\r\n",
            b"CREATE TABLE public.demo (note text);\r\n",
            b"SET transaction_timeout = 0;\r\n",
            b"COPY public.demo (note) FROM stdin;\r\n",
            b"normal row\r\n",
            b"SET transaction_timeout = 0;\r\n",
            b"\\restrict abc123\r\n",
            b"\\.\r\n",
        ])
        self.assertEqual(filtered, expected)

    def test_restore_streams_preamble_filtered_bytes_and_keeps_copy_rows(self):
        dump_sql = b"".join([
            b"--\n",
            b"\\restrict topsecret001\n",
            b"SET statement_timeout = 0;\n",
            b"SET transaction_timeout = 0;\n",
            b"SELECT pg_catalog.set_config('search_path', '', false);\n",
            b"CREATE TABLE public.canteen_note (note text);\n",
            b"COPY public.canteen_note (note) FROM stdin;\n",
            b"hello world\n",
            b"SET transaction_timeout = 0;\n",
            b"\\.\n",
            b"\\unrestrict topsecret001\n",
        ])
        zip_buf = io.BytesIO()
        with ZipFile(zip_buf, "w") as zf:
            zf.writestr("manifest.json", json.dumps({"modules": {"canteen_management": "20.0.1.0.0"}}))
            zf.writestr("dump.sql", dump_sql)
        zip_buf.seek(0)

        captured = io.BytesIO()

        class FakeStdin:
            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, tb):
                return False

            def write(self, data):
                return captured.write(data)

        class FakePopen:
            def __init__(self, *args, **kwargs):
                self.stdin = FakeStdin()

            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, tb):
                return False

            def wait(self):
                return 0

        fake_exists = mock.Mock(stdout=b"")
        tmp_path = Path(__file__).resolve().parent / "_tmp_test_archive.zip"
        try:
            tmp_path.write_bytes(zip_buf.getvalue())
            with (
                mock.patch.object(db_archive, "verify_archive", return_value={"modules": {"canteen_management": "20.0.1.0.0"}}),
                mock.patch.object(db_archive, "db", side_effect=[fake_exists, None, None, None]) as mock_db,
                mock.patch.object(db_archive, "compose"),
                mock.patch.object(db_archive.subprocess, "Popen", side_effect=FakePopen),
            ):
                db_archive.restore(tmp_path, "uth_canteen_unit_test", check_checksum=False)
        finally:
            tmp_path.unlink(missing_ok=True)

        sent_lines = captured.getvalue().splitlines()
        self.assertEqual(sent_lines.count(b"SET transaction_timeout = 0;"), 1)
        copy_idx = sent_lines.index(b"COPY public.canteen_note (note) FROM stdin;")
        end_idx = sent_lines.index(b"\\.")
        copy_rows = sent_lines[copy_idx + 1 : end_idx]
        self.assertEqual(copy_rows, [b"hello world", b"SET transaction_timeout = 0;"])

        final_db_call = " ".join(str(arg) for arg in mock_db.call_args_list[-1].args)
        self.assertIn("ALLOW_CONNECTIONS false", final_db_call)
        self.assertIn("pg_terminate_backend", final_db_call)
        self.assertIn('RENAME TO "uth_canteen_unit_test"', final_db_call)
        self.assertIn("ALLOW_CONNECTIONS true", final_db_call)


if __name__ == "__main__":
    unittest.main()
