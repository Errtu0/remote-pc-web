import os
import subprocess
import pyautogui
import socket
import psutil  # New: For battery and CPU info
from PIL import ImageGrab
import io
from flask import Flask, render_template, request, session, redirect, url_for, send_file
from zeroconf import ServiceInfo, Zeroconf


app = Flask(__name__)
app.secret_key = "ASDA" # Change this to any random string

PASSWORD = "1234" # Set your app password here

@app.before_request
def require_login():
    # Allow access to login page and static files without being logged in
    allowed_routes = ['login', 'static']
    if 'logged_in' not in session and request.endpoint not in allowed_routes:
        return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        if request.form.get('password') == PASSWORD:
            session['logged_in'] = True
            return redirect(url_for('index'))
    return render_template('login.html')

# --- UTILS ---
def get_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    finally:
        s.close()
    return ip

def start_discovery():
    local_ip = get_ip()
    zeroconf = Zeroconf()
    info = ServiceInfo(
        "_http._tcp.local.",
        "pcremote._http._tcp.local.",
        addresses=[socket.inet_aton(local_ip)],
        port=5000,
        server="pcremote.local.",
    )
    zeroconf.register_service(info)
    return zeroconf

# --- ROUTES ---

@app.route('/')
def index():
    return render_template('index.html')

# New: Status route to send battery/CPU info to iPhone
@app.route('/status')
def get_status():
    battery = psutil.sensors_battery()
    cpu = psutil.cpu_percent(interval=None)
    percent = battery.percent if battery else "N/A"
    plugged = "🔌" if battery and battery.power_plugged else "🔋"
    return {"battery": f"{percent}% {plugged}", "cpu": f"{cpu}%"}

# New: Route to type text from phone to PC
@app.route('/action/type', methods=['POST'])
def remote_type():
    text = request.json.get('text', '')
    if text:
        pyautogui.write(text)
    return "OK"

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('login'))

@app.route('/mode/gaming')
def gaming():
    path = os.path.expanduser("~") + r"\AppData\Local\Discord\Update.exe --processStart Discord.exe"
    subprocess.Popen(path, shell=True)
    os.startfile("steam://open/main")
    return "Gaming Mode On"

@app.route('/mode/dev')
def dev():
    subprocess.Popen(["code"], shell=True)
    os.startfile("spotify:playlist:37i9dQZF1DWWQRvui9Df7X")
    return "Dev Mode On"

@app.route('/action/lock')
def lock_pc():
    os.system("rundll32.exe user32.dll,LockWorkStation")
    return "Locked"

@app.route('/mouse/move')
def mouse_move():
    dx = int(request.args.get('dx', 0))
    dy = int(request.args.get('dy', 0))
    # Move mouse relative to current position
    pyautogui.move(dx, dy)
    return "OK"

@app.route('/mouse/click')
def mouse_click():
    pyautogui.click()
    return "OK"

@app.route('/action/screenshot')
def screenshot():
    # Capture the screen
    screen = ImageGrab.grab()
    # Save it to a "virtual file" in RAM so it's fast
    img_io = io.BytesIO()
    screen.save(img_io, 'JPEG', quality=30) # Lower quality = Faster speed
    img_io.seek(0)
    return send_file(img_io, mimetype='image/jpeg')

@app.route('/action/mute')
def mute_pc():
    pyautogui.press('volumemute')
    return "Muted"

@app.route('/action/vol_up')
def vol_up():
    pyautogui.press('volumeup')
    return "Up"

@app.route('/action/vol_down')
def vol_down():
    pyautogui.press('volumedown')
    return "Down"

if __name__ == '__main__':
    zc = start_discovery()
    try:
        app.run(host='0.0.0.0', port=5000)
    finally:
        zc.close()