"""
Utility functions for IP Address Finder
"""
import socket
import re
import requests


def validate_domain(domain):
    """
    Validate domain name format
    
    Args:
        domain (str): Domain name to validate
    
    Returns:
        bool: True if valid, False otherwise
    """
    if not domain or ' ' in domain:
        return False
    
    if '.' not in domain:
        return False
    
    # Basic domain pattern check
    pattern = r'^([a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$'
    return bool(re.match(pattern, domain))


def validate_ip(ip):
    """
    Validate IP address format
    
    Args:
        ip (str): IP address to validate
    
    Returns:
        bool: True if valid, False otherwise
    """
    if not ip or ' ' in ip:
        return False
    
    parts = ip.split('.')
    
    if len(parts) != 4:
        return False
    
    try:
        for part in parts:
            num = int(part)
            if num < 0 or num > 255:
                return False
        return True
    except ValueError:
        return False


def domain_to_ip(domain):
    """
    Convert domain name to IP address
    
    Args:
        domain (str): Domain name
    
    Returns:
        str: IP address or error message
    """
    try:
        ip_address = socket.gethostbyname(domain)
        return ip_address
    except socket.gaierror:
        return None
    except Exception as e:
        return None


def ip_to_domain(ip):
    """
    Perform reverse DNS lookup (IP to domain)
    
    Args:
        ip (str): IP address
    
    Returns:
        str: Domain name or error message
    """
    try:
        domain_name = socket.gethostbyaddr(ip)[0]
        return domain_name
    except socket.herror:
        return None
    except Exception as e:
        return None


def get_ip_details(ip):
    """
    Fetch IP details using ipapi.co API
    
    Args:
        ip (str): IP address
    
    Returns:
        dict: IP details including country, city, ISP or None
    """
    try:
        response = requests.get(f'https://ipapi.co/{ip}/json/', timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            
            # Check if it's an error response
            if 'error' in data:
                return None
            
            return {
                'ip': data.get('ip', 'N/A'),
                'city': data.get('city', 'N/A'),
                'region': data.get('region', 'N/A'),
                'country': data.get('country_name', 'N/A'),
                'country_code': data.get('country_code', 'N/A'),
                'isp': data.get('org', 'N/A'),
                'timezone': data.get('timezone', 'N/A')
            }
        else:
            return None
    except requests.RequestException:
        return None
    except Exception as e:
        return None
