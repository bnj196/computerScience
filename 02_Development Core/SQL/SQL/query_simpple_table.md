Dưới đây là **Cheat Sheet toàn bộ lệnh SQL thao tác trên 1 bảng**, đủ để bạn tra nhanh khi cần:

---

### ✅ 1. **Tạo bảng**
```sql
CREATE TABLE ten_bang (
    id INT PRIMARY KEY AUTO_INCREMENT,
    ten VARCHAR(100),
    tuoi INT,
    luong DECIMAL(10,2),
    ngay_tao DATE DEFAULT CURRENT_DATE
);
```

---

### ✅ 2. **Thêm dữ liệu**
```sql
INSERT INTO ten_bang (ten, tuoi, luong)
VALUES ('An', 25, 12000000);
```

---

### ✅ 3. **Đọc dữ liệu**
```sql
SELECT * FROM ten_bang;
SELECT ten, luong FROM ten_bang WHERE tuoi > 30;
SELECT * FROM ten_bang ORDER BY luong DESC LIMIT 5;
```

---

### ✅ 4. **Cập nhật dữ liệu**
```sql
UPDATE ten_bang
SET luong = 15000000
WHERE ten = 'An';
```

---

### ✅ 5. **Xóa dữ liệu**
```sql
DELETE FROM ten_bang WHERE tuoi < 18;
```

---

### ✅ 6. **Thêm cột**
```sql
ALTER TABLE ten_bang ADD COLUMN email VARCHAR(100);
```

---

### ✅ 7. **Sửa tên cột**
```sql
ALTER TABLE ten_bang CHANGE COLUMN ten ho_ten VARCHAR(100);
```

---

### ✅ 8. **Xóa cột**
```sql
ALTER TABLE ten_bang DROP COLUMN email;
```

---

### ✅ 9. **Đổi tên bảng**
```sql
RENAME TABLE ten_bang TO nhan_vien;
```

---

### ✅ 10. **Xóa bảng**
```sql
DROP TABLE IF EXISTS ten_bang;
```

---

### ✅ 11. **Làm trống bảng (giữ cấu trúc)**
```sql
TRUNCATE TABLE ten_bang;
```

---

### ✅ 12. **Xem cấu trúc bảng**
```sql
DESCRIBE ten_bang;
-- hoặc
SHOW CREATE TABLE ten_bang;
```

---

### ✅ 13. **Tạo chỉ mục (index)**
```sql
CREATE INDEX idx_ten ON ten_bang(ten);
```

---

### ✅ 14. **Xóa chỉ mục**
```sql
DROP INDEX idx_ten ON ten_bang;
```

---

### ✅ 15. **Ràng buộc (constraint)**
```sql
-- Thêm ràng buộc khóa ngoại sau khi tạo bảng
ALTER TABLE ten_bang
ADD CONSTRAINT fk_phong_ban
FOREIGN KEY (phong_ban_id) REFERENCES phong_ban(id);
```

---

Nếu bạn cần phiên bản **PDF hoặc bảng in**, mình có thể format lại gọn hơn.