import requests
import concurrent.futures

def fetch_proxies():
    """Logic 1: Internet se raw IPs ki list lana"""
    print("[*] Fetching raw proxies from global database...")
    # Proxyscrape ki free API jo raw IP:Port return karti hai
    url = "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=5000&country=all&ssl=all&anonymity=all"
    
    try:
        response = requests.get(url)
        # Text ko line-by-line split karna aur empty spaces hatana
        proxies = [p.strip() for p in response.text.split('\n') if p.strip()]
        print(f"[+] Successfully fetched {len(proxies)} raw proxies.")
        return proxies
    except Exception as e:
        print(f"[-] Error fetching proxies: {e}")
        return []

def test_single_proxy(proxy):
    """Logic 2: Check karna ki IP properly kaam kar rahi hai ya dead hai"""
    proxies_dict = {
        "http": f"http://{proxy}",
        "https": f"http://{proxy}"
    }
    try:
        # httpbin.org ek secure endpoint hai network test karne ke liye
        res = requests.get("http://ip-api.com/json/", proxies=proxies_dict, timeout=5)
        if res.status_code == 200 and res.json().get("status") == "success":
            return proxy
    except:
        return None

def get_working_proxies(raw_proxies, max_workers=100):
    """Logic 3: Multi-threading se saari IPs ko super-fast speed mein test karna"""
    print(f"[*] Aggressive Scan: Verifying ALL {len(raw_proxies)} proxies. This may take 30-40 seconds...")
    working = []
    
    # ThreadPoolExecutor multiple threads (raste) banata hai parallel processing ke liye
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Abhi sirf pehli 200 IPs test kar rahe hain 
        results = executor.map(test_single_proxy, raw_proxies)
        
        for res in results:
            if res:
                working.append(res)
                print(f" [+] Active node secured: {res}")
                
    print(f"\n[+] Scan Complete! Found {len(working)} solid working proxies ready for tunneling!")
    return working

# Testing Block: Yeh sirf tab chalega jab hum is file ko directly run karenge
if __name__ == "__main__":
    print("--- Module 1 Diagnostic Test ---")
    raw_list = fetch_proxies()
    
    if raw_list:
        live_ips = get_working_proxies(raw_list)
        print("\n[🚀] Verified IPs List:")
        for ip in live_ips:
            print(f" -> {ip}")