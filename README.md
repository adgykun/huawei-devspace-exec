# huawei-devspace-exec

华为云 AI 开发者空间执行引擎：在 GitHub Actions 里登录 → 建容器 → 通过 ACP WebSocket 执行命令 → 读回输出。

## 用法
Actions 里 `workflow_dispatch`，传入 command 参数即可。

## 文件
- `hw_exec.py` — 全部逻辑（登录/滑块/容器/ACP）
- `.github/workflows/run.yml` — 手动触发工作流

## Secrets
- `HW_COOKIES_JSON` — 全量 cookie（62 项 JSON 数组，自动回写）
- `HW_ACCOUNT` / `HW_PASSWORD` — 备用登录

## 原理
详见备忘录【34】。关键点：Patchright 过滑块、session/new 建干净会话、CNAME 需要 hlp_token。
