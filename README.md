# IP Address Finder CLI Tool

A simple Python-based command-line tool for network lookups and IP address information.

## Features

✅ **Domain to IP Lookup** - Convert domain names to IP addresses  
✅ **IP to Domain Lookup** - Reverse DNS lookup (IP → domain)  
✅ **IP Details** - Get location, ISP, and other information about an IP  
✅ **Input Validation** - Validates domains and IP addresses  
✅ **Error Handling** - Graceful error messages for common issues  
✅ **Simple CLI Menu** - Easy-to-use interactive interface  

## Requirements

- Python 3.6 or higher
- Internet connection (for IP details lookup)

## Installation

1. Clone or download this repository
2. Install required dependencies:

```bash
pip install requests
```

## Usage

Run the application:

```bash
python main.py
```

### Example Outputs

**Domain to IP:**
```
Enter Domain Name: google.com
✅ Success!
   Domain: google.com
   IP Address: 142.250.xxx.xxx
```

**IP to Domain:**
```
Enter IP Address: 8.8.8.8
✅ Success!
   IP Address: 8.8.8.8
   Domain: dns.google
```

**IP Details:**
```
Enter IP Address: 8.8.8.8
✅ Success!

📍 IP Information:
   IP Address:    8.8.8.8
   City:          Mountain View
   Region:        California
   Country:       United States (US)
   ISP/Org:       Google LLC
   Timezone:      America/Los_Angeles
```

## Project Structure

```
ip_finder/
├── main.py       # Main application with CLI menu
├── utils.py      # Utility functions (validation, lookups)
├── prd.md        # Product Requirements Document
└── README.md     # This file
```

## How It Works

1. **Domain to IP**: Uses Python's `socket.gethostbyname()` for DNS resolution
2. **IP to Domain**: Uses `socket.gethostbyaddr()` for reverse DNS lookup
3. **IP Details**: Fetches data from ipapi.co API (free tier, no API key required)

## Error Handling

The tool handles:
- Invalid domain format
- Invalid IP address format
- Network connectivity issues
- API failures
- DNS resolution failures

## Target Users

- Networking beginners
- Cybersecurity students
- Developers
- Anyone needing quick network lookups

## Future Enhancements

- GUI version
- Bulk lookup from file
- Whois lookup
- Save results to file
- Custom DNS server option

## License

Free to use for educational and personal purposes.

## Contributing

Feel free to fork, improve, and submit pull requests!

---

Made with ❤️ for network enthusiasts
