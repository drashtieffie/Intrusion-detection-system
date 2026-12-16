#!/usr/bin/env python3
"""
Main entry point for NIDS.

Runs with no arguments:
    python main.py

All configuration (capture interface, PCAP processing, blocklist, response
settings) is done through the web dashboard at http://localhost:8080 and is
persisted to config.json automatically.
"""
import sys
import os

# Add the nids package to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from nids.engine import create_nids


def main():
    # No command-line arguments - everything is configured in the dashboard UI.
    nids = create_nids()

    print("=" * 60)
    print("Network Intrusion Detection System (NIDS)")
    print("=" * 60)

    try:
        nids.start()
        print("\nNIDS is running. Press Ctrl+C to stop.")
        print("Dashboard: http://localhost:8080")
        print("Configure interface, blocklist and response settings in the Settings tab.")

        import time
        while nids._running:
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nShutdown requested...")
    except PermissionError:
        print("Error: Permission denied. Try running as administrator/root.")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    finally:
        nids.stop()

    print("NIDS stopped.")


if __name__ == '__main__':
    main()
