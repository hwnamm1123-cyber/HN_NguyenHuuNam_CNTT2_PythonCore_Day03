inventory = [
    {"id": "SP1", "ten": "Tai nghe Sony", "gia": 1200000, "danh_muc": "Phụ kiện"},
    {"id": "SP2", "ten": "Chuột không dây", "gia": 450000, "danh_muc": "Phụ kiện"},
    {"id": "SP3", "ten": "Bàn phím Cơ", "gia": 950000, "danh_muc": "Phụ kiện"},
    {"id": "SP4", "ten": "Màn hình Dell 27 inch", "gia": 4500000, "danh_muc": "Thiết bị"},
    {"id": "SP5", "ten": "Sạc dự phòng 20000mAh", "gia": 350000, "danh_muc": "Phụ kiện"}
]

students = [
    {"name": "An", "gpa": 7.2},
    {"name": "Bình", "gpa": 9.5},
    {"name": "Cường", "gpa": 6.8},
    {"name": "Dũng", "gpa": 8.4}
]

# bài 1
def linear_search_filter(cart, target_category, max_price):
    result = []
    for item in cart:
        if item["danh_muc"] == target_category and item["gia"] <= max_price:
            result.append(item)
    return result

target_category = "Phụ kiện"
max_price = 1000000

filtered_products = linear_search_filter(inventory, target_category, max_price)

print(f"Danh mục tìm kiếm: {target_category} | Giá tối đa: {max_price} VNĐ")
print(f"Tìm thấy {len(filtered_products)} sản phẩm phù hợp:")
for p in filtered_products:
    print(f"{p['id']} {p['ten']} | Giá: {p['gia']}")

# bài 2
def bubble_sort_gpa_descending(arr):
    n = len(arr)
    for i in range(n):
        swapped = False 
        
        for j in range(0, n - i - 1):
            if arr[j]["gpa"] < arr[j + 1]["gpa"]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True  
                
        if not swapped:
            break
            
    return arr

sorted_students = bubble_sort_gpa_descending(students)

for rank, student in enumerate(sorted_students, start=1):
    print(f"Top {rank}: {student['name']} {student['gpa']} điểm")