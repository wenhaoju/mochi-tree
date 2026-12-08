# MochiTree · 圣诞树

挂着 64 枚紫晶磨砂玻璃硬币的 3D 空间装置页 — single-file three.js installation。

![预览](docs/coin-tree.webp)

## 这是什么

- 64 枚有厚度的紫晶磨砂玻璃硬币挂在螺旋树架上，正反两面各一张照片
- 拖拽旋转、滚轮缩放、点击硬币互动
- 左上：数量 / 配色切换；右下：音频与摄像头手势开关
- 纯静态、无后端；换硬币照片只需跑一次本地脚本，依赖都在 `vendor/`

## 文件说明

| 路径 | 说明 |
| --- | --- |
| `index.html` | 主页面（单文件装置，硬币照片内嵌为 data URI） |
| `vendor/three.min.js` | three.js r128 |
| `vendor/confetti.browser.min.js` | canvas-confetti 1.9.3 |
| `vendor/mediapipe/` | MediaPipe Hands 0.4（可选摄像头手势，缺库时自动跳过） |
| `assets/audio/` | 背景音乐 `neon-sweetheart.mp3` |
| `assets/mochi/` | 顶部喷嘴贴图 `sp-hood.webp` |
| `examples/coin-faces/` | 硬币正反面源照片 |
| `tools/set_coin_face.py` | 替换硬币正反面的照片 |
| `docs/` | [玻璃硬币说明](docs/coins.md)与 [主题/音乐说明](docs/theme-music.md) |
| `.nojekyll` | 关闭 Jekyll 处理，直接按静态文件发布 |

全部外部 CDN 依赖已本地化到 `vendor/`，断网也能渲染，因此可以直接托管在任何静态服务器上。

## 替换硬币正反面照片

64 枚硬币的正反面各有一张内嵌照片，可以分别替换：

```bash
python3 tools/set_coin_face.py \
  --front 正面.jpg --back 背面.jpg \
  --front-crop 200,220,1100,1120
python3 -m http.server 8123
# 刷新 http://127.0.0.1:8123/
```

- `--front-crop x,y,w,h` / `--back-crop x,y,w,h` 是原图上的方形裁切区域；
- 不填 `--back-crop` 时背面居中等比裁方；
- 脚本把两张图缩放到 448×448、转 base64 写回 `index.html`，并备份原文件；
- 当前照片在 `examples/coin-faces/front.jpg` 和 `back.jpg`。

硬币有厚度、紫晶磨砂玻璃材质、运行时环境反射和自转高光；正面、背面各用一张
照片（背面由 shader 做横向翻转校正）。釉面按钮只染玻璃部分，不染照片。

模型尺寸、材质、自转参数和旧版说明见
[`docs/coins.md`](docs/coins.md)。

## 紫晶磨砂主题与背景音乐

默认主题已改为 **Amethyst Frosted Glass**：紫色天空、紫晶树灯、紫色磨砂 UI
玻璃，硬币边缘也改为紫晶磨砂。左侧调色盘第 7 个紫色圆点可切换 / 确认主题，
其它配色仍保留。

右上角最左侧新增音乐按钮，背景音乐为《霓虹甜心》：

- 默认尝试自动播放并循环，音量 0.40；
- 点击音乐按钮静音 / 取消静音；
- 浏览器拦截有声自动播放时，先静音启动，第一次点击页面（音乐按钮以外）
  会自动取消静音；
- 换歌直接覆盖 `assets/audio/neon-sweetheart.mp3`。

```bash
cp 新歌.mp3 assets/audio/neon-sweetheart.mp3
```

详细主题色、硬币材质、自动播放兜底逻辑见
[`docs/theme-music.md`](docs/theme-music.md)。

## 本地预览

```bash
python -m http.server 8123
# 打开 http://127.0.0.1:8123/
```

或直接双击 `index.html`（手势功能需要摄像头权限，`file://` 下受限，建议用上面的方式）。

## 授权

基于 [xjsbx8/mochi-tree](https://github.com/xjsbx8/mochi-tree) 修改（MIT License，见 `LICENSE`）。
