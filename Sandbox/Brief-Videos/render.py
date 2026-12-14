"""Render an episode, or part of one.

python render.py episodes/<slug> OUT.mp4 [START END]
python render.py episodes/<slug> --mux VIDEO.mp4 OUT.mp4
"""
import os, subprocess, sys
from PIL import Image
import briefvideo as bv

REPO = os.path.abspath(os.path.join(bv.HERE, '..', '..'))


def render(ep, out, t0, t1):
    n = int(round((t1 - t0) * bv.FPS))
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                           '-s', f'{bv.W}x{bv.H}', '-r', str(bv.FPS), '-i', '-', '-c:v', 'libx264',
                           '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    end = ep['DURATION']
    for k in range(n):
        t = t0 + k / bv.FPS; fr = bv.frame_at(t)
        if t > end - 1.0:
            fr = Image.blend(fr, Image.new('RGB', (bv.W, bv.H)), bv.ease((t - (end - 1.0)) / 1.0))
        ff.stdin.write(fr.tobytes())
        if k % 900 == 0:
            print('frame', k, 'of', n, flush=True)
    ff.stdin.close(); ff.wait()
    print('done', out)


def mux(ep, video, out):
    end = ep['DURATION']
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', video, '-i', os.path.join(REPO, ep['AUDIO']),
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                    '-af', f'apad,afade=t=out:st={end - 4}:d=3', '-t', str(end), out], check=True)
    print('done', out)


if __name__ == '__main__':
    ep = bv.load_episode(sys.argv[1])
    if sys.argv[2] == '--mux':
        mux(ep, sys.argv[3], sys.argv[4])
    else:
        t0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
        t1 = float(sys.argv[4]) if len(sys.argv) > 4 else ep['DURATION']
        render(ep, sys.argv[2], t0, t1)
