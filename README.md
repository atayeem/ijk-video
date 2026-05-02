# ijk video
For this video: https://www.youtube.com/watch?v=pgXBWCnNHD0

I recreated the ijk music video (only partially) in manim. After setting up the venv for uv, run
```
manim -qh main.py -a
```
Then run
```
ffmpeg -y -safe 0 -f concat -i concatlist.txt -c copy concat_silent.mp4;
```

For information about setting up manim: https://docs.manim.community/en/stable/installation.html

There are a few mistakes and omissions in the video, so some post-processing is necessary. The other Python files are unrelated.
