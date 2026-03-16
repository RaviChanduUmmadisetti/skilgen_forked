from pathlib import Path
from tempfile import TemporaryDirectory
import time
import unittest

from skilgen.api.service import create_deliver_job, job_status_payload, jobs_payload


class JobPersistenceTests(unittest.TestCase):
    def test_deliver_job_persists_status_to_project_root(self) -> None:
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            requirements = root / "requirements.md"
            requirements.write_text("Backend endpoint\nFrontend route\n", encoding="utf-8")

            job = create_deliver_job(requirements, root)
            self.assertIn("progress", job)
            self.assertIn("created_at", job)

            current = job
            for _ in range(40):
                current = job_status_payload(job["job_id"], root)
                if current["status"] in {"completed", "failed"}:
                    break
                time.sleep(0.05)

            self.assertEqual(current["status"], "completed")
            self.assertEqual(current["progress"], 100)
            job_file = root / ".skilgen" / "jobs" / f"{job['job_id']}.json"
            self.assertTrue(job_file.exists())

            listed = jobs_payload(root)
            self.assertTrue(listed["jobs"])
            self.assertEqual(listed["jobs"][0]["payload"]["project_root"], str(root.resolve()))


if __name__ == "__main__":
    unittest.main()
