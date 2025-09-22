#!/usr/bin/env python3

# Jennie Wiley
# 9/12/2025

import subprocess
import os
import sys

GATEWAY = None
# printing initial options for user
def menu_options():
    print("Please choose an option: ")
    print("1. Display the default gateway")
    print("2. Test Local Connectivity")
    print("3. Test Remote Connectivity")
    print("4. Test DNS Resolution")
    print("5. Exit/Quit the script")
        
# displays default gateway based on ip r
def display_default_gateway():
    global GATEWAY
    try:
        result = subprocess.check_output("ip r", shell=True).decode()
        for line in result.split('\n'):
            if 'default via' in line:
                GATEWAY = line.split()[2]
                print(f"Default Gateway: {GATEWAY}")
                return GATEWAY
    except subprocess.CalledProcessError:
        print("could not find default gateway apologies")
        
# test local connectivity
def test_local_connectivity():
    global GATEWAY
    if not GATEWAY:
        display_default_gateway()
    try:
        subprocess.check_call(['ping','-c','4', GATEWAY])
        print("\n Success!! \n")
    except subprocess.CalledProcessError:
        print("connectivity test failed sorry")
        
# test remote connectivity
def test_remote_connectivity():
    try:
        subprocess.check_call(['ping','-c','4','129.21.3.17'])
        print("\n Success!! \n")
    except subprocess.CalledProcessError:
        print("connectivity test failed sorry")

# test DNS resolution    
def test_dns_resolution():
    try:
        subprocess.check_call(['ping','-c','4','www.google.com'])
        print("\n Success!! \n")
    except subprocess.CalledProcessError:
        print("DNS resolution test failed sorry")
        
# exit/quit
def exit_script():
    print("Byebye!!!!!!")
    sys.exit()
    
#main, calls function corresponding to what user selects
def main():
    os.system("clear")
    while True:
        menu_options()
        selection = input("Enter option [1-5]: ")
        if selection == "1":
            display_default_gateway()
        elif selection == "2":
            test_local_connectivity()
        elif selection == "3":
            test_remote_connectivity()
        elif selection == "4":
            test_dns_resolution()
        elif selection == "5":
            exit_script()
        else:
            print("Invalid selection, do better")
        


if __name__ == "__main__":
    main()
