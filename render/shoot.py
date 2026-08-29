import sys, time
from playwright.sync_api import sync_playwright

URL = "http://localhost:8021/render/forensic_board.html"
# (label, seconds-after-load to grab)
SHOTS = [
    ("a0_open",   1.5),
    ("a1_grid",   9.5),
    ("a2_meta",  18.0),
    ("a3_time",  27.5),
    ("a4_map",   36.0),
    ("a5_enh",   46.5),
    ("a6_reveal",53.0),
    ("a7_prof",  64.0),
]
out = "/mnt/projects/dev/photo-forensics/out"
with sync_playwright() as p:
    b = p.chromium.launch(args=["--force-color-profile=srgb"])
    pg = b.new_page(viewport={"width":1920,"height":1080}, device_scale_factor=1)
    pg.goto(URL, wait_until="networkidle")
    t0 = time.time()
    for name, when in SHOTS:
        dt = when - (time.time()-t0)
        if dt > 0: time.sleep(dt)
        pg.screenshot(path=f"{out}/shot_{name}.png")
        print("shot", name)
    b.close()
print("done")
