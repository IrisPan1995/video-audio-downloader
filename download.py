import yt_dlp

# 问用户要链接
print("====== 视频下载器 ======")
video_url = input("请输入视频链接：")

# 下载配置
options = {
    "cookiesfrombrowser": ("chrome",),
    "http_headers": {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Referer": "https://www.bilibili.com/",
    },
}

# 开始下载
print("开始下载...")
with yt_dlp.YoutubeDL(options) as downloader:
    downloader.download([video_url])

print("下载完成！")