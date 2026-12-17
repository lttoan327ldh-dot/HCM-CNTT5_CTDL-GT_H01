"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    for ma in ("DG-111", "DG-222", "DG-333"):
        q.enqueue(ma)

    assert q.roi_hang("DG-333") is True
    assert q.to_list() == ["DG-111", "DG-222"]
    assert q.size() == 2
    assert q.tail.value == "DG-222"      # tail phải lùi về node đứng trước

    q.enqueue("DG-444")                  # thêm đơn mới sau khi cuối hàng rời đi
    assert q.to_list() == ["DG-111", "DG-222", "DG-444"]
    assert q.size() == 3
    assert q.tail.value == "DG-444"


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("DG-111")
    q.enqueue("DG-222")

    assert q.roi_hang("DG-111") is True
    assert q.size() == 1
    assert q.head.value == "DG-222"
    assert q.dequeue() == "DG-222"       # đơn giặt tiếp theo được lấy ra
    assert q.is_empty()
    assert q.tail is None
