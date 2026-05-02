# 📱 Remote-PC-Web (Still in Progress 🛠️)

An adaptive, web-based remote control suite that turns your smartphone into a professional command center for your PC. Designed for developers, gamers, and students who want to bridge the gap between their mobile devices and their workstation.

---

## 🚀 What I've Done So Far
- [x] **Secure Login System:** Created a "Security Gate" with session-based authentication to prevent unauthorized access.
- [x] **mDNS Discovery:** Implemented `pcremote.local` logic so the app is reachable without typing manual IP addresses.
- [x] **Context Modes:** Built "Gaming" and "Dev" modes that launch specific desktop apps (Discord, Steam, VS Code) and Spotify playlists simultaneously.
- [x] **Smart Status:** Real-time monitoring of PC Battery life and CPU usage directly on the mobile interface.
- [x] **Remote Input Bridge:** Developed a low-lag Touchpad for mouse control and a remote typing feature to send text from phone to PC.
- [x] **Screen View:** Added a "Spy" feature that takes a high-speed screenshot of the PC and displays it on the phone.
- [x] **PWA Integration:** Configured the platform as a Progressive Web App for a "Native" iOS/Android feel (standalone window, home screen icon).

---

## 🗺️ Future Roadmap (Upcoming Features)
- [ ] **Haptic Feedback:** Adding vibration triggers for button presses to simulate a physical remote.
- [ ] **Live Tunneling:** Integrating secure public URLs (via ngrok/Cloudflare) so the app works outside the local Wi-Fi.
- [ ] **Custom Macros:** Allowing users to record their own sequence of keyboard/mouse actions.
- [ ] **Wake-on-LAN:** The ability to wake the computer from sleep mode via a "Magic Packet" from the phone.
- [ ] **File Bridge:** A one-tap button to send files or photos from the phone to the PC desktop.

---

## 🛠️ Technology Stack
* **Backend:** Python / Flask
* **Automation:** PyAutoGUI, PSUtil, Pillow
* **Frontend:** HTML5, CSS3 (Mobile-First), JavaScript
* **Networking:** Zeroconf (mDNS)
* **Mobile Experience:** PWA (Progressive Web App)

---
*Developed with a focus on productivity and automation.*