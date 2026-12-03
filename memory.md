# 项目经验与工作记录

## 2026-10-14 日更权限补救与官方更新

- 用户要求处理每日汇总中的四项阻塞。普通 pull 复现 FETCH_HEAD Operation not permitted；对同一条 git pull --ff-only origin main 授权重试成功，远端已最新。该错误属于沙箱写权限问题，不能因旧会话 Never 策略而在支持授权的新会话继续跳过。
- 检查官方 Community、FAQ、Terms、Support、Download、Reviews、Pioneers 和最新开发公告。补入 2026-10-07 Fortitude / 1.43.1（账号等级 5+、Halloween、Dire Wolves、商店和修复）以及 2026-09-17 Open Range / 1.41.2 的已验证变化。
- 更新 updates、Getting Started、Greenbacks、Nellie 与 sitemap；保留真实金钱资格边界，不推断收益、确切活动结束日期或未公布数值。官方资料来源在更新页逐项链接。
- 验证：34 HTML、32 可索引页、32 sitemap URL、0 errors / 0 warnings；Node 语法、xmllint 与 git diff --check 通过。

## 2026-08-26 初始调研

- 官方站点统一使用 `Fatal Frontier 1869`，设定为 1869-1870 年阿拉斯加；“1898”目前没有对应官方结果，后续页面命名不能直接使用 1898。
- 官方 FAQ 显示：游戏为 Windows PC 独占，通过 Paydirt Launcher 下载；Early Access 从 2026 年 5 月中旬开始。
- 官方社区页在 2026 年 7-8 月仍持续发布更新，包含 Nellie Cashman、John Bannon、Lynx、Greenback 经济、金粒兑换 Claims 等内容，说明版本仍在快速变化。
- 官方社区自报已达到 1,000,000 次挖掘，并称有数千名 Pioneer；这些是官方口径，不能替代独立活跃用户数据。
- Reddit 社区页面显示约 150 名成员，Twitch 第三方统计页显示 2026 年 6 月约 26 小时观看、峰值 31 人，7 月约 315 小时、峰值 119 人；说明有真实但很小的早期社区。
- 搜索结果中暂未看到成熟的第三方 Fatal Frontier 1869 Wiki；官方 FAQ、社区公告和少量 Reddit 帖子占据主要可见内容，存在内容空位。
- 社区问题集中在：Claims 获取、淘金/Skill Check、撤离、死亡与 XP、角色差异、装备耐久、Greenbacks、启动/下载和错误处理。这些适合做第一批攻略页。
- 风险：游戏不是 Steam 分发，Windows 独占且处于 Early Access；真实现金淘金机制带来地区、年龄、身份验证、支付和信任风险。内容必须保持中立，避免收益承诺。

## 结论

先做 15-25 个英文页面的 MVP，验证 4-8 周搜索展示和社区反馈；若没有增长，再停止扩张，不要一次性铺设大量薄页面。

## 2026-08-26 域名后缀决策

- 用户询问是否使用 `.wiki` 后缀。
- `.wiki` 可以作为主域名使用；Google 官方说明新通用顶级域名不会因为后缀本身获得或失去排名优势，内容质量、相关性和用户体验更重要。
- `.wiki` 对项目定位清晰、品牌表达直接，适合早期低成本验证；缺点是部分用户对 `.com` 更熟悉，分享和信任感可能略弱。
- 当前建议优先考虑 `fatalfrontier.wiki` 或 `fatalfrontier1869.wiki`，并避免使用 `1898`，除非用户确认游戏名称确实不是官方的 `1869`。
- 如果预算允许，可同时保护一个 `.com` 域名并 301 到主站；不要让两个域名长期提供重复内容。

## 2026-08-26 团队背景与潜力判断

- 需要避免把游戏描述成“暴雪/《魔兽世界》公司开发”。官方信息显示，开发商是 2024 年成立的独立工作室 Paydirt Games；Kevin Beardslee 是 Studio Head，曾在 Blizzard 工作并参与/推动过《World of Warcraft》的原始设计，但这不是 Blizzard 的项目。
- 团队履历是潜力加分项，尤其是 RPG、在线游戏、游戏美术和支付/合规基础设施经验；但个人履历不能替代产品市场验证。
- 官方投资者页面称 Paydirt Games 已完成超过 350 万美元融资，并计划以 Fatal Frontier 1869 验证新的 skill-based、real-world-value 游戏模式；这说明项目有资金和产品野心，但融资和官方宣传仍不等同于用户规模或成功概率。
- Wiki 站点应将“WoW veteran / former Blizzard”作为背景介绍的辅助信息，不能作为核心 SEO 词或暗示官方关联。

## 2026-08-26 提现核查

- 官方 FAQ 和服务条款都明确写有真实美元提现机制，但资格不是全球开放：服务条款规定面向美国境内、年满 18 岁的合资格用户，Prospecting Mode 不适用于美国境外及 Delaware、Louisiana、Michigan、Montana、Tennessee 等州。
- 当前条款写明提现到用户本人美国 PayPal 账户，最低提现额为 5 美元；需要 KYC/身份验证，交易可能需要 5 个或更多工作日，且付费购买通常不退款。
- 官方称已有玩家提现，并在 2026 年 5 月公告中宣称已有数万美元提现；这仍属于开发商自报信息。
- 可见的独立 Reddit 反馈中，有玩家报告使用免费额度获得约 36 美元并在身份验证后几天收到 PayPal；另一名主播称大多数应付提现都收到，但也报告过提现记录遗漏和 500 错误。个案说明“有人成功过”，不能证明普遍盈利或长期兑付无风险。
- 对 Wiki 的写法：应使用“官方支持提现 / 有玩家报告成功提现”，不能写“稳定赚钱”“稳赚”或“所有地区都能提”。若实测，优先只使用免费额度、先做小额提现，不建议先投入付费 Claims。

## 2026-08-26 中文支持核查

- 截至本次核查，官方首页、下载页、FAQ、社区页和服务条款均以英文为主，未找到官方简体中文或繁体中文客户端、中文公告或中文支持页面。
- 游戏官方定位为 Windows PC，通过 Paydirt Launcher 直装；中文玩家即使能运行，也应预期需要阅读英文界面和英文社区资料。
- 服务条款对 Prospecting Mode 的资格限制为美国境内合资格用户，境外用户不可使用该现金淘金模式；因此中文攻略站不能把“中文玩家可提现”作为默认前提。
- 中文内容可以作为后续差异化方向，但应先验证中国大陆/港澳台用户是否能正常下载、游玩和获得实际支持；不建议在未验证前大规模制作中文页面。

## 2026-08-26 项目命名调整

- 用户确认项目对应的官方游戏为 `Fatal Frontier 1869`。
- 项目名称统一为 `Fatal Frontier 1869 Wiki`。
- 项目目录由 `FatalFrontier1898` 调整为 `FatalFrontier1869`；后续文件、站点品牌和域名候选均使用 `1869`。

## 2026-08-26 Wiki 布局调整

- 用户确认希望使用典型 Wiki 结构：桌面端左侧固定菜单，右侧为正文内容。
- 首版视觉从单列落地页调整为“前线日志 + 固定字段索引”框架；保留深松针绿、旧纸色、黄铜和锈红配色。
- 桌面端左栏宽 264px，包含品牌、Guides、Systems、Pioneers、Updates 和官方站入口；移动端恢复为可展开的顶部菜单。

## 2026-08-26 域名访问状态

- 检查 `fatalfrontier1869.wiki` 时 DNS 无法解析，当前域名尚未可访问。
- 本地项目未发现 `.openai/hosting.json`、Vercel、Netlify 或 CNAME 等托管/域名绑定配置；网站目前仍为本地静态站。
- `fatalfrontier1869.wiki` 仍只是 canonical、sitemap 和 robots 中使用的候选域名，不能对外宣称已经上线。
- 已启动本机临时预览服务：`http://127.0.0.1:4173/`，首页返回 HTTP 200；服务关闭后地址失效。

## 2026-08-26 官方色调参考调整

- 用户要求参考官方 Reviews 页的黑色底、金色强调和白色文字。
- 参考官方页面的黑色留白、旧金色标题、暖灰卡片和细线边框，Wiki 全站完成视觉换肤；左侧 Wiki 菜单和右侧正文结构保持不变。
- 同步更新 favicon 与 OG 分享图，使站内视觉和社交分享素材一致；保留独立非官方站点身份，不直接复制官方标识或图片。

## 2026-08-26 下载与玩家故事页面

- 首页新增官方安装入口，链接到官方 Reviews 页使用的安装地址；页面同时保留独立 Wiki 声明。
- 新增 `/reviews/money-stories.html`，集中整理官方 Reviews 页中提到真实金额或 real-value gold 的玩家引述与转述。
- 玩家故事页逐条提供官方 Reviews 链接，并额外链接官方 FAQ 与 Terms；页面明确说明这是开发者筛选的 testimonial，不是独立验证、收益平均值或收益保证。

## 2026-08-26 武器与 Build 内容核查

- 官方 FAQ 明确提到 Tutorial 会教玩家装备找到的武器；官方 Pioneers 页公开了部分角色的武器与能力，例如 Wyatt Earp 的 Justice 双管霰弹枪，以及不同角色的远程、近战、采矿、移动、潜行等加成。
- 官方 FAQ 对成长系统的表述是升级 Pioneer 后解锁 Traits，并在出发前通过 Load Out 添加额外 Traits；目前不能直接把它描述成传统的自由技能点树。
- Wiki 后续适合新增 Weapons、Traits、Loadouts 和 Pioneer Builds 页面；在游戏内数据未实测前，武器伤害、射速、耐久、掉落位置和最优加点不能写成已确认事实。

## 2026-08-26 Wiki 交互布局调整

- 用户要求参考 Task Bar Hero Wiki 的操作方式：左侧目录点击，右侧展示内容，不使用大色块承载正文。
- `script.js` 增加分组侧栏、无刷新加载静态页面内容、地址栏 history、标题/描述更新和返回前进支持；保留静态 HTML 页面以保证直接访问和 SEO 抓取。
- `styles.css` 将右侧阅读区统一为黑底、白字、金色细线和轻透明面板；移除正文区的强背景纹理和大面积彩色区块。
- 本地浏览器验证：左侧点击 `Gold & loot` 后，右侧成功切换到系统文章，地址变为 `/systems/gold-and-loot.html`，侧栏保持不变。

## 2026-08-26 侧栏图标与插图增强

- 参考用户提供的 Task Bar Hero 风格截图，将侧栏增强为“Menu 标题 + 分组标题 + 小图标方块 + 当前项高亮 + 右侧箭头”的层级；图标使用本地内联 SVG，不依赖外部图标库。
- 使用图像生成制作并接入三张原创视觉素材：首页荒野营地、Gold & Loot 页装备静物、Pioneers 页角色阵容；网页实际引用压缩后的 `assets/frontier-hero.jpg`、`assets/frontier-kit.jpg`、`assets/pioneer-roster.jpg`。
- 插图通过 `script.js` 的页面增强逻辑按页面类型插入，正文仍保留在静态 HTML 中，兼顾视觉展示和 SEO 抓取；每张图片提供描述性 alt 与图注。
- 本地浏览器验证：首页显示荒野背景与图标侧栏；Pioneers 页显示角色阵容插图；Gold & Loot 页显示装备插图；动态切换后侧栏仍保留 9 个图标入口，控制台错误为 0。

## 2026-08-26 Pioneer 角色扩展与返回入口

- 官方当前 Pioneers 页面列出 8 名角色：Wade Tornstrom、Wyatt Earp、Clara McKinley、Russell Greeneberry、Boomstick Bob、Skookum Joe Mason、Jane “Splinter” Holloway 和 Nellie Cashman；Wiki 原先只展示 4 名，属于 MVP 未补齐状态。
- 为 8 名角色分别生成原创、非官方概念肖像，并压缩为约 720px 宽的 JPEG；角色卡使用小图展示，避免图片占满正文。
- 角色卡和图片 alt 由 `script.js` 统一注入，继续保留静态页面骨架；后续应考虑把 8 名角色文字卡也写回静态 HTML，以进一步增强无脚本抓取。
- 将 `Field guide` 分组标题改为可点击的 `/guides/` Hub，并在 Guides 文章右侧目录加入 `Back to Guides` 快捷入口，解决从 `/guides/getting-started.html` 返回上级目录不够明显的问题。

## 2026-08-26 Pioneer 静态内容树

- 新增 8 个可直接访问、可抓取的角色详情页：Wade、Wyatt、Clara、Russell、Boomstick Bob、Skookum Joe、Jane 和 Nellie；URL 统一位于 `/pioneers/<slug>.html`。
- 每个角色页包含唯一 title/meta/canonical、Article 结构化数据、H1、直接答案、原创小尺寸肖像、官方能力与基础属性、适用玩法、谨慎的 Build 方向、内链和官方出处。
- `/pioneers/` 已从 JavaScript 注入的 4 卡骨架改为静态 8 卡 Hub，并增加全角色 Health、Energy、Encumbrance 对比表；卡片全部链接到角色详情页。
- `script.js` 移除动态角色卡数据，Pioneer Hub 和角色正文现在在原始 HTML 中可见；侧栏会在任意 `/pioneers/` 子页持续高亮 Pioneers。
- `sitemap.xml` 增加 8 个角色 URL。角色数值以 2026-08-26 官方 Pioneers 页公开信息为准，版本更新后需要复核。
- 本地验证通过：全站 17 个 HTML、8 个角色详情页均有唯一 H1、title、meta description 和 canonical；所有内部链接与图片目标存在，sitemap XML 有效。浏览器实测 8 张角色卡与对比表均显示，Wade 详情页可进入并返回 Hub，Pioneers 侧栏持续高亮，控制台错误为 0。

## 2026-08-26 武器、装备与 Loadout 内容树

- 新增 `/weapons/` 武器 Hub、Justice 双管霰弹枪详情页、`Tools & Equipment` 和 `Traits & Loadouts` 两个系统页；页面正文均为原始静态 HTML，并配置唯一 title、meta、canonical、Open Graph 和结构化数据。
- 左侧导航新增 `Gear` 分组，包含 Weapons、Tools & Equipment、Traits & Loadouts 和 Justice Shotgun；Systems Hub 与 Wyatt Earp 页面补充对应内链，sitemap 增加 4 个新 URL。
- 为内容组生成三张原创非官方插图：武器陈列、工具补给、出发前 Loadout，并压缩为 1200px JPEG。页面明确说明插图不是游戏模型截图。
- 内容采用 `Verified / Field data / Test needed` 状态体系，只发布官方已确认的 Justice 名称与类型、发现并装备武器、Pickaxe 获取、Traits/Loadout 与等级上限等信息；伤害、射程、弹药、耐久、掉落和 Trait 数值继续标记为待实测。

## 2026-08-26 Payout Methods 蓝海页面

- 根据关键词报告中唯一同时有真实搜索量和 KD 的词 `fatal frontier 1869 payout methods`，新增 `/money/payout-methods.html`，覆盖 PayPal、最低 $5、KYC、处理时间、地区资格、每月超过 $250 时的替代流程和常见失败原因。
- 页面明确处理官方 FAQ 与 Terms 的口径差异：FAQ 使用 bank account 和 typically same day 的宽泛表达；2026-04-11 生效的 Terms 明确写 U.S. PayPal only，并提示部分交易可能需要 5 个或更多工作日。页面采用 Terms 与实时 dashboard 优先的来源层级。
- 新增原创账簿、金粒、天平和封缄信件插图，避免使用支付品牌 Logo、夸大金额或 jackpot 视觉；页面加入 FAQPage 结构化数据、相关内链、侧栏入口和 sitemap URL。

## 2026-08-26 Cost / Is It Free 搜索意图页

- 完整复核 `/Users/zhaobingkun/doc/SEO-SITE-PLAYBOOK.md`，按手册中“定价/成本优先、一个紧密搜索意图簇、首屏直接答案、静态可抓取、Hub 双向内链、FAQ 与结构化数据”的要求创建 `/guides/is-fatal-frontier-1869-free.html`。
- 页面区分免费的基础生存游戏与可选的 Prospecting Mode 付费层；Pass、Claims、手续费、退款和新手礼包均以官方 FAQ 与 2026-04-11 Terms 为来源，并明确实时价格必须在 Game Lobby 核对。
- 不编造未公开的 Pass、Claims 或角色价格，不把“$65 free”开发者促销写成可提现现金，不把可提现支持描述成盈利保证。
- 页面包含唯一 title、meta、canonical、Open Graph、Twitter Card、Article、BreadcrumbList、FAQPage、描述性图片 alt、Guides Hub 回链、相关页面内链与 sitemap URL。
- 使用原创 1869 补给柜台插图呈现“免费生存装备 / 可选淘金装备”的区别，网页使用压缩后的 `assets/cost-and-free.jpg`。
- Guides Hub 扩展为 6 个核心入口，侧栏与 Payout 页面加入 Cost 回链；全站 23 个 HTML 的 H1、title、meta、canonical、JSON-LD、内部链接和图片目标检查无错误。桌面与 390px 手机端均无横向溢出，手机端调整为正文优先、文内目录随后。

## 2026-08-27 提现操作说明升级

- 将 `/money/payout-methods.html` 升级为 `How to Withdraw from Fatal Frontier 1869`，在原有蓝海词页面上增强操作意图，避免再建相似 URL 造成关键词互抢。
- 新增从成功撤离、Lobby 余额、Payment Dashboard、最低 $5、本人账户与 KYC，到提交并保存确认的 6 步流程，以及提现前检查清单和 `Find → Recover → Extract → Lobby` 路径。
- 重新核对官方 FAQ 与 2026-04-11 Terms：当前条款写明标准提现目的地为用户本人名下的美国 PayPal，最低 $5，部分交易可能需要 5 个或更多工作日；实际按钮与实时条款以 Game Dashboard 为准。
- title 55 字符、meta 149 字符；更新 OG、Twitter、Article、BreadcrumbList、FAQPage 和 sitemap lastmod。桌面、390px 手机端与控制台验收通过。

## 2026-08-27 How to Make Money 攻略页

- 新增 `/money/how-to-make-money.html`，覆盖 `how to make money / earn money` 意图，并与提现页分工：本页讲找金、Skill Check、撤离、成本控制和实际结果，提现页讲 Lobby 到支付账户的操作流程。
- 页面明确区分 Gold Grains、Greenbacks、普通 Loot 与已提现美元；只有 Gold 经过回收、撤离、资格与支付流程后才能形成实际提现，内容不承诺盈利。
- 加入 5 阶段赚钱路线、Pass 与 Claims 成本控制、净结果公式、角色对比、不可复用金矿地图说明、Skill Check、撤离清单、保守新手计划和停止条件。
- 角色建议只使用官方公开的 Mining Speed、Health、Energy、Encumbrance、移动、战斗与潜行数据，并明确 Mining Speed 不等于官方确认的出金率或金额加成。
- 使用内置 ImageGen 生成原创 1869 淘金计划静物插图，网页使用压缩后的 `assets/make-money-strategy.jpg`；图中没有现金堆、赌场或收益保证视觉。
- 页面已接入左侧导航、Guides Hub、Payout 相关链接和 sitemap。全站 24 个 HTML 的 H1、title、meta、canonical、JSON-LD、内部链接与图片目标检查无错误；桌面和 390px 手机端无横向溢出，控制台无错误。

## 2026-08-27 Download、Steam 与 Early Access 页面

- 新增 `/guides/download-and-early-access.html`，承接 `download`、`Steam`、`Early Access`、`release date`、`PC requirements` 和安装失败等紧密相关的访问意图，避免为信息量不足的近义词拆出薄页。
- 官方当前路线为 FatalFrontier.com 与 Paydirt Launcher，基础游戏免费，Windows PC 独占；FAQ 建议至少 16GB 内存和基础独立显卡，Early Access 于 2026-05-11 当周开始。
- 2026-08-27 未发现官方 Steam 商店页；页面将其写为“本次核查未发现”，并以 Paydirt 宣称独立于第三方应用商店的分发材料作为旁证，不写成永久不上 Steam。
- 页面提供 6 步安装流程、发布阶段表、平台与地区限制、故障排查、官方 Support 路线和 FAQPage；已接入左侧 `Frontier access`、Guides Hub、Cost 页和 sitemap。
- 使用内置 ImageGen 生成原创“前线工作台上的现代 PC”插图，压缩文件为 `assets/download-early-access.jpg`，1200×800、约 270KB；无 Steam/Windows 标识、可读文字或官方游戏素材。
- 全站 25 个 HTML 的 title、meta、canonical、H1、JSON-LD、内部链接和图片目标检查无错误；桌面和 390px 手机端无横向溢出，6 步流程与下载按钮正常，控制台无错误。

## 2026-08-27 Gameplay 搜索意图页

- 在完成 Download 页面后按用户要求自动推进下一步，新增 `/guides/gameplay.html`，承接 `fatal frontier 1869 gameplay` 及“是什么类型、怎么玩、有哪些模式、是否多人”等问题。
- 页面以官方首页、FAQ、Pioneers 与 Paydirt Games 页面为来源，明确游戏为单人 PvE 生存/探索/动作 RPG 混合体验；Tutorial 和 Open Range 有明确说明，Story Mode 只被官方引用但当前公开可用性不清楚。
- 内容覆盖 6 步 Expedition 循环、战斗与避战、Health/Energy、营地与保存、资源交易、Quest Panel、XP/Traits/30 级上限、伤势、可选 Prospecting 和两条 Extraction 路线；不编造控制、伤害、掉率或地图数据。
- 使用内置 ImageGen 生成原创雪地远征场景，包含 Pioneer、营地、挖掘点、远处野兽与 Steamer，压缩文件为 `assets/gameplay-loop.jpg`，1200×800、约 274KB；标注为非官方示意图。
- 页面加入唯一 title/meta/canonical、OG/Twitter、Article、BreadcrumbList、FAQPage、Guides Hub 卡片、左侧 Gameplay 图标入口、相关页内链和 sitemap URL。
- 全站 26 个 HTML、26 个唯一 title 和 canonical，静态 SEO、JSON-LD、内部链接和图片目标检查为 0 个问题；桌面与 390px 手机端图片、6 步流程、正文优先顺序和侧栏高亮正常，无横向溢出或控制台错误。

## 2026-08-27 上线内容批次与最终验收

- 新增 Reviews Hub 与 `/reviews/is-fatal-frontier-1869-legit.html`。Legit 页面将官方规则、独立评测、社区提现个案和仍未知的数据分层展示；结论是游戏与提现路线真实存在，但没有证据支持稳定盈利或把它视作可靠收入。
- 新增 `/guides/launcher-troubleshooting.html`，覆盖安装邮件、下载/安装阻断、登录、更新、社区报告的 500/503/504/700 错误和 Support 报告清单；只提供低风险排查，不建议关闭系统安全保护。
- 新增 `/quests/`、`/systems/claims-and-skill-check.html` 和 `/systems/greenbacks.html`，分别覆盖 Quest Panel、目标与奖励、Claim 流程、Skill Check、Greenbacks 的获取/用途/预算，以及它与可提现 Gold 的区别。
- 新增 `/about.html`、`/privacy.html` 和 `/404.html`。About 明确非官方身份、来源层级、更新与更正规则；Privacy 反映当前无分析、广告、表单和账号的静态版本，并注明上线选定托管后必须按实际配置更新；404 使用 `noindex,follow`。
- 使用内置 ImageGen 生成并压缩 5 张原创非官方插图：`assets/legit-review.jpg`、`assets/launcher-troubleshooting.jpg`、`assets/quests-guide.jpg`、`assets/claims-skill-check.jpg`、`assets/greenbacks.jpg`。均为 1200×800 JPEG，避免官方 Logo、可读界面、现金堆和收益承诺视觉。
- 左侧导航新增 Reviews、Legit、Quests、Claims、Greenbacks、Launcher fixes、About 和 Privacy，下载入口统一指向官方 `https://www.fatalfrontier.com/lpdownload`；所有 HTML 的 CSS/JS URL 增加版本号，避免浏览器命中旧导航缓存。
- 修复无刷新导航的浏览器历史 bug：此前返回键只改变 URL、不恢复右侧内容；现在返回与前进会同步恢复 URL、H1、正文和侧栏高亮。
- 新增可复用检查脚本：`scripts/audit_site.py` 检查 title/meta/canonical/OG/Twitter/JSON-LD/H1/图片 alt/内部目标/sitemap；`scripts/audit_local_http.py` 检查 sitemap 的本地 HTTP 路由；`scripts/normalize_social_meta.py` 统一社交标签、官方安装入口和资产版本号。
- 最终静态审计：35 个 HTML，其中 34 个可收录页面；34 个唯一 title、34 个唯一 canonical、34 条 sitemap；错误 0、警告 0。Node 语法与 sitemap XML 验证通过。
- 最终本地 HTTP 审计：34 条 sitemap URL 全部返回 200。浏览器桌面 1440×900 与手机 390×844 验收通过，关键插图全部加载、无横向溢出、手机菜单正常、返回/前进正常、控制台错误和警告为 0。
- 建立 `LAUNCH-CHECKLIST.md`。站内代码与内容已经 ready to deploy，但 `fatalfrontier1869.wiki` 仍无 DNS 解析，项目也没有托管绑定；正式上线还需要选择静态托管、绑定域名、启用 HTTPS、配置自定义 404、按实际托管/统计更新 Privacy，并在发布后提交 Search Console 与 sitemap。

## 2026-08-27 GitHub 仓库初始化与上传

- 用户购买 `fatalfrontier1869.wiki` 并创建 GitHub 仓库 `https://github.com/zhaobingkun/fatalfrontier1869`。
- 项目初始化为 Git 仓库，默认分支为 `main`；提交身份沿用现有项目中的 `zhaobingkun <zhaobingkun@139.com>`。
- 新增 `.gitignore` 与 `README.md`，README 记录项目定位、本地预览、审计命令、无构建部署方式和非官方声明。
- 首次提交为 `83dee8d`（`Initial launch-ready Fatal Frontier 1869 Wiki`），包含 76 个项目文件；提交前 `scripts/audit_site.py` 与 `git diff --cached --check` 均通过。
- 终端访问 GitHub HTTPS 路线超时，但现有 GitHub SSH 身份验证成功，因此远端使用 `git@github.com:zhaobingkun/fatalfrontier1869.git`。
- 确认远端为空后，将本地 `main` 成功推送到 `origin/main` 并建立跟踪关系。

## 2026-08-27 每日官方更新定时任务

- 在 Codex 定时任务列表创建并启用 `Fatal Frontier 1869 daily official update`，automation id 为 `fatal-frontier-1869-daily-official-update`。
- 任务按 Asia/Shanghai 本地时间每天 09:00 运行，使用 `gpt-5.6-luna` 与 high reasoning。
- Codex 保存的旧项目仍指向 `/Users/zhaobingkun/dev/FatalFrontier1898`，因此该任务采用本地 projectless cron，并在任务提示中强制进入真实 Git 仓库 `/Users/zhaobingkun/dev/FatalFrontier1869`，避免更新旧 MVP 目录。
- 每天检查官方 Community、FAQ、Terms、Support、下载、Reviews、Pioneers 与补丁来源；只有新的可验证官方变化才更新页面、运行 SEO/语法/XML/diff 审计、提交并推送 `origin/main`。
- 无官方变化时不修改文件、不更新 memory、不提交、不推送；发现用户未提交改动、拉取失败或验证失败时停止并报告，禁止 force push、reset hard、覆盖或删除用户文件。

## 2026-08-27 Google Analytics 4 接入

- 按用户提供的 GA4 Measurement ID `G-KMLT9384LR`，将标准 Google tag 写入全站 35 个 HTML 的 `</head>` 前；每页恰好一份 loader 和一份 config，包含 `404.html`。
- `scripts/normalize_social_meta.py` 增加幂等注入逻辑，重复运行不会产生重复统计代码；`scripts/audit_site.py` 增加 GA loader 与 config 的完整性/唯一性检查，避免后续新增页面漏装或重复安装。
- `privacy.html` 和 `about.html` 已按实际配置更新，披露 Google Analytics 4、可能使用的 cookies 或类似存储、常见技术数据、Google Privacy Policy 与官方 opt-out 工具；不再保留“无 analytics”的旧说法。
- 接入后全站审计仍为 35 个 HTML、34 个可收录页面、34 个唯一 title/canonical、34 条 sitemap，错误 0、警告 0；JavaScript 语法、sitemap XML 与 Git diff whitespace 检查通过。

## 2026-08-27 PSI 第一轮性能优化

- 基线报告：桌面 Performance 97、Accessibility 94；移动 Performance 60、Accessibility 95。移动端 FCP 3.5s、LCP 5.1s、TBT 210ms、CLS 0.165，主要瓶颈为 Google Fonts 跨域渲染链、CSS 背景首屏图发现较晚、字体/媒体布局变化和第三方统计脚本。
- 按用户确认，第一轮保持 GA4 `G-KMLT9384LR` 与 Cloudflare Insights 不动，只处理字体、LCP、CLS、CSS 和无障碍。
- 将 Rye、Space Grotesk、Barlow Condensed、DM Mono 的 Latin WOFF2 本地托管，移除 `fonts.googleapis.com` 与 `fonts.gstatic.com` 依赖；全站预加载首屏 Rye 和 Space Grotesk，字体保留 SIL Open Font License 1.1 说明。
- 首页 `frontier-hero.jpg` 从约 272KB 转为桌面 `frontier-hero.webp` 约 84KB、移动 `frontier-hero-mobile.webp` 约 32KB；使用 `image-set()` 保留 JPEG 回退，并按 860px 媒体条件在 HTML 中预加载对应 WebP。
- 页脚版权行颜色改为 `#aaa39a`，修复 PSI 报告的 3 个低对比度元素；全站品牌首页链接删除与可见文本不一致的 `aria-label`，使用链接文本作为无障碍名称。
- 动态插图补充固有尺寸、lazy loading 与 async decoding，插图区增加 3:2 aspect ratio；本地 390×844 验收无横向溢出并正确加载移动首屏图。
- 新增 `vercel.json`，为 `/assets/fonts/*` 配置一年 immutable 缓存；资源版本更新为 `20260827c`。审计脚本新增外部 Google Fonts 残留与关键本地字体检查。

## 2026-08-28 PSI 第二轮安全性能优化

- 第一轮上线后的 PSI 复测：桌面 Performance / Accessibility / Best Practices / SEO 全部 100；移动 Performance 77，其余三项 100。移动 FCP 3.1s、LCP 4.2s、TBT 50ms、CLS 0，较首轮基线已有明显改善。
- 剩余首要瓶颈是首页 `styles.css` 渲染阻塞（PSI 估算约 600ms）及 CSS 发现后的 5 个 Barlow Condensed / DM Mono 字体请求；GA4 仍约 70KB 未使用 JavaScript，并出现约 42ms 强制重排。
- 用户同意在无明显风险前提下继续。采用可回退方案：仅首页内联现有完整 `styles.css`，内页继续使用带版本号的外部样式；不做关键 CSS 自动裁剪，避免漏样式和交互回归。
- 新增 `scripts/inline_home_css.py`，每次 CSS 变更后将其同步进首页；`scripts/audit_site.py` 会检查首页只有一份内联样式、无外部阻塞 CSS，且内联内容与 `styles.css` 完全一致。README 已记录同步命令。
- Barlow Condensed 统一使用 600，DM Mono 统一使用 400，将这两组字体的潜在网络请求从 5 个降为 2 个；Rye 与 Space Grotesk 保持不变，未改变页面排版体系。
- 资源版本更新为 `20260828a`。本地首页确认没有 stylesheet link，完整内联 CSS 生效；桌面 1280px 与手机 390×844 均无横向溢出，手机菜单正常，实际请求只包含 Barlow 600 与 DM Mono 400。
- GA4 `G-KMLT9384LR` 和 Cloudflare Browser Insights 在本轮代码发布中保持不变。后续只有在 Cloudflare Zaraz 预览/实时数据确认 page_view 正常且无重复后，才移除页面内 gtag；无法验证时维持当前实现。
- 安全优化提交 `9510447`（`Remove homepage render blocking CSS`）已推送到 `origin/main` 并由 Vercel 自动部署。生产首页已确认返回 `<style id="site-css">`、四组最终字体声明和原 GA4 loader；Barlow 600 字体响应带 `Cache-Control: public, max-age=31536000, immutable`。
- Cloudflare 控制台在自动化只读检查中持续超时，Google PSI API 复测也在 90 秒后超时；因此没有尝试发布 Zaraz、关闭 Browser Insights 或删除 gtag。这里按“无法验证就不切换”处理，避免统计丢失或重复 page_view。

## 2026-09-04 内容丰富与官方更新批次

- 用户授权今天直接完成并上线一版，后续推进不再中途询问；本批次选择加深现有页面，而不是为了词数批量制造薄 URL。
- 根据只读内容审计，首页从约 593 词补到约 772 词；Updates、Reviews、Pioneers、Weapons Hub 分别补充更新证据、证据分层、角色路线与武器资料边界；8 个 Pioneer 详情页都增加了实战使用建议。
- Updates 新增 2026-09-01 官方 Community 记录：开发者称 8 月 Pioneers 提取金额超过 $100,000，并明确标注为 developer-reported aggregate，不写成个人收入、平均收益或盈利保证；页面链接回官方公告并注明核查日期。
- 使用 ImageGen 生成原创非官方更新日志静物插图，压缩为 `assets/update-log.jpg`（1200×800），带尺寸、lazy loading、async decoding、alt 与图注；不含官方 Logo、可读界面或现金收益承诺视觉。
- 新增可复用脚本 `scripts/enrich_content.py`，用于幂等补充本批次内容并更新 sitemap lastmod。SEO 审计仍为 35 个 HTML、34 个可索引页面、34 个唯一 title、34 条 sitemap、0 errors、0 warnings；本地 HTTP 检查 34/34 返回 200，桌面与 390px 移动端新增 Updates 页面显示正常。
- 仍遵守“未知就标未知”：武器伤害、射程、装填、耐久、获取位置和收益分布没有官方完整数据时不做数字猜测；所有新内容仍保持非官方 Wiki 身份与来源分层。

## 2026-09-08 GSC 实时快照

- 通过已登录的 Google Search Console 直接核查 `sc-domain:fatalfrontier1869.wiki`；报告显示“上次更新日期：6 小时前”，但当前可用数据仍只到 2026-09-06，没有 09-07 或 09-08 的搜索数据。
- 最近 7 天（2026-08-31 至 2026-09-06）：8 clicks、310 impressions、CTR 2.6%、平均排名 6.7。过去 3 个月页面总览：12 clicks、442 impressions、CTR 2.7%、平均排名 9.1。
- 最近 7 天页面表现：`money/how-to-make-money.html` 2/73、`guides/is-fatal-frontier-1869-free.html` 2/49、`guides/launcher-troubleshooting.html` 2/27、`money/payout-methods.html` 1/38；Legit 页 0/48、平均排名 7.5；`systems/gold-and-loot.html` 0/20；download 页 0/16；greenbacks 页 0/16。
- Legit 页单独过滤后，已显示的真实查询为 `fatal frontier 1869 scam`（2 impressions）与 `does fatal frontier pay real money`（1 impression），均 0 clicks；后续若优化 CTR，标题与 description 应优先回应 scam / real money 疑问，但不要写成收益承诺。
- 最近 7 天站点查询还包括 `fatal frontier 1869 cost`、`fatal frontier 1869 steam`、`when did this game release`、`how much is 1000 greenbacks worth` 等，说明 cost、platform、release、currency FAQ 是早期长尾入口。
- HTTP 首页当前返回 308 Permanent Redirect 到 HTTPS，HTTPS 返回 200；sitemap 仍统一 HTTPS。GSC 同时出现 http 与 https 首页记录属于历史/规范化收敛过程，当前没有证据表明需要更换跳转规则。

## 2026-09-09 GSC 驱动的 CTR 与 Launcher 优化

- 根据真实 query 明细，Legit 页不再把页面平均排名误读成 `is fatal frontier 1869 legit` 单词排名；优先承接已经接近首页的 `scam`、`pay real money` 与相关 legitimacy 意图。
- Legit 页采用 Title `Fatal Frontier 1869 Legit or Scam? Real Payout Evidence`，同步改写 Meta、OG、Twitter、H1、首屏结论、H2 和 FAQ schema；结论明确“游戏与提款机制真实存在，但盈利和普遍成功未被证明”，避免把 payout 写成收益承诺。
- 暂不拆分新的 scam、real-money 或 payout-proof 页面，避免与现有 Legit、Payout Methods、How to Make Money 页面争抢相同意图；后续以 GSC 完整 query 数据决定是否拆页。
- Launcher 页保留已有高 CTR 的 Title `Fatal Frontier 1869 Launcher Not Working — Fix Guide`，新增快速故障矩阵、startup crash、stuck download/update、证据保留与安全上报内容，正文约 1450 个可见英文词。
- Guides Hub 与 Download / Early Access 页新增描述性上下文内链指向 Launcher 故障页；FAQ/HowTo JSON-LD 与 sitemap lastmod 同步更新。全站审计 35 个 HTML、34 个可索引页面、0 errors、0 warnings，本地 sitemap 34/34 URL 返回 200；桌面和 390px 移动端无横向溢出。


## 2026-09-15 实用图解与证据检查清单批次

- 用户希望优先制作别人没有的实用内容；本批次加深现有五个意图页面，不新增重复 SEO URL，不做未经记录的“实测”宣传。
- 官方 FAQ、Terms、Support 与 Pioneers 重新核查；提现分阶段检查引用 Terms 第 3、6 节，保留 FAQ“通常当天”与 Terms“可能五个或更多工作日”的差异，强调不是付款保证。
- 新手页新增可勾选学习任务、可观察完成条件及 Save/Extraction 区别；撤离页新增南岸轮船/西岸信号火 SVG 示意与需求对照，不提供伪造坐标、救援计时或最短路线。
- Launcher 页新增截图采集/隐私遮挡示意、各故障阶段需保留的证据和可下载空白 support-report；它不是当前客户端截图，未产生虚假错误码或真实账户/收据。
- Equipment 页新增武器、Justice、Pickaxe、Pass/Claims 的用途比较及同版本控制变量测试方法；没有虚构伤害、重量、装填、收益或最佳装备评分。
- 核查发现官方 Pioneer 属性已不同于旧记录；本轮已同步 Pioneers Hub、Wade、Wyatt、Clara、Russell、Boomstick Bob、Skookum Joe、Jane 和 Justice 关联段落：Wade +5% Melee / +1 Day View，Wyatt 100/110/100，Clara 75/80/70，Russell +25% Mining / +1 Sprint / +1 Stealth，Bob 80 Energy 且含 +10% Ranged，Skookum Joe +2 Move，Jane +2 Day View。
- 使用 frontend-design 的现有视觉约束：黑底、金线、白字、轻量代码原生图解；选择 SVG 而非 AI 伪截图。原始 HTML 保留正文、对照、检查表及证据边界，原 GA4 不改动。
- 浏览器验收发现旧桌面固定侧栏内容约 1850px，但 900px 窗口下 overflow-y 为 visible，导致下方菜单不能点击；本轮补充桌面侧栏滚动及手机展开菜单最大高度，维持菜单分组和内容切换方式。
- 手机视觉复查发现 grid 子项 article 的 min-width:auto 会被 520px 表格撑宽；site-shell 的 overflow:hidden 使只测 document.scrollWidth 的检查误报正常。补 article min-width:0，并增加正文/表格外层边界检查，宽表格仅在自身区域横滑。
- 用户追加要求修正 Codex 项目名称；实际 Git 目录已为 /Users/zhaobingkun/dev/FatalFrontier1869，旧 1898 目录不存在，网站正式名称已正确。尝试备份并修改保存配置后，运行中的 App 又恢复旧 name/rootPaths；因此侧栏改名尚未完成，不再反复修改内部配置，需要通过 App 重新添加正确目录并保留当前任务。

## 2026-09-17 真实客户端证据采集准备

- 仓库中没有 Windows 客户端截图或录屏，现有 JPG/WebP 均为原创说明性插图，未把任何素材改标为实测。
- 新增真实截图 runbook 与 manifest，覆盖 Launcher、第一局、撤离、装备、Traits、Quest 和提现共 22 个证据编号；原图目录被 Git 忽略，发布前必须遮挡隐私并移除元数据。
- 错误只记录自然发生的问题；不因编辑购买 Claims、绕过资格或提交身份材料。真实素材到位前继续保留“编辑示意，非客户端实测”的标注。
- 9 月 17 日 GSC 导出过去 28 天共 22 clicks、703 impressions、CTR 3.13%。9 月 7–14 日为 10 clicks / 261 impressions / CTR 3.83%，高于截至 9 月 6 日的 2.71%；真实截图优先投向 Getting Started、Extraction、Legit 和 Launcher。
- 在用户没有 Windows 客户端素材的情况下，改用可合法嵌入的公开实机视频，不复制或下载第三方帧图。Getting Started、Extraction、Payout 三页分别嵌入同一独立完整流程视频的 Tutorial（14:13）、Extraction（1:33:38）和 Cash-out（1:38:21）章节。
- 每个视频都标明作者、发布日期、第三方来源与证据边界；Cash-out 明确不是审计收据、平均收益或盈利承诺。使用 `youtube-nocookie.com`、lazy iframe、16:9 响应式布局，并在 Privacy 页披露嵌入可能向 Google/YouTube 发送技术数据。

## 2026-09-24 官方 Discord 路由更新

- 每日自动化早晨因 `.git/FETCH_HEAD` 权限阻塞；汇总补跑用授权的同一条 `git pull --ff-only origin main` 成功，仓库已是最新状态。
- 官方 Community 首页当前新增并突出 `JOIN THE OFFICIAL FATAL FRONTIER 1869 DISCORD`，公开邀请链接为 `https://discord.gg/SpQ62ksxS`，用途包括开发者交流、错误反馈、功能建议和更新消息。页面未显示这段公告的独立发布日期，因此站点只记录 2026-09-24 核验日期，不编造发布日期。
- `updates/` 增加官方 Discord 说明与事实边界；Launcher 排错页把泛化的 Discord 提示更新为官方邀请链接，同时继续要求账号、支付和身份问题走正式 Support。
- 官方 FAQ、Terms、Support、Download、Reviews 和 Pioneers 同步复核。FAQ 当前保存远征的说明已被现有 Getting Started 页面覆盖；开发者宣传数字和资格比例未扩写为独立事实。

## 2026-09-26 AdSense 低价值内容预审

- 全站静态审计仍为 35 个 HTML、34 个可索引页面、34 个唯一 title/canonical、34 条 sitemap、0 errors、0 warnings；未发现 AdSense 代码或 `ads.txt`，当前只有 GA4。
- 正文扫描显示主力攻略约 700–2,100 词，具备明显的原创说明、流程、限制和来源；页面两两词集相似度未发现高于 0.55 的组合，因此整站不属于明显的批量重复内容。
- 主要低价值风险集中在少数页面：Money Stories 主要整理开发者 testimonials，Justice 武器页已确认信息较少，8 个 Pioneer 详情页约 335–392 词且共享两句模板化提示。Hub 与 Privacy 虽较短，但属于导航或政策页，不应靠填字扩充，也不建议放广告。
- 更大的 AdSense 风险是现金游戏分类。Google Publisher Restrictions 将“付费或投入价值以赢取真实金额/奖品”的网络游戏列为 online gambling 范畴；教育说明可不受限，但推广、聚合或直接引导参与的页面可能限制广告。站内 money、payout、claims、legit 和 money-stories 页面应保持教育与风险说明，不做收益承诺，并优先设为不投放广告；敏感页不应使用强下载 CTA。
- 申请前优先补一个真实可用的站点联系渠道；对 Money Stories 和 Justice 页面选择补充独立实测证据，或合并后 301，避免仅靠改写官方资料维持单页。角色页应增加各自独有的实测、对照或版本截图，而不是机械加字。
- AdSense 获批后再使用真实 publisher ID 生成 `ads.txt`，同步更新 Privacy，并为 EEA、UK、Switzerland 流量配置 Google 认可的 CMP。404、About、Privacy、短 Hub、现金/提现/Claims 等敏感页面应默认排除广告，优先在完整的新手、玩法、排错和装备攻略上手动投放。
- 若审核失败，必须先保存 AdSense 后台的原文原因和截图再修：`low value content` 走合并/补证据/去模板路线；policy restriction 走敏感页广告排除与去推广路线；ownership/crawler 则单独检查验证代码、HTTPS、robots 和 Cloudflare。不要只增加字数后反复送审。

## 2026-09-26 AdSense 申请前低价值内容清理

- 将主要依赖开发者 testimonials 的 `/reviews/money-stories.html` 合并进 Legit 证据页的 `#testimonials` 章节；将信息不足的 Justice 独立武器页合并进 `/weapons/#justice`。Vercel 为两个旧 URL 配置永久跳转，站内导航、正文内链、页脚和 sitemap 不再指向旧页。
- Legit 页现在把官方精选 testimonial、独立评测、Reddit 个案、Terms 与未知数据放在同一证据层级中，避免单独成功故事看起来像收益样本；Weapons Hub 直接展示 Justice 已确认字段、未知字段和为什么不保留薄独立页。
- 8 个 Pioneer 详情页分别增加角色特定的选择场景、同类角色对比、停止条件或控制变量测试规则；正文约 450–560 词。原先 8 页完全相同的两句 Build rule 已全部改为角色专属规则，长句重复扫描未再发现跨页重复。
- 新增 `/contact.html`，通过公开 GitHub Issues 接收纠错、坏链、来源与署名问题；页面明确禁止提交密码、支付记录、余额或身份文件，并把账号/付款问题路由到官方 Support。Contact 设置 `noindex,follow`、不进 sitemap；About、Privacy 和动态左侧菜单均提供联系入口。
- 当前全站为 34 个 HTML，其中 32 个可索引内容页、Contact 与 404 两个预期 noindex 页；sitemap 32 条。`scripts/audit_site.py` 明确允许这两个 noindex 页面，最终静态审计 0 errors / 0 warnings，Node、sitemap XML、Vercel JSON 与 diff whitespace 均通过，本地 sitemap 32/32 URL 返回 200。
- 申请 AdSense 时仍应避免在 money、payout、claims、legit/testimonials、Privacy、About、Contact、404 和短 Hub 页面投放广告；优先只在完整玩法、新手、撤离、排错与装备攻略上投放。`ads.txt` 必须等真实 publisher ID 后再生成。

## 2026-10-17 GA4 驱动的导航优化

- 根据 GA4 年初至今报表（2026-01-01 至 2026-10-17）：436 active users、20 returning users、平均参与时长 19 秒、key events 为 0；Organic Search 平均参与时长 35 秒，高于 Direct 的 9 秒。首页有 326 次 views、71.4% bounce；Free 页 32 次 views、71.0% bounce；Claims 页 28 次 views、66.7% bounce；Legit 页 27 次 views、72.0% bounce。该数据只用于优化导航和测量，不作为内容事实或收益证据。
- 首页 hero 现在优先引导 Getting Started 和 Free guide，保留官方 Download 入口；新增 Quick answers 四个入口，直接连接新手、免费/付费、Claims/Skill Check 与 Extraction。
- Free、Legit、Claims 三个高意图页面新增下一步 callout，加强同主题内链，但未新增 SEO URL、未制造薄页，也未改变提现、收益和 Early Access 的风险边界。
- `script.js` 新增只读 GA4 事件：`internal_article_click`、`official_download_click`、`official_support_click`、`official_discord_click`、`contact_issue_click`；其他外链归为 `outbound_link_click`。只发送页面路径、页面标题、链接文本、目标 URL/域名，不发送凭证、账户信息或表单内容。README 已记录事件用途、UTM 建议和 key-event 设置边界；GA4 后台开关未在本轮自动修改。
- 资源版本统一到 `20261017a`。验证通过：`python3 scripts/audit_site.py`（34 HTML、32 indexable、0 errors、0 warnings）、`node --check script.js`、`xmllint --noout sitemap.xml`、`git diff --check`；授权重试的本地 HTTP 审计为 sitemap 32/32 返回 200。Frontend-design skill 仅用于保持既有黑底、金色、白字 Wiki 体系和响应式卡片结构，不新增未经授权的官方素材。

## 2026-12-02 官方条款、礼包与模式更新

- 复核官方 Terms、FAQ、Support、Community、Events、Download 与 Pioneers。Terms 当前标注 2026-11-27 生效；现有 U.S. PayPal、$5 最低提现、可能 5 个或更多工作日、$250 月度替代路由等支付规则仍在。
- 新条款明确：连续 90 天未登录可被视为 dormant，Paydirt 保留关闭休眠账号的权利，账号关闭会没收虚拟货币和虚拟资源；玩家还必须使用最新受支持客户端，持续使用过期客户端可能触发限制、调查或账号处理。提现页、Legit 页、Launcher 排错页与 Updates 已加入事实边界和实用提醒。
- 官方 FAQ 当前新手礼包已由旧记录的 `$65 / 72-hour Pass / 80 Claims / 1,500 Greenbacks` 改为 `$45 / 7-day Pass / 80 Claims / 500 Greenbacks`。Free、How to Make Money 与 Greenbacks 页面已同步，继续强调促销价值不是可提现现金且必须以 Game Lobby 为准。
- FAQ 当前明确四种模式：Tutorial、Open Range、Fortitude（Account Level 5+）与 Pioneer’s Wake（Account Level 10+）；Gameplay 页移除已过期的 Story Mode 未确认表述，并补充后两种模式的门槛和死亡/撤离边界。
- 不新建薄页面；更新集中于现有 Payout、Cost/Free、How to Make Money、Greenbacks、Gameplay、Launcher、Legit 与 Updates 页面，结构化数据 `dateModified` 和 sitemap lastmod 同步为 2026-12-02。
- 新增幂等脚本 `scripts/update_december_official_sources.py`，使用精确替换和断言；连续运行两次不会重复插入内容或目录项。

## 2026-12-03 官方 FAQ 冲突与 Discord 邀请修正

- 今日复核官方 Community、FAQ、Terms、Support、Download、Events、Reviews 与 Pioneers；Terms 仍为 2026-11-27 生效，Events 仍显示 $45 新人礼包与已结束的 October Gold Draw，没有新的补丁公告。
- 官方 Community 当前公开 Discord 邀请已从旧记录 `https://discord.gg/SpQ62ksxS` 更换为 `https://discord.com/invite/qA4gpWAA7Z`。Updates 与 Launcher 排错页同步使用当前官方地址；历史记录保留旧链接以说明变更。
- 官方 FAQ 对 Pioneer’s Wake 门槛自相矛盾：模式说明段写 Account Level 5+，Game Lobby 段写 Level 10+。Gameplay 可见表格、FAQ JSON-LD 与 Updates 不再选定其中一个数字，而是明确标记冲突并要求以当前 Game Lobby 为准。
- Gameplay、Launcher 与 Updates 的 `dateModified` 和 sitemap lastmod 更新为 2026-12-03；新增幂等脚本 `scripts/update_december_3_source_corrections.py`，连续运行两次无重复修改。
