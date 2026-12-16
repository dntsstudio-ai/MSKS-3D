!include "MUI2.nsh"

Name "KeyActivator Setup"
OutFile "KeyActivator_Setup.exe"
RequestExecutionLevel admin

Page custom MyPage
Page InstFiles

Function MyPage
  nsDialogs::Create 1006
  nsDialogs::Show
FunctionEnd

Section "Install"
  SetOutPath "$INSTDIR"
  File "dist\KeyActivator.exe"
  CreateDirectory "$SMPROGRAMS\KeyActivator"
  CreateShortCut "$SMPROGRAMS\KeyActivator\KeyActivator.lnk" "$INSTDIR\KeyActivator.exe"
SectionEnd