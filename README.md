# alwaysdata 登录自动化

## 概述

这个项目使用 **GitHub Actions** 自动登录 [alwaysdata](https://admin.alwaysdata.com/) 管理后台，防止账号因长时间未登录而被停用（alwaysdata 要求每 3 个月登录一次）。

## 使用方式

### 方式一：GitHub Actions（推荐）

这是自动化方式，设置好后每 3 个月自动执行一次，无需你手动操作。

#### 步骤：

1. **将本仓库 fork 到你自己的 GitHub 账号**

2. **在仓库中添加 Secrets**（Settings → Secrets and variables → Actions → New repository secret）：
   - `ALWAYSDATA_EMAIL` — 你的 alwaysdata 邮箱/用户名
   - `ALWAYSDATA_PASSWORD` — 你的 alwaysdata 密码

3. **推送代码到 GitHub**

4. **手动触发一次测试**（Actions → alwaysdata_login → Run workflow）

5. **确认成功后**，GitHub Actions 会自动每 3 个月执行一次（每月 1 号 00:00 UTC）

#### 手动触发测试

每次推送代码后，可以到 GitHub 仓库的 **Actions** 标签页，点击 **Run workflow → Run workflow** 手动执行一次，确认一切正常。

### 方式二：本地运行

```bash
# 安装依赖
pip install -r requirements.txt

# 设置环境变量后运行
export ALWAYSDATA_EMAIL="your_email@alwaysdata.com"
export ALWAYSDATA_PASSWORD="your_password"
python alwaysdata_login.py

# Windows PowerShell
$env:ALWAYSDATA_EMAIL="your_email@alwaysdata.com"
$env:ALWAYSDATA_PASSWORD="your_password"
python alwaysdata_login.py
```

## 文件说明

| 文件 | 说明 |
|------|------|
| `alwaysdata_login.py` | 登录脚本（兼容本地和 GitHub Actions） |
| `requirements.txt` | Python 依赖 |
| `.github/workflows/alwaysdata_login.yml` | GitHub Actions 定时任务配置 |
| `.gitignore` | 忽略敏感文件 |

## 定时规则

- **默认**：每 3 个月一次（1月、4月、7月、10月的 1号 00:00 UTC）
- **手动触发**：可随时通过 GitHub Actions 手动触发

## 安全说明

- 账号密码存储在 **GitHub Secrets** 中，不会暴露在代码中
- workflow 中不会打印或记录密码
- 建议定期更换密码
