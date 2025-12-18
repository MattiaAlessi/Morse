"""
demo.py

Example usage of the Morse Audio library

Features:
- Convert text to Morse code
- Generate and play Morse audio
- Adjust audio parameters (frequency, unit duration, sampling rate)
"""

from morse_audio import Morse

def main():
    
    # Initialize Morse system with default parameters
    m = Morse(fs=44100, freq=750, unit_duration=0.1)

    text_message = "Hello World"
    print("Original text:", text_message)

    # Convert text to Morse code
    morse_code = m.text_to_morse(text_message)
    print("Morse code:", morse_code)

    # Play Morse audio
    print("Playing Morse audio with default parameters...")
    m.morse_to_audio(morse_code)

 
    # Custom instance parameters
    m_custom = Morse(fs=44100, freq=1000, unit_duration=0.05)
    print("Playing Morse audio with custom parameters (freq=1000Hz, unit_duration=0.05s)")
    m_custom.morse_to_audio(morse_code)


    # Modify existing instance parameters

    m.freq = 600             # Change beep frequency to 600 Hz
    m.unit_duration = 0.2    # Change dot duration to 0.2 seconds
    m.fs = 22050             # Change sampling rate to 22,050 Hz
    print("Playing Morse audio with modified instance parameters...")
    m.morse_to_audio(morse_code)

if __name__ == "__main__":
    main()