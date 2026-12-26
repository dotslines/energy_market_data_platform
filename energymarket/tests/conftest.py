import pytest
import sqlite3


@pytest.fixture()
def test_db():
    test_db = sqlite3.connect(':memory:')
    curs = test_db.cursor()
    yield(curs)
    curs.close()
    test_db.close()
