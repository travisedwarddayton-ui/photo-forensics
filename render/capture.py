import time
from playwright.sync_api import sync_playwright

URL = "http://localhost:8021/render/forensic_board.html?norepeat=1"
VDIR = "/mnt/projects/dev/photo-forensics/out/vid"
DUR  = 75.0

with sync_playwright() as p:
    b = p.chromium.launch(args=["--force-color-profile=srgb","--disable-gpu-vsync"])
    ctx = b.new_context(viewport={"width":1920,"height":1080},
                        record_video_dir=VDIR,
                        record_video_size={"width":1920,"height":1080})
    pg = ctx.new_page()
    pg.goto(URL, wait_until="networkidle")
    time.sleep(DUR)
    path = pg.video.path()
    ctx.close()   # finalizes the webm
    b.close()
    print("RAW_VIDEO:", path)
