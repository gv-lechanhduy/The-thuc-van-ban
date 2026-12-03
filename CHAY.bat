@echo off
rem Ban quyen (c) Thevancorp-1801808400. Bao luu moi quyen.
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Chuan hoa van ban ND 30

rem ---- 1. Tim Python 3.10 tro len (uu tien lenh py, roi python) ----
set "PY="
py -3 -c "import sys; sys.exit(0 if sys.version_info[:2] >= (3,10) else 1)" >nul 2>nul
if not errorlevel 1 set "PY=py -3"
if defined PY goto :co_python
python -c "import sys; sys.exit(0 if sys.version_info[:2] >= (3,10) else 1)" >nul 2>nul
if not errorlevel 1 set "PY=python"
:co_python
if not defined PY goto :khong_python

rem ---- 2. Moi truong ao .venv: neu hong hoac copy tu may khac thi tao lai ----
set "VPY=.venv\Scripts\python.exe"
set "VENV_OK=0"
if exist "%VPY%" (
  "%VPY%" -c "import sys" >nul 2>nul
  if not errorlevel 1 set "VENV_OK=1"
)
if "%VENV_OK%"=="0" (
  if exist ".venv" (
    echo Thu muc .venv khong dung duoc, co the copy tu may khac. Dang xoa va tao lai...
    rmdir /s /q ".venv"
  )
  echo Dang tao moi truong ao .venv ...
  %PY% -m venv .venv
  if errorlevel 1 goto :loi_venv
)

rem ---- 3. Cai thu vien neu chua cai hoac requirements.txt thay doi ----
fc /b requirements.txt ".venv\requirements.da_cai" >nul 2>nul
if not errorlevel 1 goto :da_cai
echo Dang cai thu vien, can mang, mat 1-3 phut...
"%VPY%" -m pip install --upgrade pip >nul 2>nul
"%VPY%" -m pip install -r requirements.txt
if errorlevel 1 goto :loi_pip
copy /y requirements.txt ".venv\requirements.da_cai" >nul
:da_cai

rem ---- 4. Chay ung dung: tu tim cong trong, mo trinh duyet ----
echo Dang khoi dong. Neu trinh duyet khong tu mo, xem dia chi trong cua so nho.
"%VPY%" chay_app.py
if errorlevel 1 (
  echo.
  echo Ung dung bi loi, xem thong bao phia tren.
  pause
)
exit /b 0

:khong_python
echo Chua co Python 3.10 tro len.
echo Cai tai https://www.python.org/downloads/ va nho tick "Add python.exe to PATH".
pause
exit /b 1

:loi_venv
echo Khong tao duoc moi truong ao .venv. Kiem tra Python da cai day du chua.
pause
exit /b 1

:loi_pip
echo.
echo Cai thu vien that bai. Kiem tra ket noi mang roi chay lai.
pause
exit /b 1
