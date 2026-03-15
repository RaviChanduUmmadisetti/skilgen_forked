from __future__ import annotations

from concurrent.futures import Future, ThreadPoolExecutor
from dataclasses import dataclass, field
from itertools import count
from threading import Lock
from typing import Callable


@dataclass
class JobRecord:
    job_id: str
    job_type: str
    status: str
    payload: dict[str, object]
    result: dict[str, object] | None = None
    error: str | None = None


_executor = ThreadPoolExecutor(max_workers=4, thread_name_prefix="skilgen-job")
_job_counter = count(1)
_job_lock = Lock()
_jobs: dict[str, JobRecord] = {}


def _next_job_id() -> str:
    return f"job-{next(_job_counter)}"


def submit_job(job_type: str, payload: dict[str, object], fn: Callable[[], dict[str, object]]) -> JobRecord:
    job = JobRecord(job_id=_next_job_id(), job_type=job_type, status="queued", payload=payload)
    with _job_lock:
        _jobs[job.job_id] = job

    def runner() -> dict[str, object]:
        job.status = "running"
        try:
            result = fn()
            job.result = result
            job.status = "completed"
            return result
        except Exception as exc:  # noqa: BLE001
            job.error = str(exc)
            job.status = "failed"
            raise

    _executor.submit(runner)
    return job


def get_job(job_id: str) -> JobRecord | None:
    with _job_lock:
        return _jobs.get(job_id)


def list_jobs() -> list[JobRecord]:
    with _job_lock:
        return list(_jobs.values())


def job_payload(job: JobRecord) -> dict[str, object]:
    return {
        "job_id": job.job_id,
        "job_type": job.job_type,
        "status": job.status,
        "payload": job.payload,
        "result": job.result,
        "error": job.error,
    }
