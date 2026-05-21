# Phân tích lỗi:
# Cách duyệt này làm dữ liệu không gom theo từng chi nhánh vì vòng lặp ngoài đang duyệt theo tháng trước.
# Khi in kết quả, biến revenue chỉ lưu giá trị nhập cuối cùng, nên các chi nhánh không có doanh thu riêng.

# Theo yêu cầu nghiệp vụ:
# Vòng lặp ngoài nên duyệt theo chi nhánh để mỗi chi nhánh được quản lý riêng.
# Vòng lặp trong nên duyệt theo tháng để nhập doanh thu từng tháng cho mỗi chi nhánh.

branch_count = int(input('Nhập số lượng chi nhánh: '))
month_count = 3

output_text = ''

for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        revenue = int(input(f'Nhập doanh thu Chi nhánh {branch}, tháng {month}: '))
        output_text += f'Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng\n'
    print()

print('-------------- Kết quả --------------')
print(output_text)