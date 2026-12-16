# 款待，帶得走｜東海餐旅・餐旅文創研究 產品發表

東海大學餐旅管理學系「文化創意產業研究」課程（指導老師：朱惠玲老師）期末產品發表網站，發表日 2026 年 12 月 17 日。

主題：**款待，帶得走**。拉丁文 hospes 同時是「主人」和「客人」：首頁依序講主張、hospes、三個痛點、兩位客人、主人自己，最後收回主題。

這學期提出三件產品，對應兩位收到的人：

| 產品 | 給誰 | 進度 | 頁面 |
|---|---|---|---|
| 酬勞袋・版本一：三摺口袋 | 來系上授課、審查、出席會議的貴賓 | 可打樣 | `envelope.html#v1` |
| 酬勞袋・版本二：心形（剪下心變卡片、本體變衣櫃吊牌） | 同上 | 待打樣 | `envelope.html#v2` |
| 旅行牙刷盒 | 出門住宿的高中生 | 概念 | `toothbrush.html` |
| 餐旅系香包 | 系上自己 | 計畫草案 | `sachet.html` |

## 線上瀏覽

GitHub Pages：https://6608-liedrz.github.io/thu-hospitality-creative/

## 在自己的電腦上看

純靜態網站，不需要安裝套件。在專案根目錄啟動任何靜態伺服器即可：

```bash
python3 -m http.server 8765
# 打開 http://localhost:8765/
```

直接雙擊 HTML 檔也能看，但 3D 檢視器的心形貼圖在部分瀏覽器的 `file://` 下可能讀不到，建議用伺服器。

## 專案結構

```
index.html  envelope.html  toothbrush.html  sachet.html   ← 由 tools/build_site.py 產生，請勿直接修改
src/                      頁面模板（要改文字請改這裡）
  partials/               共用片段：酬勞袋 3D 零件、牙刷盒與香包示意圖
assets/
  css/site.css            全站視覺系統（系徽黃＋系徽深灰）
  css/viewer.css          3D 產品檢視器
  js/story.js            首頁：章節側欄、進度線、hospes 主客互換
  js/envelope.js          酬勞袋頁：捲動摺疊、鈔票遮蔽、明細卡近照
  js/viewer.js            3D 產品檢視器（旋轉、縮放、摺疊步驟、配色切換）
  js/heart-model.js       心形酬勞袋的貼圖清單
  img/heart/              心形酬勞袋貼圖
docs/
  PRODUCT.md              產品與受眾
  DESIGN.md               視覺系統（色彩、字體、元件）
  process.md              設計過程與主要決策
tools/
  build_site.py           組裝網站
  shot.py                 開發用截圖（需要 Playwright）
  envelope-model/         酬勞袋 3D 模型的原始生成腳本（存檔）
```

## 修改內容

1. 編輯 `src/` 裡的頁面模板，或 `src/partials/` 裡的片段。
2. 執行 `python3 tools/build_site.py`，重新產生根目錄的四個 HTML 檔。
3. 啟動伺服器檢查後再提交。

模板標記：`{{HEAD:標題|說明}}`、`{{NAV:頁面}}`、`{{FOOT}}`、`{{PART:檔名}}`、`{{ENV_THUMB}}`。

## 資料來源

- 一次用旅宿用品規定：環境部〈一次用旅宿用品限制使用對象及實施方式〉（2023 年 7 月公告，2025 年 1 月 1 日施行），整理自天下雜誌微笑台灣、台灣英文新聞、公視新聞，連結見牙刷盒頁。
- 文化物件三層次：Lin, R. T. (2007). Transforming Taiwan aboriginal cultural features into modern product design. *International Journal of Design*, 1(2), 45–53.

## 授權

程式碼採 MIT 授權；產品設計、圖面與文字內容保留所有權利。系徽為東海大學所有。詳見 `LICENSE`。

本網站為課程設計提案，圖面皆為模擬示意，實際成品以打樣為準。
