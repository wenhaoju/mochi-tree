# 紫晶磨砂主题与背景音乐

当前默认主题是 **Amethyst Frosted Glass（紫晶磨砂玻璃）**，并加入了一首
可自动播放 / 点击静音的背景音乐。

![紫晶磨砂硬币树](coin-tree.webp)

## 1. 紫晶磨砂主题

新增了第 7 套调色板 `Amethyst Frosted Glass`，设为默认：

| 项目 | 颜色 |
| --- | --- |
| 天空顶部 / 中部 | `#06030f` / `#1b1033` |
| 极光 A / B / C | `#e9d5ff` / `#8b5cf6` / `#f0abfc` |
| 树冠 / 彩带 / 宝石 | 深紫 → 紫罗兰 → 淡紫 → 粉紫 → 白色 |
| 湖面 / 星核 | `#c4b5fd` / `#a78bfa` / `#faf5ff` / `#c084fc` |
| UI 强调色 | `#e9d5ff` / `#c4b5fd` / `#f0abfc` |

同时：

- `body.theme-purple` 覆盖了玻璃 UI 的背景、边框和高光，左侧调色盘、顶栏、
  底部 dock 都变为紫色磨砂玻璃；
- 顶左数量胶囊、摆放分段按钮、暗角也改为紫晶色；
- 硬币玻璃改为紫晶磨砂：
  - 主体 `#8b6bc4`，roughness `0.32`，opacity `0.26`；
  - 玻璃圈 `#c4b5fd`，roughness `0.20`，opacity `0.52`；
  - 外缘 `#e9d5ff`，roughness `0.28`；
  - 照片本身保持原色，不被紫色染色。

切换主题：

- 左侧调色盘第 7 个紫色圆点；
- 或在 Atelier 的 `aurora-swatch-row` 里选紫晶磨砂；
- 自动流光交响（Auto Symphony）也会循环到这套主题。

默认索引在 `index.html` 的 `DEFAULT_PALETTE_INDEX = 6`，调色板定义在
`HAUTE_PALETTES`；想改主题色改第 7 项的 `skyTop/skyMid/foliage/uiAccent`
和 `body.theme-purple` 的 CSS 变量即可。

## 2. 背景音乐

文件：

```
assets/audio/neon-sweetheart.mp3   # 珈乐Carol - 霓虹甜心（4.1 MB）
```

右上角图标栏最左侧新增了音乐按钮（音符图标），与其它玻璃按钮同风格：

- 默认尝试**自动播放**，循环，音量 `0.40`；
- 播放时按钮带淡紫色光晕；
- 静音时显示斜线，点击按钮切换静音 / 取消静音；
- 浏览器阻止有声自动播放时，会先以静音状态启动，并在用户第一次点击
  （音乐按钮以外的位置）或按键时自动取消静音；
- 与右下角原有的音效开关独立：那个开关控制合成音效 / 八音盒，新按钮只
  控制背景歌曲。

### 换歌

直接覆盖同名文件：

```bash
cp 新歌.mp3 assets/audio/neon-sweetheart.mp3
```

或修改 `index.html` 里的：

```js
const bgm = new Audio('assets/audio/neon-sweetheart.mp3');
bgm.loop = true;
bgm.volume = 0.40;
```

### 自动播放策略

Chrome / Safari / Firefox 都会限制“没有用户交互的有声自动播放”。当前实现是：

1. 先尝试 `play()`（有声）；
2. 如果被拒绝，改为 `muted = true` 自动播放；
3. 第一次 pointerdown / keydown（不是音乐按钮）时取消静音；
4. 点击音乐按钮随时静音 / 取消静音。

因此“默认自动播放”在允许的浏览器里会直接出声；在限制严格的浏览器里，
第一次点击页面后出声。这是浏览器策略决定的，无法绕过。

## 3. 关键位置

| 想改什么 | 搜索 |
| --- | --- |
| 默认主题 | `DEFAULT_PALETTE_INDEX`、`HAUTE_PALETTES` |
| 紫色 UI 玻璃 | `body.theme-purple` |
| 硬币紫色 / 磨砂度 | `coinBaseColors`、`coinBodyMat`、`coinRimMat`、`coinEdgeMat` |
| 音乐路径 / 音量 | `new Audio('assets/audio/...')`、`bgm.volume` |
| 音乐按钮 | `#bgmToggle`、`#bgmToggle .mute-slash` |
| 自动播放兜底 | 搜索 `armUnlock` / `unlockBgm` |
