from fastapi import FastAPI, HTTPException, Path

app = FastAPI(
    title="Mini API Danh sách khóa học",
    description="API đơn giản để quản lý và xem thông tin khóa học",
    version="1.0.0"
)

# Danh sách khóa học mẫu (có ít nhất 3 khóa học)
courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    },
    {
        "id": 3,
        "code": "JS101",
        "name": "JavaScript Basic",
        "level": "beginner",
        "price": 1800000
    }
]

# API 1: Kiểm tra hệ thống
@app.get("/health")
def health_check():
    return {"message": "API is running"}

# API 2: Lấy danh sách khóa học
@app.get("/courses")
def get_courses():
    return courses

# API 3: Xem chi tiết khóa học
@app.get("/courses/{course_id}")
def get_course_detail(course_id: int = Path(..., description="ID của khóa học cần lấy thông tin")):
    # Ràng buộc: Nếu course_id <= 0, trả về lỗi phù hợp (400 Bad Request)
    if course_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="ID khóa học phải lớn hơn 0 (Course ID must be greater than 0)."
        )
    
    # Tìm kiếm khóa học trong danh sách
    for course in courses:
        if course["id"] == course_id:
            return course
            
    # Nếu không tìm thấy khóa học, trả về lỗi 404
    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy khóa học (Course not found)."
    )
