<#
.SYNOPSIS
    將惡魔貓《1.0 深淵／碑牌／換界石》倉庫大整理分箱順序正則（3 資料夾・23 筆書籤）批次注入 Exile Appraiser（流亡鑑價，Windows 版）。

.DESCRIPTION
    依據 Hsiung-Shao/exile-appraiser 官方規格（regex_state.json schema 5 與 --regex-bookmarks-file CLI）：
    - 預設模式（-Mode Cli）：自動尋找 ExileAppraiser.exe，將正則封裝為官方書籤包（JSON -> gzip -> base64url），
      透過 --regex-bookmarks-file 交給 Exile Appraiser 跳出原生確認視窗套用（程式開著也能直接安全匯入，不會覆蓋現有書籤）。
    - 離線直寫模式（-Mode DirectJson）：直接備份並合併寫入 %APPDATA%\exile-appraiser\regex_state.json
      （建議先關閉 Exile Appraiser 再執行此模式）。

    注入後的 3 個 PoE2 書籤資料夾皆已依「倉庫大整理最佳過濾順序」編號，整理時由上往下依序點擊抽出移倉即可：
    1. 1.0 換界石分箱順序（由上往下點） — 9 筆
    2. 1.0 深淵碑牌分層（由貴到便宜）   — 5 筆
    3. 1.0 其他碑牌正則（惡魔貓）       — 9 筆

.EXAMPLE
    # 預設（推薦）：呼叫 Exile Appraiser 原生匯入確認視窗
    & "C:\Users\你的帳號\Downloads\inject-exile-appraiser-regex.ps1"

.EXAMPLE
    # 離線直寫模式（先關閉 Exile Appraiser，保留既有書籤並合併）
    & "C:\Users\你的帳號\Downloads\inject-exile-appraiser-regex.ps1" -Mode DirectJson

.EXAMPLE
    # 離線清空重寫模式（先關閉 Exile Appraiser，備份後清空所有既有 PoE2 書籤／資料夾再注入 23 筆新書籤）
    & "C:\Users\你的帳號\Downloads\inject-exile-appraiser-regex.ps1" -Mode DirectJson -ClearExisting
#>

[CmdletBinding()]
param(
    [ValidateSet("Cli", "DirectJson")]
    [string]$Mode = "Cli",

    [switch]$ClearExisting,

    [string]$ExePath = "",

    [string]$StatePath = ""
)

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)

# 1. 定義要注入的 3 個 PoE2 書籤資料夾與依序正則（共 23 筆）
$FolderWaystones    = "1.0 換界石分箱順序（由上往下點）"
$FolderAbyssTablets = "1.0 深淵碑牌分層（由貴到便宜）"
$FolderOtherTablets = "1.0 其他碑牌正則（惡魔貓）"

function New-CustomBookmark {
    param(
        [string]$Name,
        [string]$Query,
        [string]$Folder
    )
    return [ordered]@{
        name   = $Name
        page   = "@custom"
        game   = "poe2"
        mode   = "any"
        lang   = "zh"
        keys   = @($Query)
        alt    = @()
        folder = $Folder
    }
}

$TargetFolders = @(
    [ordered]@{ name = $FolderWaystones;    collapsed = $false },
    [ordered]@{ name = $FolderAbyssTablets; collapsed = $false },
    [ordered]@{ name = $FolderOtherTablets; collapsed = $true  }
)

$TargetBookmarks = @(
    # --- 資料夾 1：換界石分箱順序（批量瓦完 T15 後由上往下依序抽出移倉） ---
    (New-CustomBookmark "01 剔除 T14（瓦降級）" '"階級 14"' $FolderWaystones),
    (New-CustomBookmark "02 抽出 T16（瓦升級）" '"階級 16"' $FolderWaystones),
    (New-CustomBookmark "03 ★深淵嚴格雙高（效能25%+ 稀有40%+）" '"怪物效能.*(2[5-9]|[3-9][0-9]|[1-9][0-9]{2})" "物品稀有度.*([4-9][0-9]|[1-9][0-9]{2})"' $FolderWaystones),
    (New-CustomBookmark "04 聖母殿／萊基亞塔（換界石掉落135%+）" '換界石掉落.*(13[5-9]|1[4-9][0-9]|[2-9][0-9]{2})' $FolderWaystones),
    (New-CustomBookmark "05 深淵寬鬆雙高（效能25%+ 稀有25%+）" '"怪物效能.*(2[5-9]|[3-9][0-9]|[1-9][0-9]{2})" "物品稀有度.*(2[5-9]|[3-9][0-9]|[1-9][0-9]{2})"' $FolderWaystones),
    (New-CustomBookmark "06 單項頂級怪物效能（30%+）" '怪物效能.*([3-9][0-9]|[1-9][0-9]{2})' $FolderWaystones),
    (New-CustomBookmark "07 專打祭祀（怪群規模30%+）" '怪群規模.*([3-9][0-9]|[1-9][0-9]{2})' $FolderWaystones),
    (New-CustomBookmark "08 單項高物品稀有度（40%+）" '物品稀有度.*([4-9][0-9]|[1-9][0-9]{2})' $FolderWaystones),
    (New-CustomBookmark "09 寬鬆換界石掉落（120%+）" '換界石掉落.*(1[2-9][0-9])' $FolderWaystones),

    # --- 資料夾 2：深淵碑牌分層（點滿 4 詞後由貴到便宜依序抽出） ---
    (New-CustomBookmark "01 ★★★天價（無盡深淵＋變動詞／效用）" '"無盡深淵" "變動詞|效用"' $FolderAbyssTablets),
    (New-CustomBookmark "02 ★★核心必留（單詞：無盡深淵）" '無盡深淵' $FolderAbyssTablets),
    (New-CustomBookmark "03 ★地底輔助（褻瀆／深淵詞／已關閉／效用／變動）" '褻瀆通貨|深淵詞|已關閉|效用|變動詞' $FolderAbyssTablets),
    (New-CustomBookmark "04 特殊／過氣分流（流亡者／奇額／道深淵／額外稀有怪）" '外盜|奇額|道深淵|額外稀有怪' $FolderAbyssTablets),
    (New-CustomBookmark "05 深淵總正則（全抓快掃）" '效用|變動詞|奇額|外盜|無盡深淵|褻瀆通貨|已關閉|深淵詞|道深淵|額外稀有怪' $FolderAbyssTablets),

    # --- 資料夾 3：其他 7 種機制碑牌正則（含裂痕／祭祀高價雙詞交集） ---
    (New-CustomBookmark "裂痕天價交集（金幣＋效用／穩定）" '"金幣" "效用|穩定"' $FolderOtherTablets),
    (New-CustomBookmark "裂痕碑牌（總正則）" '效用|變動詞|奇額|外盜|穩定|胎贈|之血|金幣' $FolderOtherTablets),
    (New-CustomBookmark "祭祀高價交集（額外重骰＋預兆／變動）" '"額外重骰" "預兆|額外變動"' $FolderOtherTablets),
    (New-CustomBookmark "祭祀碑牌（總正則）" '額外變動|傳奇怪物|額外重骰|預兆' $FolderOtherTablets),
    (New-CustomBookmark "譫妄碑牌" '效用|變動詞|奇額|生成傳奇|破碎|斷片|召喚|程度' $FolderOtherTablets),
    (New-CustomBookmark "探險碑牌" '"效用|變動詞|奇額|外盜|個維|日誌|符文詞|符文怪物會"' $FolderOtherTablets),
    (New-CustomBookmark "神廟碑牌" '水晶|機率|效用|變動詞|奇額|外盜' $FolderOtherTablets),
    (New-CustomBookmark "總督碑牌" '效用|變動詞|奇額|外盜|物品數量' $FolderOtherTablets),
    (New-CustomBookmark "輻照碑牌" '效用|變動詞|奇額|外盜' $FolderOtherTablets)
)

function Find-ExileAppraiserExe {
    param([string]$Hint)
    if ($Hint -and (Test-Path -LiteralPath $Hint)) {
        return (Resolve-Path -LiteralPath $Hint).Path
    }
    $regPath = "HKCU:\Software\c805721a-9270-5327-9a8c-78957523e59b"
    if (Test-Path $regPath) {
        $installLoc = (Get-ItemProperty -Path $regPath -ErrorAction SilentlyContinue).InstallLocation
        if ($installLoc) {
            $candidate = Join-Path $installLoc "ExileAppraiser.exe"
            if (Test-Path -LiteralPath $candidate) { return $candidate }
        }
    }
    $defaultExe = Join-Path $env:LOCALAPPDATA "Programs\ExileAppraiser\ExileAppraiser.exe"
    if (Test-Path -LiteralPath $defaultExe) { return $defaultExe }
    return $null
}

function ConvertTo-GzipBase64Url {
    param([string]$JsonText)
    $utf8Bytes = [System.Text.Encoding]::UTF8.GetBytes($JsonText)
    $ms = New-Object System.IO.MemoryStream
    $gz = New-Object System.IO.Compression.GZipStream($ms, [System.IO.Compression.CompressionLevel]::Optimal, $true)
    $gz.Write($utf8Bytes, 0, $utf8Bytes.Length)
    $gz.Close()
    $compressed = $ms.ToArray()
    $ms.Close()
    $b64 = [Convert]::ToBase64String($compressed)
    return $b64.TrimEnd('=').Replace('+', '-').Replace('/', '_')
}

if ($Mode -eq "Cli") {
    if ($ClearExisting) {
        Write-Warning "-ClearExisting 僅適用於 -Mode DirectJson（Cli 模式的 --regex-bookmarks-file 僅支援合併匯入，無法清空舊書籤）。"
        Write-Warning "請先關閉 Exile Appraiser，並改用：-Mode DirectJson -ClearExisting"
        exit 1
    }

    $resolvedExe = Find-ExileAppraiserExe -Hint $ExePath
    if (-not $resolvedExe) {
        Write-Warning "找不到 ExileAppraiser.exe（已檢查登錄檔與 $env:LOCALAPPDATA\Programs\ExileAppraiser\ExileAppraiser.exe）。"
        Write-Warning "若您使用免安裝版（portable），請加上 -ExePath `"C:\路徑\ExileAppraiser.exe`"，或改用 -Mode DirectJson。"
        exit 1
    }

    $pack = [ordered]@{
        kind      = "regex-bookmarks"
        v         = 1
        folders   = [ordered]@{
            poe1 = @()
            poe2 = $TargetFolders
        }
        bookmarks = $TargetBookmarks
    }

    $packJson = $pack | ConvertTo-Json -Depth 10 -Compress
    $shareCode = ConvertTo-GzipBase64Url -JsonText $packJson

    $tmpFile = Join-Path $env:TEMP "exile-appraiser-abyss-bookmarks.txt"
    $utf8NoBom = New-Object System.Text.UTF8Encoding($false)
    [System.IO.File]::WriteAllText($tmpFile, $shareCode, $utf8NoBom)

    Write-Host "[Exile Appraiser] 找到執行檔：$resolvedExe" -ForegroundColor Cyan
    Write-Host "[Exile Appraiser] 已打包 $($TargetBookmarks.Count) 筆 PoE2 依序分箱書籤至暫存檔：$tmpFile" -ForegroundColor Cyan
    Write-Host "[Exile Appraiser] 正在呼叫 Exile Appraiser 匯入確認視窗，請在彈出視窗按下「套用」..." -ForegroundColor Green

    Start-Process -FilePath $resolvedExe -ArgumentList "--regex-bookmarks-file=$tmpFile"
    exit 0
}

# === DirectJson 模式：直接合併寫入 %APPDATA%\exile-appraiser\regex_state.json ===
$running = Get-Process -Name "ExileAppraiser" -ErrorAction SilentlyContinue
if ($running) {
    Write-Warning "偵測到 ExileAppraiser 正在執行中！直接修改 regex_state.json 可能被程式覆蓋。"
    Write-Warning "請先關閉 ExileAppraiser 後再執行 -Mode DirectJson，或改用預設的 -Mode Cli。"
    exit 1
}

if (-not $StatePath) {
    $StatePath = Join-Path $env:APPDATA "exile-appraiser\regex_state.json"
}

$stateDir = Split-Path -Parent $StatePath
if (-not (Test-Path -LiteralPath $stateDir)) {
    New-Item -ItemType Directory -Path $stateDir -Force | Out-Null
}

if (Test-Path -LiteralPath $StatePath) {
    $stamp = Get-Date -Format "yyyyMMdd-HHmmss"
    $bakPath = "$StatePath.bak.$stamp"
    Copy-Item -LiteralPath $StatePath -Destination $bakPath -Force
    Write-Host "[備份] 已備份原始設定至：$bakPath" -ForegroundColor Yellow
    $rawText = [System.IO.File]::ReadAllText($StatePath, [System.Text.Encoding]::UTF8)
    $state = $rawText | ConvertFrom-Json
} else {
    $state = [pscustomobject]@{
        schema         = 5
        game           = "poe2"
        page           = "waystone_mods"
        mode           = "any"
        lang           = "zh"
        bilingual      = $false
        current        = @()
        bookmarks      = @()
        numeric        = [pscustomobject]@{}
        custom         = @()
        excludes       = @()
        outScope       = "combined"
        collapsed      = @()
        folders        = [pscustomobject]@{ poe1 = @(); poe2 = @() }
        uncatCollapsed = @()
    }
}

if (-not ($state.PSObject.Properties.Name -contains "schema")) {
    $state | Add-Member -NotePropertyName "schema" -NotePropertyValue 5
} elseif ($state.schema -lt 5) {
    $state.schema = 5
}
if (-not ($state.PSObject.Properties.Name -contains "folders") -or $null -eq $state.folders) {
    $state | Add-Member -NotePropertyName "folders" -NotePropertyValue ([pscustomobject]@{ poe1 = @(); poe2 = @() }) -Force
}
if (-not ($state.folders.PSObject.Properties.Name -contains "poe2") -or $null -eq $state.folders.poe2) {
    $state.folders | Add-Member -NotePropertyName "poe2" -NotePropertyValue @() -Force
}
if (-not ($state.PSObject.Properties.Name -contains "bookmarks") -or $null -eq $state.bookmarks) {
    $state | Add-Member -NotePropertyName "bookmarks" -NotePropertyValue @() -Force
}

$poe2Folders = New-Object System.Collections.ArrayList
if (-not $ClearExisting) {
    foreach ($f in @($state.folders.poe2)) { [void]$poe2Folders.Add($f) }
}
foreach ($tf in $TargetFolders) {
    $exists = $poe2Folders | Where-Object { $_.name -eq $tf.name }
    if (-not $exists) { [void]$poe2Folders.Add($tf) }
}
$state.folders.poe2 = @($poe2Folders)

$bmList = New-Object System.Collections.ArrayList
if ($ClearExisting) {
    # 僅保留非 poe2（例如 poe1）書籤，完整清空所有既有 poe2 正則書籤與暫存條件
    foreach ($b in @($state.bookmarks)) {
        if ($b.game -ne "poe2") { [void]$bmList.Add($b) }
    }
    $state.current        = @()
    $state.custom         = @()
    $state.excludes       = @()
    $state.collapsed      = @()
    $state.uncatCollapsed = @()
    $state.numeric        = [pscustomobject]@{}
    Write-Host "[清空] 已清除所有既有 PoE2 書籤、資料夾與暫存篩選條件（PoE1 設定不受影響）。" -ForegroundColor Yellow
} else {
    foreach ($b in @($state.bookmarks)) { [void]$bmList.Add($b) }
}

$added = 0
$updated = 0
foreach ($tb in $TargetBookmarks) {
    $idx = -1
    for ($i = 0; $i -lt $bmList.Count; $i++) {
        $cur = $bmList[$i]
        $curFolder = if ($cur.PSObject.Properties.Name -contains "folder") { $cur.folder } else { "" }
        if ($cur.game -eq "poe2" -and $cur.name -eq $tb.name -and $curFolder -eq $tb.folder) {
            $idx = $i
            break
        }
    }
    if ($idx -ge 0) {
        $bmList[$idx] = $tb
        $updated++
    } else {
        [void]$bmList.Add($tb)
        $added++
    }
}
$state.bookmarks = @($bmList)

$outJson = $state | ConvertTo-Json -Depth 12
$tmpState = "$StatePath.tmp"
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)
[System.IO.File]::WriteAllText($tmpState, $outJson, $utf8NoBom)
Move-Item -LiteralPath $tmpState -Destination $StatePath -Force

Write-Host "[完成] 已寫入 $StatePath（新增 $added 筆、更新 $updated 筆）。請重新啟動 Exile Appraiser 查看書籤！" -ForegroundColor Green
