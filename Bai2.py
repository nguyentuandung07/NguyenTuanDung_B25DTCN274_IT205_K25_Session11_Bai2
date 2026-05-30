# Dictionary employee gồm những key nào?
# Dictionary ban đầu gồm 4 keys: "employee_id", "full_name", "department", và "status".
# Vì sao dòng employee_id = employee[0] gây lỗi? Dictionary có truy cập phần tử bằng index giống list không? Muốn lấy mã nhân viên "NV001", cần viết lệnh như thế nào?
# Dòng này gây lỗi KeyError: 0 vì Dictionary lưu trữ dữ liệu theo cặp key - value, không có thứ tự chỉ mục (index) giống như List. Trình thông dịch Python đang tìm kiếm một key có tên là 0 trong dictionary nhưng không thấy.
# Để lấy mã nhân viên, lệnh đúng phải truy cập thông qua tên key:
# employee_id = employee["employee_id"]
# Vì sao dòng full_name = employee["name"] gây lỗi? Key đúng để lấy họ tên nhân viên là gì?
# Dòng này gây lỗi KeyError: 'name' vì không có key nào tên là "name" tồn tại trong dictionary ban đầu.
# Key đúng để lấy họ tên là: "full_name".
# Vì sao dòng employee["employee_status"] = "official" chưa cập nhật đúng trạng thái nhân viên? Muốn cập nhật trạng thái nhân viên, cần dùng key nào?
# Khi bạn gán giá trị cho một key không tồn tại, Python sẽ tạo thêm một key mới (ở đây là "employee_status") thay vì cập nhật key hiện tại, dẫn đến việc dữ liệu bị thừa và không đúng cấu trúc yêu cầu.
# Key đúng cần dùng để cập nhật là: "status".
# Vì sao dòng employee.append("base_salary", 15000000) gây lỗi? Dictionary có phương thức append() không? Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh như thế nào?
# Lỗi xảy ra vì Dictionary trong Python không có phương thức append(). Phương thức này chỉ được sử dụng cho kiểu dữ liệu List.
# Để thêm cặp key - value mới vào dictionary, bạn chỉ cần gán giá trị trực tiếp cho key mới:
# employee["base_salary"] = 15000000
# Vì sao dòng del employee["team"] gây lỗi? Muốn xóa thông tin phòng ban, cần dùng key nào?
# Dòng này gây lỗi KeyError: 'team' do không tìm thấy key "team" để xóa.
# Key đúng chứa thông tin phòng ban cần xóa là: "department".

# 1. Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# 2. Lấy mã nhân viên
employee_id = employee["employee_id"]

# 3. Lấy họ tên nhân viên
full_name = employee["full_name"]

# 4. Cập nhật trạng thái nhân viên từ "probation" thành "official"
employee["status"] = "official"

# 5. Thêm thông tin lương cơ bản
employee["base_salary"] = 15000000

# 6. Xóa thông tin phòng ban
del employee["department"]

# 7. In kết quả ra màn hình
print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)