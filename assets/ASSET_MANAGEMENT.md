# 圖像與素材管理

## 1. 分類
素材至少分為：
- 正式採用：有原圖與使用者採用依據。
- 待驗收：已生成，尚未完成驗收。
- 候選：比較或提案用，未採用。
- 待辨識：作品、頁碼、版本或來源不明。
- 封存：保留歷史，不作目前製作基準。
- 參考：角色、場景、道具或畫風參照。

## 2. 登錄欄位
每張圖至少記錄：素材 ID、檔名及 Library 路徑、所屬作品／頁碼／格位、版本、素材類型與狀態、原始來源、是否有明確採用確認、與前版差異、SHA-256（可取得時）、備註與待核對事項。

## 3. 重複檔案
檔名相似不代表內容相同；檔名不同也可能是同圖。應以影像雜湊、尺寸、視覺內容及來源紀錄交叉比對。未完成比對前，不刪除或合併。相同檔案大小只能作為比對線索，不能證明重複。

## 4. ChatGPT 圖庫同步限制
本 GitHub 儲存庫不會自動讀取 ChatGPT 圖庫。圖片必須另行匯出後才能成為本儲存庫中的實際二進位檔。僅建立索引不代表圖片已備份。

## 5. 資產目錄建議
```
assets/
  <作品代稱>/
    pages/
    characters/
    locations/
    props/
    candidates/
    archived/
  unidentified/
  IMAGE_INVENTORY.csv
  IMAGE_INVENTORY_README.md
  IMAGE_INVENTORY_MANIFEST.json
scripts/validate_image_inventory.py
.github/workflows/validate-image-inventory.yml
```

正式採用圖與候選圖分開保存；不得將候選圖移入正式頁面資料夾而不記錄確認依據。

## 6. 本次圖庫盤點（2026-12-15）
已重新執行 ChatGPT Library 圖像檔案遞迴盤點，並將 GitHub CSV 與目前 Library 清單逐筆比對：

- 圖像檔案：249 筆（PNG 236、JPG 4、JPEG 7、WebP 2）。
- 已歸入作品／分類資料夾：147 筆。
- 根目錄未分類：102 筆。
- 圖像清單分頁：3 頁；分頁警告：0。
- 與 Library 比對：249/249 路徑匹配；MIME Type、檔案大小及建立時間均無差異。

完整 metadata 索引：[IMAGE_INVENTORY.csv](./IMAGE_INVENTORY.csv)；欄位說明：[IMAGE_INVENTORY_README.md](./IMAGE_INVENTORY_README.md)；機器可讀統計：[IMAGE_INVENTORY_MANIFEST.json](./IMAGE_INVENTORY_MANIFEST.json)。

**重要限制：** 這是完整的圖庫 metadata 清單，不是逐張視覺驗收，也不是圖片本體備份。尚未完成全部圖片的 SHA-256 計算、近似圖辨識、對話來源核實、正式頁碼與版本確認、採用狀態確認。根目錄 102 筆暫列待辨識；其餘 147 筆的資料夾分類也不等於正式採用證據。不得僅依檔名或資料夾將圖片標記為正式定稿。

## 7. 盤點完成條件
- [x] 取得目前所有圖像檔案完整清單
- [x] 建立 249 筆圖像 metadata 索引
- [ ] 逐檔下載並計算 SHA-256
- [ ] 比對重複及近似版本
- [ ] 確認作品歸屬、頁碼及版本
- [ ] 找到明確採用依據的才標記為正式採用
- [ ] 未確認素材維持待辨識
- [ ] 逐張完成畫面、文字與六格驗收
- [x] 索引統計與目前 Library 檔案數一致
- [ ] 圖片二進位檔實際備份到 GitHub，且確認上傳後可讀取

## 8. 自動檢查
GitHub Actions 透過 `scripts/validate_image_inventory.py` 檢查：
- CSV欄位、總筆數、Asset ID與Library路徑唯一性。
- 作品分組、檔案副檔名數量、MIME Type、大小與建立時間格式。
- 頁面紀錄範本是否固定六格，以及《無聲的證詞》頁面狀態表是否列出第1至6頁。

此自動檢查不判讀圖片內容、不計算圖片雜湊，也不判斷使用者是否已採用某張圖；這些仍須人工核對原圖與來源紀錄。
