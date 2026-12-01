from src.storage.client import check_connection


def test_rustfs_connection():
    assert check_connection() is True