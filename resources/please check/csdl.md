=== GIẢI THÍCH CƠ SỞ DỮ LIỆU THEO KIỂU DEV (DÙNG OBJECT, KHÔNG HỌC THUẬT) ===

📌 RÀNG BUỘC TOÀN VẸN (RBTV):
→ Là "luật cứng" để quản lý dữ liệu đầu vào — không cho dữ liệu bậy vào hệ thống.
→ Triển khai bằng if/else, validation, hoặc constraint trong DB.

📌 PHỤ THUỘC HÀM (PTH):
→ Là quy tắc "biết A → chắc chắn biết B", giống như mối quan hệ trong hệ thống.
→ Giúp thiết kế cấu trúc dữ liệu gọn, tránh lưu lặp.

📌 BAO ĐÓNG CỦA MỘT THUỘC TÍNH:
→ "Biết A → với tới được những gì?" → liệt kê tất cả thuộc tính suy ra được từ A.

📌 BAO ĐÓNG CỦA MỘT TẬP THUỘC TÍNH:
→ "Biết A và B cùng lúc → với tới được những gì?" → suy luận theo chuỗi quy tắc.

──────────────────────────────────────────────

🔧 VÍ DỤ 1: HỆ THỐNG TÀI KHOẢN NGƯỜI DÙNG

// Quy tắc hệ thống (PTH)
rules = {
  "vaiTro": ["quyenTruyCap"],
  "khuVuc": ["maKhuVuc", "thueSuat"],
  "quyenTruyCap + maKhuVuc": ["menuHienThi"]
}

// 2 RBTV
1. vaiTro chỉ được là: "admin", "user", "guest"
2. khuVuc không được để trống

// Bao đóng của {vaiTro: "admin"}
{
  vaiTro: "admin",
  quyenTruyCap: "full"
}

// Bao đóng của {vaiTro: "admin", khuVuc: "HCM"}
{
  vaiTro: "admin",
  khuVuc: "HCM",
  quyenTruyCap: "full",
  maKhuVuc: "KV01",
  thueSuat: 0.1,
  menuHienThi: ["dashboard", "user_mgmt", "tax_config"]
}

──────────────────────────────────────────────

🔧 VÍ DỤ 2: HỆ THỐNG MÔ PHỎNG ĐỘNG CƠ XE

// Quy tắc hệ thống (PTH)
rules = {
  "loaiDongCo": ["loaiNhienLieu", "heThongLamMat"],
  "dungTichPin": ["tamHoatDong"],
  "loaiNhienLieu + tamHoatDong": ["thoiGianSacDay"],
  "heThongLamMat": ["congSuatToiDa"]
}

// 2 RBTV
1. dungTichPin phải > 0 và ≤ 200 (kWh)
2. loaiDongCo phải bắt đầu bằng "Electric_" hoặc "Gas_"

// Bao đóng của {loaiDongCo: "Electric_X1"}
{
  loaiDongCo: "Electric_X1",
  loaiNhienLieu: "electric",
  heThongLamMat: "liquid_cooling",
  congSuatToiDa: 350
}

// Bao đóng của {loaiDongCo: "Electric_X1", dungTichPin: 85}
{
  loaiDongCo: "Electric_X1",
  dungTichPin: 85,
  loaiNhienLieu: "electric",
  heThongLamMat: "liquid_cooling",
  congSuatToiDa: 350,
  tamHoatDong: 450,
  thoiGianSacDay: 8
}

──────────────────────────────────────────────
💡 TÓM LẠI (DEV STYLE):
- RBTV = luật kiểm tra đầu vào (dữ liệu phải "đàng hoàng").
- PTH (F) = quy tắc suy luận bạn định nghĩa.
- F⁺ = tất cả rule hợp lệ có thể suy ra từ F (thường không liệt kê hết).
- X⁺ = tất cả thuộc tính bạn "với tới được" từ X → dùng để kiểm tra F⁺, tìm khóa, v.v.
