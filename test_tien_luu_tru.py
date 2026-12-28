"""Bo kiem thu cho cac ham tinh tien luu tru."""

from tien_luu_tru import build_prefix, stay_total, report


def test_build_prefix():
    nightly = [800, 800, 950, 1200, 1200, 800, 750]
    assert build_prefix(nightly) == [0, 800, 1600, 2550, 3750, 4950, 5750, 6500]


def test_stay_total_three_nights():
    prefix = build_prefix([800, 800, 950, 1200, 1200, 800, 750])
    assert stay_total(prefix, 2, 5) == 3350


def test_stay_total_one_night_and_last_night():
    prefix = build_prefix([800, 800, 950, 1200, 1200, 800, 750])
    assert stay_total(prefix, 5, 6) == 800
    assert stay_total(prefix, 6, 7) == 750


def test_stay_total_full_week():
    prefix = build_prefix([800, 800, 950, 1200, 1200, 800, 750])
    assert stay_total(prefix, 0, 7) == 6500


def test_report():
    nightly = [800, 800, 950, 1200, 1200, 800, 750]
    assert report(nightly, 2, 5) == "Nhận 2, trả 5: 3 đêm, 3350 nghìn đồng"
    assert report(nightly, 5, 6) == "Nhận 5, trả 6: 1 đêm, 800 nghìn đồng"
    assert report(nightly, 0, 1) == "Nhận 0, trả 1: 1 đêm, 800 nghìn đồng"
    assert report(nightly, 0, 7) == "Nhận 0, trả 7: 7 đêm, 6500 nghìn đồng"
