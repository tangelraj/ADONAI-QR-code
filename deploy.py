#!/usr/bin/env python3
"""
🌍 ADONAI ELEVATORS - Worldwide Deployment Helper
This script helps you deploy your app worldwide
"""

import os
import sys
import subprocess
import socket
import platform

def get_local_ip():
    """Get local network IP address"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

def show_menu():
    """Display deployment options"""
    print("\n" + "="*70)
    print("🌍 ADONAI ELEVATORS - WORLDWIDE DEPLOYMENT OPTIONS")
    print("="*70)
    print("\n1️⃣  LOCAL NETWORK ONLY")
    print("   Access from devices on your WiFi")
    print("   ✅ Easy | ❌ Not worldwide | Free")
    
    print("\n2️⃣  NGROK (Temporary Public URL)")
    print("   Instant worldwide access")
    print("   ✅ Easy | ✅ Worldwide | ⏰ URL changes on restart")
    
    print("\n3️⃣  RAILWAY (Permanent Cloud Hosting)")
    print("   Professional permanent deployment")
    print("   ✅ Easy | ✅ Always online | ✅ Free tier")
    
    print("\n4️⃣  SHOW NETWORK IP")
    print("   Display your local network address")
    
    print("\n5️⃣  VIEW DEPLOYMENT GUIDE")
    print("   Read detailed deployment instructions")
    
    print("\n0️⃣  EXIT")
    print("\n" + "="*70)

def start_local():
    """Start app for local network"""
    ip = get_local_ip()
    print("\n✅ Starting app on local network...")
    print(f"📍 Local: http://localhost:5000")
    print(f"📱 Network: http://{ip}:5000")
    print("\n💡 Share the network URL on your WiFi\n")
    os.system("python app.py")

def start_ngrok():
    """Start with ngrok"""
    print("\n" + "="*70)
    print("🚀 NGROK SETUP")
    print("="*70)
    
    # Check if ngrok exists
    ngrok_exists = os.path.exists("ngrok.exe") or os.path.exists("ngrok")
    
    if not ngrok_exists:
        print("\n⚠️  ngrok not found. Setting up...")
        print("\nChoose one:")
        print("1. Download from: https://ngrok.com/download")
        print("   Extract ngrok.exe to this folder")
        print("\n2. Or use: choco install ngrok (if you have Chocolatey)")
        return
    
    print("\n✅ ngrok found!")
    print("\nStarting Flask app and ngrok tunnel...")
    print("Please wait...\n")
    
    # Start Flask
    print("[Terminal 1] Starting Flask on http://localhost:5000")
    print("[Terminal 2] ngrok will show your worldwide URL\n")
    
    os.system("python app.py")

def show_network_ip():
    """Show network IP"""
    ip = get_local_ip()
    print("\n" + "="*70)
    print("📱 YOUR NETWORK ADDRESS")
    print("="*70)
    print(f"\n🏠 Local: http://localhost:5000")
    print(f"📡 WiFi:  http://{ip}:5000")
    print("\n💡 Scan this QR to test:")
    print(f"   http://{ip}:5000\n")
    input("Press Enter to continue...")

def show_guide():
    """Show deployment guide"""
    if os.path.exists("WORLDWIDE_DEPLOYMENT.md"):
        with open("WORLDWIDE_DEPLOYMENT.md", "r") as f:
            print("\n" + f.read())
    else:
        print("\n❌ WORLDWIDE_DEPLOYMENT.md not found")
    
    input("\nPress Enter to continue...")

def main():
    """Main menu loop"""
    while True:
        show_menu()
        choice = input("\n👉 Select option (0-5): ").strip()
        
        if choice == "1":
            start_local()
        elif choice == "2":
            start_ngrok()
        elif choice == "3":
            print("\n" + "="*70)
            print("🚆 RAILWAY DEPLOYMENT")
            print("="*70)
            print("\n1. Go to: https://railway.app")
            print("2. Sign up with GitHub")
            print("3. Create new project from GitHub repo")
            print("4. Railway auto-deploys your app!")
            print("\n📚 Full guide: https://docs.railway.app")
            print("\n💡 Benefits:")
            print("   ✅ Always online (24/7)")
            print("   ✅ Free tier available")
            print("   ✅ Professional domain")
            input("\nPress Enter to continue...")
        elif choice == "4":
            show_network_ip()
        elif choice == "5":
            show_guide()
        elif choice == "0":
            print("\n👋 Goodbye!")
            break
        else:
            print("\n❌ Invalid option. Try again.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⛔ Deployment stopped")
        sys.exit(0)
