$ErrorActionPreference = 'Stop'

$utf8Encoding = New-Object System.Text.UTF8Encoding($false)
[Console]::OutputEncoding = $utf8Encoding

function Read-Utf8File {
    param([string] $Path)

    return [IO.File]::ReadAllText($Path, $utf8Encoding)
}

$fencedBlockPattern = '(?ms)^[ \t]*(?<fence>```|~~~)[^\r\n]*\r?\n.*?^[ \t]*\k<fence>[ \t]*\r?(?=\n|$)'
$htmlCommentPattern = '<!--.*?(?:-->|$)'

function Remove-HiddenProfileContent {
    param([string] $Text)

    $unfencedText = [regex]::Replace($Text, $fencedBlockPattern, '')
    return [regex]::Replace(
        $unfencedText,
        $htmlCommentPattern,
        '',
        [System.Text.RegularExpressions.RegexOptions]::IgnoreCase -bor
            [System.Text.RegularExpressions.RegexOptions]::Singleline
    )
}

$repositoryRoot = Split-Path -Parent $PSScriptRoot
$canonicalRepositoryRoot = [IO.Path]::GetFullPath($repositoryRoot)
$repositoryBoundary = $canonicalRepositoryRoot.TrimEnd([IO.Path]::DirectorySeparatorChar) + [IO.Path]::DirectorySeparatorChar
$profileText = Remove-HiddenProfileContent (Read-Utf8File (Join-Path $repositoryRoot 'README.md'))

$requiredText = @(
    'Andrin Maag',
    'IMS-Praktikum',
    'IMS application development internship',
    'alt="Andrin Maag',
    '## Ausgewählte Projekte',
    '## Wie ich arbeite',
    '### Selected projects',
    '### How I work'
)

$forbiddenPatterns = @(
    '\bTBD\b',
    '(?m)^\s*(?:[-*+]\s+)?TODO(?:\s*[:.]|\s*$)',
    'currently working on \.\.\.',
    'github-readme-stats',
    'visitor badge',
    'commit quest',
    'readme-typing-svg',
    'github-profile-views',
    'github-snake',
    'img\.shields\.io',
    'profile-focus\.gif',
    'tech-stack-(?:dark|light)\.svg',
    'TECH-ICON-CREDIT',
    '(?m)^\s*\|\s*:?-{3,}',
    '<marquee\b',
    '<script\b'
)

$failures = [System.Collections.Generic.List[string]]::new()

foreach ($text in $requiredText) {
    if (-not $profileText.Contains($text)) {
        $failures.Add("Missing required text: $text")
    }
}

foreach ($pattern in $forbiddenPatterns) {
    if ([regex]::IsMatch($profileText, $pattern, [System.Text.RegularExpressions.RegexOptions]::IgnoreCase)) {
        $failures.Add("Forbidden profile content matched: $pattern")
    }
}

$profileHeaderPattern = '<picture>\s*<source media="\(max-width: 600px\)" type="image/webp" srcset="assets/profile-header-mobile\.webp">\s*<source media="\(max-width: 600px\)" srcset="assets/profile-header-mobile\.png">\s*<source media="\(prefers-color-scheme: dark\)" srcset="assets/profile-header-workspace-hq\.png">\s*<source media="\(prefers-color-scheme: light\)" srcset="assets/profile-header-workspace-light\.png">\s*<img\b[^>]*>\s*</picture>'
if (-not [regex]::IsMatch($profileText, $profileHeaderPattern, [System.Text.RegularExpressions.RegexOptions]::IgnoreCase)) {
    $failures.Add('The profile picture sources must be ordered mobile WebP, mobile PNG, dark, then light.')
}

$duplicateIdentityCaptionPattern = '</picture>\s*<p\s+align="center">\s*<strong>Andrin Maag</strong>'
if ([regex]::IsMatch($profileText, $duplicateIdentityCaptionPattern, [System.Text.RegularExpressions.RegexOptions]::IgnoreCase)) {
    $failures.Add('The profile header identity must not be duplicated in an adjacent visible caption.')
}

$languageSectionPattern = '(?si)<details>\s*<summary><strong>English · About me and my projects</strong></summary>(?<content>.*?)</details\s*>'
$languageSections = [regex]::Matches($profileText, $languageSectionPattern)
if ($languageSections.Count -ne 1) {
    $failures.Add('Expected one complete English section, collapsed by default.')
}
else {
    $englishSection = $languageSections[0].Groups['content'].Value
    $germanSection = $profileText.Substring(0, $languageSections[0].Index)
    $projectRepositories = @(
        'TestColdown',
        'Codex-Simple-Accounts',
        'orbit-defender-monogame',
        'LB259',
        'Projekt-Heimatschutz-ANAMB'
    )
    foreach ($repository in $projectRepositories) {
        $canonicalLink = "](https://github.com/Momik-jpg/$repository)"
        if (-not $germanSection.Contains($canonicalLink)) {
            $failures.Add("Missing German project link: $repository")
        }
        if (-not $englishSection.Contains($canonicalLink)) {
            $failures.Add("Missing English project link: $repository")
        }
    }
}

$requiredAssets = @(
    'assets/profile-header-mobile.webp',
    'assets/profile-header-mobile.png',
    'assets/profile-header-workspace-hq.png',
    'assets/profile-header-workspace-light.png',
    'assets/PHOTO-CREDIT.md'
)
foreach ($asset in $requiredAssets) {
    $assetPath = Join-Path $repositoryRoot $asset
    if (-not (Test-Path -LiteralPath $assetPath -PathType Leaf)) {
        $failures.Add("Missing required profile asset: $asset")
    }
    elseif ((Get-Item -LiteralPath $assetPath).Length -eq 0) {
        $failures.Add("Profile asset is empty: $asset")
    }
}

$supersededAssets = @(
    'assets/profile-focus.gif',
    'assets/tech-stack-dark.svg',
    'assets/tech-stack-light.svg',
    'assets/TECH-ICON-CREDIT.md',
    'assets/profile-header-generated.png'
)
foreach ($asset in $supersededAssets) {
    $assetPath = Join-Path $repositoryRoot $asset
    if (Test-Path -LiteralPath $assetPath -PathType Leaf) {
        $failures.Add("Superseded profile asset must be absent: $asset")
    }
}

function Test-ExternalImageDestination {
    param([string] $Destination)

    return $Destination -match '^(?:[a-z][a-z0-9+.-]*:|//|#)'
}

$inlineImagePattern = '(?<!\\)!\[[^\]\r\n]*\]\(\s*(?<destination><[^>\r\n]*>|[^\s()]*)(?:[ \t]+(?:"[^"\r\n]*"|''[^''\r\n]*''|\([^()\r\n]*\)))?\s*\)'
$inlineImages = [regex]::Matches($profileText, $inlineImagePattern)

foreach ($image in $inlineImages) {
    $destination = $image.Groups['destination'].Value.Trim()
    if ($destination.StartsWith('<') -and $destination.EndsWith('>')) {
        $destination = $destination.Substring(1, $destination.Length - 2).Trim()
    }

    if ([string]::IsNullOrWhiteSpace($destination)) {
        $failures.Add('Empty image destination. Use a local inline Markdown path.')
    }
    elseif ([IO.Path]::IsPathRooted($destination) -and -not $destination.StartsWith('//')) {
        $failures.Add("Unsupported absolute local image path: $destination. Use a repository-relative path.")
    }
    elseif (-not (Test-ExternalImageDestination $destination)) {
        try {
            $assetPath = [IO.Path]::GetFullPath((Join-Path $canonicalRepositoryRoot $destination))
        }
        catch {
            $failures.Add("Invalid local image path: $destination")
            continue
        }

        if (-not $assetPath.StartsWith($repositoryBoundary, [System.StringComparison]::OrdinalIgnoreCase)) {
            $failures.Add("Local image path escapes repository: $destination")
        }
        elseif (-not (Test-Path -LiteralPath $assetPath -PathType Leaf)) {
            $failures.Add("Missing local image: $destination")
        }
    }
}

$htmlImagePattern = '<img\b[^>]*\bsrc\s*=\s*(?:"(?<source>[^"]*)"|''(?<source>[^'']*)''|(?<source>[^\s>]+))[^>]*>'
$htmlImages = [regex]::Matches(
    $profileText,
    $htmlImagePattern,
    [System.Text.RegularExpressions.RegexOptions]::IgnoreCase
)

foreach ($image in $htmlImages) {
    $source = $image.Groups['source'].Value.Trim()
    if ([string]::IsNullOrWhiteSpace($source)) {
        $failures.Add('Empty image destination. Use a local inline Markdown path.')
    }
    elseif ([IO.Path]::IsPathRooted($source) -and -not $source.StartsWith('//')) {
        $failures.Add("Unsupported absolute local image path: $source. Use a repository-relative path.")
    }
    elseif (-not (Test-ExternalImageDestination $source)) {
        try {
            $assetPath = [IO.Path]::GetFullPath((Join-Path $canonicalRepositoryRoot $source))
        }
        catch {
            $failures.Add("Invalid local HTML image path: $source")
            continue
        }

        if (-not $assetPath.StartsWith($repositoryBoundary, [System.StringComparison]::OrdinalIgnoreCase)) {
            $failures.Add("Local HTML image path escapes repository: $source")
        }
        elseif (-not (Test-Path -LiteralPath $assetPath -PathType Leaf)) {
            $failures.Add("Missing local HTML image: $source")
        }
    }
}

$htmlSourcePattern = '<source\b[^>]*\bsrcset\s*=\s*(?:"(?<source>[^"]*)"|''(?<source>[^'']*)''|(?<source>[^\s>]+))[^>]*>'
$htmlSources = [regex]::Matches(
    $profileText,
    $htmlSourcePattern,
    [System.Text.RegularExpressions.RegexOptions]::IgnoreCase
)

foreach ($imageSource in $htmlSources) {
    $source = $imageSource.Groups['source'].Value.Trim()
    if ([string]::IsNullOrWhiteSpace($source)) {
        $failures.Add('Empty picture source destination.')
    }
    elseif ([IO.Path]::IsPathRooted($source) -and -not $source.StartsWith('//')) {
        $failures.Add("Unsupported absolute picture source path: $source")
    }
    elseif (-not (Test-ExternalImageDestination $source)) {
        try {
            $assetPath = [IO.Path]::GetFullPath((Join-Path $canonicalRepositoryRoot $source))
        }
        catch {
            $failures.Add("Invalid local picture source path: $source")
            continue
        }

        if (-not $assetPath.StartsWith($repositoryBoundary, [System.StringComparison]::OrdinalIgnoreCase)) {
            $failures.Add("Local picture source path escapes repository: $source")
        }
        elseif (-not (Test-Path -LiteralPath $assetPath -PathType Leaf)) {
            $failures.Add("Missing local picture source: $source")
        }
    }
}

$referenceImagePattern = '(?<!\\)!\[[^\]\r\n]*\]\[[^\]\r\n]*\]|(?<!\\)!\[[^\]\r\n]+\](?!\s*[\(\[])'
if ([regex]::IsMatch($profileText, $referenceImagePattern)) {
    $failures.Add('Unsupported reference-style image. Use inline Markdown instead.')
}

if ($failures.Count -gt 0) {
    $failures | ForEach-Object { [Console]::Error.WriteLine($_) }
    exit 1
}

Write-Output 'Profile README verification passed.'
