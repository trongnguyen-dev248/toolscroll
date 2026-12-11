<div align="center">

# 🖱️ Auto Scroll Tool

**A lightweight, keyboard-controlled automatic page scrolling utility built with Python.**  
*Công cụ tự động cuộn trang gọn nhẹ, điều khiển trực tiếp bằng phím tắt viết bằng Python.*

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-Automation-2EA44F?style=for-the-badge)
![Pynput](https://img.shields.io/badge/Pynput-Hotkey%20Listener-orange?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey?style=for-the-badge)

[🇺🇸 English](#-english) • [🇻🇳 Tiếng Việt](#-tiếng-việt)

</div>

---

## 🇺🇸 English

### ✨ Features
* **Custom Scroll Interval:** Set your preferred delay (in seconds) between each scroll step.
* **Standby Mode on Launch:** Enters a safe waiting state after entering the interval — never scrolls unexpectedly.
* **Instant Global Hotkeys:** Start, pause, or terminate the tool immediately from any active window.
* **Zero Lag Response:** Uses micro-sleep intervals (`0.05s`) so pause and exit keys react instantaneously.

### 📦 Prerequisites & Installation
1. **Install Python 3.8 or higher:** Download from [python.org](https://www.python.org/downloads/) (check **"Add Python to PATH"** during installation on Windows).
2. **Clone the repository:**
   ```bash
   git clone [https://github.com/trongnguyen-dev248/toolscroll.git](https://github.com/trongnguyen-dev248/toolscroll.git)
   cd toolscroll
   ```
3. **Install required libraries:**
   ```bash
   pip install -r requirements.txt
   ```

### 🚀 Usage & Hotkeys
Run the script in your terminal:
```bash
python toolscroll.py
```
1. Enter the number of seconds between each scroll (e.g., `1` or `1.5`) and press **Enter**.
2. Switch to your browser or document window and control the tool using the hotkeys below:

| Key | Action | Description |
| :---: | :--- | :--- |
| **`s`** | **Start / Resume** | Begins automatic scrolling at your configured interval |
| **`c`** | **Pause** | Stops scrolling immediately and returns to standby mode |
| **`ESC`** | **Exit** | Completely terminates the program |

### ⚙️ Customization
To adjust how far the page moves on each scroll tick, edit `scroll_amount` in `toolscroll.py` (use `-150` for shorter scrolls or `-400` for longer scrolls):
```python
scroll_amount = -250
```

---

## 🇻🇳 Tiếng Việt

### ✨ Tính năng nổi bật
* **Tùy chỉnh nhịp cuộn:** Nhập số giây nghỉ giữa mỗi lần cuộn (hỗ trợ cả số thập phân như `0.5`, `1.5`).
* **Trạng thái chờ an toàn:** Sau khi nhập số giây và bấm Enter, tool giữ trạng thái chờ để bạn kịp chuyển sang cửa sổ trình duyệt/tài liệu.
* **Điều khiển phím tắt toàn cục:** Bật, tạm dừng hoặc tắt hẳn tool ở bất kỳ cửa sổ nào mà không cần quay lại terminal.
* **Phản hồi tức thì:** Chia nhỏ chu kỳ chờ (`0.05s`) giúp phím tạm dừng và thoát có tác dụng ngay lập tức.

### 📦 Yêu cầu & Cài đặt
1. **Cài đặt Python (từ bản 3.8 trở lên):** Tải tại [python.org](https://www.python.org/downloads/) (nhớ tick chọn **"Add Python to PATH"** khi cài trên Windows).
2. **Tải mã nguồn về máy:**
   ```bash
   git clone [https://github.com/trongnguyen-dev248/toolscroll.git](https://github.com/trongnguyen-dev248/toolscroll.git)
   cd toolscroll
   ```
3. **Cài đặt thư viện cần thiết:**
   ```bash
   pip install -r requirements.txt
   ```

### 🚀 Hướng dẫn sử dụng & Phím tắt
Khởi chạy tool bằng lệnh:
```bash
python toolscroll.py
```
1. Nhập số giây cho mỗi lần cuộn (ví dụ `1` hoặc `1.5`) rồi nhấn **Enter**.
2. Mở trang web hoặc tài liệu cần đọc và điều khiển bằng các phím sau:

| Phím | Chức năng | Mô tả |
| :---: | :--- | :--- |
| **`s`** | **Chạy / Tiếp tục** | Bắt đầu tự động cuộn trang theo số giây đã nhập |
| **`c`** | **Tạm dừng** | Ngừng cuộn ngay lập tức và đưa tool về trạng thái chờ |
| **`ESC`** | **Thoát hẳn** | Tắt hoàn toàn chương trình |

### ⚙️ Tùy chỉnh độ dài mỗi lần cuộn
Mở file `toolscroll.py` và thay đổi giá trị biến `scroll_amount` theo nhu cầu (giảm xuống `-150` để cuộn ít hơn, tăng lên `-400` để cuộn nhiều hơn):
```python
scroll_amount = -250
```