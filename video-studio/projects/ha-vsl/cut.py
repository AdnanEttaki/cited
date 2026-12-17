"""python3 cut.py -> out/HA_VSL_16x9_final.mp4 : removes 102.0-105.65 (price FAQ) from the mixed VSL"""
import subprocess, os
here = os.path.dirname(os.path.abspath(__file__)); o = lambda f: os.path.join(here, "out", f)
A, B, END = 102.0, 105.65, 119.6
fc = (f"[0:v]trim=0:{A},setpts=PTS-STARTPTS[v0];[0:v]trim={B}:{END},setpts=PTS-STARTPTS[v1];"
      f"[0:a]atrim=0:{A},asetpts=PTS-STARTPTS,afade=t=out:st={A-0.03}:d=0.03[a0];"
      f"[0:a]atrim={B}:{END},asetpts=PTS-STARTPTS,afade=t=in:d=0.03[a1];"
      "[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", o("HA_VSL_16x9.mp4"), "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k",
                "-movflags", "+faststart", o("HA_VSL_16x9_final.mp4")], check=True)
print("->", o("HA_VSL_16x9_final.mp4"))
