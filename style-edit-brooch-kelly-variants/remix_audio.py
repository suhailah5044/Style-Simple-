# python3 remix_audio.py <versi> <video_render.mp4> <out.mp4>
# Mix semula audio (footage + SFX ikut index.html) tanpa render semula visual.
import sys, re, os, subprocess
v, vid, out = sys.argv[1:4]
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), v)
html = open(os.path.join(d, "index.html")).read()
tags = re.findall(r'<audio id="[^"]+" src="([^"]+)" data-start="([\d.]+)" data-duration="([\d.]+)" data-volume="([\d.]+)"', html)
inp = ["-i", vid, "-i", os.path.join(d, "assets", "footage.mp4")]
fc = []
for n, (src, st, du, vol) in enumerate(tags):
    inp += ["-i", os.path.join(d, src)]
    ms = int(float(st) * 1000)
    fc.append(f"[{n+2}:a]atrim=0:{du},volume={vol},aformat=sample_rates=48000:channel_layouts=stereo,adelay={ms}|{ms}[s{n}]")
fc.append("[1:a]aformat=sample_rates=48000:channel_layouts=stereo[m]")
fc.append("[m]" + "".join(f"[s{n}]" for n in range(len(tags))) + f"amix=inputs={len(tags)+1}:normalize=0:duration=first[a]")
subprocess.run(["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
print(out, len(tags), "sfx")
