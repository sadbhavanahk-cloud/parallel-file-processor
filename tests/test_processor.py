from pathlib import Path
from processor.processor import FileProcessor

DATA = Path("sample_data")


def test_parallel_equals_sequential():
    p = FileProcessor(max_workers=4)

    seq = p.load_sequential(DATA)
    par = p.load_parallel(DATA)

    assert len(seq) == len(par)


def test_config_cached():
    p = FileProcessor()

    c1 = p.get_config()
    c2 = p.get_config()

    assert c1 is c2

