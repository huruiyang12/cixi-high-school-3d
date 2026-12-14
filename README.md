# 慈中漫游 · 慈溪中学三维复原

**文蔚路校区　/　2022 届毕业典礼　/　2022 年 6 月**

从南门出发，沿校训石与草坪走到行政图书楼，穿过教学区，最后回到毕业典礼的舞台。校园以 2022 年 6 月 24 日的航拍影像为底稿，结合 DJI 字幕、地面视频、照片及校方记录重建。

[下载离线漫游](https://github.com/huruiyang12/cixi-high-school-3d/releases/download/v1.0.0/cixi-tour.zip) · [校歌影片](https://github.com/huruiyang12/cixi-high-school-3d/releases/download/v1.0.0/cixi-anthem.mp4) · [全部发布文件](https://github.com/huruiyang12/cixi-high-school-3d/releases/tag/v1.0.0)

![慈中漫游全景与地标](慈中漫游/导览预览.jpg)

## 进入校园

下载并解压 **cixi-tour.zip**，用支持 WebGL 2 的桌面 Chrome 打开 **打开校园.html**。模型、实拍参考帧与校歌已嵌入，离线可用。进入后会尝试自动播放，浏览器限制声音时轻触一次画面即可。

| 体验 | 操作 |
| --- | --- |
| 17 站导览 | 一键导览自动环游，点击地标或底部站点跳转。空格暂停，H 回全景。 |
| 9 段步行 | 按 G 进入，W 和 S 前后移动，拖动环视。 |
| 4 处室内、20 个机位 | 顶部选择室内，切换艺术馆、普通教室、数学学科教室和教学楼走廊。 |
| 18 个细部机位 | 右侧相机菜单可近看校训石、荷塘题字、国旗广场、体育馆砖拱和庭院木廊。 |
| 原片复核 | 在航拍站按 C 拖动分界线，按 R 复飞 DJI_0154 的 63 秒航迹。 |

## 版本文件

在 [v1.0.0 发布页](https://github.com/huruiyang12/cixi-high-school-3d/releases/tag/v1.0.0) 可分别下载以下五份文件。只体验交互漫游时，第一份就够了。

| 文件 | 大小 | 用途 |
| --- | ---: | --- |
| [cixi-tour.zip](https://github.com/huruiyang12/cixi-high-school-3d/releases/download/v1.0.0/cixi-tour.zip) | 86 MiB | 独立网页、22 条影像考证、预览和使用说明 |
| [cixi-anthem.mp4](https://github.com/huruiyang12/cixi-high-school-3d/releases/download/v1.0.0/cixi-anthem.mp4) | 164 MiB | 《慈溪中学校歌》完整影片，1080p、24 fps、27 个镜头、约 3 分 30 秒 |
| [cixi-campus.glb](https://github.com/huruiyang12/cixi-high-school-3d/releases/download/v1.0.0/cixi-campus.glb) | 83 MiB | 含四个室内子树的校园静态模型 |
| [cixi-review.zip](https://github.com/huruiyang12/cixi-high-school-3d/releases/download/v1.0.0/cixi-review.zip) | 187 MiB | 四个独立室内模型、原声、审查页、复飞与渲染对照影片、验证记录 |
| [cixi-project.zip](https://github.com/huruiyang12/cixi-high-school-3d/releases/download/v1.0.0/cixi-project.zip) | 252 MiB | 可重新构建模型和网页的工程，含源码、纹理、相机、选帧和校歌 |

要让影片、模型和审查页的本地链接全部生效，在仓库根目录运行下面的命令。将第五个文件和其余四份下载到同一目录即可。脚本依据 [SHA256SUMS](SHA256SUMS) 校验文件，再生成一个新的完整目录。

```bash
python3 restore.py ~/Downloads
```

## 从实拍到模型

![普通教室与体育游泳馆的实拍和复原对照](慈中漫游/实拍与模型.jpg)

用航拍画面特征求解镜头姿态，按 SRT 时间关联位置与相对高度。模型以米为近似单位，网页通过 Three.js 处理实例化植被、车流、平面倒影与历史帧重投影。通用 GLB 查看器只显示静态几何和材质。

室内布局、后立面、植被及部分校外建筑为推定。补充资料跨越多个年份，部分陈设不能确认出现在毕业当日。考证页列出了参考时间和复原范围。外部资料包括[学校简介](https://www.cxms.net/xxjj/)、[毕业典礼报道](https://www.cxms.net/xysh/624.html)与[数学组活动](https://www.cxms.net/jyzfc/339.html)。

## 工程

[制作说明](src/README.md) · [操作手册](慈中漫游/使用说明.md) · [分镜表](慈中漫游/建模资料/校歌分镜.csv) · [验证记录](慈中漫游/建模资料/验证结果.json)

主分支保存源码、依赖清单和预览。完整复建请解压 cixi-project.zip 并按制作说明执行。原始航拍全集和原始 SRT 留在本地。第三方素材与校歌的权利归各自权利人所有。项目为个人校园复原作品。
