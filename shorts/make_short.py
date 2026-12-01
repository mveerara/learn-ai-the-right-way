"""Cut a vertical YouTube Short (1080x1920) from a rendered 16:9 lesson video.

Layout: brand-green background, big hook title on top, the lesson clip in the middle,
course line underneath, and a 3-second end card pointing to the full lesson.
"""
import subprocess, sys, json, textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
GREEN = (10, 78, 76)
TEAL = (15, 124, 119)
GOLD = (232, 163, 58)
WHITE = (255, 255, 255)
MINT = (221, 240, 238)
F = '/usr/share/fonts/opentype/inter/Inter-'
VID_Y = 700                     # top of the 1080x608 clip
VID_H = 608


def font(weight, size):
    return ImageFont.truetype(F + weight + '.otf', size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines


def centered(draw, y, lines, fnt, fill, gap=12):
    for ln in lines:
        w = draw.textlength(ln, font=fnt)
        draw.text(((W - w) / 2, y), ln, font=fnt, fill=fill)
        y += fnt.size + gap
    return y


def overlay(hook, kicker, path):
    im = Image.new('RGBA', (W, H), GREEN + (255,))
    d = ImageDraw.Draw(im)
    # brand line
    centered(d, 120, ['Learn AI the Right Way'], font('SemiBold', 40), MINT)
    d.rectangle([W / 2 - 60, 180, W / 2 + 60, 186], fill=GOLD)
    # hook
    hf = font('Bold', 84)
    lines = wrap(d, hook, hf, W - 140)
    y = 260 + max(0, (3 - len(lines))) * 48
    centered(d, y, lines, hf, WHITE, gap=16)
    # clip frame
    d.rectangle([0, VID_Y - 8, W, VID_Y + VID_H + 8], fill=TEAL)
    im.paste((0, 0, 0, 0), (0, VID_Y, W, VID_Y + VID_H))
    # under the clip
    y = VID_Y + VID_H + 70
    y = centered(d, y, wrap(d, kicker, font('SemiBold', 50), W - 160), font('SemiBold', 50), GOLD, gap=10)
    y = centered(d, y + 40, ['Free beginner course', 'Full lesson + quiz on the channel'], font('Medium', 42), MINT, gap=14)
    im.save(path)


def endcard(lesson_line, path):
    im = Image.new('RGB', (W, H), GREEN)
    d = ImageDraw.Draw(im)
    y = 620
    y = centered(d, y, ['Learn AI', 'the Right Way'], font('Bold', 110), WHITE, gap=10)
    d.rectangle([W / 2 - 80, y + 30, W / 2 + 80, y + 38], fill=GOLD)
    y = centered(d, y + 90, wrap(d, lesson_line, font('SemiBold', 54), W - 160), font('SemiBold', 54), GOLD)
    centered(d, y + 50, ['Free course for complete beginners', 'Watch the full lesson on the channel'], font('Medium', 44), MINT, gap=16)
    im.save(path)


def make(spec):
    o = spec['out']
    overlay(spec['hook'], spec['kicker'], o + '_ov.png')
    endcard(spec['lesson'], o + '_end.png')
    dur = spec['end'] - spec['start']
    fc = (
        f"[0:v]scale={W}:{VID_H}:flags=lanczos,setsar=1[clip];"
        f"color=c=#{GREEN[0]:02x}{GREEN[1]:02x}{GREEN[2]:02x}:s={W}x{H}:r=30:d={dur}[bg];"
        f"[bg][clip]overlay=0:{VID_Y}[a];[a][1:v]overlay=0:0,format=yuv420p,fps=30[main];"
        f"[2:v]scale={W}:{H},setsar=1,format=yuv420p,fps=30[end];"
        f"[0:a]afade=t=in:d=0.3,afade=t=out:st={dur - 0.5}:d=0.5,aresample=44100[am];"
        f"anullsrc=r=44100:cl=stereo,atrim=0:3[ae];"
        f"[main][am][end][ae]concat=n=2:v=1:a=1[v][au]"
    )
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(spec['start']), '-t', str(dur), '-i', spec['src'],
           '-loop', '1', '-t', str(dur), '-i', o + '_ov.png',
           '-loop', '1', '-t', '3', '-i', o + '_end.png',
           '-filter_complex', fc, '-map', '[v]', '-map', '[au]',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-c:a', 'aac', '-b:a', '160k',
           '-movflags', '+faststart', o + '.mp4']
    subprocess.run(cmd, check=True)
    return o + '.mp4'


if __name__ == '__main__':
    for s in json.load(open(sys.argv[1])):
        print(make(s))
