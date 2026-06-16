"""
IP Address Finder - CLI Application
A simple tool to find IP addresses and perform DNS lookups
"""
import sys
from utils import (
    validate_domain,
    validate_ip,
    domain_to_ip,
    ip_to_domain,
    get_ip_details
)


def print_banner():
    """Display application banner"""
    banner = """
╔═══════════════════════════════════════╗
║     IP ADDRESS FINDER CLI TOOL        ║
║     Simple Network Lookup Tool        ║
╚═══════════════════════════════════════╝
    """
    print(banner)


def print_menu():
    """Display main menu"""
    menu = """
┌─────────────────────────────┐
│         MAIN MENU           │
├─────────────────────────────┤
│  1. Domain → IP             │
│  2. IP → Domain             │
│  3. IP Details              │
│  4. Exit                    │
└─────────────────────────────┘
    """
    print(menu)


def handle_domain_to_ip():
    """Handle domain to IP conversion"""
    print("\n" + "="*40)
    print("DOMAIN TO IP LOOKUP")
    print("="*40)
    
    domain = input("\nEnter Domain Name: ").strip()
    
    if not validate_domain(domain):
        print("❌ Error: Invalid domain format!")
        print("   Domain must contain '.' and no spaces")
        return
    
    print(f"\n🔍 Looking up {domain}...")
    
    ip = domain_to_ip(domain)
    
    if ip:
        print(f"✅ Success!")
        print(f"   Domain: {domain}")
        print(f"   IP Address: {ip}")
    else:
        print(f"❌ Error: Could not resolve domain '{domain}'")
        print("   Please check the domain name and your internet connection")


def handle_ip_to_domain():
    """Handle IP to domain reverse lookup"""
    print("\n" + "="*40)
    print("IP TO DOMAIN LOOKUP (Reverse DNS)")
    print("="*40)
    
    ip = input("\nEnter IP Address: ").strip()
    
    if not validate_ip(ip):
        print("❌ Error: Invalid IP address format!")
        print("   IP must be in format x.x.x.x (0-255 range)")
        return
    
    print(f"\n🔍 Looking up {ip}...")
    
    domain = ip_to_domain(ip)
    
    if domain:
        print(f"✅ Success!")
        print(f"   IP Address: {ip}")
        print(f"   Domain: {domain}")
    else:
        print(f"❌ Error: Could not find domain for IP '{ip}'")
        print("   This IP may not have a reverse DNS record")


def handle_ip_details():
    """Handle IP details lookup"""
    print("\n" + "="*40)
    print("IP DETAILS LOOKUP")
    print("="*40)
    
    ip = input("\nEnter IP Address: ").strip()
    
    if not validate_ip(ip):
        print("❌ Error: Invalid IP address format!")
        print("   IP must be in format x.x.x.x (0-255 range)")
        return
    
    print(f"\n🔍 Fetching details for {ip}...")
    
    details = get_ip_details(ip)
    
    if details:
        print(f"✅ Success!")
        print(f"\n📍 IP Information:")
        print(f"   IP Address:    {details['ip']}")
        print(f"   City:          {details['city']}")
        print(f"   Region:        {details['region']}")
        print(f"   Country:       {details['country']} ({details['country_code']})")
        print(f"   ISP/Org:       {details['isp']}")
        print(f"   Timezone:      {details['timezone']}")
    else:
        print(f"❌ Error: Could not fetch details for IP '{ip}'")
        print("   API may be unavailable or IP is invalid")


def main():
    """Main application loop"""
    print_banner()
    
    while True:
        print_menu()
        
        choice = input("Select an option (1-4): ").strip()
        
        if choice == '1':
            handle_domain_to_ip()
        elif choice == '2':
            handle_ip_to_domain()
        elif choice == '3':
            handle_ip_details()
        elif choice == '4':
            print("\n👋 Thank you for using IP Address Finder!")
            print("   Goodbye!\n")
            sys.exit(0)
        else:
            print("\n❌ Invalid option! Please select 1-4")
        
        input("\nPress Enter to continue...")
        print("\n" * 2)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Program interrupted by user")
        print("   Goodbye!\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
