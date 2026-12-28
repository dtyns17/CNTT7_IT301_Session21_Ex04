# PHÂN TÍCH BÀI TẬP SESSION 21 - EX04

## 1. Phân tích `build_prefix` cũ

Dữ liệu tuần:

```python
nightly = [800, 800, 950, 1200, 1200, 800, 750]
```

Hàm cũ không thêm phần tử `0` ở đầu, nên kết quả là:

```python
[800, 1600, 2550, 3750, 4950, 5750, 6500]
```

Mảng đúng phải là:

```python
[0, 800, 1600, 2550, 3750, 4950, 5750, 6500]
```

Mảng cũ thiếu phần tử đầu tiên `0` và có độ dài 7 thay vì 8. Vì vậy, chỉ số `prefix[k]` trong mảng cũ không còn biểu diễn tổng của đúng `k` đêm đầu; nó bị lệch một vị trí.

## 2. Vì sao `stay_total(prefix, 2, 5)` cũ ra 3.200?

Với prefix cũ:

```python
prefix[5] - prefix[2] = 5750 - 2550 = 3200
```

Hai giá trị này tương ứng với tổng từ đêm 0 đến đêm 5 và tổng từ đêm 0 đến đêm 2 theo cách đánh chỉ số bị lệch. Phép trừ thực tế lấy các đêm có chỉ số 3, 4, 5: `1200 + 1200 + 800 = 3200`, thay vì các đêm 2, 3, 4.

## 3. Vì sao nhận 0 trả 7 bị `IndexError`, còn nhận 0 trả 1 lại ra đúng?

Prefix cũ chỉ có 7 phần tử, chỉ số hợp lệ là 0 đến 6. Khi `checkout = 7`, lệnh truy cập `prefix[7]` vượt phạm vi nên gây `IndexError`.

Với `checkin = 0`, `checkout = 1`, phép trừ cũ là `prefix[1] - prefix[0] = 1600 - 800 = 800`. Kết quả tình cờ đúng vì hai đêm đầu đều có giá 800, dù hàm đang lấy sai vị trí.

Nếu giá đêm 1 là 950 (dữ liệu thành `[800, 950, ...]`), prefix cũ bắt đầu `[800, 1750, ...]`; dòng nhận 0 trả 1 vẫn tính `prefix[1] - prefix[0] = 1750 - 800 = 950`, nên sẽ in:

```text
Nhận 0, trả 1: 2 đêm, 950 nghìn đồng
```

Số đêm vẫn sai do công thức `+ 1`, và tiền cũng sai vì đáng lẽ chỉ lấy đêm 0 giá 800.

## 4. Lỗi đếm số đêm và các đêm của lượt nhận 2 trả 5

Dòng sai là:

```python
nights = checkout - checkin + 1
```

Phải sửa thành `checkout - checkin`, vì đêm checkout không được tính.

Khách nhận ngày 2, trả ngày 5 ở các đêm có chỉ số 2, 3, 4: `950 + 1200 + 1200 = 3350` nghìn đồng. Có 3 đêm.

## 5. Tính tay sau khi sửa

Prefix đúng:

```python
[0, 800, 1600, 2550, 3750, 4950, 5750, 6500]
```

- `stay_total(prefix, 5, 6) = prefix[6] - prefix[5] = 5750 - 4950 = 800`.
- `stay_total(prefix, 0, 7) = prefix[7] - prefix[0] = 6500 - 0 = 6500`.

## 6. So sánh số phép cộng

Một năm có 365 đêm, 10.000 lượt báo giá:

- Cộng trực tiếp từ đầu cho từng lượt, trường hợp xấu nhất mỗi lượt đi qua 365 đêm: khoảng `365 × 10.000 = 3.650.000` phép cộng.
- Dùng prefix: dựng mảng một lần cần 365 phép cộng; mỗi lượt báo giá chỉ cần 1 phép trừ. Tổng khoảng 365 phép cộng để dựng prefix và 10.000 phép trừ cho các lượt báo giá.

## 7. Độ phức tạp

Gọi `n` là số đêm trong danh sách:

- `build_prefix`: thời gian `O(n)` vì duyệt qua từng đêm một lần.
- `stay_total`: thời gian `O(1)` vì chỉ thực hiện một phép trừ và hai lần truy cập phần tử.
- Bộ nhớ phụ của prefix: `O(n)`, vì tạo danh sách dài `n + 1`.

## 8. Năm bộ dữ liệu kiểm thử bổ sung

Dùng dữ liệu tuần mẫu `[800, 800, 950, 1200, 1200, 800, 750]`.

| Trường hợp | Check-in | Check-out | Các đêm tính tiền | Cộng tay | Kết quả mong đợi |
|---|---:|---:|---|---:|---|
| Một đêm đầu tuần | 0 | 1 | Đêm 0: 800 | 800 | `1 đêm, 800 nghìn đồng` |
| Một đêm cuối tuần | 3 | 4 | Đêm 3: 1200 | 1200 | `1 đêm, 1200 nghìn đồng` |
| Cả tuần | 0 | 7 | Đêm 0 đến 6 | 800+800+950+1200+1200+800+750 = 6500 | `7 đêm, 6500 nghìn đồng` |
| Đêm cuối cùng | 6 | 7 | Đêm 6: 750 | 750 | `1 đêm, 750 nghìn đồng` |
| Hai đêm khác giá | 1 | 3 | Đêm 1 và 2 | 800+950 = 1750 | `2 đêm, 1750 nghìn đồng` |

Kết quả chạy thật với phiên bản đã sửa phải trùng các kết quả cộng tay trong bảng. Các trường hợp này bao phủ đầu dãy, cuối dãy, toàn bộ dãy, một đêm và đoạn nhiều đêm có giá khác nhau.

## 9. Kết luận

Có hai lỗi độc lập: `build_prefix` thiếu số 0 đầu mảng làm sai quy ước chỉ số và không đủ phần tử cho trường hợp checkout bằng độ dài danh sách; `report` cộng thừa 1 vào số đêm. Sau khi thêm `0` vào đầu prefix và dùng `checkout - checkin`, phép trừ prefix tính đúng đoạn nửa mở `[checkin:checkout]`.
