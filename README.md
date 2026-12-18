# SPM粵拼（雙色無聲調）字型系統與分層書寫工具（v3.003）

* **開發單位**：匡智紹邦晨輝學校（Hong Chi Shiu Pong Morninghope School）
* **專案顧問**：校長石偉強博士、言語治療師何韋琳博士、教育心理學家趙頌敏姑娘
* **系統開發**：胡健新老師
* **線上測試與下載網址**：<https://spmfont.wowuwoo.com/>

---

## 專案簡介

本專案為專為特殊教育及初學粵語拼讀學生設計的開源雙色粵拼（Jyutping）TrueType OpenType 彩色字型系統。系統將香港教育局標準楷書與無聲調雙色粵拼融合（**聲母為暖陶磚紅 `#FF0000`、韻母為晴空天藍 `#008B8B`**），採用 OpenType `GSUB`（`rclt` / `calt`）與 `GDEF` 精簡編譯結構（`< 64 KB`），在 Windows（Word／PowerPoint／Chrome）與 Apple 平台（iPhone／iPad／Mac 瀏覽器及 Pages）均支援多音詞語、小學四字成語、香港中小學科目、香港特色詞彙及全校師生姓氏自動語境變音，並透過 `COLR` `0xFFFF` 前景色支援自由更改漢字顏色。

### 三層分層書寫字型（v3.003）
1. **SPM粵拼實心（`SPMJyutping_Solid_v3.003.ttf`）**：保留完整楷書筆畫，適合課文閱讀與認字卡。
2. **SPM粵拼虛線（`SPMJyutping_Dotted_v3.003.ttf`）**：提取筆畫正中央單線虛線，適合學生沿線描寫筆順。
3. **SPM粵拼中空（`SPMJyutping_Hollow_v3.003.ttf`）**：保留外輪廓並向內掏空形成書寫軌道，訓練控筆能力。

* **已上線（2026-12-16）**：網頁試打工具「異音自由選」——教師可逐字改選異音讀音（536 組異音、覆蓋 491 隻字，三套字型圖樣逐組像素比對全數通過）；改選過的字下方另設冇標記顯示框，方便截圖製作教材。本功能只改網頁，字型本體沒有改動，版本維持 `v3.003`。
* **已上線（2026-12-18）**：網頁試打工具「俗讀自動提示」——自動讀音屬俗讀的字會在編輯區自動標示（灰底加橙色點線），點按即可改用標準讀音；揀讀音清單附「標準讀音／俗讀」標籤，「查閱自訂讀音與詞組」分頁設「俗讀提示清單」一節。分類逐組查考《廣州話正音字典》標記定案。本功能只改網頁，字型本體沒有改動，版本維持 `v3.003`。

---

## 教育標準與開源授權聲明

* **字形寫法**：遵循香港教育局《香港小學學習字詞表》，並透過 14 種標準漢字結構遞迴組字引擎（100% 採用小學常用字偏旁）補齊香港地名、成語及全校師生姓名用字。
* **拼音規範**：採用香港語言學學會粵語拼音方案（LSHK Jyutping）並省略聲調數字以降低認知負荷。
* **開源組件來源**：
  * **《自由香港楷書》**（Free Hong Kong Font Project）：創用 CC 姓名標示 4.0 國際授權（CC BY 4.0）。
  * **Archivo Narrow**（Google Fonts / Vernon Adams）：SIL 開源字型授權 1.1（SIL OFL 1.1）。
  * **Rime 粵拼詞庫**（`rime-cantonese`）：創用 CC 姓名標示 4.0 國際授權（CC BY 4.0）。
  * **全字庫正楷體**（中華民國數位發展部 [2022] [全字庫]，CNS11643）：SIL 開源字型授權 1.1（SIL OFL 1.1），按需抽字補缺。
  * **fontTools** & **Tailwind CSS**：MIT License。

## 相關文件與工作紀錄

* 完整技術說明書：[`SPM_Jyutping_Documentation.md`](./SPM_Jyutping_Documentation.md)
* 日常維護與發布操作手冊：[`SPM_Operation_Manual.md`](./SPM_Operation_Manual.md)
* 專案開發規則：[`GEMINI.md`](./GEMINI.md)
* 每日開發工作紀錄：[`work_logs/README.md`](./work_logs/README.md)