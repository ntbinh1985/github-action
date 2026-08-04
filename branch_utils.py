#test chúc năng
def loc_branch_can_xoa(danh_sach_dong, branch_bao_ve=["main", "master"]):
    danh_sach_branch = []
    for dong in danh_sach_dong:
        ten_branch = dong.replace("*", "").strip()
        if ten_branch not in branch_bao_ve and ten_branch != "":
            danh_sach_branch.append(ten_branch)
    return danh_sach_branch