from tinh_toan import tinh_gia_sau_giam

def test_tinh_gia_sau_giam():
    assert tinh_gia_sau_giam(100, 10) == 90

def test_khong_giam_gia():
    assert tinh_gia_sau_giam(100,0) == 100


def test_giam_100_pham_tram():
    assert tinh_gia_sau_giam(100, 100) == 0