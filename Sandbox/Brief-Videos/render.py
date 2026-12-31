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


def soundtrack(ep, folder):
    """ffmpeg inputs and a filter giving [snd]: the brief's recording, with each patch
    (file, start, length, end) taking the place of the recording from start to end."""
    patches = ep.get('AUDIO_PATCHES', [])
    inputs = ['-i', os.path.join(REPO, ep['AUDIO'])]
    spans, at = [], 0.0
    for name, start, length, end in patches:
        if start > at:
            spans.append(('rec', at, start))
        inputs += ['-i', os.path.join(folder, 'audio', name)]
        spans.append(('patch', len(inputs) // 2, length, end - start))
        at = end
    spans.append(('rec', at, None))
    recs = [k for k, sp in enumerate(spans) if sp[0] == 'rec']
    filters = [f"[1:a]aresample=44100,asplit={len(recs)}{''.join(f'[r{k}]' for k in recs)}"]
    for k, sp in enumerate(spans):
        if sp[0] == 'rec':
            trim = f'atrim=start={sp[1]}' + (f':end={sp[2]}' if sp[2] is not None else '')
            filters.append(f'[r{k}]{trim},asetpts=N/SR/TB[s{k}]')
        else:
            filters.append(f'[{sp[1]}:a]atrim=0:{sp[2]},aresample=44100,asetpts=N/SR/TB,apad=whole_dur={sp[3]}[s{k}]')
    filters.append(f"{''.join(f'[s{k}]' for k in range(len(spans)))}concat=n={len(spans)}:v=0:a=1,"
                   'aformat=channel_layouts=mono[snd]')
    return inputs, ';'.join(filters)


def mux(ep, folder, video, out):
    end = ep['DURATION']
    inputs, graph = soundtrack(ep, folder)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', video, *inputs,
                    '-filter_complex', f'{graph};[snd]apad,afade=t=out:st={end - 4}:d=3[a]',
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(end), out],
                   check=True)
    print('done', out)


if __name__ == '__main__':
    ep = bv.load_episode(sys.argv[1])
    if sys.argv[2] == '--mux':
        mux(ep, sys.argv[1], sys.argv[3], sys.argv[4])
    else:
        t0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
        t1 = float(sys.argv[4]) if len(sys.argv) > 4 else ep['DURATION']
        render(ep, sys.argv[2], t0, t1)
