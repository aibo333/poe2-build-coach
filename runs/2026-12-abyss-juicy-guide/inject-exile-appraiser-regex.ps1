﻿<#
.SYNOPSIS
    將惡魔貓《1.0 深淵／碑牌／換界石》正則書籤批次注入 Exile Appraiser（流亡鑑價，Windows 版）。

.DESCRIPTION
    依據 Hsiung-Shao/exile-appraiser 官方規格（regex_state.json schema 5 與 --regex-bookmarks-file CLI）：
    - 預設模式（-Mode Cli）：自動尋找 ExileAppraiser.exe，將正則封裝為官方書籤包（JSON -> gzip -> base64url），
      透過 --regex-bookmarks-file 交給 Exile Appraiser 跳出原生確認視窗套用（程式開著也能直接安全匯入，不會覆蓋現有書籤）。
    - 離線直寫模式（-Mode DirectJson）：直接備份並合併寫入 %APPDATA%\exile-appraiser\regex_state.json
      （建議先關閉 Exile Appraiser 再執行此模式）。

.EXAMPLE
    # 預設（推薦）：呼叫 Exile Appraiser 原生匯入確認視窗
    & "C:\path\to\inject-exile-appraiser-regex.ps1"

.EXAMPLE
    # 離線直寫模式（先關閉 Exile Appraiser）
    & "C:\path\to\inject-exile-appraiser-regex.ps1" -Mode DirectJson
#>

[CmdletBinding()]
param(
    [ValidateSet("Cli", "DirectJson")]
    [string]$Mode = "Cli",

    [string]$ExePath = "",

    [string]$StatePath = ""
)

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)

# 1. 定義要注入的 PoE2 書籤資料夾與自訂正則清單（來源：devilcatpoe.com/leagues/tablet-regex-1-0 與深淵攻略）
$FolderTablets   = "1.0 碑牌正則（惡魔貓）"
$FolderWaystones = "1.0 換界石正則（惡魔貓）"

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
    [ordered]@{ name = $FolderTablets;   collapsed = $false },
    [ordered]@{ name = $FolderWaystones; collapsed = $false }
)

$TargetBookmarks = @(
    # --- 1.0 碑牌正則（全 8 種機制） ---
    (New-CustomBookmark "深淵碑牌" '效用|變動詞|奇額|外盜|無盡深淵|褻瀆通貨|已關閉|深淵詞|道深淵|額外稀有怪' $FolderTablets),
    (New-CustomBookmark "總督碑牌" '效用|變動詞|奇額|外盜|物品數量' $FolderTablets),
    (New-CustomBookmark "輻照碑牌" '效用|變動詞|奇額|外盜' $FolderTablets),
    (New-CustomBookmark "探險碑牌" '"效用|變動詞|奇額|外盜|個維|日誌|符文詞|符文怪物會"' $FolderTablets),
    (New-CustomBookmark "神廟碑牌" '水晶|機率|效用|變動詞|奇額|外盜' $FolderTablets),
    (New-CustomBookmark "裂痕碑牌" '效用|變動詞|奇額|外盜|穩定|胎贈|之血|金幣' $FolderTablets),
    (New-CustomBookmark "祭祀碑牌" '額外變動|傳奇怪物|額外重骰|預兆' $FolderTablets),
    (New-CustomBookmark "譫妄碑牌" '效用|變動詞|奇額|生成傳奇|破碎|斷片|召喚|程度' $FolderTablets),

    # --- 1.0 換界石／地圖正則 ---
    (New-CustomBookmark "深淵嚴格圖（效能25%+ 稀有40%+）" '"怪物效能.*(2[5-9]|[3-9][0-9]|[1-9][0-9]{2})" "物品稀有度.*([4-9][0-9]|[1-9][0-9]{2})"' $FolderWaystones),
    (New-CustomBookmark "深淵寬鬆圖（效能25%+ 稀有25%+）" '"怪物效能.*(2[5-9]|[3-9][0-9]|[1-9][0-9]{2})" "物品稀有度.*(2[5-9]|[3-9][0-9]|[1-9][0-9]{2})"' $FolderWaystones),
    (New-CustomBookmark "物品稀有度 40%+" '物品稀有度.*([4-9][0-9]|[1-9][0-9]{2})' $FolderWaystones),
    (New-CustomBookmark "怪物效能 30%+" '怪物效能.*([3-9][0-9]|[1-9][0-9]{2})' $FolderWaystones),
    (New-CustomBookmark "換界石掉落 120%+" '換界石掉落.*(1[2-9][0-9])' $FolderWaystones),
    (New-CustomBookmark "換界石掉落 135%+（聖母殿／萊基亞塔）" '換界石掉落.*(13[5-9]|1[4-9][0-9]|[2-9][0-9]{2})' $FolderWaystones),
    (New-CustomBookmark "祭祀專用（怪群規模 30%+）" '怪群規模.*([3-9][0-9]|[1-9][0-9]{2})' $FolderWaystones),
    (New-CustomBookmark "T14 地圖" '"階級 14"' $FolderWaystones)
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
    Write-Host "[Exile Appraiser] 已打包 $($TargetBookmarks.Count) 筆 PoE2 正則書籤至暫存檔：$tmpFile" -ForegroundColor Cyan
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

# 確保 schema / folders / bookmarks 欄位存在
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

# 合併資料夾（不重複新增）
$poe2Folders = New-Object System.Collections.ArrayList
foreach ($f in @($state.folders.poe2)) { [void]$poe2Folders.Add($f) }
foreach ($tf in $TargetFolders) {
    $exists = $poe2Folders | Where-Object { $_.name -eq $tf.name }
    if (-not $exists) { [void]$poe2Folders.Add($tf) }
}
$state.folders.poe2 = @($poe2Folders)

# 合併書籤（同遊戲 + 同資料夾 + 同名稱則就地更新，否則新增）
$bmList = New-Object System.Collections.ArrayList
foreach ($b in @($state.bookmarks)) { [void]$bmList.Add($b) }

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

# 原子寫入（UTF-8 無 BOM）
$outJson = $state | ConvertTo-Json -Depth 12
$tmpState = "$StatePath.tmp"
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)
[System.IO.File]::WriteAllText($tmpState, $outJson, $utf8NoBom)
Move-Item -LiteralPath $tmpState -Destination $StatePath -Force

Write-Host "[完成] 已寫入 $StatePath（新增 $added 筆、更新 $updated 筆）。請重新啟動 Exile Appraiser 查看書籤！" -ForegroundColor Green
