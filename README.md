# 周易自動起卦系統

[繁體中文](README.md) | [English](README.en.md)

周易自動起卦

## 專案介紹

本專案旨在將傳統易經起卦流程與現代程式技術結合，建立一個簡潔、易用的網頁起卦系統。


## 技術架構

| 技術 | 用途 |
|---|---|
| C | 核心起卦邏輯與計算 |
| Python 3 | HTTP 服務、程式調用與資料處理 |
| GCC | 編譯 C 語言程式 |
| HTML | 網頁介面 |
| Docker | 應用程式容器化部署 |


## 專案結構

```text
Hexagram/
├── hexagram.c          # C 語言起卦核心
├── hexagram_gui.py     # Python HTTP 服務
├── hexagram.html       # 網頁使用者介面
├── Dockerfile          # Docker 建置設定
├── render.yaml         # Render 部署設定
├── .gitignore          # Git 忽略規則
└── README.md           # 專案說明文件
```

## 本地運行

### 環境需求

- Python 3
- GCC
- Linux 或其他具備相應編譯環境的系統

### 1. 取得專案

```bash
git clone https://github.com/weida475473-cloud/Hexagram.git
cd Hexagram
```

### 2. 啟動服務

```bash
python3 hexagram_gui.py
```

程式會自動呼叫 GCC 編譯 `hexagram.c`，然後啟動 Python HTTP 服務。

預設訪問地址：

```text
http://127.0.0.1:8765
```

如需更改監聽位址或連接埠，可以設定環境變數：

```bash
HOST=0.0.0.0 PORT=8765 python3 hexagram_gui.py
```

## API

### POST `/divine`

向後端發送起卦請求。

```http
POST /divine
```

後端執行 C 語言起卦程式，解析其輸出並回傳 JSON 格式的結果。

## Docker 部署

專案提供 Dockerfile，可用於建立包含 Python 與 GCC 的執行環境。

建置映像：

```bash
docker build -t hexagram .
```

啟動容器：

```bash
docker run --rm -p 8765:10000 -e PORT=10000 hexagram
```

訪問：

```text
http://127.0.0.1:8765
```


## License

目前尚未指定開源授權條款。
