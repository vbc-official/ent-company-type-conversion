<#
.SYNOPSIS
PowerShell runner for standalone skill repository ent-company-type-conversion.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ent-company-type-conversion'
)

$ErrorActionPreference = 'Stop'
$SkillId = '013'
$SkillSlug = 'ent-company-type-conversion'
$RepoUrl = 'https://github.com/vbc-official/ent-company-type-conversion.git'

$RequiredInputs = @(
    @{ Field = 'Loại hình hiện tại và loại hình đích'; Detail = 'Xác định rõ cặp chuyển đổi (TNHH 1TV <-> TNHH 2TV <-> Cổ phần, hoặc DNTN -> TNHH/CTCP).' },
    @{ Field = 'Lý do và phương thức chuyển đổi'; Detail = 'Do chuyển nhượng vốn, tiếp nhận thành viên/cổ đông mới, hay chuyển đổi không thay đổi chủ sở hữu.' },
    @{ Field = 'Danh sách thành viên/cổ đông mới'; Detail = 'Thông tin pháp lý và tỷ lệ sở hữu vốn của tất cả các bên sau chuyển đổi.' },
    @{ Field = 'Tình trạng thuế và hóa đơn'; Detail = 'Mã số thuế hiện tại, tình trạng quyết toán thuế và hóa đơn điện tử đang sử dụng.' }
)
$Checklist = @(
    'Nghị quyết/Quyết định và Biên bản họp thông qua việc chuyển đổi loại hình doanh nghiệp.',
    'Giấy đề nghị đăng ký doanh nghiệp và Điều lệ công ty theo loại hình mới.',
    'Danh sách thành viên/cổ đông mới và hồ sơ giao dịch vốn (chuyển nhượng/góp thêm).',
    'Checklist đồng bộ con dấu, hóa đơn điện tử, chữ ký số, ngân hàng và giấy phép con.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Chuyển đổi loại hình doanh nghiệp (TNHH sang Cổ phần và ngược lại)'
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
