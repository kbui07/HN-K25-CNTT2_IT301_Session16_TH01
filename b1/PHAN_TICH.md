
# Phân tích và thiết kế: bảng giá Bách Hóa Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| 1. Xem bảng giá | Không cần nhập thêm | In danh sách mặt hàng theo giá tăng dần; nếu cùng giá thì xếp theo tên | Không làm thay đổi danh sách gốc |
| 2. Thêm mặt hàng | Tên và giá | Thêm mặt hàng vào cuối danh sách, in `Đã thêm <tên>` | Tên rỗng: `Tên mặt hàng không được để trống`; tên trùng: `Mặt hàng đã có: <tên>`; giá sai: `Giá phải là số nguyên từ 1000 đến 500000` |
| 3. Đổi giá | Tên mặt hàng và giá mới | Cập nhật giá, in tên, giá cũ và giá mới | Không tìm thấy: `Không có mặt hàng <tên>`; giá sai: `Giá phải là số nguyên từ 1000 đến 500000` |
| 4. Xem k món rẻ nhất | Số lượng k | In k mặt hàng có giá thấp nhất theo thứ tự tăng dần | k không phải số nguyên hoặc nằm ngoài khoảng: `Số mặt hàng phải từ 1 đến <n>` |
| 5. Thoát | Không cần nhập thêm | In số mặt hàng hiện có và kết thúc chương trình | Không có |

### Các trường hợp cần chú ý

- Tên mặt hàng được bỏ khoảng trắng ở hai đầu và so sánh không phân biệt chữ hoa, chữ thường.
- Ví dụ `Hành lá` và `hành lá` được xem là cùng một mặt hàng.
- Giá phải là số nguyên trong khoảng từ 1000 đến 500000.
- Giá thập phân, số âm, chữ, chuỗi rỗng và giá nằm ngoài khoảng đều không hợp lệ.
- Nếu nhiều mặt hàng có cùng giá, sắp xếp theo tên để kết quả luôn ổn định.
- Xem bảng giá hoặc xem k món rẻ nhất không được làm thay đổi danh sách nhập ban đầu.

## 2. Luồng chương trình

1. Khởi tạo danh sách mặt hàng bằng hàm `make_items()`.
2. Hiển thị menu và nhận lựa chọn của người dùng.
3. Nếu chọn 1:
   - Gọi `sort_by_price(items)`.
   - In danh sách đã sắp xếp.
4. Nếu chọn 2:
   - Nhập tên và giá.
   - Gọi `add_item()`.
   - Nếu dữ liệu hợp lệ thì thêm mặt hàng.
   - Nếu dữ liệu sai thì in thông báo lỗi.
5. Nếu chọn 3:
   - Nhập tên mặt hàng và giá mới.
   - Gọi `update_price()`.
   - Nếu tìm thấy và giá hợp lệ thì cập nhật giá.
   - Nếu không thì in thông báo lỗi.
6. Nếu chọn 4:
   - Nhập số lượng k.
   - Gọi `cheapest()`.
   - Nếu k hợp lệ thì in k mặt hàng rẻ nhất.
7. Nếu chọn 5:
   - In tổng số mặt hàng.
   - Kết thúc chương trình.
8. Nếu nhập lựa chọn khác từ 1 đến 5 thì thông báo không hợp lệ và hiển thị lại menu.

## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay

### 3.1. Các bước của giải thuật

Sử dụng Selection sort để sắp xếp danh sách theo hai tiêu chí:

- Tiêu chí 1: Giá tăng dần.
- Tiêu chí 2: Nếu giá bằng nhau thì tên tăng dần, không phân biệt hoa thường.

Các bước thực hiện:

- B1: Tạo danh sách mới bằng cách chép từng cặp `[tên, giá]` từ danh sách gốc.
- B2: Duyệt từng vị trí i từ đầu đến vị trí áp chót.
- B3: Giả sử phần tử tại i là nhỏ nhất, lưu vị trí vào `min_index`.
- B4: Duyệt các phần tử phía sau i để tìm phần tử nhỏ nhất theo giá và tên.
- B5: Nếu tìm thấy phần tử nhỏ hơn thì cập nhật `min_index`.
- B6: Đổi chỗ phần tử nhỏ nhất với phần tử tại i.
- B7: Tiếp tục cho đến hết danh sách.
- B8: Trả về danh sách đã sắp xếp.

### 3.2. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Chép từng cặp mặt hàng sang list mới]
    B --> C[i = 0]
    C --> D{ i < n - 1? }
    D -- Không --> H[Trả về list mới]
    D -- Có --> E[min_index = i, j = i + 1]
    E --> F{j < n?}
    F -- Có --> G{Mặt hàng j nhỏ hơn min_index?}
    G -- Có --> I[min_index = j]
    G -- Không --> J[j = j + 1]
    I --> J
    J --> F
    F -- Không --> K[Đổi chỗ i và min_index]
    K --> L[i = i + 1]
    L --> D
    H --> M([Kết thúc])
```

### 3.3. Chạy tay trên 5 mặt hàng mẫu

Danh sách ban đầu theo thứ tự nhập:

`[Cải ngọt - 18000, Cà chua - 25000, Hành lá - 8000, Khoai tây - 32000, Cà rốt - 22000]`

**Lượt 1:** Xét vị trí đầu tiên, tìm giá nhỏ nhất là Hành lá - 8000. Đổi chỗ với Cải ngọt.

`[Hành lá - 8000, Cà chua - 25000, Cải ngọt - 18000, Khoai tây - 32000, Cà rốt - 22000]`

**Lượt 2:** Xét phần còn lại, giá nhỏ nhất là Cải ngọt - 18000. Đổi chỗ với Cà chua.

`[Hành lá - 8000, Cải ngọt - 18000, Cà chua - 25000, Khoai tây - 32000, Cà rốt - 22000]`

**Lượt 3:** Xét phần còn lại, giá nhỏ nhất là Cà rốt - 22000. Đổi chỗ với Cà chua.

`[Hành lá - 8000, Cải ngọt - 18000, Cà rốt - 22000, Khoai tây - 32000, Cà chua - 25000]`

**Lượt 4:** Xét hai phần tử cuối, giá nhỏ nhất là Cà chua - 25000. Đổi chỗ với Khoai tây.

`[Hành lá - 8000, Cải ngọt - 18000, Cà rốt - 22000, Cà chua - 25000, Khoai tây - 32000]`

Kết quả cuối cùng:

1. Hành lá - 8000 đ/kg
2. Cải ngọt - 18000 đ/kg
3. Cà rốt - 22000 đ/kg
4. Cà chua - 25000 đ/kg
5. Khoai tây - 32000 đ/kg

Danh sách gốc vẫn giữ nguyên thứ tự nhập ban đầu.

## 4. Số phép so sánh

Với n mặt hàng, Selection sort thực hiện số lượt so sánh:

`(n - 1) + (n - 2) + ... + 2 + 1`

Công thức:

`n * (n - 1) / 2`

Độ phức tạp thời gian là `O(n²)`.

Ví dụ:

- n = 5: 10 phép so sánh.
- n = 100: 4950 phép so sánh.
- n = 2000: 1.999.000 phép so sánh.

Selection sort vẫn phải tìm phần tử nhỏ nhất trong phần chưa sắp xếp ở mỗi lượt. Vì vậy, dù danh sách đã gần được sắp xếp, số phép so sánh vẫn không giảm đáng kể.

## 5. Vì sao phải chép từng cặp [tên, giá]?

Nếu chỉ chép danh sách bên ngoài bằng `items.copy()`, danh sách mới và danh sách gốc vẫn cùng tham chiếu đến các cặp con.

Ví dụ:

```python
items = [["Cà chua", 25000]]
new_items = items.copy()

new_items[0][1] = 7000
```

Khi đổi giá trong `new_items`, giá trong `items` cũng bị đổi theo vì hai danh sách cùng tham chiếu đến một cặp con.

Do đó, cần chép từng cặp:

```python
new_items = [item[:] for item in items]
```

Mỗi cặp `[tên, giá]` lúc này là một danh sách riêng. Việc sắp xếp hoặc thay đổi giá trên bản chép không làm ảnh hưởng dữ liệu gốc.

Đây là cách chép sâu phù hợp với cấu trúc dữ liệu hai chiều của bài toán.
```
