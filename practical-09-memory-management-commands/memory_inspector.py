import ctypes
import os
import platform
import shutil


def read_memory_info():
    if os.path.exists("/proc/meminfo"):
        info = {}
        with open("/proc/meminfo", "r", encoding="utf-8") as fh:
            for line in fh:
                parts = line.split(":")
                if len(parts) == 2:
                    key = parts[0].strip()
                    val_kb = int(parts[1].strip().split()[0])
                    info[key] = val_kb
        total_mb = info.get("MemTotal", 0) / 1024.0
        avail_mb = info.get("MemAvailable", info.get("MemFree", 0)) / 1024.0
        used_mb = total_mb - avail_mb
        return {
            "source": "/proc/meminfo",
            "total_mb": round(total_mb, 1),
            "used_mb": round(used_mb, 1),
            "available_mb": round(avail_mb, 1),
            "used_percent": round((used_mb / max(1.0, total_mb)) * 100.0, 1),
        }

    if platform.system().lower().startswith("win"):
        class MEMORYSTATUSEX(ctypes.Structure):
            _fields_ = [
                ("dwLength", ctypes.c_ulong),
                ("dwMemoryLoad", ctypes.c_ulong),
                ("ullTotalPhys", ctypes.c_ulonglong),
                ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong),
                ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong),
                ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
            ]

        stat = MEMORYSTATUSEX()
        stat.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat))
        total_mb = stat.ullTotalPhys / (1024 * 1024)
        avail_mb = stat.ullAvailPhys / (1024 * 1024)
        used_mb = total_mb - avail_mb
        return {
            "source": "GlobalMemoryStatusEx",
            "total_mb": round(total_mb, 1),
            "used_mb": round(used_mb, 1),
            "available_mb": round(avail_mb, 1),
            "used_percent": float(stat.dwMemoryLoad),
        }

    return {"source": "unavailable"}


def read_disk_info(path="."):
    usage = shutil.disk_usage(path)
    gb = 1024 ** 3
    return {
        "mount": os.path.abspath(path),
        "total_gb": round(usage.total / gb, 2),
        "used_gb": round(usage.used / gb, 2),
        "free_gb": round(usage.free / gb, 2),
        "used_percent": round((usage.used / max(1, usage.total)) * 100.0, 1),
    }


def main():
    print("=== PHYSICAL MEMORY INSPECTION (free / /proc/meminfo) ===")
    mem = read_memory_info()
    for k, v in mem.items():
        print(f"  {k:<15}: {v}")

    print("\n=== FILESYSTEM USAGE INSPECTION (df -h) ===")
    disk = read_disk_info(".")
    for k, v in disk.items():
        print(f"  {k:<15}: {v}")


if __name__ == "__main__":
    main()
