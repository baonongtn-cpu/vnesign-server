from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        # data là list các frame landmark từ Android gửi lên
        # Ví dụ: [[{"x": 0.5, "y": 0.3}, ...], ...]

        # --- Đây là chỗ bạn đặt model nhận diện ký hiệu ---
        # Hiện tại trả về dummy để test kết nối trước
        prediction = process_landmarks(data)

        return jsonify({"prediction": prediction})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

def process_landmarks(frames):
    # TODO: Thay bằng model thật của bạn sau
    # Hiện tại: đếm số frame nhận được, trả về chữ test
    if not frames:
        return ""
    return "XIN CHÀO"  # dummy result để test

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)