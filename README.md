<p align="center">
  <img src="./assets/title.webp" width="100%" alt="back on me，Rhein 的年度创作短片。粉色手写片名的两条细线汇入眼睛上的追踪框。">
</p>

《Back on me》是我的 2026 年度代码视频创作总结。年初，我还在琢磨怎么把每一步都交代给 Agent。听到 xQc 喊出「Swarm」，再看到土豆姐的「许愿式」Prompt，我才发现，随着模型一轮轮迭代，自己给 AI 的指令也越写越短了。

我把这种变化剪进了片头和片尾的两次输入。全片的剪辑与动效都由代码驱动。我用 Python 和 OpenCV 编排鼠标蜂群，让文字跟着人声落下，再用 Three.js 预演三维运镜、GLSL 模拟屏幕微距。胶片闪烁与程序化音效逐帧对齐，最后由 FFmpeg 合成输出。

<p align="center">
  <img src="./assets/preview-23s.webp" width="100%" alt="23 秒静音循环预览。代码符号打开取景框，黄仁勋讲完三句话，采访画面分成九格，xQc 的口令变成鼠标选区，最后在 Codex 里删掉修改意见，改口要 200 分。">
</p>

<p align="center">
  23 秒静音循环　·　<a href="https://github.com/Lee-study154/back-on-me/releases/download/v1.0.0/Back-on-Me-23s.mp4"><strong>下载 23 秒有声预览</strong></a><br>
  <a href="https://github.com/Lee-study154/back-on-me/releases/download/v1.0.0/Back-on-Me-4K60.mp4"><strong>下载 4K60 正片</strong></a>　·　01:54　·　1.66 GB
</p>

[原版 15 秒精剪](media/Back-on-Me-15s.mp4)　·　[4K 封面](media/Back-on-Me-Cover.png)　·　[剪辑工具包](toolkit/README.md)　·　[风格卡](styles/README.md)

## 从一个词到一群鼠标

xQc 说到 *swarming*，鼠标正好选中这个词。选区里跑出一群指针，五枚去拖素材，一枚去拉对比度。等它们都落下，剪辑台上就有了一条时间线。

[下载轻量工具包](https://github.com/Lee-study154/back-on-me/raw/refs/heads/codex/release/toolkit/Back-on-Me-Tools.zip)，解压后用浏览器打开 [back-on-me/examples/swarm.html](examples/swarm.html)。按空格暂停，用方向键逐拍走。试着停在第四拍，看看哪些指针已经落轨，哪些还在空中。改一下 BPM，再看一次。

## 从二十站到十二个月

<p align="center">
  <img src="./assets/map.webp" width="49%" alt="正片中的纸面地图，第八站的 Three.js 站牌翻起">
  <img src="./assets/months.webp" width="49%" alt="同一角度的纸页铺成十二个月，工具变成了时间">
</p>

镜头从地图上拉远，二十个工具站点变成十二页月历。我想让人看到，学会这些工具花了多久。换镜时留一道折痕，顺着它把月历合成一本 <em>How to Ask</em>。镜头推到书封，印刷体变成手写的 <em>Now I just ask.</em>

[看这两镜怎么接](tech/transitions.md)　·　[查机位、音效与工具](tech/README.md)

## 从正片里挑一镜

《back on me》拆成了八张可以单独用的风格卡。每张都有原片时码、动作顺序和换题练习。

| 你想拍什么 | 从哪一镜开始 |
| --- | --- |
| 从光标推到瞳孔 | [01　屏幕微距](styles/screen.md) |
| 把口令变成操作 | [02　抠像与蜂群](styles/cutout.md) |
| 从字腔切回直播 | [03　实拍与排字](styles/gautam.md) |
| 把一年折进书里 | [04　物件与月历](styles/jordan.md) |
| 快剪中看清字标 | [05　黑白卡点](styles/industry.md) |
| 用九格展开采访 | [06　胶片与九格](styles/grid.md) |
| 用末笔擦出下镜 | [07　干刷手写](styles/ink.md) |
| 用退格演出犹豫 | [08　对话与断讯](styles/ending.md) |

### 把这一镜换成自己的

将工具包中的 `back-on-me` 文件夹放进 Codex 的技能目录。新会话中可以直接指定[一张风格卡](styles/README.md)。

> $back-on-me 只用 06。剪一段 12 秒的印刷厂采访。说到“校样”时，四个工位依次亮起。保留两次换气，最后只剩一张印错的纸。

给自己的音乐标拍点，在 `back-on-me` 目录运行下面的命令即可。需要 Python 3.9 或更高版本。

```sh
python3 scripts/cue.py grid \
  --bpm 116 --fps 60 --start 0.25 \
  --beats 16 -o grid.csv
```

第一拍在 0.25 秒。打开生成的 `grid.csv`，就能看到每拍的动作、画面帧和声音采样点。换歌时，先找到新曲的第一拍。

---

**剪辑与动效**　Rhein<br>
**音乐**　AstroHertz《Back On You》

用 Python、NumPy、OpenCV 和 Pillow 合成画面，Three.js 预演地图机位，GLSL 处理屏幕微距，FFmpeg 输出成片。鼠标轨迹参考 [Swarm Video](https://github.com/currenttime/swarm-video-skill)，打字、拖选和扫描声使用[守拙的音效工具](https://github.com/Shouzhuo03/Shouzhuo-SFX-skill)。

黄仁勋的发言和 xQc 的直播来自不同场合。片中对话界面为重绘。Additional footage courtesy of NVIDIA.

[影片规格与校验文件](https://github.com/Lee-study154/back-on-me/releases/tag/v1.0.0)　·　[剪辑技能](SKILL.md)　·　[制作手册](tech/README.md)
