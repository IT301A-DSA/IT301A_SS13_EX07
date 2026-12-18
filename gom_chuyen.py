"""Gom chuyến đi Xanh SM theo quận cho bảng điều phối khung giờ cao điểm."""


def group_by_district(trips, districts):
    """Gom theo quận; khởi tạo O(k), xử lý n chuyến O(n) trung bình."""
    groups = {district: [] for district in districts}
    for code, district in trips:
        key = district if district in groups else "Khác"
        if key == "Khác" and key not in groups:
            groups[key] = []
        groups[key].append(code)
    return groups


def busiest(groups):
    """Chọn nhóm lớn nhất, giữ nhóm đứng trước khi hòa: O(k)."""
    if not groups:
        return None
    best_district = None
    best_count = -1
    for district, codes in groups.items():
        if len(codes) > best_count:
            best_district = district
            best_count = len(codes)
    return best_district


if __name__ == "__main__":
    trips = [("CX101", "Ba Đình"), ("CX102", "Cầu Giấy"), ("CX103", "Ba Đình"), ("CX104", "Long Biên"),
             ("CX105", "Cầu Giấy"), ("CX106", "Ba Đình"), ("CX107", "Gia Lâm")]
    groups = group_by_district(trips, ["Ba Đình", "Cầu Giấy", "Hai Bà Trưng"])
    for district in groups:
        print(district, "->", groups[district])
    print("Đông nhất:", busiest(groups))
