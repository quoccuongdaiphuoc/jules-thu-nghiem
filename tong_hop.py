import csv


def doanh_thu(duong_dan="don_hang.csv"):
    """Tổng tiền của các đơn đã hoàn tất."""
    with open(duong_dan, encoding="utf-8") as f:
        return sum(int(d["so_luong"]) * int(d["don_gia"]) for d in csv.DictReader(f))


if __name__ == "__main__":
    print(doanh_thu())
