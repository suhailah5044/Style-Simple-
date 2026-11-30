import subprocess
# Footage penuh (50.8s) — tiada potongan, cuma tukar HEVC .mov -> H.264 mp4, warna asal BT.709
subprocess.run(["ffmpeg","-v","error","-y","-i","src.mov","-c:v","libx264","-crf","15","-preset","medium","-pix_fmt","yuv420p",
 "-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709","-c:a","aac","-b:a","192k","assets/footage.mp4"],check=True)
