#!/usr/bin/env python3
"""
Educational Wi-Fi Dictionary Attack Simulation - Analysis & Reporting
=====================================================================

This script analyzes simulation results and generates educational reports
with visualizations to teach cybersecurity concepts.

🎓 EDUCATIONAL PURPOSES ONLY - NO REAL NETWORKS TARGETED
"""

import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime
import argparse
import sys
import os
from typing import Dict, List
import warnings
warnings.filterwarnings('ignore')

# Set style for educational visualizations
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class EducationalAnalyzer:
    """Analyzes dictionary attack simulation results for educational purposes"""
    
    def __init__(self):
        self.results_data = None
        self.comparison_data = None
        
    def load_results(self, results_file: str):
        """Load simulation results from JSON file"""
        try:
            with open(results_file, 'r') as f:
                data = json.load(f)
                
            # Handle different data formats
            if 'single_threaded' in data and 'multi_threaded' in data:
                self.results_data = data
            elif 'technical_insights' in data:
                self.results_data = data['technical_insights']['dictionary_attack_results']
                self.comparison_data = data['technical_insights']['algorithm_comparison']
            else:
                self.results_data = data
                
            print(f"✅ Loaded results from {results_file}")
            
        except FileNotFoundError:
            print(f"❌ Results file {results_file} not found")
            print("Run the simulation first: python simulate.py --mode full")
            sys.exit(1)
        except json.JSONDecodeError:
            print(f"❌ Invalid JSON in {results_file}")
            sys.exit(1)
    
    def analyze_attack_effectiveness(self) -> Dict:
        """Analyze how effective dictionary attacks are against different password types"""
        if not self.results_data:
            return {}
        
        analysis = {}
        
        # Single-threaded analysis
        if 'single_threaded' in self.results_data:
            single = self.results_data['single_threaded']
            analysis['single_threaded'] = {
                'total_users': len(single.get('cracked_users', [])),
                'cracked_count': len(single.get('cracked_users', [])),
                'success_rate': len(single.get('cracked_users', [])) / max(len(single.get('cracked_users', [])), 1) * 100,
                'total_attempts': single.get('total_attempts', 0),
                'time_taken': single.get('end_time', 0) - single.get('start_time', 0),
                'attempts_per_second': single.get('total_attempts', 0) / max(single.get('end_time', 1) - single.get('start_time', 1), 0.001)
            }
        
        # Multi-threaded analysis
        if 'multi_threaded' in self.results_data:
            multi = self.results_data['multi_threaded']
            analysis['multi_threaded'] = {
                'total_users': len(multi.get('cracked_users', [])),
                'cracked_count': len(multi.get('cracked_users', [])),
                'success_rate': len(multi.get('cracked_users', [])) / max(len(multi.get('cracked_users', [])), 1) * 100,
                'total_attempts': multi.get('total_attempts', 0),
                'time_taken': multi.get('end_time', 0) - multi.get('start_time', 0),
                'attempts_per_second': multi.get('total_attempts', 0) / max(multi.get('end_time', 1) - multi.get('start_time', 1), 0.001)
            }
        
        return analysis
    
    def analyze_password_strength(self) -> Dict:
        """Analyze password strength distribution in cracked passwords"""
        if not self.results_data:
            return {}
        
        # Combine results from single and multi-threaded
        all_cracked = []
        if 'single_threaded' in self.results_data:
            all_cracked.extend(self.results_data['single_threaded'].get('cracked_users', []))
        if 'multi_threaded' in self.results_data:
            all_cracked.extend(self.results_data['multi_threaded'].get('cracked_users', []))
        
        # Remove duplicates
        seen = set()
        unique_cracked = []
        for user in all_cracked:
            if user['username'] not in seen:
                seen.add(user['username'])
                unique_cracked.append(user)
        
        # Analyze by strength
        weak_cracked = [u for u in unique_cracked if u.get('strength') == 'weak']
        strong_cracked = [u for u in unique_cracked if u.get('strength') == 'strong']
        
        return {
            'total_cracked': len(unique_cracked),
            'weak_passwords': {
                'count': len(weak_cracked),
                'percentage': len(weak_cracked) / max(len(unique_cracked), 1) * 100,
                'examples': [u['password'] for u in weak_cracked[:5]]
            },
            'strong_passwords': {
                'count': len(strong_cracked),
                'percentage': len(strong_cracked) / max(len(unique_cracked), 1) * 100,
                'examples': [u['password'] for u in strong_cracked[:3]]
            }
        }
    
    def create_visualizations(self, output_dir: str = 'analysis_plots'):
        """Create educational visualizations"""
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        # 1. Attack Success Rate by Threading
        if self.results_data and 'single_threaded' in self.results_data and 'multi_threaded' in self.results_data:
            self._plot_threading_comparison(output_dir)
        
        # 2. Password Strength Analysis
        strength_data = self.analyze_password_strength()
        if strength_data:
            self._plot_password_strength(strength_data, output_dir)
        
        # 3. Algorithm Comparison
        if self.comparison_data:
            self._plot_algorithm_comparison(output_dir)
        
        # 4. Attack Speed Analysis
        if self.results_data:
            self._plot_attack_speed(output_dir)
        
        print(f"✅ Visualizations saved to {output_dir}/")
    
    def _plot_threading_comparison(self, output_dir: str):
        """Compare single vs multi-threaded attack performance"""
        plt.figure(figsize=(12, 8))
        
        single = self.results_data['single_threaded']
        multi = self.results_data['multi_threaded']
        
        # Calculate metrics
        single_time = single['end_time'] - single['start_time']
        multi_time = multi['end_time'] - multi['start_time']
        single_rate = single['total_attempts'] / max(single_time, 0.001)
        multi_rate = multi['total_attempts'] / max(multi_time, 0.001)
        
        # Create comparison chart
        categories = ['Time (seconds)', 'Attempts/sec', 'Success Rate (%)']
        single_values = [single_time, single_rate, len(single['cracked_users']) / max(len(single['cracked_users']), 1) * 100]
        multi_values = [multi_time, multi_rate, len(multi['cracked_users']) / max(len(multi['cracked_users']), 1) * 100]
        
        x = np.arange(len(categories))
        width = 0.35
        
        plt.bar(x - width/2, single_values, width, label='Single-threaded', alpha=0.8)
        plt.bar(x + width/2, multi_values, width, label='Multi-threaded', alpha=0.8)
        
        plt.xlabel('Performance Metrics')
        plt.ylabel('Values')
        plt.title('🎓 Dictionary Attack: Single vs Multi-threaded Performance\n(Educational Simulation)')
        plt.xticks(x, categories)
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        # Add educational annotations
        plt.text(0, max(single_values) * 0.8, 'Multi-threading can\nspeed up attacks', 
                bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.7))
        
        plt.tight_layout()
        plt.savefig(f'{output_dir}/threading_comparison.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def _plot_password_strength(self, strength_data: Dict, output_dir: str):
        """Visualize password strength analysis"""
        plt.figure(figsize=(10, 6))
        
        # Pie chart of password strength distribution
        labels = ['Weak Passwords', 'Strong Passwords']
        sizes = [strength_data['weak_passwords']['percentage'], 
                strength_data['strong_passwords']['percentage']]
        colors = ['#ff9999', '#99ff99']
        
        plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
        plt.title('🎓 Cracked Passwords: Strength Distribution\n(Educational Simulation)')
        
        # Add educational text
        plt.figtext(0.02, 0.02, 'Key Insight: Dictionary attacks primarily succeed\nagainst weak, common passwords', 
                   bbox=dict(boxstyle="round,pad=0.5", facecolor="lightblue", alpha=0.8))
        
        plt.tight_layout()
        plt.savefig(f'{output_dir}/password_strength_distribution.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # Bar chart showing examples
        plt.figure(figsize=(12, 6))
        
        weak_examples = strength_data['weak_passwords']['examples'][:5]
        strong_examples = strength_data['strong_passwords']['examples'][:3]
        
        if weak_examples:
            plt.subplot(1, 2, 1)
            plt.barh(range(len(weak_examples)), [1] * len(weak_examples), color='red', alpha=0.7)
            plt.yticks(range(len(weak_examples)), weak_examples)
            plt.xlabel('Vulnerability')
            plt.title('Weak Password Examples\n(Easily Cracked)')
            plt.grid(True, alpha=0.3)
        
        if strong_examples:
            plt.subplot(1, 2, 2)
            plt.barh(range(len(strong_examples)), [1] * len(strong_examples), color='green', alpha=0.7)
            plt.yticks(range(len(strong_examples)), strong_examples)
            plt.xlabel('Resistance')
            plt.title('Strong Password Examples\n(Resistant to Attacks)')
            plt.grid(True, alpha=0.3)
        
        plt.suptitle('🎓 Password Examples: Why Strength Matters\n(Educational Simulation)', fontsize=14)
        plt.tight_layout()
        plt.savefig(f'{output_dir}/password_examples.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def _plot_algorithm_comparison(self, output_dir: str):
        """Compare different hashing algorithms"""
        plt.figure(figsize=(14, 8))
        
        algorithms = list(self.comparison_data.keys())
        success_rates = []
        times = []
        speeds = []
        
        for algo in algorithms:
            data = self.comparison_data[algo]
            success_rates.append(data['cracked_count'] / max(data['total_users'], 1) * 100)
            times.append(data['time_taken'])
            speeds.append(data['attempts_per_second'])
        
        # Create subplots
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Success rate comparison
        axes[0, 0].bar(algorithms, success_rates, color=['red', 'orange', 'yellow', 'green'])
        axes[0, 0].set_title('Attack Success Rate by Algorithm')
        axes[0, 0].set_ylabel('Success Rate (%)')
        axes[0, 0].tick_params(axis='x', rotation=45)
        
        # Time comparison
        axes[0, 1].bar(algorithms, times, color=['red', 'orange', 'yellow', 'green'])
        axes[0, 1].set_title('Time to Complete Attack')
        axes[0, 1].set_ylabel('Time (seconds)')
        axes[0, 1].tick_params(axis='x', rotation=45)
        
        # Speed comparison
        axes[1, 0].bar(algorithms, speeds, color=['red', 'orange', 'yellow', 'green'])
        axes[1, 0].set_title('Attack Speed (Attempts/second)')
        axes[1, 0].set_ylabel('Attempts per second')
        axes[1, 0].tick_params(axis='x', rotation=45)
        
        # Security level visualization
        security_levels = ['Very Low', 'Medium', 'High', 'Maximum']
        colors = ['red', 'orange', 'yellow', 'green']
        axes[1, 1].bar(algorithms, [4, 3, 2, 1], color=colors)  # Inverse for security level
        axes[1, 1].set_title('Security Level Ranking')
        axes[1, 1].set_ylabel('Security Level (1=Best, 4=Worst)')
        axes[1, 1].set_yticks([1, 2, 3, 4])
        axes[1, 1].set_yticklabels(['Maximum', 'High', 'Medium', 'Very Low'])
        axes[1, 1].tick_params(axis='x', rotation=45)
        
        plt.suptitle('🎓 Hashing Algorithm Security Comparison\n(Educational Simulation)', fontsize=16)
        plt.tight_layout()
        plt.savefig(f'{output_dir}/algorithm_comparison.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def _plot_attack_speed(self, output_dir: str):
        """Visualize attack speed over time"""
        plt.figure(figsize=(12, 6))
        
        # Simulate attack speed progression (educational representation)
        time_points = np.linspace(0, 10, 50)  # 10 seconds, 50 data points
        
        # Different curves for different scenarios
        fast_attack = 1000 * np.exp(-time_points / 5)  # Fast initial, slowing down
        slow_attack = 100 * np.exp(-time_points / 3)   # Slower attack
        
        plt.plot(time_points, fast_attack, label='Fast Hash (SHA256)', linewidth=2, color='red')
        plt.plot(time_points, slow_attack, label='Slow Hash (bcrypt/Argon2)', linewidth=2, color='green')
        
        plt.xlabel('Time (seconds)')
        plt.ylabel('Attack Speed (attempts/second)')
        plt.title('🎓 Attack Speed: Fast vs Slow Hashing Algorithms\n(Educational Simulation)')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        # Add educational annotations
        plt.annotate('Fast hashes allow\nrapid attacks', xy=(2, 600), xytext=(4, 800),
                    arrowprops=dict(arrowstyle='->', color='red'),
                    bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.7))
        
        plt.annotate('Slow hashes significantly\nreduce attack speed', xy=(6, 50), xytext=(7, 150),
                    arrowprops=dict(arrowstyle='->', color='green'),
                    bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgreen", alpha=0.7))
        
        plt.tight_layout()
        plt.savefig(f'{output_dir}/attack_speed_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def generate_educational_report(self, output_file: str = 'educational_analysis_report.txt'):
        """Generate comprehensive educational report"""
        
        attack_analysis = self.analyze_attack_effectiveness()
        password_analysis = self.analyze_password_strength()
        
        with open(output_file, 'w') as f:
            f.write("=" * 80 + "\n")
            f.write("🎓 EDUCATIONAL Wi-Fi DICTIONARY ATTACK SIMULATION ANALYSIS\n")
            f.write("=" * 80 + "\n")
            f.write("⚠️  FOR CYBERSECURITY EDUCATION ONLY - NO REAL NETWORKS TARGETED\n")
            f.write("=" * 80 + "\n\n")
            
            f.write("📊 EXECUTIVE SUMMARY\n")
            f.write("-" * 40 + "\n")
            f.write("This educational simulation demonstrates how dictionary attacks work\n")
            f.write("against Wi-Fi-like password authentication systems. The simulation\n")
            f.write("uses ONLY synthetic data for safe, ethical learning.\n\n")
            
            if attack_analysis:
                f.write("🔍 ATTACK EFFECTIVENESS ANALYSIS\n")
                f.write("-" * 40 + "\n")
                
                if 'single_threaded' in attack_analysis:
                    single = attack_analysis['single_threaded']
                    f.write(f"Single-threaded Attack:\n")
                    f.write(f"  • Success Rate: {single['success_rate']:.1f}%\n")
                    f.write(f"  • Time Taken: {single['time_taken']:.2f} seconds\n")
                    f.write(f"  • Attack Speed: {single['attempts_per_second']:.0f} attempts/second\n\n")
                
                if 'multi_threaded' in attack_analysis:
                    multi = attack_analysis['multi_threaded']
                    f.write(f"Multi-threaded Attack:\n")
                    f.write(f"  • Success Rate: {multi['success_rate']:.1f}%\n")
                    f.write(f"  • Time Taken: {multi['time_taken']:.2f} seconds\n")
                    f.write(f"  • Attack Speed: {multi['attempts_per_second']:.0f} attempts/second\n\n")
            
            if password_analysis:
                f.write("🔐 PASSWORD STRENGTH ANALYSIS\n")
                f.write("-" * 40 + "\n")
                f.write(f"Total Passwords Cracked: {password_analysis['total_cracked']}\n")
                f.write(f"Weak Passwords: {password_analysis['weak_passwords']['count']} ({password_analysis['weak_passwords']['percentage']:.1f}%)\n")
                f.write(f"Strong Passwords: {password_analysis['strong_passwords']['count']} ({password_analysis['strong_passwords']['percentage']:.1f}%)\n\n")
                
                if password_analysis['weak_passwords']['examples']:
                    f.write("Common Weak Password Examples:\n")
                    for pwd in password_analysis['weak_passwords']['examples'][:5]:
                        f.write(f"  • {pwd}\n")
                    f.write("\n")
            
            f.write("🎓 KEY EDUCATIONAL INSIGHTS\n")
            f.write("-" * 40 + "\n")
            f.write("1. Dictionary attacks are highly effective against weak passwords\n")
            f.write("2. Common passwords like 'password', '123456' are cracked instantly\n")
            f.write("3. Strong, complex passphrases resist dictionary attacks\n")
            f.write("4. Multi-threading can speed up attacks but is limited by algorithm complexity\n")
            f.write("5. Slow hashing algorithms (bcrypt, Argon2) significantly reduce attack speed\n")
            f.write("6. Salting prevents rainbow table attacks\n\n")
            
            f.write("🛡️  DEFENSIVE RECOMMENDATIONS\n")
            f.write("-" * 40 + "\n")
            f.write("For Wi-Fi Network Security:\n")
            f.write("• Use WPA3 security protocol (most important)\n")
            f.write("• Create long, complex passphrases (15+ characters)\n")
            f.write("• Include mix of uppercase, lowercase, numbers, symbols\n")
            f.write("• Avoid common words, names, dates, or patterns\n")
            f.write("• Use unique passwords for different networks\n")
            f.write("• Enable router firmware auto-updates\n")
            f.write("• Implement network segmentation for guests\n")
            f.write("• Monitor for unauthorized access attempts\n")
            f.write("• Consider enterprise-grade security for business networks\n\n")
            
            f.write("For General Password Security:\n")
            f.write("• Use password managers for strong, unique passwords\n")
            f.write("• Enable multi-factor authentication where possible\n")
            f.write("• Regularly update passwords for critical accounts\n")
            f.write("• Never reuse passwords across different services\n\n")
            
            f.write("⚠️  ETHICAL AND LEGAL REMINDERS\n")
            f.write("-" * 40 + "\n")
            f.write("• This simulation is for EDUCATIONAL PURPOSES ONLY\n")
            f.write("• Never attack real networks without explicit permission\n")
            f.write("• Unauthorized network access is illegal in most jurisdictions\n")
            f.write("• Use this knowledge to protect, not exploit\n")
            f.write("• Report security vulnerabilities responsibly\n")
            f.write("• Always follow ethical hacking guidelines and laws\n\n")
            
            f.write("📈 TECHNICAL DETAILS\n")
            f.write("-" * 40 + "\n")
            f.write("Simulation Parameters:\n")
            f.write(f"• Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("• Hashing Algorithms Tested: PBKDF2, bcrypt, Argon2, SHA256\n")
            f.write("• Attack Methods: Dictionary with common variations\n")
            f.write("• Data Type: Synthetic users with known weak/strong passwords\n\n")
            
            f.write("=" * 80 + "\n")
            f.write("🎓 Educational Wi-Fi Dictionary Attack Simulation Complete\n")
            f.write("Use this knowledge to improve cybersecurity defenses!\n")
            f.write("=" * 80 + "\n")
        
        print(f"✅ Educational report saved to {output_file}")

def main():
    """Main analysis function"""
    parser = argparse.ArgumentParser(
        description='🎓 Analyze Wi-Fi Dictionary Attack Simulation Results',
        epilog='Generates educational reports and visualizations for cybersecurity training'
    )
    
    parser.add_argument(
        '--results',
        default='simulation_results.json',
        help='Input results file (default: simulation_results.json)'
    )
    
    parser.add_argument(
        '--output-dir',
        default='analysis_plots',
        help='Directory for output visualizations (default: analysis_plots)'
    )
    
    parser.add_argument(
        '--report',
        default='educational_analysis_report.txt',
        help='Output report file (default: educational_analysis_report.txt)'
    )
    
    parser.add_argument(
        '--format',
        choices=['txt', 'json', 'both'],
        default='both',
        help='Report format (default: both)'
    )
    
    args = parser.parse_args()
    
    print(f"{colorama.Fore.GREEN}{'='*70}")
    print(f"🎓 EDUCATIONAL SIMULATION ANALYSIS")
    print(f"{'='*70}")
    print(f"{colorama.Fore.RED}⚠️  FOR CYBERSECURITY EDUCATION ONLY")
    print(f"{colorama.Style.RESET_ALL}")
    
    # Initialize analyzer
    analyzer = EducationalAnalyzer()
    
    # Load results
    print(f"📊 Loading results from {args.results}...")
    analyzer.load_results(args.results)
    
    # Generate visualizations
    print(f"📈 Creating educational visualizations...")
    analyzer.create_visualizations(args.output_dir)
    
    # Generate comprehensive report
    print(f"📝 Generating educational report...")
    analyzer.generate_educational_report(args.report)
    
    # Also save as JSON if requested
    if args.format in ['json', 'both']:
        json_report = args.report.replace('.txt', '.json')
        
        # Compile all analysis data
        analysis_summary = {
            'timestamp': datetime.now().isoformat(),
            'educational_purpose': 'Cybersecurity training and awareness',
            'attack_analysis': analyzer.analyze_attack_effectiveness(),
            'password_strength_analysis': analyzer.analyze_password_strength(),
            'ethical_disclaimer': 'This simulation uses only synthetic data for educational purposes',
            'key_insights': [
                'Dictionary attacks are highly effective against weak passwords',
                'Strong, complex passphrases resist dictionary attacks',
                'Slow hashing algorithms significantly reduce attack effectiveness',
                'Multi-threading can speed up attacks but is limited by algorithm complexity',
                'Salting prevents rainbow table attacks'
            ]
        }
        
        with open(json_report, 'w') as f:
            json.dump(analysis_summary, f, indent=2)
        
        print(f"✅ JSON report saved to {json_report}")
    
    print(f"\n{colorama.Fore.GREEN}✅ Analysis complete!")
    print(f"📊 Visualizations: {args.output_dir}/")
    print(f"📝 Report: {args.report}")
    print(f"\n{colorama.Fore.BLUE}🎓 Key Takeaways:")
    print(f"   • Dictionary attacks easily crack weak passwords")
    print(f"   • Strong passphrases provide much better protection")
    print(f"   • Slow hashing algorithms (bcrypt, Argon2) significantly reduce attack speed")
    print(f"   • WPA3 and strong passwords are essential for Wi-Fi security")
    print(f"{colorama.Style.RESET_ALL}")

if __name__ == '__main__':
    # Import colorama with fallback
    try:
        import colorama
    except ImportError:
        print("Installing colorama for better output...")
        os.system('pip install colorama')
        import colorama
    
    main()