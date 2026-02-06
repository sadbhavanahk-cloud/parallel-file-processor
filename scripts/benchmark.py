import time
import logging
from pathlib import Path
from processor.processor import FileProcessor
from config import get_max_workers


logging.basicConfig(level=logging.INFO)

DATA = Path("sample_data")

workers = get_max_workers()
p = FileProcessor(max_workers=workers)

print(f"Using {workers} workers\n")

start = time.time()
p.load_sequential(DATA)
print("Sequential:", round(time.time() - start, 2), "seconds")

start = time.time()
p.load_parallel(DATA)
print("Parallel:", round(time.time() - start, 2), "seconds")

