from datetime import datetime, timedelta

import moment


def test_datetime_and_moment_subtraction_preserves_operand_order():
    earlier = datetime(2026, 1, 1)
    later = moment.date(datetime(2026, 1, 2))

    assert earlier - later == timedelta(days=-1)
    assert later - earlier == timedelta(days=1)
