# clt-video-web

Web responsive mô phỏng Định lí Giới hạn Trung tâm (FastAPI + video MP4 + Render).

## Chạy cục bộ
```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload
```
Mở http://127.0.0.1:8000 và http://127.0.0.1:8000/health

Video `static/video/clt_simulation.mp4` được tạo bằng `python make_video.py`
(cần thêm `pip install numpy matplotlib imageio-ffmpeg`).

## Render
New > Blueprint (đọc `render.yaml`) hoặc New > Web Service:
- Build: `pip install -r requirements.txt`
- Start: `uvicorn main:app --host 0.0.0.0 --port $PORT --proxy-headers --forwarded-allow-ips="*"`
