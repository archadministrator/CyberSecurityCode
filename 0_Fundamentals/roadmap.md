#  Lộ Trình Trở Thành Chuyên Gia An Ninh Mạng Hàng Đầu
### (Project-Driven — Dự án làm cốt lõi, kiến thức là lớp trang bị xoay quanh)

## GIAI ĐOẠN 0 — Nền tảng Toán học & Tư duy máy tính

### 0.1 Toán rời rạc, xác suất & mật mã cơ sở
1. **Công cụ giải hệ phương trình modular (nền RSA)**
   (Kiến thức) Modular arithmetic, số nguyên tố, Euclid mở rộng
   (Nguồn) MIT OCW *6.042J Mathematics for CS*; Khan Academy Số học
   (Lab/Thực hành) Tự code Python, kiểm chứng bằng CryptoHack (phần Maths)
2. **Mô phỏng xác suất brute-force mật khẩu**
   (Kiến thức) Xác suất tổ hợp, entropy
   (Nguồn) Khan Academy Xác suất thống kê
   (Lab/Thực hành) Chạy thử trên wordlist thật (rockyou.txt - free)
3. **Trực quan hoá đồ thị mạng máy tính**
   (Kiến thức) Lý thuyết đồ thị (đỉnh, cạnh, đường đi ngắn nhất)
   (Nguồn) MIT OCW 6.042J (chương Graph Theory)
   (Lab/Thực hành) networkx (Python, free)
4. **Máy tính RSA thủ công từ số nguyên tố nhỏ**
   (Kiến thức) Hàm Euler, số mũ modular, nghịch đảo modular
   (Nguồn) MIT OCW 6.042J + CryptoHack "RSA Starter"
   (Lab/Thực hành) CryptoHack (free)
5. **Công cụ sinh & kiểm tra số nguyên tố lớn (Miller-Rabin)**
   (Kiến thức) Thuật toán kiểm tra số nguyên tố xác suất
   (Nguồn) Tài liệu thuật toán free (GeeksforGeeks, CP-Algorithms)
   (Lab/Thực hành) Tự test bằng OpenSSL (free, có sẵn trên Linux)
6. **Phân tích độ phức tạp thuật toán crack mật khẩu**
   (Kiến thức) Big-O, so sánh brute-force vs dictionary attack
   (Nguồn) MIT OCW 6.006 Algorithms
   (Lab/Thực hành) Benchmark thực tế với Hashcat (free, chạy CPU/GPU lab)

### 0.2 Kiến trúc máy tính & Hệ điều hành
1. **Shell Linux tự viết bằng C (mini-bash)**
   (Kiến thức) Process, fork/exec, pipe, file descriptor
   (Nguồn) MIT OCW 6.828/6.S081 Operating System Engineering
   (Lab/Thực hành) Biên dịch & test trên VM Linux free (VirtualBox)
2. **Công cụ giám sát tiến trình/tài nguyên hệ thống**
   (Kiến thức) /proc filesystem, system calls
   (Nguồn) OCW 6.828, man pages Linux (free)
   (Lab/Thực hành) VM Ubuntu free
3. **Write-up đầy đủ toàn bộ OverTheWire Bandit**
   (Kiến thức) Quyền file Linux, SUID, cron job, permission bit
   (Nguồn) Linux Journey (free), OverTheWire docs
   (Lab/Thực hành) OverTheWire Bandit (free, 34 level)
4. **Trình quản lý quyền file tuỳ chỉnh (mini chmod/ACL checker)**
   (Kiến thức) POSIX permission model, ACL
   (Nguồn) Linux Foundation *Intro to Linux* (edX audit free)
   (Lab/Thực hành) VM tự dựng
5. **Dựng dual-boot/VM lab Linux + Windows để so sánh kiến trúc**
   (Kiến thức) Boot process, kernel vs userspace
   (Nguồn) OCW 6.004 Computation Structures
   (Lab/Thực hành) VirtualBox free + Windows Eval (free 180 ngày)
6. **Công cụ phát hiện tiến trình bất thường (process anomaly detector)**
   (Kiến thức) Baseline hệ thống, process tree
   (Nguồn) OCW 6.828
   (Lab/Thực hành) VM lab tự mô phỏng tiến trình lạ
7. **Write-up OverTheWire Natas (web + linux kết hợp)**
   (Kiến thức) Kết hợp quyền file + lỗ hổng web cơ bản
   (Nguồn) OverTheWire docs (free)
   (Lab/Thực hành) OverTheWire Natas (free)

### 0.3 Mạng máy tính (Networking)
1. **Dựng mô hình mạng công ty ảo (router/switch/VLAN)**
   (Kiến thức) OSI model, VLAN, subnetting
   (Nguồn) Cisco NetAcad CCNA free courses; MIT OCW 6.829
   (Lab/Thực hành) Cisco Packet Tracer (free) / GNS3 (free)
2. **Công cụ phân tích gói tin tự viết (mini-Wireshark)**
   (Kiến thức) Cấu trúc gói tin TCP/IP, raw socket
   (Nguồn) Practical Networking (YouTube free)
   (Lab/Thực hành) Python scapy (free)
3. **Home-lab pfSense làm firewall + phân tích log**
   (Kiến thức) Stateful firewall, NAT, ACL
   (Nguồn) pfSense docs (free)
   (Lab/Thực hành) pfSense CE (free, open-source)
4. **Dò DNS & phát hiện DNS tunneling cơ bản**
   (Kiến thức) Giao thức DNS, cơ chế tunneling
   (Nguồn) OCW 6.829
   (Lab/Thực hành) Wireshark + dnscat2 (free, trong lab cô lập)
5. **Hệ thống giám sát băng thông thời gian thực**
   (Kiến thức) SNMP, NetFlow cơ bản
   (Nguồn) Cisco NetAcad free modules
   (Lab/Thực hành) GNS3 + ntopng (free)
6. **Mô phỏng và phát hiện ARP spoofing trong lab**
   (Kiến thức) Giao thức ARP, Man-in-the-middle
   (Nguồn) OCW 6.829 + tài liệu MITM free
   (Lab/Thực hành) GNS3/VirtualBox lab cô lập, ettercap (free)
7. **Thiết kế mạng phân đoạn (segmentation) theo mô hình Zero Trust cơ bản**
   (Kiến thức) Micro-segmentation, least privilege network
   (Nguồn) NIST Zero Trust Architecture (free, SP 800-207)
   (Lab/Thực hành) GNS3/pfSense lab

### 0.4 Lập trình nền tảng
1. **Port scanner tự viết (không dùng nmap)**
   (Kiến thức) TCP handshake, socket programming
   (Nguồn) CS50 (Harvard, free); MIT OCW 6.100L
   (Lab/Thực hành) Test trên scanme.nmap.org (hợp pháp, free)
2. **Thư viện mã hoá Caesar/XOR cipher từ đầu**
   (Kiến thức) Thao tác bit, string processing
   (Nguồn) CS50 free
   (Lab/Thực hành) Tự kiểm thử local
3. **Công cụ tự động thu thập log hệ thống (Bash)**
   (Kiến thức) Shell scripting, cron, regex
   (Nguồn) OCW 6.100L; Linux Journey free
   (Lab/Thực hành) VM Linux free
4. **Clone đơn giản của `grep`/`netstat` bằng Python**
   (Kiến thức) Xử lý chuỗi, hệ thống file, socket
   (Nguồn) CS50 free
   (Lab/Thực hành) VM local
5. **Giải ≥50 bài trên exercism.org (Python track)**
   (Kiến thức) Cấu trúc dữ liệu & giải thuật cơ bản
   (Nguồn) exercism.org (free, có mentor free)
   (Lab/Thực hành) exercism.org
6. **Công cụ sinh wordlist tuỳ biến (CUPP-style)**
   (Kiến thức) String manipulation, logic tổ hợp
   (Nguồn) CS50 free
   (Lab/Thực hành) Test với Hashcat free (lab cô lập)
7. **API đơn giản ghi log bảo mật (Flask + SQLite)**
   (Kiến thức) Lập trình web cơ bản, REST API, SQL
   (Nguồn) freeCodeCamp (free)
   (Lab/Thực hành) Local dev environment

---

## GIAI ĐOẠN 1 — Nền tảng An Ninh Mạng Cốt Lõi

### 1.1 Mật mã học ứng dụng
1. **Tự implement AES từ đầu**
   (Kiến thức) Cấu trúc SPN, S-box, key schedule
   (Nguồn) Stanford Cryptography I (Coursera free audit)
   (Lab/Thực hành) Đối chiếu kết quả với OpenSSL (free)
2. **Giải CryptoPals Set 1–3 + write-up**
   (Kiến thức) XOR, block cipher mode (ECB/CBC), padding oracle
   (Nguồn) CryptoPals docs (free)
   (Lab/Thực hành) CryptoPals challenges (free)
3. **Hệ thống trao đổi file mã hoá end-to-end (RSA+AES hybrid)**
   (Kiến thức) Hybrid encryption, key exchange
   (Nguồn) MIT OCW 6.875 Cryptography
   (Lab/Thực hành) Tự triển khai, test local
4. **Công cụ phát hiện padding oracle attack (demo tấn công)**
   (Kiến thức) CBC padding oracle, side-channel
   (Nguồn) CryptoHack (free)
   (Lab/Thực hành) CryptoHack labs (free)
5. **Trình ký & xác thực chữ ký số (digital signature tool)**
   (Kiến thức) RSA/ECDSA signing, hash function
   (Nguồn) Stanford Crypto I free
   (Lab/Thực hành) Local, OpenSSL free
6. **Mini-TLS handshake mô phỏng (giáo dục)**
   (Kiến thức) TLS handshake, certificate chain
   (Nguồn) OCW 6.875 + tài liệu TLS 1.3 RFC (free)
   (Lab/Thực hành) Wireshark + openssl s_client (free)
7. **Phân tích & crack các cipher yếu tự tạo (CTF-style)**
   (Kiến thức) Cryptanalysis cơ bản, frequency analysis
   (Nguồn) CryptoHack free
   (Lab/Thực hành) CryptoHack (free)

### 1.2 An ninh hệ điều hành & Quản trị hệ thống
1. **Script tự động hardening Linux theo CIS Benchmark**
   (Kiến thức) CIS Benchmark, system hardening
   (Nguồn) CIS Benchmarks (free docs); Linux Foundation free
   (Lab/Thực hành) TryHackMe Linux Fundamentals (free)
2. **Hệ thống centralized logging (rsyslog/ELK free)**
   (Kiến thức) Log aggregation, syslog protocol
   (Nguồn) Elastic free docs
   (Lab/Thực hành) VM lab 3+ máy
3. **Active Directory lab + Group Policy bảo mật**
   (Kiến thức) AD structure, GPO, domain/forest
   (Nguồn) Microsoft Learn (free)
   (Lab/Thực hành) Windows Server Eval (free) trong VM
4. **Công cụ audit cấu hình bảo mật tự động (mini-Lynis)**
   (Kiến thức) Security baseline, config scanning
   (Nguồn) CIS Benchmarks free
   (Lab/Thực hành) Lynis (free, open-source) để đối chiếu
5. **Hệ thống phát hiện thay đổi file quan trọng (FIM - File Integrity Monitoring)**
   (Kiến thức) Hashing, checksum, inotify
   (Nguồn) Linux Foundation free
   (Lab/Thực hành) VM lab, AIDE (free) đối chiếu
6. **Triển khai SELinux/AppArmor policy tuỳ chỉnh**
   (Kiến thức) Mandatory Access Control
   (Nguồn) Red Hat free docs
   (Lab/Thực hành) VM Fedora/Ubuntu free
7. **Backup & disaster recovery tự động có mã hoá**
   (Kiến thức) Backup strategy, encryption at rest
   (Nguồn) CIS free + tài liệu NIST
   (Lab/Thực hành) VM lab local

### 1.3 Web Application Security
1. **Hoàn thành lộ trình PortSwigger Academy (Apprentice → Practitioner)**
   (Kiến thức) OWASP Top 10, HTTP request/response sâu
   (Nguồn) **PortSwigger Web Security Academy (100% free)**
   (Lab/Thực hành) PortSwigger Labs (free)
2. **Pentest + báo cáo đầy đủ cho OWASP Juice Shop**
   (Kiến thức) SQLi, XSS, broken auth, business logic flaw
   (Nguồn) OWASP Juice Shop docs (free)
   (Lab/Thực hành) OWASP Juice Shop (free, self-host)
3. **Tự xây web app cố ý có lỗ hổng (CTF-style) cho người khác khai thác**
   (Kiến thức) Thiết kế lỗ hổng có chủ đích, so sánh với code an toàn
   (Nguồn) OWASP Top 10 (free)
   (Lab/Thực hành) Tự host local/VM
4. **Công cụ tự động quét SQLi cơ bản (mini-sqlmap)**
   (Kiến thức) SQL injection payloads, blind SQLi
   (Nguồn) PortSwigger Academy free
   (Lab/Thực hành) DVWA (free), bWAPP (free)
5. **Hoàn thành lộ trình PortSwigger Academy nâng cao (Expert) — toàn bộ**
   (Kiến thức) Request smuggling, SSRF nâng cao, prototype pollution
   (Nguồn) PortSwigger Academy (free)
   (Lab/Thực hành) PortSwigger Labs (free)
6. **Burp Suite extension tự viết (free Community Edition)**
   (Kiến thức) Burp API, Java/Python cơ bản
   (Nguồn) PortSwigger docs free
   (Lab/Thực hành) Burp Suite Community (free)
7. **Xây dựng checklist + script tự động test OWASP Top 10 cho 1 web app thật (bug bounty scope hợp pháp)**
   (Kiến thức) Tổng hợp toàn bộ kiến thức web security
   (Nguồn) OWASP Testing Guide (free)
   (Lab/Thực hành) Bug bounty public scope (HackerOne/Bugcrowd free)

### 1.4 An ninh mạng nâng cao
1. **Triển khai Suricata/Snort (free IDS) + rule tuỳ chỉnh**
   (Kiến thức) Signature-based detection, rule syntax
   (Nguồn) Suricata/Snort docs (free)
   (Lab/Thực hành) Home-lab + traffic mô phỏng
2. **Site-to-site VPN bằng WireGuard giữa 2 mạng ảo**
   (Kiến thức) VPN tunneling, public-key crypto ứng dụng
   (Nguồn) WireGuard docs (free, open-source)
   (Lab/Thực hành) GNS3/VirtualBox lab
3. **Phân tích pcap thật & báo cáo phát hiện tấn công (ARP spoofing)**
   (Kiến thức) Packet analysis sâu, anomaly detection
   (Nguồn) Wireshark University free docs
   (Lab/Thực hành) Wireshark + pcap mẫu free (Malware-Traffic-Analysis.net)
4. **Honeypot tự dựng (Cowrie - free) + phân tích log tấn công thật**
   (Kiến thức) Deception technology, threat intelligence
   (Nguồn) Cowrie docs (free, open-source)
   (Lab/Thực hành) VPS free tier/VM lab cô lập
5. **Hệ thống phát hiện port scan/brute-force thời gian thực**
   (Kiến thức) Rate-limiting detection, log correlation
   (Nguồn) Suricata docs free
   (Lab/Thực hành) Home-lab + hydra (free) để test
6. **Load balancer + WAF free (ModSecurity) triển khai thực tế**
   (Kiến thức) Web Application Firewall, reverse proxy
   (Nguồn) ModSecurity docs (free, open-source)
   (Lab/Thực hành) Nginx + ModSecurity (free)
7. **Báo cáo Red vs Blue mini-exercise trong home-lab (tự tấn công & tự phát hiện)**
   (Kiến thức) Tổng hợp attack + detection
   (Nguồn) MITRE ATT&CK (free)
   (Lab/Thực hành) Toàn bộ home-lab đã dựng

---

## GIAI ĐOẠN 2 — Chuyên sâu Offensive Security

### 2.1 Penetration Testing
1. **Giải ≥10 máy VulnHub + write-up chi tiết**
   (Kiến thức) Quy trình pentest PTES, enumeration
   (Nguồn) TCM Security free YouTube "Practical Ethical Hacking"
   (Lab/Thực hành) VulnHub (free)
2. **Pentest toàn diện home-lab tự dựng (3–5 máy) + báo cáo chuẩn PTES**
   (Kiến thức) Reporting chuẩn ngành, risk rating (CVSS)
   (Nguồn) PTES docs (free); FIRST CVSS docs (free)
   (Lab/Thực hành) Home-lab tự dựng
3. **Viết exploit tuỳ chỉnh (Python) cho CVE cũ đã công bố**
   (Kiến thức) Exploit development cơ bản, CVE research
   (Nguồn) Exploit-DB (free), CVE details (free)
   (Lab/Thực hành) VM lab dựng phiên bản phần mềm dễ tổn thương
4. **Hoàn thành TryHackMe free path "Jr Penetration Tester" (phần free)**
   (Kiến thức) Recon, enumeration, privilege escalation
   (Nguồn) TryHackMe free rooms
   (Lab/Thực hành) TryHackMe (free tier)
5. **Giải ≥15 máy Hack The Box free tier (retired/active free)**
   (Kiến thức) Tổng hợp kỹ năng pentest full-chain
   (Nguồn) HTB Academy free modules
   (Lab/Thực hành) Hack The Box (free tier)
6. **Công cụ tự động hoá recon (mini-recon framework, kết hợp nmap+gobuster+whatweb)**
   (Kiến thức) Automation, OSINT kỹ thuật
   (Nguồn) TCM Security free content
   (Lab/Thực hành) Lab tự dựng
7. **Thực hiện một "full pentest engagement" mô phỏng từ đầu đến cuối (scope → report → debrief)**
   (Kiến thức) Quy trình nghiệp vụ pentest thực tế
   (Nguồn) PTES + SANS free webcasts
   (Lab/Thực hành) Home-lab doanh nghiệp giả lập

### 2.2 Binary Exploitation & Reverse Engineering
1. **Giải toàn bộ Protostar + Nebula (exploit.education, free)**
   (Kiến thức) Stack overflow, format string, basic RE
   (Nguồn) OpenSecurityTraining2 (free)
   (Lab/Thực hành) exploit.education (free)
2. **Bài phân tích + PoC exploit buffer overflow stack-based**
   (Kiến thức) Memory layout, return address overwrite
   (Nguồn) "Nightmare" free course (GitHub)
   (Lab/Thực hành) VM lab cô lập, gdb/pwndbg (free)
3. **Reverse CrackMe + viết keygen (crackmes.one, free)**
   (Kiến thức) Assembly x86/x64, static/dynamic analysis
   (Nguồn) OpenSecurityTraining2 free
   (Lab/Thực hành) Ghidra (free), x64dbg (free)
4. **Giải picoCTF binary exploitation track (free)**
   (Kiến thức) ROP cơ bản, shellcode
   (Nguồn) picoCTF free resources
   (Lab/Thực hành) picoCTF (free)
5. **Vượt qua bảo vệ ASLR/NX bằng ROP chain (lab tự dựng)**
   (Kiến thức) ROP, gadget hunting, mitigation bypass
   (Nguồn) "Nightmare" free + OpenSecurityTraining2
   (Lab/Thực hành) VM lab cô lập, ROPgadget (free)
6. **Giải pwnable.kr + pwnable.tw (tối thiểu 10 bài mỗi site)**
   (Kiến thức) Tổng hợp binary exploitation nâng cao
   (Nguồn) Write-up cộng đồng free (GitHub)
   (Lab/Thực hành) pwnable.kr / pwnable.tw (free)
7. **Fuzzing một chương trình CLI đơn giản bằng AFL++ (free) & phân tích crash**
   (Kiến thức) Fuzzing cơ bản, crash triage
   (Nguồn) AFL++ docs (free, open-source)
   (Lab/Thực hành) VM lab cô lập

### 2.3 Active Directory & Hạ tầng doanh nghiệp
1. **Dựng lab GOAD (free, open-source) hoàn chỉnh**
   (Kiến thức) Multi-domain AD, trust relationship
   (Nguồn) GOAD docs (free, GitHub)
   (Lab/Thực hành) GOAD (free)
2. **Thực hiện full attack chain trên GOAD (recon → Domain Admin)**
   (Kiến thức) Kerberoasting, AS-REP roasting, lateral movement
   (Nguồn) TryHackMe AD free rooms
   (Lab/Thực hành) GOAD lab
3. **BloodHound (free) attack path mapping đầy đủ**
   (Kiến thức) Graph-based attack path analysis
   (Nguồn) BloodHound docs (free, open-source)
   (Lab/Thực hành) GOAD + BloodHound (free)
4. **Script PowerShell phát hiện Pass-the-Hash trong lab**
   (Kiến thức) NTLM, PtH detection, event logging
   (Nguồn) Microsoft Learn free
   (Lab/Thực hành) GOAD lab
5. **Mô phỏng & phát hiện Golden Ticket / Silver Ticket attack**
   (Kiến thức) Kerberos ticket forging
   (Nguồn) TryHackMe AD free rooms
   (Lab/Thực hành) GOAD lab
6. **Viết công cụ phát hiện AD misconfiguration cơ bản (mini-PingCastle)**
   (Kiến thức) AD security assessment, ACL abuse
   (Nguồn) PingCastle docs (free, community edition)
   (Lab/Thực hành) GOAD lab
7. **Báo cáo Red Team đầy đủ: compromise toàn bộ GOAD + đề xuất khắc phục**
   (Kiến thức) Tổng hợp attack + remediation planning
   (Nguồn) MITRE ATT&CK (free)
   (Lab/Thực hành) GOAD lab hoàn chỉnh

### 2.4 Web nâng cao & API Security
1. **Khai thác toàn diện VAmPI (free vulnerable API) + báo cáo**
   (Kiến thức) API security, broken object level authorization
   (Nguồn) OWASP API Security Top 10 (free docs)
   (Lab/Thực hành) VAmPI (free)
2. **Công cụ tự động phát hiện JWT weak-signing (Python)**
   (Kiến thức) JWT structure, alg confusion attack
   (Nguồn) PortSwigger Academy (free, JWT labs)
   (Lab/Thực hành) PortSwigger Labs (free)
3. **Hoàn thành toàn bộ PortSwigger Labs về GraphQL & Race Condition**
   (Kiến thức) GraphQL introspection, race condition exploitation
   (Nguồn) PortSwigger Academy (free)
   (Lab/Thực hành) PortSwigger Labs (free)
4. **Săn lỗi thực chiến trên chương trình Bug Bounty public scope + viết report**
   (Kiến thức) Tổng hợp kỹ năng web pentest thực tế
   (Nguồn) HackerOne Hacktivity (free, tham khảo report công khai)
   (Lab/Thực hành) HackerOne/Bugcrowd public program (free)
5. **Xây dựng API test suite tự động (Postman/Newman free) kiểm tra OWASP API Top 10**
   (Kiến thức) Automation testing, CI tích hợp security test
   (Nguồn) OWASP API Security free docs
   (Lab/Thực hành) Postman free + VAmPI
6. **Khai thác OAuth2 misconfiguration trong lab**
   (Kiến thức) OAuth2 flow, token leakage, open redirect
   (Nguồn) PortSwigger Academy (free)
   (Lab/Thực hành) PortSwigger Labs (free)
7. **Xây dựng web app thật (của riêng bạn) áp dụng toàn bộ best-practice chống lại chính các kỹ thuật đã học**
   (Kiến thức) Secure coding, defense-in-depth
   (Nguồn) OWASP Cheat Sheet Series (free)
   (Lab/Thực hành) Tự host, tự pentest lại chính mình

---

## GIAI ĐOẠN 3 — Chuyên sâu Defensive Security & Blue Team

### 3.1 SOC & Threat Detection
1. **Dựng Security Onion home-lab + mô phỏng tấn công rồi phát hiện**
   (Kiến thức) SIEM, NIDS/HIDS, log pipeline
   (Nguồn) Security Onion docs (free, open-source)
   (Lab/Thực hành) Security Onion (free)
2. **Ánh xạ một bộ log tấn công thật (từ lab) vào MITRE ATT&CK matrix**
   (Kiến thức) MITRE ATT&CK framework, TTP mapping
   (Nguồn) MITRE ATT&CK (free, chính thức)
   (Lab/Thực hành) Log từ home-lab đã dựng
3. **Hoàn thành ≥15 bài trên LetsDefend (free tier)**
   (Kiến thức) Alert triage, SOC analyst workflow
   (Nguồn) LetsDefend free modules
   (Lab/Thực hành) LetsDefend.io (free tier)
4. **Viết playbook threat hunting cho 1 kỹ thuật cụ thể (vd T1059)**
   (Kiến thức) Threat hunting methodology, hypothesis-driven
   (Nguồn) MITRE ATT&CK + SANS free webcasts
   (Lab/Thực hành) Security Onion lab
5. **Dashboard SOC tự xây (Kibana/Grafana free) hiển thị alert thời gian thực**
   (Kiến thức) Data visualization, alert correlation
   (Nguồn) Elastic free docs, Grafana free docs
   (Lab/Thực hành) ELK stack free + Security Onion
6. **Hoàn thành ≥10 case trên Blue Team Labs Online (free tier)**
   (Kiến thức) Incident triage, log analysis thực chiến
   (Nguồn) BTLO free content
   (Lab/Thực hành) Blue Team Labs Online (free tier)
7. **Mô phỏng một cuộc tấn công đa giai đoạn (kill chain đầy đủ) và viết báo cáo SOC từ phát hiện đến ngăn chặn**
   (Kiến thức) Cyber Kill Chain, incident response workflow
   (Nguồn) Lockheed Martin Kill Chain (free docs)
   (Lab/Thực hành) Toàn bộ home-lab (Security Onion + GOAD)

### 3.2 Digital Forensics & Incident Response (DFIR)
1. **Phân tích memory dump thật bằng Volatility + báo cáo forensics**
   (Kiến thức) Memory forensics, process/network artifact
   (Nguồn) Volatility Foundation docs (free) + sample free
   (Lab/Thực hành) Volatility (free, open-source)
2. **Hoàn thành ≥8 case trên CyberDefenders.org (free)**
   (Kiến thức) Disk/memory/network forensics thực chiến
   (Nguồn) CyberDefenders free labs
   (Lab/Thực hành) CyberDefenders (free)
3. **Phân tích malware mẫu an toàn trong sandbox (Any.Run free) + viết IOC report**
   (Kiến thức) Dynamic analysis, IOC extraction
   (Nguồn) Any.Run free tier docs
   (Lab/Thực hành) Any.Run (free sandbox)
4. **Xây dựng quy trình chain-of-custody chuẩn cho một vụ điều tra giả lập**
   (Kiến thức) Legal/forensic process, evidence handling
   (Nguồn) SANS free posters/webcasts
   (Lab/Thực hành) Lab tự dựng (disk image free mẫu - DFIR training images)
5. **Phân tích disk image (free sample - CFReDS/NIST) tìm dấu vết xâm nhập**
   (Kiến thức) File system forensics, timeline analysis
   (Nguồn) NIST CFReDS (free sample images)
   (Lab/Thực hành) Autopsy (free, open-source)
6. **Viết công cụ tự động trích xuất timeline từ log hệ thống (mini-plaso)**
   (Kiến thức) Timeline analysis, log parsing
   (Nguồn) Plaso/log2timeline docs (free)
   (Lab/Thực hành) Lab tự dựng
7. **Thực hiện một cuộc điều tra IR đầy đủ (giả lập ransomware) từ phát hiện → containment → báo cáo**
   (Kiến thức) Incident Response lifecycle (NIST SP 800-61)
   (Nguồn) NIST SP 800-61 (free)
   (Lab/Thực hành) Home-lab mô phỏng ransomware (sandbox cô lập, mẫu giáo dục)

### 3.3 Malware Analysis & Reverse Engineering nâng cao
1. **Viết YARA rule phát hiện họ malware cụ thể (dựa trên mẫu free)**
   (Kiến thức) Signature writing, malware family traits
   (Nguồn) YARA docs (free, open-source)
   (Lab/Thực hành) MalwareBazaar (free samples, sandbox cô lập)
2. **Reverse một malware sample đơn giản bằng Ghidra + báo cáo hành vi**
   (Kiến thức) Static analysis, control flow graph
   (Nguồn) Ghidra docs (free, NSA open-source)
   (Lab/Thực hành) Ghidra (free) + MalwareBazaar samples
3. **Xây dựng công cụ tự động trích xuất IOC (Python + Ghidra headless)**
   (Kiến thức) Automation RE, scripting Ghidra
   (Nguồn) Ghidra scripting docs (free)
   (Lab/Thực hành) Ghidra headless (free)
4. **Phân tích một packer/obfuscation đơn giản & viết unpacker**
   (Kiến thức) Packing techniques, unpacking cơ bản
   (Nguồn) OpenSecurityTraining2 (free)
   (Lab/Thực hành) Lab cô lập, x64dbg (free)
5. **Xây dựng sandbox phân tích malware mini tự dựng (Cuckoo-lite/free alternative)**
   (Kiến thức) Dynamic analysis environment, API hooking cơ bản
   (Nguồn) CAPEv2 docs (free, open-source)
   (Lab/Thực hành) VM cô lập + CAPEv2 (free)
6. **Phân tích mã độc macro Office (free sample giáo dục) + báo cáo**
   (Kiến thức) Macro malware, document-based attack
   (Nguồn) Tài liệu free (oletools docs)
   (Lab/Thực hành) oletools (free, open-source)
7. **Theo dõi & phân tích một chiến dịch malware thật qua threat intel free (MalwareBazaar + AlienVault OTX free) rồi viết báo cáo threat intelligence đầy đủ**
   (Kiến thức) Threat intelligence lifecycle, IOC correlation
   (Nguồn) AlienVault OTX (free), MITRE ATT&CK
   (Lab/Thực hành) MalwareBazaar + OTX (free)

### 3.4 Cloud Security
1. **Giải toàn bộ flaws.cloud (free AWS security CTF)**
   (Kiến thức) IAM misconfiguration, S3 bucket exposure
   (Nguồn) flaws.cloud free walkthrough docs
   (Lab/Thực hành) flaws.cloud (free)
2. **Dựng hệ thống IAM least-privilege demo trên AWS Free Tier**
   (Kiến thức) IAM policy, principle of least privilege
   (Nguồn) AWS Skill Builder (free tier courses)
   (Lab/Thực hành) AWS Free Tier
3. **Audit bảo mật cụm Kubernetes tự dựng bằng kube-bench (free)**
   (Kiến thức) Container security, CIS Kubernetes Benchmark
   (Nguồn) Kubernetes.io docs (free) + CIS Benchmark
   (Lab/Thực hành) minikube (free) + kube-bench (free)
4. **Dò lỗ hổng Docker image bằng Trivy (free, open-source)**
   (Kiến thức) Container image scanning, vulnerability management
   (Nguồn) Trivy docs (free)
   (Lab/Thực hành) Docker local (free) + Trivy
5. **Xây dựng pipeline CI/CD có security scan tích hợp (GitHub Actions free)**
   (Kiến thức) DevSecOps, shift-left security
   (Nguồn) GitHub Actions docs (free)
   (Lab/Thực hành) GitHub Actions (free tier)
6. **Mô phỏng & phát hiện tấn công SSRF chiếm quyền Cloud Metadata (lab cô lập)**
   (Kiến thức) Cloud metadata service, SSRF-to-cloud escalation
   (Nguồn) AWS/Azure Security docs (free)
   (Lab/Thực hành) Lab tự dựng cô lập (EC2 free tier)
7. **Thiết kế & triển khai kiến trúc cloud an toàn tối thiểu (VPC + IAM + logging) cho một ứng dụng demo**
   (Kiến thức) Secure cloud architecture, defense-in-depth trên cloud
   (Nguồn) AWS Well-Architected Framework (free)
   (Lab/Thực hành) AWS Free Tier

---

## GIAI ĐOẠN 4 — Chuyên gia & Nghiên cứu (Đỉnh cao)

### 4.1 Nghiên cứu lỗ hổng (Vulnerability Research)
1. **Hoàn thành module cơ bản trên pwn.college (free, ASU)**
   (Kiến thức) Memory corruption nền tảng, syscalls
   (Nguồn) pwn.college (**hoàn toàn miễn phí**)
   (Lab/Thực hành) pwn.college
2. **Hoàn thành module kernel exploitation trên pwn.college**
   (Kiến thức) Kernel structures, privilege escalation kernel-level
   (Nguồn) pwn.college free
   (Lab/Thực hành) pwn.college
3. **Fuzzing một phần mềm open-source bằng AFL++ + báo cáo crash**
   (Kiến thức) Coverage-guided fuzzing, crash triage
   (Nguồn) AFL++ docs (free)
   (Lab/Thực hành) VM lab cô lập
4. **Viết ROP-chain exploit cho binary có NX+ASLR (lab tự dựng)**
   (Kiến thức) Advanced ROP, info leak
   (Nguồn) OpenSecurityTraining2 free advanced track
   (Lab/Thực hành) VM lab cô lập
5. **Phân tích một CVE kernel/driver cũ đã public + viết PoC giáo dục**
   (Kiến thức) Kernel exploitation thực tế, CVE research
   (Nguồn) Google Project Zero blog (free)
   (Lab/Thực hành) VM lab dựng phiên bản kernel tương ứng
6. **Tham gia & viết write-up cho ≥3 giải CTF pwn trên CTFtime (free)**
   (Kiến thức) Tổng hợp kỹ năng pwn thực chiến
   (Nguồn) CTFtime write-ups (free)
   (Lab/Thực hành) Giải CTF free (nhiều giải free entry)
7. **Nghiên cứu & viết báo cáo kỹ thuật (whitepaper) về một class lỗ hổng cụ thể (vd: use-after-free)**
   (Kiến thức) Nghiên cứu học thuật, viết báo cáo kỹ thuật
   (Nguồn) Google Project Zero + tài liệu academic free (arXiv)
   (Lab/Thực hành) VM lab minh hoạ PoC

### 4.2 Red Team Operations nâng cao
1. **Triển khai C2 framework open-source (Sliver, free) trong lab cô lập**
   (Kiến thức) C2 architecture, beacon communication
   (Nguồn) Sliver docs (free, open-source)
   (Lab/Thực hành) Lab cô lập (GOAD mở rộng)
2. **Viết kịch bản adversary emulation theo MITRE ATT&CK bằng CALDERA (free)**
   (Kiến thức) Adversary emulation, automation red team
   (Nguồn) MITRE CALDERA docs (free, open-source)
   (Lab/Thực hành) CALDERA (free)
3. **Thiết kế kỹ thuật evasion cơ bản (AV/EDR bypass) trong môi trường lab giáo dục**
   (Kiến thức) Evasion techniques, OPSEC
   (Nguồn) Tài liệu free cộng đồng (MITRE ATT&CK Evasion techniques)
   (Lab/Thực hành) Lab cô lập có AV free (Windows Defender) để test
4. **Thực hiện Red Team exercise full-chain trên multi-domain lab (GOAD mở rộng)**
   (Kiến thức) Tổng hợp toàn bộ kỹ năng offensive
   (Nguồn) MITRE ATT&CK free
   (Lab/Thực hành) GOAD mở rộng
5. **Viết báo cáo Red Team cấp quản lý (executive report) kèm kỹ thuật (technical appendix)**
   (Kiến thức) Risk communication, báo cáo 2 tầng (exec + technical)
   (Nguồn) SANS free report templates
   (Lab/Thực hành) Kết quả từ bài tập trên
6. **Xây dựng purple team exercise: Red Team tấn công, Blue Team (chính bạn) phát hiện bằng Security Onion**
   (Kiến thức) Purple teaming, kiểm chứng detection coverage
   (Nguồn) MITRE ATT&CK + Security Onion free
   (Lab/Thực hành) Toàn bộ home-lab (offensive + defensive)
7. **Thiết kế một adversary emulation plan hoàn chỉnh theo một nhóm APT thật (dựa trên báo cáo công khai free) và thực thi trên lab**
   (Kiến thức) Threat-informed defense, APT TTP research
   (Nguồn) MITRE ATT&CK Groups (free), báo cáo APT công khai (Mandiant/free reports)
   (Lab/Thực hành) GOAD + CALDERA

### 4.3 Đóng góp cộng đồng & Thương hiệu cá nhân
1. **Submit báo cáo lỗ hổng hợp lệ lên chương trình bug bounty public (report thực chiến)**
   (Kiến thức) Viết báo cáo CVE chuẩn, giao tiếp với vendor
   (Nguồn) CVE.org (free chuẩn report); HackerOne Hacktivity (free)
   (Lab/Thực hành) Bug bounty public scope (free)
2. **Đóng góp patch/tool bảo mật cho một dự án open-source lớn**
   (Kiến thức) Quy trình contribute open-source, code review
   (Nguồn) GitHub docs (free), CONTRIBUTING guide của dự án
   (Lab/Thực hành) GitHub (free)
3. **Viết loạt bài kỹ thuật (blog/GitHub) tổng hợp toàn bộ hành trình làm portfolio**
   (Kiến thức) Technical writing, trình bày nghiên cứu
   (Nguồn) Tài liệu free về technical writing (Google Developer Documentation Style Guide)
   (Lab/Thực hành) GitHub Pages (free hosting)
4. **Xây dựng & công bố một security tool open-source của riêng bạn (CLI hoặc web)**
   (Kiến thức) Tổng hợp toàn bộ kỹ năng lập trình + an ninh mạng
   (Nguồn) Tự tổng hợp từ các giai đoạn trước
   (Lab/Thực hành) GitHub (free)
5. **Trình bày một buổi chia sẻ kỹ thuật (local meetup/online, miễn phí tổ chức qua Meetup/Discord)**
   (Kiến thức) Public speaking kỹ thuật, trình bày nghiên cứu
   (Nguồn) Video free từ DEF CON/Black Hat (YouTube)
   (Lab/Thực hành) Cộng đồng local/online free
6. **Xây dựng CTF challenge của riêng bạn (web/pwn/crypto) và publish cho cộng đồng giải**
   (Kiến thức) Thiết kế lỗ hổng có chủ đích, kiểm thử challenge
   (Nguồn) CTFd (free, open-source platform để host)
   (Lab/Thực hành) CTFd self-host (free)
7. **Tổng hợp toàn bộ portfolio dự án (≥100 dự án qua các giai đoạn) thành một hồ sơ chuyên nghiệp (GitHub + blog + CV kỹ thuật)**
   (Kiến thức) Tổng hợp, chọn lọc, trình bày thành tích
   (Nguồn) Tự thực hiện
   (Lab/Thực hành) GitHub + blog cá nhân (free hosting)

---

## Checklist tổng theo dõi tiến độ

| Giai đoạn | Số khối | Dự án/khối | Tổng dự án tối thiểu |
|---|---|---|---|
| GĐ0 - Nền tảng | 4 | 6-7 | ~26 |
| GĐ1 - Cốt lõi ANM | 4 | 7 | 28 |
| GĐ2 - Offensive | 4 | 7 | 28 |
| GĐ3 - Defensive/DFIR | 4 | 7 | 28 |
| GĐ4 - Chuyên gia | 3 | 7 | 21 |
| **Tổng** | **19** | | **~131 dự án** |

---

## Mốc thời gian trung bình (ước lượng)

> Thời gian phụ thuộc nền tảng sẵn có và cường độ học. Hai mốc tham khảo:
> - **Part-time**: ~10–15 giờ/tuần (đi học/đi làm song song)
> - **Full-time / intensive**: ~30–35 giờ/tuần (toàn thời gian)
>
> Số liệu dưới đây là **trung bình cộng đồng**, không phải cam kết — người có nền CNTT trước sẽ nhanh hơn, người bắt đầu từ số 0 có thể chậm hơn 20-30%.

| Giai đoạn | Khối kiến thức | Part-time (10-15h/tuần) | Full-time (30-35h/tuần) |
|---|---|---|---|
| **GĐ0 — Nền tảng** | 0.1 Toán/crypto cơ sở | 2 tuần | ~1 tuần |
| | 0.2 Kiến trúc máy tính & OS | 3 tuần | ~1.5 tuần |
| | 0.3 Mạng máy tính | 3 tuần | ~1.5 tuần |
| | 0.4 Lập trình nền tảng | 3 tuần | ~1.5 tuần |
| | **Tổng GĐ0** | **~11 tuần (≈2.5 tháng)** | **~5.5 tuần (≈1.5 tháng)** |
| **GĐ1 — Cốt lõi ANM** | 1.1 Mật mã ứng dụng | 3 tuần | ~1.5 tuần |
| | 1.2 OS security & sysadmin | 3 tuần | ~1.5 tuần |
| | 1.3 Web App Security | 4 tuần | ~2 tuần |
| | 1.4 Network Security nâng cao | 3 tuần | ~1.5 tuần |
| | **Tổng GĐ1** | **~13 tuần (≈3 tháng)** | **~6.5 tuần (≈1.5 tháng)** |
| **GĐ2 — Offensive** | 2.1 Penetration Testing | 4 tuần | ~2 tuần |
| | 2.2 Binary Exploitation & RE | 5 tuần | ~2.5 tuần |
| | 2.3 Active Directory & Infra | 4 tuần | ~2 tuần |
| | 2.4 Web nâng cao & API Security | 4 tuần | ~2 tuần |
| | **Tổng GĐ2** | **~17 tuần (≈4 tháng)** | **~8.5 tuần (≈2 tháng)** |
| **GĐ3 — Defensive/DFIR** | 3.1 SOC & Threat Detection | 4 tuần | ~2 tuần |
| | 3.2 DFIR | 4 tuần | ~2 tuần |
| | 3.3 Malware Analysis & RE nâng cao | 5 tuần | ~2.5 tuần |
| | 3.4 Cloud Security | 4 tuần | ~2 tuần |
| | **Tổng GĐ3** | **~17 tuần (≈4 tháng)** | **~8.5 tuần (≈2 tháng)** |
| **GĐ4 — Chuyên gia** | 4.1 Vulnerability Research | 6 tuần | ~3 tuần |
| | 4.2 Red Team Operations nâng cao | 5 tuần | ~2.5 tuần |
| | 4.3 Cộng đồng & Thương hiệu cá nhân | liên tục (song song, không giới hạn) | liên tục |
| | **Tổng GĐ4 (phần có mốc)** | **~11 tuần (≈2.5 tháng)** | **~5.5 tuần (≈1.5 tháng)** |

###  Tổng cộng để hoàn thành toàn bộ lộ trình (GĐ0 → GĐ4)
| Nhịp độ | Thời gian ước tính |
|---|---|
| Part-time (10-15h/tuần) | **~70 tuần ≈ 16-18 tháng (~1.5 năm)** |
| Full-time (30-35h/tuần) | **~35 tuần ≈ 8-9 tháng** |a

---

##  Tổng hợp nguồn miễn phí chính (tham khảo nhanh)

**Lý thuyết/khoá học:** MIT OCW, Harvard CS50, Stanford Cryptography I, Cisco NetAcad, Linux Foundation (edX audit), PortSwigger Web Security Academy, OpenSecurityTraining2, Microsoft Learn, AWS Skill Builder, MITRE ATT&CK/CALDERA docs.

**Lab thực hành:** OverTheWire, TryHackMe (free rooms), Hack The Box (free tier), VulnHub, pwnable.kr/tw, exploit.education, picoCTF, pwn.college, CryptoHack, CryptoPals, LetsDefend, Blue Team Labs Online, CyberDefenders, flaws.cloud, GOAD, Security Onion, VAmPI, DVWA, OWASP Juice Shop.

**Công cụ (100% miễn phí/open-source):** Wireshark, Kali Linux, Ghidra, Volatility, Autopsy, Suricata/Snort, Security Onion, BloodHound, CALDERA, Sliver, Metasploit, YARA, AFL++, Trivy, kube-bench, pfSense, WireGuard, ModSecurity, CTFd.

> **Lưu ý đạo đức**: mọi kỹ năng tấn công chỉ thực hành trên lab tự dựng hoặc nền tảng cho phép (CTF, bug bounty hợp pháp, VulnHub, HTB...). Không bao giờ áp dụng lên hệ thống không có sự cho phép rõ ràng bằng văn bản.
