"""python3 mix.py [voice.mp3]  -> out/HA_VSL_16x9.mp4 (without a voice file: SFX + music only, for preview)"""
import subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__)); o = lambda f: os.path.join(here, "out", f)
vid, vo = o("vsl_video_16x9.mp4"), (sys.argv[1] if len(sys.argv) > 1 else None)
if vo:
    fc = ("[1:a]aresample=44100,highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,equalizer=f=3500:t=q:w=1:g=2,asplit=2[vo][sc];"
          "[2:a]volume=-14dB[mu];[mu][sc]sidechaincompress=threshold=0.02:ratio=12:attack=20:release=350[duck];"
          "[3:a]volume=0dB[fx];[vo][duck][fx]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1:LRA=9[a]")
    ins = ["-i", vid, "-i", vo, "-i", o("music.wav"), "-i", o("sfx.wav")]; outf = o("HA_VSL_16x9.mp4")
else:
    fc = "[1:a]volume=-10dB[mu];[2:a]volume=0dB[fx];[mu][fx]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1[a]"
    ins = ["-i", vid, "-i", o("music.wav"), "-i", o("sfx.wav")]; outf = o("HA_VSL_16x9_no_voice.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "256k", "-t", "119.6", "-movflags", "+faststart", outf], check=True)
print("->", outf)
