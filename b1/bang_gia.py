
"""Bảng giá rau củ trong ngày của Bách Hóa Xanh:
xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""


def make_items():
    """Có sẵn. Dữ liệu mẫu theo thứ tự nhập."""
    return [
        ["Cải ngọt", 18000],
        ["Cà chua", 25000],
        ["Hành lá", 8000],
        ["Khoai tây", 32000],
        ["Cà rốt", 22000]
    ]


def check_price(text):
    """Kiểm tra giá là số nguyên từ 1000 đến 500000."""
    text = str(text).strip()

    if not text.isdigit():
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")

    price = int(text)

    if price < 1000 or price > 500000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")

    return price


def find_index(items, name):
    """Tìm vị trí mặt hàng, không phân biệt hoa thường."""
    name = name.strip().casefold()

    for index, item in enumerate(items):
        if item[0].strip().casefold() == name:
            return index

    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối danh sách."""
    name = name.strip()

    if name == "":
        raise ValueError("Tên mặt hàng không được để trống")

    if find_index(items, name) != -1:
        raise ValueError("Mặt hàng đã có: " + name)

    price = check_price(price_text)

    items.append([name, price])

    return name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có."""
    name = name.strip()
    index = find_index(items, name)

    if index == -1:
        raise ValueError("Không có mặt hàng " + name)

    price = check_price(price_text)

    old_price = items[index][1]
    items[index][1] = price

    return items[index][0], old_price, price


def sort_by_price(items):
    """Sắp xếp bản sao bằng Selection sort."""
    # Chép từng cặp để không sửa dữ liệu gốc.
    result = [item[:] for item in items]

    n = len(result)

    # Selection sort: tìm phần tử nhỏ nhất cho từng vị trí.
    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            current = result[j]
            smallest = result[min_index]

            current_key = (current[1], current[0].strip().casefold())
            smallest_key = (smallest[1], smallest[0].strip().casefold())

            if current_key < smallest_key:
                min_index = j

        # Đổi chỗ phần tử nhỏ nhất về vị trí i.
        if min_index != i:
            result[i], result[min_index] = result[min_index], result[i]

    return result


def cheapest(items, k_text):
    """Trả về k mặt hàng rẻ nhất."""
    k_text = str(k_text).strip()
    n = len(items)

    if not k_text.isdigit():
        raise ValueError("Số mặt hàng phải từ 1 đến " + str(n))

    k = int(k_text)

    if k < 1 or k > n:
        raise ValueError("Số mặt hàng phải từ 1 đến " + str(n))

    rows = sort_by_price(items)

    return rows[:k]
