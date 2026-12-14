HOC_PHI = 3000
lop = [
 {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
 {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
 {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]
def _tim_lop(ma_lop):
    for item in lop:
        if item["ma"] == ma_lop:
            return item
    return None
def dang_ky(ma_lop, ma_sv):
 for item in lop:
        if item["ma"] == ma_lop:
            if len(item["ds_sv"]) >= item["si_so"] or ma_sv in item["ds_sv"]:
                return False
            item["ds_sv"].append(ma_sv)
            return True
 return False
def xem_lop():
    tong_hoc_phi = 0
    for item in lop:
        so_luong = len(item["ds_sv"])
        print(
            f"Ma lop: {item['ma']} | Ten lop: {item['ten']} | "
            f"Da dang ky: {so_luong}/{item['si_so']}"
        )
        tong_hoc_phi += so_luong * HOC_PHI
    return tong_hoc_phi
def xem_lop():
 for item in lop:
        so_luong = len(item["ds_sv"])
        print(
            f"Ma lop: {item['ma']} | Ten lop: {item['ten']} | "
            f"Da dang ky: {so_luong}/{item['si_so']}"
        )
def chuyen_lop(ma_sv, lop_cu, lop_moi):
 src = _tim_lop(lop_cu)
 dst = _tim_lop(lop_moi)
 if src is None or dst is None:
        return False
 src["ds_sv"].remove(ma_sv)
 dst["ds_sv"].append(ma_sv)
 return True
def chuyen_lop(ma_sv, lop_cu, lop_moi):
    if not ma_sv or not lop_cu or not lop_moi or lop_cu == lop_moi:
        return False

    src = _tim_lop(lop_cu)
    dst = _tim_lop(lop_moi)

    if src is None or dst is None:
        return False
    if ma_sv not in src["ds_sv"]:
        return False
    if len(dst["ds_sv"]) >= dst["si_so"]:
        return False
    if ma_sv in dst["ds_sv"]:
        return False

    src["ds_sv"].remove(ma_sv)
    dst["ds_sv"].append(ma_sv)
    return True
if __name__ == "__main__":
 print("Đăng ký lớp kỹ năng")