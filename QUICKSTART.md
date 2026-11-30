# QUICKSTART: Đưa trang C-Inspect AI lên GitHub Pages

## Chỉ cần MỘT dòng lệnh

1. Trong VS Code chọn **File → Open Folder** và mở thư mục dự án (thư mục có `index.html`).
2. Mở terminal: menu **Terminal → New Terminal**.
3. Copy dòng dưới đây, dán vào terminal, nhấn **Enter**:

```
python3 scripts/deploy.py
```

> Trên Windows, nếu `python3` không chạy thì dùng `python scripts/deploy.py`.

Lệnh này chạy file [scripts/deploy.py](scripts/deploy.py) và tự làm hết:

1. Kiểm tra Git và GitHub CLI (thiếu thì tự cài trên Windows)
2. Đăng nhập GitHub (nếu chưa đăng nhập)
3. Khai báo tên/email cho Git (nếu chưa có)
4. Điền địa chỉ trang web vào `index.html` (cho ảnh xem trước khi chia sẻ link)
5. Tạo repo `poultryguard-ai` trên GitHub và đẩy code lên
6. Bật GitHub Pages, chờ trang lên và tự mở trang trên trình duyệt

Lệnh **không cần cài thêm thư viện Python nào**. Chạy lại **không gây hại**: bước nào đã xong sẽ được bỏ qua.

### Trong lúc chạy, bạn chỉ cần làm (nếu được hỏi)

- **Đăng nhập GitHub:** copy mã 8 ký tự hiện trong terminal → nhấn Enter → trình duyệt mở ra → dán mã → **Authorize**. Nếu trình duyệt không tự mở (thường gặp trên WSL/Linux), tự mở https://github.com/login/device rồi dán mã.
- **Tên / email:** gõ tên và email (email bạn dùng cho GitHub) rồi nhấn Enter. Chỉ hỏi lần đầu.

Kết quả thành công: dòng `XONG! Trang web: https://<tên-bạn>.github.io/poultryguard-ai/`. **Địa chỉ này là địa chỉ để bạn tạo mã QR.**

---

## Cập nhật nội dung sau này

Sửa `index.html`, rồi **chạy lại đúng dòng lệnh ở trên**. Lệnh sẽ tự commit, đẩy lên GitHub và chờ trang cập nhật.

✅ **Địa chỉ trang web KHÔNG đổi khi cập nhật nội dung**, nên mã QR đã in trên poster vẫn hoạt động. Địa chỉ chỉ đổi nếu đổi tên repo hoặc đổi tài khoản GitHub.

---

## Thêm ảnh bệnh tích thật vào sơ đồ workflow

Sơ đồ ở mục **Technical Framework** có 6 ô ảnh thật. Hai ô vết bầm đã có ảnh; muốn thay bằng ảnh gà thịt thì chép đè file cùng tên (nhớ sửa dòng ghi nguồn dưới sơ đồ trong `index.html`). Chỉ cần chép ảnh (định dạng **.jpg**) vào thư mục `assets/photos/lesions/` với **đúng tên file** dưới đây, không phải sửa code:

| Tên file | Ô hiển thị |
|---|---|
| `bruising.jpg` | Model 1: Bruising (breast), **đã có** ảnh thân thịt gà tây (CC BY 4.0) |
| `fecal.jpg` | Model 1: Fecal contamination, **đã có** ảnh thí nghiệm (Sensors 2019, CC BY 4.0) |
| `bile.jpg` | Model 1: Bile contamination (nhiễm mật) |
| `bruising-leg.jpg` | Model 1: Bruising (leg), **đã có** ảnh thân thịt gà tây (CC BY 4.0) |
| `carcass-normal.jpg` | Model 2: Whole carcass, **đã có** (Animals 2026, CC BY 4.0) |
| `carcass-abnormal.jpg` | Model 2: Abnormal colour (breast congestion), **đã có** (Foods 2024, CC BY 4.0) |

Ô nào chưa có ảnh sẽ tự hiện khung "Real photo to be added". Chép xong thì chạy lại lệnh deploy.

⚠️ Chỉ dùng ảnh **được phép đăng** (ảnh của thầy, ảnh tự chụp, hoặc ảnh có giấy phép cho dùng lại) và che mặt người, tên cơ sở nếu có. Nên giữ ảnh ngang (tỉ lệ khoảng 4:3), rộng khoảng 800–1200 px.

---

## Danh sách kiểm tra cuối cùng

- [ ] Mở trang web trên **điện thoại**, kiểm tra hiển thị và bấm thử thanh menu.
- [ ] Tạo mã QR trỏ tới đúng địa chỉ trang web, quét thử bằng **2 điện thoại khác nhau**.
- [ ] Khi in poster, mã QR rộng **ít nhất 2,5–3 cm**.
- [ ] Kiểm tra lại tên tác giả và email trong phần Team & Contact.

---

## Lỗi thường gặp

| Lỗi | Cách xử lý |
|---|---|
| *can't open file ... scripts/deploy.py* | Terminal không ở thư mục dự án. Chọn **File → Open Folder**, mở thư mục có `index.html`, rồi mở terminal mới. |
| `python3`: *command not found* | Máy chưa có Python. Ubuntu/WSL: `sudo apt install -y python3`. Windows: cài từ https://www.python.org/downloads/ (tick **Add python.exe to PATH**). |
| *Thiếu git hoặc gh* (Ubuntu/WSL) | `sudo apt install -y git`; cài `gh` theo https://github.com/cli/cli/blob/trunk/docs/install_linux.md, rồi chạy lại lệnh. |
| Đẩy code thất bại / lỗi xác thực | Chạy `gh auth login`, rồi chạy lại lệnh. |
| Mở trang bị **404** | Đợi thêm 2 phút rồi tải lại. Kiểm tra repo là **Public**. |
