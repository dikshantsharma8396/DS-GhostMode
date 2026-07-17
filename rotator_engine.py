import time
import threading
import platform
import os
import subprocess

# OS check karne ke liye (Windows ya Linux)
CURRENT_OS = platform.system()

if CURRENT_OS == "Windows":
    import winreg

def set_system_proxy(proxy_server):
    """Logic 1: Automatically OS detect karke proxy inject karna"""
    try:
        if CURRENT_OS == "Windows":
            reg_path = r'Software\Microsoft\Windows\CurrentVersion\Internet Settings'
            internet_settings = winreg.OpenKey(winreg.HKEY_CURRENT_USER, reg_path, 0, winreg.KEY_ALL_ACCESS)
            winreg.SetValueEx(internet_settings, 'ProxyEnable', 0, winreg.REG_DWORD, 1)
            winreg.SetValueEx(internet_settings, 'ProxyServer', 0, winreg.REG_SZ, proxy_server)
            winreg.CloseKey(internet_settings)
            
        elif CURRENT_OS == "Linux":
            ip, port = proxy_server.split(':')
            # GNOME/Kali ke default network settings ko terminal se modify karna
            subprocess.run(["gsettings", "set", "org.gnome.system.proxy", "mode", "manual"], check=False)
            subprocess.run(["gsettings", "set", "org.gnome.system.proxy.http", "host", ip], check=False)
            subprocess.run(["gsettings", "set", "org.gnome.system.proxy.http", "port", port], check=False)
            subprocess.run(["gsettings", "set", "org.gnome.system.proxy.https", "host", ip], check=False)
            subprocess.run(["gsettings", "set", "org.gnome.system.proxy.https", "port", port], check=False)
            
        return True
    except Exception as e:
        print(f"[-] Failed to set OS proxy: {e}")
        return False

def disable_system_proxy():
    """Logic 2: OS ke hisaab se Kill Switch (Restore Default ISP)"""
    try:
        if CURRENT_OS == "Windows":
            reg_path = r'Software\Microsoft\Windows\CurrentVersion\Internet Settings'
            internet_settings = winreg.OpenKey(winreg.HKEY_CURRENT_USER, reg_path, 0, winreg.KEY_ALL_ACCESS)
            winreg.SetValueEx(internet_settings, 'ProxyEnable', 0, winreg.REG_DWORD, 0)
            winreg.CloseKey(internet_settings)
            
        elif CURRENT_OS == "Linux":
            # Linux proxy mode ko wapas 'none' set karna
            subprocess.run(["gsettings", "set", "org.gnome.system.proxy", "mode", "none"], check=False)
            
        return True
    except Exception as e:
        print(f"[-] Failed to disable OS proxy: {e}")
        return False

def rotation_worker(proxies, interval, stop_event, status_callback=None):
    """Logic 3: Background Worker Thread"""
    proxy_count = len(proxies)
    if proxy_count == 0:
        return

    index = 0
    
    while not stop_event.is_set():
        current_proxy = proxies[index % proxy_count]
        
        # Inject OS specific IP
        set_system_proxy(current_proxy)
        
        if status_callback:
            status_callback(current_proxy)
            
        stop_event.wait(interval)
        index += 1

    disable_system_proxy()


# Testing Block: Yeh file run karne par ek chota test fire karega
if __name__ == "__main__":
    print("--- Module 2 Diagnostic Test ---")
    
    # Dummy proxies testing ke liye
    test_proxies = ["145.220.226.7:8080", "46.62.189.77:8888"]
    
    # Ek stop signal create karna jise hum true karke loop rok sakte hain
    stop_signal = threading.Event()
    
    # Engine ko ek alag thread (background process) mein start karna
    rotator_thread = threading.Thread(target=rotation_worker, args=(test_proxies, 5, stop_signal))
    rotator_thread.start()
    
    try:
        # Main thread yahan 12 second wait karega (jisme 2 baar IP badlegi)
        time.sleep(12)
    except KeyboardInterrupt:
        pass
    finally:
        # 12 second baad stop signal bhej kar proxy disable kar dega
        stop_signal.set()
        rotator_thread.join()
        print("\n[+] Module 2 Test Completed Successfully.")

        