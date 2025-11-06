# Educational Wi-Fi Dictionary Attack Simulation - Utilities
# This is an educational tool for cybersecurity learning only

import hashlib
import secrets
import time
import json
import csv
import os
import sys
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Tuple, Optional

# Third-party imports
try:
    import bcrypt
    import argon2
    from argon2 import PasswordHasher
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns
    from tqdm import tqdm
    import colorama
    from tabulate import tabulate
except ImportError as e:
    print(f"Missing required dependency: {e}")
    print("Please install requirements: pip install -r requirements.txt")
    sys.exit(1)

# Initialize colorama for cross-platform colored output
colorama.init()

class HashingAlgorithm:
    """Enum-like class for hashing algorithms"""
    PBKDF2 = "pbkdf2"
    BCRYPT = "bcrypt"
    ARGON2 = "argon2"
    SHA256 = "sha256"  # Fast hash for comparison

class EducationalWiFiCrackSim:
    """
    Educational Wi-Fi Dictionary Attack Simulation
    
    This is a safe, offline simulation for learning cybersecurity concepts.
    NO REAL NETWORKS ARE TARGETED - only synthetic data is used.
    """
    
    def __init__(self):
        self.algorithms = {
            HashingAlgorithm.PBKDF2: self._pbkdf2_hash,
            HashingAlgorithm.BCRYPT: self._bcrypt_hash,
            HashingAlgorithm.ARGON2: self._argon2_hash,
            HashingAlgorithm.SHA256: self._sha256_hash
        }
        
        self.verifiers = {
            HashingAlgorithm.PBKDF2: self._pbkdf2_verify,
            HashingAlgorithm.BCRYPT: self._bcrypt_verify,
            HashingAlgorithm.ARGON2: self._argon2_verify,
            HashingAlgorithm.SHA256: self._sha256_verify
        }
        
        # Initialize Argon2 password hasher
        self.argon2_ph = PasswordHasher(
            time_cost=2,
            memory_cost=65536,
            parallelism=1,
            hash_len=32,
            salt_len=16
        )
    
    def generate_salt(self, length: int = 16) -> str:
        """Generate a cryptographically secure salt"""
        return secrets.token_hex(length)
    
    def _pbkdf2_hash(self, password: str, salt: str, iterations: int = 100000) -> str:
        """PBKDF2 hashing with configurable iterations"""
        password_bytes = password.encode('utf-8')
        salt_bytes = salt.encode('utf-8')
        
        derived_key = hashlib.pbkdf2_hmac(
            'sha256', 
            password_bytes, 
            salt_bytes, 
            iterations,
            dklen=32
        )
        
        return f"pbkdf2_sha256${iterations}${salt}${derived_key.hex()}"
    
    def _pbkdf2_verify(self, password: str, hash_string: str) -> bool:
        """Verify password against PBKDF2 hash"""
        try:
            parts = hash_string.split('$')
            if len(parts) != 4:
                return False
            
            algorithm, iterations, salt, expected_hash = parts
            iterations = int(iterations)
            
            password_bytes = password.encode('utf-8')
            salt_bytes = salt.encode('utf-8')
            
            derived_key = hashlib.pbkdf2_hmac(
                'sha256',
                password_bytes,
                salt_bytes,
                iterations,
                dklen=32
            )
            
            return derived_key.hex() == expected_hash
        except Exception:
            return False
    
    def _bcrypt_hash(self, password: str, salt: str = None, rounds: int = 12) -> str:
        """Bcrypt hashing with configurable rounds"""
        if salt is None:
            salt = bcrypt.gensalt(rounds=rounds)
        else:
            salt = salt.encode('utf-8')
        
        password_bytes = password.encode('utf-8')
        hash_bytes = bcrypt.hashpw(password_bytes, salt)
        return hash_bytes.decode('utf-8')
    
    def _bcrypt_verify(self, password: str, hash_string: str) -> bool:
        """Verify password against bcrypt hash"""
        try:
            password_bytes = password.encode('utf-8')
            hash_bytes = hash_string.encode('utf-8')
            return bcrypt.checkpw(password_bytes, hash_bytes)
        except Exception:
            return False
    
    def _argon2_hash(self, password: str, salt: str = None) -> str:
        """Argon2 hashing"""
        try:
            return self.argon2_ph.hash(password)
        except Exception as e:
            # Fallback to basic argon2 if custom salt needed
            if salt:
                return f"argon2${salt}${hashlib.sha256((password + salt).encode()).hexdigest()}"
            return self.argon2_ph.hash(password)
    
    def _argon2_verify(self, password: str, hash_string: str) -> bool:
        """Verify password against Argon2 hash"""
        try:
            if hash_string.startswith('$argon2'):
                self.argon2_ph.verify(hash_string, password)
                return True
            else:
                # Fallback verification
                parts = hash_string.split('$')
                if len(parts) >= 3 and parts[0] == 'argon2':
                    salt = parts[1]
                    expected_hash = parts[2]
                    actual_hash = hashlib.sha256((password + salt).encode()).hexdigest()
                    return actual_hash == expected_hash
            return False
        except Exception:
            return False
    
    def _sha256_hash(self, password: str, salt: str) -> str:
        """Fast SHA256 hashing (for educational comparison only)"""
        password_salt = password + salt
        return hashlib.sha256(password_salt.encode('utf-8')).hexdigest()
    
    def _sha256_verify(self, password: str, hash_string: str) -> bool:
        """Verify password against SHA256 hash"""
        # For SHA256, we need to know the salt used
        # This is a simplified version for educational purposes
        return False  # This would need the original salt to verify
    
    def hash_password(self, password: str, algorithm: str, salt: str = None, **kwargs) -> str:
        """Hash password with specified algorithm"""
        if algorithm not in self.algorithms:
            raise ValueError(f"Unsupported algorithm: {algorithm}")
        
        if salt is None:
            salt = self.generate_salt()
        
        return self.algorithms[algorithm](password, salt, **kwargs)
    
    def verify_password(self, password: str, hash_string: str, algorithm: str) -> bool:
        """Verify password against hash"""
        if algorithm not in self.verifiers:
            return False
        
        return self.verifiers[algorithm](password, hash_string)
    
    def generate_synthetic_users(self, count: int = 100, algorithm: str = HashingAlgorithm.PBKDF2) -> List[Dict]:
        """Generate synthetic users with hashed passwords for simulation"""
        # Common weak passwords for educational demonstration
        weak_passwords = [
            "password", "123456", "12345678", "qwerty", "abc123",
            "password123", "admin", "letmein", "welcome", "monkey",
            "1234567890", "iloveyou", "football", "baseball", "dragon",
            "sunshine", "master", "shadow", "ashley", "superman"
        ]
        
        # Stronger passwords for comparison
        strong_passwords = [
            "Tr0ub4dor&3", "correct horse battery staple", "MyS3cur3P@ssw0rd!",
            "Complex1ty!sK3y", "L0ng&Str0ngP@ss", "Unbr34k4bl3&Secur3"
        ]
        
        users = []
        
        for i in range(count):
            username = f"user_{i+1:03d}"
            
            # Mix of weak and strong passwords
            if i < count * 0.7:  # 70% weak passwords
                password = secrets.choice(weak_passwords)
            else:  # 30% strong passwords
                password = secrets.choice(strong_passwords)
            
            # Generate salt and hash
            salt = self.generate_salt()
            
            # Use different parameters based on algorithm
            if algorithm == HashingAlgorithm.PBKDF2:
                iterations = 100000 if i % 2 == 0 else 200000  # Vary iterations
                password_hash = self.hash_password(password, algorithm, salt, iterations=iterations)
            elif algorithm == HashingAlgorithm.BCRYPT:
                rounds = 12 if i % 2 == 0 else 14
                password_hash = self.hash_password(password, algorithm, salt, rounds=rounds)
            else:
                password_hash = self.hash_password(password, algorithm, salt)
            
            users.append({
                'username': username,
                'password_hash': password_hash,
                'algorithm': algorithm,
                'salt': salt,
                'original_password': password,  # For educational verification
                'strength': 'weak' if password in weak_passwords else 'strong'
            })
        
        return users
    
    def save_users_to_csv(self, users: List[Dict], filename: str):
        """Save synthetic users to CSV file"""
        with open(filename, 'w', newline='') as csvfile:
            fieldnames = ['username', 'password_hash', 'algorithm', 'salt', 'strength']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            for user in users:
                # Don't save original password to CSV
                user_data = {k: v for k, v in user.items() if k != 'original_password'}
                writer.writerow(user_data)
    
    def load_dictionary(self, filename: str) -> List[str]:
        """Load dictionary file"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                return [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            print(f"Dictionary file {filename} not found. Creating sample dictionary...")
            return self._create_sample_dictionary(filename)
    
    def _create_sample_dictionary(self, filename: str) -> List[str]:
        """Create a sample dictionary for educational purposes"""
        sample_words = [
            "password", "123456", "12345678", "qwerty", "abc123", "password123",
            "admin", "letmein", "welcome", "monkey", "1234567890", "iloveyou",
            "football", "baseball", "dragon", "sunshine", "master", "shadow",
            "ashley", "superman", "michael", "jesus", "ninja", "mustang",
            "computer", "whatever", "princess", "starwars", "batman", "trustno1",
            "summer", "charlie", "robert", "matthew", "daniel", "andrew",
            "joshua", "michelle", "jessica", "amanda", "david", "richard",
            "jennifer", "thomas", "joseph", "christopher", "brian", "william",
            "ashley", "nicole", "kevin", "jason", "matthew", "gary",
            "trouble", "secure", "security", "network", "wireless", "wifi",
            "router", "administrator", "default", "guest", "user", "test"
        ]
        
        with open(filename, 'w', encoding='utf-8') as f:
            for word in sample_words:
                f.write(word + '\n')
        
        return sample_words
    
    def dictionary_attack_single_thread(self, users: List[Dict], dictionary: List[str], 
                                      algorithm: str = None) -> Dict:
        """Perform dictionary attack (single-threaded) - EDUCATIONAL ONLY"""
        results = {
            'cracked_users': [],
            'total_attempts': 0,
            'start_time': time.time(),
            'end_time': None,
            'algorithm': algorithm or 'mixed'
        }
        
        print(f"\n{colorama.Fore.YELLOW}🎓 EDUCATIONAL SIMULATION: Dictionary Attack (Single-threaded){colorama.Style.RESET_ALL}")
        print(f"{colorama.Fore.CYAN}Target users: {len(users)} | Dictionary size: {len(dictionary)}{colorama.Style.RESET_ALL}")
        print(f"{colorama.Fore.RED}⚠️  This is an OFFLINE SIMULATION for learning only!{colorama.Style.RESET_ALL}\n")
        
        # Progress bar
        pbar = tqdm(total=len(users) * len(dictionary), unit='attempts', desc='Cracking passwords')
        
        for user in users:
            user_cracked = False
            user_algorithm = algorithm or user.get('algorithm', HashingAlgorithm.PBKDF2)
            
            for word in dictionary:
                results['total_attempts'] += 1
                
                # Try the word as-is
                if self.verify_password(word, user['password_hash'], user_algorithm):
                    results['cracked_users'].append({
                        'username': user['username'],
                        'password': word,
                        'algorithm': user_algorithm,
                        'attempts': results['total_attempts'],
                        'strength': user.get('strength', 'unknown')
                    })
                    user_cracked = True
                    break
                
                # Try common variations
                variations = [
                    word.lower(),
                    word.upper(),
                    word.capitalize(),
                    word + '123',
                    word + '1',
                    '123' + word,
                    word + '!',
                    '!' + word
                ]
                
                for variation in variations[1:]:  # Skip first (already tried)
                    results['total_attempts'] += 1
                    if self.verify_password(variation, user['password_hash'], user_algorithm):
                        results['cracked_users'].append({
                            'username': user['username'],
                            'password': variation,
                            'algorithm': user_algorithm,
                            'attempts': results['total_attempts'],
                            'strength': user.get('strength', 'unknown')
                        })
                        user_cracked = True
                        break
                
                if user_cracked:
                    break
                
                pbar.update(len(variations))
        
        pbar.close()
        results['end_time'] = time.time()
        
        return results
    
    def dictionary_attack_multi_thread(self, users: List[Dict], dictionary: List[str], 
                                     max_workers: int = 4, algorithm: str = None) -> Dict:
        """Perform dictionary attack (multi-threaded) - EDUCATIONAL ONLY"""
        results = {
            'cracked_users': [],
            'total_attempts': 0,
            'start_time': time.time(),
            'end_time': None,
            'algorithm': algorithm or 'mixed'
        }
        
        print(f"\n{colorama.Fore.YELLOW}🎓 EDUCATIONAL SIMULATION: Dictionary Attack (Multi-threaded){colorama.Style.RESET_ALL}")
        print(f"{colorama.Fore.CYAN}Target users: {len(users)} | Dictionary size: {len(dictionary)} | Workers: {max_workers}{colorama.Style.RESET_ALL}")
        print(f"{colorama.Fore.RED}⚠️  This is an OFFLINE SIMULATION for learning only!{colorama.Style.RESET_ALL}\n")
        
        # Thread-safe results storage
        cracked_users = []
        attempts_counter = {'value': 0}
        
        def crack_user(user):
            """Crack a single user's password"""
            user_algorithm = algorithm or user.get('algorithm', HashingAlgorithm.PBKDF2)
            local_attempts = 0
            
            for word in dictionary:
                local_attempts += 1
                
                # Try the word as-is
                if self.verify_password(word, user['password_hash'], user_algorithm):
                    return {
                        'username': user['username'],
                        'password': word,
                        'algorithm': user_algorithm,
                        'attempts': local_attempts,
                        'strength': user.get('strength', 'unknown')
                    }
                
                # Try common variations
                variations = [
                    word.lower(),
                    word.upper(),
                    word.capitalize(),
                    word + '123',
                    word + '1',
                    '123' + word,
                    word + '!',
                    '!' + word
                ]
                
                for variation in variations[1:]:
                    local_attempts += 1
                    if self.verify_password(variation, user['password_hash'], user_algorithm):
                        return {
                            'username': user['username'],
                            'password': variation,
                            'algorithm': user_algorithm,
                            'attempts': local_attempts,
                            'strength': user.get('strength', 'unknown')
                        }
            
            return None
        
        # Progress bar
        pbar = tqdm(total=len(users), unit='users', desc='Cracking passwords')
        
        # Use ThreadPoolExecutor for parallel processing
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            # Submit all user cracking tasks
            future_to_user = {executor.submit(crack_user, user): user for user in users}
            
            # Process completed tasks
            for future in as_completed(future_to_user):
                result = future.result()
                if result:
                    cracked_users.append(result)
                
                # Update attempts counter
                attempts_counter['value'] += len(dictionary) * 8  # Approximate attempts per user
                pbar.update(1)
        
        pbar.close()
        
        results['cracked_users'] = cracked_users
        results['total_attempts'] = attempts_counter['value']
        results['end_time'] = time.time()
        
        return results
    
    def print_attack_summary(self, results: Dict, users: List[Dict]):
        """Print educational summary of the attack simulation"""
        duration = results['end_time'] - results['start_time']
        success_rate = len(results['cracked_users']) / len(users) * 100
        attempts_per_second = results['total_attempts'] / duration if duration > 0 else 0
        
        print(f"\n{colorama.Fore.GREEN}📊 ATTACK SIMULATION SUMMARY{colorama.Style.RESET_ALL}")
        print("=" * 60)
        print(f"Total users: {len(users)}")
        print(f"Cracked passwords: {len(results['cracked_users'])}")
        print(f"Success rate: {success_rate:.1f}%")
        print(f"Total attempts: {results['total_attempts']:,}")
        print(f"Time taken: {duration:.2f} seconds")
        print(f"Attempts per second: {attempts_per_second:.0f}")
        print(f"Algorithm used: {results['algorithm']}")
        
        if results['cracked_users']:
            print(f"\n{colorama.Fore.YELLOW}🚨 CRACKED PASSWORDS (Educational Demo):{colorama.Style.RESET_ALL}")
            
            # Group by strength
            weak_cracked = [u for u in results['cracked_users'] if u['strength'] == 'weak']
            strong_cracked = [u for u in results['cracked_users'] if u['strength'] == 'strong']
            
            if weak_cracked:
                print(f"\nWeak passwords cracked ({len(weak_cracked)}):")
                for user in weak_cracked[:5]:  # Show first 5
                    print(f"  {user['username']}: {user['password']} ({user['algorithm']})")
                if len(weak_cracked) > 5:
                    print(f"  ... and {len(weak_cracked) - 5} more weak passwords")
            
            if strong_cracked:
                print(f"\nStrong passwords cracked ({len(strong_cracked)}):")
                for user in strong_cracked[:3]:  # Show first 3
                    print(f"  {user['username']}: {user['password']} ({user['algorithm']})")
                if len(strong_cracked) > 3:
                    print(f"  ... and {len(strong_cracked) - 3} more strong passwords")
        
        # Educational insights
        print(f"\n{colorama.Fore.BLUE}🎓 EDUCATIONAL INSIGHTS:{colorama.Style.RESET_ALL}")
        print("• Weak passwords are easily cracked by dictionary attacks")
        print("• Strong passwords with complexity resist dictionary attacks")
        print("• Slow hashing algorithms (bcrypt, Argon2, PBKDF2) reduce attack speed")
        print("• Salting prevents rainbow table attacks")
        print("• Multi-threading can speed up attacks but is still limited by algorithm complexity")
        
        print(f"\n{colorama.Fore.RED}🛡️  DEFENSIVE RECOMMENDATIONS:{colorama.Style.RESET_ALL}")
        print("• Use long, complex passphrases (12+ characters)")
        print("• Include uppercase, lowercase, numbers, and symbols")
        print("• Use unique passwords for different accounts")
        print("• Enable WPA3 security on Wi-Fi networks")
        print("• Implement account lockout and rate limiting")
        print("• Use password managers for strong, unique passwords")

def main():
    """Main function for educational demonstration"""
    print(f"{colorama.Fore.GREEN}🎓 Educational Wi-Fi Dictionary Attack Simulation{colorama.Style.RESET_ALL}")
    print(f"{colorama.Fore.RED}⚠️  FOR CYBERSECURITY EDUCATION ONLY - NO REAL NETWORKS TARGETED{colorama.Style.RESET_ALL}\n")
    
    sim = EducationalWiFiCrackSim()
    
    # Generate synthetic users
    print("Generating synthetic user database...")
    users = sim.generate_synthetic_users(count=50, algorithm=HashingAlgorithm.PBKDF2)
    sim.save_users_to_csv(users, 'synthetic_users.csv')
    print(f"Created {len(users)} synthetic users")
    
    # Load dictionary
    print("Loading dictionary...")
    dictionary = sim.load_dictionary('small_dict.txt')
    print(f"Loaded {len(dictionary)} dictionary words")
    
    # Run single-threaded attack
    print("\n" + "="*60)
    results_single = sim.dictionary_attack_single_thread(users, dictionary, HashingAlgorithm.PBKDF2)
    sim.print_attack_summary(results_single, users)
    
    # Run multi-threaded attack for comparison
    print("\n" + "="*60)
    results_multi = sim.dictionary_attack_multi_thread(users, dictionary, max_workers=4, algorithm=HashingAlgorithm.PBKDF2)
    sim.print_attack_summary(results_multi, users)
    
    # Save results for analysis
    with open('attack_results.json', 'w') as f:
        json.dump({
            'single_threaded': results_single,
            'multi_threaded': results_multi,
            'timestamp': datetime.now().isoformat()
        }, f, indent=2)
    
    print(f"\n{colorama.Fore.GREEN}✅ Simulation complete! Results saved to attack_results.json{colorama.Style.RESET_ALL}")
    print(f"{colorama.Fore.BLUE}📚 Remember: This was an educational simulation only!{colorama.Style.RESET_ALL}")

if __name__ == "__main__":
    main()