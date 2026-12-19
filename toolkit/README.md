# Back on Me · 剪辑工具包

[下载工具包](https://github.com/Lee-study154/back-on-me/raw/refs/heads/codex/release/toolkit/Back-on-Me-Tools.zip)，解压后先打开 `back-on-me/examples/swarm.html`。按空格暂停，用方向键逐拍看鼠标怎样把素材拖进时间线。示例不联网，也不需要安装软件。

## 用其中一种风格

将 `back-on-me` 文件夹放入自己的 Codex 技能目录，在新会话里输入「$back-on-me 只用 06，拿一段采访做九格转场」。八张风格卡、转场说明与工具手册都在这个文件夹内。

## 用自己的音乐排拍点

在解压目录用 Python 3.9 或以上版本执行。把 128 换成你的 BPM，第一记鼓点离片头有多远就填多少秒。

```sh
python3 back-on-me/scripts/cue.py cutout --bpm 128 --start 0.25 -o beats.csv
```

## 重绘二十站地图

`transit-tool-cards` 是单独的布局技能。使用内置机位生成五张静帧需要 macOS 字体、NumPy、OpenCV 和 Pillow。机位调整方法见其中的 SKILL.md。

```sh
python3 -B transit-tool-cards/scripts/render.py --output map-frames
```

## 做一段鼠标和打字声

下面的示例用 Python 标准库输出 48 kHz 立体声 WAV 和音效时间表。打开 `sfx/actions.json` 可以调整动作和时间。

```sh
python3 -B sfx/scripts/render_sfx.py sfx/actions.json --out demo.wav
```

## 来源

- `sfx` 是 [守拙 Shouzhuo SFX](https://github.com/Shouzhuo03/Shouzhuo-SFX-skill) 的合成脚本子集，另附本项目示例和原 MIT 许可。
- `swarm` 收录 [Screen Swarm](https://github.com/currenttime/swarm-video-skill/blob/81f59ee91bc71c38a87a2be89c4ee8b2a43a81d2/assets/choreography.json) 的编舞数据及 MIT 许可。八拍练习使用单独绘制的六条路径。
- 影片、音乐和私人素材均不在工具包内。看成片和预览请访问 [back on me](https://github.com/Lee-study154/back-on-me)。
