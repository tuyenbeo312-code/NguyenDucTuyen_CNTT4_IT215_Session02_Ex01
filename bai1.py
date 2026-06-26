# PHÂN TÍCH LỖI
# ?  1. Trace luồng xử lý khi gọi /getStudents
# khi gọi /getStudents FastAPI sẽ gọi hàm get_students() và trả về "Danh sach sinh vien: " + str(students)
# ? 2. Giải thích vì sao FastAPI không nên trả về string trong API JSON
#  FastAPI không nên trả về string vì frontend cần dữ liệu ở dạng JSON để xử lý
# ? 3. Chỉ ra lỗi trong thiết kế REST endpoint (naming convention)
# Endpoint nên đặt là /students thay vì /getStudents để đúng chuẩn RESTful


from fastapi import FastAPI

app = FastAPI()

# danh sách sinh viên 
students = ["An", "Binh", "Cuong"]


# Endpoint sau khi sửa để chuẩn restful
@app.get("/students")
def get_students():
    # Trả về danh sách sinh viên dưới dạng JSON array
    return students
