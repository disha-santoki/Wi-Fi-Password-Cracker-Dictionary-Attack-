#!/usr/bin/env python3
"""
Educational Wi-Fi Dictionary Attack Simulation
=============================================

This is a safe, offline simulation for learning cybersecurity concepts.
NO REAL NETWORKS ARE TARGETED - only synthetic data is used.

🎓 EDUCATIONAL PURPOSES ONLY - ETHICAL CYBERSECURITY TRAINING
⚠️  ATTACKING REAL NETWORKS WITHOUT PERMISSION IS ILLEGAL AND UNETHICAL

Author: Educational Cybersecurity Simulation
Version: 1.0
License: Educational Use Only
"""

import argparse
import json
import sys
import os
from datetime import datetime
from typing import List, Dict, Optional

# Import our educational simulation utilities
from utils import EducationalWiFiCrackSim, HashingAlgorithm

def create_sample_data():
    """Create sample synthetic data for educational demonstration"""
    sim = EducationalWiFiCrackSim()
    
    print("🎓 Creating educational synthetic data...")
    
    # Generate synthetic users with different algorithms
    algorithms = [HashingAlgorithm.PBKDF2, HashingAlgorithm.BCRYPT, HashingAlgorithm.ARGON2]
    all_users = []
    
    for i, algorithm in enumerate(algorithms):
        users = sim.generate_synthetic_users(count=30, algorithm=algorithm)
        all_users.extend(users)
    
    # Save to CSV
    sim.save_users_to_csv(all_users, 'synthetic_users.csv')
    print(f"✅ Created {len(all_users)} synthetic users in synthetic_users.csv")
    
    # Create dictionary
    dictionary = sim.load_dictionary('small_dict.txt')
    print(f"✅ Created dictionary with {len(dictionary)} words in small_dict.txt")
    
    return all_users, dictionary

def run_algorithm_comparison(users: List[Dict], dictionary: List[str]):
    """Compare different hashing algorithms against dictionary attacks"""
    sim = EducationalWiFiCrackSim()
    
    print(f"\n{colorama.Fore.BLUE}🔬 ALGORITHM SECURITY COMPARISON{colorama.Style.RESET_ALL}")
    print("=" * 70)
    
    algorithms = [
        (HashingAlgorithm.SHA256, "Fast (Insecure)"),
        (HashingAlgorithm.PBKDF2, "Medium Security"),
        (HashingAlgorithm.BCRYPT, "High Security"),
        (HashingAlgorithm.ARGON2, "Maximum Security")
    ]
    
    comparison_results = {}
    
    for algorithm, description in algorithms:
        print(f"\n📊 Testing {algorithm.upper()} ({description})...")
        
        # Generate users with this algorithm
        test_users = sim.generate_synthetic_users(count=20, algorithm=algorithm)
        
        # Run attack
        results = sim.dictionary_attack_single_thread(test_users, dictionary, algorithm)
        
        comparison_results[algorithm] = {
            'results': results,
            'description': description,
            'cracked_count': len(results['cracked_users']),
            'total_users': len(test_users),
            'time_taken': results['end_time'] - results['start_time'],
            'attempts_per_second': results['total_attempts'] / (results['end_time'] - results['start_time']) if (results['end_time'] - results['start_time']) > 0 else 0
        }
        
        # Print brief summary
        success_rate = len(results['cracked_users']) / len(test_users) * 100
        print(f"   Success rate: {success_rate:.1f}%")
        print(f"   Time taken: {comparison_results[algorithm]['time_taken']:.2f}s")
        print(f"   Speed: {comparison_results[algorithm]['attempts_per_second']:.0f} attempts/sec")
    
    return comparison_results

def demonstrate_defenses():
    """Demonstrate various defensive techniques"""
    sim = EducationalWiFiCrackSim()
    
    print(f"\n{colorama.Fore.GREEN}🛡️  DEFENSIVE TECHNIQUES DEMONSTRATION{colorama.Style.RESET_ALL}")
    print("=" * 70)
    
    # Demonstrate password complexity impact
    print(f"\n🔐 Password Complexity Analysis:")
    
    # Create users with different password strengths
    weak_users = []
    strong_users = []
    
    weak_passwords = ["password", "123456", "qwerty", "admin"]
    strong_passwords = [
        "MyS3cur3P@ssw0rd!IsL0ng",
        "Correct-Horse-Battery-Staple-2024!",
        "I-Love-CyberSecurity-And-WiFi#",
        "This-Is-A-Very-Long-And-Complex-Passphrase123!"
    ]
    
    for i, password in enumerate(weak_passwords):
        salt = sim.generate_salt()
        hash_result = sim.hash_password(password, HashingAlgorithm.PBKDF2, salt, iterations=100000)
        weak_users.append({
            'username': f'weak_user_{i+1}',
            'password_hash': hash_result,
            'algorithm': HashingAlgorithm.PBKDF2,
            'strength': 'weak'
        })
    
    for i, password in enumerate(strong_passwords):
        salt = sim.generate_salt()
        hash_result = sim.hash_password(password, HashingAlgorithm.PBKDF2, salt, iterations=100000)
        strong_users.append({
            'username': f'strong_user_{i+1}',
            'password_hash': hash_result,
            'algorithm': HashingAlgorithm.PBKDF2,
            'strength': 'strong'
        })
    
    # Test both groups
    dictionary = sim.load_dictionary('small_dict.txt')
    
    print("Testing weak passwords...")
    weak_results = sim.dictionary_attack_single_thread(weak_users, dictionary, HashingAlgorithm.PBKDF2)
    weak_success = len(weak_results['cracked_users']) / len(weak_users) * 100
    
    print("Testing strong passwords...")
    strong_results = sim.dictionary_attack_single_thread(strong_users, dictionary, HashingAlgorithm.PBKDF2)
    strong_success = len(strong_results['cracked_users']) / len(strong_users) * 100
    
    print(f"\n📊 Results:")
    print(f"   Weak passwords cracked: {weak_success:.1f}%")
    print(f"   Strong passwords cracked: {strong_success:.1f}%")
    print(f"   Dictionary size needed for strong passwords: MUCH LARGER")
    
    # Demonstrate salting
    print(f"\n🧂 Salting Demonstration:")
    password = "test123"
    salt1 = sim.generate_salt()
    salt2 = sim.generate_salt()
    
    hash1 = sim.hash_password(password, HashingAlgorithm.SHA256, salt1)
    hash2 = sim.hash_password(password, HashingAlgorithm.SHA256, salt2)
    
    print(f"   Same password: {password}")
    print(f"   With salt 1: {hash1[:20]}...")
    print(f"   With salt 2: {hash2[:20]}...")
    print(f"   Result: Different hashes prevent rainbow table attacks!")

def save_educational_report(results_data: Dict, comparison_data: Dict):
    """Save comprehensive educational report"""
    report = {
        'timestamp': datetime.now().isoformat(),
        'educational_purpose': 'Cybersecurity training and awareness',
        'simulation_type': 'Offline dictionary attack simulation',
        'ethical_disclaimer': 'This simulation uses only synthetic data for educational purposes',
        
        'key_findings': {
            'weak_passwords_vulnerable': 'Dictionary attacks easily crack simple passwords',
            'strong_passwords_resistant': 'Complex passphrases resist dictionary attacks',
            'hashing_algorithms_matter': 'Slow algorithms (bcrypt, Argon2) significantly reduce attack speed',
            'salting_prevents_rainbow_tables': 'Unique salts prevent precomputed hash attacks',
            'multi_threading_impact': 'Parallel processing speeds up attacks but is limited by algorithm complexity'
        },
        
        'defensive_recommendations': [
            'Use WPA3 security protocols for Wi-Fi networks',
            'Implement long, complex passphrases (12+ characters)',
            'Use unique passwords for different accounts',
            'Enable account lockout and rate limiting',
            'Regularly update router firmware',
            'Use password managers for strong, unique passwords',
            'Implement network segmentation and monitoring'
        ],
        
        'technical_insights': {
            'dictionary_attack_results': results_data,
            'algorithm_comparison': comparison_data
        }
    }
    
    with open('educational_report.json', 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"\n✅ Educational report saved to educational_report.json")

def main():
    """Main educational simulation orchestrator"""
    parser = argparse.ArgumentParser(
        description='🎓 Educational Wi-Fi Dictionary Attack Simulation',
        epilog='⚠️  FOR EDUCATIONAL PURPOSES ONLY - NO REAL NETWORKS TARGETED',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument(
        '--mode', 
        choices=['demo', 'comparison', 'defenses', 'full'],
        default='demo',
        help='Simulation mode: demo (basic), comparison (algorithms), defenses (techniques), full (comprehensive)'
    )
    
    parser.add_argument(
        '--users', 
        type=int, 
        default=50,
        help='Number of synthetic users to generate (default: 50)'
    )
    
    parser.add_argument(
        '--algorithm',
        choices=['pbkdf2', 'bcrypt', 'argon2', 'sha256'],
        default='pbkdf2',
        help='Hashing algorithm to use (default: pbkdf2)'
    )
    
    parser.add_argument(
        '--threads',
        type=int,
        default=4,
        help='Number of threads for multi-threaded attacks (default: 4)'
    )
    
    parser.add_argument(
        '--output',
        default='simulation_results.json',
        help='Output file for results (default: simulation_results.json)'
    )
    
    parser.add_argument(
        '--create-data',
        action='store_true',
        help='Create sample synthetic data and exit'
    )
    
    args = parser.parse_args()
    
    # Print educational banner
    print(f"{colorama.Fore.GREEN}{'='*70}")
    print(f"🎓 EDUCATIONAL Wi-Fi DICTIONARY ATTACK SIMULATION")
    print(f"{'='*70}")
    print(f"{colorama.Fore.RED}⚠️  ETHICAL WARNING: This is for cybersecurity education only!")
    print(f"   Attacking real networks without permission is ILLEGAL")
    print(f"   This simulation uses ONLY synthetic data")
    print(f"{colorama.Style.RESET_ALL}\n")
    
    try:
        if args.create_data:
            create_sample_data()
            return
        
        # Initialize simulation
        sim = EducationalWiFiCrackSim()
        
        # Generate or load data
        if not os.path.exists('synthetic_users.csv') or not os.path.exists('small_dict.txt'):
            print("Creating synthetic data...")
            users, dictionary = create_sample_data()
        else:
            print("Loading existing data...")
            users = []  # Will be loaded from CSV in real implementation
            dictionary = sim.load_dictionary('small_dict.txt')
            # For demo, generate users
            users = sim.generate_synthetic_users(count=args.users, algorithm=args.algorithm)
        
        # Run simulation based on mode
        if args.mode == 'demo':
            print(f"\n🎯 Running basic demonstration...")
            results = sim.dictionary_attack_single_thread(users, dictionary, args.algorithm)
            sim.print_attack_summary(results, users)
            
            # Also run multi-threaded for comparison
            print(f"\n🔄 Running multi-threaded comparison...")
            multi_results = sim.dictionary_attack_multi_thread(users, dictionary, args.threads, args.algorithm)
            sim.print_attack_summary(multi_results, users)
            
        elif args.mode == 'comparison':
            comparison_results = run_algorithm_comparison(users, dictionary)
            
        elif args.mode == 'defenses':
            demonstrate_defenses()
            
        elif args.mode == 'full':
            print(f"\n🎯 Running comprehensive educational simulation...")
            
            # Basic attack
            results = sim.dictionary_attack_single_thread(users, dictionary, args.algorithm)
            sim.print_attack_summary(results, users)
            
            # Algorithm comparison
            comparison_results = run_algorithm_comparison(users, dictionary)
            
            # Defense demonstration
            demonstrate_defenses()
            
            # Save comprehensive report
            save_educational_report(results, comparison_results)
        
        print(f"\n{colorama.Fore.GREEN}✅ Educational simulation complete!")
        print(f"{colorama.Fore.BLUE}📚 Key takeaways:")
        print(f"   • Dictionary attacks easily crack weak passwords")
        print(f"   • Strong, complex passphrases provide better protection")
        print(f"   • Slow hashing algorithms significantly reduce attack effectiveness")
        print(f"   • Salting prevents rainbow table attacks")
        print(f"   • Multi-factor authentication adds crucial security layers")
        print(f"{colorama.Style.RESET_ALL}")
        
    except KeyboardInterrupt:
        print(f"\n{colorama.Fore.YELLOW}⚠️  Simulation interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n{colorama.Fore.RED}❌ Error during simulation: {e}")
        sys.exit(1)

if __name__ == '__main__':
    # Import colorama here to ensure it's available
    try:
        import colorama
    except ImportError:
        print("Installing colorama for better output...")
        os.system('pip install colorama')
        import colorama
    
    main()