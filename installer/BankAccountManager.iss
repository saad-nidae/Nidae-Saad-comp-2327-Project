; Inno Setup script for BankAccount Manager.
; Build the executable first (pyinstaller), then compile this script.

#define MyAppName "BankAccount Manager"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "Yarrow-Mullein Bank - Saad Nidae"
#define MyAppURL "https://www.yarrow-mullein.ca"
#define MyAppExeName "BankAccountManager.exe"

[Setup]
AppId={{55BCBB11-2961-40CB-8BD5-27A4F379982C}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
AppUpdatesURL={#MyAppURL}
DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
PrivilegesRequired=admin
LicenseFile=license.txt
InfoBeforeFile=before_install.txt
InfoAfterFile=after_install.txt
OutputDir=.
OutputBaseFilename=BankAccountManager_Setup_{#MyAppVersion}
Compression=lzma
SolidCompression=yes
WizardStyle=modern

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Files]
Source: "..\dist\{#MyAppExeName}"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(MyAppName, '&', '&&')}}"; Flags: nowait postinstall skipifsilent
