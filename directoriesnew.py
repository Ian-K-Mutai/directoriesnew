import requests  # Used to make HTTP requests

# ===[ User Input Section ]===
target_url = input('[*] Enter Target URL (e.g., example.com): ')  # Target domain or IP address
file_name = input('[*] Enter Name Of The File Containing Directories: ')  # Wordlist containing potential directories

# ===[ Request Function ]===
def request(url):
    try:
        # Attempt to make a GET request to the full URL
        return requests.get(url)
    except requests.exceptions.ConnectionError:
        # If the host is unreachable, ignore and continue
        pass

# ===[ Open the File and Loop Through Each Line ]===
with open(file_name, 'r') as file:
    for line in file:
        directory = line.strip()  # Remove whitespace/newlines
        full_url = f"http://{target_url.rstrip('/')}/{directory}"  # Build full URL (ensure no double slash)
        
        response = request(full_url)  # Make HTTP request
        if response and response.status_code != 404:
            # If a valid response is returned and it's not a 404 (Not Found), print it
            print('[*] Discovered Directory At This Path: ' + full_url)
