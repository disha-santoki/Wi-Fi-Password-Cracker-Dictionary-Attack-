# 🎓 Educational Wi-Fi Dictionary Attack Simulation

## ⚠️ CRITICAL ETHICAL AND LEGAL DISCLAIMER

**🚨 FOR EDUCATIONAL PURPOSES ONLY - NO REAL NETWORKS TARGETED**

This project is designed exclusively for **cybersecurity education and ethical training**. It simulates dictionary attacks using **synthetic test data only** and contains **no functionality to target real Wi-Fi networks, access points, or live systems**.

### 🚫 PROHIBITED USES
- **NEVER** use this simulation against real networks without explicit written permission
- **NEVER** attempt to access unauthorized systems or networks
- **NEVER** use this knowledge for malicious purposes
- **NEVER** distribute this tool for unethical purposes

### ✅ LEGAL REQUIREMENTS
- **Only** use this simulation on synthetic data provided or data you own
- **Always** obtain explicit permission before any security testing
- **Follow** all applicable laws and ethical hacking guidelines
- **Report** vulnerabilities responsibly through proper channels
- **Use** this knowledge to improve security defenses, not exploit them

### ⚖️ LEGAL CONSEQUENCES
Unauthorized network access, password cracking, or security testing without permission is **illegal** in most jurisdictions and can result in:
- Criminal charges and prosecution
- Severe fines and imprisonment
- Civil liability and lawsuits
- Professional consequences and license revocation

**By using this simulation, you acknowledge full responsibility for ethical and legal compliance.**

---

## 📚 Project Overview

This educational simulation demonstrates how dictionary attacks work against Wi-Fi-like password authentication systems. It provides hands-on learning about:

- **Dictionary Attack Mechanics**: How attackers systematically try common passwords
- **Password Security Impact**: Why strong passwords matter for network protection
- **Hashing Algorithm Effects**: How different algorithms (SHA256, PBKDF2, bcrypt, Argon2) resist attacks
- **Defense Strategies**: Practical steps to secure Wi-Fi networks against attacks

### 🎯 Learning Objectives

After completing this simulation, learners will understand:

1. **Attack Methods**: How dictionary attacks function and why they're effective
2. **Password Weaknesses**: Common password patterns that attackers exploit
3. **Algorithm Security**: Why modern hashing algorithms are essential
4. **Defense Implementation**: Practical steps to protect Wi-Fi networks
5. **Ethical Considerations**: Legal boundaries and responsible security research

---

## 🛠️ Technical Implementation

### Architecture

```
Educational Wi-Fi Dictionary Attack Simulation
├── utils.py              # Core hashing and simulation logic
├── simulate.py           # Main simulation orchestrator
├── analyze.py            # Results analysis and visualization
├── requirements.txt      # Python dependencies
├── small_dict.txt       # Sample dictionary for testing
├── synthetic_users.csv  # Synthetic user database
└── README.md           # This documentation
```

### Core Components

#### 🔐 Hashing Security (`utils.py`)
- **Multiple Algorithms**: SHA256, PBKDF2, bcrypt, Argon2
- **Salt Generation**: Cryptographically secure random salts
- **Password Verification**: Secure hash comparison functions
- **Algorithm Parameters**: Configurable security levels

#### 🎯 Attack Simulation (`simulate.py`)
- **Dictionary Loading**: Processes word lists with variations
- **Multi-threading**: Parallel attack attempts for realistic simulation
- **Progress Tracking**: Real-time attack metrics and statistics
- **Educational Output**: Detailed explanations of attack results

#### 📊 Analysis Engine (`analyze.py`)
- **Success Metrics**: Attack effectiveness measurements
- **Password Analysis**: Strength distribution and patterns
- **Algorithm Comparison**: Security level comparisons
- **Educational Reports**: Comprehensive learning materials

---

## 🚀 Quick Start Guide

### Prerequisites

- Python 3.7 or higher
- pip package manager
- 2GB RAM minimum
- Internet connection for initial setup

### Installation

1. **Clone or download this repository**
```bash
git clone <repository-url>
cd wifi-dictionary-attack-simulation
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Verify installation**
```bash
python simulate.py --help
```

### Basic Usage

#### 🎯 Run Basic Demonstration
```bash
python simulate.py --mode basic
```
Shows fundamental dictionary attack concepts with minimal setup.

#### 🔬 Compare Hashing Algorithms
```bash
python simulate.py --mode comparison
```
Demonstrates how different algorithms affect attack effectiveness.

#### 🛡️ Explore Defense Techniques
```bash
python simulate.py --mode defense
```
Shows impact of password complexity and salting on security.

#### 📊 Complete Simulation
```bash
python simulate.py --mode full --users 100 --threads 4
```
Runs comprehensive simulation with custom parameters.

### Advanced Options

```bash
python simulate.py --mode full \
  --users 200 \
  --algorithm argon2 \
  --threads 8 \
  --output results.json
```

#### Parameters
- `--users`: Number of synthetic users to generate (default: 50)
- `--algorithm`: Hashing algorithm (pbkdf2, bcrypt, argon2, sha256)
- `--threads`: Number of attack threads (default: CPU cores)
- `--output`: Results file name (default: simulation_results.json)
- `--dict`: Custom dictionary file path

---

## 📈 Understanding Results

### Attack Metrics

#### Success Rate
- **Definition**: Percentage of passwords cracked successfully
- **Educational Value**: Shows why weak passwords fail
- **Typical Results**: 60-90% for weak passwords, <5% for strong passwords

#### Attack Speed
- **Attempts/Second**: How fast the simulation tries passwords
- **Algorithm Impact**: Fast algorithms (SHA256) vs slow (bcrypt, Argon2)
- **Threading Effect**: Multi-threading can increase speed significantly

#### Time to Crack
- **Weak Passwords**: Usually cracked in seconds
- **Strong Passwords**: May take years with proper algorithms
- **Educational Insight**: Demonstrates exponential time growth with complexity

### Security Insights

#### Password Strength Factors
1. **Length**: Longer passwords exponentially harder to crack
2. **Complexity**: Mixed case, numbers, symbols increase difficulty
3. **Uniqueness**: Avoid common words and patterns
4. **Entropy**: Randomness makes prediction impossible

#### Algorithm Security Levels

| Algorithm | Security Level | Attack Speed | Educational Notes |
|-----------|---------------|--------------|-------------------|
| SHA256 | Very Low | Very Fast | Legacy, educational baseline only |
| PBKDF2 | Medium | Moderate | Industry standard, configurable iterations |
| bcrypt | High | Slow | Adaptive cost, widely supported |
| Argon2 | Maximum | Very Slow | Modern standard, memory-hard |

---

## 🛡️ Wi-Fi Security Best Practices

### Network Configuration

#### Essential Settings
- **Use WPA3**: Latest security protocol (WPA2 if WPA3 unavailable)
- **Strong Passphrase**: Minimum 15 characters with complexity
- **Unique SSID**: Avoid personal information in network names
- **Firmware Updates**: Keep router firmware current
- **Guest Networks**: Isolate visitor access from main network

#### Advanced Protection
- **Network Segmentation**: Separate IoT devices from main network
- **MAC Filtering**: Allow only known devices (additional layer)
- **Disable WPS**: WPS has known vulnerabilities
- **Reduce Range**: Lower transmission power to limit physical access
- **Monitor Logs**: Check for unauthorized access attempts

### Password Creation Guidelines

#### Strong Passphrase Examples
```
✅ Good: PurpleTiger$Dances@Midnight2024!
✅ Good: Coffee#Mountain%Trail*Sunrise
✅ Good: Library_Books&Reading+Knowledge

❌ Bad: password123
❌ Bad: wifi2024
❌ Bad: johnsonfamily
❌ Bad: 12345678
```

#### Creation Strategy
1. **Use Passphrases**: 4+ random words with modifications
2. **Add Complexity**: Mix case, numbers, symbols
3. **Make It Memorable**: Use personal but non-obvious associations
4. **Avoid Patterns**: No keyboard walks, dates, or common sequences
5. **Unique Per Network**: Never reuse Wi-Fi passwords

### Regular Security Maintenance

#### Monthly Tasks
- Check for firmware updates
- Review connected devices list
- Change passwords if security concerns arise
- Monitor network performance for anomalies

#### Annual Tasks
- Update to latest security protocols
- Review and update all network passwords
- Assess network security against current threats
- Consider hardware upgrades for better security

---

## 🔍 Technical Deep Dive

### Dictionary Attack Mechanics

#### Attack Process
1. **Dictionary Preparation**: Load word lists with common passwords
2. **Variation Generation**: Apply common transformations (leet speak, years, etc.)
3. **Hash Computation**: Calculate hashes for each password attempt
4. **Comparison**: Match computed hashes against target database
5. **Success Reporting**: Identify cracked passwords and statistics

#### Common Dictionary Sources
- **RockYou**: Famous breach database (common passwords)
- **SecLists**: Curated password collections
- **Custom Lists**: Organization-specific terms and patterns
- **Generated Variations**: Common substitutions and additions

#### Attack Optimizations
- **Multi-threading**: Parallel processing for speed
- **GPU Acceleration**: Hardware-accelerated hash computation
- **Rainbow Tables**: Pre-computed hash databases (countered by salting)
- **Rule-based Transformations**: Systematic password variations

### Hashing Algorithm Security

#### Why Plain Hashes Fail
```python
# INSECURE - Never use in production
def bad_hash(password):
    return hashlib.sha256(password.encode()).hexdigest()

# SECURE - Modern approach
def secure_hash(password, salt):
    return bcrypt.hashpw(password.encode(), salt)
```

#### Salt Importance
- **Prevents Rainbow Tables**: Unique salt breaks pre-computed attacks
- **Forces Individual Cracking**: Each password must be cracked separately
- **Storage Requirements**: Minimal overhead for massive security gain

#### Algorithm Comparison

##### PBKDF2 (Password-Based Key Derivation Function 2)
- **Standard**: NIST approved, widely supported
- **Configurable**: Iteration count adjustable for security/performance
- **CPU-intensive**: Computationally expensive but not memory-hard

##### bcrypt
- **Adaptive**: Cost factor increases with hardware improvements
- **Widely Supported**: Available in most programming languages
- **Proven**: Decades of production use and security analysis

##### Argon2 (Winner of Password Hashing Competition)
- **Modern**: Latest standard with advanced features
- **Memory-hard**: Requires significant RAM, limiting parallel attacks
- **Configurable**: Time, memory, and parallelism parameters

### Attack Mitigation Strategies

#### Rate Limiting
- **Attempt Restrictions**: Limit password attempts per time period
- **Exponential Backoff**: Increasing delays between attempts
- **Account Lockout**: Temporary suspension after failed attempts
- **IP-based Limits**: Restrict by source IP address

#### Network-level Protection
- **Intrusion Detection**: Monitor for attack patterns
- **Geo-blocking**: Restrict by geographic location
- **Time-based Access**: Limit authentication windows
- **Certificate-based Auth**: Stronger than password-only systems

---

## 🎓 Educational Exercises

### Beginner Level

#### Exercise 1: Password Strength Testing
1. Run simulation with different password types
2. Compare success rates for weak vs strong passwords
3. Document which passwords were cracked and why

#### Exercise 2: Algorithm Impact
1. Test same passwords with different algorithms
2. Measure time differences for successful attacks
3. Understand why some algorithms are more secure

### Intermediate Level

#### Exercise 3: Dictionary Analysis
1. Examine the provided dictionary file
2. Add custom words relevant to your environment
3. Test how custom dictionaries affect success rates

#### Exercise 4: Threading Performance
1. Run attacks with different thread counts
2. Analyze speed improvements and diminishing returns
3. Understand parallel processing in attacks

### Advanced Level

#### Exercise 5: Custom Algorithm Implementation
1. Research additional hashing algorithms
2. Implement a new algorithm in the simulation
3. Compare security and performance characteristics

#### Exercise 6: Defense Strategy Design
1. Design a comprehensive Wi-Fi security policy
2. Test password requirements against simulation
3. Create training materials for users

---

## 📚 Additional Learning Resources

### Cybersecurity Fundamentals
- **OWASP Top 10**: Common web application security risks
- **NIST Cybersecurity Framework**: Comprehensive security guidelines
- **SANS Institute**: Professional cybersecurity training and certifications

### Wi-Fi Security Standards
- **WPA3 Specification**: Latest Wi-Fi security protocol details
- **IEEE 802.11 Standards**: Wireless networking specifications
- **Wi-Fi Alliance**: Industry security recommendations and certifications

### Password Security Research
- **Password Research**: Academic studies on password security
- **Breach Databases**: Analysis of real-world password patterns
- **Security Conferences**: Latest research presentations and papers

### Ethical Hacking
- **Certified Ethical Hacker (CEH)**: Professional certification program
- **Bug Bounty Programs**: Legal vulnerability disclosure platforms
- **Responsible Disclosure**: Ethical security research guidelines

---

## 🔧 Troubleshooting

### Common Issues

#### Import Errors
```bash
# Solution: Install missing dependencies
pip install -r requirements.txt --upgrade
```

#### Performance Issues
- **Reduce user count**: Start with smaller simulations
- **Lower thread count**: Reduce parallel processing
- **Simplify dictionary**: Use smaller word lists initially

#### Memory Errors
- **Close other applications**: Free up system memory
- **Reduce simulation size**: Process fewer users at once
- **Use 64-bit Python**: Ensure adequate memory addressing

### Performance Optimization

#### Speed Improvements
- **Multi-threading**: Utilize multiple CPU cores
- **Efficient algorithms**: Choose optimal hashing methods
- **Memory management**: Process data in batches

#### Resource Management
- **Monitor system resources**: Track CPU and memory usage
- **Batch processing**: Handle large datasets efficiently
- **Cleanup routines**: Properly release system resources

---

## 🤝 Contributing

### Code Contributions
- **Follow security best practices**: Never introduce vulnerabilities
- **Maintain educational focus**: Keep content appropriate for learning
- **Add comprehensive documentation**: Explain all security concepts
- **Test thoroughly**: Ensure no real network targeting capabilities

### Documentation Improvements
- **Clarify security concepts**: Make technical content accessible
- **Add examples**: Provide practical use cases
- **Update best practices**: Keep current with security standards
- **Translate content**: Make materials available in multiple languages

### Educational Content
- **Create exercises**: Develop hands-on learning activities
- **Add visualizations**: Create diagrams and charts
- **Develop assessments**: Create quizzes and tests
- **Build tutorials**: Step-by-step learning guides

---

## 📄 License and Legal

### Educational Use License
This project is provided for educational purposes only. Users must:
- Comply with all applicable laws and regulations
- Use knowledge responsibly and ethically
- Respect intellectual property rights
- Follow institutional policies and guidelines

### Liability Disclaimer
The authors and contributors are not responsible for:
- Misuse of educational materials
- Legal violations by users
- Security incidents resulting from improper application
- Damages arising from educational use

### Ethical Commitment
This project commits to:
- Promoting cybersecurity education and awareness
- Encouraging responsible security research
- Supporting ethical hacking practices
- Contributing to a safer digital environment

---

## 📞 Support and Contact

### Educational Support
For questions about cybersecurity education, ethical hacking training, or responsible security research practices, consult:
- Academic institutions with cybersecurity programs
- Professional cybersecurity organizations
- Ethical hacking certification bodies
- Legal counsel for compliance questions

### Technical Issues
For technical problems with the simulation:
1. Check the troubleshooting section above
2. Review system requirements and dependencies
3. Consult educational technology support resources
4. Seek help from cybersecurity education communities

---

## 🎓 Final Educational Message

**Cybersecurity is everyone's responsibility.** The knowledge gained from this simulation should be used to:

- **Protect systems and networks** from unauthorized access
- **Educate others** about security best practices
- **Report vulnerabilities** through proper channels
- **Contribute positively** to the cybersecurity community
- **Promote ethical behavior** in all security activities

Remember: **With great knowledge comes great responsibility.** Use your understanding of security concepts to make the digital world safer for everyone.

**Stay ethical, stay legal, stay secure.** 🛡️