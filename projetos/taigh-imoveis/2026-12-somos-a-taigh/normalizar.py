import json, re, subprocess, sys, os
base, pares = sys.argv[1], sys.argv[2:]
for i in range(0, len(pares), 2):
    aud, out = pares[i], pares[i+1]
    r = subprocess.run(["ffmpeg","-hide_banner","-i",aud,"-af","loudnorm=I=-14:TP=-1:LRA=9:print_format=json","-f","null","-"], capture_output=True, text=True)
    d = json.loads(re.search(r"\{[^{}]*\}", r.stderr, re.S).group(0))
    f = f"loudnorm=I=-14:TP=-1:LRA=9:measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true"
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",base,"-i",aud,"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","256k","-ar","48000","-af",f,"-shortest","-movflags","+faststart",out], check=True)
    m = subprocess.run(["ffmpeg","-nostats","-i",out,"-af","ebur128=peak=true","-f","null","-"], capture_output=True, text=True).stderr
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1]; P = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", m)[-1]
    dur = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out], capture_output=True, text=True).stdout.strip()
    print(f"{os.path.basename(out)}: {dur}s, {I} LUFS, pico {P} dBFS")
