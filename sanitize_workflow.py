
import json
from pathlib import Path

# Lokasi workflow asli
INPUT_FILE = Path("workflow/Skrining CV V2 (1).json")

# Lokasi workflow hasil sanitasi
OUTPUT_FILE = Path("workflow/CV-Screening-Automation.json")


def sanitize(data):
    """Membersihkan informasi privat tanpa merusak struktur workflow."""

    if isinstance(data, dict):
        clean_data = {}

        for key, value in data.items():

            # Hapus seluruh referensi credential
            if key == "credentials":
                continue

            # Hapus identifier instalasi n8n
            if key == "instanceId":
                continue

            # Samarkan Google Spreadsheet ID
            elif key == "documentId" and isinstance(value, dict):
                clean_value = value.copy()
                clean_value["value"] = "YOUR_GOOGLE_SHEET_ID"
                clean_value["cachedResultName"] = "YOUR_SPREADSHEET_NAME"
                clean_value["cachedResultUrl"] = ""
                clean_data[key] = sanitize(clean_value)

            # Samarkan Google Sheets Tab ID
            elif key == "sheetName" and isinstance(value, dict):
                clean_value = value.copy()
                clean_value["value"] = "YOUR_SHEET_GID"
                clean_value["cachedResultName"] = "YOUR_SHEET_NAME"
                clean_value["cachedResultUrl"] = ""
                clean_data[key] = sanitize(clean_value)

            # Kosongkan URL cache
            elif key == "cachedResultUrl":
                clean_data[key] = ""

            # Samarkan nama cache
            elif key == "cachedResultName":
                clean_data[key] = "PLACEHOLDER"

            else:
                clean_data[key] = sanitize(value)

        return clean_data

    elif isinstance(data, list):
        return [sanitize(item) for item in data]

    return data


def contains_credentials(data):
    """Memastikan tidak ada konfigurasi credential tersisa."""

    if isinstance(data, dict):
        if "credentials" in data:
            return True

        return any(contains_credentials(v) for v in data.values())

    if isinstance(data, list):
        return any(contains_credentials(item) for item in data)

    return False


# 1. Pastikan workflow asli tersedia
if not INPUT_FILE.exists():
    raise FileNotFoundError(f"File tidak ditemukan: {INPUT_FILE}")

# 2. Baca workflow asli
with INPUT_FILE.open("r", encoding="utf-8") as file:
    workflow = json.load(file)

original_nodes = workflow.get("nodes", [])
original_connections = workflow.get("connections", {})

print("Workflow berhasil dibaca!")
print("Nama workflow:", workflow.get("name"))
print("Jumlah node asli:", len(original_nodes))

# 3. Jalankan sanitasi
sanitized_workflow = sanitize(workflow)

# 4. Hapus metadata khusus workflow utama
sanitized_workflow.pop("id", None)
sanitized_workflow.pop("versionId", None)

# 5. Kosongkan data eksekusi
sanitized_workflow["pinData"] = {}
sanitized_workflow["staticData"] = None

# 6. Validasi jumlah node
sanitized_nodes = sanitized_workflow.get("nodes", [])

if len(original_nodes) != len(sanitized_nodes):
    raise ValueError("Jumlah node berubah setelah sanitasi!")

# 7. Validasi koneksi
if original_connections != sanitized_workflow.get("connections", {}):
    raise ValueError("Koneksi workflow berubah setelah sanitasi!")

# 8. Pastikan credential sudah dihapus
if contains_credentials(sanitized_workflow):
    raise ValueError("Masih ditemukan konfigurasi credential!")

# 9. Validasi JSON di memori
json.dumps(sanitized_workflow, ensure_ascii=False)

# 10. Simpan hasil sanitasi
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT_FILE.open("w", encoding="utf-8") as file:
    json.dump(
        sanitized_workflow,
        file,
        indent=2,
        ensure_ascii=False
    )

# 11. Baca ulang untuk memastikan file valid
with OUTPUT_FILE.open("r", encoding="utf-8") as file:
    verified_workflow = json.load(file)

print("\n=== HASIL SANITASI ===")
print("Jumlah node:", len(verified_workflow["nodes"]))
print("Jumlah koneksi:", len(verified_workflow["connections"]))
print("Credential tersisa:", contains_credentials(verified_workflow))
print("Pin data tersedia:", bool(verified_workflow.get("pinData")))
print("Static data tersedia:", bool(verified_workflow.get("staticData")))
print("Instance ID tersedia:", "instanceId" in json.dumps(verified_workflow))
print("Workflow ID tersedia:", "id" in verified_workflow)
print("Version ID tersedia:", "versionId" in verified_workflow)
print("JSON valid: True")
print("File berhasil dibuat:", OUTPUT_FILE)
