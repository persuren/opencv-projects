import cv2
import numpy as np
import json
import os

# Görsel yolu (örnek: parking_lot.jpg)
IMAGE_PATH = "parking_area.png"
JSON_PATH = "parking_area_points.json"

# Seçilen alanlar
areas = []
current_points = []

def mouse_callback(event, x, y, flags, param):
    global current_points, areas

    if event == cv2.EVENT_LBUTTONDOWN:
        # Sol tık: Nokta ekle
        current_points.append((x, y))
        print(f"🟢 Point added: ({x}, {y})")

    elif event == cv2.EVENT_RBUTTONDOWN:
        # Sağ tık: Alanı tamamla
        if len(current_points) >= 3:
            areas.append(current_points.copy())
            print(f"✅ Area {len(areas)} saved with {len(current_points)} points.")
            current_points = []
        else:
            print("⚠️ En az 3 nokta seçmelisin (üçgen ya da daha fazla).")

def main():
    global current_points, areas

    # Görseli yükle
    img = cv2.imread(IMAGE_PATH)
    if img is None:
        print("❌ Görsel bulunamadı! Lütfen IMAGE_PATH'i kontrol et.")
        return

    cv2.namedWindow("Select Parking Areas")
    cv2.setMouseCallback("Select Parking Areas", mouse_callback)

    print("🟢 Sol tık: Nokta ekle | 🔴 Sağ tık: Alanı kaydet | 💾 S: JSON kaydet | ❌ Q: Çıkış")

    while True:
        temp = img.copy()

        # Tüm kaydedilen alanları çiz
        for area in areas:
            pts = np.array(area, np.int32)
            cv2.polylines(temp, [pts], isClosed=True, color=(0, 255, 0), thickness=2)
            for (x, y) in area:
                cv2.circle(temp, (x, y), 4, (0, 255, 0), -1)

        # Geçici (henüz tamamlanmamış) alanı çiz
        if len(current_points) > 0:
            pts = np.array(current_points, np.int32)
            cv2.polylines(temp, [pts], isClosed=False, color=(0, 0, 255), thickness=2)
            for (x, y) in current_points:
                cv2.circle(temp, (x, y), 4, (0, 0, 255), -1)

        cv2.imshow("Select Parking Areas", temp)

        key = cv2.waitKey(1) & 0xFF

        if key == ord("s"):
            # JSON dosyasına kaydet
            data = {"parking_areas": areas}
            with open(JSON_PATH, "w") as f:
                json.dump(data, f, indent=4)
            print(f"💾 Kaydedildi: {JSON_PATH}")

        elif key == ord("q"):
            print("🚪 Çıkılıyor...")
            break

    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
