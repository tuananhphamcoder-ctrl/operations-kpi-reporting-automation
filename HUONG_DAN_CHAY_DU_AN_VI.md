# Hướng dẫn chạy dự án

## 1. Mở thư mục trong VS Code

Mở đúng thư mục:

```text
operations-kpi-reporting-automation
```

## 2. Tạo môi trường Python

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
.venv\Scripts\Activate.ps1
```

## 3. Cài thư viện

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 4. Chạy kiểm thử

```powershell
python -m pytest
```

## 5. Chạy automation

```powershell
python run_report.py
```

## 6. Kiểm tra output

```text
output/validated_operations_data.xlsx
output/operations_kpi_report.xlsx
```
