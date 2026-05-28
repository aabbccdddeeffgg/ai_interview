import traceback
import time

import requests
import os


def _build_proxies():
    use_proxy = os.getenv("USE_PROXY", "false").lower() == "true"
    if not use_proxy:
        return None

    proxy_url = (
        os.getenv("DIFY_PROXY_URL")
        or os.getenv("HTTPS_PROXY")
        or os.getenv("HTTP_PROXY")
        or os.getenv("https_proxy")
        or os.getenv("http_proxy")
        or "http://127.0.0.1:7897"
    )
    return {
        "http": proxy_url,
        "https": proxy_url,
    }


def call_dify_workflow(questionCount, position, difficulty, knowledgePoints, resume, user_id="user"):
    """
    调用 Dify 工作流的抽象函数
    """
    # Dify API 配置
    api_url = 'https://api.dify.ai/v1/workflows/run'
    api_key = 'app-dGygposj04LeF1ZQKVLUgdPo'

    # 请求头
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }

    # 请求参数
    payload = {
        "inputs": {
            'questionCount': questionCount,
            'position': position,
            'difficulty': difficulty,
            'knowledgePoints': knowledgePoints,
            'resume': resume
        },
        "response_mode": "blocking",
        "user": user_id
    }

    proxies = _build_proxies()
    connect_timeout = int(os.getenv("DIFY_CONNECT_TIMEOUT", "15"))
    read_timeout = int(os.getenv("DIFY_READ_TIMEOUT", "180"))
    max_retries = int(os.getenv("DIFY_MAX_RETRIES", "2"))
    retry_backoff = float(os.getenv("DIFY_RETRY_BACKOFF", "2"))
    retry_status_codes = {429, 500, 502, 503, 504}

    last_error = None
    last_raw = None
    last_status = None

    for attempt in range(max_retries + 1):
        try:
            response = requests.post(
                api_url,
                json=payload,
                headers=headers,
                timeout=(connect_timeout, read_timeout),
                proxies=proxies
            )
            print(response)
            print(response.status_code)
            print(response.text)

            if response.status_code == 200:
                return {"success": True, "data": response.json()}

            last_status = response.status_code
            last_raw = response.text
            last_error = f"Dify 接口请求失败，status={response.status_code}"

            # 对临时性上游故障进行重试
            if response.status_code in retry_status_codes and attempt < max_retries:
                sleep_seconds = retry_backoff ** (attempt + 1)
                time.sleep(sleep_seconds)
                continue

            break
        except (requests.exceptions.ReadTimeout,
                requests.exceptions.ConnectTimeout,
                requests.exceptions.ProxyError,
                requests.exceptions.ConnectionError) as e:
            print("异常类型：", type(e).__name__)
            print("异常信息：", str(e))
            print("完整 traceback：")
            traceback.print_exc()

            last_error = str(e)
            if attempt < max_retries:
                sleep_seconds = retry_backoff ** (attempt + 1)
                time.sleep(sleep_seconds)
                continue
            break
        except Exception as e:
            print("异常类型：", type(e).__name__)
            print("异常信息：", str(e))
            print("完整 traceback：")
            traceback.print_exc()
            return {"success": False, "error": str(e)}

    retry_msg = f"（已重试 {max_retries} 次）" if max_retries > 0 else ""
    if last_status:
        return {
            "success": False,
            "error": f"{last_error}{retry_msg}",
            "raw": last_raw
        }

    return {
        "success": False,
        "error": f"{last_error or 'Dify 请求失败'}{retry_msg}"
    }


if __name__ == '__main__':
    print(call_dify_workflow("10", "前端开发工程师", "初级", "JavaScript,css", "张三，长江大学计算机专业"))