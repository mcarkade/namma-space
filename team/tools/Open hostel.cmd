@echo off
setlocal
if not exist "%~dp0hostel\scenes\hostel29-diag-grid2\manifest.json" (
  echo Copy the complete Round 3 Final folder, including hostel, and try again.
  pause
  exit /b 1
)
set "runner=python"
python -c "import http.server" >nul 2>&1 || set "runner=py -3"
%runner% -u -c "import os,sys,webbrowser; from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler; os.chdir(sys.argv[1]); httpd=ThreadingHTTPServer(('127.0.0.1',0),SimpleHTTPRequestHandler); url='http://127.0.0.1:'+str(httpd.server_port)+'/?scene=hostel29-diag-grid2&entry=vk165'; print('Hostel rehearsal',url,'- close this window to stop.'); sys.argv[2]=='--no-browser' or webbrowser.open(url); httpd.serve_forever()" "%~dp0hostel" "%~1"
if errorlevel 1 (
  echo Check that Python 3 is available and the hostel folder is readable.
  pause
  exit /b 1
)
