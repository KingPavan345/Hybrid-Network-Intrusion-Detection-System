from scapy.all import sniff, wrpcap
import os
import logging
import time
from threading import Thread
import sys

# Set up logging
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')


def countdown_timer(duration):
    for remaining in range(duration, 0, -1):
        sys.stdout.write(f"\rTime remaining: {remaining:2d} seconds")
        sys.stdout.flush()
        time.sleep(1)
    sys.stdout.write("\rCapture completed!            \n")
    sys.stdout.flush()


def capture_and_save(interface='Wi-Fi', timeout=10, output_file="output.pcap"):
    logging.info(f"Starting packet capture on interface {interface} for {timeout} seconds")
    try:
        # Start the countdown timer in a separate thread
        timer_thread = Thread(target=countdown_timer, args=(timeout,))
        timer_thread.start()

        # Capture packets
        packets = sniff(iface=interface, timeout=timeout)

        # Wait for the timer thread to finish
        timer_thread.join()

        logging.info(f"Packet capture completed. {len(packets)} packets captured.")

        # Get the current script's directory
        script_dir = os.path.dirname(os.path.abspath(__file__))
        output_path = os.path.join(script_dir, output_file)

        wrpcap(output_path, packets)
        logging.info(f"PCAP file saved as {output_path}")
        return True
    except Exception as e:
        logging.error(f"Error during packet capture or saving: {str(e)}")
        return False


def main():
    interface = 'Wi-Fi'  # Change this to match your network interface
    timeout = 10  # Capture duration in seconds
    output_file = "output.pcap"

    success = capture_and_save(interface, timeout, output_file)
    if success:
        logging.info("Packet capture and save process completed successfully")
    else:
        logging.error("Failed to capture or save packets")


if __name__ == "__main__":
    main()