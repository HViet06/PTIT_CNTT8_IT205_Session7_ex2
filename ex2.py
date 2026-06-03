"""
vì là immutable không thể thay đổi trực tiếp, cấc phương thức strip trả về 1 chuỗi
đã được xử lý nhưng biến gốc vẫn giữ nguyên

bằng ký tự | 
vì dấu phân cách là | không phải - 

sẽ bị lệch dữ liệu đầu vào, hiển thị ra vẫn là dữ liệu của phần đó nhưng sắp xếp sai gây khó hiểu
Vì mỗi phần dữ liệu sau khi tách vẫn có thể chứa khoảng trắng thừa ở đầu/cuối. Nếu không .strip(), kết quả hiển thị sẽ không chuẩn

phải chuyển chuỗi sang dạng int hoặc float trước khi format
"""

transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "
transaction = transaction.strip()
parts = transaction.split("|")
student_name = parts[0].strip().title()
course_code = parts[1].strip().upper()
amount = int(parts[2].strip())
status = parts[3].strip().upper()
amount_str = f"{amount:,} VND"
print(f"Học viên: {student_name}")
print(f"Khóa học: {course_code}")
print(f"Số tiền: {amount_str}")
print(f"Trạng thái: {status}")
