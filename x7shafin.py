#!/usr/bin/env python3

import os
import sys

from modules.network import (
    network_info,
    internet_test,
    dns_lookup
)
from modules.scanner import localhost_scan
from modules.router_audit import router_audit
from modules.security_report import generate_report


BANNER = r"""
 __  __ _____ _   _  ___ _____ _   _  ___ _   _ 
 \ \/ /| ____| \ | |/ _ \_   _| | | |/ _ \ \ | |
  \  / |  _| |  \| | | | || | | |_| | | | |  \|
  /  \ | |___| |\  | |_| || | |  _  | |_| | |\ 
 /_/\_\|_____|_| \_|\___/ |_| |_| |_|\___/|_| \_|

       X7SHAFIN WIFI SECURITY TOOLKIT
                  VERSION 2.0
"""


def clear_screen():
    os.system("clear")


def show_menu():
    print("\n[1] Network Information")
    print("[2] Internet Connectivity Test")
    print("[3] Localhost Port Scanner")
    print("[4] DNS Lookup")
    print("[5] Router Security Checklist")
    print("[6] Generate Security Report")
    print("[0] Exit")


def main():
    while True:
        clear_screen()
        print(BANNER)
        show_menu()

        choice = input("\nX7SHAFIN > ").strip()

        if choice == "1":
            network_info()

        elif choice == "2":
            internet_test()

        elif choice == "3":
            localhost_scan()

        elif choice == "4":
            hostname = input("Enter domain name: ").strip()
            dns_lookup(hostname)

        elif choice == "5":
            router_audit()

        elif choice == "6":
            generate_report()

        elif choice == "0":
            print("\nThank you for using X7SHAFIN Toolkit!")
            sys.exit(0)

        else:
            print("\nInvalid option!")

        input("\nPress ENTER to continue...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram stopped.")
        sys.exit(0)w
