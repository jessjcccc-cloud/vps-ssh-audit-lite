import subprocess, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import ssh_audit_lite

class TestVPSLite(unittest.TestCase):
    def test_help_and_check(self) -> None:
        r = subprocess.run([sys.executable, str(ROOT / "ssh_audit_lite.py"), "--help"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)
        self.assertEqual(len(ssh_audit_lite.check_sshd(ROOT / "samples" / "sshd_config")), 2)

if __name__ == "__main__":
    unittest.main()
