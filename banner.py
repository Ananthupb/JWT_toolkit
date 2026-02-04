import sys
import io

def show_banner():
    # Set stdout to use utf-8 if possible, or handle errors
    if sys.stdout.encoding != 'utf-8':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except AttributeError:
            # Fallback for older python versions if needed, though 3.14 is used here
            pass

    banner = r"""
     ██╗ ██████╗ ██╗    ██╗████████╗
     ██║██╔═══██╗██║    ██║╚══██╔══╝
     ██║██║   ██║██║ █╗ ██║   ██║   
██   ██║██║   ██║██║███╗██║   ██║   
╚█████╔╝╚██████╔╝╚███╔███╔╝   ██║   
 ╚════╝  ╚═════╝  ╚══╝╚══╝    ╚═╝   

 JWT Security Testing Toolkit
 Version : 1.0
 Author  : Ananthu P B
 Purpose : Detect JWT misconfigurations
------------------------------------------------
"""
    print(banner)
