from flask import Flask, render_template
import os

# ================== BASE PATH ==================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Templates folder
TEMPLATE_DIR = os.path.join(BASE_DIR, "templates")

# Static folder
STATIC_DIR = os.path.join(BASE_DIR, "static")

# ================== FLASK APP ==================
app = Flask(__name__, template_folder=TEMPLATE_DIR)

# ================== ROUTE ==================
@app.route("/")
def home():

    # 📝 Load logs
    log_path = os.path.join(BASE_DIR, "log.txt")
    if os.path.exists(log_path):
        with open(log_path, "r") as f:
            logs = f.readlines()
    else:
        logs = []

    # 🔥 Count drowsy events
    drowsy_count = sum(1 for log in logs if "Drowsiness" in log)

    # 📸 Load images
    if os.path.exists(STATIC_DIR):
        images = [img for img in os.listdir(STATIC_DIR) if img.endswith(".jpg")]
    else:
        images = []

    # 🔴 Load status
    status_path = os.path.join(BASE_DIR, "status.txt")
    if os.path.exists(status_path):
        with open(status_path, "r") as f:
            status = f.read()
    else:
        status = "Unknown"

    return render_template(
        "index.html",
        logs=logs,
        images=images,
        status=status,
        drowsy_count=drowsy_count
    )

# ================== RUN ==================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)