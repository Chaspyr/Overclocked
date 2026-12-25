# Puts what is needed to build a map in Studio, where it syncs to ReplicatedStorage.Shared: the builder
# (Code/Tools/build_map.luau), the plan and the collision list. Run it with -Remove after building.
param([string]$Plan = 'boardwalk', [string]$Model = 'boardwalk_blocks', [switch]$Remove)

$root = Split-Path (Split-Path $PSScriptRoot)
$data = "$root\Code\Shared\Shared\MapBuildData.luau"
$builder = "$root\Code\Shared\Shared\MapBuild.luau"
if ($Remove) {
    Remove-Item $data, $builder
    return
}
$planText = [IO.File]::ReadAllText("$root\Docs\maps\$Plan.json")
$boxText = [IO.File]::ReadAllText("$root\Blender\models\$Model\${Model}_collision.json")
# Finished areas: where every loose piece goes, and the size and middle of each piece. Only those in the builder's
# FINISHED list, because the Blender session may still be working on others.
$areas = ''
$builderText = [IO.File]::ReadAllText("$root\Code\Tools\build_map.luau")
foreach ($folder in Get-ChildItem "$root\Blender\models" -Directory -Filter '*_area') {
    $name = $folder.Name
    if ($builderText -notmatch "(?m)^\t$name = \{") { continue }
    $layout = [IO.File]::ReadAllText("$($folder.FullName)\$name.json")
    $pieces = [IO.File]::ReadAllText("$($folder.FullName)\${name}_pieces.json")
    $areas += "`t`t$name = {`n`t`t`tLayout = [==[$layout]==],`n`t`t`tPieces = [==[$pieces]==],`n`t`t},`n"
}
$text = "-- TEMPORARY, made by Code/Tools/map_data.ps1. Removed after building the map.`n" +
    "return {`n`tModel = `"$Model`",`n`tPlan = [==[$planText]==],`n`tCollision = [==[$boxText]==],`n`tAreas = {`n$areas`t},`n}`n"
[IO.File]::WriteAllText($data, $text.Replace("`r`n", "`n"), (New-Object Text.UTF8Encoding($false)))
Copy-Item "$root\Code\Tools\build_map.luau" $builder