import sys,time,json,subprocess
from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,"-m","http.server","8766"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
mode=sys.argv[1]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--no-sandbox"])
    pg=b.new_page(viewport={"width":720,"height":1280});errs=[]
    pg.on("console",lambda m:errs.append(m.text) if m.type in("error","warning") else None);pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("http://localhost:8766/index.html");
    try: pg.wait_for_function("window.READY===true",timeout=20000)
    except Exception as e: print("ERR",errs);raise
    if mode=="mids":
      ts=pg.evaluate("SHOTS");print(len(ts)-1,"shots",errs[:3])
      from PIL import Image; import io
      ims=[]
      for a,b in zip(ts,ts[1:]):
        for f in ([0.5] if len(sys.argv)<3 else [0.08,0.92]):
          pg.evaluate(f"draw({a+(b-a)*f})");ims.append(Image.open(io.BytesIO(pg.screenshot(type="jpeg",quality=85))).resize((300,534)))
      per=10
      for k in range(0,len(ims),per):
        sh=Image.new('RGB',(300*per,534))
        for i,im in enumerate(ims[k:k+per]): sh.paste(im,(i*300,0))
        sh.save(f"mid_{k//per}.jpg",quality=82)
    elif mode=="stills":
      for t in sys.argv[2:]:
        pg.evaluate(f"draw({t})");pg.screenshot(path=f"still_{t}.jpg",type="jpeg",quality=85)
      print(errs[:5])
    else:
      tot=pg.evaluate("TOTAL");n=int(tot*30);t0=time.time()
      ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-framerate","30","-c:v","mjpeg","-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-vf","scale=1080:1920:flags=lanczos","video.tmp.mp4"],stdin=subprocess.PIPE)
      for f in range(n):
        pg.evaluate(f"draw({f/30})");ff.stdin.write(pg.screenshot(type="jpeg",quality=92))
        if f%150==0: print(f,n,round(time.time()-t0),flush=True)
      ff.stdin.close();print("ff",ff.wait())
    b.close()
finally: srv.terminate()
