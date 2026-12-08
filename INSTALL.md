# MV Script 安装与使用

技能目录是 `mv-script/`。角色设定图、背景图与分镜图按需调用宿主内置图像工具，无需单独配置 API Key；宿主需实际提供出图能力，不承诺全离线生成。`validation/` 是交付验收材料，不需要安装。

## 安装

Codex 用户级目录使用 `~/.agents/skills/mv-script/`，依据 [OpenAI 官方技能文档](https://learn.chatgpt.com/docs/build-skills)。Claude Code 可使用 `~/.claude/skills/mv-script/`；该平台未在本次环境中实测。也可把技能目录放入项目的 `.agents/skills/`。

从本交付目录运行下面的 Python 命令。它先检查并备份同名目录，备份完整性通过逐文件 SHA256 核对后才替换；已有目录为符号链接时保留并报错，避免误改其他位置。安装不修改全局配置。

```sh
python3 install_skill.py
```

安装到 Claude Code 时运行：

```sh
python3 install_skill.py --host claude
```

也可以下载仓库源码，把其中整个 `mv-script/` 目录放入上述位置。同名目录存在时先检查与备份，不直接覆盖。Codex 通常自动发现新增技能；没有出现时重启应用后再查找。

## 调用

在支持技能提及的输入框中输入 `$mv-script` 或选择 `MV Script`。以下示例不要求每类素材齐全。

有参考视频时，默认优先参照其段落结构、剪辑节奏与动作节拍，再适配目标歌曲；可通过明确要求限定为只参考美术或某个片段。节奏判断需要实际连续证据，有限抽帧结果会保留不确定项。

```text
使用 $mv-script，参考这两段视频、这首歌和三张角色图，先如实分析素材，再给我三个原创 MV 创意方向。

使用 $mv-script，我只有歌词，先给两个不同的概念，不要写分镜。

使用 $mv-script，把第二个方向扩写成完整场次级 MV 剧本。

使用 $mv-script，把这份已确认剧本做成导演分镜，未核验的时间请标明。

使用 $mv-script，只修改第二次副歌的视觉叙事，保持其他段落和角色设定。

使用 $mv-script，按已确认的文字分镜生成分镜图，保持角色与场景一致，提供图片预览及镜头索引。

使用 $mv-script，根据这张参考图片生成角色 character sheet，补充的背面细节单独说明。

使用 $mv-script，根据这张场景图生成无人背景，并用于后续分镜。
```

如果本轮技能列表尚未刷新，可以明确说“读取已安装 mv-script 的 SKILL.md 并执行”，或在新对话中调用。安装与格式校验不能代替宿主应用选择器的实际加载测试。

## 宿主能力与仓库验证

技能运行时使用宿主已提供的能力。音频的听辨、歌词时间定位和实测能量，按实际可获取的信息交付。 [音频分析流程](mv-script/references/audio-lyrics-analysis.md)

PySceneDetect 是参考视频切点初筛的可选工具。如果环境已有 `scenedetect` 命令，可直接使用。需要单独配置时，可在项目的 Python 3.10 或更新版本的虚拟环境中安装 `scenedetect-headless`。以下示例使用 `uv`。

```sh
uv venv --python '>=3.10' .venv
uv pip install --python .venv/bin/python 'scenedetect-headless==0.7.4'
```

已有项目环境时直接使用该环境的 Python。缺少 PySceneDetect 时，技能按宿主可读的视频或帧继续分析。 [参考结构与节奏映射](mv-script/references/reference-structure-rhythm.md)

开发者可在仓库根目录运行 `python3 validation/test_inspect_media.py` 检查独立媒体诊断工具。测试使用合成样本，并按可用工具决定执行范围。

技能校验和合成素材测试见 [验证范围](docs/validation.md)。《催眠》的剧本、分镜、试剪与逐镜生成输入案例收录在 [README](README.md)。
