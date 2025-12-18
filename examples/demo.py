"""
demo.py

Example usage of the Morse Audio library.
Demonstrates text → Morse → audio and live microphone recording → Morse.
"""

from morse_audio import Morse

def main():
    # Initialize Morse system
    m = Morse(fs=44100, freq=750, unit_duration=0.1)

    # Example 1: Text to Morse and play audio
    text_message = "Hello World"
    print("Original text:", text_message)

    morse_code = m.text_to_morse(text_message)
    print("Morse code:", morse_code)

    print("Playing Morse audio...")
    m.morse_to_audio(morse_code)  # plays the Morse audio

if __name__ == "__main__":
    main()
