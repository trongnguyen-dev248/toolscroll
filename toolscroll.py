import time
import pyautogui
from pynput import keyboard

pyautogui.FAILSAFE = False

running = False
should_exit = False


def on_press(key):
    global running, should_exit
    if key == keyboard.Key.esc:
        should_exit = True
        print("\n[THOÁT] Đã tắt hẳn tool.")
        return False
    try:
        if key.char and key.char.lower() == "s":
            if not running:
                running = True
                print("\n[ĐANG CHẠY] Bắt đầu tự động cuộn trang...")
        elif key.char and key.char.lower() == "c":
            if running:
                running = False
                print("\n[TẠM DỪNG] Đã ngừng cuộn. Bấm 's' để chạy tiếp hoặc 'ESC' để thoát.")
    except AttributeError:
        pass


def main():
    global running, should_exit
    while True:
        try:
            interval = float(input("Nhập số giây mỗi lần cuộn (ví dụ 1 hoặc 1.5): "))
            if interval > 0:
                break
            print("Vui lòng nhập số lớn hơn 0.")
        except ValueError:
            print("Vui lòng nhập số hợp lệ.")

    print("\nTool đang ở trạng thái CHỜ (chưa chạy):")
    print("- Bấm 's' trên bàn phím để CHẠY")
    print("- Bấm 'c' trên bàn phím để NGỪNG")
    print("- Bấm 'ESC' để TẮT HẲN tool")

    listener = keyboard.Listener(on_press=on_press)
    listener.start()

    scroll_amount = -100 # Số lượng cuộn (âm để cuộn xuống, dương để cuộn lên)

    try:
        while not should_exit:
            if running:
                pyautogui.scroll(scroll_amount)
                elapsed = 0.0
                step = 0.05
                while elapsed < interval and running and not should_exit:
                    time.sleep(step)
                    elapsed += step
            else:
                time.sleep(0.05)
    except KeyboardInterrupt:
        pass
    finally:
        listener.stop()


if __name__ == "__main__":
    main()