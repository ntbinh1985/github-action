from branch_utils import loc_branch_can_xoa

def test_loc_bo_main():
    du_lieu_gia = ["  thu-nghiem", "* main"]
    ket_qua = loc_branch_can_xoa(du_lieu_gia)
    assert ket_qua == ["thu-nghiem"]

def test_danh_sach_rong():
    du_lieu_gia =["* main"]
    ket_qua = loc_branch_can_xoa(du_lieu_gia)
    assert ket_qua == []

def test_co_y_sai():
    du_lieu_gia = ["  thu-nghiem", "* main"]
    ket_qua = loc_branch_can_xoa(du_lieu_gia)
    assert ket_qua == ["sai-co-y-lan-2"]