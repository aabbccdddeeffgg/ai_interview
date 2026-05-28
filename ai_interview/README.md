# AI Interview Project Startup Guide

## Project Structure

- Frontend: `ai_interview` (Vue 3 + Vite, default `http://localhost:5173`)
- Backend: `ai_interview_serve` (Flask, default `http://127.0.0.1:5000`)

## Before Every Start (Windows PowerShell)

1. Confirm proxy client (Clash Verge / Mihomo) is running.
2. Confirm local proxy port is listening (current machine usually `7897`):

```powershell
netstat -ano | Select-String -Pattern ':7897'
```

3. If proxy port changed, update all proxy env vars in the backend terminal before running Flask.

## Backend Startup (Flask)

Open a PowerShell terminal at `C:\Users\ASUS\Desktop\development` and run:

```powershell
conda activate interview-ai

# Proxy settings (must be set in the SAME terminal where Flask is started)
$env:USE_PROXY="true"
$env:DIFY_PROXY_URL="http://127.0.0.1:7897"
$env:HTTP_PROXY="http://127.0.0.1:7897"
$env:HTTPS_PROXY="http://127.0.0.1:7897"
$env:ALL_PROXY="http://127.0.0.1:7897"
$env:NO_PROXY="localhost,127.0.0.1"

python C:\Users\ASUS\Desktop\development\ai_interview_serve\app.py
```

Verify current proxy env in this terminal:

```powershell
Get-ChildItem Env: | Where-Object Name -match '^(USE_PROXY|DIFY_PROXY_URL|HTTP_PROXY|HTTPS_PROXY|ALL_PROXY|NO_PROXY|http_proxy|https_proxy|all_proxy|no_proxy)$' | Sort-Object Name | Format-Table -AutoSize
```

## Frontend Startup (Vite)

Open another terminal:

```powershell
cd C:\Users\ASUS\Desktop\development\ai_interview
npm run dev
```

## Important Notes Every Time You Restart

1. Proxy env vars are terminal-scoped.
If you open a new terminal, you must set proxy vars again before starting Flask.

2. Do not hardcode old proxy ports.
Current project already removed hardcoded `7890` in backend utility files. Keep using env vars.

3. Restart backend after code changes.
Especially after changing `ai_interview_serve/generate_questions.py` or `ai_interview_serve/buleprints/interview.py`.

4. Restart frontend after API client changes.
If `src/modules/backApi.js` changes, restart `npm run dev` to avoid stale behavior.

5. `resume` field may be empty in question generation.
Backend now allows this mode, but frontend should still handle business error messages.

## Common Errors and Quick Fixes

### 1) `ProxyError` / `WinError 10061`

Meaning: backend tries to use a proxy that is not reachable.

Checklist:

1. Is proxy client running?
2. Is `127.0.0.1:7897` listening?
3. Are proxy env vars set in the same Flask terminal?
4. If HTTP mode fails, try SOCKS5:

```powershell
$env:DIFY_PROXY_URL="socks5://127.0.0.1:7897"
$env:HTTP_PROXY="socks5://127.0.0.1:7897"
$env:HTTPS_PROXY="socks5://127.0.0.1:7897"
$env:ALL_PROXY="socks5://127.0.0.1:7897"
```

Then restart Flask.

### 1.1) `ReadTimeout` / `read timeout=60` (or higher)

Meaning: proxy is reachable, but Dify workflow response is too slow for current timeout.

Action:

1. Keep proxy on and switch to a faster node in Clash.
2. Increase backend timeout env vars in Flask terminal before startup:

```powershell
$env:DIFY_CONNECT_TIMEOUT="15"
$env:DIFY_READ_TIMEOUT="180"
```

3. Restart Flask and retry.
4. If still timing out, reduce request complexity (knowledge points count / difficulty) and test again.

### 1.2) `Dify 接口请求失败，status=504`

Meaning: request reached Dify, but Dify upstream/Cloudflare timed out (server side temporary overload).

Action:

1. Wait 1-3 minutes and retry.
2. Switch to a better proxy node and retry.
3. Enable/raise retry parameters in Flask terminal:

```powershell
$env:DIFY_MAX_RETRIES="2"
$env:DIFY_RETRY_BACKOFF="2"
```

4. Reduce generation pressure (fewer question count / lower difficulty / fewer knowledge points).

### 2) Frontend shows CORS + Failed to fetch

Meaning: backend request crashed (usually 500) before browser could consume normal response.

Action:

1. Check Flask terminal traceback first.
2. Fix upstream error (proxy/network/third-party API), not only frontend CORS text.

### 3) `Cannot read properties of null (reading 'outputs')`

Meaning: frontend treated backend business-error payload as success payload.

Action:

1. Ensure latest `src/modules/backApi.js` is running.
2. Restart Vite dev server.

### 4) `生成题目失败: ... Access denied ... overdue-payment`

Meaning: Dify workflow reached model provider, but provider account is not available (e.g. arrears, disabled quota, permission denied).

Action:

1. Open Dify workflow execution logs and confirm the failing model node.
2. Recharge/restore the model provider account (e.g. Alibaba Model Studio) or switch to another available model.
3. After model account recovery, retry question generation.

## Recommended Daily Startup Order

1. Start proxy client and verify port.
2. Start backend with proxy env vars.
3. Start frontend.
4. Open page and test one API call (`generate_questions`) first.
