<#
.SYNOPSIS
PowerShell runner for standalone skill repository ent-copyright-software-registration.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ent-copyright-software-registration'
)

$ErrorActionPreference = 'Stop'
$SkillId = '021'
$SkillSlug = 'ent-copyright-software-registration'
$RepoUrl = 'https://github.com/vbc-official/ent-copyright-software-registration.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin Tác phẩm'; Detail = 'Tên tác phẩm, loại hình (Chương trình máy tính, Tác phẩm mỹ thuật ứng dụng, Tác phẩm viết...), ngày hoàn thành và tình trạng công bố.' },
    @{ Field = 'Thông tin Tác giả & Chủ sở hữu'; Detail = 'CCCD của các tác giả trực tiếp sáng tạo; Giấy chứng nhận ĐKDN nếu công ty là Chủ sở hữu quyền tác giả.' },
    @{ Field = 'Căn cứ xác lập quyền sở hữu'; Detail = 'Quyết định giao việc (nếu nhân viên tạo ra theo nhiệm vụ) hoặc Hợp đồng thuê sáng tạo/chuyển nhượng quyền tác giả kèm biên bản nghiệm thu.' },
    @{ Field = 'Bản sao tác phẩm'; Detail = 'Với phần mềm: mã nguồn (định dạng PDF in 25 trang đầu và 25 trang cuối nếu quá dài) + giao diện chính + đĩa CD/USB lưu trữ.' }
)
$Checklist = @(
    'Tờ khai đăng ký quyền tác giả theo mẫu Thông tư 08/2023/TT-BVHTTDL.',
    'Mẫu Quyết định giao việc / Hợp đồng giao quyền sở hữu và Văn bản cam đoan của tác giả.',
    'Hướng dẫn đóng quyển 02 bản sao tác phẩm (mã nguồn/hình ảnh) và lưu trữ phương tiện điện tử.',
    'Checklist kiểm tra hồ sơ trước khi nộp Cục Bản quyền tác giả.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Đăng ký Bản quyền tác giả phần mềm và tác phẩm sáng tạo'
            Category = 'Pháp lý Doanh nghiệp & Đăng ký Kinh doanh'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
