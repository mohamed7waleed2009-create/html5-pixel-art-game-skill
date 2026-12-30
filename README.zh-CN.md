<div align="center">

# 🎮 HTML5 像素风游戏技能

[English](README.md) · [العربية](README.ar.md) · **简体中文**

## [▶ 在线试玩](https://mohamed7waleed2009-create.github.io/html5-pixel-art-game-skill/play/)

![Boss 战](docs/images/boss.png)

</div>

**把一个故事创意变成可以玩的像素风动作游戏，只需一个 HTML 文件。**

**Pixel Game Studio**（[SKILL.md](SKILL.md)）是一个面向可执行代码的 AI 助手的技能。它会先向你提问，给你现成的图片提示词（或用代码绘制简单画面），切分精灵图、构建游戏，并用机器人进行试玩测试。

## 游戏截图

| 标题画面 | 关卡选择 |
|---|---|
| ![title](docs/images/title.png) | ![map](docs/images/map.png) |
| **森林关卡** | **墓地关卡** |
| ![forest](docs/images/level-forest.png) | ![graveyard](docs/images/level-graveyard.png) |
| **商店** | **胜利** |
| ![shop](docs/images/shop.png) | ![victory](docs/images/victory.png) |

## 功能
- 奔跑、跳跃、攻击、治疗药水，可选二段跳
- 敌人波次，以及拥有三种攻击方式的 Boss
- 1 到 5 个关卡，各有背景、天气和剧情文字
- 商店升级、金币、三星评级、最佳时间、进度保存
- 触屏按钮和键盘操作
- 游戏内菜单支持英文或阿拉伯文（暂不支持中文菜单）
- 可调整难度、主角属性、价格和背景音乐

## 工作流程
1. **提问：** 故事、主角、敌人、Boss、关卡、标题。
2. **美术：** 你生成的图片、代码绘图，或两者混合。
3. **方案：** 经你确认后才开始构建。
4. **构建与测试：** 生成一个 `game.html`，由机器人试玩。
5. **打磨：** 你试玩后提出修改意见。

## 安装
**Claude Code：**

```bash
git clone https://github.com/mohamed7waleed2009-create/html5-pixel-art-game-skill ~/.claude/skills/pixel-game-studio
```

**Claude 应用：** 点击 **Code → Download ZIP**，解压后将文件夹重命名为 `pixel-game-studio`，再压缩成 zip，在技能设置中上传（能否使用取决于你的套餐和组织设置）。

然后输入：

```text
Use the pixel-game-studio skill. I want to make my own game. Talk to me in Chinese.
```

## 手动构建示例

```bash
pip install -r requirements.txt
mkdir -p ../my-game/art
cp examples/game.json ../my-game/
python scripts/build.py ../my-game
```

## 操作方式
| 按键 | 动作 |
|---|---|
| ← → | 移动 |
| ↑ | 跳跃 |
| 空格 | 攻击 |
| H | 喝药水 |
| P / Esc | 暂停 |

## 局限
- 只支持一种类型：横版战斗。
- 已在无界面 Chromium 中测试，尚未在真实手机上测试。
- `tank` 敌人和本引擎的阿拉伯文菜单尚未测试。
- 进度保存在玩家浏览器中，没有在线排行榜。

## 许可证
[Apache 2.0](LICENSE)
