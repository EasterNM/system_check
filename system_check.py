import psutil
import os
import platform

def format_bytes(size_bytes):
    """
    ฟังก์ชันสำหรับแปลง bytes เป็น KB, MB, GB ให้อ่านง่าย
    """
    if size_bytes >= 1024**3: # GB
        return f"{size_bytes / 1024**3:.2f} GB"
    elif size_bytes >= 1024**2: # MB
        return f"{size_bytes / 1024**2:.2f} MB"
    elif size_bytes >= 1024: # KB
        return f"{size_bytes / 1024:.2f} KB"
    else:
        return f"{size_bytes} bytes"

# --- 1. แสดงข้อมูลระบบทั่วไป ---
print(f"--- 💻 System Health Check ---")
print(f"System: {platform.system()} ({platform.release()})")
print(f"Machine: {platform.machine()}")
print("-" * 30)

# --- 2. ตรวจสอบ CPU ---
print("⚙️ CPU:")
# (interval=1) คือการรอ 1 วินาทีเพื่อวัดค่าเฉลี่ย
# (ถ้าใส่ 0 หรือ None มันอาจคืนค่า 0.0 ในครั้งแรกที่รัน)
cpu_percent = psutil.cpu_percent(interval=1) 
cpu_count_logical = psutil.cpu_count()
cpu_count_physical = psutil.cpu_count(logical=False)

print(f"  Usage: {cpu_percent}%")
print(f"  Logical Cores: {cpu_count_logical}")
print(f"  Physical Cores: {cpu_count_physical}")
print("-" * 30)

# --- 3. ตรวจสอบ RAM (Memory) ---
print("🧠 RAM (Memory):")
mem = psutil.virtual_memory()
mem_total = format_bytes(mem.total)
mem_used = format_bytes(mem.used)
mem_percent = mem.percent

print(f"  Usage: {mem_percent}%")
print(f"  Used:  {mem_used}")
print(f"  Total: {mem_total}")
print("-" * 30)

# --- 4. ตรวจสอบพื้นที่ Disk ---
print("💾 Disk Partitions:")
partitions = psutil.disk_partitions()
for partition in partitions:
    print(f"  --- Partition: {partition.device} ({partition.mountpoint}) ---")
    try:
        # ดึงข้อมูลการใช้พื้นที่
        usage = psutil.disk_usage(partition.mountpoint)
        
        disk_total = format_bytes(usage.total)
        disk_used = format_bytes(usage.used)
        disk_free = format_bytes(usage.free)
        disk_percent = usage.percent

        print(f"    Usage: {disk_percent}%")
        print(f"    Used:  {disk_used}")
        print(f"    Free:  {disk_free}")
        print(f"    Total: {disk_total}")

    except PermissionError:
        # (กัน Error กรณีไดรฟ์ CD-ROM ว่าง หรือ ไดรฟ์ที่ไม่มีสิทธิ์)
        print("    !! ERROR: ไม่สามารถอ่านข้อมูล (Permission Denied/Not Ready)")
    except Exception as e:
        print(f"    !! ERROR: {e}")

print("-" * 30)
print("✅ Check Complete!")