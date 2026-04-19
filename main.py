import requests
import urllib.parse
import json
import re

# 您要解析的動畫網址
url = "https://anime1.me/28238"

# 偽裝成正常的瀏覽器，避免被網站的防護機制擋住
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Referer": "https://anime1.me/"
}

print("🕵️ 正在潛入網頁並尋找加密鑰匙...")
response = requests.get(url, headers=headers)

# 使用正規表達式，直接從 HTML 原始碼中把 data-apireq 那串代碼挖出來
match = re.search(r'data-apireq="([^"]+)"', response.text)

if match:
    apireq_encoded = match.group(1)
    
    # 將 URL 編碼解開，變成真實的 JSON 字串
    apireq_decoded = urllib.parse.unquote(apireq_encoded)
    print("🔓 成功取得解碼鑰匙！準備向 API 伺服器換取真實網址...")

    # 將這把鑰匙發送給 Anime1 的後端 API
    api_url = "https://v.anime1.me/api"
    api_data = {
        "d": apireq_decoded
    }

    # 發送 POST 請求
    api_response = requests.post(api_url, data=api_data, headers=headers)
    result = api_response.json()

    # 提取真實影片網址
    video_url = result['s'][0]['src']
    
    # 網址如果省略了 https:，我們幫它補上去
    if video_url.startswith("//"):
        video_url = "https:" + video_url

    print("\n========================================")
    print("🎉 成功破解！真實影片串流網址為：")
    print(video_url)
    print("========================================")
    print("💡 顧問提示：將這段網址貼到瀏覽器，按右鍵即可下載。")
    print("（若是 .m3u8 格式，則需要使用下載軟體如 IDM 來抓取）")

else:
    print("❌ 找不到加密鑰匙，可能是網址錯誤或網站結構已更改。")