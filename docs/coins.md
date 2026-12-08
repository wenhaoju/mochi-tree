# 玻璃水晶硬币模型

当前页面的 64 个挂饰已经**替换**为紫晶磨砂玻璃硬币：每枚硬币有一定厚度，
正反两面各一张照片，会缓慢自转并在灯光 / 环境反射下变化高光。

![硬币树](coin-tree.webp)

四视图（正面 / 倾斜 / 侧边 / 背面）：

![硬币四视图](coin-views.webp)

## 1. 模型结构

每个挂饰是一个 `THREE.Group`，从上到下：

| 部分 | 几何体 | 作用 |
| --- | --- | --- |
| 金色挂环 / 线 | `TorusGeometry` + `CylinderGeometry` | 与旧挂饰一致的吊挂结构 |
| 硬币主体 | `CylinderGeometry(0.35, 0.35, 0.06, 64)` | 有厚度的圆盘 |
| 玻璃外圈 | `TorusGeometry(0.35, 0.028, 20, 96)` | 圆润的晶体边缘 |
| 外缘高光 | `TorusGeometry(0.352, 0.0045, 10, 96)` | 勾出硬币轮廓 |
| 正面照片 | `CircleGeometry(0.318, 64)` | 贴图正面 |
| 背面照片 | `CircleGeometry(0.318, 64)`，`rotation.y = π` | 贴图背面 |
| 镜面高光 | 两层 `CircleGeometry` | 透明 clearcoat 反光 |
| 点击热区 | `SphereGeometry(0.34)` | 原有的点击 / 拖拽逻辑 |

硬币直径约 0.70 世界单位，厚度 0.06；旧挂饰的平面宽度是 0.76。
64 枚硬币共用几何体和 6 个材质，只有每个硬币的旋转角度不同。

## 2. 材质与光影

硬币用 `MeshPhysicalMaterial`，不是贴图平面：

- **主体**：紫晶色 `#8b6bc4`，磨砂透明，透出背景；
- **玻璃圈**：淡紫 `#c4b5fd`，`clearcoat` + 磨砂粗糙度 + `envMap` 反射；
- **外缘**：淡紫高光 `#e9d5ff`，轻微金属度，勾出边缘；
- **正反面**：照片 + `clearcoat` 反光，照片本身不被染色；
- **高光层**：透明的 clearcoat 圆片，转向时产生水光。

环境反射来自运行时生成的小型 `CubeTexture`（金色 / 白色 / 绿色高光）。
硬币的自转和摆动会让这些高光在边缘上移动，所以不是静态贴图。

硬币的朝向：

- `coinBaseYaw = atan2(x, z)`：从树心向外，正面的照片朝外；
- `coinSpin` + `coinSpinSpeed`：每枚硬币随机相位和慢速自转；
- 转到侧面时能看到厚度和玻璃边缘，转到背面时显示背面照片；
- 点击时的 `m.angZ` 会变成硬币的左右摆动。

## 3. 正反面照片

正面和背面各有一条 data URL 内嵌在 `index.html`（都是 448×448 JPEG）：
`COIN_FACE_FRONT_URL` 与 `COIN_FACE_BACK_URL`。背面使用横向翻转的纹理，
转 180° 后仍是正的。

替换照片：

```bash
python3 tools/set_coin_face.py \
  --front 正面.jpg --back 背面.jpg \
  --front-crop 200,220,1100,1120
python3 -m http.server 8123
# 刷新 http://127.0.0.1:8123/
```

- `--front-crop` / `--back-crop` 是原图上的方形裁切区域，会缩放到 448×448；
- 不填 `--back-crop` 时背面居中裁方；
- 当前默认使用 `examples/coin-faces/front.jpg` 和 `back.jpg`；
- 换不同尺寸的照片时，先调整 crop，让脸在方形中心；
- 脚本会备份 `index.html.<时间>.bak`；
- 64 枚硬币共用这两张照片，改一次就是整棵树的正反面。

也可以手动改：搜索 `COIN_FACE_FRONT_URL` 和 `COIN_FACE_BACK_URL`，
分别替换成自己的 base64。`tools/set_coin_face.py --dry-run` 可以只预览不写入。

## 4. 釉面染色

右下角四个釉面按钮现在只给**玻璃部分**染色（主体、玻璃圈、外缘），
照片本身保持原色；默认 `classic` 是白色 / 冰蓝，不改变照片。

想调整颜色，搜索 `index.html` 里的 `GLAZE_TINTS` 和 `coinBaseColors`。

## 5. 参数位置

| 想改什么 | 搜索 |
| --- | --- |
| 硬币半径 / 厚度 | `coinBodyGeo`、`coinRimGeo`、`coinFaceGeo` |
| 玻璃透明度 / 反射强度 | `coinBodyMat`、`coinRimMat`、`coinEdgeMat` |
| 照片反光 | `coinFaceMat` / `coinFaceBackMat` |
| 自转速度 | `coinSpinSpeed`（`spawnMochiOrnament` 里初始化） |
| 硬币数量 | 树上的 `MOCHI_TIERS`（当前 64 枚） |
| 釉面颜色 | `GLAZE_TINTS` |

## 6. 主题与音乐

默认主题是 `Amethyst Frosted Glass`（紫晶磨砂玻璃）：紫色天空、紫晶树灯、
紫色磨砂 UI 玻璃和硬币边缘。左侧调色盘仍可切回其他主题。

背景音乐、自动播放策略和音乐按钮见
[`theme-music.md`](theme-music.md)。

## 7. 与旧版的关系

之前的「9 帧精灵图 + data URL」奶龙 / 照片挂坠工作流已经退役。页面里不再有
角色精灵图，`assets/mochi/` 只保留顶部喷嘴 `sp-hood.webp`；旧的精灵图文档、
示例皮肤和工具已删除。

当前 `index.html` 约 304 KB，其中约 100 KB 是硬币正反面照片的 base64；
页面没有 transmission 渲染通道，64 枚硬币在无头浏览器里约 8–9 秒出图。
