# Surge 模块合集

个人自用的 Surge 模块，按 App/场景拆分，可单独开关。

## 模块列表

| 模块 | 作用 | 安装 |
|---|---|---|
| 中国联通 去开屏广告 | 拦截联通 App 开屏广告（smartad / m1.ad / upc.zztfly），冷启动 4.5s → 1.15s | 见下 |

## 安装方式

### 方式一：Surge 内直接安装

Surge → 模块 → 右上角 `+` → 从 URL 安装，粘贴对应 raw 链接：

```
https://raw.githubusercontent.com/SaluteZFSN/surge-modules/main/zhongguoliantong.sgmodule
```

### 方式二：一次性安装所有模块

新建一个 `Modules.txt`（或任意名字）放进 iCloud，内容：

```
https://raw.githubusercontent.com/SaluteZFSN/surge-modules/main/zhongguoliantong.sgmodule
```

然后 Surge → 配置 → 当前配置 → 编辑，在 `[General]` 段加：

```ini
[General]
module-list = 你的订阅链接
```

## 说明

- 模块规则均使用 `pre-matching`，在 DNS 之前拒绝，不产生解析和连接。
- 只影响目标 App 的广告域名，不碰主业务域名。
- 每个模块都能在 Surge 的「模块」页单独关闭。

## 已知模块细节

### 中国联通 去开屏广告

| 域名 | 用途 |
|---|---|
| `smartad.10010.com` | 广告配置/上报 |
| `m1.ad.10010.com` | 广告素材（单次约 120KB） |
| `upc.zztfly.com` | 联通 CDN 广告上报（119.188.x） |

备用（默认注释）：`zztfly.com` 整域拦截，若日后广告复发可启用。
