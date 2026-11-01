"""Self-test: trang company đã commit phải khớp output của build_companies.py và không có thuật ngữ bị dịch.
Chạy: python3 tools/test_build_companies.py"""
import subprocess, sys, pathlib, unittest
T = pathlib.Path(__file__).resolve().parent


class GeneratorInSync(unittest.TestCase):
    def test_check_mode_clean(self):
        r = subprocess.run([sys.executable, str(T / "build_companies.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)

    def test_check_mode_writes_nothing(self):
        before = {p: p.stat().st_mtime_ns for p in (T.parent / "wiki" / "companies").glob("*.md")}
        subprocess.run([sys.executable, str(T / "build_companies.py"), "--check"], capture_output=True)
        after = {p: p.stat().st_mtime_ns for p in (T.parent / "wiki" / "companies").glob("*.md")}
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main(verbosity=1)
