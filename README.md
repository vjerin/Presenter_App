# Presenter Remote

A cross-platform presentation remote built with FastAPI. Control slides from a phone, smartwatch, or any device that can send HTTP requests.

## Features

- Next / Previous slide controls
- Start slideshow
- End slideshow
- Black screen toggle (`B` key)
- Bearer token authentication
- Watch-friendly web UI
- Multi-file FastAPI structure
- Works on macOS and Windows

## How It Works

```text
Phone / Watch / Custom UI
        ↓ HTTP POST
FastAPI Server on Laptop
        ↓ Keyboard Events
PowerPoint / Keynote / Google Slides / PDF Viewer
```

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install fastapi uvicorn jinja2 pynput
```

## Run the Server

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Open Remote UI

On your phone or watch browser:

```text
http://YOUR_LAPTOP_IP:8000/?token=YOUR_TOKEN
```

Example:

```text
http://192.168.1.13:8000/?token=19990712
```

## For Smartwatch

Use an app like [HTTP Buttons](https://github.com/giovaboy/ZeppOS-HTTP-Buttons) to call APIs corresponding to different buttons.

## Authentication

Requests use Bearer authentication.

Example header:

```text
Authorization: Bearer YOUR_TOKEN
```

Set your token in:

```text
app/config.py
```

## API Endpoints

### Health Check

```http
GET /health
```

### Commands

```http
POST /api/command/next
POST /api/command/previous
POST /api/command/start
POST /api/command/end
POST /api/command/black
```

### Example cURL

```bash
curl -X POST http://192.168.1.13:8000/api/command/next \
-H "Authorization: Bearer 19990712"
```

## Supported Presentation Apps

- Microsoft PowerPoint
- Apple Keynote
- Google Slides (fullscreen)
- PDF viewers using arrow keys
- Any app that responds to keyboard shortcuts

## Notes for macOS

Grant Accessibility permissions to Terminal / Python:

- System Settings
- Privacy & Security
- Accessibility

Without this, simulated keypresses may not work.

## Notes for Windows

Allow Python or terminal through Windows Firewall if mobile devices cannot connect.

## Custom UI Integration

Your smartwatch / mobile UI can send HTTP requests directly to the API using Bearer auth.

## Security Recommendations

- Change the default token
- Use only on trusted local networks
- Disable server when not presenting
- Consider VPN for remote access

## Future Ideas

- Swipe gestures
- QR code pairing
- Speaker notes sync
- Timer / vibration alerts
- WebSocket low-latency mode
- Native desktop tray app

## License

Use freely for personal and educational projects.

