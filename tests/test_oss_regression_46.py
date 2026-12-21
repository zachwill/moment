import time
from datetime import datetime

import moment


def test_los_angeles_conversion_from_local_and_utc(monkeypatch):
    monkeypatch.setenv("TZ", "Asia/Shanghai")
    time.tzset()
    try:
        local = moment.date(datetime(2022, 3, 15, 3, 30, 45))
        utc = moment.utc(2022, 3, 14, 19, 30, 45)
        for value in (local, utc):
            value.timezone("America/Los_Angeles")
            assert str(value) == "2022-03-14T12:30:45-07.00"
    finally:
        monkeypatch.undo()
        time.tzset()
