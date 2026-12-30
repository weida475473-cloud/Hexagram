# 免費部署

這個專案可以用 Render 的免費 Docker 服務託管，不需要自己準備伺服器或購買網域。

1. 把這個資料夾的原始檔推到 GitHub repo。repo 可設為 private；不要上傳編譯產生的 `hexagram` 執行檔。
2. 在 Render 選 **New → Blueprint**，連結該 repo，讓 Render 讀取 `render.yaml`。
3. 選免費方案並建立服務。部署完成後，Render 會提供 `https://<服務名稱>.onrender.com` 網址。

免費服務閒置 15 分鐘後會休眠；下次有人開啟時大約需要 1 分鐘喚醒。若要自訂 `.com` 等網域，需要另外註冊網域並設定 DNS。
