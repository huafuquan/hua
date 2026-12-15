#!/usr/bin/env python3
import json
from pathlib import Path

DATA = {
 'hua.insulationhelper': ('Insulation Helper', '1.0.0+vendor100.fix4', 'Insulation Helper fix4，RootHide arm64e；依赖原版 Insulation >= 1.0.0。原插件文件不改动。', '发布用户已验收“可以了”的 fix4 原始交付 deb；未重新编译、未重包、未修改包内版本。此次仅软件源发布，未新增设备安装或测试。'),
 'hua': ('SwapTuning', '2.6.7', '独立的目标门禁原生 swap 控制器；RootHide，安装时服务默认关闭。沿用 2.6.6 的设备/内核门禁和兼容范围。', '2.6.7 修复首页回收策略右侧已保存选项显示。发布真实 Mac 构建的既有原始交付 deb，不重新编译或重包。保留既有签名流程及默认 codesign designated Requirement 警告；未新增真机安装或验收。'),
 'com.lpmrefreshunlock.candidate': ('LPMRefreshUnlock', '0.2.2', '省电模式下的显示刷新率限制解除插件。iOS 16.2+，RootHide arm64e。仅保留显示相关方法的最小 Hook，不含诊断面板。', '基于用户确认有效的 0.2.1，移除诊断面板，保留最小功能。发布原始 0.2.2 安装包，未修改版本、标识或二进制；本次发布不代表新增真机验收。'),
 'com.hua.topgauge': ('TopGauge', '1.8.18.1', '横竖屏悬浮监测窗，支持 CPU 使用率、SpringBoard 内存占用等指标的显隐与排序。\n\n可自定义小窗外观，支持拖动和长按固定。', '保留小窗外观设置，移除双击大窗及其专属设置；合并重复滑条创建和布局代码。插件与设置组件改为仅 arm64e。'),
 'com.hua.jikan': ('Jikan', '1.1.23.1', '充电信息胶囊：显示预计充满时间、电量、电流、温度、功率等信息，并保留音乐相关功能。\n\n充电预估使用简易算法，并考虑温度与无线充电修正。', '清理不再使用的电源辅助服务、启动配置、专用协议及维护脚本；移除成功操作的开发诊断与无引用本地化文本，保留失败反馈。沿用 1.1.22 的充电预估算法。'),
 'com.hua.screencorehelper': ('ScreenCore Helper', '0.8.0', 'ScreenCore Helper 0.8.0，RootHide，iOS 15+；iphoneos-arm64e，单 arm64e。保留全部 d82 功能，清理经证实不可达源码及过期本地入口。发布真实 Mac 构建原包，未安装或注销。', '正式 0.8.0：基于 d82 保留全部运行功能与配置。仅清理不可达电池环源码、未使用读取器及历史本地入口；运行源码无额外重构。Mac 云编译、主机回归、三个 Mach-O 单 arm64e、严格签名和 USTAR 验包通过；实际编译源码逐文件同源核对。沿用已成功构建原始 deb，不重新编译、不以旧包重标。未进行真机安装或性能验收。\n\n### 0.7.82~stheno15+drawer82（历史记录）\n\n发布 d82 已交付原包。构造期即有首次图；仅真实曝光采样。赋图后验证 imageView 保留图片再提交渲染 key；同状态丢图、外来图及 imageView 替换可补绘，busy guard 防同步重入，失败不提交 key。补齐 gestureProfile 扩展 init 精确 ABI 钩子并保留旧 init，横竖屏共用修复。\n\n刷新亮度保持单态；温控/5G/白点/自动亮度保持双态，未知用中性问号。不新增轮询或全局 UIView hook；既有可见性、几何、材质、动画、Insulation 协议及白点强度逻辑保持。单 arm64e 原包；本次只发布软件源，不代表新增真机验收。\n\n### 0.7.80~stheno15+drawer80（历史记录）\n\n发布已交付 d80 原包。新增降低白点值开关及开启/关闭状态自定义图标；真实 getter 读回后更新显示，未知或接口不可用时不写。仅在按钮可见时监听通知及只读兜底，离窗取消。沿用 d79 ARC 生命周期与既有协议。\n\n不调用强度 setter，不改变自动亮度、色彩滤镜或刷新亮度。本次仅软件源发布，未安装设备，不冒充真机验收。\n\n### 0.5.45（历史记录）\n\n以用户实测通过的 0.5.44 为稳定基线。保留该版对 0.5.27 新增普通窗口重排与按住拖动跨中轴冲突的修复：拖动 owner/token 及终态归栏控制不变，避免拖动过程中被普通重排争抢。\n\n保留 ARC 矩形 35% 圆角、visualSide 0.9 毛玻璃，以及原有分屏、停靠、容量限制与恢复接力、方向与比例、配置和 WeType 收键盘功能。\n\n本次真实 Mac 重新构建：删除生产诊断日志与状态写盘、恒 NO 的 Reject 空壳、零写入 handoffDepth 对应的纯透传 live hook、无读取 generation 与无消费者 HomeDock helpers。生产源码净减少 2,777 字节，动态库减少 16,784 字节。有效准入、失败清理、0544 拖动 token、原 Filter 与四个生产编译单元保留。\n\n验证包括真实 Mac 构建、源码差异白名单、host tests 与嵌入页哈希；不代表 0.5.45 全部功能新增真机验收。沿用既有 RootHide 签名机制，Apple codesign 严格校验未通过；未声称 Apple-valid 或设备已重测。\n\n已知问题未解决：split→fullscreen 的 WeType 退场残留、横屏相机方向。已停止的窗口模式不包含。\n\n### 0.5.33（历史记录）\n\n用户指定 0.5.33 为稳定版，发布已交付的 RootHide 单 arm64e 原包，未重新编译。稳定标记不代表新增真机验收。\n\n首次停靠中心 25%；普通归栏默认 0.6s、缩放前置 0.22s、轻 spring 默认 0.92；触发区域竖屏 35%、横屏 20%。目标关闭 0.22s，其余无动画。\n\nHelper 自带微信扩展收键盘：开关 on 才发，off 不发；忽略 delay。宿主无需注入，但扩展需允许。\n\n已知问题：分屏转全屏时键盘退场动画残留尚未解决。0.5.34 实验未解决用户反馈的问题，不发布。'),
 'com.hua.wetypecleansix': ('WeTypeCleanSix', '0.2.0.5', '六按钮快捷栏：剪切、全选、复制、粘贴、历史、收起。保留原六按钮、丝滑光标、外侧圆角及优先级功能；不包含 buttons1 的地球/听写隐藏 Hook。RootHide arm64e，iOS 15+。历史入口需要兼容的剪贴板历史插件。\n\n与 WeTypeCleanSix（隐藏地球听写）为不同包标识；安装文件路径相同，必须二选一，不能同时安装。\n\n已知问题：本版顶部居中存在已报告的“边写边译”兼容问题，本次未修复。未新增真机验收。\n\n[精确源码与发布校验](https://huafuquan.github.io/hua/resources/wetypecleansix/)', '发布历史 Mac 构建的 0.2.0.5 原始业务载荷。仅添加与隐藏版的双向 Conflicts/Replaces；不设置 Provides，不改二进制、不重新编译。data.tar.lzma 压缩归档原字节及维护脚本保持一致。\n\n源码归档保留原构建元数据，发布控制元数据差异单列说明。\n\n### 0.2.0.1（历史）\n\n新增固定启用的丝滑光标；其余六按钮保持。'),
 'com.hua.wetypecleansix.hidebuttons': ('WeTypeCleanSix（隐藏地球听写）', '0.2.0.5+buttons1', '在 0.2.0.5 基础上隐藏键盘 Dock 左侧地球、右侧听写按钮，保留中央六按钮与底部高度。RootHide arm64e，iOS 15+。\n\n独立包标识 com.hua.wetypecleansix.hidebuttons，不作为原版自动升级。与原版共享安装文件路径，仅可二选一，不能同时安装。\n\n已知问题：本版顶部居中也存在已报告的“边写边译”兼容问题，本次未修复。未新增真机验收。\n\n[精确源码与发布校验](https://huafuquan.github.io/hua/resources/wetypecleansix/)', '发布历史 Mac 构建的 0.2.0.5+buttons1 原始业务载荷。仅改 Package、Name，并添加与原版的双向 Conflicts/Replaces；不设置 Provides。保留 data.tar.lzma 原字节、脚本、权限与所有权，不重新编译。\n\n源码保留原构建时 Package/Name，发布差异单列，不把源码归档冒充已改名的构建工程。'),
 'com.hua.systemboxappearanceaddon': ('SystemBox Appearance Addon', '0.3.4.1', 'SystemBox 外观配套扩展，支持深浅图标切换、菜单操作和图标缓存批量刷新，保留配置迁移及文件夹图标叠层转场保护。\n\n适配记录指向 SystemBox 1.5-8end。', '改为仅 arm64e，继续采用单 dylib；清理无用集合、计数器、函数指针和冗余数据，复用同次配置读取。原有功能及初始化顺序保留。\n\n本版本尚无真机视觉验收记录。'),
}
_old_sc = DATA['com.hua.screencorehelper']
DATA['com.hua.screencorehelper'] = ('ScreenCore Helper', '0.8.0+insulation100.fix2', 'ScreenCore Helper f2（0.8.0+insulation100.fix2），RootHide arm64e。依赖 mobilesubstrate、preferenceloader；推荐原版 Insulation >= 1.0.0。', '发布指定 f2 原始交付 deb；未重新编译、重包或改版本。此次仅软件源发布，未新增设备安装或测试。\n\n### ' + _old_sc[1] + '（历史记录）\n\n' + _old_sc[3])
_old_sc_f2 = DATA['com.hua.screencorehelper']
DATA['com.hua.screencorehelper'] = ('ScreenCore Helper', '0.8.0+insulation100.fix3', 'ScreenCore Helper f3（0.8.0+insulation100.fix3），PV 联动前保留原版，RootHide arm64e。依赖 mobilesubstrate、preferenceloader；推荐原版 Insulation >= 1.0.0。', '发布已验证的 fix3 原始交付 deb，非 ScreenCore PV Helper 联动版；未重新编译、重包或修改源码。此次仅软件源发布，未新增设备安装或测试。\n\n### ' + _old_sc_f2[1] + '（历史记录）\n\n' + _old_sc_f2[3])
DATA['com.hua.screencorepvhelper'] = ('ScreenCore PV Helper', '0.8.0+insulation100.link4', 'ScreenCore PV Helper L4 正式基线，RootHide arm64e。此为独立助手，不含 PV 本体；与旧 ScreenCore Helper 不可共装。依赖 mobilesubstrate、preferenceloader；推荐 Insulation >= 1.0.0。', '发布已交付的 L4 原始 deb。长按时长可点按编辑，范围 0.1–2 秒；取消不写入。通知与 URL 自动同步未实现，仍须在原插件面板手动设置。本次仅发布到软件源，未安装或新增真机测试。')
BASE = 'https://huafuquan.github.io/hua/depictions/'
root = Path('public')
out = root / 'depictions'
out.mkdir(parents=True, exist_ok=True)
for package, (name, version, description, changes) in DATA.items():
    def tab(title, text):
        return {'tabname': title, 'class': 'DepictionStackView', 'views': [{'class': 'DepictionMarkdownView', 'markdown': text, 'useSpacing': True}]}
    depiction = {'class': 'DepictionTabView', 'tabs': [tab('详情', description), tab('更新日志', '### ' + version + ('\n\n' if package in ('hua', 'hua.insulationhelper', 'com.lpmrefreshunlock.candidate', 'com.hua.screencorehelper', 'com.hua.screencorepvhelper', 'com.hua.wetypecleansix', 'com.hua.wetypecleansix.hidebuttons') else '\n\n修复软件包目录权限，恢复原始归档的权限、所有权和链接。插件功能与二进制不变。\n\n') + changes)]}
    (out / (package + '.json')).write_text(json.dumps(depiction, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
path = root / 'Packages'
paragraphs = path.read_text(encoding='utf-8').strip().split('\n\n')
seen = set()
for i, paragraph in enumerate(paragraphs):
    package = next((line[9:].strip() for line in paragraph.splitlines() if line.startswith('Package: ')), '')
    if package in DATA:
        paragraphs[i] = paragraph + '\nSileoDepiction: ' + BASE + package + '.json'
        seen.add(package)
if seen != set(DATA):
    raise SystemExit('Package mismatch: ' + repr(set(DATA) - seen))
path.write_text('\n\n'.join(paragraphs) + '\n\n', encoding='utf-8')
