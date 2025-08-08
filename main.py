import json

# ===== DỮ LIỆU MẪU =====
json_str = """
{
  "data": [
    [
      {"fieldname": "id", "value": "U001"},
      {"fieldname": "name", "value": "Alice Nguyen"},
      {"fieldname": "age", "value": "25"},
      {"fieldname": "city", "value": "Hanoi"},
      {"fieldname": "email", "value": "alice@example.com"}
    ],
    [
      {"fieldname": "id", "value": "U002"},
      {"fieldname": "name", "value": "Bob Tran"},
      {"fieldname": "age", "value": "30"},
      {"fieldname": "city", "value": "Ho Chi Minh City"},
      {"fieldname": "email", "value": "bob@example.com"}
    ],
    [
      {"fieldname": "id", "value": "U003"},
      {"fieldname": "name", "value": "Chi Pham"},
      {"fieldname": "age", "value": "28"},
      {"fieldname": "city", "value": "Da Nang"},
      {"fieldname": "email", "value": "chi@example.com"}
    ]
  ]
}
"""



# TASK1: VIẾT HÀM CHUYỂN ĐỔI Ở ĐÂY, ĐẦU RA:
# [
#     [fieldname1, fieldname2, ...],
#     [value1_row1, value2_row1, ...],
#     ...
# ]

# TASK2: Tạo thêm 5 bộ input tương tự json_str, khôgn được trùng data với json_str  


if __name__ == "__main__":
  print('Gọi hàm đã viết ở đây')
