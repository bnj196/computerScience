pi : lọc thuộc tính  -> list object rút gọn thuộc tính 
khong có tính giao hoán 
sigmal : lọc giá trị  -> vài object nhưng full thuộc tính 
tính giao hoán ơ lồng ơ or dùng dấu ^

> lưu ý truy cập thuộc tính bị lỗi 
> ví dụ shop rau , củ , quả 


---
UNION: 
Số cột trong các SELECT phải bằng nhau.
Kiểu dữ liệu của các cột tương ứng phải tương thích
Mặc định, UNION loại bỏ dòng trùng lặp, Nếu muốn giữ hết, dùng UNION ALL.

```sql
SELECT name, department FROM employees
UNION
SELECT name, department FROM contractors;
```

INTERSECT: giao 
Số cột trong các SELECT phải bằng nhau.
Kiểu dữ liệu của các cột tương ứng phải tương thích