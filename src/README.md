# 慈溪中学 · 文蔚路校区复原工程

交付目录中的打开校园.html 可单文件运行。要修改模型，请在独立目录解压制作工程.zip，按下列步骤构建。局部坐标以米计，Y 朝上，朝向主楼时 X 向右，Z 指向南门。室内文件有各自的局部原点。

## 使用包内资料构建

本次使用 macOS、Python 3.12、uv、Clang、Node.js、Chrome 和 Three.js。脚本使用 macOS 中文字体。制作工程压缩包保留建模所需的贴图、航拍摘帧、相机、补充影像选帧、后墙字形、校歌录音和早期对照数据，不含原始视频全集。使用已安装的依赖即可离线重建。

```sh
uv venv --python 3.12 .venv
uv pip install -r src/requirements.txt
npm ci --prefix work
zsh src/r4_build.sh
zsh src/bundle.sh
zsh src/evidence.sh
```

- r4_build.sh 先生成基础建筑、纹理和场地，再组合四个室内文件。只运行 landscape.py 会生成中间外景版。完整模型需执行到 r4_merge.py。
- 只改室内时可保留 work/r4/exterior.glb，按需运行 room_maps.py、site_study.py、indoor.py 和 r4_merge.py。网页要用 bundle.sh 重新嵌入模型。只改交互时可直接打包。
- 业务入口在 scene.js 和 tour.js。room_views.json 存室内观察点，review_views.json 存细部观察点。记录依次为相机位置、注视点、垂直视角和可选的室内标识。
- mesh.py 用普通 glTF 节点保存共享几何，trees.js 和 rooms.js 在网页内合并多实例绘制。室内子树 Indoor_hall、Indoor_gallery、Indoor_class、Indoor_math 在整校文件中的位置是推定。网页按当前机位渲染相应子树，避免室内和外墙互相穿插。
- inscriptions.py 制作校训石、花箱与题字。gym_entry.py 重建体育游泳馆大拱门。montage.py 制作旗台、操场、露台和廊架。室内由 indoor.py 与 site_study.py 创建。文字纹理、课堂内容与毕业舞台画面由 room_maps.py 等脚本生成。
- render.js 处理光照、深度和历史帧重投影。车辆使用完整实例的中心一次性回绕。water.js 和 rooms.js 分别计算水面反射和室内地面倒影。walk.js 管理九段室外路线，sound.js 负责自动播放和手势恢复。
- 后墙原照片在原工作区用于提取笔迹与剪影。工程包保留遮罩以及缩略图。奖状、通知表格与投影片为重绘。参考照片和资料链接见 evidence.py，校徽素材来自学校官网。外部链接只在手动打开时联网。

## 影片、审查与校验

```sh
.venv/bin/python src/score.py quick
.venv/bin/python src/score.py
.venv/bin/python src/chapters.py
.venv/bin/python src/song_check.py
.venv/bin/python src/movie.py raw
.venv/bin/python src/movie.py
zsh src/review.sh r3/now
.venv/bin/python src/stability.py final
.venv/bin/python src/stability_movie.py
.venv/bin/python src/compare_report.py
.venv/bin/python src/audio_policy.py
.venv/bin/python src/r4_patrol.py
.venv/bin/python src/patrol.py
.venv/bin/python src/smoke.py
.venv/bin/python src/run_replay.py >work/r3/replay3.log
.venv/bin/python src/verify_v3.py page
```

score.py 含 27 个镜头。quick 只渲染每个镜头的首、中、末三帧。校歌片固定 24 fps、5041 帧，按音频长度向上取整，直接封装 AAC 包。song_check.py 比较包哈希、录音副本、网页内嵌数据与模型。

制作 63 秒原片与复飞并排影片时，把 DJI_0154.MP4 放在项目根目录，运行下列命令。若已有该成片，可以直接复制进慈中漫游再验证。

```sh
.venv/bin/python src/compare_motion.py
.venv/bin/python src/verify_v3.py all finish
```

连续帧复查固定 Chrome、960 × 540 和相机路径。历史基线指修复车流闪烁前的存档。stability_movie.py 读取包内无损差分数据。测试不能排除其他设备或其他视角的闪烁。audio_policy.py 仅在测试浏览器中模拟首次自动播放被拒绝，生产页面不改浏览器权限。测试在静音的独立浏览器运行。

## 原始素材与重新标定

重新做航拍标定时，还需将 DJI_0143 至 DJI_0162 的 MP4 和 SRT 放到项目根目录。先在副本中依序运行 extract.py、sfm.py、align.py、level.py、manual.py、track.py、r4_read145.py、r4_motto.py 并检查相机。SRT 提供位置和相对高度，画面匹配补足朝向。随后按需更新 textures.py、details.py、refine.py、finaltex.py、anchors.py、r2textures.py 和 horizon.py 所生成的底图，再执行完整构建。改变坐标系后应同步校正固定机位。

more_refs.py 可通过 CIXI_MONTAGE、CIXI_PORTRAIT 和 CIXI_PHOTO 指定新的长片、竖屏短片和教室照片。固定的取样区域只适用于本次素材。song.py 优先读取 CIXI_SONG 指定的文件或最初的下载录音，也会在交付目录中查找同一份 M4A。
