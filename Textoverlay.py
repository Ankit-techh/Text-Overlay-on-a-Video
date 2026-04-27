import random
from moviepy import *
from IPython.display import Video
video = VideoFileClip(MrBeanWaitingmeme.mp4)
W, H = video.size

ribbon_h = 80
ribbon_bg = ColorClip(size=(W, ribbon_h),color=(139, 0, 0)).with_opacity(0.7)

text = (TextClip(text="python assignment 0",font_size=36,color="white",method="caption",size=(400,60)).with_position((300, 5)))
tr = []
Duration = video.duration
pd = 0.7
pi = 1.0
start = 1
while start < Duration:
    x = random.randint(50,W-250)
    y = random.randint(50,H-250)
    text2 = (TextClip(text="LIFE NOWADAYS",font_size=40,color="red",method="caption",size=(400,60)).with_start(start).with_duration(pd).with_position((x,y)))
    tr.append(text2)
    start += pi
ribbon_block = (CompositeVideoClip([ribbon_bg, text], size=(W, ribbon_h)))

ribbon_block = (ribbon_block.with_start(2).with_position([0,H - ribbon_h]))

final = (CompositeVideoClip([video, ribbon_block, *tr], size=video.size).with_duration(video.duration))
final.write_videofile("output.mp4", fps=video.fps)
Video("output.mp4", width=500)
