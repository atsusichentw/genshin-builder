# 原神配隊小幫手

勾選自己擁有的原神角色與命座，選擇要配幾隊，網站會依照攻略資料庫自動排出**角色互不重複、總分最高**的隊伍組合。純靜態網頁，可直接部署到 GitHub Pages。

## 功能

- 129 位角色（到 7.2 版本），每位角色都有頭像，可以依元素、星級、名稱篩選
- 每位角色可設定 C0–C6 命座；按 ★ 可指定「一定要上場」
- 可自訂隊伍數量（1–10 隊）；可選擇「盡量讓每隊都有治療／護盾」
- 每隊結果都會顯示：攻略評級、主C／輔助／生存定位、替補說明，以及命座帶來的加成
- 資料存在瀏覽器（localStorage）；也可以匯出、匯入，或複製分享連結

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
| `js/characters.js` | 角色清單（自動產生） |
| `js/teams.js` | **配隊資料庫**：隊伍範本、角色標籤、命座加分 |
| `js/solver.js` | 配隊演算法 |
| `js/app.js` | 介面邏輯 |
| `assets/avatars/` | 角色頭像 |
| `tools/update_characters.py` | 新角色上線後更新角色清單與頭像 |

## 配隊演算法

1. `teams.js` 中每個隊伍範本有 4 格，每格依攻略列出首選與替補角色（替補會打折扣）。
2. 程式會依你擁有的角色，把每個範本展開成各種可行組合並計分。分數由三部分組成：
   - 攻略評級：S 100、A 88、B 76、C 64
   - 替補品質
   - 命座加分（關鍵命座額外加分，主C 的命座加成 ×1.5）
3. 用分支界定搜尋挑出 N 隊，條件是角色不重複、總分最高。旅行者只算一位角色。
4. 剩下的角色如果湊不出攻略範本，會依「主C＋增益＋生存」的原則自動湊成「自由組合」。

## 新角色上線時

1. 執行 `python tools/update_characters.py`，更新角色清單並下載頭像。
2. 在 `js/teams.js` 補上新角色：
   - `TEAMS` 加入配隊範本
   - `TAGS` 加入對應標籤（例如 `healer`、`dps`）
   - `CONS` 加入命座加分

slot 語法：`"xingqiu|yelan~.95|fischl@6~.8|#healer~.7|*hydro~.6"`

| 寫法 | 意思 |
|---|---|
| <code>&#124;</code> | 分隔候選角色，排越前面越優先 |
| `~0.9` | 替補品質，1 代表最佳 |
| `@6` | 需要 6 命以上才能放進這格 |
| `#tag` | 任何擁有該標籤的角色 |
| `*元素` | 任何該元素的角色 |

## 資料來源

- 配隊：KeqingMains quickguide、GameWith（7.2 meta）、Pocket Gamer 7.2 Tier List、Beebom 7.1 Tier List、FandomWire、allthings.how 等，整理於 2026 年 12 月
- 頭像與角色資料：Project Amber（gi.yatta.moe）

本站為非官方粉絲作品，原神相關圖像版權屬於 HoYoverse。
