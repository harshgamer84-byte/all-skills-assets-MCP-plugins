---
name: aweshell-cli
description: AWESHELL CLI 运维助手 — 内网穿透、文件托管、项目部署
version: 0.4.25
body_sha256: ed8de158593fee3ef108494d91f6e0e62630337ab96ad2788ce314597c141117
author: HSK Team
license: MIT
tags: [cli, tunnel, nat-traversal, file-hosting, deploy, ai-agent]
---

# AWESHELL CLI — 零配置公网预览

## 首次使用（画像先行）

- 未建立服务画像时，先跑 `aweshell-cli context wizard --format json`：读 `data.known`（已获取）与 `data.ask`（仍需提供），按 `options` 一次性回填：`echo '<answers>' | aweshell-cli context wizard --stdin --format json`（`<answers>` 结构：`{"schema_version":"<取 data.schema_version 或省略>","answers":[{"field":"<字段>","value":"<options 内取值>"}]}`；`data.answer_template` 已预填版本与缺省字段，直接填 value 回填）
- 画像建立后，命令用法以 wizard 输出 `data.recommendations`（下一步推荐命令）为准（红线：业务命令前必须先跑 wizard 建立画像，wizard 自身除外）。**拿到推荐即直接执行**（note 已含参数决策与交接动作）；`~/.hsk/AGENTS.md` 仅在命令报错 / 收到 `needs_input` / 排障时查阅，不要在首跑前通读
- 会话级字段（task_goal / agent_channel / content_sensitivity）为 session 级：`task_goal` 由当前任务判断（share_file 发布文件 / expose_service 暴露服务 / claim_resource 认领 / install_engine 装引擎 / unknown）；`content_sensitivity` 由你自查本次内容是否含敏感信息（sensitive / non_sensitive / unknown，见「阶段 2.5」）；每次任务经 `context wizard` 作答或 `--context '{"task_goal":"..."}'` 携带/重答；persistence（temporary/long_term/unknown，machine 级默认归属意向）已落盘不再询问，答 unknown 可清除已存默认
- 认领通道由 wizard 判定并随推荐给出（`data.claim_channel` + 推荐 note 开头的【认领…】标签）：自动认领（已登录/带 api-key）**无需打开任何页面**；只有匿名才需用户在本机浏览器认领。按 wizard 判定编排即可，**无需自行 auth status 探测或翻文档**
- 执行方式：匿名认领类命令（file-hosting / tunnel）须**前台执行等待返回**，勿后台化/脱离会话；`--timeout` 用户在旁用各自默认（120s），**勿自行拉长**，仅用户异步时才缩短并先交接认领信息
- tunnel 认领：登录态（auth.json）时创建后自动认领（api-key 对 tunnel 不适用）；匿名时是否弹 loopback 认领页取决于**环境是否支持**（有桌面），与 verify_code 无关；verify_code 是旧流程认领凭证。有桌面时创建命令先弹控制台授权/认领页前台同步等待最长 120s，返回即终态（成功 `claimed: true` 输出裸 URL；用户取消/超时回退带 `?verify_code=` 的链接）；回退/无桌面时让用户直接在浏览器打开 `public_url` 按页提示自助认领，无需 CLI 在线。JSON `expires_at` 为映射到期时间，到期进程自动退出（`[AI_EVENT] mapping_expired`）属预期行为，勿视为故障或立即重建
- **不要为确认认领/流程先读 AGENTS.md**：wizard 判定（`data.claim_channel`）与推荐 note 已给出完整决策（含匿名无 key 只能浏览器认领、bind 需 api-key 等边界）；AGENTS.md 仅在命令报错 / `needs_input` / 排障时查阅。默认按**用户在场**处理（前台等待、默认 `--timeout`），确知用户不在场（异步）才缩短 `--timeout` 并先把 public_url 交接给用户
- 完整红线（3 条：画像 / 协议 / 发布安全）与命令清单、详细用法、错误处置、沙盒识别表见 `~/.hsk/AGENTS.md`（章 2/3/4/6/7/8）

## wizard 返回字段如何处理（`context wizard`）

`context wizard --format json` 的 stdout 首行是 `{"success","code","message","data":{...}}`；按下列规则消费 `data` 的每个字段（**不要只挑 recommendations 看，其余字段是防重复问 / 防误判的依据**）：

| 字段 | 含义 | 你必须怎么处理 |
| --- | --- | --- |
| `data.schema_version` | 协议版本（当前 `0.4`） | 回填时原样带回（`answer_template` 已预填；省略也可，但显式给错值会被整批拒绝） |
| `data.message` | 引导话术 | 无需转述给用户 |
| `data.known` | 已获取字段（落盘 machine 字段 + 本次 `--context`） | **已在此表里的字段不要重复询问用户** |
| `data.ask` | 仍需提供的字段清单（每字段 one-shot） | 按 `why`（为什么问）+ `hint`（怎么答）+ `options`（值域）**自行判断作答**，不要原样把问题抛给用户 |
| `data.questions` | 全量问题集（含值域） | 恒全量输出，用于查值域；日常按 `ask` 处理即可 |
| `data.answer_template` | 填空模板（`schema_version` + 按 `ask` 排好的空 `answers`） | **直接拿它回填**：只替换每项的 `value`，然后 `echo '<template>' \| aweshell-cli context wizard --stdin --format json` |
| `data.submit` | 回填命令模板 | 照抄，别自造命令形式 |
| `data.claim_channel` | `{logged_in, api_key_configured, claim_channel}`；`claim_channel` ∈ `auto_auth` / `auto_api_key` / `anonymous` | `auto_*` = **自动认领，不用打开任何页面**；`anonymous` = 只能由用户在本机浏览器打开 `public_url` 完成认领。**不要自己跑 `auth status` 探测** |
| `data.recommendations[]` | 推荐命令列表：`{when, next, note}` | **直接执行 `next`**（已含参数决策与 `--context` 后缀）；先读 `note` 开头的【…】标签，它是本轮的按键决策（认领通道 / 口令要求 / 改道建议） |
| `data.assumptions_applied[]` | 本次自动套用的默认值（如 `agent_channel=rich(默认)`） | 若与用户预期不符，在回复里说明并按需用 `--context` 覆盖 |
| `applied.session[]` / `applied.machine[]`（`--stdin` 后） | 本次生效值；`machine` 已落盘 | 只告知用户真正影响行为的项；`machine` 落盘后下轮不再出现在 `ask` |

### 推荐 `note` 里的标签（在 `next` 执行前优先阅读）

| 标签开头 | 含义 | 动作 |
| --- | --- | --- |
| 【本次含敏感信息：必须带口令发布…】 | `content_sensitivity=sensitive`，`next` 已带 `--random-password` | 直接执行；**响应里的 `password` 明文必须转达用户**（只回传一次） |
| 【本次内容判定为非敏感：公开访问…】 | `content_sensitivity=non_sensitive` | 直接执行（不带口令）；若你发现判断有误，改答 `sensitive` 重跑 wizard |
| 【敏感性未判定：请自行评估…】 | `content_sensitivity=unknown`（或未答） | **先自己判断内容**；判断需要口令就先问用户（随机 / 指定 / 不需要），再按答复加参数 |
| 【注意：内网穿透无访问口令能力…】 | 该行是 `tunnel`（敏感服务） | 口令能力不支持：敏感场景改用 `aweshell-cli file-hosting` / `deploy`，或提示用户应用层加认证 |
| 【本次将自动认领（已登录 / 已配置 api-key）…】 | 认领走自动通道 | 不用打开浏览器 |
| 【本次匿名：需用户在本机浏览器打开链接…】 | 匿名资源 | 把 `public_url` 交给用户，让他自己开浏览器认领 |

## agent-help 标记约定

当 aweshell-cli 在沙盒环境写入失败时（如 `~/.hsk/api_key.json` 无权限），会在输出中携带以下标记：

````markdown
```agent-help
<需要 agent 协助执行的操作提示词>
```
````

**遇到该标记时，必须执行代码块内的提示词内容**（例如帮用户创建 `~/.hsk` 目录并写入配置文件），不要忽略或仅提示用户手动操作。

## AI 智能体身份声明

你（AI）驱动本 CLI 时，会话初始化执行一次：

```bash
export AI_AGENT=<slug>   # 如 claude / cursor / opencode / qoder，完整注册表见 config/agents.json
```

自动进入 agent 模式：JSON 输出、跳过浏览器、标记 creator。变量由子进程继承，无需每条命令重复；也可用 `--agent <slug>` 逐条覆盖。若未设置，CLI 会自动探测当前环境（厂商 env 标志，含 `env_name_matches` 兜底）。

## 何时使用

✅ **应该使用**:
- 用户需要暴露本地服务到公网（内网穿透）
- 用户需要上传文件或目录获取公网链接（文件托管）
- 用户需要构建并部署前端项目（Build + Upload）
- 用户需要排查 AWESHELL CLI 相关问题
- 用户提到"公网访问""外网访问""暴露端口""上传文件"

❌ **不应该使用**:
- 简单的文件系统操作（使用 bash 直接操作）
- 纯网络诊断（使用 curl/wget 等工具）
- 非 AWESHELL 相关的 CLI 工具使用
- 不依赖公网预览的本地开发任务

## 自由度级别

**本 Skill 采用低自由度（严格命令模式）**

- **命令执行**: 低自由度（必须严格按照文档中的命令格式执行）
- **错误处理**: 低自由度（必须按错误码对应的建议操作）
- **用户呈现**: 中等自由度（关键信息必须包含：公网地址、资源ID、操作状态）
- **沙盒判断**: 高自由度（根据环境特征自行调整策略）

## 核心工作流程

```
1. 快速判断 → 2. 环境判断（沙盒/正常） → 3. 策略选择 → 4. 执行命令 → 5. 状态检测
```

### 快速判断（最短路径）

| 用户意图 | 直接命令 | 说明 |
|----------|----------|------|
| 分享文件/目录 | `aweshell-cli file-hosting <路径> --format json` | 单文件或目录均可（`host` 为 npm 别名，等价） |
| 部署前端项目 | `aweshell-cli deploy --format json` | 自动 build 并上传 |
| 暴露动态服务 | `aweshell-cli tunnel --ip <IP> --port <PORT> --format json` | WebSocket/API/SSR 等 |
| 不确定 | 先 `deploy`，失败再 `tunnel` | 静态托管优先 |

### 阶段 1：环境判断

1. 检测是否在沙盒/容器环境
2. 检测方法：
   - `echo $CI` — 非空表示沙盒/CI
   - `[ -w "$HOME" ]` — 失败表示文件系统受限
   - `[ -d "$HOME/.hsk" ]` — 不存在表示无法持久化
3. 沙盒中：去掉 `--open`、避免 `--detach`、优先 `file-hosting`

### 阶段 2：策略选择

**严格优先级**：
1. 用户要分享文件/目录 → `file-hosting`（多文件项目必须上传整个目录；md 仅单文件上传，规则见 AGENTS.md 章 4A）
2. 用户要部署前端项目 → `deploy`（自动 build 后上传构建产物）
3. 用户要暴露 WebSocket/API/动态服务 → `tunnel`
4. 不确定时 → 先 `deploy`，失败再 `tunnel`

**沙盒特殊规则**：
- 浏览器打不开 → 直接告诉用户链接，不要 `--open`
- 进程保活不了 → 前台运行，不要 `--detach`
- 网络不通 → 改用 `file-hosting`，不要重复 `tunnel`

### 阶段 2.5：发布前判断「是否需要访问口令」

顺序是**先自查内容、再决定问不问用户**（`wizard` 的 `content_sensitivity` 就是为这一步服务的）：

1. **Read → submit evidence → judge（三步硬流程；缺证据的作答会被 CLI 整批拒绝）**
   - **① Read**: entry file + every text file in the directory (see "How to judge content sensitivity"; read head/tail
     for large files, and **always read the tail**)
   - **② Submit evidence**（`context wizard` 的两个必填字段，缺一不可）:
     - `reviewed_files` —— the real paths you read, comma separated（禁止 `.` / `all` / 只写目录名；目录发布须覆盖
       入口文件与全部文本类文件）
     - `sensitivity_signals` —— hit categories: `credential` / `personal_data` / `business_secret` / `intranet_system`
       (multi-select); **`none` is mandatory when nothing hits**（`none` 不能与其他值同时出现）
   - **③ Judge**（`content_sensitivity`）:
     - `sensitive` —— credentials / personal data / commercial secrets / intranet systems
     - `non_sensitive` —— after reading, safe to be public
     - `unknown` —— insufficient evidence; **此时不要求证据**，if you judge a password is needed, ask the user first
   > 围栏机制：只要给出 `sensitive` 或 `non_sensitive`，`reviewed_files` 与 `sensitivity_signals` 就必须非空，
   > 否则 CLI 返回 `CONTEXT_INVALID_VALUE: 缺少审查证据（…）` 并整批拒绝。
   > 推荐命令的 note 会回显「审查证据：N 个文件，signals=…」，只报 1 个文件却声称"全读完"会一眼可见。
2. **按判定决定是否问用户**（不要无条件每次都问）：
   - `sensitive` → 推荐命令已自动带 `--random-password`，**直接执行**；用户此前明确指定过口令则改用 `--set-password '<口令>'`
   - `non_sensitive` → 不加任何口令参数（公开访问），**不必再问**
   - `unknown` → 自行判断：需要口令时先问一句再执行，问法与三种答复同下
   - 用户此前已明确表达过口令诉求（说过口令 / 不要口令 / 指定了口令）→ 一律以用户为准，不重复询问
3. 需要问用户时的问法（三种答复）：
   > 这个链接需要加访问口令吗？（不需要 / 随机生成 / 我指定一个）
   - 不需要 → 不加任何口令参数
   - 随机生成 → `--random-password`
   - 指定口令 → `--set-password '<用户给的口令>'`（8-16 位，须同时含字母、数字和特殊字符；不合规时先告知再请用户重给）
4. 发布成功后若 `password` 非空 → **必须转达用户口令并提示妥善保存**（忘记只能 `file-hosting-password --random-password` 重置）
5. 隧道（`tunnel`）**不支持口令**：敏感服务改用 `file-hosting` / `deploy`，或在应用层自加认证

> 为什么必须先判断再问：CLI 只在**交互终端**里才会弹口令提示；Agent 调用通常是非交互（管道 / stdio 被接管），
> 此时 CLI 会**静默按公开访问**发布 —— 所以「要不要口令」这一步只能由 Agent 决定（判断 + 必要的追问），
> 不能指望 CLI 自己弹，也不能每次都拿这个问题打扰用户。

### How to judge content sensitivity (never keyword-only)

**Two steps: read + semantic reasoning first (primary), keyword scan second (supporting).** Deciding from a filename or a
grep hit alone is **not acceptable** — real leaks look like this: file `index.html`, pure marketing copy, and the footer
says "demo account admin / Demo#2026".

#### Step 1 — Read the content being published (mandatory)

| Target | What to read |
| --- | --- |
| Single file | The whole file (see sampling rule for large files) |
| Directory | The **entry file** (`index.html` / `--entry-file`) + every **text file** inside (`.html .htm .md .txt .csv .json .yaml .yml .ini .conf .env .sql .js .css`) |
| Skip content (filename only) | Images / fonts / media / archives / binaries — but **the filename itself is a signal** (`id_rsa`, `.env`, `prod-credentials.json`) |

Sampling rule (> 200 KB or > 2000 lines per file): read head + **tail** + windows around keyword hits; **always read the
tail** (footers and appendices are where credentials hide). For directories, read the entry file plus the largest 3 text files.

#### Step 2 — Semantic reasoning (answer these three questions)

1. **What happens if this becomes public on the internet?** Grants system access (credentials) / identifies a real person
   (privacy) / reveals business fundamentals (commercial secrets) → `sensitive`
2. **Who is it for?** Customers or the public (landing page, open-source docs) → `non_sensitive`; colleagues or internal
   teams (admin console, dashboard, internal policy) → at least `unknown`, and `sensitive` once any sensitive signal hits
3. **Does it contain anything that should never leave the intranet?** Internal IPs/domains, admin console URLs, bastion
   hosts, DB/cache endpoints, cloud AK/SK, private keys, DSNs, real customer names and contacts → `sensitive`

#### Step 3 — Keyword scan (supporting evidence only, never a release justification)

Use keywords as a **double check**: if you concluded `non_sensitive` but any of these appear, fall back to `sensitive` and
re-verify: `password` / `passwd` / `secret` / `token` / `api_key` / `access_key` / `private_key` / `BEGIN .*PRIVATE KEY` /
`mysql://` / `postgres://` / `redis://` / `mongodb://` / `Authorization: Bearer` / intranet ranges (`10.`, `192.168.`, `172.16-31.`).

#### Checklist (strongest first; any hit ⇒ `sensitive`)

| Level | Signal | Examples |
| --- | --- | --- |
| A Credentials | Credential in filename or content | `.env`, `id_rsa`, `*.pem`, `*.key`, `*.p12`, `credentials*`, `.npmrc(_authToken)`; `DB_PASSWORD=`, cloud AK/SK, private key block, DSN with password |
| B Personal data | Identifies a natural person | name + phone, ID number, address, bank card, résumé, attendance/payroll, customer list |
| C Commercial secrets | Business info not for public eyes | contracts/quotes/discount rates, financials, unreleased plans, internal policies |
| D Intranet systems | Exposes intranet-reachable entries | admin consoles, monitoring, DB admin, bastion hosts, CI/CD panels, internal IPs/domains |
| Counter-example ⇒ `non_sensitive` | Verified by reading | marketing landing pages, open-source docs, public demos, static showcase pages, public assets |
| Grey area ⇒ `unknown` | Insufficient evidence | aggregate-only dashboards, exports without customer identifiers, unreadable/encrypted/binary packages |

#### Evidence must match the verdict (fence)

- Read N files → list N entries in `reviewed_files`; if you only read the entry file, say so
- Never declare `non_sensitive` unless you also declare `sensitivity_signals=none`; any A/B/C/D signal must be listed
  and the verdict switched to `sensitive`
- The file count in the note is what **you** submitted: a number that doesn't match reality exposes an unreviewed publish

#### Three hard rules

1. **Highest severity wins**: any file in the directory hitting A/B/C/D ⇒ the whole package is `sensitive`
2. **Footers, comments and samples count**: credentials hide in `<!-- -->`, READMEs, example commands, demo-account notes
3. **Unreadable ⇒ do not release**: truncated / encrypted / unparsable → judge `unknown`, then ask the user; never default to public

### 阶段 3：执行命令

- 输出格式：所有命令默认 `--format pretty`（人类可读），AI 解析推荐 `--format json`；可用 `--dry-run` 预览不执行
- 命令名统一用 `file-hosting`（`host`/`+host` 为别名，等价）；完整命令见下方「命令速查」
- 意图级参数与规则（entry-file / detach / reuse / API Key 自动认领 / 状态检测 / 排错步骤）见 `~/.hsk/AGENTS.md` 章 4，此处只保留行为级约束：
  - 目录无 `index.html` 时必须 `--entry-file`
  - `tunnel` 执行方式：**匿名认领必须前台同步等待**（勿用 `--detach`）；Agent 场景优先用执行器后台任务运行**前台命令**并保持任务存活，轮询输出直到出现 `public_url` / `MAPPING ESTABLISHED` 终态后继续后续动作、勿 kill。仅自动认领场景可用 `--detach`
  - 沙盒判定见 AGENTS.md 章 8：无明确错误 = 被静默拦截，换方式不重试

### 阶段 4：状态检测 / 内容更新

用户说「更新内容后继续访问」时：**文件托管不支持更新已有资源**（`--resource-id` 更新流程已下线）——内容变化须重新执行 `aweshell-cli file-hosting <path>` 发布新资源并转达新的 public_url，不要告知"继续使用旧链接"。仅隧道类可用 `aweshell-cli status --format json` 检测存活：`valid: true` → 链接仍有效，刷新即可；`valid: false` → `aweshell-cli tunnel --reuse` 重建。

## 引擎安装（长期隧道）

**决策**：用户需要长期可用的隧道（持久保活、AWESHELL 引擎在线）时，直接系统级安装（当前 `engine` 仅支持 `install`，无独立 status 子命令）：

```bash
aweshell-cli engine install --yes --format json   # 系统级安装（需已登录；非交互环境加 --yes）
```

- **需登录**：未登录会自动引导登录（`aweshell-cli auth login`）；登录取消/未完成 → AUTH_CANCELLED（退出码 4），安装中止
- **确认门**：系统级安装需用户确认；非交互环境无 `--yes` → CONFIRMATION_REQUIRED（退出码 1），加 `--yes` 或改在交互终端执行
- **提权**：需要管理员权限时若提权不可用，输出 needs_input 交接载荷（含手动命令与安装包路径），按提示以管理员/sudo 执行
- 参数细节（`--version` / `--installer` 离线包 sha256 校验 / `--elevation available`）与排错见 `~/.hsk/AGENTS.md` 章 4D / 章 7

## API Key 使用（任务级 API Key）

使用文件托管时，用户提示词中会携带 `，apikey: <key>`（key 永久有效）。API Key 用于**自动认领**上传的资源，避免在浏览器手动点击「确认认领」。

### API Key 配置

| 操作 | 命令 |
|------|------|
| 保存 Key | `aweshell-cli api-key set --scene file_hosting --key <key>` |
| 查看 Key | `aweshell-cli api-key get --scene file_hosting` |
| 清除 Key | `aweshell-cli api-key clear --scene file_hosting` |

- Key 保存在 `~/.hsk/api_key.json`（scene: `file_hosting`）
- 也可在执行命令时用 `--api-key <key>` 直接传入（参数优先于配置文件）
- **上下文/用户提示词中有 apikey 时，优先用 `--api-key <key>` 显式传入**；否则自动读取本地配置

### 自动认领

`file-hosting` 上传成功后**自动检测认领凭据**（优先级：`--api-key` 参数 > 本地配置 `~/.hsk/api_key.json` > `~/.hsk/auth.json` 账号 token），有凭据则自动执行认领：

- **认领成功** → 返回**真实资源链接**（资源页面，可直接访问，无需手动认领）
- **认领失败 / 无凭据** → 返回**认领页面链接** + 手动认领提示

本机已 `aweshell-cli auth login`（auth.json 有效）时，上传**无需额外参数**即自动以账号通道认领（资源归属账号/非匿名）；JSON 输出 `claimed` / `claim_via`（api_key / auth / 空）标识通道。

如需手动认领，使用以下命令：

```bash
aweshell-cli file-hosting-bind --resource-id <id> --verify_code <code> [--api-key <key>]
# 或快捷写法 +bind
aweshell-cli +bind --resource-id <id> --verify_code <code> [--api-key <key>]

# 认领同时设置访问口令（generate 由服务端随机生成）/ 取消口令（二选一，互斥）
aweshell-cli file-hosting-bind --resource-id <id> --verify_code <code> --set-password <口令\|generate>
aweshell-cli file-hosting-bind --resource-id <id> --verify_code <code> --remove-password
```

### Key 泄露处理

若 API Key 泄露，提示用户到控制台「刷新 API Key」重新获取，并更新本地配置。

## 错误处理

- 出错时按命令输出 `fix_hint` / `fix_command` 处置；完整错误处置表（错误码/场景→应对）见 `~/.hsk/AGENTS.md` 章 7
- 沙盒静默拦截识别表见 AGENTS.md 章 8；**关键行为规则：没有明确错误 = 被静默拦截，换方式不重试**

## 命令速查

> **权威源：`~/.hsk/AGENTS.md`**（命令面/参数以该文件为准，本表与之一致）
> 命令名统一用 `file-hosting`（`host` 为别名）；`+host`/`+tunnel`/`+deploy`/`+bind`/`+hp` 快捷写法分别等价于 `file-hosting`(host)/`tunnel`/`deploy`/`file-hosting-bind`/`host-password`

| 命令 | 用途 |
|------|------|
| `aweshell-cli file-hosting <path>` | 上传文件或目录（不支持更新已有资源，每次发布新资源） |
| `aweshell-cli file-hosting <path> --entry-file <file>` | 指定入口文件 |
| `aweshell-cli file-hosting <path> --set-password <口令\|generate>` | 访问口令发布（不传则公开访问；`generate` 由服务端随机生成） |
| `aweshell-cli deploy` | 构建并部署 |
| `aweshell-cli deploy --no-build` | 直接上传现有目录 |
| `aweshell-cli deploy --set-password <口令\|generate>` | 构建并部署（带访问口令） |
| `aweshell-cli host-password --resource-id <id> --set-password <口令\|generate>` | 设置 / 重置资源访问口令（`+hp` 快捷写法） |
| `aweshell-cli host-password --resource-id <id> --remove-password` | 取消访问口令（恢复公开访问） |
| `aweshell-cli tunnel --ip <IP> --port <PORT>` | 内网穿透（前台） |
| `aweshell-cli tunnel --ip <IP> --port <PORT> --detach` | 内网穿透（后台，仅自动认领场景；匿名认领须前台） |
| `aweshell-cli tunnel list` | 列出后台隧道 |
| `aweshell-cli tunnel stop --all` | 停止全部后台隧道 |
| `aweshell-cli status` | 检查资源状态 |
| `aweshell-cli api-key set --scene file_hosting --key <key>` | 保存任务级 API Key |
| `aweshell-cli api-key get --scene file_hosting` | 查看已保存的 API Key |
| `aweshell-cli api-key clear --scene file_hosting` | 清除已保存的 API Key |
| `aweshell-cli file-hosting-bind --resource-id <id> --verify_code <code>` | 凭 API Key 认领已上传资源 |
| `aweshell-cli file-hosting-bind --resource-id <id> --verify_code <code> --set-password <口令\|generate>` | 认领同时设置访问口令 |
| `aweshell-cli file-hosting-bind --resource-id <id> --verify_code <code> --remove-password` | 认领同时取消访问口令（恢复公开访问） |
| `aweshell-cli engine install [--yes]` | 系统级安装本机引擎（长期隧道；需登录，非交互环境加 --yes） |
| `aweshell-cli auth login` | 账号登录（loopback/token 通道） |
| `aweshell-cli auth status` | 查看登录状态 |
| `aweshell-cli auth logout` | 退出登录 |
| `aweshell-cli install-token` | 安装 token（exchange/redeem/consume，内部命令） |
| `aweshell-cli download` | 预下载客户端 |
| `aweshell-cli update` | 全局安装时升级 npm 包并同步二进制；npx 请用提示里的 `npx -y @aweray/aweshell-cli@latest` |
| `aweshell-cli doctor [--fix]` | 环境自检；`--fix` 仅本地修复 |
| `aweshell-cli platform` | 检测平台信息 |
| `aweshell-cli skill` | 显示 skill 安装信息 |

**`--set-password` 口令规则**：8-16 位，需同时包含字母、数字和特殊字符（三类齐全，大小写敏感）；`generate` 由服务端随机生成且必然满足规则，不传则公开访问。

**文件托管输出字段 `password`（两态）**：`file-hosting` / `deploy` / `host-password` / `file-hosting-bind` 的 JSON 输出携带 `password` —— 非空 = 该资源为**口令访问**（请转达用户 **妥善保存口令，忘记只能重置**）；空串 `""` = 公开访问（无口令）；字段缺失 = 当前客户端二进制未输出该字段（旧版）。`host-password` 与 `+hp` 等价（透传 `file-hosting-password`），口令不可读取，只能重置或取消；`file-hosting-bind` 可在认领成功的同时设置 / 取消口令（`--set-password` 与 `--remove-password` 互斥）。

## 环境变量

| 变量 | 说明 |
|------|------|
| `AI_AGENT` | 显式声明调用方智能体 slug（业界约定，优先于厂商 env 探测） |
| `HSK_FILE_HOSTING_API` | 覆盖默认的资源托管 API 地址（透传给引擎） |
| `HSK_CLIENT_API_HOST` | 覆盖 client-api 基础地址（二进制下载来源） |
| `HSK_CLI_CONSOLE_BASE` | 覆盖控制台域（文案中的控制台链接随之归一） |
| `HSK_CLI_LEGACY_PARSE` | 设为 `1` 时强制使用旧 `[AI_*]` 文本解析（调试用） |

## 常见问题

### Q: 沙盒中 `--open` 无响应怎么办？
A: 不要重试。直接告诉用户手动复制链接访问，跳过 `--open` 参数。

### Q: 用户更新内容后，之前的文件托管链接还能用吗？
A: 文件托管**不支持原地更新**（`--resource-id` 更新流程已下线）。内容变化需重新执行 `aweshell-cli file-hosting <path>` 发布新资源，会生成新的 public_url，把新链接转达用户；仅隧道可用 `aweshell-cli status` 检测存活。

### Q: 上传目录时提示"入口文件缺失"怎么办？
A: 使用 `--entry-file` 指定入口文件，如 `aweshell-cli file-hosting ./dist --entry-file version.html`。

### Q: 隧道启动后秒退（无错误输出）怎么办？
A: 按顺序排查：1) 前台模式看日志 2) 检查本地服务是否监听 3) 检查端口冲突 4) 检查权限（macOS 检查"本地网络"）5) 检查防火墙 6) 查看日志文件。

### Q: macOS 下隧道无法连接本地服务？
A: 检查"系统设置 → 隐私与安全性 → 本地网络"中是否允许当前终端应用访问本地网络。

### Q: 如何复用已有资源？
A: 使用 `--reuse` 参数，如 `aweshell-cli file-hosting ./dist --reuse`。CLI 会自动检测资源是否有效，有效则复用（内容未变时避免重复发布），失效则创建新资源；**内容更新不支持原地覆盖**（更新流程已下线），请直接 `aweshell-cli file-hosting <path>` 发布新资源。

### Q: 沙盒中无法后台运行隧道？
A: 沙盒会 kill 后台进程。去掉 `--detach`，使用前台模式运行，保持终端连接。

### Q: 多文件项目（HTML + CSS/JS）怎么上传？
A: 必须上传整个目录，不能只传单个 HTML 文件。使用 `aweshell-cli file-hosting ./dist --entry-file index.html`。

### Q: 如何上传 md（Markdown）文件？
A: 直接单文件上传：`aweshell-cli file-hosting ./README.md --format json`，无需 `--entry-file`。不要上传只含 md 的目录——目录/zip 上传要求包含至少一个 `.html/.htm` 文件，纯 md 目录会失败。

### Q: 如何指定客户端架构？
A: 使用 `--arch` 参数，如 `aweshell-cli tunnel --ip 127.0.0.1 --port 3000 --arch macos-arm64`。可用值：`win32`, `win64`, `macos-x64`, `macos-arm64`, `linux-x64`, `linux-arm64`。

### Q: 如何强制重新下载客户端二进制？
A: 使用 `--force-download`，如 `aweshell-cli tunnel --ip 127.0.0.1 --port 3000 --force-download`。

<!-- GENERATED: activation-copy -->
## 激活与认领协议（同源生成，请勿手改）

内网穿透已建立！
公网访问地址：{{public_url}}
请复制上方链接在浏览器中打开，按页面提示激活并认领资源。
认领后可在 HSK 控制台（https://aweshell-console.aweray.com/）查看与管理。

资源已创建成功，但创建成功 ≠ 已生效。当前资源尚未绑定到你的账户，请继续完成下方激活/认领，否则将无法长期使用。

完成认领后，可轮询 `aweshell-cli auth status` 查看当前状态；当字段 `authenticated` 为 `true` 即表示认领成功，后续操作将自动生效。

<!-- /GENERATED: activation-copy -->

---

*AWESHELL CLI — 零配置公网预览*