Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")
' Get the scripts folder, then go up one level to project root
scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)
projectDir = fso.GetParentFolderName(scriptDir)
WshShell.CurrentDirectory = projectDir
WshShell.Run "venv\Scripts\pythonw.exe src\main.py", 0, False
Set WshShell = Nothing
Set fso = Nothing
