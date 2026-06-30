# Phân tích:
# Input: 4 trường code, name, price, stock
# Output: 
# Output thành công trả về thồ tin sản phẩm sau khi cập nhật và thông bao cập nhật san phẩm thành công
# Output thất bại:
# Nếu Không tìm thấy thì thông báo lỗi 404 Product not found
# Nếu code đã tồn tại thì trả ra thông bao lỗi 400 Product code already exists

# Đề xuất 2 GP:
# GP1: duyệt list
# Duyệt qua tất cả các sản phẩm sau đó cập nhật từ từ các trường
# bằng cách gán lại giá trị của các trường mà người dụng nhập vào
# GP2: dùng dict
# Sử dụng các cặp key value để làm, sử dụng gàm update trụng tiếp sản phẩm đó

# Tốc độ: List chậm (duyệt từng phần tử). Dict cực nhanh (tìm thẳng bằng Key).
# Bộ nhớ: List tiết kiệm. Dict tốn hơn một chút.
# Code: List phức tạp, khó đọc. Dict ngắn gọn, dễ hiểu.
# Bối cảnh: List dùng cho ít dữ liệu (vài chục item). Dict dùng khi dữ liệu lớn, cần tối ưu API.
# Mặc dù GP2 rất tốt nhưng tôi chọn GP1 vì dễ làm hễ hiểu với sinh viên mới học

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]

class UpdateProduct(BaseModel):
    code: str
    name: str
    price: int = Field(gt = 0)
    stock: int = Field(ge = 0)

@app.put("/products/{product_id}")
def update_product(product_id: int, update_product: UpdateProduct):
    
    check_id = next((pro for pro in products if pro["id"] == product_id), None)
    if not check_id:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    check_code = next((pro for pro in products if pro["code"] == update_product.code), None)
    if check_code:
        raise HTTPException(
            status_code=400,
            detail= "Product code already exists"
        )
    
    check_id["code"] = update_product.code
    check_id["name"] = update_product.name
    check_id["price"] = update_product.price
    check_id["stock"] = update_product.stock

    return {
        "message": "Cap nhat san pham thanh cong",
        "data": update_product
    }
                
