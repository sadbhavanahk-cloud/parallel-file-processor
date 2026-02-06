import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import json
import time
import threading
from typing import List, Dict, Any


logger = logging.getLogger(__name__)


class FileProcessor:
    """
    FileProcessor demonstrates efficient bulk file ingestion.

    Goals:
    - show sequential vs parallel performance difference
    - demonstrate safe concurrency using ThreadPoolExecutor
    - demonstrate thread-safe lazy initialization using locks
    """

    def __init__(self, max_workers: int = 8):
        self.max_workers = max_workers
        self._config_cache = None
        self._lock = threading.Lock()

    # -------------------------------------------------
    # Sequential baseline
    # -------------------------------------------------

    def load_sequential(self, directory: Path) -> List[Dict[str, Any]]:
        """Process files one-by-one (baseline)."""
        files = sorted(directory.glob("*.json"))

        logger.info("Starting sequential processing (%d files)", len(files))

        results = []
        for f in files:
            results.append(self._process_file(f))

        return results

    # -------------------------------------------------
    # Parallel version
    # -------------------------------------------------

    def load_parallel(self, directory: Path) -> List[Dict[str, Any]]:
        """
        Process files concurrently using a thread pool.

        Threads work well here because workload is IO-bound
        (file reads + simulated processing delay).
        """
        files = sorted(directory.glob("*.json"))

        logger.info(
            "Starting parallel processing (%d files, %d workers)",
            len(files),
            self.max_workers,
        )

        results = []

        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = [executor.submit(self._process_file, f) for f in files]

            for future in as_completed(futures):
                results.append(future.result())

        return results

    # -------------------------------------------------
    # Internal helpers
    # -------------------------------------------------

    def _process_file(self, path: Path) -> Dict[str, Any]:
        """Simulates an IO-heavy file processing task."""
        with open(path) as f:
            data = json.load(f)

        time.sleep(0.01)  # simulate heavy IO
        return data

    # -------------------------------------------------
    # Thread-safe cached config example
    # -------------------------------------------------

    def get_config(self):
        """
        Demonstrates double-checked locking.

        Ensures expensive initialization happens only once,
        even if multiple threads call this method concurrently.
        """
        if self._config_cache:
            return self._config_cache

        with self._lock:
            if self._config_cache:
                return self._config_cache

            logger.info("Loading config for the first time...")
            time.sleep(0.5)

            self._config_cache = {"loaded": True}
            return self._config_cache
