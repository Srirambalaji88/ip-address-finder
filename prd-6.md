# 📄 Product Requirements Document (PRD)

## 🧾 Project Title  
IP Address Finder (Python CLI Tool)

---

## 🎯 Problem Statement  
Users need a simple and fast way to find the IP address of a domain and basic network details without using complex tools.

---

## 🎯 Goal  
Build a Python-based CLI application that:
- Converts domain names to IP addresses  
- Performs reverse lookup (IP → domain)  
- Displays basic IP information  

---

## 👥 Target Users  
- Networking beginners  
- Cybersecurity students  
- Developers  

---

## 🧩 Core Features  

### 1. Domain to IP Lookup  
Input: Domain name  
Output: IP address  

Example:  
google.com → 142.250.xxx.xxx  

---

### 2. IP to Domain Lookup (Reverse DNS)  
Input: IP address  
Output: Domain name  

Example:  
8.8.8.8 → dns.google  

---

### 3. IP Details Lookup  
Input: IP address  
Output: Country, City, ISP  

---

### 4. CLI Menu System  

1. Domain → IP  
2. IP → Domain  
3. IP Details  
4. Exit  

---

## ⚙️ Functional Requirements  
- Accept user input via terminal  
- Validate domain and IP format  
- Perform DNS lookup using socket  
- Fetch IP details using API  
- Handle errors properly  
- Loop until user exits  

---

## 🚫 Non-Functional Requirements  
- Fast execution  
- Simple CLI interface  
- Cross-platform compatibility  

---

## 🧪 Input Validation  

Domain:
- Must contain "."  
- No spaces  

IP:
- Format x.x.x.x  
- Range 0–255  

---

## 🔄 Workflow  

Start → Menu → Input → Validate → Process → Output → Repeat  

---

## ❌ Error Handling  
- Invalid input → show error  
- No internet → show message  
- API failure → show message  

---

## 🖥️ Tech Stack  
- Python  
- socket  
- requests  

---

## 📁 Project Structure  

ip_finder/
│── main.py  
│── utils.py  
│── prd.md  

---

## 📊 Sample Output  

Option 1:
Enter Domain: google.com  
IP Address: 142.250.xxx.xxx  

Option 2:
Enter IP: 8.8.8.8  
Domain: dns.google  

---

## 🚀 Future Scope  
- GUI version  
- Bulk lookup  
- Whois lookup  

---

## ✅ Success Criteria  
- Works correctly  
- Handles errors  
- Easy to use  

---
