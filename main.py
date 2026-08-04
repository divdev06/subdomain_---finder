import socket

domain = input("Enter the target domain: ")

with open("subdomains.txt", "r") as file:
    subdomains = file.readlines()

for subdomain in subdomains:
    subdomain = subdomain.strip()
    full_domain = subdomain + "." + domain

    try:
        ip = socket.gethostbyname(full_domain)
        print(f"[+] {full_domain} --> {ip}")

    except socket.gaierror:
        pass

    print("\nScan completed!")
print("Results saved in results.txt")