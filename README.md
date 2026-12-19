<p align="center">
  <img src="./assets/title.webp" width="100%" alt="back on me，黑底粉色的手写片名，笔画间标着 Three.js 和 FFmpeg">
</p>

# 八种剪辑练习

我花了一年学怎么跟 AI 提要求。到片尾，我把两行修改意见逐字删掉，只留了一个愿望。

《back on me》全长 1 分 54 秒。这里把片中的动效拆成八个独立练习。选一张卡，换上自己的素材就能试剪。

**[选一种风格](styles/README.md)　·　[看转场怎么接](tech/transitions.md)　·　[查工具和声音](tech/README.md)**

## 先试八拍

下载仓库后，用浏览器打开 [examples/swarm.html](examples/swarm.html)。无需安装依赖。第一枚鼠标选中 *cut*，五枚指针把插画拖上胶片，第六枚拉高对比度。停在第四拍，看哪些已经落轨，哪些还在空中。

按空格暂停，方向键走一拍，按住 Shift 走半拍。修改 BPM 可以直接比较动作速度。示例为静音动画，声音落点写在拍点表里。

## 从一张纸接到下一张纸

<p align="center">
  <img src="./assets/map.webp" width="49%" alt="三维路线图的第八站，Three.js 站牌翻起，线框立方体出现在纸上">
  <img src="./assets/months.webp" width="49%" alt="月份纸卡沿相同的纸边展开，最后四项是分工、技能、声音和意图">
</p>

地图交代用了多少工具，月历交代它们花了多少时间。两镜共用纸面的折痕，最后十二页沿书脊合成一本 *How to Ask*。镜头推进书名，印刷字变成手写字。翻到[物件与月历](styles/jordan.md)和[笔锋转场](styles/ink.md)可以看具体帧数。

## 只取一段

| 想做什么 | 选哪张卡 | 拍点参数 |
| --- | --- | --- |
| 镜头跟着打字，到眼睛上锁定 | [01 屏幕微距](styles/screen.md) | `screen` |
| 人物说出动词，鼠标选中它 | [02 动态抠像与蜂群](styles/cutout.md) | `cutout` |
| 从一句大字回到真实现场 | [03 实拍与排字](styles/gautam.md) | `gautam` |
| 用一组物件压缩一年 | [04 像素物件与月历](styles/jordan.md) | `jordan` |
| 快剪里看清每个名字 | [05 黑白行业卡点](styles/industry.md) | `industry` |
| 让采访中的名词变成九格实景 | [06 胶片与九格](styles/grid.md) | `grid` |
| 用歌词最后一笔揭开下一镜 | [07 干刷手写](styles/ink.md) | `ink` |
| 用退格和光标演一次犹豫 | [08 对话与断讯](styles/ending.md) | `ending` |

### 给自己的音乐排拍点

需要 Python 3.9 或更高版本，只使用标准库。在仓库根目录运行以下命令。

```sh
python3 scripts/cue.py cutout --bpm 128 --fps 30
python3 scripts/cue.py grid --bpm 116 --fps 60 --start 0.25 --beats 16 -o grid.csv
```

第一条输出八拍示例的动作与音效位置。第二条从 0.25 秒开始，给一段九格采访排 16 拍。换一个参数就能换风格。CSV 同时列出帧、秒与采样点，末行是出点，不含该帧。音乐首拍需要自己定位，变速音乐要逐段标记。

### 作为 Codex 技能

仓库根目录就是一个 [Skill](SKILL.md)。把下载的文件夹命名为 `back-on-me`，放进自己的技能目录。新会话中可以这样委托。

> $back-on-me 只用 06。给一段 12 秒的印刷厂采访做九格转场。说到“校样”时切进四个工位。保留两次换气，最后只剩一张印错的纸。

## 制作工具

正片用 Python、NumPy、OpenCV 和 Pillow 合成。Three.js 预演地图机位，GSAP 与 Motion 试运动曲线，GLSL 做屏幕微距，FFmpeg 完成音画输出。

- [Swarm Video](https://github.com/currenttime/swarm-video-skill) 的指针轨迹用于正片编排。仓库里的浏览器练习另写了六条路径。
- [守拙 Shouzhuo SFX](https://github.com/Shouzhuo03/Shouzhuo-SFX-skill) 用于打字、拖选和扫描触点。

风格卡记录了参考出处、正片取舍和新题材练习。这里只收录文字、精选图与独立示例。原片、参考视频、音乐、聊天记录和完整渲染工程均未收录。
