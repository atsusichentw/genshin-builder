# 原神配隊小幫手

勾選自己擁有的原神角色與命座，選擇要配幾隊，網站會依照攻略資料庫自動排出**角色互不重複、總分最高**的隊伍組合。純靜態網頁，可直接部署到 GitHub Pages。

## 功能

- 131 位角色（到 7.3 版本），每位角色都有頭像，可以依元素、星級、名稱篩選
- 每位角色可設定 C0–C6 命座；按 ★ 可指定「一定要上場」
- 可自訂隊伍數量（1–10 隊）；可選擇「盡量讓每隊都有治療／護盾」
- 每隊結果都會顯示：攻略評級、主C／輔助／生存定位、替補說明，以及命座帶來的加成
- **連招按法**：每隊附一輪標準按法（例如「芙寧娜 E Q → 絲柯克 E 普攻5段 Q」），並附攻略來源連結；查無攻略原文的隊伍會標示「依角色技能整理」
- 資料存在瀏覽器（localStorage）；可複製分享連結給別人
- **多國語言**：繁體中文、简体中文、日本語、English（依瀏覽器語言自動選擇，可手動切換）
- **深色／淺色模式**：預設跟隨系統，可手動切換並記住
- **手機版 RWD**：配隊列固定在畫面底部，命座改用 −／＋ 按鈕
- **PWA**：可安裝到主畫面，第一次開啟後會快取所有檔案（含頭像），之後完全離線也能使用

## 部署到 GitHub Pages

```bash
git init
git add .
git commit -m "init"
git branch -M main
git remote add origin https://github.com/<你的帳號>/<repo>.git
git push -u origin main
```

推送後，到 GitHub repo → **Settings → Pages**，Source 選 `Deploy from a branch`，Branch 選 `main`、資料夾選 `/ (root)`。等一兩分鐘，網址就是 `https://<你的帳號>.github.io/<repo>/`。

## 檔案結構

| 檔案 | 說明 |
|---|---|
| `index.html` | 頁面 |
| `css/style.css` | 樣式 |
| `js/characters.js` | 角色清單與四語名稱（自動產生） |
| `js/i18n.js` | 介面與攻略文字翻譯（自動產生） |
| `sw.js` | Service Worker（離線快取） |
| `manifest.webmanifest` | PWA 設定 |
| `tools/i18n_source.json` | **翻譯原稿**（繁中／日文／英文） |
| `tools/build_i18n.py` | 由翻譯原稿產生 `js/i18n.js`，簡中以 OpenCC 自動轉換 |
| `js/teams.js` | 配隊資料庫（由 `tools/build_teams.py` 自動產生） |
| `tools/team_data.py` | **隊伍資料**（GameWith 標準配隊） |
| `tools/cons_data.py` | **命座資料**（加分、定位變化、四語說明） |
| `tools/rotations.json` | **連招資料**（每隊一輪按法、說明與來源） |
| `js/solver.js` | 配隊演算法 |
| `js/app.js` | 介面邏輯 |
| `assets/avatars/` | 角色頭像 |
| `assets/icons/` | App 圖示 |
| `tools/update_characters.py` | 新角色上線後更新角色清單與頭像 |

## 配隊演算法

1. `teams.js` 中每個隊伍範本有 4 格，每格依攻略列出首選與替補角色（替補會打折扣）。
2. 程式會依你擁有的角色，把每個範本展開成各種可行組合並計分。分數由三部分組成：
   - 攻略評級：S 100、A 88、B 76、C 64
   - 替補品質
   - 命座加分（關鍵命座額外加分，主C 的命座加成 ×1.5）
   - 命座造成的定位變化：例如芙寧娜 6 命可擔任生存位、那維萊特 1 命可以自保。這時生存位會改放輸出或增益角色；6 命班尼特在非火近戰主C隊會扣分
3. 用分支界定搜尋挑出 N 隊，條件是角色不重複、總分最高。旅行者只算一位角色。
4. 剩下的角色如果湊不出攻略範本，會依「主C＋增益＋生存」的原則自動湊成「自由組合」。

## 更新網站內容時（重要）

每次修改檔案後，請把 `sw.js` 第一行的 `VERSION` 加一（例如 `v3` → `v4`），已安裝的使用者才會拿到新的離線快取。

## 配隊與命座資料（主要參考 GameWith）

- 隊伍：`tools/team_data.py`（以 GameWith「最強パーティ編成」與各角色編成為主）
- 命座加分與定位變化：`tools/cons_data.py`（依 GameWith 凸評價換算）
  - `CONS`：每個命座的加分與說明（同時寫好日文、英文）
  - `ROLES`：命座造成的定位變化，例如芙寧娜 6 命可擔任生存位、那維萊特 1 命可自保、班尼特 6 命對非火近戰主C扣分
- 改完後執行：
  ```bash
  python tools/build_teams.py      # 產生 js/teams.js，並把翻譯合併進 tools/i18n_source.json
  pip install opencc-python-reimplemented
  python tools/build_i18n.py       # 產生 js/i18n.js（簡中自動轉換）
  ```
  `build_teams.py` 會檢查角色 key 是否存在、每個片語是否都有日文與英文翻譯，缺少時會直接報錯。
- 連招：`tools/rotations.json`，以隊伍 id 為 key：
  ```json
  "neuv-hyper": {"rot": "2:E Q > 3:hE Q > 4:E Q > 1:Q E CA~12s", "note": {"zh": "…", "ja": "…", "en": "…"}, "src": "https://…"}
  ```
  `數字:` 是隊伍第幾格（1＝主C），動作代號：`E` 點按E、`hE` 長按E、`Q`、`N3` 普攻3段、`CA` 重擊、`P` 下落、`D` 衝刺、`J` 跳躍，可串接（`N2CA`）、重複（`*3`）、加站場時間（`~12s`）。`build_teams.py` 會檢查格式。
- 介面文字的翻譯在 `tools/i18n_source.json` 的 `ui`。

## 新角色上線時

1. 執行 `python tools/update_characters.py`，更新角色清單（含四語名稱）並下載頭像。
2. 在 `tools/team_data.py` 加入配隊、在 `tools/cons_data.py` 加入命座資料，並在 `build_teams.py` 的 `TAGS` 補上標籤（例如 `healer`、`dps`）。
3. 依序執行 `build_teams.py`、`build_i18n.py`，並把 `sw.js` 的 `VERSION` 加一。

slot 語法：`"xingqiu|yelan~.95|fischl@6~.8|#healer~.7|*hydro~.6"`

| 寫法 | 意思 |
|---|---|
| <code>&#124;</code> | 分隔候選角色，排越前面越優先 |
| `~0.9` | 替補品質，1 代表最佳 |
| `@6` | 需要 6 命以上才能放進這格 |
| `#tag` | 任何擁有該標籤的角色 |
| `*元素` | 任何該元素的角色 |

## 資料來源

- 配隊與命座：以 GameWith（gamewith.jp / gamewith.net）的最強編成與凸評價為主，KeqingMains 為輔，整理於 2026 年 12 月
- 頭像與角色資料：Project Amber（gi.yatta.moe）

本站為非官方粉絲作品，原神相關圖像版權屬於 HoYoverse。
